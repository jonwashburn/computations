"""Runs every test of the engine and writes three files:

  TESTS.txt       one entry per test. The line EXPECTED is on disk before the test is run.
  fixtures.json   the numbers for the paper, the page and the film, each with a tag that says where it comes from.
  PAPER_KEYS.txt  the name of every number, and one way to print it.

    python3 build_fixtures.py [folder for the three files]

Needs mpmath (see requirements.txt). There are no random numbers without a fixed seed, and nothing depends on the machine.
"""
from __future__ import annotations

import json
import math
import os
import random
import sys
from fractions import Fraction as Fr

from mpmath import mp, mpc, mpf

import yinyang_engine as yy
from exact_algebra import Letter, Q, curvature

CALC, INPUT, EST, ASSUMED = "[Calculated]", "[Model input]", "[Estimated]", "[Assumed]"
SEED = 20261222
HAND, BOOK, TWO, WRONG, LETTERS, MEASURED = "by hand", "textbook", "two routes", "must fail", "letters", "measured"


# ------------------------------------------------------------------------------------------------ the log

def show(x):
    if isinstance(x, bool):
        return "yes" if x else "no"
    if isinstance(x, Q):
        return str(x.re) if x.im == 0 else f"{x.re} {'+' if x.im > 0 else '-'} {abs(x.im)} i"
    if isinstance(x, (int, Fr, str)):
        return str(x)
    if isinstance(x, (tuple, list)):
        return "(" + ", ".join(show(y) for y in x) + ")"
    if isinstance(x, (complex, mpc)):
        x = mpc(x)
        return f"{mp.nstr(x.real, 15)} {'+' if x.imag >= 0 else '-'} {mp.nstr(abs(x.imag), 15)} i"
    return mp.nstr(mpf(x), 15)


def distance(a, b):
    if isinstance(a, (tuple, list)):
        return max((distance(x, y) for x, y in zip(a, b)), default=mpf(0)) if len(a) == len(b) else mpf("inf")
    if isinstance(a, str) or isinstance(b, str):
        return mpf(0) if a == b else mpf("inf")
    return abs(yy.high(a) - yy.high(b))


class Log:
    def __init__(self, path):
        self.file = open(path, "w", encoding="utf-8")
        self.passed, self.failed, self.section, self.number = 0, [], 0, 0
        self.checks = {"what": "One line for each result: what was tried, how often, and how closely it had to agree. 'exactly' means in fractions or with letters, without rounding."}

    def write(self, text=""):
        self.file.write(text + "\n")
        self.file.flush()

    def head(self, title):
        self.section, self.number = self.section + 1, 0
        self.write(f"\n{self.section}. {title}\n" + "-" * (len(title) + 3))

    def _open(self, what, expected, source):
        self.number += 1
        self.name = f"{self.section}.{self.number:02d}"
        self.write(f"{self.name}  {what}")
        self.write(f"      EXPECTED  {expected}   [{source}]")

    def _shut(self, got, ok):
        self.write(f"      GOT       {got}")
        self.write("      PASS" if ok else "      FAIL")
        if ok:
            self.passed += 1
        else:
            self.failed.append(self.name)

    def equal(self, what, expected, compute, source=HAND, tol=0.0):
        """tol = 0: exactly equal. Otherwise |got - expected| <= tol x |expected|, for several numbers tol x the largest of them.
        Where zero is expected tol itself is the limit."""
        self._open(what, show(expected) + ("" if tol else "   exactly") + (f"   within {tol:g}" if tol else ""), source)
        got = compute()
        if tol:
            size = distance(expected, [0] * len(expected)) if isinstance(expected, (tuple, list)) else abs(yy.high(expected))
            ok = distance(got, expected) <= tol * (size or 1)
        else:
            ok = got == expected or (isinstance(got, (tuple, list)) and list(got) == list(expected))
        self._shut(show(got), bool(ok))
        return got

    def holds(self, what, compute):
        """an identity in letters: both sides are the same quotient of polynomials"""
        self._open(what, "the same for every value of the letters", LETTERS)
        ok = bool(compute())
        self._shut("the same" if ok else "not the same", ok)
        return ok

    def breaks(self, what, compute):
        """a wrong identity in letters must be found out"""
        self._open(what, "not the same", WRONG)
        same = bool(compute())
        self._shut("the same" if same else "not the same", not same)

    def note(self, name, what, how, cases, limit=None, note=None):
        """a line of the list of checks in fixtures.json. limit None: exactly."""
        self.checks[name] = {"what": what, "how": how, "cases": leaf(cases), "limit": words("exactly", note=note) if limit is None else {"value": limit, "tag": INPUT, "note": "a limit that stands in the program"}}

    def under(self, what, limit, compute, source=TWO):
        """a miss that must stay at or under a limit"""
        self._open(what, f"at most {limit:g}", source)
        got = compute()
        self._shut(mp.nstr(yy.high(got), 2), got <= limit)
        return got

    def over(self, what, limit, compute, source=WRONG):
        """a wrong rule must miss by at least this much"""
        self._open(what, f"a miss of at least {limit:g}", source)
        got = compute()
        self._shut(mp.nstr(yy.high(got), 6), got >= limit)
        return got


# ------------------------------------------------------------------------------------------------ leaves of the fixtures

def num(x):
    """plain JSON number, or [re, im]. What is left of a zero after rounding with 50 digits is written as zero."""
    if isinstance(x, (Q, complex, mpc)):
        z = complex(x)
        return [num(z.real), num(z.imag)]
    if isinstance(x, (bool, int)):
        return x
    x = float(x)
    return 0.0 if abs(x) < 1e-30 else x


def exact(x):
    if isinstance(x, Q):
        return str(x.re) if x.im == 0 else [str(x.re), str(x.im)]
    return str(x)


def leaf(x, tag=CALC, tol=1e-12, note=None, source=None):
    if isinstance(x, Q) and x.im == 0:
        x = x.re
    d = {"value": num(x)}
    if yy.is_exact(x):
        d["exact"] = exact(x)
    d["tag"] = tag
    if tol is not None:
        d["tol"] = tol
    if note:
        d["note"] = note
    if source:
        d["source"] = source
    return d


def pair_leaf(x, tag=CALC, tol=1e-12, note=None):
    """a leaf that is always complex, [re, im], also when one part is zero"""
    z = x if isinstance(x, Q) else mpc(yy.high(x))
    d = {"value": num(z)}
    if isinstance(x, Q):
        d["exact"] = [str(x.re), str(x.im)]
    d.update({"tag": tag, "tol": tol})
    if note:
        d["note"] = note
    return d


def words(t, tag=CALC, note=None):
    """a leaf that is printed as a formula"""
    return dict({"text": t, "tag": tag}, **({"note": note} if note else {}))


def miss(x, limit):
    """a miss at the level of rounding, with its limit. Print the limit."""
    return {"worst_miss": {"value": float(x), "tag": CALC, "note": "print the bound"}, "bound": {"value": limit, "tag": INPUT, "note": "a limit that stands in the program"}}


def table(what, columns, rows, tag=CALC, tol=1e-12):
    return {"what": what, "tag": tag, "tol": tol, "columns": columns, "rows": [[num(x) if not isinstance(x, str) else x for x in r] for r in rows]}


def surd(n, d=1):
    """sqrt(n)/d with 50 digits"""
    return mp.sqrt(n) / d


# ------------------------------------------------------------------------------------------------ 1. the surface

POINTS = {  # name: ratio z, J, W   worked out by hand
    "two": (Fr(2), Fr(1, 4), Fr(3, 4)),
    "half": (Fr(1, 2), Fr(1, 4), Fr(-3, 4)),
    "three": (Fr(3), Fr(2, 3), Fr(4, 3)),
    "four": (Fr(4), Fr(9, 8), Fr(15, 8)),
    "five": (Fr(5), Fr(8, 5), Fr(12, 5)),
    "six": (Fr(6), Fr(25, 12), Fr(35, 12)),
    "minus_two": (Fr(-2), Fr(-9, 4), Fr(-3, 4)),
    "one": (Fr(1), Fr(0), Fr(0)),
    "minus_one": (Fr(-1), Fr(-2), Fr(0)),
    "i": (Q(0, 1), Q(-1), Q(0, 1)),
    "two_i": (Q(0, 2), Q(-1, Fr(3, 4)), Q(0, Fr(5, 4))),
    "unit_3_4": (Q(Fr(3, 5), Fr(4, 5)), Q(Fr(-2, 5)), Q(0, Fr(4, 5))),
    "one_plus_i": (Q(1, 1), Q(Fr(-1, 4), Fr(1, 4)), Q(Fr(1, 4), Fr(3, 4))),
    "two_plus_i": (Q(2, 1), Q(Fr(1, 5), Fr(2, 5)), Q(Fr(4, 5), Fr(3, 5))),
}


def surface(T):
    T.head("The surface (1 + J)^2 - W^2 = 1")
    out = {"what": "J(z) = (z - 1)^2/(2 z) = (z + 1/z)/2 - 1 is the yin half, W(z) = (z - 1)(z + 1)/(2 z) = (z - 1/z)/2 the yang half.", "points": {}}
    for name, (z, J, W) in POINTS.items():
        got = T.equal(f"J and W at z = {show(z)}", (J, W), lambda: (yy.cost(z), yy.skew(z)))
        T.equal("      (1 + J)^2 - W^2", Fr(1), lambda: (1 + got[0]) ** 2 - got[1] ** 2)
        T.equal("      W^2 - J (J + 2)", Fr(0), lambda: got[1] ** 2 - got[0] * (got[0] + 2))
        out["points"][name] = {"z": pair_leaf(Q.of(z), INPUT), "J": pair_leaf(Q.of(J)), "W": pair_leaf(Q.of(W)), "one_plus_J": pair_leaf(Q.of(1 + J)), "kind": words(yy.kind_of_cost(J)),
                               "price": words("none") if yy.kind_of_cost(J) == "middle" else leaf(yy.price(Q.of(J).re))}
    rng, tries = random.Random(SEED), 500
    frac = lambda: Fr(rng.randint(-40, 40), rng.randint(1, 12))

    def many():
        bad = done = 0
        while done < tries:
            z = Q(frac(), frac())
            if z == 0:
                continue
            done += 1
            J, W = yy.cost(z), yy.skew(z)
            bad += not ((1 + J) ** 2 - W ** 2 == 1 and W ** 2 == J * (J + 2) and J == (z + 1 / z) / 2 - 1 and W == (z - 1 / z) / 2)
        return bad
    bad = T.equal(f"{tries} random ratios with fractions as parts: how many miss (1 + J)^2 - W^2 = 1, W^2 = J (J + 2) or the two definitions", 0, many)
    out["random_ratios"] = {"tested": leaf(tries, INPUT), "failed": leaf(bad)}
    T.note("surface", "(1 + J)^2 - W^2 = 1 and W^2 = J (J + 2)", "with letters, and at random complex ratios in fractions", tries)
    rows = []
    for z, J, W in ((Fr(1), Fr(0), Fr(0)), (Fr(5, 4), Fr(1, 40), Fr(9, 40)), (Fr(8, 5), Fr(9, 80), Fr(39, 80)), (Fr(2), Fr(1, 4), Fr(3, 4)), (Fr(5, 2), Fr(9, 20), Fr(21, 20)), (Fr(4), Fr(9, 8), Fr(15, 8)), (Fr(5), Fr(8, 5), Fr(12, 5))):
        T.equal(f"a stop where all decimals end, z = {float(z):g} and 1/z = {float(1 / z):g}: J, W and W seen from the other side", (J, W, -W), lambda: (yy.cost(z), yy.skew(z), yy.skew(1 / z)))
        rows.append([z, 1 / z, J, W])
    out["decimal_stops"] = table("ratios at which z, 1/z, J and W all have decimals that end", ["z", "one_over_z", "J", "W"], rows)

    rows = []
    for k in (1, 3, 6, 9, 12):
        h = Fr(1, 10 ** k)
        z = 1 + h
        J, W = T.equal(f"next to one, z = 1 + 10^-{k}: J = h^2/(2 (1 + h)), W = h (2 + h)/(2 (1 + h))", (h * h / (2 * (1 + h)), h * (2 + h) / (2 * (1 + h))), lambda: (yy.cost(z), yy.skew(z)))
        rows.append([h, J, W])
    out["next_to_one"] = table("z = 1 + h. J is about h^2/2 and W about h. A program that subtracts, (z + 1/z)/2 - 1, loses every digit of J here; (z - 1)^2/(2 z) loses none. "
                               "Compare J and W relative to their own size, and give the program h, not the rounded sum 1 + h.", ["h", "J", "W"], rows)
    naive = T.over("the subtracting form (z + 1/z)/2 - 1 with 16 digits at z = 1 + 10^-9, relative to J", 0.5, lambda: abs(((1 + 1e-9) + 1 / (1 + 1e-9)) / 2 - 1 - 5e-19) / 5e-19)
    out["subtracting_form_misses_by"] = {"value": float(naive), "tag": CALC, "note": "relative miss at h = 10^-9 with 16 digits; depends on rounding, print as: all digits"}

    grid = []
    for iu in range(-4, 5):
        for it in range(0, 8):
            u, th = Fr(iu, 4), it * 45
            t = mp.radians(th)
            grid.append([u, th, yy.cost_at(u, t), yy.skew_at(u, t)])
    worst = T.under("72 points z = exp(u + i theta): real functions of u and theta against the formulas in z", 1e-45,
                    lambda: max(max(abs(J - yy.cost(yy.ratio(u, mp.radians(th)))), abs(W - yy.skew(yy.ratio(u, mp.radians(th))))) for u, th, J, W in grid))
    worst = max(worst, T.under("      and (1 + J)^2 - W^2 - 1 on them", 1e-45, lambda: max(abs((1 + J) ** 2 - W ** 2 - 1) for _, _, J, W in grid)))
    out["grid"] = table("J and W at z = exp(u + i theta); theta in degrees", ["u", "theta_deg", "J", "W"], grid)
    out["grid_check"] = miss(worst, 1e-14)
    return out


# ------------------------------------------------------------------------------------------------ 2. three contours

def contours(T):
    T.head("A real cost leaves three contours")
    out = {"what": "Im J(exp(u + i theta)) = sinh(u) sin(theta). It is zero exactly when u = 0 or sin(theta) = 0. J = 0 and J = -2 each lie on two contours; they are counted as turns.",
           "kinds": {
               "turn": {"where": words("u = 0", note="|z| = 1"), "J": words("-2 <= J <= 0"), "W": words("i sin(theta)"), "price": words("0"), "J_of_angle": words("cos(theta) - 1")},
               "boost": {"where": words("theta = 0", note="z > 0"), "J": words("J >= 0"), "W": words("sinh(r)"), "price": words("J"), "J_of_rapidity": words("cosh(r) - 1")},
               "trade": {"where": words("theta = pi", note="z < 0"), "J": words("J <= -2"), "W": words("-sinh(r)"), "price": words("-J - 2"), "J_of_rapidity": words("-cosh(r) - 1")},
               "middle": {"where": words("sinh(u) sin(theta) != 0"), "J": words("complex"), "W": words("complex"), "price": words("none")}},
           "turns": {}, "boosts": {}, "trades": {}, "middles": {}}
    s3 = surd(3)
    turns = {30: (s3 / 2 - 1, mpf(1) / 2), 45: (surd(2, 2) - 1, surd(2, 2)), 60: (Fr(-1, 2), s3 / 2), 90: (Fr(-1), Fr(1)), 120: (Fr(-3, 2), s3 / 2), 180: (Fr(-2), Fr(0))}
    for deg, (J, w) in turns.items():
        th = mp.radians(deg)
        got = T.equal(f"turn by {deg} degrees: J, and W/i = sin", (J, w), lambda: (yy.cost_at(0, th).real, yy.skew_at(0, th).imag), BOOK, 1e-45)
        T.under("      real part of W and imaginary part of J", 1e-45, lambda: max(abs(yy.skew_at(0, th).real), abs(yy.cost_at(0, th).imag)), HAND)
        T.equal("      kind and price", ("turn", Fr(0)), lambda: (yy.kind_of_cost(J), yy.price(J)))
        out["turns"][f"deg_{deg}"] = {"theta_deg": leaf(deg, INPUT), "J": leaf(J), "W_over_i": leaf(w), "price": leaf(Fr(0))}
    for x in (Fr(5, 4), Fr(3, 2), Fr(2), Fr(3), Fr(4), Fr(5)):
        J, W = (x * x + 1) / (2 * x) - 1, (x * x - 1) / (2 * x)
        r = mp.log(yy.high(x))
        T.equal(f"boost with z = {x}: J = cosh(ln z) - 1, W = sinh(ln z)", (J, W), lambda: (yy.cost_at(r, 0).real, yy.skew_at(r, 0).real), HAND, 1e-45)
        T.equal("      kind and price", ("boost", J), lambda: (yy.kind_of_cost(yy.cost(x)), yy.price(yy.cost(x))))
        T.equal(f"trade with z = -{x}: J = -cosh(ln|z|) - 1, W = -sinh(ln|z|)", (-J - 2, -W), lambda: (yy.cost(-x), yy.skew(-x)))
        T.equal("      kind and price: the trade costs what the boost costs", ("trade", J), lambda: (yy.kind_of_cost(yy.cost(-x)), yy.price(yy.cost(-x))))
        name = "x_" + str(x).replace("/", "_")
        out["boosts"][name] = {"z": leaf(x, INPUT), "rapidity": leaf(r), "J": leaf(J), "W": leaf(W), "price": leaf(J)}
        out["trades"][name] = {"z": leaf(-x, INPUT), "rapidity": leaf(r), "J": leaf(-J - 2), "W": leaf(-W), "price": leaf(J)}
    for name, (u, th, z) in {"near": (mp.log(2) / 2, mp.pi / 4, Q(1, 1)), "far": (mp.log(5) / 2, mp.atan(mpf(1) / 2), Q(2, 1))}.items():
        J = yy.cost(z)
        T.equal(f"off the contours, z = {show(z)}: Im J = sinh(u) sin(theta)", J.im, lambda: mp.sinh(u) * mp.sin(th), HAND, 1e-45)
        T.equal("      kind", "middle", lambda: yy.kind_of_cost(J))
        out["middles"][name] = {"z": pair_leaf(z, INPUT), "u": leaf(u), "theta_deg": leaf(mp.degrees(th)), "J": pair_leaf(J), "W": pair_leaf(yy.skew(z)), "im_J": leaf(J.im)}
    u, th = mpf("0.7"), mpf("0.9")
    got = T.equal("off the contours, u = 0.7, theta = 0.9: Im J = sinh(0.7) sin(0.9)", mp.sinh(u) * mp.sin(th), lambda: yy.cost(yy.ratio(u, th)).imag, BOOK, 1e-45)
    out["middles"]["u07_t09"] = {"u": leaf(Fr(7, 10), INPUT), "theta": leaf(Fr(9, 10), INPUT), "J": pair_leaf(yy.cost_at(u, th)), "W": pair_leaf(yy.skew_at(u, th)), "im_J": leaf(got)}

    lines = range(-12, 13)
    points = len(lines) ** 2

    def sweep():
        bad = 0
        for iu in lines:
            for it in lines:
                J = yy.cost_at(Fr(iu, 6), mp.pi * it / 12)
                real = abs(J.imag) < mpf(10) ** -45
                bad += real != (iu == 0 or it % 12 == 0)
        return bad
    bad = T.equal(f"{points} points: how many have a real J off the lines u = 0, sin(theta) = 0, or a complex J on them", 0, sweep)
    out["sweep"] = {"points": leaf(points, INPUT), "exceptions": leaf(bad)}
    T.note("three_lines", "Im J = sinh(u) sin(theta) is zero on the turns, the boosts and the trades and nowhere else", "on a grid of u and theta, with 50 digits: J counts as real when the size of its imaginary part is below the limit", points, 1e-45)
    ends = [(Fr(0), "turn", Fr(0)), (Fr(-2), "turn", Fr(0)), (Fr(1, 10 ** 9), "boost", Fr(1, 10 ** 9)), (Fr(-2) - Fr(1, 10 ** 9), "trade", Fr(1, 10 ** 9))]
    for J, k, p in ends:
        T.equal(f"at the end of a contour, J = {J}: kind and price", (k, p), lambda: (yy.kind_of_cost(J), yy.price(J)))
    out["end_points"] = {"what": "Where two lines meet. The price is zero there, so both points are counted as turns.",
                         "J_0": {"z": leaf(1, INPUT), "J": leaf(yy.cost(1)), "W": leaf(yy.skew(1)), "lies_on": {"tag": CALC, "list": ["turn", "boost"]}, "counted_as": words(yy.kind_of_cost(yy.cost(1)))},
                         "J_minus_2": {"z": leaf(-1, INPUT), "J": leaf(yy.cost(-1)), "W": leaf(yy.skew(-1)), "lies_on": {"tag": CALC, "list": ["turn", "trade"]}, "counted_as": words(yy.kind_of_cost(yy.cost(-1)))}}
    return out


# ------------------------------------------------------------------------------------------------ 3. changing sides

def swap(T):
    T.head("Changing sides, z to 1/z, and changing sign, z to -z")
    out = {"what": "z -> 1/z: J stays, W changes sign. z -> -z: J goes to -J - 2, W changes sign. Both together, z -> -1/z: J goes to -J - 2, W stays.",
           "inverse": {"J": words("J(1/z) = J(z)"), "W": words("W(1/z) = -W(z)")}, "minus": {"J": words("J(-z) = -J(z) - 2"), "W": words("W(-z) = -W(z)")}, "examples": {}}
    for name in ("two", "three", "four", "unit_3_4", "one_plus_i", "two_plus_i"):
        z, J, W = POINTS[name]
        T.equal(f"z = {show(z)}, seen from the other side: J and W at 1/z", (J, -W), lambda: (yy.cost(1 / z), yy.skew(1 / z)))
        T.equal("      with the other sign: J and W at -z", (-J - 2, -W), lambda: (yy.cost(-z), yy.skew(-z)))
        T.equal("      both: J and W at -1/z", (-J - 2, W), lambda: (yy.cost(-1 / z), yy.skew(-1 / z)))
        out["examples"][name] = {"z": pair_leaf(Q.of(z), INPUT), "J": pair_leaf(Q.of(J)), "W": pair_leaf(Q.of(W)), "other_side_J": pair_leaf(Q.of(J)), "other_side_W": pair_leaf(Q.of(-W)),
                                 "other_sign_J": pair_leaf(Q.of(-J - 2)), "other_sign_W": pair_leaf(Q.of(-W))}
    rng, tries = random.Random(SEED + 1), 500

    def many():
        bad = done = 0
        while done < tries:
            z = Q(Fr(rng.randint(-40, 40), rng.randint(1, 12)), Fr(rng.randint(-40, 40), rng.randint(1, 12)))
            if z == 0:
                continue
            done += 1
            J, W = yy.cost(z), yy.skew(z)
            bad += not (yy.cost(1 / z) == J and yy.skew(1 / z) == -W and yy.cost(-z) == -J - 2 and yy.skew(-z) == -W)
        return bad
    T.equal(f"{tries} random ratios: how many miss one of the four rules", 0, many)
    T.note("sides", "J(1/z) = J(z), W(1/z) = -W(z), J(-z) = -J(z) - 2, W(-z) = -W(z)", "with letters, and at random complex ratios in fractions", tries)
    T.over("a cost that is not the same from both sides, (z - 1)^2/2, at z = 2 and 1/2: the two sides differ by", 0.1, lambda: abs(Fr(1, 2) - Fr(1, 8)))
    return out


# ------------------------------------------------------------------------------------------------ 4. laps round the cut

def winding(T):
    T.head("Laps: the cost comes home, the running total of dJ/W does not")
    two_pi = 2 * mp.pi
    limit = 1e-14
    out = {"what": "W = sqrt(J (J + 2)) followed without a jump along a closed walk of J, and the running total of dJ/W. On the surface dJ/W = dz/z.",
           "steps": "The walks start on the right of the loop and go counter-clockwise."}
    path, speed = yy.ellipse(2)

    def record(name, W0, W1, total, expected_total, start_J, note, extra=None):
        out[name] = dict({"what": note, "start_J": pair_leaf(start_J, INPUT), "end_J": pair_leaf(start_J), "start_W": pair_leaf(W0), "end_W": pair_leaf(W1), "total": pair_leaf(expected_total),
                          "check": miss(total, limit)}, **(extra or {}))
    W1, tot = T.equal("round both ends of the cut (z once round the circle of radius 2): W at the end, total", (mpf(3) / 4, mpc(0, two_pi)), lambda: yy.walk(path, speed, 0.75), BOOK, 1e-40)
    record("both_ends", Q(Fr(3, 4)), Q(Fr(3, 4)), abs(tot - mpc(0, two_pi)), mpc(0, two_pi), Q(Fr(1, 4)), "One lap round both ends, 0 and -2. J and W come home. The total is 2 pi i.",
           {"R": leaf(2, INPUT), "ellipse_half_width": leaf(Fr(5, 4)), "ellipse_half_height": leaf(Fr(3, 4)), "ellipse_centre": leaf(-1), "laps": leaf(1, INPUT), "total_over_2_pi_i": leaf(1)})
    W3, tot3 = T.equal("three laps round both ends", (mpf(3) / 4, mpc(0, 3 * two_pi)), lambda: yy.walk(path, speed, 0.75, laps=3), BOOK, 1e-40)
    record("both_ends_three_laps", Q(Fr(3, 4)), Q(Fr(3, 4)), abs(tot3 - mpc(0, 3 * two_pi)), mpc(0, 3 * two_pi), Q(Fr(1, 4)), "Three laps. The total counts them.", {"laps": leaf(3, INPUT), "total_over_2_pi_i": leaf(3)})
    back = (lambda t: path(-t)), (lambda t: -speed(-t))
    Wb, totb = T.equal("one lap the other way round", (mpf(3) / 4, mpc(0, -two_pi)), lambda: yy.walk(back[0], back[1], 0.75), BOOK, 1e-40)
    record("both_ends_backwards", Q(Fr(3, 4)), Q(Fr(3, 4)), abs(totb + mpc(0, two_pi)), mpc(0, -two_pi), Q(Fr(1, 4)), "One lap the other way round.", {"laps": leaf(-1, INPUT), "total_over_2_pi_i": leaf(-1)})
    p0, s0 = yy.circle(0, Fr(1, 4))
    l2 = -2 * mp.log(2)
    W1, tot = T.equal("round the end J = 0 alone, starting at J = 1/4: W at the end, total -2 ln 2", (-mpf(3) / 4, l2), lambda: yy.walk(p0, s0, 0.75), HAND, 1e-40)
    record("one_end", Q(Fr(3, 4)), Q(Fr(-3, 4)), abs(tot - l2), l2, Q(Fr(1, 4)), "One lap round J = 0 alone. J comes home, W arrives as -W: z has gone to 1/z. This is the change of sides.", {"radius": leaf(Fr(1, 4), INPUT), "laps": leaf(1, INPUT)})
    W2, tot2 = T.equal("the same twice: home again, total 0", (mpf(3) / 4, mpf(0)), lambda: yy.walk(p0, s0, 0.75, laps=2), HAND, 1e-40)
    record("one_end_twice", Q(Fr(3, 4)), Q(Fr(3, 4)), abs(tot2), mpc(0), Q(Fr(1, 4)), "Two laps round J = 0 alone. Everything is as before.", {"laps": leaf(2, INPUT)})
    pn, sn = yy.circle(3, 1)
    Ws = surd(24)
    W1, tot = T.equal("round neither end (circle of radius 1 about J = 3, start J = 4): total 0", (Ws, mpf(0)), lambda: yy.walk(pn, sn, Ws), HAND, 1e-40)
    record("neither_end", Ws, Ws, abs(tot), mpc(0), Q(4), "A loop that goes round neither end. Nothing has changed.")
    near = yy.circle(Fr(1, 4), Fr(1, 4) - Fr(1, 10 ** 6))
    start = mp.sqrt((mpf(1) / 2 - mpf("1e-6")) * (mpf(5) / 2 - mpf("1e-6")))
    T.equal("a loop that passes the end J = 0 at a distance of one millionth and does not go round it: total 0, and W comes home", (start, mpf(0)), lambda: yy.walk(near[0], near[1], start), HAND, 1e-35)
    T.equal("the total of dJ alone round both ends: the cost by itself counts no laps", mpf(0), lambda: sum(w * mp.pi / 24 * speed(mp.pi / 24 * (2 * k + 1 + x)) for k in range(24) for x, w in yy.legendre_nodes(16)), HAND, 1e-40)

    marks = 36
    _, _, listed = yy.walk(path, speed, 0.75, marks=marks)
    T.under("36 steps of the first walk: z = 2 exp(i t) gives the same J, W and total i t", 1e-40,
            lambda: max(max(abs(J - yy.cost(2 * mp.expj(t))), abs(W - yy.skew(2 * mp.expj(t))), abs(s - mpc(0, t))) for t, J, W, s in listed))
    out["both_ends"]["steps"] = table("the first walk in steps of 10 degrees of z", ["t_deg", "J", "W", "total"], [[mp.degrees(t), J, W, s] for t, J, W, s in listed])
    _, _, one = yy.walk(p0, s0, 0.75, marks=marks)
    ok = lambda J, W, s: abs(mp.exp(s) * 2 - (1 + J + W))                     # z = 1 + J + W, and the total is ln z - ln 2
    T.under("36 steps of the walk round one end: 2 exp(total) = z = 1 + J + W all the way", 1e-40, lambda: max(ok(J, W, s) for _, J, W, s in one))
    out["one_end"]["steps"] = table("the walk round J = 0 alone in steps of 10 degrees of J", ["t_deg", "J", "W", "total"], [[mp.degrees(t), J, W, s] for t, J, W, s in one])
    two = []
    for k in range(37):
        s = Fr(k, 36)
        a, b = 2 * mp.pi * k / 36, 2 * mp.pi * min(k, 36 - k) / 36
        two.append([s, a, b, yy.cost(mp.expj(a)).real, yy.skew(mp.expj(a)).imag, yy.skew(mp.expj(b)).imag, mpc(0, a), mpc(0, b)])
    T.under("two walks on the turns, once round and half way round and back: the largest difference between their costs at the same step", 1e-45, lambda: max(abs(yy.cost(mp.expj(r[1])) - yy.cost(mp.expj(r[2]))) for r in two), HAND)
    T.equal("      the skews after half of the way: W of one walk is minus W of the other, largest miss", mpf(0), lambda: max(abs(r[4] + r[5]) for r in two if r[0] >= Fr(1, 2)), HAND, 1e-45)
    nodes = yy.legendre_nodes(4)

    def added_up(angles):
        """the running total of dJ/W on a walk along the turns: the slope of the cost over the skew, at 4 places in every step. None of them is an end of the cut, where both are zero"""
        total, listed = mpc(0), [mpc(0)]
        for a, b in zip(angles, angles[1:]):
            for x, w in nodes:
                t = (a + b) / 2 + (b - a) / 2 * x
                total += w * (b - a) / 2 * mp.diff(lambda s: yy.cost(mp.expj(s)).real, t) / yy.skew(mp.expj(t))
            listed.append(total)
        return listed
    first, second = (added_up([r[i] for r in two]) for i in (1, 2))
    T.equal("      the totals of dJ/W at the end over 2 pi i, added up from the slope of the cost and from the skew: one lap and none", (Fr(1), Fr(0)), lambda: (first[-1] / mpc(0, two_pi), second[-1] / mpc(0, two_pi)), HAND, 1e-40)
    T.under("      and on the way: the same sums against i times the angle of z, at all 36 steps of both walks", 1e-40, lambda: max(max(abs(a - r[6]), abs(b - r[7])) for a, b, r in zip(first, second, two)))
    out["two_walks"] = {"what": "Two walks on the turns with the same cost at every step. The first goes once round, z = exp(2 pi i s). The second goes half way and comes back, z = exp(2 pi i min(s, 1 - s)). Costs alone cannot tell them apart. The skew and the total can.",
                        "first_laps": leaf(1), "second_laps": leaf(0), "steps": table("angle of z on both walks in radians, their common cost, W/i on both, and the running total of dJ/W on both", ["s", "first_angle", "second_angle", "J", "first_W_over_i", "second_W_over_i", "first_total", "second_total"], two)}
    T.note("laps", "the total of dJ/W is 2 pi i for each lap round both ends, and W changes sign on a lap round one end", "closed walks with the square root followed step by step", sum(isinstance(x, dict) and "check" in x for x in out.values()), limit)
    return out


# ------------------------------------------------------------------------------------------------ 5. three boosts that end at rest

def triangle(T):
    T.head("Three boosts that end at rest leave a turn")
    out = {"what": "Three pure boosts, none of which twists the body: along x by r, along y by r, then straight back to rest. The body stands still again and has turned by phi = 2 arctan(tanh^2(r/2)), the area of the triangle in the space of velocities.",
           "order": "x first gives +phi, y first gives -phi.", "cases": {}}
    F = Fr
    want = Q(F(272, 353), F(225, 353))
    r = 2 * mp.log(2)
    phi = T.equal("legs of cost 9/8 (r = ln 4, tanh(r/2) = 3/5): exp(i phi)", want, lambda: mp.expj(yy.turn_of_closed_walk(r, r)[0]), HAND, 1e-45)
    T.equal("      in the other order", want.conj(), lambda: mp.expj(yy.turn_of_closed_walk(r, r, "yx")[0]), HAND, 1e-45)
    T.equal("      the cost of the way home", F(225, 64), lambda: mp.cosh(yy.turn_of_closed_walk(r, r)[1]) - 1, HAND, 1e-45)
    q = Q(25, 9)
    T.equal("      exactly: (25 + 9 i)^2/|25 + 9 i|^2", want, lambda: q * q / q.size2())
    exact_legs = {"r_ln2": (F(1, 4), F(9, 16), F(1, 9), Q(F(40, 41), F(9, 41)), F(3, 5)), "r_ln3": (F(2, 3), F(16, 9), F(1, 4), Q(F(15, 17), F(8, 17)), F(4, 5)), "r_ln4": (F(9, 8), F(225, 64), F(9, 25), want, F(15, 17))}
    for z, name in ((2, "r_ln2"), (3, "r_ln3")):
        leg, home, half, turn, speed = exact_legs[name]
        R = mp.log(z)
        T.equal(f"legs of cost {leg} (r = ln {z}, tanh(r/2)^2 = {half}): exp(i phi)", turn, lambda: mp.expj(yy.turn_of_closed_walk(R, R)[0]), HAND, 1e-45)
        T.equal("      the cost of the way home, the speed of a leg, tan(phi/2)", (home, speed, half), lambda: (mp.cosh(yy.turn_of_closed_walk(R, R)[1]) - 1, mp.tanh(R), mp.tan(yy.turn_of_closed_walk(R, R)[0] / 2)), HAND, 1e-45)
    cases = {"r_02": F(1, 5), "r_05": F(1, 2), "r_ln2": mp.log(2), "r_08": F(4, 5), "r_1": F(1), "r_ln3": mp.log(3), "r_ln4": r, "r_2": F(2), "r_3": F(3), "r_5": F(5)}
    worst = mpf(0)
    for name, rr in cases.items():
        R = yy.high(rr)
        phi = 2 * mp.atan(mp.tanh(R / 2) ** 2)
        got = T.equal(f"r = {show(rr)}: angle of the turn that is left", phi, lambda: yy.turn_of_closed_walk(R, R)[0], TWO, 1e-40)
        angles = T.equal("      pi minus the three angles", phi, lambda: yy.triangle_area_by_angles(R, R), BOOK, 1e-40)
        area = T.equal("      the area added up", phi, lambda: yy.triangle_area_by_sum(R, R), BOOK, 1e-25)
        rest = T.under("      what is missing to a pure turn (the body is at rest)", 1e-40, lambda: yy.turn_of_closed_walk(R, R)[2], HAND)
        worst = max(worst, rest, *(abs(x - phi) for x in (got, angles, area)))
        home = 2 * mp.asinh(mp.sinh(R / 2) * mp.sqrt(mp.cosh(R) + 1))
        out["cases"][name] = {"r": leaf(rr, INPUT), "cost_of_leg": leaf(mp.cosh(R) - 1), "phi": leaf(phi), "phi_deg": leaf(mp.degrees(phi)), "far_angle_deg": leaf(mp.degrees(mp.atan(1 / mp.cosh(R)))),
                              "home_rapidity": leaf(home), "home_cost": leaf(mp.cosh(R) ** 2 - 1), "J_of_turn": leaf(mp.cos(phi / 2) - 1), "speed_of_leg": leaf(mp.tanh(R))}
        T.equal("      the way home: cosh of its rapidity is cosh(r)^2", mp.cosh(R) ** 2, lambda: mp.cosh(yy.turn_of_closed_walk(R, R)[1]), BOOK, 1e-40)
    for name, (leg, home, half, turn, speed) in exact_legs.items():
        out["cases"][name].update({"exp_i_phi": pair_leaf(turn), "cost_of_leg": leaf(leg), "home_cost": leaf(home), "tan_half_phi": leaf(half), "speed_of_leg": leaf(speed)})
    T.equal("largest possible turn, 90 degrees, here at r = 40", mp.pi / 2, lambda: yy.turn_of_closed_walk(40, 40)[0], BOOK, 1e-15)
    T.equal("      and at r = 200, where the entries of the tables have 174 digits", mp.pi / 2, lambda: yy.turn_of_closed_walk(200, 200)[0], BOOK, 1e-45)
    out["limit_deg"] = leaf(90)
    T.equal("small legs, r = 1/1000: phi/(r^2/2), the flat area", mpf(1), lambda: yy.turn_of_closed_walk(mpf("0.001"), mpf("0.001"))[0] / (mpf("0.001") ** 2 / 2), BOOK, 1e-6)
    T.equal("unequal legs r1 = 1/2, r2 = 3/2: 2 arctan(tanh(r1/2) tanh(r2/2))", 2 * mp.atan(mp.tanh(mpf(1) / 4) * mp.tanh(mpf(3) / 4)), lambda: yy.turn_of_closed_walk(mpf(1) / 2, mpf(3) / 2)[0], BOOK, 1e-40)
    T.over("two boosts along one line instead of two directions: the turn that is left, taken from 39.6 degrees", 30, lambda: 39.6 - abs(mp.degrees(2 * mp.arg(yy.way_home(yy.times(yy.boost_in_plane(0, r), yy.boost_in_plane(0, r)))[1][1][1]))))
    out["check"] = dict({"what": "The largest of all misses, in radians: the angle from the three tables, from the three angles of the triangle and from its area added up, each against 2 arctan(tanh^2(r/2)), and what is missing to a pure turn."},
                        **miss(worst, 1e-14))
    T.note("triangle", "three boosts that end at rest leave the turn phi = 2 arctan(tanh^2(r/2)), the area of their triangle", "the product of the three tables against the formula, the three angles and the area added up", len(cases), 1e-14)
    return out


# ------------------------------------------------------------------------------------------------ two exchanges

def two_exchanges(T):
    T.head("Two exchanges in a row")
    F = Fr
    out = {"what": "1 + J12 = (1 + J1)(1 + J2) + W1 W2 cos(loop), for any two exchanges. The loop angle is read off the two tables, as in the paper. For two boosts or two turns it is phi1 - phi2, the difference of their own phases, "
                   "and this difference is what loop_deg says below. A turn is written here as the rotation of a spinor, with the entries sin(theta/2) exp(i phi) and -sin(theta/2) exp(-i phi). In the paper's form its phase is phi - 90 degrees, when W = i sin(theta). "
                   "So when a turn follows a boost, the loop angle of the paper is loop_deg + 90 degrees, the last term is -W1 W2 sin(loop_deg), and J12 is complex.",
           "half_a_turn": "Turning one entry in the middle by half a turn changes loop by 180 degrees. The two costs then add up to 2 J1 J2 + 2 J1 + 2 J2, for any two exchanges.", "examples": {}}
    LOOPS = (0, 60, 90, 120, 180)
    for name, x, y in (("two_three", F(2), F(3)), ("two_two", F(2), F(2)), ("four_four", F(4), F(4))):
        J1, W1, J2, W2 = yy.cost(x), yy.skew(x), yy.cost(y), yy.skew(y)
        g = {"x": leaf(x, INPUT), "y": leaf(y, INPUT), "J1": leaf(J1), "W1": leaf(W1), "J2": leaf(J2), "W2": leaf(W2), "yin": leaf((1 + J1) * (1 + J2), note="(1 + J1)(1 + J2)"), "yang": leaf(W1 * W2, note="W1 W2"), "loops": {}}
        r1, r2 = mp.log(yy.high(x)), mp.log(yy.high(y))
        for deg in LOOPS:
            cosine = {0: F(1), 60: F(1, 2), 90: F(0), 120: F(-1, 2), 180: F(-1)}[deg]
            J12 = (1 + J1) * (1 + J2) + W1 * W2 * cosine - 1
            T.equal(f"boosts z = {x} and {y}, loop {deg} degrees: J12 from the product of the two tables", J12,
                    lambda: yy.table_cost(yy.times(yy.exchange("boost", amount=r2, phi=0), yy.exchange("boost", amount=r1, phi=mp.radians(deg)))).real, HAND, 1e-45)
            g["loops"][f"deg_{deg}"] = {"loop_deg": leaf(deg, INPUT), "cos": leaf(cosine), "yang_term": leaf(W1 * W2 * cosine), "J12": leaf(J12)}
            sine = {0: F(0), 60: surd(3, 2), 90: F(1), 120: surd(3, 2), 180: F(0)}[deg]
            sin_turn = sine * (yy.high(W1 * W2 + J1 * J2 * cosine) if deg in (60, 120) else W1 * W2 + J1 * J2 * cosine) / (yy.high(2 + J12) if deg in (60, 120) else 2 + J12)
            turn = mp.asin(yy.high(sin_turn))
            T.equal("      the body has turned by: sin = sin(loop) (W1 W2 + J1 J2 cos(loop))/(2 + J12)", turn, lambda: yy.turn_after_two(x, y, mp.radians(deg)), HAND, 1e-45)
            g["loops"][f"deg_{deg}"].update({"sin_turn": leaf(sin_turn), "turn_deg": leaf(mp.degrees(turn), note="the turn of the body that two boosts leave when their directions stand at this angle")})
        T.equal("      loop 0 is J(x y), loop 180 is J(x/y)", (yy.cost(x * y), yy.cost(x / y)), lambda: (g_value(g, 0), g_value(g, 180)))
        T.equal("      J(x y) + J(x/y) = 2 J(x) J(y) + 2 J(x) + 2 J(y)", 2 * J1 * J2 + 2 * J1 + 2 * J2, lambda: yy.cost(x * y) + yy.cost(x / y))
        g.update({"J_product": leaf(yy.cost(x * y)), "J_quotient": leaf(yy.cost(x / y)), "sum": leaf(yy.cost(x * y) + yy.cost(x / y)), "yin_alone": leaf((1 + J1) * (1 + J2) - 1, note="mean of J12 over all loops")})
        out["examples"][name] = g
    for x, y in ((F(7, 3), F(5, 11)), (F(-3, 2), F(4)), (F(-5), F(-1, 7))):
        T.equal(f"ratios {x} and {y}, all signs: the composition law of cost", F(0), lambda: yy.cost(x * y) + yy.cost(x / y) - 2 * yy.cost(x) * yy.cost(y) - 2 * yy.cost(x) - 2 * yy.cost(y))
    # two turns
    th1, th2 = mp.acos(mpf(3) / 5), mp.acos(mpf(5) / 13)
    turns = {"theta1_deg": leaf(mp.degrees(th1), INPUT), "theta2_deg": leaf(mp.degrees(th2), INPUT), "cos1": leaf(F(3, 5), INPUT), "cos2": leaf(F(5, 13), INPUT), "yin": leaf(F(3, 13)), "yang": leaf(F(-48, 65), note="W1 W2 = (4i/5)(12i/13)"), "loops": {}}
    for deg, value in ((0, F(-33, 65)), (90, F(3, 13)), (180, F(63, 65))):
        T.equal(f"turns with cos 3/5 and 5/13, loop {deg} degrees: 1 + J12", value,
                lambda: 1 + yy.table_cost(yy.times(yy.exchange("turn", amount=th2), yy.exchange("turn", amount=th1, phi=mp.radians(deg)))).real, HAND, 1e-45)
        turns["loops"][f"deg_{deg}"] = {"loop_deg": leaf(deg, INPUT), "J12": leaf(value - 1)}
    T.equal("      loop 0 adds the angles, loop 180 takes their difference: cos(theta1 + theta2), cos(theta1 - theta2)", (F(-33, 65), F(63, 65)), lambda: (mp.cos(th1 + th2), mp.cos(th1 - th2)), BOOK, 1e-45)
    out["two_turns"] = turns
    # a boost and then a turn
    r1, a2 = mp.log(2), mp.acos(mpf(3) / 5)
    costs, skews = (yy.cost_at(r1, 0), yy.cost_at(0, a2)), (yy.skew_at(r1, 0), yy.skew_at(0, a2))
    mixed = {"x": leaf(F(2), INPUT), "cos2": leaf(F(3, 5), INPUT), "J1": leaf(F(1, 4)), "W1": leaf(F(3, 4)), "J2": leaf(F(-2, 5)), "W2": pair_leaf(Q(0, F(4, 5))), "yin": leaf(F(3, 4)), "loops": {}}
    for deg, sine in ((0, 0), (30, F(1, 2)), (90, 1), (180, 0)):
        value = Q(F(3, 4), -F(3, 5) * sine)
        T.equal(f"a boost (z = 2), then a turn (cos 3/5), loop {deg} degrees: 1 + J12 = 3/4 - (3/5) i sin(loop)", value,
                lambda: 1 + yy.table_cost(yy.times(yy.exchange("turn", amount=a2), yy.exchange("boost", amount=r1, phi=mp.radians(deg)))), HAND, 1e-45)
        mixed["loops"][f"deg_{deg}"] = {"loop_deg": leaf(deg, INPUT), "J12": pair_leaf(value - 1)}
        boost, turn = yy.exchange("boost", amount=r1, phi=mp.radians(deg)), yy.exchange("turn", amount=a2)
        T.equal("      the loop angle read off the two tables is 90 degrees more", mp.expj(mp.radians(deg + 90)), lambda: yy.loop_phase(boost, turn, *skews), HAND, 1e-45)
        T.equal("      with that angle the law of cosines gives the same: (1 + J1)(1 + J2) + W1 W2 cos(loop + 90)", value, lambda: yy.two_costs(costs[0], skews[0], costs[1], skews[1], deg + 90), HAND, 1e-45)
        T.equal("      the turn first and the boost after it: 90 degrees less, and 3/4 + (3/5) i sin(loop)", (mp.expj(mp.radians(deg - 90)), value.conj()),
                lambda: (yy.loop_phase(yy.exchange("turn", amount=a2, phi=mp.radians(deg)), yy.exchange("boost", amount=r1), *skews[::-1]), 1 + yy.table_cost(yy.times(yy.exchange("boost", amount=r1), yy.exchange("turn", amount=a2, phi=mp.radians(deg))))), HAND, 1e-45)
    out["boost_then_turn"] = mixed
    T.over("the law of cosines without the 90 degrees, for the boost and the turn at loop 0: its miss against the product of the two tables", 0.5,
           lambda: abs(yy.two_costs(costs[0], skews[0], costs[1], skews[1], 0) - 1 - yy.table_cost(yy.times(yy.exchange("turn", amount=a2), yy.exchange("boost", amount=r1)))))
    # any two exchanges
    rng, tries = random.Random(SEED + 2), 300
    g = lambda: Q(Fr(rng.randint(-9, 9), rng.randint(1, 5)), Fr(rng.randint(-9, 9), rng.randint(1, 5)))

    def general():
        bad = done = 0
        while done < tries:
            E1, E2 = ((g(), g()), (g(), g())), ((g(), g()), (g(), g()))
            if yy.det(E1) == 0 or yy.det(E2) == 0:
                continue
            done += 1
            yin, yang, both = yy.one_after_the_other(E1, E2)
            J1, J2 = yy.table_cost(E1), yy.table_cost(E2)
            turned = (E1[0], (-E1[1][0], -E1[1][1]))
            _, yang2, both2 = yy.one_after_the_other(turned, E2)
            bad += not (both == yin + yang and yang2 == -yang and both + both2 - 2 == 2 * J1 * J2 + 2 * J1 + 2 * J2)
        return bad

    def any_kind():
        """D' E(zeta) D with complex fractions in all places. w = exp(zeta/2), so the ratio is z = w^2, and nothing is rounded"""
        bad = done = 0
        while done < tries:
            w1, w2, *units = [g() for _ in range(10)]
            if 0 in (w1, w2, *units) or 1 in (w1 ** 4, w2 ** 4):
                continue
            done += 1
            E = [((x * (w + 1 / w) / 2 * u, x * (w - 1 / w) / 2 * v), (y * (w - 1 / w) / 2 * u, y * (w + 1 / w) / 2 * v)) for w, (x, y, u, v) in ((w1, units[:4]), (w2, units[4:]))]
            (J1, W1), (J2, W2) = ((yy.cost(w * w), yy.skew(w * w)) for w in (w1, w2))
            h = yy.loop_phase(*E, W1, W2)
            bad += not (yy.table_cost(E[0]) == J1 and yy.table_cost(E[1]) == J2 and h == units[6] * units[0] / (units[7] * units[1]) and yy.one_after_the_other(*E)[2] == (1 + J1) * (1 + J2) + W1 * W2 * (h + 1 / h) / 2)
        return bad
    T.equal(f"{tries} random pairs of any two kinds, complex ratios and complex units: how many miss the law of cosines with the loop angle read off the tables", 0, any_kind)
    bad = T.equal(f"{tries} random pairs of exchanges with fractions as entries: how many miss 1 + J12 = yin + yang, the change of sign after half a turn, or the sum 2 J1 J2 + 2 J1 + 2 J2", 0, general)
    out["random_pairs"] = {"tested": leaf(tries, INPUT), "failed": leaf(bad)}
    T.note("two_exchanges", "1 + J12 = (1 + J1)(1 + J2) + yang term, and half a turn in the middle leaves J12 + J12' = 2 J1 J2 + 2 J1 + 2 J2", "with eight letters, and for random pairs of tables in fractions", tries)
    T.equal("the yang term averaged over 24 evenly spread loops, z = 2 and 3: the mean of 1 + J12 is the yin product 25/12", F(25, 12),
            lambda: mp.fsum(yy.two_costs(yy.high(F(1, 4)), yy.high(F(3, 4)), yy.high(F(2, 3)), yy.high(F(4, 3)), 15 * k) for k in range(24)) / 24, HAND, 1e-45)
    return out


def breaks(T):
    T.head("There and straight back, and three ways to break the law")
    F = Fr
    say = {"loop": ("the mean over the loop: 1 + J12 = (1 + J1)(1 + J2)", "J12 = W^2"), "sheets": ("the cost alone: W is read as +sqrt(J (J + 2)) on both sides", "J12 = 2 W^2"), "mirror": ("one entry only: 1 + J = z, W as before", "J12 = -W^2")}
    out = {"what": "An exchange z is taken back at once by 1/z, with loop 0. The law gives J12 = 0: the two together are the even exchange, z = 1. Each break puts out one of three lamps and leaves the other two on.",
           "rules": {k: dict({"what": a}, result=words(b)) for k, (a, b) in say.items()}, "at": {}}
    z = Letter("z")
    W2 = yy.skew(z) ** 2
    for k, factor in ((None, 0), ("loop", 1), ("sheets", 2), ("mirror", -1)):
        T.holds(f"z, then 1/z, {'the law' if k is None else 'broken: ' + k}: J12 = {factor} x W^2", lambda: yy.there_and_back(z, k) == factor * W2)
    for x, name in ((F(2), "z_2"), (F(3), "z_3"), (F(4), "z_4")):
        w = {F(2): F(9, 16), F(3): F(16, 9), F(4): F(225, 64)}[x]
        T.equal(f"at z = {x}: the law, loop, sheets, mirror", (F(0), w, 2 * w, -w), lambda: tuple(yy.there_and_back(x, k) for k in (None, "loop", "sheets", "mirror")))
        out["at"][name] = {"z": leaf(x, INPUT), "law": leaf(F(0)), "loop": leaf(w), "sheets": leaf(2 * w), "mirror": leaf(-w)}

    def lamps(k):
        """the loop shows; giving differs from getting; both sides see one cost. Read at z = 2, and at z = 2 and 3 for the loop."""
        J, W = yy.cost, yy.skew
        if k == "sheets":
            W = lambda x: abs(yy.skew(x))
        if k == "mirror":
            J = lambda x: x - 1
        J12 = lambda sign: (1 + J(F(2))) * (1 + J(F(3))) + (0 if k == "loop" else sign * W(F(2)) * W(F(3))) - 1
        return int(J12(1) != J12(-1)), int(W(F(2)) != W(F(1, 2))), int(J(F(2)) == J(F(1, 2)))
    rows = []
    for k, want in ((None, (1, 1, 1)), ("loop", (0, 1, 1)), ("sheets", (1, 0, 1)), ("mirror", (1, 1, 0))):
        T.equal(f"lamps for {'the law' if k is None else k}: the loop shows, giving differs from getting, both sides see one cost", want, lambda: lamps(k))
        rows.append([k or "law", *want])
    out["lamps"] = table("1 = on, 0 = out", ["rule", "loop_shows", "giving_differs_from_getting", "both_sides_see_one_cost"], rows)
    return out


def g_value(g, deg):
    return Fr(g["loops"][f"deg_{deg}"]["J12"]["exact"])


# ------------------------------------------------------------------------------------------------ 7. four massless particles

def four_point(T):
    T.head("Four massless particles: the two color orders of gluons, and gravitons")
    F = Fr
    out = {"what": "s = (p1+p2)^2, t = (p1+p3)^2, u = (p1+p4)^2, J_t = 2t/s = cos(theta) - 1, J_u = 2u/s = -cos(theta) - 1, W^2 = J_t (J_t + 2) = -J_t J_u = -4tu/s^2. Particles 1 and 2 have negative helicity, all momenta counted as incoming.",
           "gauge": words("|A(1,2,4,3)| = 2/|J_t|", note="one color order of four gluons, coupling left out; the other order, A(1,2,3,4), gives 2/|J_u|"),
           "gravity": words("|M| = 4 kappa^2 |s|/|W|^2 = (8/3) kappa^2 |s| |z^2 {J, z}|", note="four gravitons; kappa^2 = 8 pi G; with kappa^2 = 32 pi G the factor is (kappa/2)^2"),
           "bend": words("z^2 {J, z} = -3/(2 W^2)", note="{J, z} is the Schwarzian derivative"), "points": {}, "exact_points": {}}
    limit = 1e-14
    worst = {"sum": mpf(0), "gauge": mpf(0), "skew": mpf(0), "bend": mpf(0), "direct": mpf(0), "crossed": mpf(0)}
    phase = mp.expj(mpf("0.37") / 2)
    for E in (F(1), F(37, 10), F(25, 2)):
        for deg in (20, 45, 60, 90, 120, 155):
            th = mp.radians(deg)
            f = yy.four_point(yy.high(E), mp.cos(th / 2), mp.sin(th / 2), phase)
            z = mp.expj(th)
            Jt, Ju, W = yy.cost(z).real, yy.cost(-z).real, yy.skew(z)
            s = 4 * yy.high(E) ** 2
            S = yy.bend_of_cost(z)
            worst["sum"] = max(worst["sum"], *(abs(x) for x in f["sum_of_momenta"]))
            worst["crossed"] = max(worst["crossed"], abs(2 * f["t"] / f["s"] - Jt), abs(2 * f["u"] / f["s"] - Ju), abs(Ju + Jt + 2), abs(W ** 2 + Jt * Ju), abs(W ** 2 + 4 * f["t"] * f["u"] / f["s"] ** 2))
            worst["gauge"] = max(worst["gauge"], abs(abs(f["order_t"]) * abs(Jt) / 2 - 1), abs(abs(f["order_u"]) * abs(Ju) / 2 - 1))
            M = abs(f["gravity"])
            worst["skew"] = max(worst["skew"], abs(M * abs(W) ** 2 / (4 * s) - 1))
            worst["bend"] = max(worst["bend"], abs(M / (mpf(8) / 3 * s * abs(S)) - 1))
            worst["direct"] = max(worst["direct"], abs(abs(f["gravity_direct"]) / M - 1))
            name = f"E_{str(float(E)).replace('.0', '').replace('.', '_')}_deg_{deg}"
            read = {"W_squared_abs": leaf(abs(W) ** 2), "gauge_t_from_spinors": leaf(abs(f["order_t"])), "gauge_u_from_spinors": leaf(abs(f["order_u"])), "gravity_from_spinors": leaf(M), "gravity_from_closed_formula": leaf(abs(f["gravity_direct"])),
                    "gravity_from_bend": leaf(mpf(8) / 3 * s * abs(S))}
            out["points"][name] = {"E": leaf(E, INPUT), "theta_deg": leaf(deg, INPUT), "s": leaf(4 * E * E), "J_t": leaf(Jt), "J_u": leaf(Ju), "abs_W": leaf(abs(W)), "gauge_t": leaf(2 / abs(Jt)), "gauge_u": leaf(2 / abs(Ju)),
                                   "gravity_over_kappa2": leaf(4 * s / abs(W) ** 2), "bend": leaf(S.real, note="z^2 {J, z}"), **read}
    names = {"sum": "the four momenta add up to zero", "crossed": "J_t, J_u = -(J_t + 2), W^2 = -J_t J_u = -4tu/s^2", "gauge": "|A(1,2,4,3)| = 2/|J_t| and |A(1,2,3,4)| = 2/|J_u|", "skew": "|M|/kappa^2 = 4|s|/|W|^2",
             "bend": "|M|/kappa^2 = (8/3)|s||z^2{J,z}|", "direct": "the relation of Kawai, Lewellen and Tye against the closed formula of Berends, Giele and Kuijf"}
    out["checks"] = {}
    for k, what in names.items():
        T.under(f"{len(out['points'])} points (three energies, six angles), {what}: worst miss", 1e-40, lambda: worst[k])
        out["checks"][k] = dict({"what": what}, **miss(worst[k], limit))
    out["points_tested"] = leaf(len(out["points"]), INPUT)
    T.note("gluons", "|A(1,2,4,3)| = 2/|J_t| and |A(1,2,3,4)| = 2/|J_u|", "spinors at three energies and six angles", len(out["points"]), limit)
    T.note("gravitons", "|M|/kappa^2 = 4|s|/|W|^2 = (8/3)|s||z^2 {J, z}|", "spinors at three energies and six angles, by two formulas for the amplitude", len(out["points"]), limit)
    # exact points: rational half angles
    for name, (c, s_) in {"half_3_4": (F(4, 5), F(3, 5)), "half_5_12": (F(12, 13), F(5, 13)), "half_8_15": (F(15, 17), F(8, 17)), "half_12_5": (F(5, 13), F(12, 13))}.items():
        Jt, Ju = -2 * s_ ** 2, -2 * c ** 2
        f = yy.four_point(F(1), c, s_, Q(F(3, 5), F(4, 5)))
        T.equal(f"exactly, cos(theta/2) = {c}: J_t, J_u, and the squares of the two orders and of gravity", (Jt, Ju, 4 / Jt ** 2, 4 / Ju ** 2, (16 / (Jt * Ju)) ** 2),
                lambda: (2 * f["t"] / f["s"], 2 * f["u"] / f["s"], f["order_t"].size2(), f["order_u"].size2(), f["gravity"].size2()))
        T.equal("      the closed formula gives the same size", (16 / (Jt * Ju)) ** 2, lambda: f["gravity_direct"].size2(), BOOK)
        out["exact_points"][name] = {"cos_half": leaf(c, INPUT), "sin_half": leaf(s_, INPUT), "J_t": leaf(Jt), "J_u": leaf(Ju), "minus_W2": leaf(-Jt * (Jt + 2), note="-W^2 = sin^2(theta)"), "gauge_t": leaf(-2 / Jt), "gauge_u": leaf(-2 / Ju),
                                     "gravity_over_kappa2_s": leaf(4 / (-Jt * (Jt + 2)))}
    T.equal("45 degrees: |A(1,2,4,3)| = 1/sin^2(22.5) = 4 + 2 sqrt 2, |A(1,2,3,4)| = 1/cos^2(22.5) = 4 - 2 sqrt 2", (4 + 2 * surd(2), 4 - 2 * surd(2)),
            lambda: (lambda f: (abs(f["order_t"]), abs(f["order_u"])))(yy.four_point(mpf(1), mp.cos(mp.pi / 8), mp.sin(mp.pi / 8), phase)), HAND, 1e-45)
    T.over("the order 1 2 3 4 set beside 2/|J_t| at 45 degrees: relative miss", 0.8, lambda: abs((4 - 2 * surd(2)) / (4 + 2 * surd(2)) - 1))
    # the three angles that everybody knows
    out["at_angle"] = {}
    for deg, (Jt, w2, one, other, grav) in {60: (F(-1, 2), F(3, 4), F(4), F(4, 3), F(16, 3)), 90: (F(-1), F(1), F(2), F(2), F(4)), 120: (F(-3, 2), F(3, 4), F(4, 3), F(4), F(16, 3))}.items():
        th = mp.radians(deg)
        T.equal(f"{deg} degrees: J_t, |W|^2, the two orders, gravity over (kappa^2 s), from the spinors", (Jt, w2, one, other, grav),
                lambda: (lambda f: ((2 * f["t"] / f["s"]).real, abs(4 * f["t"] * f["u"] / f["s"] ** 2), abs(f["order_t"]), abs(f["order_u"]), abs(f["gravity"] / f["s"])))(yy.four_point(mpf(1), mp.cos(th / 2), mp.sin(th / 2), phase)), HAND, 1e-45)
        out["at_angle"][f"deg_{deg}"] = {"theta_deg": leaf(deg, INPUT), "J_t": leaf(Jt), "J_u": leaf(-Jt - 2), "W_squared_abs": leaf(w2), "gauge_t": leaf(one), "gauge_u": leaf(other), "gravity_over_kappa2_s": leaf(grav)}
    # the same collision with the names of the particles exchanged: the three lines are the three channels
    out["channels"] = {"what": "One collision with half angle 3-4-5, E = 1, read three times with the names of the particles exchanged. J = 2t/s is real each time. It is a turn when s is the energy, a boost when u is, a trade when t is. "
                               "Exchanging t and u is z to -z. The absolute values of the amplitudes keep their form in J and W."}
    for name, names_, energy, kind, z, (s_t, t_t, u_t) in (("turn", (0, 1, 2, 3), "s", "turn", Q(F(7, 25), F(24, 25)), (F(4), F(-36, 25), F(-64, 25))), ("boost", (0, 3, 2, 1), "u", "boost", F(4), (F(-64, 25), F(-36, 25), F(4))),
                                                            ("trade", (0, 3, 1, 2), "t", "trade", F(-4), (F(-64, 25), F(4), F(-36, 25)))):
        J, W = Q.of(yy.cost(z)).re, yy.skew(z)
        w2 = J * (J + 2)
        one, grav = 2 / abs(J), 4 * abs(s_t) / abs(w2)
        f = yy.four_point(F(1), F(4, 5), F(3, 5), Q(F(3, 5), F(4, 5)), names=names_)
        T.equal(f"{energy} is the energy: s, t, u, then J = 2t/s and its kind", (s_t, t_t, u_t, J, kind), lambda: (f["s"], f["t"], f["u"], 2 * f["t"] / f["s"], yy.kind_of_cost(Q.of(2 * f["t"] / f["s"]).re)))
        T.equal(f"      it is the J of z = {show(z)}; squares of |A| = 2/|J| and |M|/kappa^2 = 4|s|/|W|^2", (J, one ** 2, grav ** 2), lambda: (yy.cost(z), f["order_t"].size2(), f["gravity"].size2()))
        out["channels"][name] = {"energy_channel": words(energy), "s": leaf(s_t), "t": leaf(t_t), "u": leaf(u_t), "z": pair_leaf(Q.of(z)), "J": leaf(J), "W": pair_leaf(Q.of(W)), "gauge_t": leaf(one), "gravity_over_kappa2": leaf(grav)}
    # the bend of the cost map
    for z in (F(2), F(-3), Q(1, 1), Q(F(1, 2), F(7, 10))):
        T.equal(f"z^2 {{J, z}} at z = {show(z)}: -3/(2 W^2) = -3/(2 J (J + 2))", -F(3, 2) / yy.skew(z) ** 2, lambda: yy.bend_of_cost(z))
        T.equal("      = -6 z^2/(z^2 - 1)^2", -6 * z ** 2 / (z ** 2 - 1) ** 2, lambda: yy.bend_of_cost(z))
    # wrong rules
    wrong = {}
    for name, what, rule in (("square_of_one_order", "|s| times the square of one order", lambda Jt, Ju: 4 / Jt ** 2), ("one_order_alone", "one order alone, 2/|J_t|", lambda Jt, Ju: 2 / abs(Jt))):
        Jt, Ju = mp.cos(mp.pi / 3) - 1, -mp.cos(mp.pi / 3) - 1
        right = 4 / (-Jt * (Jt + 2))
        r = T.over(f"gravity as {what}, at 60 degrees: relative miss", 0.2, lambda: abs(rule(Jt, Ju) / right - 1))
        wrong[name] = {"what": what, "relative_miss_at_60_deg": leaf(r)}
    out["wrong_rules"] = wrong
    # near the forward direction gravity is s times gauge
    e = mpf(10) ** -10
    T.equal("nearly straight on, J_t = -10^-10: gravity over (kappa^2 s) divided by gauge", mpf(1), lambda: (4 / (e * (2 - e))) / (2 / e), HAND, 1e-9)
    other = {}
    for name, neg, key in (("1_and_3", (0, 2), "t"), ("1_and_4", (0, 3), "u")):
        c, s_ = F(4, 5), F(3, 5)
        f = yy.four_point(F(1), c, s_, Q(F(3, 5), F(4, 5)), negative=neg)
        share = {"t": s_ ** 2, "u": c ** 2}[key]
        base = 4 * 4 / (4 * s_ ** 2 * c ** 2)
        T.equal(f"negative helicity on {name.replace('_', ' ')} instead: |M| is smaller by ({key}/s)^4", (base * share ** 4) ** 2, lambda: f["gravity"].size2(), BOOK)
        other[name] = words(f"|M| = 4 kappa^2 |s|/|W|^2 ({key}/s)^4")
    out["other_helicities"] = dict({"what": "The formula with the numerator |s| belongs to negative helicity on 1 and 2. For the other pairs the same 1/|W|^2 stands with one more factor."}, **other)
    return out


# ------------------------------------------------------------------------------------------------ 8. the field of a body at rest

def schwarzschild(T):
    T.head("The field of a body at rest, in cost and skew alone")
    F = Fr
    out = {"what": "The body does not spin. z = rho/rho_H is the distance on the flat (isotropic) map over the horizon's, u = ln z. J = cosh u - 1, W = sinh u. ds^2 = J/(J+2) c^2 dt^2 - (GM/c^2)^2 (2+J)^2 (du^2 + dOmega^2).",
           "clock": words("N = J/W = sqrt(J/(J+2)) = tanh(u/2)", note="a clock that stands still there, against one that stands still far away"), "distance": words("R = (GM/c^2)(2 + J)"), "horizon": words("J = 0"), "places": {}}
    places = {  # z, J, W, N, R/GM by hand
        "z_1": (F(1), F(0), F(0), F(0), F(2)), "z_3_2": (F(3, 2), F(1, 12), F(5, 12), F(1, 5), F(25, 12)), "z_2": (F(2), F(1, 4), F(3, 4), F(1, 3), F(9, 4)), "z_3": (F(3), F(2, 3), F(4, 3), F(1, 2), F(8, 3)),
        "z_4": (F(4), F(9, 8), F(15, 8), F(3, 5), F(25, 8)), "z_5": (F(5), F(8, 5), F(12, 5), F(2, 3), F(18, 5)), "z_6": (F(6), F(25, 12), F(35, 12), F(5, 7), F(49, 12)), "z_9": (F(9), F(32, 9), F(40, 9), F(4, 5), F(50, 9)), "z_19": (F(19), F(162, 19), F(180, 19), F(9, 10), F(200, 19)),
        "z_199": (F(199), F(19602, 199), F(19800, 199), F(99, 100), F(20000, 199))}
    for name, (z, J, W, N, R) in places.items():
        T.equal(f"z = {z}: J, W, clock rate N, distance R c^2/GM", (J, W, N, R), lambda: tuple(yy.field(z)[k] for k in ("J", "W", "clock", "distance")))
        T.equal("      N^2 = J/(J + 2) = 1 - 2/R", (N * N, N * N), lambda: (J / (J + 2), 1 - 2 / R))
        if W:
            T.equal("      N = J/W, R = W^2/J", (N, R), lambda: (yy.cost(z) / yy.skew(z), yy.skew(z) ** 2 / yy.cost(z)))
        out["places"][name] = {"z": leaf(z, INPUT), "u": leaf(mp.log(yy.high(z))), "J": leaf(J), "W": leaf(W), "clock": leaf(N), "distance": leaf(R), "distance_over_horizon": leaf(R / 2), "riemann_squared": leaf(48 / R ** 6, note="squared Riemann tensor in units of (c^2/GM)^4")}
    for name, R, what in (("light_ring", 3, "light goes round in a circle"), ("last_bound_circle", 4, "the innermost circle a body can fall onto from far away"), ("last_stable_circle", 6, "the innermost stable circle")):
        J = R - 2
        z = 1 + J + mp.sqrt(J * (J + 2))
        T.equal(f"R = {R} GM/c^2, {what}: J, N^2", (F(J), F(R - 2, R)), lambda: (yy.field(z)["J"], yy.field(z)["clock"] ** 2), BOOK, 1e-45)
        out["places"][name] = {"what": what, "z": leaf(z), "u": leaf(mp.log(z)), "J": leaf(J), "W": leaf(mp.sqrt(J * (J + 2))), "clock": leaf(mp.sqrt(mpf(R - 2) / R)), "clock_squared": leaf(F(R - 2, R)), "distance": leaf(R), "distance_over_horizon": leaf(F(R, 2))}
    # circles, from the slope of N^2 = J/(J + 2)
    j = Letter("J")
    E2, aim2 = yy.circle_orbit(j)[0], yy.aim2(j)
    T.holds("a body on a circle at cost J: energy^2 = J^2/((J + 2)(J - 1))", lambda: E2 == j ** 2 / ((j + 2) * (j - 1)))
    T.equal("      last bound circle, J = 2: energy^2, the energy of a body at rest far away", F(1), lambda: E2.at(J=F(2)), BOOK)
    T.equal("      last stable circle, J = 4: energy^2, and its slope", (F(8, 9), F(0)), lambda: (E2.at(J=F(4)), E2.slope("J").at(J=F(4))), BOOK)
    T.equal("      light goes round where R/N is smallest: (R/N)^2 and its slope at J = 1", (F(27), F(0)), lambda: (aim2.at(J=F(1)), aim2.slope("J").at(J=F(1))), BOOK)
    out["places"]["last_bound_circle"]["orbit_energy"] = leaf(F(1), note="energy on this circle over rest energy")
    out["places"]["last_stable_circle"]["orbit_energy"] = leaf(2 * surd(2, 3), note="energy on this circle over rest energy, 2 sqrt(2)/3")
    out["places"]["light_ring"]["closest_aim"] = leaf(3 * surd(3), note="light aimed closer than this falls in; in GM/c^2, 3 sqrt(3)")
    for z in (F(2), F(3)):
        T.equal(f"the other sheet, z = 1/{z}: same J and R, the clock rate J/W has changed sign", (yy.cost(z), yy.cost(z) + 2, -yy.field(z)["clock"]), lambda: (yy.field(1 / z)["J"], yy.field(1 / z)["distance"], yy.cost(1 / z) / yy.skew(1 / z)))
    h = mpf(10) ** -20
    T.equal("near the horizon, u = 10^-20: N/u", F(1, 2), lambda: mp.tanh(h / 2) / h, HAND, 1e-38)
    T.equal("      pull at the horizon in c^4/GM: dN/du over R", F(1, 4), lambda: (1 / (2 * mp.cosh(h / 2) ** 2)) / 2, BOOK, 1e-38)
    out["pull_at_horizon"] = leaf(F(1, 4), note="in units of c^4/(GM)")
    empty_space(T, out)
    return out


def empty_space(T, out):
    """the field equations, the inside, and the third line"""
    F = Fr
    z = Letter("z")
    N, S = yy.field(z)["clock"], yy.field(z)["distance"]
    d = lambda f: z * f.slope("z")                                  # d/du
    T.holds("N = J/W and S = 2 + J solve the three equations of a field with nothing in it, for every z", lambda: all(x == 0 for x in yy.empty_field(N ** 2, S ** 2)))
    T.holds("      dS/du = N S: along a rod dR/dl = N, the distance grows at the rate of the clock", lambda: d(S) == N * S)
    T.holds("      S dN/du = 1: along a rod dN/dl = 1/R^2, the clock rate grows by Newton's inverse square", lambda: S * d(N) == 1)
    size = {}
    for law in ("clock_only", "scalar", "no_self_action", "unequal_columns"):
        N2, B2 = yy.squares(law, 2 / z)
        S2 = B2 * z ** 2 / 4
        left = yy.empty_field(N2, S2)
        T.breaks(f"      the law '{law}' in the same three equations", lambda: all(x == 0 for x in left))
        size[law] = max(abs((x / S2).at(z=F(8))) for x in left)
    outside = [F(3, 2), F(2), F(3), F(4), F(5), F(6), F(9), F(19)]
    places = outside + [1 / x for x in outside] + [-x for x in outside]
    rows = []

    def largest(g):
        ricci, square = curvature(g)
        return max(abs(ricci[a][b] / g[a].c[0]) for a in range(4) for b in range(4)), square

    def everywhere():
        bad = 0
        for x in places:
            top, square = largest(yy.metric_at(x))
            bad += not (top == 0 and square == 48 / (2 + yy.cost(x)) ** 6)
            rows.append([x, yy.cost(x), top, square])
        return bad
    bad = T.equal("the whole curvature from the metric, in fractions, at 24 places outside, on the other sheet and at negative z: how many have a Ricci tensor that is not zero or a squared Riemann tensor that is not 48/(2 + J)^6", 0, everywhere, BOOK)
    other = {}
    T.equal("      'clock_only' at z = 8 (U = 1/4): largest of the three left sides over S^2", F(1, 24), lambda: size["clock_only"])
    for law, value in size.items():
        T.equal(f"      '{law}' at z = 8: largest entry of its Ricci tensor, from the whole curvature; expected from the three equations", value, lambda: largest(yy.metric_at(8, law))[0], TWO)
        other[law] = leaf(value)
    out["empty_space"] = {"what": "The field equations of empty space say that the Ricci tensor is zero. N = J/W and R = (GM/c^2)(2 + J) fulfil them at every z that is not 0 or -1, checked with letters, and once more in fractions from the whole curvature.",
                          "distance_grows": words("dR/dl = N", note="l is the length along a rod that points away from the body"), "clock_grows": words("dN/dl = GM/(c^2 R^2)"),
                          "riemann_squared": words("48/(2 + J)^6", note="in units of (c^2/GM)^4"), "places_tested": leaf(len(places), INPUT), "places_failed": leaf(bad),
                          "places": table("Ricci: the largest entry with one index up. Riemann: the squared tensor. Units of c^2/GM", ["z", "J", "ricci", "riemann_squared"], rows),
                          "other_laws_at_z_8": dict({"what": "largest entry of the Ricci tensor of the comparison laws at U = GM/(c^2 rho) = 1/4, in units of (c^2/GM)^2"}, **other)}
    T.note("empty_space", "N = J/W and R = (GM/c^2)(2 + J) solve the field equations of empty space", "with letters, and the whole curvature in fractions", len(places) + 3)
    # the turns: the inside
    inside = {"what": "On the turns, z = exp(i chi), the same metric describes the inside. J falls from 0 at the horizon to -2 at the end, where R = 0. Time and space have changed places: N^2 is negative. "
                      "The time is counted from the horizon, on the clock that has the longest time: nothing that falls in has more than pi GM/c^3 until the end.",
              "J": words("J = cos(chi) - 1"), "distance": words("R = (GM/c^2)(1 + cos(chi))"), "clock_squared": words("N^2 = -tan^2(chi/2)"), "time": words("(GM/c^3)(chi + sin(chi))"), "cases": {}}
    for name, k, J, R, n2 in (("cos_3_5", F(1, 2), F(-2, 5), F(8, 5), F(-1, 4)), ("cos_0", F(1), F(-1), F(1), F(-1)), ("cos_minus_3_5", F(2), F(-8, 5), F(2, 5), F(-4))):
        T.equal(f"inside, tan(chi/2) = {k}: J, N^2, Ricci, squared Riemann", (J, n2, F(0), 48 / R ** 6), lambda: (lambda g: (yy.cost(Q((1 - k * k) / (1 + k * k), 2 * k / (1 + k * k))).re, g[0].c[0], *largest(g)))(yy.metric_inside(k)), HAND)
        chi = 2 * mp.atan(yy.high(k))
        T.equal("      time since the horizon: chi + sin(chi)", chi + mp.sin(chi), lambda: mp.quad(lambda x: 1 + mp.cos(x), [0, chi]), HAND, 1e-40)
        inside["cases"][name] = {"chi_deg": leaf(mp.degrees(chi)), "J": leaf(J), "distance": leaf(R), "clock_squared": leaf(n2), "time": leaf(chi + mp.sin(chi)), "riemann_squared": leaf(48 / R ** 6)}
    T.equal("      from the horizon to the end: pi GM/c^3", mp.pi, lambda: mp.quad(lambda x: 1 + mp.cos(x), [0, mp.pi]), BOOK, 1e-40)
    inside["whole_time"] = leaf(mp.pi, note="in GM/c^3")
    out["inside"] = inside
    # the trades: a body of negative mass
    T.equal("on the trades, z = -2: J, R c^2/GM, N^2", (F(-9, 4), F(-1, 4), F(9)), lambda: (yy.cost(F(-2)), yy.field(F(-2))["distance"], yy.field(F(-2))["clock"] ** 2))
    out["on_the_trades"] = {"what": "On the trades R = (GM/c^2)(2 + J) is negative or zero. This is the same solution with a body of negative mass at the distance |R|. The equations allow it. Nothing here says that such bodies exist.",
                            "example": {"z": leaf(-2, INPUT), "J": leaf(F(-9, 4)), "distance": leaf(F(-1, 4)), "clock_squared": leaf(F(9))}}


# ------------------------------------------------------------------------------------------------ 9. the Sun

SUN_SOURCES = {"GM": "gravitational parameter of the Sun, m^3/s^2, JPL ephemeris DE405", "R": "nominal solar radius, m, IAU 2015 Resolution B3", "AU": "astronomical unit, m, IAU 2012 Resolution B2, exact",
               "c": "speed of light, m/s, exact", "mars_AU": "mean distance of Mars from the Sun, AU", "mercury_a": "semi-major axis of Mercury's orbit, m", "mercury_e": "eccentricity of Mercury's orbit", "mercury_days": "Mercury's year, days"}


def solar_tests(T):
    T.head("The Sun: four classical tests, and three laws that fail one")
    out = {"what": "The field of a body at rest with the mass of the Sun, worked out at full strength, nothing adjusted. The other laws agree on the redshift and fail elsewhere.",
           "inputs": {k: leaf(int(v) if v.isdigit() else float(v), INPUT, None, source=SUN_SOURCES[k]) for k, v in yy.SUN.items()}, "laws": {}}
    say = {"cost_and_skew": "N = J/W, R = (GM/c^2)(2 + J)", "clock_only": "only clocks slow down, space stays flat", "scalar": "clocks and rulers change alike (Nordström's scalar field)", "no_self_action": "the field does not act on itself: N^2 = 1 - 2U, B^2 = 1 + 2U",
           "unequal_columns": "the two entries of the body are not equal and opposite: N = (1 - 3U/4)/(1 + U/4), B = (1 + U/4)^2"}
    mu = mpf(yy.SUN["GM"]) / mpf(yy.SUN["c"]) ** 2
    U = mu / mpf(yy.SUN["R"])
    arc = yy.second_of_arc()
    first = {"redshift": U, "bending": 4 * U / arc, "echo": None, "mercury": 6 * mp.pi * mu / (mpf(yy.SUN["mercury_a"]) * (1 - mpf(yy.SUN["mercury_e"]) ** 2)) * 36525 / mpf(yy.SUN["mercury_days"]) / arc}
    want = {"cost_and_skew": ("2.1225e-6", "1.7512", "247.24", "42.98"), "clock_only": ("2.1225e-6", "0.8756", "123.62", "21.49"), "scalar": ("2.1225e-6", "0", "0", "-7.163"), "no_self_action": ("2.1225e-6", "1.7512", "247.24", "57.31"),
            "unequal_columns": ("2.1225e-6", "1.3134", "185.43", "32.24")}
    for law, (a, b, c, d) in want.items():
        red = T.equal(f"{law}: redshift of light from the Sun's surface", mpf(a), lambda: yy.redshift(law), TWO, 5e-5)
        ben = T.equal("      bending at the Sun's edge, seconds of arc", mpf(b), lambda: yy.bending(law) / arc, TWO, 5e-5)
        ech = T.equal("      extra delay of a radar echo from Mars behind the Sun, microseconds", mpf(c), lambda: yy.echo_delay(law) * 10 ** 6, TWO, 5e-5)
        mer = T.equal("      advance of Mercury's perihelion, seconds of arc in a century", mpf(d), lambda: yy.perihelion(law) / arc, TWO, 2e-4)
        out["laws"][law] = {"what": say[law], "redshift": leaf(red, tol=1e-10), "bending_arcsec": leaf(ben if b != "0" else 0, tol=1e-10), "echo_us": leaf(ech if c != "0" else 0, tol=1e-10), "mercury_arcsec": leaf(mer, tol=1e-10)}
    full = out["laws"]["cost_and_skew"]
    T.equal("bending against 4GM/b + (15 pi/4)(GM/b)^2, b the straight line's distance", yy.bending("cost_and_skew"), lambda: (lambda q: 4 * q + 15 * mp.pi / 4 * q * q)(U / ((1 + U / 2) ** 3 / (1 - U / 2))), BOOK, 1e-9)
    T.equal("Mercury against 6 pi GM/(a (1 - e^2)) for each orbit", first["mercury"], lambda: yy.perihelion("cost_and_skew") / arc, BOOK, 1e-6)
    T.equal("echo against 4GM/c^3 ln(4 r1 r2/b^2)", 4 * mu / mpf(yy.SUN["c"]) * mp.log(4 * mpf(yy.SUN["AU"]) ** 2 * mpf(yy.SUN["mars_AU"]) / mpf(yy.SUN["R"]) ** 2) * 10 ** 6, lambda: yy.echo_delay("cost_and_skew") * 10 ** 6, BOOK, 1e-3)
    T.over("clocks alone: bending relative to the full law, off by", 0.49, lambda: abs(out["laws"]["clock_only"]["bending_arcsec"]["value"] / full["bending_arcsec"]["value"] - 1))
    T.over("clocks and rulers that change alike: bending, off by the whole", 0.99, lambda: abs(out["laws"]["scalar"]["bending_arcsec"]["value"] / full["bending_arcsec"]["value"] - 1))
    T.over("no self action: Mercury relative to the full law, off by", 0.33, lambda: abs(out["laws"]["no_self_action"]["mercury_arcsec"]["value"] / full["mercury_arcsec"]["value"] - 1))
    T.over("unequal entries: bending relative to the full law, off by", 0.24, lambda: abs(out["laws"]["unequal_columns"]["bending_arcsec"]["value"] / full["bending_arcsec"]["value"] - 1))
    measured(T, out, full)
    J = 1 / U + U / 4 - 1                                          # J = (z + 1/z)/2 - 1 with z = 2/U
    T.equal("at the Sun's surface J = (z + 1/z)/2 - 1 with z = 2/U", J, lambda: yy.cost(2 / U), HAND, 1e-45)
    out["at_the_surface"] = {"potential": leaf(U), "J": leaf(J), "W": leaf(yy.skew(2 / U)), "clock": leaf(yy.field(2 / U)["clock"])}
    return out


def measured(T, out, full):
    """what has been measured, from the papers named. gamma is the usual number for how much space is curved by a unit of mass; the
    bending of light and the delay of an echo are both (1 + gamma)/2 times the full value."""
    c = mpf(yy.SUN["c"])
    far, near = yy.redshift("cost_and_skew") * c, yy.redshift("cost_and_skew", seen_from="AU") * c
    T.equal("redshift of sunlight as a speed, m/s: seen from far away, and from the distance of the Earth", (mpf("636.31"), mpf("633.35")), lambda: (far, near), BOOK, 1e-5)
    m = {"what": "Measured values, quoted from the papers named, beside the four tests. gamma = 1 in the law of cost and skew.",
         "redshift_m_per_s": leaf(638, INPUT, None, source="Gonzalez Hernandez et al., Astronomy & Astrophysics 643, A146 (2020)"), "redshift_error": leaf(6, INPUT, None), "law_redshift_m_per_s": leaf(far, tol=1e-10),
         "law_redshift_at_earth_m_per_s": leaf(near, tol=1e-10, note="light that arrives at the distance of the Earth; the Earth's own field takes off another 0.2"),
         "bending_gamma": leaf(0.99992, INPUT, None, source="Lambert and Le Poncin-Lafitte, Astronomy & Astrophysics 529, A70 (2011), radio sources seen near the Sun"), "bending_gamma_error": leaf(0.00012, INPUT, None),
         "echo_gamma": leaf(1, INPUT, None, source="Reasenberg et al., Astrophysical Journal 234, L219 (1979), radar echoes from the Viking landers on Mars"), "echo_gamma_error": leaf(0.002, INPUT, None),
         "delay_gamma_minus_1": leaf(2.1e-5, INPUT, None, source="Bertotti, Iess and Tortora, Nature 425, 374 (2003), radio signals of the Cassini probe"), "delay_gamma_minus_1_error": leaf(2.3e-5, INPUT, None),
         "mercury_arcsec": leaf(42.9799, INPUT, None, source="Park et al., Astronomical Journal 153, 121 (2017), table 3, ranging to the MESSENGER probe"), "mercury_error": leaf(0.0009, INPUT, None)}
    ben, echo = mpf(full["bending_arcsec"]["value"]), mpf(full["echo_us"]["value"])
    m["bending_arcsec"] = leaf(ben * (1 + mpf("0.99992")) / 2, tol=1e-10, note="(1 + gamma)/2 times the law's value")
    m["bending_error"] = leaf(ben * mpf("0.00012") / 2, tol=1e-10)
    m["echo_us"] = leaf(echo, tol=1e-10, note="(1 + gamma)/2 times the law's value")
    m["echo_error"] = leaf(echo * mpf("0.002") / 2, tol=1e-10)
    # gamma as an observer would find it: from the integral over the path, and from the textbook's first order for the same path, which is (1 + gamma)/2 times the number here
    mu, R = mpf(yy.SUN["GM"]) / c ** 2, mpf(yy.SUN["R"])
    book = {"bending": 4 * mu / R, "echo": 4 * mu / c * (mp.asinh(mpf(yy.SUN["AU"]) / R) + mp.asinh(mpf(yy.SUN["mars_AU"]) * mpf(yy.SUN["AU"]) / R))}
    gamma = lambda law, k: 2 * {"bending": yy.bending, "echo": yy.echo_delay}[k](law) / book[k] - 1
    for name, value, error, law in (("redshift in m/s, seen from the distance of the Earth", 638, 6, lambda: near), ("bending: gamma, read off the integral over the path", 0.99992, 0.00012, lambda: gamma("cost_and_skew", "bending")),
                                    ("echo: gamma, read off the integral over the path", 1, 0.002, lambda: gamma("cost_and_skew", "echo")), ("Mercury, seconds of arc in a century", 42.9799, 0.0009, lambda: full["mercury_arcsec"]["value"])):
        T.equal(f"{name}: what was measured, and the law within the error of {error}", value, law, MEASURED, error / value)
    for law, value in (("clock_only", mpf(0)), ("scalar", mpf(-1)), ("unequal_columns", mpf(1) / 2)):
        got = T.equal(f"      '{law}': gamma read off the bending and off the echo", (value, value), lambda: (gamma(law, "bending"), gamma(law, "echo")), BOOK, 2e-5)
        T.over("      this gamma misses the one measured with radar echoes by so many times the error", 200, lambda: abs(got[1] - 1) / mpf("0.002"))
    for law, key, value, error in (("clock_only", "bending_arcsec", m["bending_arcsec"]["value"], m["bending_error"]["value"]), ("scalar", "bending_arcsec", m["bending_arcsec"]["value"], m["bending_error"]["value"]),
                                   ("no_self_action", "mercury_arcsec", 42.9799, 0.0009), ("unequal_columns", "bending_arcsec", m["bending_arcsec"]["value"], m["bending_error"]["value"])):
        T.over(f"      '{law}' misses the measured value by so many times the error", 1000, lambda: abs(out["laws"][law][key]["value"] - value) / error)
    out["measured"] = m
    T.note("sun", "redshift, bending of light, radar echo and Mercury, for the law and four others", "integrals along the path at full strength", 4 * len(out["laws"]), 2e-4)


# ------------------------------------------------------------------------------------------------ 10. a moving body

def mass_shell(T):
    T.head("The price of motion is its energy")
    F = Fr
    out = {"what": "A body of mass m that was set moving at price p has E = m (1 + p), |P| = m sqrt(p (p + 2)), and its clock shows 1 for every 1 + p of ours. (1 + J)^2 - W^2 = 1 times m^2 is E^2 - P^2 = m^2. Units c = 1.",
           "kinetic_energy": words("E - m = m p"), "cases": {}}
    cases = {"z_3_2": (F(3, 2), F(1, 12), F(13, 12), F(5, 12), F(5, 13)), "z_2": (F(2), F(1, 4), F(5, 4), F(3, 4), F(3, 5)), "z_3": (F(3), F(2, 3), F(5, 3), F(4, 3), F(4, 5)), "z_4": (F(4), F(9, 8), F(17, 8), F(15, 8), F(15, 17)),
             "z_5": (F(5), F(8, 5), F(13, 5), F(12, 5), F(12, 13)), "z_6": (F(6), F(25, 12), F(37, 12), F(35, 12), F(35, 37)), "z_7": (F(7), F(18, 7), F(25, 7), F(24, 7), F(24, 25))}
    for name, (z, p, E, P, v) in cases.items():
        T.equal(f"z = {z}, price {p}: E/m, |P|/m, v/c, lab time per own time", (E, P, v, E), lambda: (lambda b: (b["energy"], b["momentum"], b["speed"], b["lab_time"]))(yy.moving_body(yy.price(yy.cost(z)))))
        T.equal("      E^2 - P^2, and v from the ratio z: (z^2 - 1)/(z^2 + 1)", (F(1), v), lambda: (E * E - P * P, (z * z - 1) / (z * z + 1)))
        out["cases"][name] = {"z": leaf(z, INPUT, note="z^2 is the ratio of the light energies seen from the front and from behind, z = sqrt((1+v)/(1-v))"), "price": leaf(p), "energy": leaf(E), "momentum": leaf(P), "speed": leaf(v), "lab_time": leaf(E)}
    T.equal("mass 3, price 1/4: E^2 - P^2 = 9", F(9), lambda: (lambda b: b["energy"] ** 2 - b["momentum"] ** 2)(yy.moving_body(F(1, 4), 3)))
    T.equal("slow bodies: price over v^2/2 at v = 1/1000", mpf(1), lambda: (1 / mp.sqrt(1 - mpf("1e-6")) - 1) / mpf("5e-7"), BOOK, 1e-6)
    T.over("Newton's v^2/2 in place of the price at v = 3/5: relative miss", 0.25, lambda: abs(F(9, 50) / F(1, 4) - 1))
    T.note("motion", "E = m (1 + p) and |P| = m sqrt(p (p + 2)) give E^2 - |P|^2 = m^2", "with letters, and for whole-number triangles in fractions", len(cases) + 1)
    return out


# ------------------------------------------------------------------------------------------------ 11. two histories

def dissipation(T):
    T.head("The mean cost of a mismatch is half of Pearson's distance")
    F = Fr
    out = {"what": "p J(p/q) = (p - q)^2/(2 q), so the mean of J(P/Q) under P is chi^2(P||Q)/2. The relative entropy D(P||Q) is at most twice that mean, and near equilibrium it is once that mean.",
           "near": words("D = 1 x mean cost, up to third order"), "everywhere": words("0 <= D <= 2 x mean cost"), "terms": {}, "examples": {}, "approach": {}}
    for name, p, q, v in (("a", F(1, 2), F(1, 4), F(1, 8)), ("b", F(1, 2), F(3, 4), F(1, 24)), ("c", F(3, 5), F(2, 5), F(1, 20)), ("d", F(2), F(1), F(1, 2))):
        T.equal(f"p = {p}, q = {q}: p J(p/q), and (p - q)^2/(2 q)", (v, v), lambda: (p * yy.cost(p / q), (p - q) ** 2 / (2 * q)))
        out["terms"][name] = {"p": leaf(p, INPUT), "q": leaf(q, INPUT), "p_J": leaf(v)}
    pairs = {"coin": ((F(1, 2), F(1, 2)), (F(1, 4), F(3, 4)), F(1, 6), mp.log(mpf(4) / 3) / 2), "three": ((F(1, 2), F(1, 3), F(1, 6)), (F(1, 3), F(1, 3), F(1, 3)), F(1, 12), mp.log(3) - mp.log(2) / 2 - mp.log(3) / 3 - mp.log(6) / 6),
             "same": ((F(1, 4), F(3, 4)), (F(1, 4), F(3, 4)), F(0), mpf(0))}
    for name, (P, R, m, D) in pairs.items():
        T.equal(f"P = {show(P)}, Q = {show(R)}: mean cost, half of chi^2", (m, m), lambda: (sum(p * yy.cost(p / q) for p, q in zip(P, R)), yy.chi_square(P, R) / 2))
        d = T.equal("      relative entropy D", D, lambda: yy.excess(P, R), HAND, 1e-45)
        T.equal("      0 <= D <= 2 x mean cost", True, lambda: bool(-mpf(10) ** -45 <= d <= 2 * yy.high(m) + mpf(10) ** -45))
        out["examples"][name] = dict({"P": {"tag": INPUT, "tol": 1e-12, "list": [float(p) for p in P], "list_exact": [str(p) for p in P]}, "Q": {"tag": INPUT, "tol": 1e-12, "list": [float(q) for q in R], "list_exact": [str(q) for q in R]},
                                      "mean_cost": leaf(m), "chi_square": leaf(2 * m), "excess": leaf(D), "upper_limit": leaf(2 * m)}, **({"excess_over_mean_cost": leaf(D / yy.high(m))} if m else {}))
        back = {"coin": F(1, 8), "three": F(1, 9), "same": F(0)}[name]                          # chi^2(Q||P)/2
        T.equal("      means of the skew: W(P/Q) under P is the mean cost, W(P/Q) under Q is minus the mean cost under Q", (m, back, -back),
                lambda: (sum(p * yy.skew(p / q) for p, q in zip(P, R)), sum(q * yy.cost(p / q) for p, q in zip(P, R)), sum(q * yy.skew(p / q) for p, q in zip(P, R))))
        out["examples"][name].update({"mean_skew": leaf(m), "reversed_mean_cost": leaf(back), "reversed_mean_skew": leaf(-back)})
    # approach to equilibrium: Q = (1/4, 3/4), P = Q (1 + e h), h = (3, -1), mean of h under Q is 0
    for name, e in (("e_1_4", F(1, 4)), ("e_1_10", F(1, 10)), ("e_1_100", F(1, 100)), ("e_1_1000", F(1, 1000))):
        R = (F(1, 4), F(3, 4))
        P = (R[0] * (1 + 3 * e), R[1] * (1 - e))
        m = F(3, 2) * e * e
        T.equal(f"Q = (1/4, 3/4), P = (1/4 + 3e/4, 3/4 - 3e/4), e = {e}: mean cost 3 e^2/2", m, lambda: yy.mean_cost(P, R))
        r = T.equal("      D over the mean cost: 1 - 2e/3 + 7e^2/6, with a miss of order e^3", 1 - 2 * yy.high(e) / 3 + 7 * yy.high(e) ** 2 / 6, lambda: yy.excess(P, R) / yy.high(m), HAND, 3 * float(e) ** 3)
        far = max(abs(p / q - 1) for p, q in zip(P, R))
        T.equal("      largest distance of p/q from one, and the mean of the skew", (3 * e, m), lambda: (far, sum(p * yy.skew(p / q) for p, q in zip(P, R))))
        limit = far / (3 * (1 - far) ** 2)
        T.equal("      |D/mean cost - 1| is at most x/(3 (1 - x)^2), x the largest distance", True, lambda: bool(abs(r - 1) <= yy.high(yy.excess_limit(far))))
        out["approach"][name] = {"e": leaf(e, INPUT), "mean_cost": leaf(m), "excess": leaf(yy.excess(P, R)), "excess_over_mean_cost": leaf(r), "largest_mismatch": leaf(far, note="the largest |p/q - 1|"), "mean_skew": leaf(m), "chi_square": leaf(2 * m), "upper_limit": leaf(2 * m),
                                 "miss": leaf(abs(r - 1), note="|D/mean cost - 1|"), "miss_limit": leaf(limit, note="x/(3 (1 - x)^2), x the largest |p/q - 1|")}
    # the logarithm stands between the skew minus the cost and the skew plus the cost
    out["logarithm"] = {"what": "For every ratio z > 0: W - J <= ln z <= W + J, which is 1 - 1/z <= ln z <= z - 1. The mean over a history gives 0 <= D <= 2 x mean cost in one line.", "cases": {}}
    for name, x in (("z_1_2", F(1, 2)), ("z_1", F(1)), ("z_2", F(2)), ("z_3", F(3)), ("z_4", F(4))):
        T.equal(f"z = {x}: W - J and W + J", (1 - 1 / x, x - 1), lambda: (yy.skew(x) - yy.cost(x), yy.skew(x) + yy.cost(x)))
        T.equal("      ln z lies between them", True, lambda: bool(yy.high(1 - 1 / x) <= mp.log(yy.high(x)) <= yy.high(x - 1)), BOOK)
        out["logarithm"]["cases"][name] = {"z": leaf(x, INPUT), "skew_minus_cost": leaf(1 - 1 / x), "log": leaf(mp.log(yy.high(x)) if x != 1 else F(0)), "skew_plus_cost": leaf(x - 1)}
    # the 2 cannot be made smaller
    for name, q in (("q_1_2", F(1, 2)), ("q_1_10", F(1, 10)), ("q_1_1000", F(1, 1000))):
        P, R = (F(1), F(0)), (1 - q, q)
        r = T.equal(f"P = (1, 0), Q = (1 - q, q), q = {q}: D over the mean cost = 2 (1 - q) ln(1/(1 - q))/q", 2 * yy.high(1 - q) * mp.log(1 / yy.high(1 - q)) / yy.high(q), lambda: yy.excess(P, R) / yy.high(yy.mean_cost(P, R)), HAND, 1e-45)
        out.setdefault("the_two_is_sharp", {"what": "P = (1, 0), Q = (1 - q, q). D over the mean cost comes as close to 2 as one likes when q goes to 0."})[name] = {"q": leaf(q, INPUT), "excess_over_mean_cost": leaf(r)}
    rng, tries = random.Random(SEED + 3), 2000

    def many():
        bad, top = 0, mpf(0)
        for _ in range(tries):
            a, b = [rng.randint(1, 1000) for _ in range(6)], [rng.randint(1, 1000) for _ in range(6)]
            P, R = [F(x, sum(a)) for x in a], [F(x, sum(b)) for x in b]
            m, d = yy.mean_cost(P, R), yy.excess(P, R)
            same = m == sum(p * yy.cost(p / q) for p, q in zip(P, R)) == sum(p * yy.skew(p / q) for p, q in zip(P, R)) and 2 * m == yy.chi_square(P, R)
            bad += not (same and -mpf(10) ** -40 <= d <= 2 * yy.high(m))
            top = max(top, d / yy.high(m)) if m else top
        return bad
    bad = T.equal(f"{tries} random pairs of histories with six outcomes: how many break mean cost = mean skew = chi^2/2 or the limits 0 <= D <= 2 x mean cost", 0, many)
    out["random_pairs"] = {"tested": leaf(tries, INPUT), "failed": leaf(bad)}
    T.note("mismatch", "p J(p/q) = (p - q)^2/(2 q), so the mean cost is chi^2/2, and 0 <= D <= 2 x mean cost", "the equations with letters, and for random pairs of histories in fractions; the two limits on D for the same pairs with 50 digits and a slack of 1e-40", tries,
           note="the equations; D is not a fraction, and its two limits were compared with 50 digits and a slack of 1e-40")
    T.over("the coefficient 1 used everywhere: at P = (1, 0), Q = (999/1000, 1/1000) D is larger than once the mean cost, by a share of", 0.9, lambda: out["the_two_is_sharp"]["q_1_1000"]["excess_over_mean_cost"]["value"] - 1)
    return out


# ------------------------------------------------------------------------------------------------ 12. dense arrays

def curves(T):
    T.head("Arrays for the figures and the film")
    out = {}
    F = Fr
    rows = [[J, yy.price(J), J * (J + 2), yy.kind_of_cost(J)] for J in [F(k, 4) for k in range(-24, 17)]]
    T.equal("a line of 41 costs from -6 to 4: how many turns, boosts, trades", (9, 16, 16), lambda: tuple(sum(r[3] == k for r in rows) for k in yy.KINDS))
    out["cost_line"] = table("real costs: price, W^2 and kind", ["J", "price", "W_squared", "kind"], rows)
    rows = []
    for k in range(0, 61):
        r = F(k, 20)
        R = yy.high(r)
        rows.append([r, 2 * mp.sinh(R / 2) ** 2, mp.sinh(R), 2 * mp.atan(mp.tanh(R / 2) ** 2), mp.tanh(R / 2)])
    out["rapidity"] = table("boosts, r from 0 to 3: J = cosh r - 1, W = sinh r, angle phi (radians) left by the closed walk of three boosts, clock rate N at u = r", ["r", "J", "W", "phi", "clock"], rows)
    rows = [[deg, 2 * mp.sin(mp.radians(deg) / 2) ** 2 * -1, mp.sin(mp.radians(deg))] for deg in range(0, 361, 5)]
    out["angle"] = table("turns, theta from 0 to 360 degrees: J = cos(theta) - 1, W/i = sin(theta)", ["theta_deg", "J", "W_over_i"], rows)
    rows = []
    for deg in range(5, 180, 5):
        th = mp.radians(deg)
        Jt, Ju, w = -2 * mp.sin(th / 2) ** 2, -2 * mp.cos(th / 2) ** 2, mp.sin(th)
        rows.append([deg, Jt, Ju, w, 2 / abs(Jt), 2 / abs(Ju), 4 / w ** 2, 3 / (2 * w ** 2)])
    T.under("35 angles: gravity over (kappa^2 s) is the product of the two orders", 1e-45, lambda: max(abs(r[6] - r[4] * r[5]) for r in rows))
    out["four_point"] = table("scattering angle from 5 to 175 degrees: J_t, J_u, |W|, the two orders, gravity over (kappa^2 s), z^2 {J, z}", ["theta_deg", "J_t", "J_u", "abs_W", "gauge_t", "gauge_u", "gravity_over_kappa2_s", "bend"], rows)
    rows = [[deg, yy.high(F(13, 12)) + mp.cos(mp.radians(deg)), yy.high(F(9, 16)) * (1 + mp.cos(mp.radians(deg))), yy.high(F(225, 64)) * (1 + mp.cos(mp.radians(deg)))] for deg in range(0, 361, 10)]
    T.under("37 loops: the arrays against the product of the two tables", 1e-45, lambda: max(abs(r[i] - yy.table_cost(yy.times(yy.exchange("boost", amount=mp.log(b)), yy.exchange("boost", amount=mp.log(a), phi=mp.radians(r[0]))))) for r in rows for i, (a, b) in ((1, (2, 3)), (2, (2, 2)), (3, (4, 4)))))
    out["loops"] = table("J12 of two boosts against the loop angle: z = 2 and 3, 2 and 2, 4 and 4", ["loop_deg", "two_three", "two_two", "four_four"], rows)
    rows = []
    for k in range(0, 81):
        u = F(k, 20)
        U = yy.high(u)
        J = 2 * mp.sinh(U / 2) ** 2
        rows.append([u, mp.exp(U), J, mp.sinh(U), mp.tanh(U / 2), 2 + J])
    out["field"] = table("outside a body at rest, u = ln(rho/rho_H) from 0 to 4: z, J, W, clock rate N, distance R in GM/c^2", ["u", "z", "J", "W", "clock", "distance"], rows)
    rows = [[p, 1 + p, mp.sqrt(yy.high(p * (p + 2))), mp.sqrt(yy.high(p * (p + 2))) / yy.high(1 + p)] for p in [F(k, 20) for k in range(0, 81)]]
    out["motion"] = table("price from 0 to 4: E/m, |P|/m, v/c", ["price", "energy", "momentum", "speed"], rows)
    rows = []
    for k in range(1, 81):
        x = F(k, 20)
        X = yy.high(x)
        rows.append([x, (x - 1) ** 2 / 2, X * mp.log(X) - X + 1, (x - 1) ** 2])
    T.equal("80 ratios p/q from 1/20 to 4: x ln x - x + 1 is never above (x - 1)^2", True, lambda: all(r[2] <= yy.high(r[3]) + mpf(10) ** -45 for r in rows))
    out["mismatch"] = table("q = 1, p = x: cost x J(x) = (x - 1)^2/2, entropy term x ln x - x + 1, twice the cost", ["x", "x_J", "entropy_term", "twice_x_J"], rows)
    rows = []
    for R in (F(5, 4), F(3, 2), F(2), F(3)):
        rows += [[R, deg, yy.cost(yy.high(R) * mp.expj(mp.radians(deg))), yy.skew(yy.high(R) * mp.expj(mp.radians(deg)))] for deg in range(0, 360, 15)]
    out["ellipses"] = table("J and W on circles |z| = R", ["R", "t_deg", "J", "W"], rows)
    rows, k = [], 0
    while len(rows) < 200:                                          # complex ratios that a computer holds without rounding: sixteenths
        k += 1
        a, b = (37 * k) % 129 - 64, (83 * k) % 97 - 48
        if (a, b) not in ((0, 0), (16, 0), (-16, 0)):
            z = Q(F(a, 16), F(b, 16))
            rows.append([z, yy.cost(z), yy.skew(z), yy.bend_of_cost(z)])
    T.equal("200 complex ratios in sixteenths: how many miss (1 + J)^2 - W^2 = 1 or z^2 {J, z} = -3/(2 W^2)", 0, lambda: sum(not ((1 + J) ** 2 - W ** 2 == 1 and S == -F(3, 2) / W ** 2) for _, J, W, S in rows))
    out["ratios"] = table("200 complex ratios z, all in sixteenths: J, W and z^2 {J, z}", ["z", "J", "W", "bend"], rows)
    rows = []
    for deg in range(0, 180, 5):
        chi = mp.radians(deg)
        rows.append([deg, -2 * mp.sin(chi / 2) ** 2, 2 * mp.cos(chi / 2) ** 2, -mp.tan(chi / 2) ** 2, chi + mp.sin(chi)])
    T.under("36 angles inside the horizon: R = 2 + J, N^2 = J/(J + 2)", 1e-45, lambda: max(max(abs(R - 2 - J), abs(n2 * R - J)) for _, J, R, n2, _ in rows))
    out["inside"] = table("inside a body's horizon, chi from 0 to 175 degrees: J = cos(chi) - 1, distance R in GM/c^2, N^2, time since the horizon in GM/c^3", ["chi_deg", "J", "distance", "clock_squared", "time"], rows)
    return out


# ------------------------------------------------------------------------------------------------ with letters

def identities(T):
    T.head("With letters: identities that hold for every value")
    z, y, m, p, q = (Letter(x) for x in "zympq")
    J, W = yy.cost, yy.skew
    d = lambda f: f.slope("z")
    s, t = Letter("s"), Letter("t")
    u = -s - t
    Jt, Ju, W2 = 2 * t / s, 2 * u / s, -4 * t * u / s ** 2
    E1, E2 = ((Letter("a"), Letter("b")), (Letter("c"), Letter("d"))), ((Letter("e"), Letter("f")), (Letter("g"), Letter("h")))
    turned = (E1[0], (-E1[1][0], -E1[1][1]))
    dJ = d(J(z))
    bend = z ** 2 * (d(d(dJ)) / dJ - Fr(3, 2) * (d(dJ) / dJ) ** 2)                  # from three derivatives taken one after the other
    clock2 = J(z) / (J(z) + 2)
    dc = d(clock2)
    out = {"what": "Both sides are the same quotient of polynomials, so each line holds for every value of its letters. z and y are ratios, p and q shares, m a mass, s and t two of the three invariants."}
    for name, formula, test in (
            ("surface", "(1 + J)^2 - W^2 = 1", lambda: (1 + J(z)) ** 2 - W(z) ** 2 == 1),
            ("skew_squared", "W^2 = J (J + 2)", lambda: W(z) ** 2 == J(z) * (J(z) + 2)),
            ("definitions", "(z - 1)^2/(2 z) = (z + 1/z)/2 - 1 and (z - 1)(z + 1)/(2 z) = (z - 1/z)/2", lambda: J(z) == (z + 1 / z) / 2 - 1 and W(z) == (z - 1 / z) / 2),
            ("back_to_the_ratio", "1 + J + W = z and 1 + J - W = 1/z", lambda: 1 + J(z) + W(z) == z and 1 + J(z) - W(z) == 1 / z),
            ("other_side", "J(1/z) = J(z) and W(1/z) = -W(z)", lambda: J(1 / z) == J(z) and W(1 / z) == -W(z)),
            ("other_sign", "J(-z) = -J(z) - 2 and W(-z) = -W(z)", lambda: J(-z) == -J(z) - 2 and W(-z) == -W(z)),
            ("running_total", "dJ/W = dz/z", lambda: dJ / W(z) == 1 / z),
            ("product_of_ratios", "1 + J(z y) = (1 + J(z))(1 + J(y)) + W(z) W(y)", lambda: 1 + J(z * y) == (1 + J(z)) * (1 + J(y)) + W(z) * W(y)),
            ("sum_of_the_two_ends", "J(z y) + J(z/y) = 2 J(z) J(y) + 2 J(z) + 2 J(y)", lambda: J(z * y) + J(z / y) == 2 * J(z) * J(y) + 2 * J(z) + 2 * J(y)),
            ("two_exchanges", "1 + J12 = (1 + J1)(1 + J2) + 2 (a1 b1 a2 c2 + c1 d1 b2 d2)/(det1 det2)", lambda: (lambda x: x[2] == x[0] + x[1])(yy.one_after_the_other(E1, E2))),
            ("half_a_turn", "half a turn in the middle changes the sign of the last term and of nothing else", lambda: (lambda x, v: v[0] == x[0] and v[1] == -x[1] and v[2] == x[0] - x[1])(yy.one_after_the_other(E1, E2), yy.one_after_the_other(turned, E2))),
            ("three_invariants", "s + t + u = 0 gives J_u = -(J_t + 2) and J_t (J_t + 2) = -J_t J_u = -4tu/s^2 = W^2", lambda: Ju == -(Jt + 2) and Jt * (Jt + 2) == W2 and -Jt * Ju == W2),
            ("bend", "z^2 {J, z} = -3/(2 W^2) = -6 z^2/(z^2 - 1)^2", lambda: bend == -Fr(3, 2) / W(z) ** 2 and bend == -6 * z ** 2 / (z ** 2 - 1) ** 2 and bend == yy.bend_of_cost(z)),
            ("bend_of_the_clock", "N^2 = J/(J + 2) has the same bend as J", lambda: z ** 2 * (d(d(dc)) / dc - Fr(3, 2) * (d(dc) / dc) ** 2) == bend),
            ("clock", "J/W = (z - 1)/(z + 1) and J/(J + 2) = (J/W)^2 = 1 - 2/(2 + J)", lambda: J(z) / W(z) == (z - 1) / (z + 1) and clock2 == (J(z) / W(z)) ** 2 and clock2 == 1 - 2 / (2 + J(z))),
            ("distance", "2 + J = W^2/J = (z + 1)^2/(2 z)", lambda: 2 + J(z) == W(z) ** 2 / J(z) and 2 + J(z) == (z + 1) ** 2 / (2 * z)),
            ("mass_shell", "(m (1 + p))^2 - m^2 p (p + 2) = m^2, and with p = J(z) the momentum is m W and the speed (z^2 - 1)/(z^2 + 1)", lambda: (m * (1 + p)) ** 2 - m ** 2 * p * (p + 2) == m ** 2 and (m * (1 + J(z))) ** 2 - (m * W(z)) ** 2 == m ** 2 and W(z) / (1 + J(z)) == (z ** 2 - 1) / (z ** 2 + 1)),
            ("mismatch", "p J(p/q) = (p - q)^2/(2 q)", lambda: p * J(p / q) == (p - q) ** 2 / (2 * q)),
            ("mismatch_skew", "p W(p/q) = p J(p/q) + (p - q) and q W(p/q) = -q J(p/q) + (p - q)", lambda: p * W(p / q) == p * J(p / q) + (p - q) and q * W(p / q) == -q * J(p / q) + (p - q))):
        T.holds(formula, test)
        out[name] = words(formula, note="for every value of the letters")
    T.breaks("a wrong sign, (1 + J)^2 + W^2 = 1", lambda: (1 + J(z)) ** 2 + W(z) ** 2 == 1)
    T.breaks("a wrong side, J(1/z) = -J(z)", lambda: J(1 / z) == -J(z))
    T.breaks("a wrong factor, z^2 {J, z} = -1/W^2", lambda: bend == -1 / W(z) ** 2)
    T.breaks("the yang term left out, 1 + J12 = (1 + J1)(1 + J2)", lambda: (lambda x: x[2] == x[0])(yy.one_after_the_other(E1, E2)))
    return out


def still_open(T):
    """numbers that nothing here fixes"""
    return {"what": "Quoted, not derived. Nothing in these programs fixes this number.",
            "inverse_fine_structure": leaf(137.036, INPUT, None, note="measured; more exactly 137.035999177", source="CODATA recommended values, 2022")}


# ------------------------------------------------------------------------------------------------ all together

def keys_of(x, path=""):
    if isinstance(x, dict):
        if "value" in x or "text" in x:
            assert not isinstance(x.get("value", x.get("text")), dict), f"{path}: a group must not have a member called value or text"
            yield path, x
            return
        for k, v in x.items():
            yield from keys_of(v, f"{path}.{k}" if path else k)


def how_to_print(d):
    if "text" in d:
        return d["text"]
    if "print the bound" in d.get("note", ""):
        return "(print the bound beside it)"
    if d.get("note") == "a limit that stands in the program":
        return f"< {d['value']:g}"
    v = d["value"]
    if "exact" in d:
        e = d["exact"]
        return e if isinstance(e, str) else f"{e[0]} + ({e[1]}) i"
    if isinstance(v, list):
        return f"{v[0]:.5g} + ({v[1]:.5g}) i"
    return str(v) if d["tag"] == INPUT else f"{v:.5g}"


def write_keys(path, F):
    with open(path, "w", encoding="utf-8") as f:
        f.write("Keys for the paper: \\val{key}{printed text}. One line for each number in fixtures.json that has a name.\n"
                "Printed text: an integer, a decimal (compared at the printed rounding), a/b or \\frac{a}{b}, 2.1225\\times10^{-6}, or an inequality <10^{-14}.\n"
                "A complex number has two parts: add .re or .im to its key. Third column: one way to print it.\n\n")
        for k, d in keys_of({k: v for k, v in F.items() if k != "meta"}):
            f.write(f"{k:66s} {d['tag']:14s} {how_to_print(d)}{'   (' + d['note'] + ')' if d.get('note') and 'print the bound' not in d['note'] else ''}\n")


META = {
    "title": "Numbers of the complex yin-yang hyperbola",
    "engine": "yinyang_engine.py " + yy.__version__,
    "leaf": "A leaf is an object with 'value'. 'exact' is the same number as a fraction, when it is one. 'tol' is the tolerance, relative to the value: |yours - value| <= tol x |value|, and tol itself where the value is 0. "
            "A leaf without 'tol' depends on the rounding of the machine, is a bound or is a quoted input. Numbers inside a table take the 'tag' and the 'tol' of the table; there |yours - value| <= tol x max(1, |value|).",
    "text": "A leaf with 'text' instead of 'value' is a formula, for example a range.",
    "complex": "[real part, imaginary part]. Exact complex numbers are two fractions as text.",
    "tags": {CALC: "computed by the programs beside this file", INPUT: "taken from the source named, or a fixed setting", EST: "an estimate with an error that is not computed", ASSUMED: "put in, not derived"},
    "tags_used": "Every number here is [Calculated] or [Model input]. No number is [Estimated] or [Assumed]. What the paper assumes are readings of the formulas, and those are sentences, not numbers.",
    "words": {"yin": "J(z) = (z + 1/z)/2 - 1, the cost that both sides share", "yang": "W(z) = (z - 1/z)/2, the skew that changes sign with the side", "turn": "|z| = 1, -2 <= J <= 0, price 0",
              "boost": "z > 0, J = cosh r - 1 >= 0, price J", "trade": "z < 0, J = -cosh r - 1 <= -2, price -J - 2", "middle": "every other z, J complex", "loop": "the angle of the last term in 1 + J12 = (1 + J1)(1 + J2) + W1 W2 cos(loop), read off the two tables; for two boosts or two turns it is phi1 - phi2, the difference of their own phases"},
}


def build(folder):
    os.makedirs(folder, exist_ok=True)
    T = Log(os.path.join(folder, "TESTS.txt"))
    T.write("Tests of the yin-yang engine")
    T.write("Every line EXPECTED was written to this file before its test was run, and the line GOT after it.")
    T.write("The word in brackets says where the expected value comes from:")
    for k, v in ((HAND, "worked out on paper from the formulas"), (BOOK, "standard mathematics or physics, by a route that does not use the function tested"),
                 (TWO, "found on another route: a second formula in this file, or a number that another program gave and that is typed in here"), (LETTERS, "both sides are compared as quotients of polynomials, for every value at once"), (MEASURED, "a measured value from the paper named in fixtures.json"), (WRONG, "a wrong rule, put in on purpose; it has to miss")):
        T.write(f"  {k:11s} {v}")
    F = {"meta": META}
    for name, part in (("surface", surface), ("contours", contours), ("swap", swap), ("winding", winding), ("triangle", triangle), ("two_exchanges", two_exchanges), ("four_point", four_point), ("schwarzschild", schwarzschild),
                       ("solar_tests", solar_tests), ("mass_shell", mass_shell), ("dissipation", dissipation), ("curves", curves), ("breaks", breaks), ("identities", identities), ("open", still_open)):
        F[name] = part(T)
    F["checks"] = T.checks
    T.write(f"\n{T.passed + len(T.failed)} tests, {T.passed} passed, {len(T.failed)} failed" + (": " + ", ".join(T.failed) if T.failed else ""))
    T.file.close()
    F["meta"]["tests"] = {"passed": T.passed, "failed": len(T.failed)}
    with open(os.path.join(folder, "fixtures.json"), "w", encoding="utf-8") as f:
        json.dump(F, f, indent=1, ensure_ascii=False)
        f.write("\n")
    write_keys(os.path.join(folder, "PAPER_KEYS.txt"), F)
    return T, F


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    log, _ = build(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    print(f"{log.passed} tests passed, {len(log.failed)} failed", *log.failed)
    sys.exit(1 if log.failed else 0)
