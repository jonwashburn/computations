"""Compares the manuscript with the numbers that the programs of this folder produce.

    python3 check_paper.py [--paper ../paper/main.tex] [--numbers published/fixtures.json] [--map paper_map.json]

The manuscript writes every computed number as \\val{key}{printed text}. The key is a path into fixtures.json, the printed text is
what the reader sees. This program reads the LaTeX source itself and reports, with file and line,

  1. a printed number that is not the computed one at the printed rounding, with the wrong sign, or with an inequality the
     wrong way round or looser than the limit that was tested;
  2. a key that does not exist;
  3. a number that stands in the text without a key (decimals, powers of ten, integers above 99, fractions with a number above 12),
     unless it is a year in running text or a whole angle, or paper_map.json lists it with a reason;
  4. a table that is not the one listed in paper_map.json, cell by cell: headings, words and the keys of the numbers. An entry or a
     total of a worked record stands in the list as <path> and is compared with the numbers themselves;
  5. a table that does not show where its numbers come from: [Calculated], [Model input], [Estimated], [Assumed];
  6. a number that the paper has to print and does not.

It ends with exit code 1 if it finds anything. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
TAG_MACROS = {"\\Calc": "[Calculated]", "\\Input": "[Model input]", "\\Est": "[Estimated]", "\\Assumed": "[Assumed]"}


# --------------------------------------------------------------------------------------------- reading LaTeX

def without_comments(tex):
    """drops everything from an unescaped % to the end of the line, keeps the line breaks"""
    out = []
    for line in tex.split("\n"):
        m = re.search(r"(?<!\\)(?:\\\\)*%", line)
        out.append(line[:m.end() - 1] if m else line)
    return "\n".join(out)


def argument(tex, i):
    """(text, end) of the group {...} that starts at or after position i"""
    while i < len(tex) and tex[i].isspace():
        i += 1
    if i >= len(tex) or tex[i] != "{":
        raise ValueError("a group { } is expected")
    depth, j = 0, i
    while j < len(tex):
        c = tex[j]
        if c == "\\":
            j += 2
            continue
        depth += (c == "{") - (c == "}")
        if depth == 0:
            return tex[i + 1:j], j + 1
        j += 1
    raise ValueError("a group { } is not closed")


class Source(str):
    """the text of the manuscript; `places` says for each of its lines in which file and line it stands"""
    places = ()


def lines_of(path, base, seen=()):
    """[text, place] for every line, with \\input and \\include written out and comments removed. TeX looks for files from the folder of the main file."""
    path = os.path.abspath(path)
    if path in seen:
        raise ValueError(f"{os.path.basename(path)} includes itself")
    with open(path, encoding="utf-8") as f:
        text = without_comments(f.read())
    out = []
    for number, line in enumerate(text.split("\n"), 1):
        place = f"{os.path.relpath(path, base)}:{number}"
        here, done = ["", place], 0
        for m in re.finditer(r"\\(?:input|include)\s*\{([^}]*)\}", line):
            here[0], done = here[0] + line[done:m.start()], m.end()
            name = m[1].strip()
            found = next((p for d in (base, os.path.dirname(path)) for p in (os.path.join(d, name), os.path.join(d, name + ".tex")) if os.path.isfile(p)), None)
            if found is None:
                raise FileNotFoundError(f"{place} includes {name}, which is not there")
            inner = lines_of(found, base, seen + (path,))
            if not here[0].strip():
                here[1] = inner[0][1]
            here[0] += inner[0][0]
            if len(inner) > 1:
                out += [here, *inner[1:-1]]
                here = list(inner[-1])
        here[0] += line[done:]
        out.append(here)
    return out


def read_source(path):
    """the whole manuscript as one text"""
    lines = lines_of(path, os.path.dirname(os.path.abspath(path)))
    tex = Source("\n".join(t for t, _ in lines))
    tex.places = [p for _, p in lines]
    if re.search(r"\\(?:input|include)\s*\{", tex):
        raise ValueError("a file is included in a way that this program does not read")
    return tex


def place_of(tex, i):
    n = tex.count("\n", 0, i)
    return tex.places[n] if getattr(tex, "places", ()) else f"line {n + 1}"


def body_start(tex):
    m = re.search(r"\\begin\s*\{document\}", tex)
    return m.end() if m else 0


def values_in(tex, start=0):
    """every \\val{key}{printed}: (key, printed, first position, last position)"""
    for m in re.finditer(r"\\val(?![a-zA-Z@])", tex):
        if m.start() < start:
            continue
        key, i = argument(tex, m.end())
        shown, j = argument(tex, i)
        yield key.strip(), shown, m.start(), j


# --------------------------------------------------------------------------------------------- printed numbers

class Printed:
    """relation ('', '<', '<=', '>', '>=', '~'), kind ('exact', 'decimal', 'cut'), value as a fraction, unit of the last digit, digits"""

    def __init__(self, relation, kind, value, unit, digits):
        self.relation, self.kind, self.value, self.unit, self.digits = relation, kind, value, unit, digits


RELATIONS = [(r"\\leqslant|\\leq|\\le(?![a-z])|<=|≤", "<="), (r"\\geqslant|\\geq|\\ge(?![a-z])|>=|≥", ">="), (r"\\lt(?![a-z])|<", "<"), (r"\\gt(?![a-z])|>", ">"),
             (r"\\approx|\\simeq|≈", "~"), (r"=", "")]


def plain_math(s):
    """takes off what does not change the number"""
    s = s.replace("\u2212", "-").replace("$", "").replace("~", " ")
    s = re.sub(r"\\(ensuremath|mathbf|mathrm|mathit|textbf|text|num|boldsymbol|bm)\s*(?=\{)", "", s)
    s = re.sub(r"\\[,;:!> ]", "", s)
    s = re.sub(r"\\(displaystyle|textstyle|left|right|bigl?|bigr|quad|bfseries|mathstrut)(?![a-zA-Z])", "", s)
    s = s.replace("{,}", "").replace("{-}", "-").replace("{+}", "+")
    s = re.sub(r"\s+", "", s)
    while s.startswith("{") and s.endswith("}") and argument(s, 0)[1] == len(s):
        s = s[1:-1]
    return s


def read_number(shown):
    """the number that a printed text stands for, or None when it is no number"""
    s, relation = plain_math(shown), ""
    for pattern, name in RELATIONS:
        m = re.match(pattern, s)
        if m:
            relation, s = name, s[m.end():]
            break
    while s.startswith("{") and s.endswith("}") and argument(s, 0)[1] == len(s):
        s = s[1:-1]
    s = re.sub(r"(?<=\d),(?=\d{3}(\D|$))", "", s)
    sign = -1 if s.startswith("-") else 1
    s = s.lstrip("+-")
    if s.startswith("{") and s.endswith("}") and argument(s, 0)[1] == len(s):
        s = s[1:-1]
    m = re.fullmatch(r"\\[dt]?frac\{?(\d+)\}?\{?(\d+)\}?", s) or re.fullmatch(r"(\d+)/(\d+)", s)
    if m:
        return Printed(relation, "exact", Fraction(sign * int(m[1]), int(m[2])), Fraction(0), 99) if int(m[2]) else None
    if re.fullmatch(r"\d+", s):
        return Printed(relation, "exact", Fraction(sign * int(s)), Fraction(1), len(s.lstrip("0")))
    m = re.fullmatch(r"(?:(\d*)(?:\.(\d+))?(?:\\times|\\cdot|\u00d7))?10\^\{?(-?\d+)\}?", s)
    if m:
        power = Fraction(10) ** int(m[3])
        if m[1] is None:
            return Printed(relation, "exact", sign * power, Fraction(0), 99)
        a, b = m[1] or "0", m[2] or ""
        return Printed(relation, "decimal", sign * Fraction(int(a + b), 10 ** len(b)) * power, power / 10 ** len(b), len((a + b).lstrip("0")))
    m = re.fullmatch(r"(\d*)\.(\d+)(\\l?dots|\u2026|\.\.\.)?", s)
    if m:
        a, b = m[1] or "0", m[2]
        return Printed(relation, "cut" if m[3] else "decimal", sign * Fraction(int(a + b), 10 ** len(b)), Fraction(1, 10 ** len(b)), len((a + b).lstrip("0")))
    return None


def as_formula(s):
    s = plain_math(s)
    for pattern, name in RELATIONS[:4]:
        s = re.sub(pattern, name, s)
    return s.replace("\\infty", "inf").replace("{", "").replace("}", "")


# --------------------------------------------------------------------------------------------- the numbers

def look_up(numbers, key):
    x = numbers
    for part in key.split("."):
        if isinstance(x, list) and re.fullmatch(r"\d+", part) and int(part) < len(x):
            x = x[int(part)]
        elif isinstance(x, dict) and part in x:
            x = x[part]
        else:
            return None
    return x


def tag_of(numbers, key):
    """own tag of the number, or the tag of the nearest table around it"""
    parts, tag = key.split("."), None
    for i in range(1, len(parts) + 1):
        x = look_up(numbers, ".".join(parts[:i]))
        if isinstance(x, dict) and "tag" in x:
            tag = x["tag"]
    return tag


def exact_value(leaf):
    """(value as a fraction, True when it is exact)"""
    if isinstance(leaf, dict):
        if isinstance(leaf.get("exact"), str):
            return Fraction(leaf["exact"]), True
        v = leaf.get("value")
        if isinstance(v, list) and len(v) == 2 and v[1] == 0:
            v = v[0]
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None, False
        return Fraction(v), isinstance(v, int)
    if isinstance(leaf, bool) or not isinstance(leaf, (int, float)):
        return None, False
    return Fraction(leaf), isinstance(leaf, int)


def compare(key, shown, numbers):
    """None if the printed text agrees with the computed number, otherwise what is wrong"""
    leaf = look_up(numbers, key)
    if leaf is None:
        return "there is no number with this key"
    if isinstance(leaf, dict) and "text" in leaf:
        return None if as_formula(shown) == as_formula(leaf["text"]) else f"printed {shown.strip()}, computed {leaf['text']}"
    value, is_exact = exact_value(leaf)
    if value is None:
        return "this key names a group or a complex number, not one number"
    p = read_number(shown)
    if p is None:
        return f"cannot read the printed number {shown.strip()}"
    computed = str(value) if is_exact and value.denominator < 10 ** 6 else f"{float(value):.12g}"
    wrong = f"printed {shown.strip()}, computed {computed}"
    limit = leaf.get("limit") if isinstance(leaf, dict) else None             # a miss: it carries the limit that was set before the run
    if limit is None and p.relation and isinstance(leaf, dict) and leaf.get("note") == "limit set before the run":
        limit = leaf["value"]                                                 # the limit itself, printed as an inequality
    if limit is not None:
        if not p.relation or p.relation == "~":
            return "this number depends on the rounding of the machine; print the tested limit as an inequality"
        if p.relation not in ("<", "<="):
            return f"the inequality points the wrong way: {shown.strip()}, the limit is from above"
        if abs(p.value / Fraction(limit) - 1) > Fraction(1, 10 ** 9):
            return f"printed limit {shown.strip()}, tested limit {limit:g}"
        if not 0 <= value <= Fraction(limit):
            return f"the computed miss {float(value):g} does not lie between 0 and the limit"
        return None
    if p.relation in ("<", "<=", ">", ">="):
        holds = {"<": value < p.value, "<=": value <= p.value, ">": value > p.value, ">=": value >= p.value}[p.relation]
        if not holds:
            return f"the inequality does not hold: {wrong}"
        if value != 0 and not Fraction(1, 10) <= abs(p.value / value) <= 10:
            return f"the printed limit is off by more than a factor of ten: {wrong}"
        return None
    same = abs(p.value - value) <= abs(value) * Fraction(1, 10 ** 12)          # 0.6 stands for 3/5, although no float is exactly 3/5
    if p.kind == "exact":
        if p.value == value or same and not is_exact:
            return None
        if is_exact or p.unit == 0:
            return wrong
        if p.digits < 2:
            return f"one digit is too few: {wrong}"
        return None if abs(p.value - value) <= p.unit / 2 else wrong
    if p.value == 0 and value != 0:
        return f"printed as zero: {wrong}"
    if (p.value > 0) != (value > 0) and value != 0:
        return f"wrong sign: {wrong}"
    if p.kind == "cut":
        return None if abs(p.value) <= abs(value) < abs(p.value) + p.unit else wrong
    if p.digits < 2 and not same and not key.endswith("error"):               # an uncertainty may have one digit
        return f"one digit is too few: {wrong}"
    slack = p.unit / 2 * (1 + Fraction(1, 10 ** 9))
    return None if abs(p.value - value) <= slack else wrong


# --------------------------------------------------------------------------------------------- numbers without a key

BLANK_ENVIRONMENTS = ("thebibliography", "tikzpicture", "pgfpicture", "axis", "filecontents", "filecontents*", "comment")
# command: how many { } groups after it are no text for the reader
BLANK_COMMANDS = {"label": 1, "ref": 1, "eqref": 1, "cref": 1, "Cref": 1, "autoref": 1, "pageref": 1, "nameref": 1, "cite": 1, "citep": 1, "citet": 1, "citealt": 1, "nocite": 1, "url": 1,
                  "href": 1, "includegraphics": 1, "vspace": 1, "hspace": 1, "setlength": 2, "addtolength": 2, "setcounter": 2, "addtocounter": 2, "rule": 2, "fontsize": 2,
                  "multirow": 2, "multicolumn": 2, "scalebox": 1, "resizebox": 2, "raisebox": 1, "color": 1, "textcolor": 1, "definecolor": 3, "bibliography": 1, "bibliographystyle": 1,
                  "arxiv": 1, "doi": 1, "orcid": 1, "pagestyle": 1, "thispagestyle": 1, "renewcommand": 2, "newcommand": 2, "providecommand": 2, "hypersetup": 1, "tikzset": 1, "pgfplotsset": 1,
                  "parbox": 1, "enlargethispage": 1, "linespread": 1, "bibitem": 1, "hyperref": 0, "cmidrule": 1, "phantom": 1, "hphantom": 1, "vphantom": 1}
UNIT = r"(?:pt|em|ex|cm|mm|in|bp|pc|sp|mu|\\(?:text|line|column|paper)width|\\(?:text|paper)height|\\baselineskip|\\tabcolsep|\\hsize)(?![a-zA-Z])"


def blank(tex, a, b):
    return tex[:a] + re.sub(r"[^\n]", " ", tex[a:b]) + tex[b:]


def text_for_the_reader(tex):
    """the body with everything blanked out that is no statement: tagged numbers, labels, citations, lengths, drawings, bibliography"""
    tex = blank(tex, 0, body_start(tex))
    for _, _, a, b in list(values_in(tex)):
        tex = blank(tex, a, b)
    for env in BLANK_ENVIRONMENTS:
        for m in list(re.finditer(r"\\begin\s*\{" + re.escape(env) + r"\}.*?\\end\s*\{" + re.escape(env) + r"\}", tex, re.S)):
            tex = blank(tex, m.start(), m.end())
    for m in list(re.finditer(r"\\begin\s*\{([a-zA-Z*]+)\}", tex)):          # options and column formats
        i, n = m.end(), {"tabular": 1, "tabular*": 2, "tabularx": 2, "longtable": 1, "minipage": 1, "array": 1, "adjustbox": 1, "wrapfigure": 2}.get(m[1], 0)
        while True:
            j = i
            while j < len(tex) and tex[j] in " \t\n":
                j += 1
            if j < len(tex) and tex[j] == "[" and (n or m[1] in ("figure", "figure*", "table", "table*", "enumerate", "itemize")):
                i = tex.find("]", j) + 1
            elif n and j < len(tex) and tex[j] == "{":
                i, n = argument(tex, j)[1], n - 1
            else:
                break
        tex = blank(tex, m.start(), i)
    for m in list(re.finditer(r"\\([a-zA-Z]+)\*?", tex)):
        if m[1] in BLANK_COMMANDS:
            i, n = m.end(), BLANK_COMMANDS[m[1]]
            while True:
                j = i
                while j < len(tex) and tex[j] in " \t\n":
                    j += 1
                if j < len(tex) and tex[j] in "[(" and (tex[j] == "[" or m[1] == "cmidrule"):
                    i = tex.find("]" if tex[j] == "[" else ")", j) + 1
                elif n and j < len(tex) and tex[j] == "{":
                    i, n = argument(tex, j)[1], n - 1
                else:
                    break
            tex = blank(tex, m.start(), i)
    for pattern in (r"\\\\\s*\[[^\]]*\]", r"-?\d*\.?\d+\s*" + UNIT, r"\b\d{4}\.\d{4,5}(?:v\d+)?\b", r"\b[a-z\-]+(?:\.[A-Z]{2})?/\d{7}(?:v\d+)?\b", r"\b10\.\d{4,}/\S+"):
        for m in list(re.finditer(pattern, tex)):
            tex = blank(tex, m.start(), m.end())
    return tex


def bare_numbers(tex):
    """(text, position) of numbers that need a key and have none"""
    t = text_for_the_reader(tex)
    taken = []

    def new(a, b):
        if any(a < y and x < b for x, y in taken):
            return False
        taken.append((a, b))
        return True
    found = []
    number = r"\d+(?:\.\d+)?"
    for pattern in (rf"(?:{number}\s*(?:\\times|\\cdot)\s*)?10\s*\^\s*(?:\{{\s*-?\s*\d+\s*\}}|-?\d)", r"\\[dt]?frac\s*\{\s*(\d+)\s*\}\s*\{\s*(\d+)\s*\}", r"(?<![\d.^_])(\d+)\s*/\s*(\d+)(?!\d|\.\d)",
                    r"(?<![\d.])\d+\.\d+", r"(?<![\d.,])\d{1,3}(?:(?:,|\{,\}|\\,)\d{3})+(?!\d)", r"(?<![\d.])\d{3,}(?![\d.]*\d)"):
        for m in re.finditer(pattern, t):
            if not new(m.start(), m.end()):
                continue
            if m.lastindex == 2 and max(int(m[1]), int(m[2])) <= 12:
                continue
            if re.fullmatch(r"1[89]\d\d|20[0-2]\d", m[0]) and t[:m.start()][-1:] in tuple(" (~\n[") and not re.match(r"[$^_=]|\\[,;:! ]|\\(times|cdot|pm|mathrm|text|%)", t[m.end():]):          # a year in running text
                continue
            if m[0].isdigit() and re.match(r"\s*(?:\^\s*\{?\s*\\circ|\\degree|\u00b0|degrees)", t[m.end():]):          # a whole angle, chosen by the author
                continue
            found.append((tex[m.start():m.end()], m.start()))
    return sorted(found, key=lambda x: x[1])


# --------------------------------------------------------------------------------------------- tables

def cells_of(row):
    return re.split(r"(?<!\\)&", row)


def unfold(text, command, groups, write):
    """every \\command{..}..{..} becomes what `write` makes of its groups"""
    for m in reversed(list(re.finditer(r"\\" + command + r"(?![a-zA-Z@])", text))):
        parts, i = [], m.end()
        for _ in range(groups):
            part, i = argument(text, i)
            parts.append(part)
        text = text[:m.start()] + write(*parts) + text[i:]
    return text


def flat_matrices(text):
    """a small matrix as [1,1;0,2], so that its & and \\\\ do not cut the table"""
    return re.sub(r"\\begin\s*\{(small|[pbv])?matrix\}(.*?)\\end\s*\{(small|[pbv])?matrix\}",
                  lambda m: "[" + ";".join(",".join(c.strip() for c in row.split("&")) for row in m[2].split("\\\\")) + "]", text, flags=re.S)


def cell_text(cell):
    """a cell as plain words. A printed number stands as <key>, an entry (a, b) with its other side (c, d) as (a,b)|(c,d)"""
    cell = unfold(cell, "val", 2, lambda key, shown: f"<{key.strip()}>")
    cell = unfold(cell, "multicolumn", 3, lambda columns, form, text: text)
    cell = unfold(cell, "entp?", 2, lambda one, other: f"{one}|{other}")
    for macro, tag in TAG_MACROS.items():
        cell = re.sub(re.escape(macro) + r"(?![a-zA-Z])", tag, cell)
    cell = re.sub(r"\\[dt]?frac\s*(?:\{(\d+)\}|(\d))\s*(?:\{(\d+)\}|(\d))", lambda m: f"{m[1] or m[2]}/{m[3] or m[4]}", cell)
    cell = re.sub(r"\\(label|cite\w*)\s*(\[[^\]]*\])?\s*\{[^}]*\}", "", cell)
    cell = re.sub(r"\\(emph|text\w*|math\w+|[bB]igg?[lrm]?|left|right|c?ref)(?![a-zA-Z])\s*", "", cell)
    cell = re.sub(r"\\[,;:! ]|[{}$~]", " ", cell)
    return re.sub(r"\s+", " ", cell).strip()


def written_out(text, numbers):
    """a cell of the list, with every <path> that names an entry or a total of a worked record replaced by its numbers"""
    def one(m):
        x = look_up(numbers, m[1])
        if x is None:
            return f"<{m[1]}: there is nothing with this key>"
        if not isinstance(x, list):
            return m[0]
        return "[" + ";".join(",".join(map(str, r)) for r in x) + "]" if isinstance(x[0], list) else "(" + ",".join(map(str, x)) + ")"
    return re.sub(r"<([^<>\s]+)>", one, text)


def after_format(text, groups):
    """position after the options and the column format with which a table begins"""
    i = 0
    while True:
        while i < len(text) and text[i].isspace():
            i += 1
        if i < len(text) and text[i] == "[":
            i = text.index("]", i) + 1
        elif groups and i < len(text) and text[i] == "{":
            i, groups = argument(text, i)[1], groups - 1
        else:
            return i


def tables_in(tex):
    """{label: dict(place, rows = [dict(cells, keys, raw)], text)}. Headings are rows like all others."""
    out = {}
    for m in re.finditer(r"\\begin\s*\{(table\*?|longtable|sidewaystable)\}(.*?)\\end\s*\{\1\}", tex, re.S):
        inside = m[2]
        name = re.search(r"\\label\s*(?:\[[^\]]*\])?\s*\{(tab:[^}]*)\}", inside)
        name = name[1].strip() if name else f"table without a label, {place_of(tex, m.start())}"
        rows = []
        for g in re.finditer(r"\\begin\s*\{(tabular[x*]?|array)\}(.*?)\\end\s*\{\1\}", flat_matrices(inside), re.S) if m[1] != "longtable" else [m]:
            for raw in re.split(r"\\\\(?:\s*\[[^\]]*\])?|\\tabularnewline", g[2][after_format(g[2], 2 if g[1] in ("tabular*", "tabularx") else 1):]):
                raw = re.sub(r"\\(toprule|midrule|bottomrule|hline|endhead|endfoot|endfirsthead|endlastfoot|addlinespace(\[[^\]]*\])?|cmidrule(\([^)]*\))?\{[^}]*\}|cline\{[^}]*\})", "", raw)
                cells = [cell_text(c) for c in cells_of(raw)]
                if any(cells):
                    rows.append({"cells": cells, "keys": [k for k, *_ in values_in(raw)], "raw": raw})
        if name in out:
            raise ValueError(f"two tables have the label {name}")
        out[name] = {"place": place_of(tex, m.start()), "rows": rows, "text": inside}
    return out


def tags_shown(text):
    shown = {t for m, t in TAG_MACROS.items() if re.search(re.escape(m) + r"(?![a-zA-Z])", text)}
    return shown | {t for t in TAG_MACROS.values() if t in text}


def check_tables(tex, numbers, listed):
    bad, found, compared = [], tables_in(tex), 0

    def squeezed(text):
        return "".join(text.split())
    for name, table in found.items():
        where = f"{table['place']}, {name}"
        used = {tag_of(numbers, k) for row in table["rows"] for k in row["keys"]} - {None}
        for t in sorted(used - tags_shown(table["text"])):
            bad.append(f"{where}: holds {t} numbers and does not say so")
        for row in table["rows"]:
            row_tags = tags_shown(row["raw"])
            if row_tags:
                for t in sorted({tag_of(numbers, k) for k in row["keys"]} - {None} - row_tags):
                    bad.append(f"{where}: the row '{row['cells'][0]}' holds a {t} number and is marked {', '.join(sorted(row_tags))}")
        if name not in listed:
            if any(row["keys"] for row in table["rows"]):                     # a table of words only may be left out
                bad.append(f"{where}: this table is not in the list of tables")
            continue
        compared += 1
        want, have = listed[name], [row["cells"] for row in table["rows"]]
        if len(want) != len(have):
            bad.append(f"{where}: {len(have)} rows, {len(want)} in the list")
        for i, (w, h) in enumerate(zip(want, have), 1):
            if len(w) != len(h):
                bad.append(f"{where}, row {i}: {len(h)} columns, {len(w)} in the list")
            for j, (a, b) in enumerate(zip(w, h), 1):
                if squeezed(written_out(a, numbers)) != squeezed(b):
                    bad.append(f"{where}, row {i}, column {j}: '{b}', in the list '{written_out(a, numbers)}'")
    for name in listed:
        if name not in found:
            bad.append(f"{name}: in the list of tables, not in the paper")
    return bad, compared, len(found) - compared


# --------------------------------------------------------------------------------------------- all together

def check(tex, numbers, plan):
    """returns (list of defects, counts)"""
    bad, start = [], body_start(tex)
    count = {"numbers": 0, "keys": set()}
    for key, shown, a, _ in values_in(tex, start):
        count["numbers"] += 1
        count["keys"].add(key)
        wrong = compare(key, shown, numbers)
        if wrong:
            bad.append(f"{place_of(tex, a)}, {key}: {wrong}")
    allowed = {re.sub(r"\s+", "", x["text"]): x for x in plan.get("numbers_without_key", [])}
    used = set()
    for shown, a in bare_numbers(tex):
        short = re.sub(r"\s+", "", shown)
        if short in allowed:
            used.add(short)
        else:
            around = re.sub(r"\s+", " ", tex[max(start, a - 30):a + 30]).strip()
            bad.append(f"{place_of(tex, a)}: the number {shown} has no key ({around})")
    for short in allowed:
        if short not in used:
            bad.append(f"the number {short} is listed as allowed without a key, but the paper does not print it")
    more, count["tables"], count["tables of words"] = check_tables(tex, numbers, plan.get("tables", {}))
    bad += more
    for key in plan.get("must_print", []):
        if key not in count["keys"]:
            bad.append(f"{key}: the paper has to print this number and does not")
    if not count["numbers"]:
        bad.append("the paper holds no \\val at all")
    count["keys"] = len(count["keys"])
    return bad, count


def list_tables(tex):
    """the tables as they stand, for paper_map.json. Read the result row by row before you use it."""
    return {name: [row["cells"] for row in t["rows"]] for name, t in tables_in(tex).items()}


def as_json(tables):
    """one line for each row"""
    rows = {name: ",\n".join("   " + json.dumps(cells, ensure_ascii=False) for cells in rows) for name, rows in tables.items()}
    return "{\n" + ",\n".join(f"  {json.dumps(name)}: [\n{text}\n  ]" for name, text in rows.items()) + "\n }"


def main(argv=None):
    a = argparse.ArgumentParser(description="Compares the manuscript with the computed numbers.")
    a.add_argument("--paper", default=os.path.join(HERE, "..", "paper", "main.tex"))
    a.add_argument("--numbers", default=os.path.join(HERE, "published", "fixtures.json"))
    a.add_argument("--map", default=os.path.join(HERE, "paper_map.json"))
    a.add_argument("--list-tables", action="store_true", help="print the tables of the manuscript in the form of paper_map.json and stop")
    o = a.parse_args(argv)
    try:
        tex = read_source(o.paper)
        if o.list_tables:
            print(as_json(list_tables(tex)))
            return 0
        with open(o.numbers, encoding="utf-8") as f:
            numbers = json.load(f)
        with open(o.map, encoding="utf-8") as f:
            plan = json.load(f)
        bad, count = check(tex, numbers, plan)
    except (OSError, ValueError) as error:
        print("DEFECT  cannot be read:", error)
        return 1
    for b in bad:
        print("DEFECT ", b)
    print(f"{count['numbers']} printed numbers with {count['keys']} different keys, {count['tables']} tables compared cell by cell"
          + (f", {count['tables of words']} table{'s' * (count['tables of words'] > 1)} of words not compared" if count["tables of words"] else "") + ": " + (f"{len(bad)} DEFECTS" if bad else "all agree with the programs"))
    return 1 if bad else 0


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    sys.exit(main())
