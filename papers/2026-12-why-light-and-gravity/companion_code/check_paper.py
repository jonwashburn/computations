"""Compares the manuscript with the numbers that the programs of this folder produce.

    python3 check_paper.py [--paper ../paper/main.tex] [--numbers published/fixtures.json] [--map paper_map.json]

The manuscript writes every computed number as \\val{key}{printed text}. The key is a path into fixtures.json, and the printed
text is what the reader sees: 2/3, \\frac{2}{3}, 0.61237, 2.2687\\times10^{39}, <10^{-21}, \\frac{\\sqrt{6}}{4}, 8\\sqrt{2},
\\frac{3+4i}{10}, 0.3+0.4i. Complex numbers also expose key.re and key.im.

This program reads the LaTeX source directly (expanding \\input and \\include, stripping comments, preserving file:line locations)
and reports:

  1. a printed number that disagrees with the computed value at the printed rounding, has the wrong sign, or has an inequality
     pointing the wrong way or inconsistent with the recorded limit;
  2. a key that does not exist or points to a group rather than a leaf;
  3. a bare decimal, power of ten, integer >= 100, or fraction with numerator or denominator > 12 standing in the body without
     a key (except years in running text, whole angles, or entries explicitly listed in paper_map.json);
  4. a table whose epistemic provenance tags ([Calculated], [Model input / derived bound], [Estimated], [Assumed]) are missing
     or contradict the provenance of the numbers in that table or row;
  5. a table that does not match paper_map.json cell by cell (headings, words, and value keys);
  6. a displayed formula or theorem/definition statement formula that differs sign-for-sign from paper_map.json;
  7. a required key in must_print that the manuscript omits.

Exits with code 1 on any defect. Standard library only.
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
    "\\Est": "[Estimated]",
    "\\Assumed": "[Assumed]",
}


# --------------------------------------------------------------------------------------------- reading LaTeX

def without_comments(tex):
    """drops everything from an unescaped % to the end of the line, keeping line breaks"""
    out = []
    for line in tex.split("\n"):
        m = re.search(r"(?<!\\)(?:\\\\)*%", line)
        out.append(line[:m.end() - 1] if m else line)
    return "\n".join(out)


def argument(tex, i):
    """(text, end) of the group {...} starting at or after position i"""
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
    """main.tex, or None: in paper/ of a reproduce.py run, or beside this package when published/ exists."""
    own, beside = os.path.join(folder, "paper", "main.tex"), os.path.join(folder, "..", "paper", "main.tex")
    if os.path.isfile(own):
        return own
    return beside if os.path.isfile(beside) and os.path.isfile(os.path.join(folder, "published", "fixtures.json")) else None


class Source(str):
    """the expanded manuscript text with per-line file:line locations in `places` and source folder in `paper_dir`"""
    places = ()
    paper_dir = None


def lines_of(path, base, seen=()):
    """[text, place] for every line, expanding \\input and \\include and removing comments"""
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
                (p for d in (base, os.path.dirname(path))
                 for p in (os.path.join(d, name), os.path.join(d, name + ".tex"))
                 if os.path.isfile(p)),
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
    """reads main.tex and all included sections into one Source object"""
    base = os.path.dirname(os.path.abspath(path))
    lines = lines_of(path, base)
    tex = Source("\n".join(t for t, _ in lines))
    tex.places = [p for _, p in lines]
    tex.paper_dir = base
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
        before = tex[max(0, m.start() - 32):m.start()]
        if re.search(r"\\(?:(?:re|provide)?newcommand\*?\s*\{\s*|(?:g|e|x)?def\s*)$", before):
            continue
        key, i = argument(tex, m.end())
        shown, j = argument(tex, i)
        yield key.strip(), shown, m.start(), j


# --------------------------------------------------------------------------------------------- printed numbers

class Printed:
    """relation ('', '<', '<=', '>', '>=', '~'), kind ('exact', 'decimal', 'cut'), value as Fraction, unit, digits"""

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
    """strips LaTeX formatting that does not change the mathematical value"""
    s = s.replace("\u2212", "-").replace("$", "").replace("~", " ")
    s = re.sub(r"\\half(?![a-zA-Z])", lambda _: r"\frac{1}{2} ", s)
    s = re.sub(r"\\ii(?![a-zA-Z])", " i", s)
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
    """parses a printed rational, integer, decimal, cut decimal, or power of ten; returns None otherwise"""
    s, relation = plain_math(shown), ""
    for pattern, name in RELATIONS:
        m = re.match(pattern, s)
        if m:
            relation, s = name, s[m.end():]
            break
    while s.startswith("{") and s.endswith("}") and argument(s, 0)[1] == len(s):
        s = s[1:-1]
    if re.match(r"^[+-]{2,}", s):
        return None
    sign = -1 if s.startswith("-") else 1
    if s[:1] in "+-":
        s = s[1:]
    if s.startswith("{") and s.endswith("}") and argument(s, 0)[1] == len(s):
        s = s[1:-1]
    if s[:1] in "+-":
        return None
    m = re.fullmatch(r"\\[dt]?frac\{?(\d+)\}?\{?(\d+)\}?", s) or re.fullmatch(r"(\d+)/(\d+)", s)
    if m:
        return Printed(relation, "exact", Fraction(sign * int(m[1]), int(m[2])), Fraction(0), 99) if int(m[2]) else None
    if re.fullmatch(r"\d+", s):
        return Printed(relation, "exact", Fraction(sign * int(s)), Fraction(1), len(s.lstrip("0")))
    m = re.fullmatch(r"(?:(\d*)(?:\.(\d+))?(?:\\times|\\cdot|\u00d7))?10\^(?:\{(-?\d+)\}|(\d))", s)
    if m:
        exp_str = m[3] if m[3] is not None else m[4]
        power = Fraction(10) ** int(exp_str)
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
    """Evaluates a closed-form expression without decimals as (re, im):
    e.g., \\frac{3+4i}{10}, \\frac{\\sqrt{6}}{4}, 8\\sqrt{2}, \\sqrt{\\frac{3}{2}}, 0+(1/2)i.
    Purely rational parts remain exact Fractions; roots, logs, and pi become floats."""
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
        if take("-"):
            sign = -1
        elif take("+"):
            sign = 1
        if see("-") or see("+"):
            raise Unreadable(shown)
        x, divided = atom(), False
        while at < len(s) and s[at] not in "+-)}":
            if take("\\cdot") or take("\\times"):
                x = times(x, atom())
            elif take("/"):
                x, divided = over(x, atom()), True
            elif divided and not see("i"):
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
    """splits a printed decimal complex number (e.g., 0.3+0.4i, -0.2076+1.3246i, 0.5i) into {'re': ..., 'im': ...}"""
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
    """normalizes text/formula leaves while strictly preserving signs, digits, and structure"""
    s = re.sub(r"\\sqrt\{([^{}]+)\}", r"sqrt(\1)", s)
    s = re.sub(r"\\(sin|cos|tan|theta|delta|sqrt)(?![a-zA-Z])", r"\1", s)
    s = plain_math(s)
    for pattern, name in RELATIONS[:4]:
        s = re.sub(pattern, name, s)
    return s.replace("\\infty", "inf").replace("{", "").replace("}", "")


# --------------------------------------------------------------------------------------------- the numbers

def part_of(leaf, which):
    """extracts real (0) or imaginary (1) part of a complex leaf as a scalar leaf"""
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
    """epistemic provenance tag of the leaf, respecting per-column table overrides on .rows.<r>.<c> paths"""
    parts, tag = key.split("."), None
    for i in range(1, len(parts) + 1):
        x = look_up(numbers, ".".join(parts[:i]))
        if isinstance(x, dict):
            if "column_tags" in x and i + 3 <= len(parts) and parts[i] == "rows" and re.fullmatch(r"\d+", parts[i + 2]):
                col = int(parts[i + 2])
                if col < len(x["column_tags"]):
                    return x["column_tags"][col]
            if "tag" in x:
                tag = x["tag"]
    return tag


def exact_value(leaf):
    """returns (Fraction, is_exact_bool)"""
    if isinstance(leaf, dict):
        e = leaf.get("exact")
        if isinstance(e, list) and Fraction(e[1]) == 0:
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
    """returns None when printed text agrees with fixtures.json, else an error message"""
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
    small_exact = is_exact and value.denominator < 10 ** 6
    if p.relation in ("<", "<=", ">", ">="):
        if key.endswith(".limit") or key.endswith(".bound") or (limit is not None and key.endswith(".worst_miss")):
            bound = Fraction(limit["value"]) if (limit is not None and not key.endswith(".limit")) else value
            if p.relation not in ("<", "<="):
                return f"the inequality points the wrong way: {shown.strip()}, the limit is from above"
            slack = max(abs(bound) * Fraction(1, 10 ** 9), p.unit / 2 * (1 + Fraction(1, 10 ** 9)) if p.kind == "decimal" else Fraction(0))
            if abs(p.value - bound) > slack:
                return f"printed limit {shown.strip()}, tested limit {float(bound):g}"
            miss = parent.get("worst_miss") if isinstance(parent, dict) and limit is not None else None
            if miss is not None and not Fraction(miss["value"]) < bound:
                return f"the computed miss {miss['value']:g} is not under the limit"
            return None
        if small_exact:
            return f"exact rational {computed} must be printed as an exact equality, not an inequality {shown.strip()}"
        holds = {"<": value < p.value, "<=": value <= p.value, ">": value > p.value, ">=": value >= p.value}[p.relation]
        if not holds:
            return f"the inequality does not hold: {wrong}"
        if value != 0 and not Fraction(1, 10) <= abs(p.value / value) <= 10:
            return f"the printed limit is off by more than a factor of ten: {wrong}"
        return None
    if small_exact and p.relation == "~":
        return f"exact rational {computed} must be printed as an exact equality, not approximate {shown.strip()}"
    if isinstance(leaf, dict) and "print the bound" in leaf.get("note", ""):
        return "this number depends on the rounding of the machine; print the tested limit as an inequality"
    same = abs(p.value - value) <= abs(value) * Fraction(1, 10 ** 12)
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
    if small_exact and p.value != value:
        return f"exact rational {computed} must match exactly, not rounded {shown.strip()}"
    if p.kind == "cut":
        return None if abs(p.value) <= abs(value) < abs(p.value) + p.unit else wrong
    if p.digits < 2 and not same and not key.endswith("error"):
        return f"one digit is too few: {wrong}"
    slack = p.unit / 2 * (1 + Fraction(1, 10 ** 9))
    return None if abs(p.value - value) <= slack else wrong


def compare_complex(leaf, shown):
    """compares a whole printed complex number against a complex leaf"""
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
        same = math.hypot(x[0] - a, x[1] - b) <= 1e-12 * max(1.0, math.hypot(a, b))
    return None if same else f"printed {shown.strip()}, {computed}"


# --------------------------------------------------------------------------------------------- numbers without a key

BLANK_ENVIRONMENTS = ("thebibliography", "tikzpicture", "pgfpicture", "axis", "filecontents", "filecontents*", "comment")
BLANK_COMMANDS = {
    "label": 1, "ref": 1, "eqref": 1, "cref": 1, "Cref": 1, "autoref": 1, "pageref": 1, "nameref": 1,
    "cite": 1, "citep": 1, "citet": 1, "citealt": 1, "nocite": 1, "url": 1, "href": 1,
    "includegraphics": 1, "vspace": 1, "hspace": 1, "setlength": 2, "addtolength": 2, "setcounter": 2,
    "addtocounter": 2, "rule": 2, "fontsize": 2, "multirow": 2, "multicolumn": 2, "scalebox": 1,
    "resizebox": 2, "raisebox": 1, "color": 1, "textcolor": 1, "definecolor": 3, "bibliography": 1,
    "bibliographystyle": 1, "arxiv": 1, "doi": 1, "orcid": 1, "pagestyle": 1, "thispagestyle": 1,
    "renewcommand": 2, "newcommand": 2, "providecommand": 2, "hypersetup": 1, "tikzset": 1,
    "pgfplotsset": 1, "parbox": 1, "enlargethispage": 1, "linespread": 1, "bibitem": 1, "hyperref": 0,
    "cmidrule": 1, "phantom": 1, "hphantom": 1, "vphantom": 1, "crefalias": 2, "selectfont": 0,
}
UNIT = r"(?:pt|em|ex|cm|mm|in|bp|pc|sp|mu|\\(?:text|line|column|paper)width|\\(?:text|paper)height|\\baselineskip|\\tabcolsep|\\hsize)(?![a-zA-Z])"


def blank(tex, a, b):
    return tex[:a] + re.sub(r"[^\n]", " ", tex[a:b]) + tex[b:]


def text_for_the_reader(tex):
    """blanks out preamble, \\val macros, labels, citations, lengths, drawings, and bibliography"""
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


COMPLEX = r"(?:[\d\s+\-i]|\\,|\\mathrm\{i\})"


def bare_numbers(tex):
    """(text, position) of bare numbers in the body that need a \\val key"""
    t = text_for_the_reader(tex)
    taken = []

    def new(a, b):
        if any(a < y and x < b for x, y in taken):
            return False
        taken.append((a, b))
        return True

    found = []
    number = r"\d+(?:\.\d+)?"
    for pattern in (
        rf"(?:{number}\s*(?:\\times|\\cdot)\s*)?10\s*\^\s*(?:\{{\s*-?\s*\d+\s*\}}|-?\d)",
        r"\\[dt]?frac\s*(?:\{\s*(\d+)\s*\}|(\d))\s*(?:\{\s*(\d+)\s*\}|(\d))",
        r"(?<![\d.])(\d+)\s*/\s*(\d+)(?!\d|\.\d)",
        rf"\\[dt]?frac\s*\{{{COMPLEX}*\d\d{COMPLEX}*\}}\s*\{{\s*\d+\s*\}}",
        rf"\({COMPLEX}*\d{COMPLEX}*\)\s*/\s*\d\d+",
        r"(?<![\d.])\d+\.\d+",
        r"(?<![\d.,])\d{1,3}(?:(?:,|\{,\}|\\,)\d{3})+(?!\d)",
        r"(?<![\d.])\d{3,}(?![\d.]*\d)",
    ):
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
        r"\\begin\s*\{(small|[pbv])?matrix\}(.*?)\\end\s*\{(small|[pbv])?matrix\}",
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
    cell = re.sub(r"\\cite(?:p|t|alt|alp)?\*?\s*(?:\[[^\]]*\]\s*)*\{([^}]*)\}", lambda m: "[cite:" + ",".join(s.strip() for s in m[1].split(",") if s.strip()) + "]", cell)
    cell = re.sub(r"\\label\s*(\[[^\]]*\])?\s*\{[^}]*\}", "", cell)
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


def caption_of(inside):
    """extracts and normalizes the first \\caption{...} in a table environment, preserving provenance tags"""
    m = re.search(r"\\caption(?:\s*\[[^\]]*\])?", inside)
    if not m:
        return ""
    try:
        cap, _ = argument(inside, m.end())
    except ValueError:
        return ""
    return cell_text(cap)


def tables_in(tex):
    out = {}
    for m in re.finditer(r"\\begin\s*\{(table\*?|longtable|sidewaystable|tabular[x*]?)\}.*?\\end\s*\{\1\}", tex, re.S):
        if m.start() < body_start(tex):
            continue
        inside = m[0] if m[1].startswith("tabular") else m[0][m[0].index("}") + 1:m[0].rindex("\\end")]
        name = re.search(r"\\label\s*(?:\[[^\]]*\])?\s*\{(tab:[^}]*)\}", inside)
        name = name[1].strip() if name else name_by_place(tex, m.start(), out)
        rows = []
        for g in (re.finditer(r"\\begin\s*\{(tabular[x*]?|array)\}(.*?)\\end\s*\{\1\}", flat_matrices(inside), re.S) if m[1] != "longtable" else [("", m[1], inside)]):
            for raw in re.split(r"\\\\(?:\s*\[[^\]]*\])?|\\tabularnewline", g[2][after_format(g[2], 2 if g[1] in ("tabular*", "tabularx") else 1):]):
                raw = re.sub(r"\\(toprule|midrule|bottomrule|hline|endhead|endfoot|endfirsthead|endlastfoot|addlinespace(\[[^\]]*\])?|cmidrule(\([^)]*\))?\{[^}]*\}|cline\{[^}]*\})", "", raw)
                cells = [cell_text(c) for c in cells_of(raw)]
                if any(cells):
                    rows.append({"cells": cells, "keys": [k for k, *_ in values_in(raw)], "raw": raw})
        if name in out:
            raise ValueError(f"two tables have the label {name}")
        out[name] = {"place": place_of(tex, m.start()), "rows": rows, "text": inside, "caption": caption_of(inside)}
    return out


def figures_in(tex):
    out = {}
    for m in re.finditer(r"\\begin\s*\{(figure\*?)\}(.*?)\\end\s*\{\1\}", tex, re.S):
        if m.start() < body_start(tex):
            continue
        inside = m[2]
        name = re.search(r"\\label\s*(?:\[[^\]]*\])?\s*\{(fig:[^}]*)\}", inside)
        name = name[1].strip() if name else name_by_place(tex, m.start(), out)
        if name in out:
            raise ValueError(f"two figures have the label {name}")
        graphics = [g[1].strip() for g in re.finditer(r"\\includegraphics\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}", inside)]
        out[name] = {
            "place": place_of(tex, m.start()),
            "text": inside,
            "caption": caption_of(inside),
            "graphics": graphics,
            "keys": [k for k, *_ in values_in(inside)],
        }
    return out


def _strip_tag_styling(body):
    """strips benign LaTeX size/font wrappers around a provenance tag while leaving all text and tags intact"""
    s = re.sub(r"\\(?:small|footnotesize|scriptsize|tiny|normalsize|bfseries|mdseries|upshape|rmfamily|sffamily|ttfamily)(?![a-zA-Z])", "", body)
    s = re.sub(r"\\(?:text\w*|mathrm|mathbf|mathsf|texttt)\s*(?=\{)", "", s)
    s = s.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", s).strip()


GUARDED_MACROS = ("val", "Calc", "Input", "Est", "Assumed", "half", "ii", "ang", "sq")


def check_preamble_macros(tex):
    """guards \\val, \\half, \\ii, \\ang, \\sq, and the four provenance tag macros against deletion,
    redefinition, low-level \\def/\\let aliasing, reversed bracket order, or contradictory tag expansion"""
    bad = []
    start = body_start(tex)
    body_text = tex[start:]
    counts = {m: 0 for m in GUARDED_MACROS}
    pat_names = "|".join(GUARDED_MACROS)
    for m in re.finditer(rf"\\(newcommand|renewcommand|providecommand)\*?\s*\{{\s*\\({pat_names})\s*\}}", tex):
        cmd, macro = m[1], m[2]
        i = m.end()
        while i < len(tex) and tex[i].isspace():
            i += 1
        nargs = None
        if i < len(tex) and tex[i] == "[":
            end_br = tex.find("]", i)
            if end_br != -1:
                nargs = tex[i + 1:end_br].strip()
                i = end_br + 1
        while i < len(tex) and tex[i].isspace():
            i += 1
        if i < len(tex) and tex[i] == "[":
            end_br = tex.find("]", i)
            if end_br != -1:
                i = end_br + 1
        try:
            body, _ = argument(tex, i)
        except ValueError:
            bad.append(f"{place_of(tex, m.start())}: malformed definition of \\{macro}")
            continue
        if m.start() >= start:
            bad.append(f"{place_of(tex, m.start())}: \\{macro} must not be redefined inside the document body")
            continue
        counts[macro] += 1
        if counts[macro] > 1 or cmd == "renewcommand":
            bad.append(f"{place_of(tex, m.start())}: \\{macro} must be defined once via \\newcommand in preamble")
        stripped = re.sub(r"\s+", "", body)
        while stripped.startswith("{") and stripped.endswith("}") and argument(stripped, 0)[1] == len(stripped):
            stripped = stripped[1:-1]
        if macro == "val":
            if nargs != "2" or stripped != "#2":
                bad.append(f"{place_of(tex, m.start())}: \\val rendering macro must pass #2 unchanged, got [{nargs}]{{{body}}}")
        elif macro == "half":
            if nargs not in (None, "0") or stripped not in (r"\tfrac{1}{2}", r"\frac{1}{2}", r"\dfrac{1}{2}", "1/2"):
                bad.append(f"{place_of(tex, m.start())}: \\half macro must expand to 1/2, got {{{body}}}")
        elif macro == "ii":
            if nargs not in (None, "0") or stripped not in (r"\mathrm{i}", "i"):
                bad.append(f"{place_of(tex, m.start())}: \\ii macro must expand to i, got {{{body}}}")
        elif macro == "ang":
            if nargs != "2" or stripped not in (r"\langle#1,#2\rangle", r"\langle#1#2\rangle", r"\left\langle#1,#2\right\rangle"):
                bad.append(f"{place_of(tex, m.start())}: \\ang macro must preserve (#1, #2) order, got [{nargs}]{{{body}}}")
        elif macro == "sq":
            if nargs != "2" or stripped not in ("[#1,#2]", "[#1#2]", r"\left[#1,#2\right]"):
                bad.append(f"{place_of(tex, m.start())}: \\sq macro must preserve (#1, #2) order, got [{nargs}]{{{body}}}")
        else:
            expected_tag = TAG_MACROS["\\" + macro]
            clean = _strip_tag_styling(body)
            if clean != expected_tag:
                bad.append(f"{place_of(tex, m.start())}: \\{macro} must expand exactly to {expected_tag}, got {{{body}}}")
    if counts["val"] == 0:
        bad.append("preamble: missing \\newcommand{\\val}[2]{#2} macro definition")
    for macro in ("half", "ii", "ang", "sq", "Calc", "Input", "Est", "Assumed"):
        if counts[macro] == 0 and re.search(rf"\\{macro}(?![a-zA-Z@])", body_text):
            bad.append(f"preamble: \\{macro} is used in the body but missing its preamble definition")
    for m in re.finditer(rf"\\(?:(?:g|e|x)?def|let)\s*\\({pat_names})(?![a-zA-Z])", tex):
        bad.append(f"{place_of(tex, m.start())}: low-level redefinition/aliasing of \\{m[1]} is forbidden")
    return bad


def citations_in(tex):
    """ordered list of all \\cite* keys per section (keyed by section \\label or sequential index)"""
    start = body_start(tex)
    body = tex[start:]
    sec_re = re.compile(r"\\section\*?\s*(?:\[[^\]]*\])?\s*\{[^}]*\}(?:\s*\\label\s*\{([^}]*)\})?")
    matches = list(sec_re.finditer(body))
    bounds = [(0, matches[0].start() if matches else len(body), "front")]
    for idx, m in enumerate(matches):
        nxt = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        name = m[1].strip() if m[1] else f"section_{idx + 1}"
        bounds.append((m.start(), nxt, name))
    out = {}
    for a, b, name in bounds:
        chunk = body[a:b]
        keys = [
            key.strip()
            for cm in re.finditer(r"\\cite(?:p|t|alt|alp|author|year)?\*?\s*(?:\[[^\]]*\]\s*)*\{([^}]*)\}", chunk)
            for key in cm[1].split(",") if key.strip()
        ]
        if keys:
            out[name] = keys
    return out


def check_citations_and_refs(tex, paper_dir=None, listed_citations=None, strict=True):
    """validates every \\label/\\ref/\\cref/\\eqref target, every \\cite key against \\bibitem or .bib files,
    and per-section citation bindings against paper_map.json when present"""
    bad = []
    start = body_start(tex)
    body = tex[start:]
    labels = [m[1].strip() for m in re.finditer(r"\\label\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}", body)]
    seen = set()
    for lbl in labels:
        if lbl in seen:
            bad.append(f"duplicate label '{lbl}'")
        seen.add(lbl)
    for m in re.finditer(r"\\(?:[cC]|eq|auto|page|name)?ref\s*\{([^}]*)\}", body):
        for target in (s.strip() for s in m[1].split(",") if s.strip()):
            if target not in seen:
                bad.append(f"{place_of(tex, start + m.start())}: undefined reference '{target}'")

    cites = []
    for m in re.finditer(r"\\cite(?:p|t|alt|alp|author|year)?\*?\s*(?:\[[^\]]*\]\s*)*\{([^}]*)\}", body):
        for key in (s.strip() for s in m[1].split(",") if s.strip()):
            cites.append((key, start + m.start()))
    if cites:
        defined = {m[1].strip() for m in re.finditer(r"\\bibitem\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}", body)}
        bib_names = [b.strip() for m in re.finditer(r"\\bibliography\s*\{([^}]*)\}", body) for b in m[1].split(",") if b.strip()]
        search_dirs = [d for d in (paper_dir, getattr(tex, "paper_dir", None), os.path.dirname(find_manuscript() or ""), os.path.join(os.getcwd(), "paper"), os.getcwd()) if d and os.path.isdir(d)]
        for bname in bib_names:
            fname = bname if bname.endswith(".bib") else bname + ".bib"
            found_bib = next((os.path.join(d, fname) for d in search_dirs if os.path.isfile(os.path.join(d, fname))), None)
            if found_bib is None:
                bad.append(f"bibliography file '{fname}' referenced by \\bibliography{{{bname}}} not found")
                continue
            with open(found_bib, encoding="utf-8") as f:
                bib_text = f.read()
            defined |= {m[1].strip() for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib_text)}

        for key, pos in cites:
            if key not in defined:
                bad.append(f"{place_of(tex, pos)}: undefined citation '{key}'")

    if listed_citations:
        found_cites = citations_in(tex)
        for sec, want in listed_citations.items():
            have = found_cites.get(sec)
            if have != want:
                bad.append(f"citations in '{sec}' changed: got {have}, in the list {want}")
        if strict:
            for sec in found_cites:
                if sec not in listed_citations:
                    bad.append(f"citations in '{sec}' are not in the list of citations")
    return bad


def check_figures(tex, numbers, captions=None, files=None, strict=True):
    bad, found = [], figures_in(tex)
    captions = captions or {}
    files = files or {}

    def squeezed(text):
        return "".join(text.split())

    for name, fig in found.items():
        where = f"{fig['place']}, {name}"
        used = {tag_of(numbers, k) for k in fig["keys"]} - {None}
        for t in sorted(used - tags_shown(fig["text"])):
            bad.append(f"{where}: figure holds {t} numbers and does not say so")
        if name in captions:
            if squeezed(fig["caption"]) != squeezed(captions[name]):
                bad.append(f"{where}: figure caption changed, '{fig['caption']}', in the list '{captions[name]}'")
        elif strict and captions and fig["caption"]:
            bad.append(f"{where}: figure caption is not in the list of figure_captions")
        if name in files:
            if fig["graphics"] != files[name]:
                bad.append(f"{where}: figure file changed, {fig['graphics']}, in the list {files[name]}")
        elif strict and files and fig["graphics"]:
            bad.append(f"{where}: figure file {fig['graphics']} is not in the list of figure_files")
    for name in captions:
        if name not in found:
            bad.append(f"{name}: in the list of figure_captions, not in the paper")
    for name in files:
        if name not in found:
            bad.append(f"{name}: in the list of figure_files, not in the paper")
    return bad, len(found)


# --------------------------------------------------------------------------------------------- formulas

DISPLAY = re.compile(r"\\begin\s*\{((?:equation|align|alignat|flalign|gather|multline|eqnarray|displaymath)\*?)\}(.*?)\\end\s*\{\1\}|(?<!\\)\\\[(.*?)\\\]|(?<!\\)\$\$(.*?)\$\$", re.S)
STATEMENT = re.compile(r"\\begin\s*\{(theorem|lemma|proposition|corollary|definition)\}(.*?)\\end\s*\{\1\}", re.S)


def bare_formula(text):
    text = unfold(text, "val", 2, lambda key, shown: f"<{key.strip()}>")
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


def check_formulas(tex, plan, strict=True):
    bad, count = [], 0
    for what, found, listed in (("formula", formulas_in(tex), plan.get("formulas", {})), ("statement", statements_in(tex), plan.get("statements", {}))):
        count += len(found)
        for name, f in found.items():
            if name not in listed:
                if strict:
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


def check_tables(tex, numbers, listed, strict=True, captions=None):
    bad, found = [], tables_in(tex)
    captions = captions or {}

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
        if name in captions:
            if squeezed(table["caption"]) != squeezed(captions[name]):
                bad.append(f"{where}: caption changed, '{table['caption']}', in the list '{captions[name]}'")
        elif strict and captions and table["caption"]:
            bad.append(f"{where}: table caption is not in the list of captions")
        if name not in listed:
            if strict and any(row["keys"] or "$" in row["raw"] for row in table["rows"]):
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

def check(tex, numbers, plan, paper_dir=None):
    """returns (list of defects, counts)"""
    strict = plan.get("strict_structure", True)
    bad = check_preamble_macros(tex) + check_citations_and_refs(
        tex, paper_dir=paper_dir, listed_citations=plan.get("citations"), strict=strict
    )
    start = body_start(tex)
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
    more, n = check_tables(tex, numbers, plan.get("tables", {}), strict=strict, captions=plan.get("captions", {}))
    bad += more
    count["tables"] = n
    more, nf = check_figures(
        tex, numbers, captions=plan.get("figure_captions", {}), files=plan.get("figure_files", {}), strict=strict
    )
    bad += more
    count["figures"] = nf
    more, count["formulas"] = check_formulas(tex, plan, strict=strict)
    bad += more
    for key in plan.get("must_print", []):
        if key not in count["keys"]:
            bad.append(f"{key}: the paper has to print this number and does not")
    if not count["numbers"]:
        bad.append("the paper holds no \\val at all")
    count["keys"] = len(count["keys"])
    return bad, count


def listing(tex):
    tbls = tables_in(tex)
    figs = figures_in(tex)
    return {
        "tables": {name: [row["cells"] for row in t["rows"]] for name, t in tbls.items()},
        "captions": {name: t["caption"] for name, t in tbls.items() if t["caption"]},
        "figure_captions": {name: f["caption"] for name, f in figs.items() if f["caption"]},
        "figure_files": {name: f["graphics"] for name, f in figs.items() if f["graphics"]},
        "citations": citations_in(tex),
        "formulas": {name: f["text"] for name, f in formulas_in(tex).items()},
        "statements": {name: s["text"] for name, s in statements_in(tex).items()},
    }


def as_json(plan):
    line = lambda x: json.dumps(x, ensure_ascii=False)
    tables = ",\n".join(f"  {line(name)}: [\n" + ",\n".join("   " + line(cells) for cells in rows) + "\n  ]" for name, rows in plan["tables"].items())
    parts = [f' "tables": {{\n{tables}\n }}'] + [f' "{k}": {{\n' + ",\n".join(f"  {line(name)}: {line(x)}" for name, x in plan[k].items()) + "\n }" for k in ("captions", "figure_captions", "figure_files", "citations", "formulas", "statements") if k in plan]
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
        print(f"{count['numbers']} printed numbers with {count['keys']} different keys agree with the computed ones; {count['tables']} tables and {count['formulas']} formulas and statements checked")
    return 1 if bad else 0


if __name__ == "__main__":
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        sys.exit("run without -O")
    sys.exit(main())
