"""Compares the manuscript with the numbers that the programs of this folder produce.

    python3 check_paper.py [--paper ../paper/main.tex] [--numbers published/fixtures.json] [--map paper_map.json]

The manuscript writes every computed number as \\val{key}{printed text}. The key is a path into fixtures.json, the printed text is
what the reader sees: 683/4100, \\frac{683}{4100}, 0.6996, 2.5804, <10^{-13}, 2\\sqrt{2}, \\frac{1}{\\sqrt{2}}, \\sqrt{6}.
This program reads the LaTeX source itself (recursively expanding \\input and \\include files with exact file:line tracking) and reports:

  1. a printed number that disagrees with the computed one at the printed rounding, has the wrong sign, or reverses/mismatches a bound;
  2. a key that does not exist in fixtures.json;
  3. a decimal, power of ten, integer >= 100, or fraction with a number above 12 standing in the text without a key, unless it is a
     year in running text, a whole angle, a TeX length/citation/arXiv/DOI, or listed with a reason in paper_map.json;
  4. a table whose epistemic provenance tags ([Calculated], [Model input / derived bound], [Postulate], [Estimated], [Assumed]) are
     missing or disagree with the provenance tags of the keys printed in that table or row;
  5. when a paper_map.json is supplied (or present beside this script), every table cell by cell, every displayed formula, every
     formula inside theorems/definitions/lemmas/propositions/corollaries/postulates, and every required key in must_print.

Exit code 0 means zero defects, 1 means at least one defect or read error. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
TAG_MACROS = {
    "\\Calc": "[Calculated]",
    "\\Input": "[Model input / derived bound]",
    "\\Post": "[Postulate]",
    "\\Est": "[Estimated]",
    "\\Assumed": "[Assumed]",
}


# --------------------------------------------------------------------------------------------- reading LaTeX

def without_comments(tex):
    """drops everything from an unescaped % to the end of the line, preserving line breaks"""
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


def find_manuscript(folder=HERE):
    """main.tex, or None: in paper/ of a reproduce.py run, or beside the distributed package."""
    own = os.path.join(folder, "paper", "main.tex")
    beside = os.path.join(folder, "..", "paper", "main.tex")
    if os.path.isfile(own):
        return own
    if os.path.isfile(beside) and os.path.isfile(os.path.join(folder, "published", "fixtures.json")):
        return beside
    return None


class Source(str):
    """the expanded text of the manuscript; `places` maps each line index to file:line"""
    places = ()


def lines_of(path, base, seen=()):
    """[text, place] for every line, expanding \\input and \\include with comments removed."""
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
            found = next(
                (p for d in (base, os.path.dirname(path)) for p in (os.path.join(d, name), os.path.join(d, name + ".tex")) if os.path.isfile(p)),
                None,
            )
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
    """the whole manuscript as one expanded text"""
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
    def_prefix = re.compile(
        r"\\(?:(?:long|global|outer|protected)\s*)*(?:def|gdef|edef|xdef|let|(?:(?:re)?new|provide)command\*?|DeclareRobustCommand\*?|(?:New|Renew|Provide)DocumentCommand)\s*\{?\s*$"
    )
    for m in re.finditer(r"\\val(?![a-zA-Z@])", tex):
        if m.start() < start:
            continue
        if def_prefix.search(tex[max(0, m.start() - 80):m.start()]):
            continue
        key, i = argument(tex, m.end())
        shown, j = argument(tex, i)
        yield key.strip(), shown, m.start(), j


# --------------------------------------------------------------------------------------------- printed numbers

class Printed:
    """relation ('', '<', '<=', '>', '>=', '~'), kind ('exact', 'decimal', 'cut'), value as Fraction, unit of last digit, digits"""

    def __init__(self, relation, kind, value, unit, digits):
        self.relation, self.kind, self.value, self.unit, self.digits = relation, kind, value, unit, digits


RELATIONS = [
    (r"\\leqslant|\\leq|\\le(?![a-z])|<=|\u2264", "<="),
    (r"\\geqslant|\\geq|\\ge(?![a-z])|>=|\u2265", ">="),
    (r"\\lt(?![a-z])|<", "<"),
    (r"\\gt(?![a-z])|>", ">"),
    (r"\\approx|\\simeq|\u2248", "~"),
    (r"=", ""),
]


def plain_math(s):
    """strips formatting commands that do not change the mathematical value"""
    s = s.replace("\u2212", "-").replace("$", "").replace("~", " ")
    s = re.sub(r"\\(ensuremath|mathbf|mathrm|mathit|textbf|text|num|boldsymbol|bm)\s*(?=\{)", "", s)
    s = re.sub(r"\\[,;:!> ]", "", s)
    s = re.sub(r"\\(displaystyle|textstyle|left|right|bigl?|bigr|quad|bfseries|mathstrut)(?![a-zA-Z])", "", s)
    s = s.replace("{,}", ",").replace("{-}", "-").replace("{+}", "+")
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"(?<=\d),(?=\d{3}(\D|$))", "", s)
    while s.startswith("{") and s.endswith("}") and argument(s, 0)[1] == len(s):
        s = s[1:-1]
    return s


def read_number(shown):
    """the number that a printed text stands for, or None when it is a closed form or words"""
    s, relation = plain_math(shown), ""
    for pattern, name in RELATIONS:
        m = re.match(pattern, s)
        if m:
            relation, s = name, s[m.end():]
            break
    while s.startswith("{") and s.endswith("}") and argument(s, 0)[1] == len(s):
        s = s[1:-1]
    sign = 1
    if s.startswith(("-", "+")):
        sign = -1 if s[0] == "-" else 1
        s = s[1:]
    if s.startswith(("-", "+")):
        return None
    if s.startswith("{") and s.endswith("}") and argument(s, 0)[1] == len(s):
        s = s[1:-1]
    m = re.fullmatch(r"\\[dt]?frac(?:\{(\d+)\}|(\d))(?:\{(\d+)\}|(\d))", s)
    if m:
        num_s, den_s = m[1] or m[2], m[3] or m[4]
        return Printed(relation, "exact", Fraction(sign * int(num_s), int(den_s)), Fraction(0), 99) if int(den_s) else None
    m = re.fullmatch(r"(\d+)/(\d+)", s)
    if m:
        return Printed(relation, "exact", Fraction(sign * int(m[1]), int(m[2])), Fraction(0), 99) if int(m[2]) else None
    if re.fullmatch(r"\d+", s):
        return Printed(relation, "exact", Fraction(sign * int(s)), Fraction(1), len(s.lstrip("0")))
    m = re.fullmatch(r"(?:(\d*)(?:\.(\d+))?(?:\\times|\\cdot|\u00d7))?10\^(?:\{(-?\d+)\}|(\d))", s)
    if m:
        exp_val = int(m[3] if m[3] is not None else m[4])
        power = Fraction(10) ** exp_val
        if m[1] is None:
            return Printed(relation, "exact", sign * power, Fraction(0), 99)
        a, b = m[1] or "0", m[2] or ""
        return Printed(relation, "decimal", sign * Fraction(int(a + b), 10 ** len(b)) * power, power / 10 ** len(b), len((a + b).lstrip("0")))
    m = re.fullmatch(r"(\d*)\.(\d+)(\\l?dots|\u2026|\.\.\.)?", s)
    if m:
        a, b = m[1] or "0", m[2]
        return Printed(relation, "cut" if m[3] else "decimal", sign * Fraction(int(a + b), 10 ** len(b)), Fraction(1, 10 ** len(b)), len((a + b).lstrip("0")))
    return None


class Unreadable(ValueError):
    pass


def closed_form(shown):
    """Exact or float value of a closed-form expression such as 2\\sqrt{2}, \\frac{1}{\\sqrt{2}}, \\sqrt{6}, \\frac{5-\\sqrt{5}}{8}, 2\\log_2 5."""
    s, at = plain_math(shown), 0

    def times(a, b):
        return a * b

    def over(a, b):
        if b == 0:
            raise Unreadable(shown)
        return a / b

    def see(text):
        return s.startswith(text, at)

    def take(text):
        nonlocal at
        if see(text):
            at += len(text)
            return True
        return False

    def group():
        nonlocal at
        if take("{"):
            x = sum_()
            if not take("}"):
                raise Unreadable(shown)
            return x
        if at < len(s) and s[at].isdigit():
            at += 1
            return Fraction(int(s[at - 1]))
        return atom()

    def atom():
        nonlocal at
        m = re.compile(r"\d+").match(s, at)
        if m:
            at = m.end()
            return Fraction(int(m[0]))
        for open_, close in (("(", ")"), ("{", "}")):
            if take(open_):
                x = sum_()
                if not take(close):
                    raise Unreadable(shown)
                return x
        if take("\\dfrac") or take("\\tfrac") or take("\\frac"):
            a = group()
            return over(a, group())
        if take("\\sqrt"):
            x = group()
            if x <= 0:
                raise Unreadable(shown)
            return math.sqrt(x)
        if take("\\ln"):
            x = group()
            if x <= 0:
                raise Unreadable(shown)
            return math.log(x)
        if take("\\log_2") or take("\\log_{2}"):
            x = group()
            if x <= 0:
                raise Unreadable(shown)
            return math.log2(x)
        if take("\\pi"):
            return math.pi
        raise Unreadable(shown)

    def product():
        sign = 1
        if take("-"):
            sign = -1
        elif take("+"):
            sign = 1
        if at < len(s) and s[at] in "+-":
            raise Unreadable(shown)
        x, divided = atom(), False
        while at < len(s) and s[at] not in "+-)}":
            if take("\\cdot") or take("\\times"):
                x = times(x, atom())
            elif take("/"):
                x, divided = over(x, atom()), True
            elif divided:
                raise Unreadable(shown)
            else:
                x = times(x, atom())
        return sign * x

    def sum_():
        x = product()
        while at < len(s) and s[at] in "+-":
            x = x + product()
        return x

    x = sum_()
    if at != len(s):
        raise Unreadable(shown)
    return x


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
    """own tag of the leaf, or the tag of the nearest table/group around it"""
    parts, tag = key.split("."), None
    for i in range(1, len(parts) + 1):
        x = look_up(numbers, ".".join(parts[:i]))
        if isinstance(x, dict) and "tag" in x:
            tag = x["tag"]
    return tag


def exact_value(leaf):
    """(value as Fraction, True when exact)"""
    if isinstance(leaf, dict):
        e = leaf.get("exact")
        if isinstance(e, str):
            return Fraction(e), True
        v = leaf.get("value")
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
        return "this key names a group, not one number"
    is_bound_leaf = key.endswith(".bound") or (isinstance(leaf, dict) and leaf.get("note") == "a limit that stands in the program")
    is_worst_miss_leaf = isinstance(leaf, dict) and "print the bound" in leaf.get("note", "")
    p = read_number(shown)
    if is_bound_leaf or is_worst_miss_leaf:
        if p is None or p.relation not in ("<", "<=", ">", ">="):
            if is_worst_miss_leaf:
                return "this number depends on the rounding of the machine; print the tested limit as an inequality"
            return f"a tested upper bound must be printed as an inequality (< or <=): {shown.strip()}"
    if p is None:
        try:
            x = closed_form(shown)
        except Unreadable:
            return f"cannot read the printed number {shown.strip()}"
        fx = Fraction(x)
        if value != 0 and (fx > 0) != (value > 0):
            return f"wrong sign: printed {shown.strip()}, computed {float(value):.12g}"
        if is_exact and isinstance(x, Fraction):
            return None if x == value else f"printed {shown.strip()}, computed {value}"
        rel_tol = abs(value) * Fraction(1, 10 ** 12) if value != 0 else Fraction(1, 10 ** 15)
        if abs(fx - value) <= rel_tol:
            return None
        return f"printed {shown.strip()}, computed {float(value):.12g}"
    computed = str(value) if is_exact and value.denominator < 10 ** 6 else f"{float(value):.12g}"
    wrong = f"printed {shown.strip()}, computed {computed}"
    parent = look_up(numbers, key.rsplit(".", 1)[0]) if "." in key else numbers
    limit = parent.get("bound") if isinstance(parent, dict) else None
    if p.relation in ("<", "<=", ">", ">="):
        if key.endswith(".bound") or (limit is not None and key.endswith(".worst_miss")):
            bound = Fraction(limit["value"])
            if p.relation not in ("<", "<="):
                return f"the inequality points the wrong way: {shown.strip()}, the limit is from above"
            if p.value <= 0 or abs(p.value / bound - 1) > Fraction(1, 10 ** 9):
                return f"printed limit {shown.strip()}, tested limit {float(bound):g}"
            miss = parent.get("worst_miss")
            if miss is not None and not Fraction(miss["value"]) < bound:
                return f"the computed miss {miss['value']:g} is not under the limit"
            return None
        holds = {"<": value < p.value, "<=": value <= p.value, ">": value > p.value, ">=": value >= p.value}[p.relation]
        if not holds:
            return f"the inequality does not hold: {wrong}"
        if value != 0 and not Fraction(1, 10) <= abs(p.value / value) <= 10:
            return f"the printed limit is off by more than a factor of ten: {wrong}"
        return None
    same = abs(p.value - value) <= abs(value) * Fraction(1, 10 ** 12)
    if p.kind == "exact":
        if p.value == value or (same and not is_exact):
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
    if p.digits < 2 and not same:
        return f"one digit is too few: {wrong}"
    slack = p.unit / 2 * (1 + Fraction(1, 10 ** 9))
    return None if abs(p.value - value) <= slack else wrong


# --------------------------------------------------------------------------------------------- numbers without a key

BLANK_ENVIRONMENTS = ("thebibliography", "tikzpicture", "pgfpicture", "axis", "filecontents", "filecontents*", "comment")
BLANK_COMMANDS = {
    "label": 1, "ref": 1, "eqref": 1, "cref": 1, "Cref": 1, "autoref": 1, "pageref": 1, "nameref": 1,
    "cite": 1, "citep": 1, "citet": 1, "citealt": 1, "nocite": 1, "url": 1, "href": 1, "includegraphics": 1,
    "vspace": 1, "hspace": 1, "setlength": 2, "addtolength": 2, "setcounter": 2, "addtocounter": 2,
    "rule": 2, "fontsize": 2, "multirow": 2, "multicolumn": 2, "scalebox": 1, "resizebox": 2, "raisebox": 1,
    "color": 1, "textcolor": 1, "definecolor": 3, "bibliography": 1, "bibliographystyle": 1, "arxiv": 1,
    "doi": 1, "orcid": 1, "pagestyle": 1, "thispagestyle": 1, "renewcommand": 2, "newcommand": 2,
    "providecommand": 2, "hypersetup": 1, "tikzset": 1, "pgfplotsset": 1, "parbox": 1, "enlargethispage": 1,
    "linespread": 1, "bibitem": 1, "hyperref": 0, "cmidrule": 1, "phantom": 1, "hphantom": 1, "vphantom": 1,
    "Needspace": 1, "ket": 1, "bra": 1,
}
UNIT = r"(?:pt|em|ex|cm|mm|in|bp|pc|sp|mu|\\(?:text|line|column|paper)width|\\(?:text|paper)height|\\baselineskip|\\tabcolsep|\\hsize)(?![a-zA-Z])"


def blank(tex, a, b):
    return tex[:a] + re.sub(r"[^\n]", " ", tex[a:b]) + tex[b:]


def text_for_the_reader(tex):
    """body with non-statement items blanked out: tagged values, labels, citations, lengths, drawings, bibliography"""
    tex = blank(tex, 0, body_start(tex))
    for _, _, a, b in list(values_in(tex)):
        tex = blank(tex, a, b)
    for env in BLANK_ENVIRONMENTS:
        for m in list(re.finditer(r"\\begin\s*\{" + re.escape(env) + r"\}.*?\\end\s*\{" + re.escape(env) + r"\}", tex, re.S)):
            tex = blank(tex, m.start(), m.end())
    for m in list(re.finditer(r"\\begin\s*\{([a-zA-Z*]+)\}", tex)):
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
    patterns = (
        rf"(?:{number}\s*(?:\\times|\\cdot)\s*)?10\s*\^\s*(?:\{{\s*-?\s*\d+\s*\}}|-?\d)",
        r"\\[dt]?frac\s*(?:\{\s*(\d+)\s*\}|(\d))\s*(?:\{\s*(\d+)\s*\}|(\d))",
        r"(?<![\d.])(\d+)\s*/\s*(\d+)(?!\d|\.\d)",
        r"(?<![\d.])\d+\.\d+",
        r"(?<![A-Za-z\d.])\.\d+",
        r"(?<![\d.,])\d{1,3}(?:(?:,|\{,\}|\\,)\d{3})+(?!\d)",
        r"(?<![\d.])\d{3,}(?![\d.]*\d)",
    )
    for pattern in patterns:
        for m in re.finditer(pattern, t):
            if not new(m.start(), m.end()):
                continue
            parts = [int(x) for x in m.groups() if x]
            if len(parts) == 2 and max(parts) <= 12:
                continue
            if re.fullmatch(r"1[89]\d\d|20[0-2]\d", m[0]) and t[:m.start()][-1:] in tuple(" (~\n[") and not re.match(r"[$^_=]|\\[,;:! ]|\\(times|cdot|pm|mathrm|text|%)", t[m.end():]):
                continue
            if m[0].isdigit() and re.match(r"\s*(?:\^\s*\{?\s*\\circ|\\degree|\u00b0|degrees)", t[m.end():]):
                continue
            found.append((tex[m.start():m.end()], m.start()))
    return sorted(found, key=lambda x: x[1])


# --------------------------------------------------------------------------------------------- tables

def name_by_place(tex, i, taken):
    before = re.findall(r"\\label\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}", tex[:i])
    name, n = "after " + (before[-1] if before else "the beginning"), 1
    while (name if n == 1 else f"{name}, {n}") in taken:
        n += 1
    return name if n == 1 else f"{name}, {n}"


def cells_of(row):
    return re.split(r"(?<!\\)&", row)


def unfold(text, command, groups, write):
    for m in reversed(list(re.finditer(r"\\" + command + r"(?![a-zA-Z@])", text))):
        parts, i = [], m.end()
        for _ in range(groups):
            part, i = argument(text, i)
            parts.append(part)
        text = text[:m.start()] + write(*parts) + text[i:]
    return text


def flat_matrices(text):
    return re.sub(
        r"\\begin\s*\{((?:small|[pbvBV])?matrix)\}(.*?)\\end\s*\{\1\}",
        lambda m: "[" + ";".join(",".join(c.strip() for c in row.split("&")) for row in m[2].split("\\\\")) + "]",
        text,
        flags=re.S,
    )


def cell_text(cell):
    cell = unfold(cell, "val", 2, lambda key, shown: f"<{key.strip()}>")
    cell = unfold(cell, "multicolumn", 3, lambda columns, form, text: text)
    for macro, tag in TAG_MACROS.items():
        cell = re.sub(re.escape(macro) + r"(?![a-zA-Z])", tag, cell)
    cell = re.sub(r"\\[dt]?frac\s*(?:\{(\d+)\}|(\d))\s*(?:\{(\d+)\}|(\d))", lambda m: f"{m[1] or m[2]}/{m[3] or m[4]}", cell)
    cell = re.sub(r"\\(label|cite\w*)\s*(\[[^\]]*\])?\s*\{[^}]*\}", "", cell)
    cell = re.sub(r"\\(emph|text\w*|math\w+|[bB]igg?[lrm]?|left|right|c?ref)(?![a-zA-Z])\s*", "", cell)
    cell = re.sub(r"\\[,;:! ]|[{}$~]", " ", cell)
    return re.sub(r"\s+", " ", cell).strip()


def after_format(text, groups):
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


def caption_text(raw):
    """Normalizes a table caption while unfolding \\val to <key> and expanding provenance tags verbatim in place."""
    text = unfold(raw, "val", 2, lambda key, shown: f"<{key.strip()}>")
    for macro, tag in TAG_MACROS.items():
        text = re.sub(re.escape(macro) + r"(?![a-zA-Z])", tag, text)
    return re.sub(r"\s+", " ", text).strip()


def extract_caption(inside):
    m = re.search(r"\\caption(?:\s*\[[^\]]*\])?\s*\{", inside)
    if not m:
        return ""
    body, _ = argument(inside, m.end() - 1)
    return caption_text(body)


def tables_in(tex):
    out = {}
    for m in re.finditer(r"\\begin\s*\{(table\*?|longtable|sidewaystable|tabular[x*]?)\}.*?\\end\s*\{\1\}", tex, re.S):
        if m.start() < body_start(tex):
            continue
        inside = m[0] if m[1].startswith("tabular") else m[0][m[0].index("}") + 1:m[0].rindex("\\end")]
        name = re.search(r"\\label\s*(?:\[[^\]]*\])?\s*\{(tab:[^}]*)\}", inside)
        name = name[1].strip() if name else name_by_place(tex, m.start(), out)
        rows = []
        for g in re.finditer(r"\\begin\s*\{(tabular[x*]?|array)\}(.*?)\\end\s*\{\1\}", flat_matrices(inside), re.S) if m[1] != "longtable" else [("", m[1], inside)]:
            for raw in re.split(r"\\\\(?:\s*\[[^\]]*\])?|\\tabularnewline", g[2][after_format(g[2], 2 if g[1] in ("tabular*", "tabularx") else 1):]):
                raw = re.sub(r"\\(toprule|midrule|bottomrule|hline|endhead|endfoot|endfirsthead|endlastfoot|addlinespace(\[[^\]]*\])?|cmidrule(\([^)]*\))?\{[^}]*\}|cline\{[^}]*\})", "", raw)
                raw_cells = cells_of(raw)
                cells = [cell_text(c) for c in raw_cells]
                if any(cells):
                    rows.append({
                        "cells": cells,
                        "keys": [k for k, *_ in values_in(raw)],
                        "cell_keys": [[k for k, *_ in values_in(c)] for c in raw_cells],
                        "raw": raw,
                    })
        if name in out:
            raise ValueError(f"two tables have the label {name}")
        out[name] = {"place": place_of(tex, m.start()), "rows": rows, "text": inside, "caption": extract_caption(inside)}
    return out


# --------------------------------------------------------------------------------------------- formulas

DISPLAY = re.compile(r"\\begin\s*\{((?:equation|align|alignat|flalign|gather|multline|eqnarray|displaymath)\*?)\}(.*?)\\end\s*\{\1\}|(?<!\\)\\\[(.*?)\\\]|(?<!\\)\$\$(.*?)\$\$", re.S)
STATEMENT = re.compile(r"\\begin\s*\{(theorem|lemma|proposition|corollary|definition|postulate)\}(.*?)\\end\s*\{\1\}", re.S)


def bare_formula(text):
    text = unfold(text, "val", 2, lambda key, shown: f"<{key.strip()}>")
    text = flat_matrices(text)
    text = re.sub(r"\\label\s*\{[^}]*\}|\\(?:nonumber|notag|displaystyle|textstyle|quad|qquad|left|right|[bB]igg?[lrm]?)(?![a-zA-Z])|\\\\\s*(?:\[[^\]]*\])?|\\[,;:! ]", " ", text)
    text = re.sub(r"(\\[a-zA-Z]+)[\s&~]+(?=[a-zA-Z])", "\\1\0", text)
    return re.sub(r"[.,;]$", "", re.sub(r"[\s&~]+", "", text).replace("\0", " "))


def formulas_in(tex):
    out = {}
    for m in DISPLAY.finditer(tex, body_start(tex)):
        inside = m[2] or m[3] or m[4] or ""
        names = re.findall(r"\\label\s*\{([^}]*)\}", inside)
        if not names:
            names = [name_by_place(tex, m.start(), out)]
        for name in names:
            if name in out:
                raise ValueError(f"two formulas have the label {name}")
            out[name] = {"place": place_of(tex, m.start()), "text": bare_formula(inside)}
    return out


def statements_in(tex):
    out = {}
    for m in STATEMENT.finditer(tex, body_start(tex)):
        inside = DISPLAY.sub(" ", m[2])
        name = re.search(r"\\label\s*\{([^}]*)\}", inside)
        name = name[1] if name else f"{m[1]} without a label, {place_of(tex, m.start())}"
        if name in out:
            raise ValueError(f"two statements have the label {name}")
        symbols = [bare_formula(x) for pair in re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$|\\\((.+?)\\\)", inside, re.S) for x in pair if x]
        out[name] = {"place": place_of(tex, m.start()), "text": symbols}
    return out


def check_formulas(tex, plan):
    bad, count = [], 0
    for what, found, listed in (("formula", formulas_in(tex), plan.get("formulas", {})), ("statement", statements_in(tex), plan.get("statements", {}))):
        count += len(found)
        for name, f in found.items():
            if name not in listed:
                bad.append(f"{f['place']}, {name}: this {what} is not in the list")
            elif f["text"] != listed[name]:
                have, want = (f["text"], listed[name]) if what == "formula" else (" | ".join(x) for x in (f["text"], listed[name]))
                i = next((i for i, (a, b) in enumerate(zip(have, want)) if a != b), min(len(have), len(want)))
                bad.append(f"{f['place']}, {name}: another formula, ...{have[max(0, i - 12):i + 40]}..., in the list ...{want[max(0, i - 12):i + 40]}...")
        bad += [f"{name}: in the list of {what}s, not in the paper" for name in listed if name not in found]
    return bad, count


def tags_shown(text):
    shown = {t for m, t in TAG_MACROS.items() if re.search(re.escape(m) + r"(?![a-zA-Z])", text)}
    return shown | {t for t in TAG_MACROS.values() if t in text}


def table_col_tags(table, numbers):
    ncols = max((len(row["cell_keys"]) for row in table["rows"]), default=0)
    out = []
    for j in range(ncols):
        tags = sorted({tag_of(numbers, k) for row in table["rows"] if j < len(row["cell_keys"]) for k in row["cell_keys"][j]} - {None})
        out.append(tags)
    return out


def check_tables(tex, numbers, listed, strict=False, listed_captions=None, listed_col_tags=None):
    bad, found = [], tables_in(tex)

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
        if listed_captions is not None:
            if name in listed_captions:
                if table["caption"] != listed_captions[name]:
                    bad.append(f"{where}: table caption altered (got '{table['caption']}', expected '{listed_captions[name]}')")
            elif strict and table["caption"]:
                bad.append(f"{where}: table caption is not in the list of table_captions")
        if listed_col_tags is not None:
            actual_ct = table_col_tags(table, numbers)
            if name in listed_col_tags:
                if actual_ct != listed_col_tags[name]:
                    bad.append(f"{where}: column provenance tags changed (got {actual_ct}, expected {listed_col_tags[name]})")
            elif strict and any(actual_ct):
                bad.append(f"{where}: table column tags missing from table_column_tags")
        if listed is None:
            continue
        if name not in listed:
            if strict or any(row["keys"] or "$" in row["raw"] for row in table["rows"]):
                bad.append(f"{where}: this table is not in the list of tables")
            continue
        want, have = listed[name], [row["cells"] for row in table["rows"]]
        if len(want) != len(have):
            bad.append(f"{where}: {len(have)} rows, {len(want)} in the list")
        for i, (w, h) in enumerate(zip(want, have), 1):
            if len(w) != len(h):
                bad.append(f"{where}, row {i}: {len(h)} columns, {len(w)} in the list")
            for j, (a, b) in enumerate(zip(w, h), 1):
                if squeezed(a) != squeezed(b):
                    bad.append(f"{where}, row {i}, column {j}: '{b}', in the list '{a}'")
    if listed is not None:
        for name in listed:
            if name not in found:
                bad.append(f"{name}: in the list of tables, not in the paper")
    if listed_captions is not None:
        for name in listed_captions:
            if name not in found:
                bad.append(f"{name}: in the list of table_captions, not in the paper")
    if listed_col_tags is not None:
        for name in listed_col_tags:
            if name not in found:
                bad.append(f"{name}: in the list of table_column_tags, not in the paper")
    return bad, len(found)


def _strip_benign_tag_wrappers(body):
    """Strips only benign TeX size/font wrappers and braces from a provenance-tag macro body."""
    cleaned = re.sub(
        r"\\(?:small|footnotesize|scriptsize|tiny|normalsize|textup|textrm|textnormal|mathrm|mbox)(?![a-zA-Z@])\s*",
        "",
        body,
    )
    cleaned = cleaned.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", cleaned).strip()


def check_preamble_macros(tex):
    """Enforces unique, untampered preamble declarations of \\val and provenance-tag macros
    in the supported LaTeX subset, rejecting dynamic TeX metaprogramming (\\csname, \\catcode,
    \\string, \\meaning), redefinitions (\\def, \\gdef, \\edef, \\xdef, \\let, \\renewcommand, etc.),
    and tampered macro bodies (such as \\phantom disguises)."""
    start = body_start(tex)
    if start == 0:
        return []
    preamble, body = tex[:start], tex[start:]
    bad = []
    # Reject dynamic control-sequence construction / catcode tampering anywhere in source
    for m in re.finditer(r"\\(csname|catcode|string|meaning)(?![a-zA-Z@])", tex):
        bad.append(f"{place_of(tex, m.start())}: unsupported TeX primitive \\{m[1]} not allowed in checked manuscript subset")
    protected_names = r"(?:val|Calc|Input|Post|Est|Assumed)"
    # Reject TeX primitive / redefining forms anywhere in preamble or body
    for m in re.finditer(
        r"\\(?:(?:long|global|outer|protected)\s*)*(?:def|gdef|edef|xdef|let|renewcommand\*?|DeclareRobustCommand\*?|NewDocumentCommand|RenewDocumentCommand|ProvideDocumentCommand)\s*\{?\\("
        + protected_names
        + r")\}?(?![a-zA-Z@])",
        tex,
    ):
        bad.append(f"{place_of(tex, m.start())}: forbidden redefinition or primitive definition of \\{m[1]}")
    # Reject any \newcommand or \providecommand of protected macros inside the document body
    for m in re.finditer(r"\\(?:new|provide)command\*?\s*\{?\\(" + protected_names + r")\}?(?![a-zA-Z@])", body):
        bad.append(f"{place_of(tex, start + m.start())}: macro \\{m[1]} may not be declared inside the document body")
    # Require exactly one clean \newcommand{\val}[2]{#2} (or \providecommand) in the preamble
    val_defs = list(re.finditer(r"\\(?:new|provide)command\*?\s*\{?\\val\}?\s*\[(\d+)\]\s*\{", preamble))
    if not val_defs:
        bad.append("preamble: \\val macro declaration missing (must declare \\newcommand{\\val}[2]{#2})")
    elif len(val_defs) > 1:
        bad.append(f"preamble: duplicate \\val macro declarations ({len(val_defs)} found)")
    for m in val_defs:
        val_body, _ = argument(preamble, m.end() - 1)
        if m[1] != "2" or re.sub(r"\s+", "", val_body) != "#2":
            bad.append(f"{place_of(tex, m.start())}: \\val macro definition tampered (got [{m[1]}]{{{val_body}}}, expected [2]{{#2}})")
    # Check provenance macros: unique and exact body (after benign size/font wrappers only), required when used
    for macro, expected_tag in TAG_MACROS.items():
        pat = re.compile(r"\\(?:new|provide)command\*?\s*\{?" + re.escape(macro) + r"\}?\s*\{")
        defs = list(pat.finditer(preamble))
        if len(defs) > 1:
            bad.append(f"preamble: duplicate {macro} macro declarations ({len(defs)} found)")
        if not defs and re.search(re.escape(macro) + r"(?![a-zA-Z@])", body):
            bad.append(f"preamble: {macro} is used in the document but its declaration is missing")
        for m in defs:
            m_body, _ = argument(preamble, m.end() - 1)
            if _strip_benign_tag_wrappers(m_body) != expected_tag:
                bad.append(f"{place_of(tex, m.start())}: {macro} macro definition tampered (got {{{m_body}}}, expected exact {expected_tag})")
    return bad


def check_exact_snippets(tex, snippets):
    """Checks required verbatim prose/postulate snippets (whitespace-normalized) in the document body."""
    body = re.sub(r"\s+", " ", tex[body_start(tex):])
    bad = []
    for item in snippets:
        want = re.sub(r"\s+", " ", item["text"]).strip()
        if want not in body:
            bad.append(f"required snippet '{item['name']}' missing or altered: {want[:80]}")
    return bad


# --------------------------------------------------------------------------------------------- all together

def check(tex, numbers, plan=None):
    """returns (list of defects, counts). If plan is None, checks preamble macros, all \\val keys, bare numbers, and table provenance tags."""
    bad, start = check_preamble_macros(tex), body_start(tex)
    count = {"numbers": 0, "keys": set(), "tables": 0, "formulas": 0}
    for key, shown, a, _ in values_in(tex, start):
        count["numbers"] += 1
        count["keys"].add(key)
        raw_prefix = tex[max(start, a - 60):a]
        norm_prefix = re.sub(r"(?:\\(?:[,;:!> ]|q?quad(?![a-zA-Z]))|~|\{\}|\s)+$", "", raw_prefix)
        m_neg = re.search(r"(?<!-)[-\u2212]$", norm_prefix)
        if m_neg:
            before_m = norm_prefix[:m_neg.start()].rstrip()
            has_gap_before = len(norm_prefix[:m_neg.start()]) > len(before_m)
            has_gap_after = len(raw_prefix) > len(norm_prefix)
            is_binary_sub = (
                bool(re.search(r"(?:[0-9)\]}]|(?<![A-Za-z\\])[A-Za-z])$", before_m))
                and not re.search(r"\b(?:a|to|from|is|of|at|by|as|in|or|and)\s*$", before_m, re.I)
                and not (has_gap_before and not has_gap_after and before_m[-1:].isalpha())
            )
            if not is_binary_sub:
                bad.append(f"{place_of(tex, a)}, {key}: stray unary minus immediately before \\val")
        wrong = compare(key, shown, numbers)
        if wrong:
            bad.append(f"{place_of(tex, a)}, {key}: {wrong}")
    allowed = {re.sub(r"\s+", "", x["text"]): x for x in (plan.get("numbers_without_key", []) if plan else [])}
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
    more, n = check_tables(
        tex,
        numbers,
        plan.get("tables", {}) if plan is not None else None,
        strict=bool(plan.get("strict_structure")) if plan else False,
        listed_captions=plan.get("table_captions") if plan is not None else None,
        listed_col_tags=plan.get("table_column_tags") if plan is not None else None,
    )
    bad += more
    count["tables"] = n
    if plan is not None:
        more, count["formulas"] = check_formulas(tex, plan)
        bad += more
        bad += check_exact_snippets(tex, plan.get("exact_snippets", []))
        if "key_tags" in plan:
            kt = plan["key_tags"]
            strict_kt = bool(plan.get("strict_structure"))
            for k in sorted(count["keys"]):
                if k not in kt:
                    if strict_kt:
                        bad.append(f"{k}: printed key is missing from key_tags")
                elif tag_of(numbers, k) != kt[k]:
                    bad.append(f"{k}: provenance tag mismatch (got {tag_of(numbers, k)}, expected {kt[k]})")
            for k, want_tag in kt.items():
                if k not in count["keys"] and tag_of(numbers, k) != want_tag:
                    bad.append(f"{k}: provenance tag mismatch (got {tag_of(numbers, k)}, expected {want_tag})")
        for key in plan.get("must_print", []):
            if key not in count["keys"]:
                bad.append(f"{key}: the paper has to print this number and does not")
    if not count["numbers"]:
        bad.append("the paper holds no \\val at all")
    count["keys"] = len(count["keys"])
    return bad, count


def listing(tex, numbers=None):
    tabs = tables_in(tex)
    out = {
        "tables": {name: [row["cells"] for row in t["rows"]] for name, t in tabs.items()},
        "table_captions": {name: t["caption"] for name, t in tabs.items() if t["caption"]},
        "formulas": {name: f["text"] for name, f in formulas_in(tex).items()},
        "statements": {name: s["text"] for name, s in statements_in(tex).items()},
    }
    if numbers is not None:
        out["table_column_tags"] = {name: table_col_tags(t, numbers) for name, t in tabs.items() if any(table_col_tags(t, numbers))}
        keys = sorted({k for k, *_ in values_in(tex, body_start(tex))})
        out["key_tags"] = {k: tag_of(numbers, k) for k in keys if tag_of(numbers, k) is not None}
    return out


def as_json(plan):
    line = lambda x: json.dumps(x, ensure_ascii=False)
    tables = ",\n".join(
        f"  {line(name)}: [\n" + ",\n".join("   " + line(cells) for cells in rows) + "\n  ]"
        for name, rows in plan["tables"].items()
    )
    parts = [f' "tables": {{\n{tables}\n }}'] + [
        f' "{k}": {{\n' + ",\n".join(f"  {line(name)}: {line(x)}" for name, x in plan[k].items()) + "\n }"
        for k in ("table_captions", "formulas", "statements")
    ]
    return ",\n".join(parts)


def main(argv=None):
    a = argparse.ArgumentParser(description="Compares the manuscript with the computed numbers.")
    a.add_argument("--paper", default=find_manuscript() or os.path.join(HERE, "..", "paper", "main.tex"))
    a.add_argument("--numbers", default=os.path.join(HERE, "published", "fixtures.json"))
    a.add_argument("--map", default=None, help="JSON map of tables, formulas, statements, and must_print keys")
    a.add_argument("--list", action="store_true", help="print the tables and formulas of the manuscript as JSON and stop")
    o = a.parse_args(argv)
    try:
        tex = read_source(o.paper)
        if o.list:
            print("{\n" + as_json(listing(tex)) + "\n}")
            return 0
        with open(o.numbers, encoding="utf-8") as f:
            numbers = json.load(f)
        map_path = o.map
        if map_path is None:
            default_map = os.path.join(HERE, "paper_map.json")
            if os.path.isfile(default_map):
                map_path = default_map
        plan = None
        if map_path is not None:
            with open(map_path, encoding="utf-8") as f:
                plan = json.load(f)
        bad, count = check(tex, numbers, plan)
    except (OSError, ValueError) as error:
        print("DEFECT  cannot be read:", error)
        return 1
    for b in bad:
        print("DEFECT ", b)
    if bad:
        print(f"{len(bad)} DEFECTS in {count['numbers']} printed numbers, {count['tables']} tables, {count['formulas']} formulas and statements")
    elif plan is not None:
        print(
            f"{count['numbers']} printed numbers with {count['keys']} different keys agree with the computed ones; "
            f"{count['tables']} tables and {count['formulas']} formulas and statements match the map"
        )
    else:
        print(
            f"{count['numbers']} printed numbers with {count['keys']} different keys agree with the computed ones "
            f"across {count['tables']} tables (provenance tags verified; no paper_map.json supplied)"
        )
    return 1 if bad else 0


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    sys.exit(main())
