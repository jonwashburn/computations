"""Runs every test of the calculator and writes two files:

  TESTS.txt      one entry per test: what is expected and where that comes from, then what the programs give.
  fixtures.json  the numbers for the paper, the page and the film, each with a tag that says where it comes from.

    python3 build_fixtures.py [folder for the two files]
    python3 build_fixtures.py --compare published/fixtures.json       writes nothing: computes in memory and compares

Standard library only. Every random number comes from a fixed seed.
"""
from __future__ import annotations

import cmath
import io
import json
import math
import os
import random
import sys
from fractions import Fraction as Fr
from itertools import permutations, product

import dirac_reference as dr
import web_check as wc
import weblaw_engine as wl
from weblaw_engine import CQ


class Counted:
    """A program of this folder, seen through a counter of its calls. So the log can tell a test that calls the programs after its
    line EXPECTED has been written from a test that only puts together numbers that were computed before."""
    calls = 0

    def __init__(self, module):
        self._module = module

    def __getattr__(self, name):
        return counted(getattr(self._module, name))


def counted(x):
    if not callable(x):
        return x

    def call(*a, **k):
        Counted.calls += 1
        return x(*a, **k)
    return call


dr, wc, wl = Counted(dr), Counted(wc), Counted(wl)

CALC, INPUT, EST, ASSUMED = "[Calculated]", "[Model input]", "[Estimated]", "[Assumed]"
SEED = 20261222
EXACT_WEBS, REAL_WEBS, EVENTS = 500, 1000, 200
MISS_LIMIT = 1e-9                  # relative miss of a random web whose diagrams do not add to zero
ZERO_LIMIT = 1e-12                 # size of the difference for a random web whose diagrams add to zero
AGREE_LIMIT = 1e-6                 # a wrong rule counts as agreeing under this relative miss

HAND = "by hand"
BOOK = "textbook"
PRINT = "published"
TWO = "second route"
OTHER = "other program"
WRONG = "must fail"


# ------------------------------------------------------------------------------------------------ the log

def show(x):
    if isinstance(x, bool):
        return "yes" if x else "no"
    if isinstance(x, CQ):
        return str(x.re) if x.im == 0 else f"{x.re} {'+' if x.im > 0 else '-'} {abs(x.im)} i"
    if isinstance(x, (int, Fr, str)):
        return str(x)
    if isinstance(x, float):
        return f"{x:.12g}"
    if isinstance(x, complex):
        return f"{x.real:.12g} {'+' if x.imag >= 0 else '-'} {abs(x.imag):.12g} i"
    if isinstance(x, (tuple, list)):
        return "(" + ", ".join(show(y) for y in x) + ")"
    return str(x)


def distance(a, b):
    if isinstance(a, (tuple, list)):
        return max((distance(x, y) for x, y in zip(a, b)), default=0.0) if len(a) == len(b) else math.inf
    if isinstance(a, str) or isinstance(b, str):
        return 0.0 if a == b else math.inf
    a, b = (complex(x) if isinstance(x, (CQ, complex)) else float(x) for x in (a, b))
    return abs(a - b)


class Log:
    def __init__(self, place):
        """place: a path, or a text stream that is open"""
        self.file = open(place, "w", encoding="utf-8") if isinstance(place, str) else place
        self.passed, self.failed, self.section, self.number, self.before = 0, [], 0, 0, 0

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
        self.calls = Counted.calls

    def _shut(self, got, ok):
        before = Counted.calls == self.calls              # no program was called since the line EXPECTED
        self.before += before
        self.write(f"      GOT       {got}" + ("   (arithmetic)" if before else ""))
        self.write("      PASS" if ok else "      FAIL")
        if ok:
            self.passed += 1
        else:
            self.failed.append(self.name)

    def equal(self, what, expected, compute, source, tol=0.0):
        """tol = 0: exactly equal. Otherwise |got - expected| <= tol x |expected|, for several numbers tol x the largest of them.
        Where zero is expected tol itself is the limit."""
        self._open(what, show(expected) + ("" if tol else "   exactly") + (f"   within {tol:g}" if tol else ""), source)
        got = compute()
        if tol:
            size = distance(expected, [0] * len(expected)) if isinstance(expected, (tuple, list)) else abs(complex(expected))
            ok = distance(got, expected) <= tol * (size or 1.0)
        else:
            ok = got == expected or (isinstance(got, (tuple, list)) and list(got) == list(expected))
        self._shut(show(got), ok)
        return got

    def under(self, what, limit, compute, source):
        """a miss that must stay at or under a limit that was set before the run"""
        self._open(what, f"at most {limit:g}", source)
        got = compute()
        self._shut(f"{got:.2g}", got <= limit)
        return got

    def over(self, what, limit, compute, source=WRONG):
        """a wrong rule must miss by at least this much"""
        self._open(what, f"a miss of at least {limit:g}", source)
        got = compute()
        self._shut(f"{got:.6g}", got >= limit)
        return got


# ------------------------------------------------------------------------------------------------ leaves of the fixtures

def num(x):
    """plain JSON number, or [re, im]"""
    if isinstance(x, (CQ, complex)):
        z = complex(x)
        return [z.real + 0.0, z.imag + 0.0]
    if isinstance(x, bool) or isinstance(x, int):
        return x
    return float(x) + 0.0


def exact(x):
    if isinstance(x, CQ):
        return str(x.re) if x.im == 0 else [str(x.re), str(x.im)]
    return str(x)


def leaf(x, tag=CALC, tol=1e-12, note=None, source=None):
    d = {"value": num(x)}
    if wl.is_exact(x) and not isinstance(x, bool):
        d["exact"] = exact(x)
    d["tag"] = tag
    if tol is not None:
        d["tol"] = tol
    if note:
        d["note"] = note
    if source:
        d["source"] = source
    return d


def rounding(x, limit):
    """a miss. It is rounding and depends on the machine, so it has no tolerance but the limit that was set before the run"""
    return dict(leaf(x, tol=None, note="rounding, depends on the machine; print the bound"), limit=limit)


def words(t, tag=CALC, note=None):
    """a leaf that is printed as a formula"""
    return dict({"text": t, "tag": tag}, **({"note": note} if note else {}))


def keep(box, new):
    """puts the list `new`, computed inside a test, into `box` for later use"""
    box[:] = new
    return box


def text(x):
    """exact text of a number, a pair or a matrix"""
    return [text(y) for y in x] if isinstance(x, (tuple, list)) else exact(x)


def plain(x):
    return [plain(y) for y in x] if isinstance(x, (tuple, list)) else num(x)


def web_text(web):
    """a web of exact numbers, as text"""
    return {"accounts": [{k: text(a[k]) for k in ("first", "first_other", "last", "last_other", "g")} for a in web["accounts"]],
            "exchanges": [{"to": e["to"], "by": e["by"], "total": text(e["total"])} for e in web["exchanges"]],
            "quanta": [{"way": q["way"], "owner": q["owner"], "entry": text(q["entry"]), "other": text(q["other"])} for q in web["quanta"]]}


def web_numbers(web):
    """a web of decimals"""
    return {"accounts": [dict({k: plain(a[k]) for k in ("first", "first_other", "last", "last_other", "g")}, sides=list(a["sides"]))
                         for a in web["accounts"]],
            "exchanges": [{"to": e["to"], "by": e["by"], "total": plain(e["total"])} for e in web["exchanges"]],
            "quanta": [{"way": q["way"], "owner": q["owner"], "entry": plain(q["entry"]), "other": plain(q["other"]), "side": q["side"]}
                       for q in web["quanta"]]}


# ------------------------------------------------------------------------------------------------ 1. one exchange

def one_exchange(T):
    T.head("One act and one exchange")
    T.equal("area of (1, 2) and (3, 5)", -1, lambda: wl.area((1, 2), (3, 5)), HAND)
    T.equal("area of an entry with itself", 0, lambda: wl.area((3, 5), (3, 5)), HAND)
    T.equal("act of strength 3 from (1, 0) to (5, 7)", Fr(3, 7), lambda: wl.act(Fr(3), (1, 0), (5, 7)), HAND)
    u, v = (Fr(1), Fr(0)), (Fr(0), Fr(1))
    F = Fr
    table = {
        "turn": (((F(3, 5), F(4, 5)), (F(-4, 5), F(3, 5))), F(-32, 25), F(0), F(-25, 16), F(625, 256)),
        "boost": (((F(5, 4), F(3, 4)), (F(3, 4), F(5, 4))), F(9, 8), F(9, 8), F(16, 9), F(256, 81)),
        "trade": (((F(3, 4), F(5, 4)), (F(5, 4), F(3, 4))), F(-25, 8), F(9, 8), F(16, 25), F(256, 625)),
    }
    matrices = {}
    for kind, (A, J, p, W, c) in table.items():
        u2, v2 = A[0], A[1]                       # the two new entries when the old ones are (1, 0) and (0, 1)
        got = T.equal(f"{kind} {text(A)}: matrix, cost J, price, weight 1/(b c), chance 4/J^2", (J, p, W, c),
                      lambda: (wl.cost(wl.exchange_matrix(u, v, u2, v2)), wl.price(A), wl.exchange_by_acts(1, 1, u, v, u2, v2), wl.chance(J)), HAND)
        T.equal(f"{kind}: weight x det x J = 2 g1 g2, with g1 = 3, g2 = -2", Fr(-12),
                lambda: wl.exchange_by_acts(3, -2, u, v, u2, v2) * wl.det(A) * wl.cost(A), HAND)
        matrices[kind] = {"tag": INPUT, "tol": 1e-12, "matrix": plain(A), "matrix_exact": text(A), "det": leaf(wl.det(A)), "J": leaf(got[0]), "price": leaf(got[1]),
                          "weight": leaf(got[2]), "chance_over_g": leaf(got[3])}
    r = T.equal("boost of price 9/8: rapidity r = 2 ln 2", 2 * math.log(2), lambda: wl.rapidity_of_price(F(9, 8)), HAND, 1e-14)
    d = T.equal("its deflection 2 arctan(sinh(r/2)) = 2 arctan(3/4)", 2 * math.atan(0.75), lambda: wl.deflection_of_rapidity(r), HAND, 1e-14)
    matrices["boost"].update(rapidity=leaf(r), deflection_deg=leaf(math.degrees(d)))
    # frames and own units
    S = ((CQ(2, 1), CQ(1, -1)), (CQ(0, 1), None))
    S = (S[0], (S[1][0], (1 + S[0][1] * S[1][0]) / S[0][0]))
    move = lambda e: (S[0][0] * e[0] + S[0][1] * e[1], S[1][0] * e[0] + S[1][1] * e[1])
    A = table["boost"][0]
    es = (u, v, A[0], A[1])
    T.equal("another frame (a complex matrix with determinant 1): cost and weight stay", (F(9, 8), F(16, 9)),
            lambda: (wl.cost(wl.exchange_matrix(*map(move, es))), wl.exchange_by_acts(1, 1, *map(move, es))), HAND)
    zs = (CQ(2, 1), CQ(-1, 3), CQ(0, 2), CQ(5, -1))
    T.equal("other own units of all four entries: the cost stays", F(9, 8),
            lambda: wl.cost(wl.exchange_matrix(*[(z * e[0], z * e[1]) for z, e in zip(zs, es)])), HAND)

    # costs at angles, head on
    expected = {60: (F(-1, 2), F(2, 3), F(-8, 3)), 90: (F(-1), F(2), F(-4)), 120: (F(-3, 2), F(6), F(-8))}
    at_angle = {}
    for deg, Js in expected.items():
        for kind, J in zip(wl.KINDS, Js):
            th = math.radians(deg)
            es, _ = wl.two_body(kind, th)
            T.equal(f"{kind} at {deg} degrees: cost from the four entries", J, lambda: wl.cost(wl.exchange_matrix(*es)).real, BOOK, 1e-12)
            T.equal("      and by the short formula", J, lambda: wl.cost_at_angle(kind, th), HAND, 1e-12)
            p = {"turn": F(0), "boost": J, "trade": -J - 2}[kind]
            T.equal("      price from the four entries", p, lambda: wl.price(wl.exchange_matrix(*es)), HAND, 1e-12)
            at_angle[f"{kind}_{deg}"] = {"kind": kind, "theta_deg": leaf(deg), "J": leaf(J), "price": leaf(p), "chance_over_g": leaf(4 / J ** 2)}
    rng = random.Random(SEED)

    def mandelstam():
        worst = 0.0
        for _ in range(300):
            th, E = rng.uniform(0.02, 3.12), rng.uniform(0.2, 5)
            s, t = 4 * E * E, -2 * E * E * (1 - math.cos(th))
            z = -s - t
            for kind, J in (("turn", 2 * t / s), ("boost", 2 * t / z), ("trade", 2 * s / z)):
                es, _ = wl.two_body(kind, th, E, [rng.uniform(0, 6.28) for _ in range(4)], rng.uniform(0, 6.28))
                worst = max(worst, abs(wl.cost(wl.exchange_matrix(*es)) / J - 1))
        return worst
    T.under("cost = 2t/s (turn), 2t/u (boost), 2s/u (trade), 900 random events with own phases", 1e-9, mandelstam, BOOK)

    # the three kinds
    kinds = {}
    for kind, low, high, rng_text, price_text, signs in (("turn", -2.0, 0.0, "-2 < J < 0", "0", "equal"), ("boost", 0.0, math.inf, "J >= 0", "J", "opposite, kept"),
                                                          ("trade", -math.inf, -2.0, "J <= -2", "-J - 2", "opposite, traded")):
        r = random.Random(f"{SEED} kinds {kind}")

        def inside():
            """random events of this kind in moving frames: is J in its range, and is the price in the frame where the total is at rest the one named"""
            for _ in range(500):
                es, _ = wl.two_body(kind, r.uniform(0.01, 3.13), r.uniform(0.2, 4), [r.uniform(0, 6.28) for _ in range(4)], r.uniform(0, 6.28))
                A = wl.exchange_matrix(*es)
                J = wl.cost(A)
                want = {"turn": 0.0, "boost": J.real, "trade": -J.real - 2}[kind]
                if abs(J.imag) > 1e-9 * abs(J) or not low <= J.real <= high or abs(wl.price(A) - want) > 1e-8 * (1 + abs(J)) or wl.kind_of(J.real) != kind:
                    return False
            return True
        T.equal(f"500 random {kind}s: cost in the range {rng_text}, price {price_text}", True, inside, HAND)
        kinds[kind] = {"signs": signs, "cost": words(rng_text), "price": words(price_text)}

    # boosts, cost by cost
    boost = {}
    for J, deg, tanh in ((F(1, 4), 38.94244126898138, 0.6), (F(1, 2), 53.13010235415598, math.sqrt(5) / 3), (F(1), 70.52877936550931, math.sqrt(3) / 2),
                         (F(2), 90.0, math.sqrt(8) / 3), (F(4), 109.47122063449069, math.sqrt(24) / 5), (F(8), 126.86989764584402, math.sqrt(80) / 9)):
        got = T.equal(f"boost of cost {J}: angle in degrees and speed (light = 1)", (deg, tanh),
                      lambda: (math.degrees(wl.angle_at_cost("boost", float(J))), math.tanh(wl.rapidity_of_price(J))), HAND, 1e-12)
        r = wl.rapidity_of_price(J)
        boost["J_" + str(J).replace("/", "_")] = {"J": leaf(J), "theta_deg": leaf(got[0]), "price": leaf(J), "cosh_r": leaf(1 + J), "rapidity": leaf(r),
                                                 "speed": leaf(got[1]), "light_ratio": leaf(math.exp(r)), "chance_over_g": leaf(4 / J ** 2)}
    # one share in n
    shares = {}
    for n in (4, 5, 9, 16, 25, 49, 81):
        th = 2 * math.asin(1 / math.sqrt(n))
        clock = lambda: tuple(wl.size2(x) for x in wl.exchange_matrix(*wl.two_body("turn", th)[0])[0])
        books = lambda: tuple(wl.size2(x) for x in wl.exchange_matrix(*wl.two_body("boost", th)[0])[0])
        a = T.equal(f"one share in {n} crosses, read by the clock: stays, crosses", (F(n - 1, n), F(1, n)), clock, HAND, 1e-12)
        b = T.equal("      the same event read along the books", (F(n, n - 1), F(1, n - 1)), books, HAND, 1e-12)
        J = F(2, n - 1)
        r = wl.rapidity_of_price(J)
        T.equal("      price there", J, lambda: wl.price(wl.exchange_matrix(*wl.two_body("boost", th)[0])), HAND, 1e-12)
        by_clock = (F(n - 1, n) + F(1, n) + F(1, n) + F(n - 1, n)) / 2 - 1          # half the sum of the four squared amounts, less one
        T.equal("      price by the clock", by_clock, lambda: wl.price(wl.exchange_matrix(*wl.two_body("turn", th)[0])), HAND, 1e-12)
        shares[f"n_{n}"] = {"n": n, "clock_stays": leaf(F(n - 1, n)), "clock_crosses": leaf(F(1, n)), "clock_price": leaf(by_clock),
                            "books_stays": leaf(F(n, n - 1)), "books_crosses": leaf(F(1, n - 1)), "J": leaf(J), "price": leaf(J),
                            "cosh_r": leaf(1 + J), "rapidity": leaf(r), "speed": leaf(math.tanh(r)), "light_ratio": leaf(math.exp(r)),
                            "weight_over_g": leaf(F(n - 1)), "chance_over_g": leaf(F((n - 1) ** 2)), "theta_deg": leaf(math.degrees(th))}
    T.equal("one share in nine: speed 3/5, light rises by the factor 2", (0.6, 2.0),
            lambda: (lambda r: (math.tanh(r), math.exp(r)))(wl.rapidity_of_price(F(1, 4))), HAND, 1e-12)

    # twice the cost
    pairs = [(F(1, 4), F(1, 2)), (F(1, 2), F(1)), (F(1), F(2)), (F(2), F(4)), (F(4), F(8)), (F(-1, 4), F(-1, 2)), (F(-1, 2), F(-1)), (F(-5, 2), F(-5))]
    twice = []
    for a, b in pairs:
        q = T.equal(f"cost {a} against cost {b}: as often as", F(4), lambda: wl.chance(a) / wl.chance(b), HAND)
        twice.append({"J": num(a), "J_exact": str(a), "J_twice": num(b), "J_twice_exact": str(b), "kind": wl.kind_of(a), "ratio": num(q)})

    # against Dirac matrices
    against = {}
    for kind, sign in (("turn", 1), ("boost", -1), ("trade", -1)):
        rng = random.Random(f"{SEED} {kind}")
        ratios = []

        def miss():
            for _ in range(EVENTS):
                d, w = wc.compare_exchange(kind, rng.uniform(0.05, 3.09), rng.uniform(0.3, 3), [rng.uniform(0, 6.28) for _ in range(4)], rng.uniform(0, 6.28))
                ratios.append(d / (2 * w))
            return max(abs(x - sign) for x in ratios)
        m = T.under(f"{EVENTS} random {kind}s: one photon in Dirac matrices = 2 x ({sign}) x the exchange by its acts", 1e-11, miss, BOOK)
        against[kind] = {"events": leaf(EVENTS), "worst_miss": rounding(m, 1e-11), "bound": leaf(1e-11, INPUT, tol=None, note="limit set before the run"),
                         "factor": leaf(sign, INPUT, note="sign set before the run: plain spinors for every particle in time, against entries that carry the sign of their side"),
                         "factor_found": leaf(sum(ratios).real / len(ratios), tol=1e-9, note="mean of diagram / (2 x exchange) over the events; every single one is within the bound of the sign set before")}

    curve = {"note": "head on; angle in degrees; costs of the three kinds", "tag": CALC, "tol": 1e-12, "theta_deg": [], "turn": [], "boost": [], "trade": []}
    for deg in range(5, 180, 5):
        curve["theta_deg"].append(deg)
        for kind in wl.KINDS:
            curve[kind].append(wl.cost_at_angle(kind, math.radians(deg)))

    events = []
    rng = random.Random(f"{SEED} events")
    for kind in wl.KINDS * 2:
        th, E, ph, fi = rng.uniform(0.3, 2.8), rng.uniform(0.5, 2), [rng.uniform(0, 6.28) for _ in range(4)], rng.uniform(0, 6.28)
        (u, v, u2, v2), sides = wl.two_body(kind, th, E, ph, fi)
        J = wl.cost(wl.exchange_matrix(u, v, u2, v2)).real
        events.append({"kind": kind, "theta_deg": math.degrees(th), "energy": E, "u": plain(u), "v": plain(v), "u_next": plain(u2), "v_next": plain(v2),
                       "sides": [list(sides[0]), list(sides[1])], "J": J, "price": wl.price_of_cost(J), "weight": num(wl.exchange_by_acts(1, 1, u, v, u2, v2)),
                       "chance_over_g": wl.chance(J), "tag": CALC, "tol": 1e-9})
    return {
        "what": "One exchange. Account 1 goes u to u_next, account 2 goes v to v_next. Weight g1 g2 / (b c) = <u,v><v,u> g1/<u,u_next> g2/<v,v_next>, "
                "without the factor i. J = 2 b c / det. Size of the weight 2 g1 g2 / |J|, chance 4 (g1 g2)^2 / J^2. chance_over_g is 4 / J^2.",
        "kinds": kinds, "matrices": matrices, "at_angle": at_angle, "boost_costs": boost, "one_share_in": shares, "twice_the_cost": {"tag": CALC, "tol": 0, "rows": twice,
        "ratio": leaf(F(4))}, "against_dirac": against, "curve": curve, "events": events}


# ------------------------------------------------------------------------------------------------ 2. two electrons

RATE_WORDS = {"law": "the law", "no_front": "the two areas in front left out", "plus": "a plus sign between the two readings", "apart": "the two chances added"}


def two_electrons(T):
    T.head("Two polarized electrons")
    es = wl.right_angle_entries()
    out = {"what": "Two electrons head on. asymmetry = (opposite hands - equal hands) / (opposite hands + equal hands) = (equal spins - opposite spins) / (sum). "
                   "Rates are in units of (g^2)^2, both electrons with the energy 1/2 where two exact rates are listed."}
    T.equal("the exact right-angle event is a turn of cost -1 and price 0", (Fr(-1), Fr(0)),
            lambda: (wl.cost(wl.exchange_matrix(*es)).re, wl.price(wl.exchange_matrix(*es))), HAND)
    for rule, rates, A in (("law", (16, 2), Fr(-7, 9)), ("no_front", (16, 8), Fr(-1, 3)), ("plus", (0, 2), Fr(1)), ("apart", (8, 2), Fr(-3, 5))):
        got = T.equal(f"90 degrees, {RATE_WORDS[rule]}: rate for equal hands, for opposite hands", rates, lambda: wl.rates_of(*es, rule), BOOK if rule == "law" else HAND)
        A2 = T.equal("      asymmetry", A, lambda: (got[1] - got[0]) / Fr(got[1] + got[0]), BOOK if rule == "law" else HAND)
        out[f"{rule}_90"] = leaf(A2)
        out[f"{rule}_90_rates"] = {"equal_hands": leaf(got[0]), "opposite_hands": leaf(got[1])}
        if rule in ("law", "no_front"):
            r = T.equal("      equal hands happen this many times as often as opposite hands", Fr({"law": 8, "no_front": 2}[rule]), lambda: Fr(got[0]) / Fr(got[1]), HAND)
            out[f"{rule}_90_ratio"] = leaf(r, note="equal hands (opposite spins) over opposite hands (equal spins)")
    want = {75: (-0.70096755, 0.448184, -0.504293), 60: (-0.51479290, 0.123288, -0.322314), 45: (-0.30612245, 0.030303, -0.170732)}
    for deg, abc in want.items():
        T.equal(f"{deg} degrees: law, plus sign, chances added", abc,
                lambda: tuple(round(wl.asymmetry(math.radians(deg), r), n) for r, n in (("law", 8), ("plus", 6), ("apart", 6))), OTHER, 1e-9)
    for deg, x in ((60, Fr(-3, 13)), (45, Fr(-1, 7))):
        T.equal(f"{deg} degrees, front left out: -(1 - c^2)/(3 + c^2)", x, lambda: wl.asymmetry(math.radians(deg), "no_front"), HAND, 1e-12)
    curve = {"tag": CALC, "tol": 1e-10, "theta_deg": list(range(5, 180, 5))}
    for rule in ("law", "no_front", "plus"):
        T.under(f"{RATE_WORDS[rule]}, 5 to 175 degrees: rates from the acts against the closed formula", 1e-12,
                lambda: max(abs(x - wl.asymmetry_closed(math.radians(d), rule)) for d, x in zip(curve["theta_deg"], curve.setdefault(rule, [wl.asymmetry(math.radians(d), rule) for d in curve["theta_deg"]]))), HAND)
    curve["apart"] = [wl.asymmetry(math.radians(d), "apart") for d in curve["theta_deg"]]
    out["curve"] = curve
    rng = random.Random(f"{SEED} electrons")

    def dirac():
        worst = 0.0
        for _ in range(100):
            th, E, ph = rng.uniform(0.1, 3.04), rng.uniform(0.3, 3), [rng.uniform(0, 6.28) for _ in range(4)]
            for a, b in zip(wc.dirac_electron_rates(th, E, ph), wl.electron_rates(th, "law", E, ph)):
                worst = max(worst, abs(a / b - 1))
        return worst
    m = T.under("both rates against Dirac matrices, 100 random angles, energies and own phases", 1e-11, dirac, BOOK)
    out["against_dirac"] = {"events": leaf(100), "worst_miss": rounding(m, 1e-11), "bound": leaf(1e-11, INPUT, tol=None, note="limit set before the run")}

    # the laboratory side
    pe, de, pl, dl = 86.00, 0.67, 87.44, 0.88
    src = "arXiv:1610.06083, table 3, rows at 4.5 microampere, total uncertainties"
    size = T.equal("size of the asymmetry that two instruments on one beam give: 7/9 x 86.00/87.44", 0.7650, lambda: round(7 / 9 * pe / pl, 4), PRINT, 1e-12)
    size = 7 / 9 * pe / pl
    err = size * math.hypot(de / pe, dl / pl)
    T.equal("      its uncertainty, the two relative ones added in quadrature", 0.0097, lambda: round(err, 4), PRINT, 1e-12)
    out["laboratory"] = {
        "what": "One electron beam, two instruments. One reads the polarization by electrons on electrons. Its calibration already uses the asymmetry 7/9, a known polarization of the electrons it "
                "is shot at, and the angles it accepts. The other reads it by light on electrons. If the one that uses light is right, and if the asymmetry over the accepted angles scales with its "
                "value at a right angle, the size of the asymmetry there is 7/9 times the ratio of the two readings. The errors of the two are taken as independent. The sign is not measured. No "
                "laboratory printed this number: it says that the two readings agree under these conditions, and is no new measurement.",
        "by_electrons": leaf(pe, INPUT, source=src), "by_electrons_error": leaf(de, INPUT, source=src),
        "by_light": leaf(pl, INPUT, source=src), "by_light_error": leaf(dl, INPUT, source=src),
        "size": leaf(size, CALC, note="worked out from the two readings"), "size_error": leaf(err, CALC),
        "law_size": leaf(abs(Fr(out["law_90"]["exact"]))), "no_front_size": leaf(abs(Fr(out["no_front_90"]["exact"]))),
        "errors_from_law": leaf((7 / 9 - size) / err), "errors_from_no_front": leaf((size - 1 / 3) / err)}
    T.equal("      distance to 7/9 and to 1/3, in units of that uncertainty", (1.3, 44.3),
            lambda: (round((7 / 9 - size) / err, 1), round((size - 1 / 3) / err, 1)), HAND, 0.011)
    # the same number, asked as a question about cost
    four = wl.right_angle_entries()
    a, b, c, d = four
    T.equal("at a right angle, costs: equal hands (both readings), opposite hands (both ways)", (Fr(-1), Fr(-1), Fr(2), Fr(2)),
            lambda: tuple(wl.cost(wl.exchange_matrix(*e)).re for e in ((a, b, c, d), (a, b, d, c), (a, d, c, b), (a, c, d, b))), HAND)
    R = T.equal("chance at cost 1 over chance at cost 2", Fr(4), lambda: wl.chance(Fr(1)) / wl.chance(Fr(2)), HAND)
    T.equal("      two readings that add up against two ways that are told apart: asymmetry (1 - 2R)/(1 + 2R)", Fr(-7, 9), lambda: (1 - 2 * R) / (1 + 2 * R), HAND)
    back = lambda x: (1 + x) / (2 * (1 - x))
    lab, lab_err = back(size), err / (1 - size) ** 2
    T.equal("      so the two instruments give for that ratio, and its uncertainty", (3.75, 0.18), lambda: (round(lab, 2), round(lab_err, 2)), HAND, 1e-12)
    T.equal("      distance to 4 in units of that uncertainty; front left out would give the ratio 1", (1.4, Fr(1)), lambda: (round((4 - lab) / lab_err, 1), back(Fr(1, 3))), HAND, 1e-9)
    out["laboratory"]["cost_ratio"] = {
        "what": "At a right angle two electrons of equal hands exchange at cost 1, two of opposite hands at cost 2. The asymmetry is (1 - 2R)/(1 + 2R), where R is the chance at cost 1 over the chance "
                "at cost 2. So the two instruments measure how much rarer the double cost is.",
        "law": leaf(R), "two_instruments": leaf(lab), "two_instruments_error": leaf(lab_err), "front_left_out": leaf(back(Fr(1, 3))), "errors_from_law": leaf((4 - lab) / lab_err)}
    return out


# ------------------------------------------------------------------------------------------------ 3. what breaks

def break_it(T):
    T.head("What breaks when a premise is dropped")
    out = {}
    # (a) the reading
    chain, sides = wl.recorded_chain()
    T.equal("four accounts, three exchanges on record: costs of the turn, the boost and the trade", (Fr(-32, 25), Fr(9, 8), Fr(-25, 8)),
            lambda: tuple(wl.cost(wl.exchange_matrix(*e)).re for e in chain), HAND)

    def stands():
        for (u, v, u2, v2), (s, t) in zip(chain, sides):
            a = wl.plus(wl.tensor(u, wl.mirror(u, s[0])), wl.tensor(v, wl.mirror(v, s[1])))
            b = wl.plus(wl.tensor(u2, wl.mirror(u2, t[0])), wl.tensor(v2, wl.mirror(v2, t[1])))
            if a != b:
                return False
        return True
    T.equal("each of the three totals is the same before and after, with the entries in credit and in debt", True, stands, HAND)
    READ = list(product(("before", "after"), repeat=2))
    law, bent = (lambda x: 1), (lambda x: 1 + x / 2)

    def all_readings(F):
        parts = [[wl.exchange_with_reading(F, *e, *r) for r in READ] for e in chain]
        return [a * b * c for a, b, c in product(*parts)], parts
    seen = {}
    T.equal("the law, 64 ways to say who read which entry: different weights", 1, lambda: len(set(seen.setdefault("law", all_readings(law))[0])), HAND)
    T.equal("an act that weighs (1 + x/2) / <l, n>, x = <l, r><r, n> / <l, n>, the same 64 ways: different weights", 64, lambda: len(set(seen.setdefault("bent", all_readings(bent))[0])), WRONG)
    same, (many, parts) = seen["law"][0], seen["bent"]
    T.over("      largest chance over smallest chance", 1e5, lambda: (lambda s: float(max(s) / min(s)))(seen.setdefault("sizes", [wl.size2(x / same[0]) for x in many])))
    sizes = seen["sizes"]
    rng = random.Random(f"{SEED} reading")
    small = lambda: CQ(rng.randint(-4, 4), rng.randint(-4, 4))

    def frames_allow_it():
        for _ in range(30):
            l, r, n = ((small(), small()) for _ in range(3))
            a, b, c = CQ(rng.randint(1, 4), rng.randint(-3, 3)), small(), small()
            S = ((a, b), (c, (1 + b * c) / a))
            move = lambda e: (S[0][0] * e[0] + S[0][1] * e[1], S[1][0] * e[0] + S[1][1] * e[1])
            if wl.area(l, n) == 0:
                continue
            z, w = CQ(rng.randint(1, 5), 2), CQ(3, rng.randint(1, 5))
            here = wl.reading_number(l, r, n)
            if wl.reading_number(*map(move, (l, r, n))) != here or wl.reading_number((z * l[0], z * l[1]), r, (w * n[0], w * n[1])) != here:
                return False
        return True
    T.equal("x is the same in every frame and in every own unit of l and n, so these alone allow any function of x", True, frames_allow_it, HAND)
    out["read_unseen"] = {
        "what": "Drop 'the reading is not seen' and an act may weigh F(x) / <l, n> with any function F of x = <l, r><r, n> / <l, n>, r = the partner's entry that was read. "
                "Example F(x) = 1 + x/2 on three exchanges that all stand in the record. In each act the account read the partner's entry from before or from after.",
        "F": "1 + x/2",
        "entries": [{"kind": k, "u": text(e[0]), "v": text(e[1]), "u_next": text(e[2]), "v_next": text(e[3]), "sides": [list(s[0]), list(s[1])],
                     "J": exact(wl.cost(wl.exchange_matrix(*e))), "weight": text(wl.exchange_by_acts(1, 1, *e)),
                     "readings": [{"account_1_read": r[0], "account_2_read": r[1], "weight": num(x), "weight_exact": exact(x)} for r, x in zip(READ, p)],
                     "tag": CALC, "tol": 1e-12}
                    for k, e, s, p in zip(("turn", "boost", "trade"), chain, sides, parts)],
        "chain_weight": leaf(same[0]),
        "chain_weights": {"tag": CALC, "tol": 1e-12, "order": "exchange 1 slowest, exchange 3 fastest; in each: (before, before), (before, after), (after, before), (after, after)",
                          "values": [num(x) for x in many]},
        "ways": leaf(len(many)), "different_with_law": leaf(len(set(same))), "different_without": leaf(len(set(many))),
        "chance_smallest": leaf(float(min(sizes)), note="chance over the law's chance"), "chance_largest": leaf(float(max(sizes)), note="chance over the law's chance"),
        "largest_over_smallest": leaf(float(max(sizes) / min(sizes)))}

    # (b) the front factor
    units = []
    for z in (CQ(1), CQ(2), CQ(2, 1), CQ(0, 3), CQ(Fr(1, 2)), CQ(Fr(3, 5), Fr(4, 5))):
        keep = T.equal(f"an entry between two exchanges in the unit {show(z)}: chance with the law, over the chance in the unit 1", Fr(1),
                       lambda: wl.size2(wl.chain_with_unit(chain, z) / wl.chain_with_unit(chain, CQ(1))), HAND)
        lose = T.equal("      with the front factors left out: 1/|unit|^4", 1 / wl.size2(z) ** 2,
                       lambda: wl.size2(wl.chain_with_unit(chain, z, lambda a, b: 1) / wl.chain_with_unit(chain, CQ(1), lambda a, b: 1)), WRONG)
        units.append({"unit": num(z), "unit_exact": exact(z), "size": abs(z), "law": num(keep), "front_left_out": num(lose), "front_left_out_exact": exact(lose)})
    at90 = {}
    for rule in ("law", "no_front"):
        eq, op = (Fr(x) for x in wl.rates_of(*wl.right_angle_entries(), rule))
        at90[rule] = ((op - eq) / (op + eq), eq / op)
    out["front_factor"] = {
        "what": "The two areas <u, v><v, u> in front of an exchange. Without them (1) the private unit of an entry in the middle shows: the chance goes as 1/|unit|^4; "
                "(2) two polarized electrons at a right angle have the asymmetry -1/3 instead of -7/9.",
        "law_90": leaf(at90["law"][0]), "without_90": leaf(at90["no_front"][0]), "law_90_ratio": leaf(at90["law"][1]), "without_90_ratio": leaf(at90["no_front"][1]),
        "private_unit": {"tag": CALC, "tol": 1e-12, "rows": units}}

    out["add_all_histories"] = three_meetings(T)
    return out


def three_meetings(T):
    """one account meets three partners; two rules for the entries in the middle; adding both counts everything twice"""
    web = wl.three_meeting_web()
    acc, partners = wl.THREE["account"], wl.THREE["partners"]
    T.equal("one account meets three partners in turn: totals balance", 0, lambda: wl.balance_miss(web), HAND)
    ts = [Fr(x) for x in (-2, -22, -8, 0, 1, 5)] + [Fr(1, 2)]
    T.equal("the histories at t = -2, -22, -8, 0, 1, 5, 1/2 leave exactly this record", [True] * 7, lambda: [wl.run_curve_postings(t) for t in ts], HAND)

    def one_order(ps):
        """exact weights, straight from the amounts, of the law's two histories {w, y}, {x, w} and of the two histories {x, y}, for one order of the partners"""
        V = [wl.partner_field(p)[0] for p in ps]
        return ([wl.history_by_amounts(po, e, o, a, V) for e, o, po, a in wl.nested_histories(acc, ps)],
                [wl.history_by_amounts(((0, 2), (1, 3)), e, o, a, V) for e, o, a in wl.neighbour_histories(acc, ps)])
    nested = T.equal("order 1, 2, 3: weights of {w, y} and {x, w}, straight from the amounts", (Fr(-1, 240), Fr(-1, 35)), lambda: tuple(one_order(partners)[0]), OTHER)
    other = T.equal("order 1, 2, 3: weights of the two histories {x, y}", (Fr(-1, 32), Fr(-1, 672)), lambda: tuple(one_order(partners)[1]), OTHER)
    T.equal("either pair adds to", Fr(-11, 336), lambda: sum(one_order(partners)[0]), HAND)
    T.equal("      the other pair", sum(nested), lambda: sum(one_order(partners)[1]), TWO)
    # the poles of the one curve
    h = Fr(1, 10 ** 9)

    def residue(t0):
        """limit of (t - t0) x weight, exact by cancelling the factor"""
        rest = [t0 + a for a in (2, 8, 22) if t0 + a != 0]
        return (t0 + 6) ** 2 / (32 * rest[0] * rest[1])
    residues = T.equal("on the curve the weight per t is (t+6)^2 / (32 (t+2)(t+8)(t+22)); its residues at t = -2, -22, -8 and at infinity, with their signs",
                       (Fr(1, 240), Fr(1, 35), Fr(-1, 672), Fr(-1, 32)),
                       lambda: (*(residue(Fr(t)) for t in (-2, -22, -8)), -(Fr(10 ** 15) * wl.curve_weight(Fr(10 ** 15))).limit_denominator(1000)), HAND)
    T.equal("      the four add to", Fr(0), lambda: sum(residues), HAND)
    T.under("      the same four from the calculator's curve close by (10^-9 away, and at t = 10^9), largest miss", 1e-8,
            lambda: max(abs(float(x - r)) for x, r in zip([h * wl.curve_weight(Fr(t) + h) for t in (-2, -22, -8)] + [-wl.curve_weight(1 / h) / h], residues)), TWO)
    T.equal("      the weights of {w, y}, {x, w} are minus the first two residues, those of the two {x, y} plus the last two",
            (-residues[0], -residues[1], residues[2], residues[3]), lambda: (*one_order(partners)[0], *one_order(partners)[1][::-1]), TWO)
    # all six orders
    six = lambda: [(order, *map(sum, one_order([partners[i] for i in order]))) for order in permutations(range(3))]
    found = []
    T.equal("orders, of all six, in which the two rules give different sums", 0, lambda: sum(a != b for _, a, b in keep(found, six())), TWO)
    rows = [{"order": [i + 1 for i in order], "law": num(a), "law_exact": str(a), "other_rule": num(complex(b)), "other_rule_exact": str(b)} for order, a, b in found]
    got = T.equal("all six orders, the law's rule: 12 histories", Fr(-251, 13440), lambda: wl.web_amplitude(web)[0], OTHER)
    T.equal("      the same, order by order from the amounts", got, lambda: sum(a for _, a, _ in six()), TWO)
    D = dr.Dirac(CQ(0, 1), Fr(1, 2))
    book = T.equal("the diagrams in Dirac matrices = 2^3 x that", Fr(-251, 1680), lambda: wc.web_diagrams(D, web, []), BOOK)
    all_four = T.equal("all four histories in every order, added", Fr(-251, 6720), lambda: sum(a + b for _, a, b in six()), WRONG)
    double = T.equal("      this many times the diagrams", Fr(2), lambda: sum(a + b for _, a, b in six()) * 8 / CQ.of(book).re, WRONG)
    at = {t: T.equal(f"amounts x, y, w of the history at t = {t}", xyw, lambda: wl.curve_amounts(Fr(t)), HAND)
          for t, xyw in ((-2, (Fr(0), Fr(5, 2), Fr(3))), (-22, (Fr(-5, 3), Fr(0), Fr(1, 2))), (-8, (Fr(3), Fr(1), Fr(0))))}
    T.equal("      and far out on the curve (t = 10^12)", (-1.0, -1.0, 0.0), lambda: tuple(float(z) for z in wl.curve_amounts(Fr(10 ** 12))), HAND, 1e-10)
    used = lambda t, names: {n: str(z) for n, z in zip("xyw", at[t]) if n in names}
    curve = []
    for t in (-30, -22, -15, -12, -9, -8, -7, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 7, 8, 10, 20):
        t = Fr(t)
        if t in (-10, 6, -6):
            continue
        x, y, w = wl.curve_amounts(t)
        k = None if t in (-2, -8, -22) else wl.curve_weight(t)
        curve.append({"t": int(t), "x": str(x), "y": str(y), "w": str(w), "weight_per_t": None if k is None else str(k),
                      "x_value": float(x), "y_value": float(y), "w_value": float(w), "weight_per_t_value": None if k is None else float(k)})
    sizes = [abs(r) for r in residues]
    return {
        "what": "One account meets partners 1, 2, 3 and nobody wrote down its two entries in the middle. Three postings can pass a middle: x from the first entry to the second middle, "
                "y from the first middle to the last entry, w from the first entry to the last. One amount stays free, so a whole curve of histories leaves the one record. "
                "Four of them use only two postings. The law adds {w, y} and {x, w}; the other two are both {x, y}. Either pair gives the whole answer, so adding all four doubles it. "
                "Which pair is added is put in on the first road; for this record the two rules agree order by order. 'weight' is the amplitude of a history with its sign, 'size' its size.",
        "amounts": {"x": "-(t+2)/(t+10)", "y": "-(t+22)/(t-6)", "w": "-16(t+8)/((t-6)(t+6))", "weight_per_t": "(t+6)^2 / (32 (t+2)(t+8)(t+22))"},
        "histories": {
            "w_y": {"uses": ["w", "y"], "t": -2, "size": leaf(abs(nested[0])), "weight": leaf(nested[0]), "in_the_law": True, "amounts": used(-2, "yw")},
            "x_w": {"uses": ["x", "w"], "t": -22, "size": leaf(abs(nested[1])), "weight": leaf(nested[1]), "in_the_law": True, "amounts": used(-22, "xw")},
            "x_y_1": {"uses": ["x", "y"], "t": -8, "size": leaf(abs(other[1])), "weight": leaf(other[1]), "in_the_law": False, "amounts": used(-8, "xy")},
            "x_y_2": {"uses": ["x", "y"], "t": "infinity", "size": leaf(abs(other[0])), "weight": leaf(other[0]), "in_the_law": False, "amounts": {"x": "-1", "y": "-1"}}},
        "residues": dict({"what": "Residues of the weight per t at the four places, with their signs. They add to zero. The weights of {w, y} and {x, w} are minus their residues, those of the two {x, y} are plus theirs."},
                         **{n: leaf(r) for n, r in zip(("w_y", "x_w", "x_y_1", "x_y_2"), residues)}, sum=leaf(sum(residues))),
        "poles_exact": [str(p) for p in sizes],
        "pair_sum": leaf(sizes[0] + sizes[1], note="sum of the sizes; all four weights are negative, so either pair adds to minus this"),
        "all_four": leaf(sum(sizes), note="sum of the sizes; the four weights add to minus this"), "times_too_large": leaf(int(double)),
        "six_orders": {"tag": CALC, "tol": 1e-12, "rows": rows},
        "total": leaf(got), "total_with_all_four": leaf(all_four), "dirac": leaf(book), "dirac_over_total": leaf((CQ.of(book) / got).re),
        "curve": {"tag": CALC, "tol": 1e-12, "rows": curve}, "web": web_text(web)}


# ------------------------------------------------------------------------------------------------ 4. two worked loops

def worked_loops(T):
    T.head("Two worked records with a loop")
    D = dr.Dirac(CQ(0, 1), Fr(1, 2))
    ref = (CQ(7, 1), CQ(-5, 2))
    small = wl.small_loop_web()
    T.equal("two accounts exchange twice, nobody recorded the entry in between: the record balances", 0, lambda: wl.balance_miss(small), HAND)

    def named(web, names):
        """every history: (book of account 1, book of account 2, weight, can it be written in one order)"""
        return [(*(wl.book_name(t, names) for t in trees), w, wl.writable_in_order(web, trees)) for trees, w in wl.histories(web)]
    names = {("x", 0): "1", ("x", 1): "2"}
    want = {("(1 | 2)", "(1 | 2)"): (Fr(-1, 24), True), ("(1 | 2)", "(2 | 1)"): (Fr(0), False), ("(2 | 1)", "(1 | 2)"): (Fr(-1, 32), False), ("(2 | 1)", "(2 | 1)"): (Fr(1, 6), True)}
    hist = []
    for key, value in want.items():
        w, in_order = T.equal(f"book of account 1 {key[0]}, book of account 2 {key[1]}: weight, and can it be written in one order", value,
                              lambda: next(((w, o) for a, b, w, o in named(small, names) if (a, b) == key), (Fr(0), None)), OTHER)
        hist.append({"book_1": key[0], "book_2": key[1], "weight": leaf(w), "in_order": in_order})
    n_small = T.equal("      histories in all", 4, lambda: wl.web_amplitude(small)[1], HAND)
    total = T.equal("the four add to", Fr(3, 32), lambda: wl.web_amplitude(small)[0], HAND)
    book = T.equal("the two diagrams (box and crossed box) in Dirac matrices = 2^2 x that", Fr(3, 8), lambda: wc.web_diagrams(D, small, []), BOOK)

    def with_sizes():
        """the same sum, if every middle weighs one over the size of its determinant and not one over the determinant itself"""
        t = Fr(0)
        for trees, w in wl.histories(small):
            for a, tree in enumerate(trees):
                acc = small["accounts"][a]
                middle = wl.plus(wl.tensor(acc["first"], acc["first_other"]), wl.received(small, a)[wl.order_of(tree)[0]])
                w = w if wl.det(middle) > 0 else -w
            t += w
        return t
    sizes = T.equal("      the four, if every middle weighed 1/|det P| in place of 1/det P", Fr(-17, 96), with_sizes, WRONG)
    out_small = {"what": "Two accounts exchange twice. One value of the total that goes round; the loop still has to be added up over it. Strength g1^2 g2^2 taken out.",
                 "histories": leaf(n_small), "rows": hist, "sum": leaf(total), "dirac": leaf(book), "dirac_over_sum": leaf((CQ.of(book) / total).re),
                 "sum_with_sizes": leaf(sizes, note="a wrong rule: every middle weighs one over the size of its determinant. The sign of the determinant matters"), "web": web_text(small)}

    lit = wl.lit_loop_web()
    T.equal("the same shape, account 1 reads a quantum, account 2 leaves one standing: the record balances", 0, lambda: wl.balance_miss(lit), HAND)
    names = {("x", 0): "1", ("x", 1): "2", ("q", 0): "in", ("q", 1): "out"}
    classes = ("zero", "in order", "crossed")

    def classed():
        """every history: (book of account 1, book of account 2, class, weight)"""
        return [(a, b, "zero" if w == 0 else ("in order" if o else "crossed"), w) for a, b, w, o in named(lit, names)]
    of = lambda c: [w for _, _, k, w in classed() if k == c]
    T.equal("histories", 144, lambda: wl.web_amplitude(lit)[1], HAND)
    count = dict(zip(classes, T.equal("      that weigh nothing, in one order, crossed", (108, 18, 18), lambda: tuple(len(of(c)) for c in classes), OTHER)))
    in_order = T.equal("sum of the 18 in one order", Fr(-3257, 30184), lambda: sum(of("in order")), OTHER)
    crossed = T.equal("sum of the 18 crossed ones (it is not zero)", Fr(569, 7546), lambda: sum(of("crossed")), OTHER)
    total = T.equal("all of them", Fr(-981, 30184), lambda: wl.web_amplitude(lit)[0], OTHER)
    pol = [D.vector(wc.polarization_total(q, ref)) for q in lit["quanta"]]
    book = T.equal("the 36 diagrams in Dirac matrices = 2^2 x that", Fr(-981, 7546), lambda: wc.web_diagrams(D, lit, pol), BOOK)
    T.over("without the crossed ones the sum misses the diagrams, relative miss", 1, lambda: abs(float((sum(of("in order")) * 4 - book).re / book.re)))
    first = lambda name: name.index("1") < name.index("2")

    def table(rows):
        """the histories as a table: rows are the books of account 1, columns those of account 2; and the order of both for a picture"""
        b1, b2 = (list(dict.fromkeys(r[i] for r in rows)) for i in (0, 1))
        grid, kind = ([[None] * len(b2) for _ in b1] for _ in (0, 1))
        flat = []
        for i, (a, b, c, w) in enumerate(rows):
            j, k = b1.index(a), b2.index(b)
            grid[j][k], kind[j][k] = str(w), c
            flat.append({"history": i, "row": j, "column": k, "class": c, "weight": num(w), "exact": str(w)})

        def picture(books, side):
            """books that weigh something first; among them those that write exchange 1 before exchange 2"""
            live = {r[side] for r in flat if r["class"] != "zero"}
            return sorted(range(len(books)), key=lambda i: (i not in live, not first(books[i]), i))
        return b1, b2, grid, kind, flat, picture(b1, "row"), picture(b2, "column")

    def checkered():
        *_, kind, _, pr, pc = table(classed())
        return all(kind[a][b] == ("zero" if i > 5 or j > 5 else ("in order" if (i < 3) == (j < 3) else "crossed")) for i, a in enumerate(pr) for j, b in enumerate(pc))
    T.equal("sorted, the 36 with a weight fill 6 rows by 6 columns, in four blocks of 3 by 3: in order, crossed; crossed, in order", True, checkered, OTHER)
    b1, b2, grid, kind, flat, pr, pc = table(classed())
    alive = [r for r in flat if r["class"] != "zero"]
    out_lit = {"what": "Two accounts exchange twice; account 1 reads one quantum and uses it up, account 2 writes one and leaves it standing. One value of the total that goes round. "
                       "Rows are the books of account 1, columns those of account 2. In a book's name the meetings stand in the order in which they are written "
                       "(1, 2 = the two exchanges, in, out = the quanta) and each bar is a middle entry that one posting passes. 'In order' means that all entries can be "
                       "written one after another. 'Crossed' means that the two books disagree about which exchange came first.",
               "histories": leaf(len(flat)), "zero": leaf(count["zero"]), "in_order": leaf(count["in order"]), "crossed": leaf(count["crossed"]), "with_weight": leaf(len(alive)),
               "sum": leaf(total), "sum_in_order": leaf(in_order), "sum_crossed": leaf(crossed), "dirac": leaf(book), "dirac_over_sum": leaf((CQ.of(book) / total).re), "diagrams": leaf(math.prod(math.factorial(len(wl.meetings(lit, a))) for a in (0, 1))),
               "smallest_weight": leaf(min(abs(r["weight"]) for r in alive)), "largest_weight": leaf(max(abs(r["weight"]) for r in alive)),
               "books_1": b1, "books_2": b2, "picture_rows": pr, "picture_columns": pc, "class": kind, "weight_exact": grid, "tag": CALC, "tol": 1e-12, "list": flat, "web": web_text(lit)}
    return out_small, out_lit


# ------------------------------------------------------------------------------------------------ 5. light

def light(T):
    T.head("Light of one hand: the short formula")
    T.equal("one charge reads a quantum and leaves one standing: <l,k><k,l> g^2 / (<l,q><q,n>), with (1,0), (0,1), (1,1), (2,5)", Fr(-1, 3),
            lambda: wl.light_formula((Fr(1), Fr(0)), (Fr(0), Fr(1)), [(Fr(1), (Fr(1), Fr(0)), (Fr(2), Fr(5)))], [(Fr(1), Fr(1))]), HAND)
    out = {"what": "Two entries L1, L2 come in: two charges, or a charge and one quantum. Quanta q1, q2, ... are left standing, all of one hand. "
                   "Sum over who wrote which quantum and in which order: <L1,L2><L2,L1> x product of g / <entry, next entry> along every book.",
           "cases": {}, "events": []}
    rng = random.Random(f"{SEED} light")
    worst_all = 0.0
    for charges in (1, 2):
        for quanta in (1, 2, 3):
            n_events = 40
            data = []

            def run():
                w = 0.0
                for _ in range(n_events):
                    start, books, q = wc.light_event(rng, charges, quanta)
                    g = [rng.choice((1.0, -1.0, 0.7)) for _ in range(charges)]
                    d, h, f, n = wc.compare_light(start, books, q, g)
                    w = max(w, abs(h / f - 1), abs(d / f - 1))
                    data.append((start, books, q, g, d, h, f, n))
                return w
            m = T.under(f"{charges} charge{'s' if charges > 1 else ''}, {quanta} quanta left standing, {n_events} random events: diagrams, sum over histories and short formula agree",
                        1e-9, run, BOOK)
            worst_all = max(worst_all, m)
            out["cases"][f"charges_{charges}_quanta_{quanta}"] = {"events": leaf(n_events), "histories_each": leaf(data[0][7]),
                                                                  "terms_each": leaf(math.factorial(quanta) * (1 if charges == 1 else quanta + 1)),
                                                                  "worst_miss": rounding(m, 1e-9), "bound": leaf(1e-9, INPUT, tol=None, note="limit set before the run")}
            if quanta < 3:
                start, books, q, g, d, h, f, n = data[0]
                out["events"].append({"charges": charges, "quanta": quanta, "L1": plain(start[0]), "L2": plain(start[1]),
                                      "books": [{"g": gg, "first": plain(a), "last": plain(b)} for gg, (a, b) in zip(g, books)], "q": plain(q),
                                      "formula": num(f), "sum_over_histories": num(h), "diagrams": num(d), "histories": n, "tag": CALC, "tol": 1e-9})
    out["events_in_all"] = leaf(sum(c["events"]["value"] for c in out["cases"].values()))
    out["bound"] = leaf(1e-9, INPUT, tol=None, note="limit set before the run")
    out["worst_miss"] = rounding(worst_all, 1e-9)

    def gauge():
        """another reference pair changes nothing (exact numbers)"""
        r = random.Random(f"{SEED} reference")
        web = wl.lit_loop_web()
        D = dr.Dirac(CQ(0, 1), Fr(1, 2))
        vals = set()
        for _ in range(6):
            refs = [(CQ(r.randint(1, 9), r.randint(-5, 5)), CQ(r.randint(-9, -1), r.randint(-5, 5))) for _ in web["quanta"]]
            vals.add(CQ.of(wc.web_diagrams(D, web, [D.vector(wc.polarization_total(q, x)) for q, x in zip(web["quanta"], refs)])))
        return len(vals)
    T.equal("the lit loop's diagrams with six other choices of the polarization vectors: different answers", 1, gauge, BOOK)
    T.equal("      and with (g - x q q / q^2) / q^2 for the photon, x = 3/7", Fr(3, 8),
            lambda: wc.web_diagrams(dr.Dirac(CQ(0, 1), Fr(1, 2)), wl.small_loop_web(), [], Fr(3, 7)), BOOK)
    return out


# ------------------------------------------------------------------------------------------------ 6. random webs

def random_webs(T):
    T.head("Random webs: every history against every diagram")
    for name, limit in (("anticommutators of the Dirac matrices", 0.0), ("Dirac equation", 1e-13), ("hands (gamma5)", 1e-13), ("sum over hands of u u-bar", 1e-13),
                        ("rate, all hands: electron on muon", 1e-11), ("rate, all hands: pair to another pair", 1e-11),
                        ("rate, all hands: electron and positron", 1e-11), ("rate, all hands: light on an electron", 1e-11)):
        T.under(f"the matrices themselves: {name}", limit, lambda: dr.self_test(wl.entry, wl.momentum, random.Random(f"{SEED} self"))[name], BOOK)
    rng = random.Random(f"{SEED} orders")

    def slow():
        """the table over subsets gives the same as writing out every order"""
        worst = 0.0
        for _ in range(6):
            web = None
            while web is None:
                web = wc.real_web(rng, wc.random_shape(rng, most_accounts=1))
            acc, D = web["accounts"][0], dr.Dirac()
            photons = [(k, D.vector(t), wc.physical_polarization(web["quanta"][k[1]])) for k, t in wl.received(web, 0).items()]
            args = (D, D.left(acc["first"]), D.bar_row(acc["last_other"]), D.vector(wl.tensor(acc["first"], acc["first_other"])), photons)
            a, b = dr.line_tensor(*args)[()], dr.line_tensor_by_orders(*args)[()]
            worst = max(worst, abs(a - b) / max(abs(a), 1e-12) if abs(a) > 1e-9 else 0.0)
        return worst
    T.under("a line's diagrams from a table over subsets, against writing out every order", 1e-9, slow, TWO)

    rows = []

    def run_exact():
        rows.extend(wc.exact_batch(SEED, EXACT_WEBS))
        return sum(r["equal"] for r in rows)
    T.equal(f"{EXACT_WEBS} random webs in exact numbers: sum over histories x 2^(exchanges) equal to all diagrams in", EXACT_WEBS, run_exact, BOOK)
    parts = lambda z: (abs(z.re), abs(z.im))
    exact_miss = T.equal("      largest real or imaginary part of a difference, in exact numbers", Fr(0), lambda: max(max(parts(CQ.of(r["book"]) - CQ.of(r["law"]))) for r in rows), BOOK)
    count = lambda f: sum(1 for r in rows if f(r))
    stats = {"webs": leaf(EXACT_WEBS), "equal": leaf(count(lambda r: r["equal"])), "histories": leaf(sum(r["histories"] for r in rows)),
             "with_loop": leaf(count(lambda r: r["loops"] > 0)), "with_two_loops": leaf(count(lambda r: r["loops"] > 1)),
             "with_loop_and_light": leaf(count(lambda r: r["loops"] > 0 and r["quanta"] > 0)), "zero_on_both_sides": leaf(count(lambda r: r["zero"])),
             "miss": leaf(exact_miss, note="largest real or imaginary part of a difference, computed in fractions"), "seed": leaf(SEED, INPUT), "most_accounts": leaf(3, INPUT), "most_exchanges": leaf(3, INPUT), "most_quanta": leaf(3, INPUT)}
    T.equal(f"      of these with a loop at least {EXACT_WEBS // 5}, with loop and light at least {EXACT_WEBS // 10}, zero on both sides fewer than {EXACT_WEBS // 20}", True,
            lambda: stats["with_loop"]["value"] >= EXACT_WEBS // 5 and stats["with_loop_and_light"]["value"] >= EXACT_WEBS // 10 and stats["zero_on_both_sides"]["value"] < EXACT_WEBS // 20, HAND)
    pick, seen = [], set()
    for r in rows:                                 # one small example of each shape
        key = (r["accounts"], r["exchanges"], r["quanta"])
        if key in seen or r["zero"] or r["histories"] > 48 or r["accounts"] == 1:
            continue
        seen.add(key)
        pick.append({"accounts": r["accounts"], "exchanges": r["exchanges"], "quanta": r["quanta"], "loops": r["loops"], "histories": r["histories"],
                     "web": web_text(r["web"]), "sum_over_histories_exact": text(CQ.of(r["law"]) / 2 ** r["exchanges"]), "diagrams_exact": text(r["book"]),
                     "sum_over_histories": num(CQ.of(r["law"]) / 2 ** r["exchanges"]), "tag": CALC, "tol": 1e-12})
        if len(pick) == 8:
            break

    real = []

    def run_real():
        real.extend(wc.real_batch(SEED, REAL_WEBS))
        return max(r["miss"] for r in real if r["miss"] is not None)
    m = T.under(f"{REAL_WEBS} random webs, the entries on record with light-like real momenta that add up, credits and debts, pairs used up and made, own phases, light of both hands: "
                f"worst relative miss where |sum of the diagrams| > {wc.SMALLEST:g}", MISS_LIMIT, run_real, BOOK)
    ok = [r for r in real if r["miss"] is not None]
    nothing = [r for r in real if r["miss"] is None]
    misses = sorted(r["miss"] for r in ok)
    T.under("      median of the misses", 1e-12, lambda: misses[len(misses) // 2], BOOK)
    # where nothing is left there is no relative miss. The two sides are compared as they stand
    same = lambda f, g: [i for i, r in enumerate(real) if f(r)] == [i for i, r in enumerate(real) if g(r)]
    T.equal(f"      webs with |sum of the diagrams| of at most {wc.SMALLEST:g}: as many as there are webs of one account without an exchange whose quanta are all read on the same side of the books",
            sum(r["one_way"] for r in real), lambda: len(nothing), BOOK)
    T.equal("      they are the same webs, and the same as those in which every history has a factor zero", (True, True),
            lambda: (same(lambda r: r["miss"] is None, lambda r: r["one_way"]), same(lambda r: r["miss"] is None, lambda r: r["alive"] == 0)), HAND)
    law_zero = T.equal("      in these the sum over histories is exactly zero in", len(nothing), lambda: sum(r["law"] == 0 for r in nothing), HAND)
    gap = T.under("      and the diagrams add to zero up to rounding: largest size of the difference (not a relative miss)", ZERO_LIMIT, lambda: max(r["gap"] for r in nothing), BOOK)
    single = []
    T.equal("      they cancel and do not vanish one by one: in each of these webs the largest single diagram is above 0.01", True,
            lambda: min(keep(single, [wc.largest_diagram(r["web"]) for r in nothing])) > 0.01, BOOK)
    count2 = lambda f: sum(1 for r in real if f(r))
    stats2 = {"webs": leaf(REAL_WEBS), "with_size": leaf(len(ok), note="webs whose diagrams add to more than size_limit; the relative miss is taken for these"),
              "histories": leaf(sum(r["histories"] for r in real)),
              "with_loop": leaf(count2(lambda r: r["loops"] > 0)), "with_loop_and_light": leaf(count2(lambda r: r["loops"] > 0 and r["quanta"] > 0)),
              "with_complex_total": leaf(count2(lambda r: r["complex_total"]), note="webs with a loop in which the total of at least one exchange is complex. The entries on record are real momenta in all webs; "
                                         "of the totals that go round, half are drawn real and half complex"),
              "with_debt": leaf(count2(lambda r: r["debt"])), "with_pairs": leaf(count2(lambda r: r["trade"])),
              "worst_miss": rounding(m, MISS_LIMIT), "median_miss": dict(leaf(misses[len(misses) // 2], tol=None, note="rounding, depends on the machine"), limit=1e-12),
              "bound": leaf(MISS_LIMIT, INPUT, tol=None, note="limit set before the run"), "size_limit": leaf(wc.SMALLEST, INPUT, note="a sum of diagrams of at most this size counts as zero"),
              "without_size": leaf(len(nothing), note="webs whose diagrams add to at most size_limit: one account, no exchange, all quanta read on the same side of the books, so all light has one hand when every quantum is counted as going out"),
              "without_size_law_zero": leaf(law_zero, note="of these, webs in which the sum over histories is exactly zero, because every history has a factor zero"),
              "without_size_worst_gap": rounding(gap, ZERO_LIMIT), "without_size_largest_diagram": leaf(min(single), tol=1e-9, note="the size of the largest single diagram in each of these webs is at least this: they cancel"),
              "zero_bound": leaf(ZERO_LIMIT, INPUT, tol=None, note="limit set before the run"), "seed": leaf(SEED, INPUT)}
    # wrong rules on the same webs
    wrong = {}

    def misses_of(no_debt_sign=False, **kw):
        out = []
        for r in ok:
            web = r["web"]
            if no_debt_sign:
                web = dict(web, accounts=[dict(a, g=a["g"] * a["sides"][0]) for a in web["accounts"]])
            out.append(abs(r["book"] - wl.web_amplitude(web, **kw)[0]) / abs(r["book"]))
        return out
    equal, apart = [], []
    only_light = sum(1 for r in ok if r["exchanges"] == 0)
    for name, rule, kw in (("front_left_out", "the two areas in front of an exchange left out", dict(front_rule=lambda u, v: 1)),
                            ("front_as_a_size", "the front factor taken as a size, |<u, v>|^2", dict(front_rule=lambda u, v: wl.size2(wl.area(u, v)))),
                            ("finished_entry", "an act beside a passing posting weighs with the finished entry", dict(finished=True)),
                            ("no_debt_sign", "strength of an account in debt with the wrong sign", dict(no_debt_sign=True))):
        T._open(f"wrong rule on the same {len(ok)} webs: {rule}; agrees with the diagrams on", f"at most {len(ok) * 2 // 3}, never all", WRONG)
        found = misses_of(**kw)
        hit = sum(x < AGREE_LIMIT for x in found)
        T._shut(str(hit), hit <= len(ok) * 2 // 3)
        equal += [x for x in found if x < AGREE_LIMIT]
        apart += [x for x in found if x >= AGREE_LIMIT]
        wrong[name] = {"rule": rule, "agrees_on": leaf(hit), "of": leaf(len(ok))}
    most = T.under(f"      where a wrong rule agrees (a miss under {AGREE_LIMIT:g}), its largest miss; so the counts are the same with the limit of the law's own misses", MISS_LIMIT, lambda: max(equal), TWO)
    least = T.over("      where it does not agree, its smallest miss", 1e-3, lambda: min(apart))
    wrong["agree_limit"] = leaf(AGREE_LIMIT, INPUT, note="a wrong rule agrees with the diagrams on a web when its relative miss is under this")
    wrong["largest_miss_where_equal"] = rounding(most, MISS_LIMIT)
    wrong["smallest_miss_where_wrong"] = leaf(least, tol=1e-6)
    wrong["webs_without_an_exchange"] = leaf(only_light, note="there the front factor of an exchange plays no part")
    samples = []
    for r in ok:
        if r["loops"] and r["quanta"] and r["histories"] <= 200 and r["debt"]:
            samples.append({"histories": r["histories"], "loops": r["loops"], "web": web_numbers(r["web"]), "sum_over_histories": num(r["law"]), "diagrams": num(r["book"]),
                            "tag": CALC, "tol": 1e-8})
        if len(samples) == 3:
            break
    return {"what": "Random webs: who exchanges with whom, how often, who reads or writes light, and every number at random from a fixed seed. For each web the sum over all histories by the "
                    "law, and the sum over all Feynman diagrams with 4 by 4 Dirac matrices. Rule fixed beforehand, no free phase: diagrams = sum over histories with g = sqrt(2) x coupling "
                    "(in exact numbers: diagrams = 2^exchanges x sum over histories). Integrands at one value of the totals that go round; loops are not added up.",
            "fixed_beforehand": {"what": "What was fixed before the two sides were compared. Nothing was adjusted afterwards.",
                                 "strength": words("g = sqrt(2) x coupling", INPUT), "quantum_in_debt": leaf(-1, INPUT, note="one factor for every quantum on the debt side: its state carries the sign of that side")},
            "exact": stats, "real": stats2, "wrong_rules": wrong, "exact_examples": pick, "real_examples": samples}


# ------------------------------------------------------------------------------------------------ 7. count two, count four

def counts(T):
    T.head("The second road: what light has to count")
    (u, v, u2, v2), (s1, _) = wl.two_body("turn", math.pi / 2)
    rows = []
    for k in (1, 2, 3, 4):                         # energies 1, 2, 3, 4 times as large
        es, sd = wl.two_body("turn", math.pi / 2, energy=0.5 * k)
        got = T.equal(f"right angle, energy x {k}, s = {k * k}: chance with a count of 2, with a count of 4", (4.0, 4.0 * k ** 4),
                      lambda: tuple(wl.size2(wl.exchange_with_count(m, 1, 1, *es, *sd[0])[0]) for m in (0, 1)), HAND, 1e-12)
        rows.append({"energy": k, "s": k * k, "J": -1, "count_2": got[0], "count_4": got[1]})
    es, sd = wl.two_body("turn", math.radians(70), energy=0.75)
    T.equal("count 4 over count 2 is minus the determinant of the total of both accounts: energy 0.75 each, so -(1.5)^2", -2.25,
            lambda: (wl.exchange_with_count(1, 1, 1, *es, *sd[0])[0] / wl.exchange_with_count(0, 1, 1, *es, *sd[0])[0]).real, HAND, 1e-12)
    rng = random.Random(f"{SEED} count")
    g = lambda: CQ(rng.randint(-5, 5), rng.randint(-5, 5))
    pair = lambda: (g(), g())

    def over_total():
        """an exchange times det of what passes = <l, p><n1~, n2~>, for records in general position"""
        done = 0
        while done < 30:
            web = wc.exact_web(rng, (2, [(0, 1)], [], 0, 1))
            A, B = web["accounts"]
            if wl.area(A["first"], A["last"]) == 0 or wl.area(B["first"], B["last"]) == 0:
                continue
            W = wl.exchange_by_acts(1, 1, A["first"], B["first"], A["last"], B["last"])
            if W * wl.det(web["exchanges"][0]["total"]) != wl.exchange_over_total(A["first"], B["first"], A["last_other"], B["last_other"]):
                return False
            done += 1
        return True
    T.equal("an exchange times the determinant of the total that passes = <l, p><n1~, n2~>, 30 exact records", True, over_total, HAND)

    def at_the_pole(m):
        done = 0
        while done < 30:
            l, lo, q, po, a, b = pair(), pair(), pair(), pair(), g(), g()
            if a == 0 or b == 0 or wl.area(l, q) == 0 or wl.area(po, lo) == 0:
                continue
            (l, lo), (n1, n1o), (p, po), (n2, n2o), (q, qo) = wl.record_at_cost_zero(l, lo, q, po, a, b)
            if wl.plus(wl.tensor(l, lo), wl.tensor(p, po)) != wl.plus(wl.tensor(n1, n1o), wl.tensor(n2, n2o)):
                return False
            s = wl.det(wl.plus(wl.tensor(l, lo), wl.tensor(p, po)))
            two = wl.act_with_quantum(m, 1, l, q, n1) * wl.act_with_quantum(m, 1, n2o, qo, po)
            if wl.exchange_over_total(l, p, n1o, n2o) * (-s) ** m != -two:
                return False
            done += 1
        return True
    for m in (0, 1, 2):
        T.equal(f"count {2 * m + 2}: where the quantum can stand between the two, the exchange holds the two acts with it and the factor (-s)^{m}; 30 exact records",
                True, lambda: at_the_pole(m), HAND)
    F = Fr
    l, q, n = (F(1), F(2)), (F(3), F(-1)), (F(2), F(5))
    z = CQ(2, 1)
    for m in (0, 1, 2):
        T.equal(f"count {2 * m + 2}: the act's weight in another own unit z = 2 + i of the quantum, over the old one = z^{2 * m + 2}", z ** (2 * m + 2),
                lambda: wl.act_with_quantum(m, 1, l, (z * q[0], z * q[1]), n) / wl.act_with_quantum(m, 1, l, q, n), HAND)
    power = {m: T.equal(f"count {2 * m + 2}: the chance goes with this power of the energy", 4 * m, lambda: round(math.log(rows[-1][f"count_{2 * m + 2}"] / rows[0][f"count_{2 * m + 2}"]) / math.log(4), 9), HAND, 1e-9)
             for m in (0, 1)}
    # a chance is a number without a unit and holds g four times, so the strength has the unit energy^(-power/4)
    unit = {f"count_{2 * m + 2}": leaf(round(-power[m] / 4), note="power of energy in the strength g") for m in (0, 1)}
    # the textbook's gravity between two light charges, one graviton, against the count of four
    rng = random.Random(f"{SEED} graviton")
    phase = lambda: tuple(rng.uniform(0, 2 * math.pi) for _ in range(4))
    T.under("one graviton between two massless Dirac lines, equal and opposite hands, 60 random events: over the exchange with a count of 4 it is -(1 + 3t/(4s)) = -(1 + 3J/8), "
            "s = det of the total of both accounts, t = square of what passes; worst relative miss", 1e-10,
            lambda: max(abs(r / -w - 1) for r, w, _ in (wc.compare_graviton(kind, rng.uniform(0.2, 2.9), rng.uniform(0.3, 2), phase(), rng.uniform(0, 6)) for kind in ("turn", "boost") for _ in range(30))), BOOK)
    grav = T.equal("      at a right angle, without the common sign: equal hands, opposite hands", (0.625, 1.75),
                   lambda: tuple(-wc.compare_graviton(kind, math.pi / 2)[0].real for kind in ("turn", "boost")), BOOK, 1e-12)
    T.under("      at a small angle (0.001) the factor is 1: distance from it", 1e-5, lambda: max(abs(-wc.compare_graviton(kind, 0.001)[0] - 1) for kind in ("turn", "boost")), BOOK)
    out = {"what": "Let the quantum between two accounts count 2m + 2 times per unit of its own. Units and frames alone then give the exchange g1 g2 (-s)^m / (b c). s is the determinant of the "
                   "total that the two accounts have together; for two charges on one side of the books it is the squared energy of the pair in its own frame. "
                   "m = 0 (count 2) is the same at every energy: light. m = 1 (count 4) grows with the energy, so its strength has a unit, one over an energy, and at small angles it has "
                   "the shape s^2 / t. In the textbook that is how gravity weighs two light charges when little crosses. Only the shape and the unit are worked out here.",
           "m_0": {"m": 0, "count": 2, "weight": "g1 g2 / (b c), size 2 g1 g2 / |J|", "energy_power_of_chance": leaf(round(power[0]))},
           "m_1": {"m": 1, "count": 4, "weight": "g1 g2 (-s) / (b c), size 2 g1 g2 |s| / |J|", "energy_power_of_chance": leaf(round(power[1]))},
           "textbook_gravity": {"what": "One graviton between two massless charges of the textbook, over the exchange with a count of 4: the factor 1 + 3t/(4s) = 1 + 3J/8, without a common sign. It goes to 1 where little crosses. "
                                        "s is the determinant of the total of both accounts, t the square of what passes, J = 2t/s the cost. The rest, 3/4 of s in the amplitude, does not go to zero as the cost grows.",
                                "factor_90": leaf(grav[0], note="equal hands at a right angle, t = -s/2: 5/8"), "factor_90_opposite": leaf(grav[1], note="opposite hands at a right angle, t = s: 7/4")},
           "strength_unit": unit, "rows": {"tag": CALC, "tol": 1e-12, "note": "right angle, J = -1, strengths one", "rows": rows}}
    # one demand after another
    J = [F(1, 1000), F(1), F(1000)]
    rivals = {"law": (lambda x: 2 / x, "2/J", None), "faster_pole": (lambda x: 4 / x ** 2, "4/J^2", "at cost zero it does not hold the product of two acts with light"),
              "added_constant": (lambda x: 2 / x + 1, "2/J + 1", "it does not go to zero as the cost grows"),
              "heavy_quantum": (lambda x: 2 / (x - 1), "2/(J - 1)", "it is infinite at a cost at which nothing new can stand in the record")}
    T.equal("J f(J)/2 at J = 1/1000 (must be near 1), f at J = 1000 (must be near 0): the law", (F(1), F(1, 500)), lambda: (J[0] * rivals["law"][0](J[0]) / 2, rivals["law"][0](J[2])), HAND)
    T.over("      one over the squared cost: J f(J)/2 at J = 1/1000 is far from 1", 100, lambda: abs(float(J[0] * rivals["faster_pole"][0](J[0]) / 2 - 1)))
    T.over("      an added constant: f at J = 1000 is far from 0", 0.9, lambda: abs(float(rivals["added_constant"][0](J[2]))))
    T.over("      a heavy quantum: f near J = 1", 1e5, lambda: abs(float(rivals["heavy_quantum"][0](1 + F(1, 10 ** 6)))))
    rivals = {k: {"weight": w, "fails": why} for k, (_, w, why) in rivals.items()}
    return out, {"what": "Three demands on the weight f(J) of one exchange: units and frames; infinite only where something new can stand in the record, and there the product of the two parts; zero as the cost "
                         "grows without limit. The law passes. Each rival fails one demand.", "rivals": rivals}


# ------------------------------------------------------------------------------------------------ 8. strengths and growth

@counted
def lepton(alpha, m, Q2):
    """textbook, one loop, spacelike: the fraction by which alpha, and so g^2, grows from zero momentum to Q2, from a lepton of mass m"""
    r = 4 * m * m / Q2
    b = math.sqrt(1 + r)                              # (b + 1)(b - 1) = r; the difference b - 1 itself would lose digits for a light lepton
    return alpha / (3 * math.pi) * (-5 / 3 + r + (1 - r / 2) * b * math.log((b + 1) ** 2 / r))


@counted
def lepton_by_integral(alpha, m, lo, hi):
    """growth from lo to hi: 2 alpha/pi x integral over x from 0 to 1 of x (1-x) ln[(m^2 + hi x (1-x)) / (m^2 + lo x (1-x))]"""
    f = lambda x: x * (1 - x) * math.log((m * m + hi * x * (1 - x)) / (m * m + lo * x * (1 - x)))
    gauss = ((0.1488743389816312, 0.2955242247147529), (0.4333953941292472, 0.2692667193099963), (0.6794095682990244, 0.2190863625159820),
             (0.8650633666889845, 0.1494513491505806), (0.9739065285171717, 0.0666713443086881))
    ends = [0.0] + [10.0 ** -k for k in range(12, 0, -1)] + [0.25, 0.5]
    cells = [(u + (v - u) * j / 4, u + (v - u) * (j + 1) / 4) for u, v in zip(ends, ends[1:]) for j in range(4)]
    return 2 * alpha / math.pi * 2 * math.fsum(w * (v - u) / 2 * (f((u + v) / 2 + (v - u) / 2 * x) + f((u + v) / 2 - (v - u) / 2 * x)) for u, v in cells for x, w in gauss)


def strengths(T):
    T.head("Strength of a charge, and a pair that comes and goes")
    inv = 137.035999177
    a = 1 / inv
    g2 = T.equal("g^2 for one unit of charge = alpha / (2 pi^3)", 1.17675409e-4, lambda: wl.strength_squared(a), HAND, 1e-8)
    g = T.equal("g for one unit of charge", 0.01084783, lambda: math.sqrt(wl.strength_squared(a)), HAND, 1e-6)
    T.equal("      against g = sqrt(2) e / (2 pi)^2, e^2 = 4 pi alpha", math.sqrt(2) * math.sqrt(4 * math.pi * a) / (2 * math.pi) ** 2, lambda: math.sqrt(wl.strength_squared(a)), HAND, 1e-14)
    one = T.equal("fraction by which g^2 grows per unit of ln(Q^2), from one account: (pi^2/3) g^2 = alpha / (6 pi)", a / (6 * math.pi), lambda: wl.growth_per_account(g2), BOOK, 1e-14)
    two = T.equal("an electron is two accounts: alpha / (3 pi)", a / (3 * math.pi), lambda: 2 * wl.growth_per_account(g2), BOOK, 1e-14)
    T.equal("      in numbers", 7.7427e-4, lambda: round(2 * wl.growth_per_account(wl.strength_squared(a)), 8), HAND, 1e-5)
    strength = {"alpha_inverse": leaf(inv, INPUT, source="CODATA 2022"), "alpha": leaf(a, CALC, note="from alpha_inverse"),
                "g_unit_charge": leaf(g, note="sqrt(2) e / (2 pi)^2 for charge one"), "g_squared": leaf(g2, note="alpha / (2 pi^3)")}

    # the closed book, act by act, against the closed form
    def record(q, end):
        """Q = q^2. end = 1: account 1 turns straight back in this frame and no energy passes; so does account 2. end = -1: account 1 ends in debt, a trade; the total rests in this frame"""
        l1, n1, l2, n2 = (0j, q + 0j), (q + 0j, 0j), (q + 0j, 0j), (0j, q + 0j)
        P = wl.plus(wl.tensor(n1, wl.mirror(n1, end)), wl.scaled(-1, wl.tensor(l1, wl.mirror(l1))))
        return [(l1, n1, wl.scaled(-1, P)), (l2, n2, P)]

    def by_acts(E, c, phi, q, end):
        m = wl.entry(E, math.acos(c), phi, 0.3)
        return sum(wl.closed_book_at(m, s, record(q, end)) for s in (1, -1)) / 2

    def closed(E, c, Q, end):
        return -2 * E * E * (1 + c * c) / (Q * Q * (Q * Q - 4 * E * E * c * c)) if end > 0 else 2 * E * E * (1 + c * c) / (Q * Q * (Q * Q - 4 * E * E))

    def compare(end):
        r = random.Random(f"{SEED} closed")
        worst = 0.0
        for _ in range(40):
            E, c, q = r.uniform(0.2, 3), r.uniform(-0.95, 0.95), r.uniform(0.8, 1.8)
            n = 48                                      # average over the turn about the axis
            mean = sum(by_acts(E, c, 2 * math.pi * k / n, q, end) for k in range(n)) / n
            want = closed(E, c, q * q, end)
            worst = max(worst, abs(mean - want) / abs(want))
        return worst
    T.under("a closed book beside a turn, by the acts, one half in credit and one half in debt, turned about the axis, against -2 e^2 (1 + c^2) / (Q^2 (Q^2 - 4 e^2 c^2))", 1e-9, lambda: compare(1), TWO)
    T.under("      the same beside a trade, against 2 e^2 (1 + c^2) / (Q^2 (Q^2 - 4 e^2))", 1e-9, lambda: compare(-1), TWO)

    values = {}
    for U, S in ((0.4, -0.04406034), (0.9, -1.50803972), (1.7, -8.45753011), (6, -17.23553330), (40, -29.75414485)):
        T.equal(f"share of the closed book S(U) at U = 2E/Q = {U}", S, lambda: round(wl.closed_book_share(U), 8), OTHER, 1e-8)
        values["U_" + str(U).replace(".", "_")] = {"U": U, "S": leaf(wl.closed_book_share(U), tol=1e-10)}

    def integral(U):
        """pi x integral over the energy of the direction integral, principal value; Q = 1, e from 0 to U/2"""
        def I(e):
            if e < 1e-4:
                return -(4 * math.pi * e * e) * (4 / 3)
            L = math.log(abs((2 * e + 1) / (2 * e - 1))) / (2 * e)
            return -4 * math.pi * e * e * (L * (1 + 1 / (4 * e * e)) - 1 / (2 * e * e))
        # the logarithm at e = 1/2 is integrable: substitute e = 1/2 +- x^3 on both sides
        f = lambda e: math.pi * e * I(e)

        def side(a, b, toward):
            """integral over [a, b], with a logarithm at the end `toward`; Gauss would do, here a fine midpoint rule in x"""
            n, L = 20000, b - a
            t = 0.0
            for k in range(n):
                x = (k + 0.5) / n
                y = L * x ** 3
                e = toward - y if toward == b else toward + y
                t += f(e) * 3 * L * x * x / n
            return t
        E = U / 2
        return side(0, E, E) if E <= 0.5 else side(0, 0.5, 0.5) + side(0.5, E, 0.5)
    T.equal("      S(U) by adding up energy after energy, over the closed form, at U = 0.4, 0.9, 1.7, 6", (1.0, 1.0, 1.0, 1.0),
            lambda: tuple(integral(U) / wl.closed_book_share(U) for U in (0.4, 0.9, 1.7, 6.0)), TWO, 2e-6)
    def integral_trade(U):
        """(pi^2/4) x 8/3 x integral over v from 0 to U of v^3 / (1 - v^2), principal value at v = 1: there the midpoints lie alike on both sides"""
        f = lambda v: v ** 3 / (1 - v * v)
        low = max(0.0, 2 - U)
        cells = [(0.0, U)] if U < 1 else [(0.0, low), (low, 2 - low), (2 - low, U)]
        n = 20000
        return 2 * math.pi ** 2 / 3 * math.fsum((b - x) / n * f(x + (b - x) * (k + 0.5) / n) for x, b in cells for k in range(n) if b > x)
    T.equal("      beside a trade: the energies added up, over -(pi^2/3) (U^2 + ln|U^2 - 1|), at U = 0.4, 0.9, 1.7, 6", (1.0, 1.0, 1.0, 1.0),
            lambda: tuple(integral_trade(U) / wl.closed_book_share_trade(U) for U in (0.4, 0.9, 1.7, 6.0)), TWO, 2e-6)
    # large energies: the logarithm is the same beside every exchange, the constant is not
    turn_rest = T.equal("what is left over beside a turn or a boost: S(U) + (pi^2/3) ln U^2 at U = 1000, against -5 pi^2/9", -5 * math.pi ** 2 / 9,
                        lambda: wl.closed_book_share(1000.0) + math.pi ** 2 / 3 * math.log(1000.0 ** 2), HAND, 2e-5)
    trade_rest = T.equal("what is left over beside a trade, without the term with U^2: at U = 1000, against 0", 0.0,
                         lambda: wl.closed_book_share_trade(1000.0) + math.pi ** 2 / 3 * (1000.0 ** 2 + math.log(1000.0 ** 2)), HAND, 2e-5)
    T.equal("      the difference of the two, in units of the growth (pi^2/3) per unit of ln Q^2", 5 / 3, lambda: (trade_rest - turn_rest) / (math.pi ** 2 / 3), HAND, 2e-5)
    apart = 5 * math.pi ** 2 / 9 * g2
    diff = {}
    for Q in (1.5, 2.0, 3.0):
        got = T.equal(f"share at Q = {Q} less share at Q = 1, E = 2000: (pi^2/3) ln Q^2", math.pi ** 2 / 3 * math.log(Q * Q),
                      lambda: wl.closed_book_share(4000 / Q) - wl.closed_book_share(4000.0), HAND, 1e-5)
        diff["Q_" + str(Q).replace(".", "_")] = leaf(math.pi ** 2 / 3 * math.log(Q * Q))

    # the measured growth
    src = "arXiv:hep-ex/0505072 (Eur. Phys. J. C 45, 1)"
    lo, hi = 1.81, 6.07
    masses = {"electron": 0.51099895069e-3, "muon": 0.1056583755, "tau": 1.77693}

    each = {}
    T.under("electron, muon and tau, 1.81 to 6.07 GeV^2: closed form against the integral it comes from, worst relative miss", 1e-12,
            lambda: max(abs(each.setdefault(k, lepton(a, m, hi) - lepton(a, m, lo)) / lepton_by_integral(a, m, lo, hi) - 1) for k, m in masses.items()), BOOK)
    T.equal("electron, muon and tau with their masses, 1.81 to 6.07 GeV^2, textbook formula, in units of 0.00001", 202.0,
            lambda: round(sum(lepton(a, m, hi) - lepton(a, m, lo) for m in masses.values()) * 1e5, 1), PRINT, 1e-3)
    massless = two * math.log(hi / lo)
    T.equal("one electron without mass over the same range", 9.369e-4, lambda: round(2 * wl.growth_per_account(g2) * math.log(hi / lo), 7), HAND, 1e-9)
    running = {
        "what": "A pair that comes and goes beside one exchange. The square g^2 of a strength, and so the textbook's alpha, grows with the momentum that passes. One account brings the fraction (pi^2/3) g^2 "
                "per unit of ln Q^2; an electron is two accounts, which makes alpha/(3 pi). Seven further inputs go into this result, S1 to S7 in the paper; they are listed under assumed.",
        "coefficient_per_account": leaf(one, note="alpha / (6 pi)"), "coefficient_electron": leaf(two, note="alpha / (3 pi)"),
        "coefficient_over_alpha": leaf(1 / (3 * math.pi), note="1 / (3 pi)"), "pi2_over_3": leaf(math.pi ** 2 / 3),
        "share": {"what": "share of the closed book per squared strength, for entries up to the energy E, U = 2E/Q",
                  "formula": "-(pi^2/4) [ (U^3/3 + U) ln|(U+1)/(U-1)| - (2/3) U^2 + (4/3) ln|U^2 - 1| ]", "values": values, "difference_at_large_energy": diff},
        "left_over": {"what": "With the energy cut alike in all directions the share tends to -(pi^2/3) ln U^2 and a constant. The constant beside a turn or a boost is not the one beside a trade, so S1 to S7 fix the "
                              "logarithm and not this constant: both cannot be put into one strength. In the textbook one function serves all three kinds and there is one constant. The gap is per account, "
                              "or per electron, for charge one.",
                      "turn_or_boost": leaf(-5 * math.pi ** 2 / 9, note="-5 pi^2 / 9, per squared strength; the sum itself is compared with it at U = 1000"),
                      "trade": leaf(round(trade_rest, 4), note="per squared strength, the closed form -(pi^2/3) (U^2 + ln|U^2 - 1|) without its term U^2, computed at U = 1000 and rounded to four digits; it goes to 0 as U grows"),
                      "gap_per_account": leaf(apart, note="5 alpha / (18 pi)"), "gap_per_electron": leaf(2 * apart, note="5 alpha / (9 pi)"),
                      "gap_over_growth": leaf(apart / one, note="5/3: the gap over the growth per unit of ln Q^2")},
        "measured": {"what": "The experiment reports by how much Delta alpha changes between the two momenta. To first order that is the fraction by which alpha, and so g^2, grows. The three errors are added in quadrature.",
                     "Q2_low": leaf(lo, INPUT, source=src), "Q2_high": leaf(hi, INPUT, source=src), "change": leaf(0.00440, INPUT, source=src),
                     "change_errors": {"statistics": leaf(0.00058, INPUT, source=src), "instrument": leaf(0.00043, INPUT, source=src), "theory": leaf(0.00030, INPUT, source=src)},
                     "change_error": leaf(math.sqrt(58 ** 2 + 43 ** 2 + 30 ** 2) * 1e-5, CALC, note="the three added in quadrature"),
                     "standard_model": leaf(0.00460, INPUT, source=src), "standard_model_error": leaf(0.00008, INPUT, source=src),
                     "strongly_interacting": leaf(0.00460 - sum(each.values()), CALC, note="the standard value less the leptons")},
        "leptons_with_mass": leaf(sum(each.values()), CALC, note="textbook formula with the known masses; the law has no mass and cannot say who takes part"),
        "leptons_each": {k: leaf(x, CALC) for k, x in each.items()}, "lepton_masses_GeV": {k: leaf(x, INPUT, source="Particle Data Group 2024") for k, x in masses.items()},
        "electron_without_mass": leaf(massless),
        "assumed": {"tag": ASSUMED, "list": [
            "S1: an account may be its own partner, at another place in its book; giving out and taking back is one exchange, counted once",
            "S2: a book may close on itself; one of its entries is any standing entry, counted evenly per unit, one half in credit and one half in debt; the others are middles; a closed book brings a minus sign",
            "S3: histories are added at equal totals first, and then over the totals that go round",
            "S4: where the other entry of a closed book could stand as well, a turn or a boost takes the principal value, and a trade reads the determinant from above",
            "S5: what an account gives out and takes back before it meets anybody, or after it has met everybody, belongs to its entry and is not added; nor is a closed book that touches nothing on record",
            "S6: large totals are cut in a way that singles out no frame; the energy of an entry in a closed book is read in the frame of the exchange beside it, in the same way for exchanges of every size; small crossings are cut off by a small squared energy",
            "S7: what is left over as a constant goes into the strengths, which are read at one total; for turns and boosts it is another constant than for trades; a term that would be a pole of second order at det P = 0 is left out"]}}
    T.equal("measured change, its error, distance from the standard value in errors", (0.0044, 0.00078, 0.3),
            lambda: (0.00440, round(running["measured"]["change_error"]["value"], 5), round(0.0002 / math.hypot(running["measured"]["change_error"]["value"], 0.00008), 1)), PRINT, 1e-9)

    # a pair becomes another pair
    hc2 = 0.3893793721e9
    E = 34.6

    def pairs():
        """average over the hands that come in, sum over those that go out; amplitude of one exchange with g^2 = 2 e^2 is 2 g^2 / |J|"""
        e2 = 4 * math.pi * a
        n, t = 2000, 0.0
        for k in range(n):
            c = -1 + (k + 0.5) * 2 / n
            th = math.acos(c)
            t += 2 * (wl.chance(wl.cost_at_angle("trade", th), 2 * e2) + wl.chance(wl.cost_at_angle("trade", math.pi - th), 2 * e2)) / 4 * 2 / n
        return t * 2 * math.pi / (64 * math.pi ** 2 * E * E) * hc2
    x = T.equal("electron and positron to a muon pair at 34.6 GeV, in picobarn: 4 pi alpha^2 / (3 s)", 72.5504, pairs, BOOK, 1e-5)
    pair = {"what": "Rate for an electron and a positron to become a muon pair by one trade, no masses, no Z boson: 4 pi alpha^2 / (3 s).",
            "energy_GeV": leaf(E, INPUT), "cross_section_pb": leaf(4 * math.pi * a * a / (3 * E * E) * hc2, tol=1e-9), "hbar_c_squared_GeV2_pb": leaf(hc2, INPUT, source="Particle Data Group 2024")}
    return strength, running, pair


# ------------------------------------------------------------------------------------------------ 9. how many histories, and what is only quoted

def stretch(T):
    T.head("How many histories a stretch of a book has")
    n = T.equal("1, 2, 3, 4, 5 meetings with nothing recorded in between: (2n - 2)! / (n - 1)!", [1, 2, 12, 120, 1680], lambda: [len(set(map(repr, wl.books(range(k))))) for k in range(1, 6)], HAND)
    return {"what": "Number of histories of one account with n meetings and no entry on record in between: every order of the meetings, and every way in which one middle at a time is passed, (2n - 2)! / (n - 1)!.",
            "histories": {f"n_{k}": leaf(x) for k, x in enumerate(n, 1)}}


def quoted(T):
    """results that are only quoted"""
    T.head("What laboratories printed")
    q = lambda source: lambda x, note=None: leaf(x, INPUT, source=source, note=note)
    away = T.equal("electron and positron to two quanta, measured rate over the textbook's 0.982 +- 0.010: distance from 1 in units of the error", 1.8, lambda: (1 - 0.982) / 0.010, PRINT, 1e-9)
    lep, jade, slac = q("arXiv:hep-ex/0612034, table 2.1"), q("JADE, Phys. Lett. B 108, 140 (1982)"), q("arXiv:hep-ex/0504049 (Phys. Rev. Lett. 95, 081601)")
    return {"what": "Results of laboratories that the paper quotes. Nothing is computed from them but the distance of the first one from 1 in units of its error.",
            "lep_two_quanta": {"what": "electron and positron to two quanta, four experiments: measured rate over the textbook's", "ratio": lep(0.982),
                               "error": lep(0.010, "statistics and instruments; the source gives about one percent more for the theory, which is not in it"),
                               "errors_from_one": leaf(away, note="(1 - ratio) / error")},
            "jade_asymmetry": {"what": "electron and positron to a muon pair, forward less backward, in percent, corrected for radiation", "percent": jade(-11.8), "error": jade(3.8), "energy_GeV": jade(33.5)},
            "left_right_electrons": {"what": "electrons of one hand less electrons of the other, scattered on electrons, in parts in a billion", "per_billion": slac(-131), "statistics": slac(14), "instrument": slac(10)}}


# ------------------------------------------------------------------------------------------------ 10. margins

def margins(T, F):
    """how far an input or a rule can move before a conclusion changes"""
    T.head("How much it would take")
    lab, run = F["asymmetry"]["laboratory"], F["running"]
    R, dR = lab["cost_ratio"]["two_instruments"]["value"], lab["cost_ratio"]["two_instruments_error"]["value"]
    p = T.equal("if the chance went as 1/|J|^p, the two instruments would give p, and its uncertainty", (1.91, 0.07),
                lambda: (round(math.log2(R), 2), round(dR / (R * math.log(2)), 2)), HAND, 1e-9)
    f = T.equal("one of the two polarizations would have to be wrong by this factor to give 1/3", 2.295, lambda: round(lab["size"]["value"] * 3, 3), HAND, 1e-9)
    q = T.equal("      and by this many percent to give 7/9", 1.67, lambda: round((lab["by_light"]["value"] / lab["by_electrons"]["value"] - 1) * 100, 2), HAND, 1e-9)
    m = run["measured"]
    lep, had, got = run["leptons_with_mass"]["value"], m["strongly_interacting"]["value"], m["change"]["value"]
    err = math.hypot(m["change_error"]["value"], m["standard_model_error"]["value"])
    away = lambda x: abs(x - got) / err
    a, b, c = T.equal("growth of g^2, distance from the measured change in errors: as computed; lepton share twice as large; lepton share with the other sign", (0.3, 2.8, 4.9),
                      lambda: tuple(round(away(x), 1) for x in (lep + had, 2 * lep + had, had - lep)), HAND, 1e-9)
    return {"what": "How far an input or a rule can move before a conclusion changes.",
            "power_of_the_cost": leaf(math.log2(R), note="chance ~ 1/|J|^p, from the two instruments; the law has p = 2"), "power_of_the_cost_error": leaf(dR / (R * math.log(2))),
            "factor_to_reach_one_third": leaf(lab["size"]["value"] * 3), "percent_to_reach_seven_ninths": leaf((lab["by_light"]["value"] / lab["by_electrons"]["value"] - 1) * 100),
            "growth_as_computed_errors": leaf(away(lep + had)), "growth_share_doubled_errors": leaf(away(2 * lep + had), note="a book counted fully in credit and fully in debt"),
            "growth_share_reversed_errors": leaf(away(had - lep), note="no minus sign for a closed book")}


# ------------------------------------------------------------------------------------------------ 11. a front factor that sees more

def cost_in_front(T, F):
    """The cost is the same in every frame and in all own units. So frames and units alone would let a front factor <u, v><v, u> phi(J) in, with any function phi.
    What keeps it out is the premise that the front factor sees the two starting entries and nothing else."""
    T.head("A front factor that may see the cost")
    phi = lambda J: 1 + J / 3
    chance = lambda J: wl.chance(J) * phi(J) ** 2
    ratio = T.equal("with phi(J) = 1 + J/3 in front: chance at cost 1 over chance at cost 2 (the law: 4)", Fr(64, 25), lambda: chance(Fr(1)) / chance(Fr(2)), WRONG)
    R = T.equal("      two polarized electrons at a right angle, costs -1 and 2: the same ratio (the law: 4)", Fr(16, 25), lambda: chance(Fr(-1)) / chance(Fr(2)), WRONG)
    A = T.equal("      and so the asymmetry (1 - 2R)/(1 + 2R) (the law: -7/9)", Fr(-7, 57), lambda: (1 - 2 * R) / (1 + 2 * R), WRONG)
    lab = F["asymmetry"]["laboratory"]["cost_ratio"]
    far = T.over("      distance of that ratio from what two instruments on one beam give, in units of their error", 10,
                 lambda: (lab["two_instruments"]["value"] - float(R)) / lab["two_instruments_error"]["value"])
    return {"cost_factor": {"what": "A rival with phi(J) = 1 + J/3 behind the two areas in front of an exchange. It passes frames and units, because the cost has no unit and is the same in every frame. It is kept out by the "
                                    "premise that the front factor sees the two starting entries and nothing else. The premise can be tested: the two instruments on one beam do not allow this rival.",
                            "phi": words("1 + J/3", INPUT), "ratio": leaf(ratio, note="chance at cost 1 over chance at cost 2"), "laboratory_ratio": leaf(R, note="chance at cost -1 over chance at cost 2, as at a right angle"),
                            "asymmetry_90": leaf(A), "errors_from_laboratory": leaf(far)}}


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
    if "limit" in d:
        return f"< {d['limit']:g}"
    if d.get("note") == "limit set before the run":
        return f"< {d['value']:g}"
    v = d["value"]
    if isinstance(v, list):
        if v[1] != 0:
            return "complex"
        v = v[0]
    return str(d["exact"]) if "exact" in d else (str(v) if d["tag"] == INPUT else f"{v:.5g}")


def write_keys(path, F):
    with open(path, "w", encoding="utf-8") as f:
        f.write("Keys for the paper: \\val{key}{printed text}. One line for each number in fixtures.json that has a name.\n"
                "Printed text: an integer, a decimal (compared at the printed rounding), a/b or \\frac{a}{b}, 7.7427\\times10^{-4}, or an inequality <10^{-9}.\n"
                "Third column: one way to print it.\n\n")
        for k, d in keys_of({k: v for k, v in F.items() if k != "meta"}):
            f.write(f"{k:62s} {d['tag']:14s} {how_to_print(d)}{'   (' + d['note'] + ')' if d.get('note') and 'print the bound' not in d['note'] else ''}\n")


META = {
    "title": "Numbers of the Web Law",
    "engine": "weblaw_engine.py " + wl.__version__,
    "leaf": "A leaf is an object with 'value'. 'exact' is the same number as a fraction, when it is one. 'tol' is the tolerance, relative to the value: |yours - value| <= tol x |value|, and tol itself where the value is 0. "
            "A leaf without 'tol' is a bound, or a miss that depends on the rounding of the machine; a miss has a 'limit', which was set before the run and which it must not exceed. Numbers inside a table take the 'tag' and the 'tol' of the table; there |yours - value| <= tol x max(1, |value|).",
    "text": "A leaf with 'text' instead of 'value' is a formula, for example a range.",
    "complex": "[real part, imaginary part]. Exact complex numbers are two fractions as text.",
    "matrix": "list of rows",
    "tags": {CALC: "computed by the programs beside this file", INPUT: "taken from the source named, or a fixed setting",
             EST: "an estimate with an error that is not computed", ASSUMED: "put in, not derived"},
    "words": {"entry": "a pair of complex numbers", "other side": "a second pair that belongs to the entry", "area": "<u, v> = u0 v1 - u1 v0",
              "credit": "other side = + complex conjugate, written forward in time", "debt": "other side = - complex conjugate, written backward in time",
              "turn": "-2 < J < 0, price 0", "boost": "J >= 0, price J = cosh r - 1, deflection 2 arctan(sinh(r/2))", "trade": "J <= -2, price -J - 2"},
    "factors_i": "Weights are given without the factors i. Every exchange, every quantum and every passing posting brings one i, so all histories of one web have the same power of i.",
}


def build(folder=None):
    """every test and every number. Without a folder nothing is written"""
    if folder:
        os.makedirs(folder, exist_ok=True)
    T = Log(os.path.join(folder, "TESTS.txt") if folder else io.StringIO())
    T.write("Tests of the Web Law calculator")
    T.write("For every test the line EXPECTED is written to this file first. After that the programs are called, and then the line GOT is written.")
    T.write("Where the line GOT ends in '(arithmetic)' no program is called: it only puts together inputs and numbers that were computed for lines above.")
    T.write("The words in brackets say where the expected value comes from:")
    for k, v in ((HAND, "worked out on paper from the formulas"), (BOOK, "standard massless quantum electrodynamics, by a route that does not use the law"),
                 (PRINT, "printed in a paper, or worked out from numbers printed there"), (TWO, "worked out in this run by a second route"),
                 (OTHER, "found before by a separate program that is not part of this package; the number stands in build_fixtures.py"),
                 (WRONG, "a wrong rule, put in on purpose; it has to miss")):
        T.write(f"  {k:13s} {v}")
    F = {"meta": META}
    F["exchange"] = one_exchange(T)
    F["asymmetry"] = two_electrons(T)
    F["break_it"] = break_it(T)
    F["small_loop"], F["lit_loop"] = worked_loops(T)
    F["light"] = light(T)
    F["webs"] = random_webs(T)
    F["count"], F["second_road"] = counts(T)
    F["strength"], F["running"], F["pair_rate"] = strengths(T)
    F["margins"] = margins(T, F)
    F["stretch"], F["measured"], F["rivals"] = stretch(T), quoted(T), cost_in_front(T, F)
    every = T.passed + len(T.failed)
    T.write(f"\n{every} tests, {T.passed} passed, {len(T.failed)} failed" + (": " + ", ".join(T.failed) if T.failed else ""))
    T.write(f"{every - T.before} of them call the programs after the line EXPECTED, {T.before} are arithmetic with numbers from above")
    F["meta"]["tests"] = {"passed": T.passed, "failed": len(T.failed), "call_programs_after_expected": every - T.before, "arithmetic": T.before}
    if folder:
        T.file.close()
        with open(os.path.join(folder, "fixtures.json"), "w", encoding="utf-8") as f:
            json.dump(F, f, indent=1, ensure_ascii=False)
            f.write("\n")
        write_keys(os.path.join(folder, "PAPER_KEYS.txt"), F)
    return T, F


def compare(path):
    """computes everything in memory and compares it with the numbers in a file. Writes nothing"""
    from reproduce import count_tags, differences
    with open(path, encoding="utf-8") as f:
        old = json.load(f)
    log, new = build()
    new = json.loads(json.dumps(new))                                # as it would stand in a file
    bad = differences(new, old)
    for x in bad[:40]:
        print(x)
    print(f"{log.passed} tests passed, {len(log.failed)} failed; {sum(count_tags(new).values())} numbers, {len(bad)} differences from the published ones", *log.failed)
    return 1 if log.failed or bad else 0


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    if sys.argv[1:2] == ["--compare"] and len(sys.argv) == 3:
        sys.exit(compare(sys.argv[2]))
    log, _ = build(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    print(f"{log.passed} tests passed, {len(log.failed)} failed", *log.failed)
    sys.exit(1 if log.failed else 0)
