"""Compares the manuscript with the numbers that the programs of this folder produce.

    python3 check_paper.py [--paper ../paper/main.tex] [--numbers published/fixtures.json] [--map paper_map.json]

The manuscript writes every computed number as \\val{key}{printed text}. The key is a path into fixtures.json, the printed text is
what the reader sees: 25/12, \\frac{25}{12}, 2.0833, 2.1225\\times10^{-6}, <10^{-14}, 3\\sqrt{3}, 2\\pi i, \\frac{40+9i}{41}. The two parts of
a complex number also have keys of their own, key.re and key.im. This program reads the LaTeX source itself and reports, with file
and line,

  1. a printed number that is not the computed one at the printed rounding, with the wrong sign, or with an inequality the
     wrong way round or looser than the limit that was tested;
  2. a key that does not exist;
  3. a decimal, a power of ten, a whole number above 99 or a fraction with a number above 12 that stands in the text without a key,
     unless it is a year in running text or a whole angle, or paper_map.json lists it with a reason. Smaller whole numbers and
     fractions without a key are not looked at, outside of tables, displayed formulas and theorems;
  4. a table that is not the one listed in paper_map.json, cell by cell: headings, words and the keys of the numbers;
  5. a table that does not show where its numbers come from: [Calculated], [Model input], [Estimated], [Assumed];
  6. a displayed formula, or a formula in the text of a theorem or a definition, that is not, sign for sign, the one listed in
     paper_map.json. This notices a change. It does not say that the formula is true: for that the formulas are typed a second time
     in tests/test_formulas.py, each beside its label, and tried on random numbers. The words of the theorems are not compared;
  7. a number that the paper has to print and does not.

It ends with exit code 1 if it finds anything. Standard library only.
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


def find_manuscript(folder=HERE):
    """main.tex, or None: in the folder paper/ of a run of reproduce.py, or beside this package as it is distributed. A run without the
    paper has no folder published/, and finds nothing outside itself."""
    own, beside = os.path.join(folder, "paper", "main.tex"), os.path.join(folder, "..", "paper", "main.tex")
    if os.path.isfile(own):
        return own
    return beside if os.path.isfile(beside) and os.path.isfile(os.path.join(folder, "published", "fixtures.json")) else None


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
    s = s.replace("{,}", ",").replace("{-}", "-").replace("{+}", "+")
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"(?<=\d),(?=\d{3}(\D|$))", "", s)                         # a comma between thousands, and only there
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


class Unreadable(ValueError):
    pass


def closed_form(shown):
    """The value of a printed number without decimals, as (real part, imaginary part): \\frac{40+9i}{41}, 3\\sqrt{3}, -2\\ln 2, 2\\pi i.
    Fractions stay exact, roots, logarithms and pi become floats."""
    s, at = plain_math(shown), 0

    def times(a, b):
        return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]

    def over(a, b):
        if b[1] != 0 or b[0] == 0:
            raise Unreadable(shown)
        return a[0] / b[0], a[1] / b[0]

    def see(text):
        return s.startswith(text, at)

    def take(text):
        nonlocal at
        if see(text):
            at += len(text)
            return True
        return False

    def group():
        """what stands in { }, or the single digit or letter after a command"""
        nonlocal at
        if take("{"):
            x = sum_()
            if not take("}"):
                raise Unreadable(shown)
            return x
        if at < len(s) and (s[at].isdigit() or s[at] == "i"):
            at += 1
            return (Fraction(0), Fraction(1)) if s[at - 1] == "i" else (Fraction(int(s[at - 1])), Fraction(0))
        return atom()

    def atom():
        nonlocal at
        m = re.compile(r"\d+").match(s, at)
        if m:
            at = m.end()
            return Fraction(int(m[0])), Fraction(0)
        for open_, close in (("(", ")"), ("{", "}")):
            if take(open_):
                x = sum_()
                if not take(close):
                    raise Unreadable(shown)
                return x
        if take("\\dfrac") or take("\\tfrac") or take("\\frac"):
            a = group()
            return over(a, group())
        if take("\\sqrt") or take("\\ln"):
            root = s[at - 1] == "t"
            x = group()
            if x[1] != 0 or x[0] <= 0:
                raise Unreadable(shown)
            return (math.sqrt(x[0]) if root else math.log(x[0])), Fraction(0)
        if take("\\pi"):
            return math.pi, Fraction(0)
        if see("i") and not re.compile(r"i[a-zA-Z]").match(s, at):
            at += 1
            return Fraction(0), Fraction(1)
        raise Unreadable(shown)

    def product():
        sign = 1
        while take("-") or take("+"):
            sign *= -1 if s[at - 1] == "-" else 1
        x, divided = atom(), False
        while at < len(s) and s[at] not in "+-)}":
            if take("\\cdot") or take("\\times"):
                x = times(x, atom())
            elif take("/"):
                x, divided = over(x, atom()), True
            elif divided and not see("i"):                                # 1/2\\pi can be read in two ways
                raise Unreadable(shown)
            else:
                x = times(x, atom())
        return sign * x[0], sign * x[1]

    def sum_():
        x = product()
        while at < len(s) and s[at] in "+-":
            y = product()
            x = x[0] + y[0], x[1] + y[1]
        return x
    x = sum_()
    if at != len(s):
        raise Unreadable(shown)
    return x


def two_parts(shown):
    """the printed texts of the real and the imaginary part of a complex number with decimals, 0.9756+0.2195i"""
    s = plain_math(shown).replace("{i}", "i")
    terms = re.findall(r"[+-]?[^+-]+(?:\^\{-\d+\})?", s)
    if not 1 <= len(terms) <= 2 or "".join(terms) != s:
        return None
    parts = {"re": "0", "im": "0"}
    for t in terms:
        name = "im" if t.endswith("i") else "re"
        if parts[name] != "0":
            return None
        parts[name] = (t[:-1] if name == "im" else t).lstrip("+")
        if name == "im" and parts[name] in ("", "-"):
            parts[name] += "1"
    return parts


def as_formula(s):
    s = plain_math(s)
    for pattern, name in RELATIONS[:4]:
        s = re.sub(pattern, name, s)
    return s.replace("\\infty", "inf").replace("{", "").replace("}", "")


# --------------------------------------------------------------------------------------------- the numbers

def part_of(leaf, which):
    """the real or the imaginary part of a complex number as a leaf of its own"""
    d = {k: v for k, v in leaf.items() if k not in ("value", "exact")}
    d["value"] = leaf["value"][which]
    if isinstance(leaf.get("exact"), list):
        d["exact"] = leaf["exact"][which]
    return d


def look_up(numbers, key):
    x = numbers
    for part in key.split("."):
        if isinstance(x, list) and re.fullmatch(r"\d+", part) and int(part) < len(x):
            x = x[int(part)]
        elif part in ("re", "im") and isinstance(x, dict) and isinstance(x.get("value"), list):
            x = part_of(x, ("re", "im").index(part))
        elif part in ("re", "im") and isinstance(x, list) and len(x) == 2 and not any(isinstance(y, (list, str)) for y in x):
            x = x[("re", "im").index(part)]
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
        e = leaf.get("exact")
        if isinstance(e, list) and Fraction(e[1]) == 0:                   # a complex number that is real
            e = e[0]
        if isinstance(e, str):
            return Fraction(e), True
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
        if isinstance(leaf, dict) and isinstance(leaf.get("value"), list):
            return compare_complex(leaf, shown)
        return "this key names a group, not one number"
    p = read_number(shown)
    if p is None:
        try:
            x = closed_form(shown)
        except Unreadable:
            return f"cannot read the printed number {shown.strip()}"
        if x[1] == 0 and abs(Fraction(x[0]) - value) <= abs(value) * Fraction(1, 10 ** 12) and not (is_exact and isinstance(x[0], Fraction) and x[0] != value):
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
            if abs(p.value / bound - 1) > Fraction(1, 10 ** 9):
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
    if isinstance(leaf, dict) and "print the bound" in leaf.get("note", ""):
        return "this number depends on the rounding of the machine; print the tested limit as an inequality"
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


def compare_complex(leaf, shown):
    """the same for a complex number that is printed as a whole"""
    a, b = leaf["value"]
    computed = "computed " + (f"{leaf['exact'][0]} + ({leaf['exact'][1]}) i" if isinstance(leaf.get("exact"), list) else f"{a:.12g} + ({b:.12g}) i")
    if "." in shown:
        parts = two_parts(shown)
        if parts is None:
            return f"cannot read the printed number {shown.strip()}"
        wrong = [w for k, name in enumerate(("re", "im")) if (w := compare("x", parts[name], {"x": part_of(leaf, k)}))]
        return f"printed {shown.strip()}, {computed}" if wrong else None
    try:
        x = closed_form(shown)
    except Unreadable:
        return f"cannot read the printed number {shown.strip()}"
    if isinstance(leaf.get("exact"), list) and all(isinstance(v, Fraction) for v in x):
        same = [Fraction(v) for v in leaf["exact"]] == list(x)
    else:
        same = math.hypot(x[0] - a, x[1] - b) <= 1e-12 * math.hypot(a, b)
    return None if same else f"printed {shown.strip()}, {computed}"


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


COMPLEX = r"(?:[\d\s+\-i]|\\,|\\mathrm\{i\})"                                  # what 40 + 9 i is made of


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
    for pattern in (rf"(?:{number}\s*(?:\\times|\\cdot)\s*)?10\s*\^\s*(?:\{{\s*-?\s*\d+\s*\}}|-?\d)", r"\\[dt]?frac\s*(?:\{\s*(\d+)\s*\}|(\d))\s*(?:\{\s*(\d+)\s*\}|(\d))", r"(?<![\d.])(\d+)\s*/\s*(\d+)(?!\d|\.\d)",
                    rf"\\[dt]?frac\s*\{{{COMPLEX}*\d\d{COMPLEX}*\}}\s*\{{\s*\d+\s*\}}", rf"\({COMPLEX}*\d{COMPLEX}*\)\s*/\s*\d\d+",
                    r"(?<![\d.])\d+\.\d+", r"(?<![\d.,])\d{1,3}(?:(?:,|\{,\}|\\,)\d{3})+(?!\d)", r"(?<![\d.])\d{3,}(?![\d.]*\d)"):
        for m in re.finditer(pattern, t):
            if not new(m.start(), m.end()):
                continue
            parts = [int(x) for x in m.groups() if x]
            if len(parts) == 2 and max(parts) <= 12:                              # a small fraction
                continue
            if re.fullmatch(r"1[89]\d\d|20[0-2]\d", m[0]) and t[:m.start()][-1:] in tuple(" (~\n[") and not re.match(r"[$^_=]|\\[,;:! ]|\\(times|cdot|pm|mathrm|text|%)", t[m.end():]):          # a year in running text
                continue
            if m[0].isdigit() and re.match(r"\s*(?:\^\s*\{?\s*\\circ|\\degree|\u00b0|degrees)", t[m.end():]):          # a whole angle, chosen by the author
                continue
            found.append((tex[m.start():m.end()], m.start()))
    return sorted(found, key=lambda x: x[1])


# --------------------------------------------------------------------------------------------- tables

def name_by_place(tex, i, taken):
    """a name for something without a label: 'after' the last label before it, and a number if there are several"""
    before = re.findall(r"\\label\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}", tex[:i])
    name, n = "after " + (before[-1] if before else "the beginning"), 1
    while (name if n == 1 else f"{name}, {n}") in taken:
        n += 1
    return name if n == 1 else f"{name}, {n}"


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
    """a cell as plain words. A printed number stands as <key>"""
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
    """{label: dict(place, rows = [dict(cells, keys, raw)], text)}. Headings are rows like all others. A table without a label, and one that
    stands in the text by itself, is named after the last label before it."""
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
                cells = [cell_text(c) for c in cells_of(raw)]
                if any(cells):
                    rows.append({"cells": cells, "keys": [k for k, *_ in values_in(raw)], "raw": raw})
        if name in out:
            raise ValueError(f"two tables have the label {name}")
        out[name] = {"place": place_of(tex, m.start()), "rows": rows, "text": inside}
    return out


# --------------------------------------------------------------------------------------------- formulas

DISPLAY = re.compile(r"\\begin\s*\{((?:equation|align|alignat|flalign|gather|multline|eqnarray|displaymath)\*?)\}(.*?)\\end\s*\{\1\}|(?<!\\)\\\[(.*?)\\\]|(?<!\\)\$\$(.*?)\$\$", re.S)
STATEMENT = re.compile(r"\\begin\s*\{(theorem|lemma|proposition|corollary|definition)\}(.*?)\\end\s*\{\1\}", re.S)


def bare_formula(text):
    """a formula without what only moves it about on the page: labels, spaces, line breaks, sizes of brackets, the stop at its end"""
    text = unfold(text, "val", 2, lambda key, shown: f"<{key.strip()}>")
    text = re.sub(r"\\label\s*\{[^}]*\}|\\(?:nonumber|notag|displaystyle|textstyle|quad|qquad|left|right|[bB]igg?[lrm]?)(?![a-zA-Z])|\\\\\s*(?:\[[^\]]*\])?|\\[,;:! ]", " ", text)
    text = re.sub(r"(\\[a-zA-Z]+)[\s&~]+(?=[a-zA-Z])", "\\1\0", text)          # \cosh u needs its space
    return re.sub(r"[.,;]$", "", re.sub(r"[\s&~]+", "", text).replace("\0", " "))


def formulas_in(tex):
    """{label: dict(place, text)} of all displayed formulas. One without a label is named after the last label before it."""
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
    """{label: dict(place, text)} of all theorems and definitions; the text is the list of formulas between their words"""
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


def check_tables(tex, numbers, listed):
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
        if name not in listed:
            if any(row["keys"] or "$" in row["raw"] for row in table["rows"]):          # a table of words only may be left out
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
    for name in listed:
        if name not in found:
            bad.append(f"{name}: in the list of tables, not in the paper")
    return bad, len(found)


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
    more, n = check_tables(tex, numbers, plan.get("tables", {}))
    bad += more
    count["tables"] = n
    more, count["formulas"] = check_formulas(tex, plan)
    bad += more
    for key in plan.get("must_print", []):
        if key not in count["keys"]:
            bad.append(f"{key}: the paper has to print this number and does not")
    if not count["numbers"]:
        bad.append("the paper holds no \\val at all")
    count["keys"] = len(count["keys"])
    return bad, count


def listing(tex):
    """tables, formulas and statements as they stand, for paper_map.json. Read the result line by line before you use it."""
    return {"tables": {name: [row["cells"] for row in t["rows"]] for name, t in tables_in(tex).items()},
            "formulas": {name: f["text"] for name, f in formulas_in(tex).items()}, "statements": {name: s["text"] for name, s in statements_in(tex).items()}}


def as_json(plan):
    """one line for each row of a table and for each formula"""
    line = lambda x: json.dumps(x, ensure_ascii=False)
    tables = ",\n".join(f"  {line(name)}: [\n" + ",\n".join("   " + line(cells) for cells in rows) + "\n  ]" for name, rows in plan["tables"].items())
    parts = [f' "tables": {{\n{tables}\n }}'] + [f' "{k}": {{\n' + ",\n".join(f"  {line(name)}: {line(x)}" for name, x in plan[k].items()) + "\n }" for k in ("formulas", "statements")]
    return ",\n".join(parts)


def main(argv=None):
    a = argparse.ArgumentParser(description="Compares the manuscript with the computed numbers.")
    a.add_argument("--paper", default=find_manuscript() or os.path.join(HERE, "..", "paper", "main.tex"))
    a.add_argument("--numbers", default=os.path.join(HERE, "published", "fixtures.json"))
    a.add_argument("--map", default=os.path.join(HERE, "paper_map.json"))
    a.add_argument("--list", action="store_true", help="print the tables and formulas of the manuscript in the form of paper_map.json and stop")
    o = a.parse_args(argv)
    try:
        tex = read_source(o.paper)
        if o.list:
            print("{\n" + as_json(listing(tex)) + "\n}")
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
    if bad:
        print(f"{len(bad)} DEFECTS in {count['numbers']} printed numbers, {count['tables']} tables, {count['formulas']} formulas and statements")
    else:
        print(f"{count['numbers']} printed numbers with {count['keys']} different keys agree with the computed ones; {count['tables']} tables and {count['formulas']} formulas and statements are, sign for sign, the ones in paper_map.json")
    return 1 if bad else 0


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    sys.exit(main())
