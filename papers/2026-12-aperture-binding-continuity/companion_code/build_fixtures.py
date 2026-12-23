"""Runs every test of the engine and writes three files:

  TESTS.txt       one entry per test. The line EXPECTED is on disk before the test is run.
  fixtures.json   the numbers for the paper, each with a tag that says where it comes from.
  PAPER_KEYS.txt  the name of every number, and one way to print it.

    python3 build_fixtures.py [folder for the three files]

Needs mpmath (see requirements.txt). Where a test goes through many cases, a fixed rule makes them, and nothing depends on the machine.
"""
from __future__ import annotations

import json
import os
import sys
from fractions import Fraction as Fr
from math import isqrt

from mpmath import mp, mpc, mpf

import aperture_binding_engine as ab

CALC, INPUT, POST, EST, ASSUMED = "[Calculated]", "[Model input / derived bound]", "[Postulate]", "[Estimated]", "[Assumed]"
HAND, BOOK, TWO, WRONG, OTHER, EXACT = "by hand", "textbook", "two routes", "must fail", "other program", "exact rational reference"
KS = (3, 257, 2049)
LIMIT = 1e-13          # what the paper promises for every comparison of a formula with a joint state
DEEP = 1e-40           # what these programs ask of themselves, with 50 digits


# ------------------------------------------------------------------------------------------------ the log

def show(x):
    if isinstance(x, bool):
        return "yes" if x else "no"
    if x is None:
        return "none"
    if isinstance(x, (int, Fr, str)):
        return str(x)
    if isinstance(x, (set, frozenset)):
        return "{" + " ".join(show(y) for y in sorted(x)) + "}"
    if isinstance(x, (tuple, list)):
        return "(" + ", ".join(show(y) for y in x) + ")"
    return mp.nstr(ab.high(x), 15)


def distance(a, b):
    if isinstance(a, (tuple, list)):
        return max((distance(x, y) for x, y in zip(a, b)), default=mpf(0)) if len(a) == len(b) else mpf("inf")
    if isinstance(a, str) or isinstance(b, str):
        return mpf(0) if a == b else mpf("inf")
    return abs(ab.high(a) - ab.high(b))


class Log:
    def __init__(self, path):
        self.file = open(path, "w", encoding="utf-8")
        self.passed, self.failed, self.section, self.number = 0, [], 0, 0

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
        """tol = 0: exactly equal. Otherwise the distance is at most tol, for several numbers the largest distance."""
        self._open(what, show(expected) + (f"   within {tol:g}" if tol else "   exactly"), source)
        got = compute()
        if tol:
            ok = distance(got, expected) <= tol
        else:
            ok = got == expected or (isinstance(got, (tuple, list)) and list(got) == list(expected))
        self._shut(show(got), bool(ok))
        return got

    def under(self, what, limit, compute, source=TWO):
        """a miss that must stay at or under a limit"""
        self._open(what, f"a miss of at most {limit:g}", source)
        got = compute()
        self._shut(mp.nstr(ab.high(got), 2), got <= limit)
        return got

    def over(self, what, limit, compute, source=WRONG):
        """a wrong rule, or a rule outside its conditions, must miss by at least this much"""
        self._open(what, f"a miss of at least {limit:g}", source)
        got = compute()
        self._shut(mp.nstr(ab.high(got), 6), got >= limit)
        return got


# ------------------------------------------------------------------------------------------------ leaves of the fixtures

def num(x):
    """plain JSON number. What is left of a zero after rounding with 50 digits is written as zero."""
    if x is None or isinstance(x, (bool, int)):
        return x
    x = float(x)
    return 0.0 if abs(x) < 1e-30 else x


def leaf(x, tag=CALC, tol=1e-12, note=None):
    d = {"value": num(x)}
    if ab.is_exact(x):
        d["exact"] = str(x)
    d["tag"] = tag
    if tol is not None:
        d["tol"] = tol
    if note:
        d["note"] = note
    return d


def words(t, tag=CALC, note=None):
    """a leaf that is printed as a formula or as a word"""
    return dict({"text": t, "tag": tag}, **({"note": note} if note else {}))


def miss(x, limit=LIMIT):
    """a miss at the level of rounding, with its limit. Print the limit."""
    return {"worst_miss": {"value": num(x), "tag": CALC, "note": "print the bound"}, "bound": {"value": limit, "tag": INPUT, "note": "a limit that stands in the program"}}


def table(what, columns, rows, tag=CALC, tol=1e-12, column_tags=None, exact_rows=None):
    d = {"what": what, "tag": tag, "tol": tol, "columns": columns, "rows": [[x if isinstance(x, (str, list)) else num(x) for x in r] for r in rows]}
    if column_tags is not None:
        d["column_tags"] = list(column_tags)
    if exact_rows is not None:
        d["exact_rows"] = exact_rows
    return d


def name_of(x):
    return str(x).replace("/", "_")


ROOT_HALF = mp.sqrt(mpf(1) / 2)
SIN2 = mp.sin(mp.pi / 5) ** 2          # the angle of the worked history is 36 degrees


# ================================================================================================ Part 1. The aperture

def double_entry(T):
    T.head("Double entry: share of the aperture + share of the outside = 1")
    dice = ab.Dice(20261)
    sizes = [(2, 2, 2), (2, 3, 4), (3, 2, 3), (3, 4, 2), (4, 3, 3), (2, 5, 2)]

    def worst():
        out = mpf(0)
        for s in sizes * 2:
            state = ab.world(dice, *s)
            out = max(out, abs(ab.share(state, [0], [1]) + ab.share(state, [0], [2]) - 1))
        return out
    got = T.under("12 joint states of three parts with 2 to 5 states each: the two shares add to one", DEEP, worst, BOOK)
    leaves = T.over("a part of the outside is left out of the count: the sum falls short of one", 0.05,
                    lambda: min(1 - ab.share(s, [0], [1]) - ab.share(s, [0], [2]) for s in (ab.world(dice, 2, 2, 2, 2) for _ in range(6))))

    def stands_still():
        try:
            ab.share({(0, 0, 0): mpf(1)}, [0], [1])
        except ValueError:
            return "no share"
        return "a number"
    T.equal("a thing that stands in one way only has nothing to share", "no share", stands_still)

    # Full-space vs support purification counterexample in qubit-register dimensions (dim R, dim A, dim O) = (4, 16, 8)
    psi_15 = {(i, 5 * i + j, j): 1 / mp.sqrt(15) for i in range(3) for j in range(5)}
    def check_rank15():
        sA = ab.share(psi_15, [0], [1])
        sO = ab.share(psi_15, [0], [2])
        ranks = tuple(sum(1 for e in ab.weights_of(psi_15, [p]) if e > ab.TINY) for p in (0, 1, 2))
        no_ambient_factor = not any(16 % a == 0 and a >= 3 and (16 // a) >= 5 for a in range(1, 17))
        return abs(sA - 1) <= DEEP and abs(sO) <= DEEP and ranks == (3, 15, 5) and no_ambient_factor
    T.equal("rank-15 purification in (dim R, dim A, dim O) = (4, 16, 8): share(A) = 1, share(O) = 0, ranks (3, 15, 5), no ambient factorization a*b = 16 with a >= 3, b >= 5",
            True, check_rank15, HAND)
    return {"formula": words("share(A) = [S(R) + S(A) - S(RA)]/(2 S(R)),  share(A) + share(O) = 1"),
            "scope": words("one joint state of the thing R, the aperture A and everything outside O; S(R) is not zero"),
            "cases": leaf(12, INPUT), "sum": leaf(Fr(1)), "agrees": miss(got), "left_out": leaf(leaves, note="how far the sum falls short, at least, when a part of the outside is not counted"),
            "purification_rank15": {"dims": words("4, 16, 8", INPUT), "rank_R": leaf(3), "rank_A": leaf(15), "rank_O": leaf(5), "share_A": leaf(Fr(1)), "share_O": leaf(Fr(0))}}


def even(T):
    T.head("Two even sides: 1 - H((1 + V)/2)/2 and 2 sqrt(1 + V^2)")
    lg = lambda x: mp.log(x, 2)
    known = {  # V: (share, best score), the entropies written out in logarithms
        "0": (Fr(0), mpf(1) / 2, mpf(2)),
        "3_5": (Fr(3, 5), 1 - (lg(5) - mpf(8) / 5) / 2, 2 * mp.sqrt(mpf(34)) / 5),
        "4_5": (Fr(4, 5), 1 - (lg(10) - mpf(9) / 5 * lg(3)) / 2, 2 * mp.sqrt(mpf(41)) / 5),
        "9_10": (Fr(9, 10), 1 - (lg(20) - mpf(19) / 20 * lg(19)) / 2, mp.sqrt(mpf(181)) / 5),
        "1": (Fr(1), mpf(1), 2 * mp.sqrt(2)),
    }
    points = {}
    for name, (V, s, B) in known.items():
        T.equal(f"V = {V}: share and best score", (s, B), lambda: (ab.share_even(V), ab.signature(V)), HAND, DEEP)
        T.equal("      the same from the joint state of thing, aperture and outside", (s, B), lambda: (ab.share(ab.relation(V), [0], [1]), ab.signature_of_pair(ab.relation(V))), TWO, 1e-24)
        points["V_" + name] = {"V": leaf(V, INPUT), "share": leaf(s if V not in (0, 1) else Fr(1 + int(V), 2)), "outside": leaf(1 - s if V not in (0, 1) else Fr(1 - int(V), 2)), "signature": leaf(B if V != 0 else 2)}
    V = ROOT_HALF
    T.equal("V = 1/sqrt 2: share and best score", (mpf("0.699561981653572"), mp.sqrt(6)), lambda: (ab.share_even(V), ab.signature(V)), OTHER, 1e-14)
    points["V_root_half"] = {"V": leaf(V, INPUT), "share": leaf(ab.share_even(V)), "outside": leaf(1 - ab.share_even(V)), "signature": leaf(ab.signature(V))}

    grid = [Fr(n, 20) for n in range(21)]
    rows, a, b = [], mpf(0), mpf(0)
    for V in grid:
        state = ab.relation(V)
        s, B = ab.share(state, [0], [1]), ab.signature_of_pair(state)
        rows.append([V, ab.share_even(V), 1 - ab.share_even(V), ab.signature(V), s, B])
        a, b = max(a, abs(s - ab.share_even(V))), max(b, abs(B - ab.signature(V)))
    T.under("21 values of V: the formula for the share against the joint state", DEEP, lambda: a)
    T.under("      the formula for the best score against the nine correlations", 1e-24, lambda: b, BOOK)

    rows2, w = [], mpf(0)
    for V in (Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1)):
        v, half = ab.high(V), ROOT_HALF                      # the outside has the other end of the thing, the aperture only a trace
        state = {x: q for x, q in {(0, 0, 0): half, (1, 0, 1): half * v, (1, 1, 1): half * mp.sqrt(1 - v * v)}.items() if q != 0}
        s = ab.share(state, [0], [1])
        rows2.append([V, ab.share_without_an_end(V), s])
        w = max(w, abs(s - ab.share_without_an_end(V)))
    T.under("5 apertures that hold a trace of the thing and none of its accounts: H((1 + V)/2)/2 against the joint state", DEEP, lambda: w)
    T.over("the first formula applied to such an aperture that has no trace at all, V = 1", 0.99, lambda: abs(ab.share_even(1) - ab.share_without_an_end(1)))
    mixed_pair = {(a, b, a, b): mpf(1) / 2 for a in (0, 1) for b in (0, 1)}
    T.equal("purified maximally mixed pair I/4: optimal CHSH score attains the constant-reading floor 2", mpf(2), lambda: ab.signature_of_pair(mixed_pair), HAND, DEEP)
    return {"formula": words("share = 1 - H((1 + V)/2)/2"), "outside_formula": words("H((1 + V)/2)/2"), "signature_formula": words("2 sqrt(1 + V^2)"),
            "scope": words("two sides of equal weight; contact with the outside leaves marks only; the aperture has an account of the thing"),
            "points": points, "grid": table("shares and best score on a grid of V, by formula and from the joint state", ["V", "share", "outside", "signature", "share_from_state", "signature_from_state"], rows, column_tags=[INPUT, CALC, CALC, CALC, CALC, CALC]),
            "agrees": miss(max(a, b)),
            "without_an_end": {"formula": words("share = H((1 + V)/2)/2"), "scope": words("the aperture has traces of the thing and none of its accounts; V is the likeness of what it has on the two sides"),
                               "most": leaf(Fr(1, 2)), "grid": table("an aperture without an account of the thing", ["V", "share", "share_from_state"], rows2, column_tags=[INPUT, CALC, CALC]), "agrees": miss(w)}}


def uneven(T):
    T.head("Uneven sides: 1 - H(L)/(2 H(p))")
    out = {}
    for p, V, known in ((Fr(9, 10), Fr(9, 10), "0.8650319518075293"), (Fr(1, 2), Fr(9, 10), "0.8568015214420218")):
        T.equal(f"p = {p}, V = {V}", mpf(known), lambda: ab.share_uneven(p, V), OTHER, 1e-15)
    T.equal("p = 9/10, V = 9/10: L = (1 + sqrt(1 - 4 x 9/100 x 19/100))/2", (1 + mp.sqrt(mpf(9316)) / 100) / 2, lambda: ab.larger_weight(Fr(9, 10), Fr(9, 10)), HAND, DEEP)
    grid, worst = [], mpf(0)
    for p in (Fr(1, 2), Fr(3, 5), Fr(7, 10), Fr(4, 5), Fr(9, 10), Fr(19, 20), Fr(99, 100)):
        for V in (Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(9, 10), Fr(1)):
            s = ab.share(ab.relation(V, p), [0], [1])
            f = ab.share_uneven(p, V)
            worst = max(worst, abs(s - f))
            grid.append([p, V, ab.larger_weight(p, V), f, s, ab.share_even(V)])
            out[f"p_{name_of(p)}_V_{name_of(V)}"] = {"p": leaf(p, INPUT), "V": leaf(V, INPUT), "larger_weight": leaf(ab.larger_weight(p, V)), "size_of_thing_bits": leaf(ab.coin(p)), "share": leaf(f), "outside": leaf(1 - f), "even_formula": leaf(ab.share_even(V))}
    T.under("42 pairs (p, V): the formula against the joint state", DEEP, lambda: worst)
    T.under("p = 1/2 gives the formula for even sides back, 21 values of V", DEEP, lambda: max(abs(ab.share_uneven(Fr(1, 2), Fr(n, 20)) - ab.share_even(Fr(n, 20))) for n in range(21)))
    even_misses = T.over("the formula for even sides at p = 9/10, V = 9/10", 0.008, lambda: abs(ab.share_uneven(Fr(9, 10), Fr(9, 10)) - ab.share_even(Fr(9, 10))))
    # Extreme-imbalance numerical stability tests (rationalized smaller eigenvalue + log1p binary entropy)
    u51 = T.equal("extreme imbalance p = 1e-51, V = 1/2: stable rationalized share_uneven matches 140-digit reference",
                  mpf("0.624089089746441511006029"), lambda: ab.share_uneven(mpf("1e-51"), Fr(1, 2)), OTHER, 1e-22)
    u52 = T.equal("extreme imbalance p = 1e-52, V = 1/2: no zero division and matches 140-digit reference",
                  mpf("0.624106462160098623779599"), lambda: ab.share_uneven(mpf("1e-52"), Fr(1, 2)), OTHER, 1e-22)
    u60 = T.equal("extreme imbalance exact p = 1 - 10^-60, V = 1/2: exact complement avoids cancellation",
                  mpf("0.624224744383470182015839"), lambda: ab.share_uneven(Fr(10 ** 60 - 1, 10 ** 60), Fr(1, 2)), OTHER, 1e-22)
    T.under("direct share(relation(1/2, p), [0], [1]) at p = 1e-40 and 1e-41 agrees with stable formula via SVD Schmidt weights",
            DEEP, lambda: max(abs(ab.share(ab.relation(Fr(1, 2), mpf(ps)), [0], [1]) - ab.share_uneven(mpf(ps), Fr(1, 2))) for ps in ("1e-40", "1e-41")), TWO)
    return {"formula": words("share = 1 - H(L)/(2 H(p))"), "larger_weight": words("L = [1 + sqrt(1 - 4 p (1 - p)(1 - V^2))]/2"),
            "scope": words("0 < p < 1; the aperture is in two orthogonal states on the two sides; contact with the outside leaves marks only"),
            "points": out, "grid": table("uneven sides, by formula and from the joint state", ["p", "V", "larger_weight", "share", "share_from_state", "even_formula"], grid, column_tags=[INPUT, INPUT, CALC, CALC, CALC, CALC]),
            "agrees": miss(worst), "even_formula_misses_by": leaf(even_misses, note="at p = 9/10, V = 9/10"),
            "extreme_imbalance": {"p_1e_51_V_1_2": leaf(u51), "p_1e_52_V_1_2": leaf(u52), "p_1_minus_1e_60_V_1_2": leaf(u60)}}


def two_state_ends(state):
    """The far side as one place with two states (which of its accounts is full) and the aperture as another. The aperture's accounts
    could stand in many ways, but in the states used here they stand in combinations of two; these two become the places 0 and 1."""
    columns = {}
    for x, a in state.items():
        columns.setdefault((x[1], x[6:]), {})[x[2:6]] = a
    basis, out = [], {}
    for v in columns.values():
        left = dict(v)
        for w in basis:
            c = mp.fsum(mp.conj(w[k]) * left.get(k, 0) for k in w)
            left = {k: left.get(k, 0) - c * w.get(k, 0) for k in set(left) | set(w)}
        size = mp.sqrt(mp.fsum(abs(a) ** 2 for a in left.values()))
        if size > mpf(10) ** -20:
            basis.append({k: a / size for k, a in left.items()})
    if len(basis) != 2:
        raise ValueError(f"the aperture stands in combinations of {len(basis)} states, not of two")
    for (far, outside), v in columns.items():
        for n, w in enumerate(basis):
            out[(far, n) + outside] = mp.fsum(mp.conj(w[k]) * v.get(k, 0) for k in w)
    return out


STORY = [  # what each of the ten exchanges does
    ("inside the far side", "your unit spreads evenly over your two accounts"), ("inside the aperture", "my unit spreads evenly over my first two accounts"),
    ("far side and aperture", "my first two accounts take a full trace of your first account, step 1 of 3"), ("far side and aperture", "step 2 of 3"), ("far side and aperture", "step 3 of 3"),
    ("far side and outsider", "the outsider takes a trace of your first account, step 1 of 3"), ("far side and outsider", "step 2 of 3"), ("far side and outsider", "step 3 of 3"),
    ("outsider and aperture", "the outsider's first account turns by the angle t with an empty account of mine"), ("outsider and aperture", "its second account turns by the same angle with my other empty account")]


def history(T):
    T.head("One history of ten exchanges")
    V, s2 = ROOT_HALF, SIN2
    h = ab.ten_exchanges(V, s2)
    T.equal("the number of exchanges", 10, lambda: len(h))
    T.equal("sin^2 of 36 degrees", (5 - mp.sqrt(5)) / 8, lambda: s2, BOOK, DEEP)
    states = [ab.run(h[:n]) for n in range(11)]
    T.under("the joint state is of size one after every exchange", DEEP, lambda: max(abs(mp.fsum(abs(a) ** 2 for a in s.values()) - 1) for s in states), HAND)
    known = {5: (mpf(1), 2 * mp.sqrt(2)), 8: (mpf("0.699561981653572"), mp.sqrt(6)), 10: (mpf("0.803360764114097"), mpf("2.58040938834942"))}
    at = {"after_0": {"signature": leaf(ab.signature_of(states[0]))}}
    for n, (s, B) in known.items():
        T.equal(f"after {n} exchanges: share of the aperture and best score", (s, B), lambda: (ab.share(states[n], ab.FAR, ab.APERTURE), ab.signature_of(states[n])), OTHER, 2e-14)
        share, B = ab.share(states[n], ab.FAR, ab.APERTURE), ab.signature_of(states[n])
        at[f"after_{n}"] = {"share": leaf(share if n != 5 else Fr(1)), "outside": leaf(ab.share(states[n], ab.FAR, ab.OUTSIDER) if n != 5 else Fr(0)), "signature": leaf(B)}
    T.under("after ten: cos^2 t [1 - H((1 + V)/2)/2] + sin^2 t", DEEP, lambda: abs(ab.share_turned(V, s2) - ab.share(states[10], ab.FAR, ab.APERTURE)))
    T.under("           cos^2 t 2 sqrt(1 + V^2) + sin^2 t 2 sqrt 2", DEEP, lambda: abs(ab.signature_turned(V, s2) - ab.signature_of(states[10])))
    rows = []
    for n, state in enumerate(states):
        size, bits = ab.entropy_of(state, ab.FAR), ab.shared_bits(state, ab.FAR, ab.APERTURE)
        known_share = size > ab.TINY
        rows.append([n, "the start" if n == 0 else STORY[n - 1][0], size, bits, bits / (2 * size) if known_share else None,
                     ab.share(state, ab.FAR, ab.OUTSIDER) if known_share else None, ab.signature_of(state)])

    def blocks():
        """the aperture can look whether the outsider's unit is with it without disturbing anything. Each answer is a pair of two-state
        ends, whose best score is known from the nine correlations. The two scores, weighed by the chances, are the most there is."""
        total, chances = mpf(0), []
        for found in (0, 1):
            part = {x: a for x, a in states[10].items() if x[4] + x[5] == found}
            chance = mp.fsum(abs(a) ** 2 for a in part.values())
            chances.append(chance)
            total += chance * ab.signature_of_pair(two_state_ends({x: a / mp.sqrt(chance) for x, a in part.items()}))
        return total, chances[1]
    got = T.equal("no reading does better: the best score of each of the two cases (the outsider's unit is with the aperture or not), weighed by their chances",
                  (ab.signature_of(states[10]), s2), blocks, BOOK, 1e-22)
    return dict({"what": "Three units on eight accounts: two of the far side, four of the aperture, two of an outsider. The thing is the far side.",
                 "V": leaf(V, INPUT), "sin2_t": leaf(s2, INPUT, note="sin^2 of 36 degrees"), "cos2_t": leaf(1 - s2), "t_degrees": leaf(36, INPUT), "t": leaf(mp.pi / 5, INPUT),
                 "exchanges": leaf(10, INPUT), "accounts": leaf(8, INPUT), "agrees": miss(max(abs(ab.share_turned(V, s2) - ab.share(states[10], ab.FAR, ab.APERTURE)), abs(ab.signature_turned(V, s2) - ab.signature_of(states[10])))),
                 "best_score_bound": leaf(got[0]),
                 "steps": table("after n exchanges. size: the entropy of the thing in bits. shared: S(R) + S(A) - S(RA). While the thing stands in one way only there is no share. score: at the two questions 'which of my two accounts is full, before and after an even turn'; it is the best of all questions after 5, 8 and 10",
                                ["after", "parts_joined", "size_bits", "shared_bits", "share", "outside", "score"], rows, column_tags=[INPUT, None, CALC, CALC, CALC, CALC, CALC]),
                 "list": table("the exchanges (a, b, c, s): a unit at a goes to c a + s b, a unit at b to -s a + c b. Accounts 0 1 far side, 2 3 4 5 aperture, 6 7 outsider. At the start 0, 2 and 6 are full.",
                               ["n", "a", "b", "c", "s", "what"], [[n + 1, a, b, c, s, STORY[n][1]] for n, (a, b, c, s) in enumerate(h)], INPUT, column_tags=[INPUT, INPUT, INPUT, INPUT, INPUT, None])}, **at)


def dial(T):
    T.head("The dial: cos^2 t x (before) + sin^2 t x (with the outsider counted in)")
    rows, a, b, c = [], mpf(0), mpf(0), mpf(0)
    for V in (Fr(0), Fr(1, 4), Fr(1, 2), ROOT_HALF, Fr(9, 10), Fr(1)):
        for n in range(11):
            s2 = Fr(n, 10)
            state = ab.run(ab.ten_exchanges(V, s2))
            s, B, found = ab.share(state, ab.FAR, ab.APERTURE), ab.signature_of(state), ab.found_with_the_aperture(state)
            rows.append([V, s2, ab.share_turned(V, s2), s, ab.signature_turned(V, s2), B, found])
            a, b, c = max(a, abs(s - ab.share_turned(V, s2))), max(b, abs(B - ab.signature_turned(V, s2))), max(c, abs(found - ab.high(s2)))
    T.under("66 pairs (V, sin^2 t), ten exchanges each: share by formula against the joint state", DEEP, lambda: a)
    T.under("      best score by formula against the joint state", DEEP, lambda: b)
    T.under("      the aperture finds the outsider's unit with the chance sin^2 t", DEEP, lambda: c, HAND)
    T.over("the two receiving accounts turn by different angles (sin^2 = 1/10 and 9/10): the formula with either angle", 0.02, lambda: dial_with_two_angles())

    # Sufficiency check: full receivers |11> yield the exact same affine share law
    def full_receivers():
        worst = mpf(0)
        begin_full = {(1, 0, 1, 0, 1, 1, 1, 0): mpf(1)}
        for V in (Fr(0), ROOT_HALF, Fr(9, 10)):
            for s2 in (Fr(0), Fr(3, 10), Fr(1, 2), Fr(1)):
                st = ab.run(ab.ten_exchanges(V, s2), begin_full)
                worst = max(worst, abs(ab.share(st, ab.FAR, ab.APERTURE) - ab.share_turned(V, s2)))
        return worst
    full_rec_miss = T.under("12 pairs (V, sin^2 t) with full receivers |11>: affine share still holds (empty receivers are sufficient, not necessary)", DEEP, full_receivers, HAND)

    # Bell-pair dial counterexample to naive unconstrained affine score law (requires common maximizing R readings)
    # Verified directly on bell_turned by optimizing Tr|F0+F1| + Tr|F0-F1| over extreme 1-qubit far-side readings
    q_half = Fr(1, 2)
    c_half = mp.sqrt(mpf(1) / 2)
    bell_state = {(0, 0, 0, 1, 0): c_half, (1, 0, 0, 0, 1): c_half}          # R, r0, r1, o0, o1
    bell_turned = ab.exchange(ab.exchange(bell_state, 3, 1, c_half, c_half), 4, 2, c_half, c_half)
    bell_share = T.equal("Bell-pair dial with trivial A_0 at sin^2 t = 1/2: share equals q = 1/2", Fr(1, 2), lambda: ab.share(bell_turned, [0], [1, 2]), HAND, DEEP)

    def direct_bell_chsh_opt(state):
        cols = {}
        for x, amp in state.items():
            cols.setdefault(x[3:], []).append((x[0], x[1:3], amp))

        def chsh_pair(R0, R1):
            Fs = []
            for Q in (R0, R1):
                M = {}
                for col in cols.values():
                    for y, m, a in col:
                        for y2, m2, b in col:
                            qv = Q.get((y2, y), 0)
                            if qv:
                                M[m, m2] = M.get((m, m2), 0) + qv * a * mp.conj(b)
                Fs.append(M)
            tot = mpf(0)
            for sgn in (1, -1):
                both = {k: Fs[0].get(k, 0) + sgn * Fs[1].get(k, 0) for k in set(Fs[0]) | set(Fs[1])}
                tot += mp.fsum(abs(e) for e in ab.eigenvalues(both))
            return tot

        I_op, neg_I = {(0, 0): 1, (1, 1): 1}, {(0, 0): -1, (1, 1): -1}
        pauli_y = {(0, 1): mpc(0, -1), (1, 0): mpc(0, 1)}
        bloch = lambda th: {(0, 0): mp.cos(th), (1, 1): -mp.cos(th), (0, 1): mp.sin(th), (1, 0): mp.sin(th)}
        cands = [I_op, neg_I, pauli_y] + [bloch(mp.pi * k / 12) for k in range(12)]
        return max(chsh_pair(A, B) for A in cands for B in cands)

    bell_opt = T.equal("Bell-pair dial at sin^2 t = 1/2: direct numerical optimization over extreme far-side readings gives CHSH = 2",
                       mpf(2), lambda: direct_bell_chsh_opt(bell_turned), TWO, DEEP)
    bell_affine = (1 - ab.high(q_half)) * 2 + ab.high(q_half) * 2 * mp.sqrt(2)
    bell_gap = T.over("Bell-pair dial at sin^2 t = 1/2: direct optimal CHSH F(1/2) = 2 falls below naive affine 1 + sqrt 2", 0.41, lambda: bell_affine - bell_opt, WRONG)

    points = {}
    for name, s2 in (("start", Fr(0)), ("t_36", SIN2), ("t_45", Fr(1, 2)), ("full", Fr(1))):
        s = ab.share_turned(ROOT_HALF, s2)
        points[name] = {"sin2_t": leaf(s2, INPUT), "share": leaf(s if s2 != 1 else Fr(1)), "outside": leaf(1 - s if s2 != 1 else Fr(0)), "signature": leaf(ab.signature_turned(ROOT_HALF, s2))}
    return {"formula": words("share(t) = cos^2 t share(before) + sin^2 t share(with the outsider)"), "share_formula": words("cos^2 t [1 - H((1 + V)/2)/2] + sin^2 t"),
            "signature_formula": words("cos^2 t 2 sqrt(1 + V^2) + sin^2 t 2 sqrt 2"),
            "scope": words("the outsider has one unit on two accounts, and which of the two is full is its trace; each turns with one empty (or both full) account of the aperture, both by the same angle t; affine score equality requires a common maximizing far-side reading across both sectors"),
            "cases": leaf(66, INPUT),
            "full_receivers": miss(full_rec_miss),
            "bell_pair_counterexample": {"sin2_t": leaf(q_half, INPUT), "share": leaf(Fr(1, 2)), "optimal_chsh": leaf(Fr(2)), "affine_prediction": leaf(bell_affine), "gap": leaf(bell_gap)},
            "points": points, "grid": table("the dial after ten exchanges, by formula and from the joint state", ["V", "sin2_t", "share", "share_from_state", "signature", "signature_from_state", "unit_with_aperture"], rows, column_tags=[INPUT, INPUT, CALC, CALC, CALC, CALC, CALC]),
            "agrees": miss(max(a, b, c))}


def dial_with_two_angles():
    V, first, second = ROOT_HALF, mpf(1) / 10, mpf(9) / 10
    h = ab.ten_exchanges(V, 0)[:8] + [(6, 4, mp.sqrt(1 - first), mp.sqrt(first)), (7, 5, mp.sqrt(1 - second), mp.sqrt(second))]
    s = ab.share(ab.run(h), ab.FAR, ab.APERTURE)
    return min(abs(s - ab.share_turned(V, first)), abs(s - ab.share_turned(V, second)))


def silence(T):
    T.head("Nothing shows at the far side, and nothing later shows here")
    widths = [Fr(n, 10) for n in range(11)]
    base = {V: ab.own_state(ab.run(ab.ten_exchanges(V, 0)), ab.FAR) for V in (Fr(0), ROOT_HALF, Fr(9, 10))}

    def far():
        return max(ab.distance(ab.own_state(ab.run(ab.ten_exchanges(V, s2)), ab.FAR), base[V]) for V in base for s2 in widths)
    f = T.under("33 pairs (V, sin^2 t): the far side's own state against its state at t = 0", DEEP, far, BOOK)
    dice = ab.Dice(20262)

    def later():
        out = mpf(0)
        for V in base:
            for s2 in widths:
                h = ab.ten_exchanges(V, s2)
                plain = ab.own_state(ab.run(h), ab.APERTURE)
                for at in (8, 9, 10):
                    angle = dice.between(0, mp.pi)
                    changed = h[:at] + [(0, 1, mp.cos(angle), mp.sin(angle))] + h[at:]
                    out = max(out, ab.distance(ab.own_state(ab.run(changed), ab.APERTURE), plain))
        return out
    l = T.under("99 acts of the far side after the outsider's last visit there (after exchange 8, 9 or 10): the aperture's own state with and without the act", DEEP, later, BOOK)

    def shows(V, s2, at, c=0, s=1):
        """the far side trades its two accounts after exchange `at`: how well can the aperture tell, after exchange 10, from no act?"""
        h = ab.ten_exchanges(V, s2)
        return ab.best_chance(ab.own_state(ab.run(h), ab.APERTURE), ab.own_state(ab.run(h[:at] + [(0, 1, mpf(c), mpf(s))] + h[at:]), ab.APERTURE))
    e = T.under("the same act before that visit, right after exchange 5, 33 pairs: best chance against [1 + sin^2 t sqrt(1 - V^2)]/2", DEEP, lambda: max(abs(shows(V, s2, 5) - ab.best_chance_of_earlier_act(V, s2)) for V in base for s2 in widths))
    early = T.over("so an act before the visit does show, at V = 0 and t = 90 degrees with certainty", 0.499, lambda: shows(Fr(0), Fr(1), 5) - mpf(1) / 2, HAND)
    own = T.over("and the aperture's own state does move with t", 0.3, lambda: ab.best_chance(ab.own_state(ab.run(ab.ten_exchanges(ROOT_HALF, 0)), ab.APERTURE), ab.own_state(ab.run(ab.ten_exchanges(ROOT_HALF, 1)), ab.APERTURE)) - mpf(1) / 2, HAND)
    by_moment = []
    for at in range(5, 11):
        q = shows(ROOT_HALF, SIN2, at)
        by_moment.append([at, 2 * q - 1, q])
    T.equal("V = 1/sqrt 2, t = 36 degrees: signal of the act after exchange 5 and after exchange 8", (SIN2 * ROOT_HALF, mpf(0)), lambda: (by_moment[0][1], by_moment[3][1]), HAND, DEEP)
    by_width = [[n * 9, mp.sin(mp.radians(n * 9)) ** 2, ab.distance(ab.own_state(ab.run(ab.ten_exchanges(ROOT_HALF, mp.sin(mp.radians(n * 9)) ** 2)), ab.FAR), base[ROOT_HALF])] for n in range(11)]
    return {"scope": words("every reading, of any kind, by the far side alone, at every width t; and every act of the far side after its last meeting with the outsider, seen by the aperture"),
            "far_side": {"signal": leaf(0, note="largest change of the chance of any reading of the far side, over all t"), "agrees": miss(f), "cases": leaf(33, INPUT)},
            "later_act": {"signal": leaf(0, note="largest change of the chance of any reading of the aperture"), "agrees": miss(l), "cases": leaf(99, INPUT)},
            "contrast": {"earlier_act_formula": words("best chance = [1 + sin^2 t sqrt(1 - V^2)]/2"), "earlier_act_signal": leaf(SIN2 * ROOT_HALF, note="V = 1/sqrt 2, t = 36 degrees; the act comes before the outsider's visit"),
                         "earlier_act_chance": leaf((1 + SIN2 * ROOT_HALF) / 2), "coin_flip": leaf(Fr(1, 2)), "unit_found_formula": words("sin^2 t"), "unit_found": leaf(SIN2), "agrees": miss(e)},
            "by_moment": table("the far side trades its two accounts right after the exchange named; signal: 2 x (best chance that the aperture tells after exchange 10) - 1. V = 1/sqrt 2, t = 36 degrees", ["after", "signal", "best_chance"], by_moment, column_tags=[INPUT, CALC, CALC]),
            "by_width": table("largest entry of the difference between the far side's own state at the width t and at t = 0, V = 1/sqrt 2", ["t_degrees", "sin2_t", "difference"], by_width, column_tags=[INPUT, CALC, CALC])}


def carrier(T):
    T.head("The price of a wider aperture: gain x S(R) <= log2 d")
    half = ROOT_HALF
    pair = {(0, 0, 0): half, (1, 0, 1): half}                                         # places: thing, aperture, carrier
    dial8 = ab.run(ab.ten_exchanges(ROOT_HALF, 0))
    copies = {(0, 0, 0, 0): half, (1, 1, 1, 1): half}                                 # thing, aperture, carrier, second copy outside
    four = {(i, 0, i): mpf(1) / 2 for i in range(4)}
    cases = {"pair_taken_in": ("the aperture is empty and takes in the partner of the thing, 2 states", pair, [0], [1], [2], 2, Fr(1)),
             "four_state_pair": ("the same with a partner of 4 states", four, [0], [1], [2], 4, Fr(1)),
             "outsider_taken_in": ("the outsider of the ten exchanges, one unit on two accounts, 2 states", dial8, ab.FAR, ab.APERTURE, ab.OUTSIDER, 2, 1 - ab.share_even(ROOT_HALF)),
             "second_copy": ("a full copy, when another copy stays outside", copies, [0], [1], [2], 2, Fr(0))}
    out, rows = {}, []
    for name, (what, state, thing, aperture, more, d, gain) in cases.items():
        got = T.equal(f"{what}: gain of the share", gain, lambda: ab.share(state, thing, list(aperture) + list(more)) - ab.share(state, thing, aperture), HAND, DEEP)
        size, limit = ab.entropy_of(state, thing), mp.log(d, 2)
        T.equal("      gain x S(R) within log2 d (S(R) in bits)", True, lambda: got * size <= limit + DEEP and abs(size - mp.nint(size)) <= DEEP)
        out[name] = {"what": words(what), "gain": leaf(gain), "size_of_thing_bits": leaf(int(mp.nint(size))), "cost_bits": leaf(gain * int(mp.nint(size))), "limit_bits": leaf(int(mp.nint(limit)), INPUT)}
    dice = ab.Dice(20263)

    def worst():
        out = mpf(-1)
        for d in (2, 3, 4):
            for _ in range(8):
                s = ab.world(dice, 2, 2, d, 3)
                out = max(out, (ab.share(s, [0], [1, 2]) - ab.share(s, [0], [1])) * ab.entropy_of(s, [0]) / mp.log(d, 2))
        return out
    r = T.equal("24 joint states with a carrier of 2, 3 or 4 states: gain x S(R) / log2 d is never above one", True, lambda: worst() <= 1, BOOK)
    T.over("the price in bits read with the logarithm of base 4, half as much, is broken by the first case", 0.49, lambda: 1 - mp.log(2, 4))
    return {"formula": words("(gain of the share) x S(R) <= log d"), "scope": words("a carrier with d states goes from the outside into the aperture; the same base of logarithm on both sides"), "cases": out, "tested": leaf(24, INPUT)}


def inner_acts(T):
    T.head("Acts inside one part change no share")
    dice = ab.Dice(20264)

    def worst(places, sizes, times=4):
        out = mpf(0)
        for _ in range(times):
            state = ab.world(dice, 2, 3, 2, 2)                # the thing, the aperture, two places outside
            n = 1
            for d in sizes:
                n *= d
            out = max(out, abs(ab.share(ab.apply(state, places, sizes, ab.lossless(dice, n)), [0], [1]) - ab.share(state, [0], [1])))
        return out
    inside = {"thing": ([0], [2]), "aperture": ([1], [3]), "outside": ([2, 3], [2, 2])}
    got = mpf(0)
    for name, (places, sizes) in inside.items():
        got = max(got, T.under(f"4 lossless acts inside the {name}, on 4 joint states", DEEP, lambda: worst(places, sizes), BOOK))
    across = T.over("one lossless act that joins the aperture and the outside changes the share", 0.01, lambda: worst([1, 2], [3, 2], 3))
    return {"formula": words("the share stays what it was"), "scope": words("lossless acts inside the thing, inside the aperture or inside the outside; only an exchange that joins two of the three parts can change a share"),
            "cases": leaf(12, INPUT), "agrees": miss(got), "across_changes_by": leaf(across, note="largest of 3 acts across the edge of the aperture")}


def rivals(T):
    T.head("Rules that look alike and are wrong")
    V, right, best = ROOT_HALF, ab.share_even(ROOT_HALF), ab.signature(ROOT_HALF)
    wrong = {"likeness": ("share = V", V, right, 0.007), "larger_chance": ("share = (1 + V)/2", (1 + V) / 2, right, 0.15), "square": ("share = (1 + V^2)/2", (1 + V * V) / 2, right, 0.05),
             "natural_logarithm": ("H with the natural logarithm", 1 - ab.coin((1 + V) / 2) * mp.log(2) / 2, right, 0.09),
             "straight_line": ("best score = 2 + (2 sqrt 2 - 2) V", 2 + (2 * mp.sqrt(2) - 2) * V, best, 0.13), "other_line": ("best score = sqrt 2 (1 + V)", mp.sqrt(2) * (1 + V), best, 0.03)}
    out = {}
    for name, (text, value, true, floor) in wrong.items():
        T.over(f"{text} at V = 1/sqrt 2", floor, lambda: abs(value - true))
        out[name] = {"rule": words(text), "gives": leaf(value), "instead_of": leaf(true), "misses_by": leaf(abs(value - true))}
    return out


def two_questions_game(T):
    T.head("The two-question game")
    V1 = T.equal("chance to win at V = 1: 1/2 + sqrt 2/4", mpf(1) / 2 + mp.sqrt(2) / 4, lambda: mpf(1) / 2 + ab.signature(1) / 8, BOOK, DEEP)
    return {"formula": words("chance to win = 1/2 + (best score)/8 = 1/2 + sqrt(1 + V^2)/4"), "shared_past": leaf(Fr(3, 4), note="the most that two ends can win who share only a past"), "most": leaf(V1),
            "after_ten": leaf(mpf(1) / 2 + ab.signature_turned(ROOT_HALF, SIN2) / 8), "classical_limit": leaf(2), "largest": leaf(2 * mp.sqrt(2))}


def aperture(T):
    return {"double_entry": double_entry(T), "even": even(T), "uneven": uneven(T), "history": history(T), "dial": dial(T), "silence": silence(T), "carrier": carrier(T), "inner_acts": inner_acts(T), "rivals": rivals(T), "game": two_questions_game(T)}


# ================================================================================================ Part 2. The binding score

SHAPES = {"reference": ab.reference, "split": ab.split, "lockstep": ab.lockstep, "one_way": ab.one_way, "feed_forward": ab.feed_forward, "outside_drive": ab.outside_drive}
MEANING = {"reference": "two halves, joined by a two-way bridge between the hubs", "split": "no bridge: each hub exchanges with itself instead", "lockstep": "the bridge is there, and all signs change together",
           "one_way": "both exchanges of the bridge run from 0 to 3", "feed_forward": "every exchange is written from the lower to the higher number, so nothing returns", "outside_drive": "no bridge; two accounts outside touch both hubs in every round and pass nothing on"}


def ways(key):
    return f"{key[0]}: " + " ".join(map(str, key[1])) + " | " + " ".join(map(str, key[2]))


def binding(T):
    T.head("The binding score of six histories with the same number of ends everywhere")
    out = {"formula": words("phi(B, h) = min over all cuts of B, max over the pairs of returns across the cut, of the weight"), "weight_formula": words("(4 n/ends of the hub) |C0(x) C1(y) - C1(x) C0(y)|"),
           "theta": leaf(ab.THETA, INPUT, note="the threshold: the score of the reference with 8 rounds, k = 1"), "meaning": {k: words(v) for k, v in MEANING.items()},
           "closed_form": {"reference": words("k/(6 (k + 1))"), "embedded": words("k/(8 (k + 1))"), "three_accounts": words("k/(4 (k + 1))"), "rounds": words("m = 4 k + 4, k = 2 r + 1"), "limit_reference": leaf(Fr(1, 6)), "limit_embedded": leaf(Fr(1, 8)), "limit_three_accounts": leaf(Fr(1, 4))}}
    routes = []
    for k in KS:
        m, form = 4 * k + 4, Fr(k, 6 * (k + 1))
        block = {"rounds": leaf(m, INPUT), "exchanges": leaf(12 * m, INPUT)}
        for name, make in SHAPES.items():
            h = make(m)
            edges = ab.edges_of(h)
            T.equal(f"k = {k}, {m} rounds, {name}: score of the six accounts", form if name == "reference" else 0, lambda: ab.bottleneck(ab.CLUSTER_M, edges))
            counts = tuple(ab.count_ends([a], h) for a in range(8))
            T.equal("      ends of the accounts 0 to 7", (6 * m, 2 * m, 2 * m, 6 * m, 2 * m, 2 * m, 2 * m, 2 * m), lambda: counts)
            block["split_whole" if name == "split" else name] = leaf(ab.bottleneck(ab.CLUSTER_M, edges))
            if name == "split":
                T.equal("      the two halves by themselves", (form, form), lambda: (ab.bottleneck(ab.LEFT, edges), ab.bottleneck(ab.RIGHT, edges)))
                block["split_left"], block["split_right"] = leaf(ab.bottleneck(ab.LEFT, edges)), leaf(ab.bottleneck(ab.RIGHT, edges))
            routes += [[k, name, ways(key), w, n] for w, _, key, n in edges]
        edges = ab.edges_of(ab.embedded(m))
        block["embedded"] = leaf(T.equal(f"k = {k}, embedded in a bath: score of the six accounts", Fr(k, 8 * (k + 1)), lambda: ab.bottleneck(ab.CLUSTER_M, edges)))
        block["embedded_inner"] = leaf(T.equal("      and of the four accounts 0 1 2 3", form, lambda: ab.bottleneck((0, 1, 2, 3), edges)))
        block["three_accounts"] = leaf(T.equal("      a hub with two leaves and nothing else", Fr(k, 4 * (k + 1)), lambda: ab.phi((0, 1, 2), ab.three(0, 1, 2, m))))
        out[f"k{k}"] = block
    T.equal("k = 2049: the reference in lowest terms", "683/4100", lambda: str(Fr(2049, 6 * 2050)), OTHER)
    rows = []
    for r in range(0, 13):
        k = 2 * r + 1
        got = ab.phi(ab.CLUSTER_M, ab.reference(4 * k + 4))
        rows.append([r, k, 4 * k + 4, got, Fr(k, 6 * (k + 1))])
    T.equal("r = 0 to 12, k = 2 r + 1: k/(6 (k + 1))", [r[4] for r in rows], lambda: [r[3] for r in rows])
    T.equal("r = 0 gives the threshold itself, and every later r is above it", True, lambda: rows[0][3] == ab.THETA and all(r[3] > ab.THETA for r in rows[1:]))
    out["by_rounds"] = table("the reference with m = 8 (r + 1) rounds", ["r", "k", "rounds", "phi", "closed_form"], rows, column_tags=[INPUT, INPUT, INPUT, CALC, CALC], exact_rows=[[r[0], r[1], r[2], str(r[3]), str(r[4])] for r in rows])
    out["routes"] = table("every pair of returns, written hub: first way | second way, with its weight and the number of observations", ["k", "history", "pair", "weight", "observations"], routes, column_tags=[INPUT, None, None, CALC, CALC], exact_rows=[[r[0], r[1], r[2], str(r[3]), r[4]] for r in routes])

    def passes_on(h):
        """the largest amplitude on the right half, at any time, of a unit that starts on the left half"""
        most = 0
        for a in sorted(ab.LEFT):
            psi = {a: 1}
            for e in h:
                psi = ab.act(e, psi)
                most = max([most] + [abs(psi.get(b, 0)) for b in ab.RIGHT])
        return most
    T.equal("what passes from the left half to the right half: driven from outside, and joined by the bridge", (0, 1), lambda: (passes_on(ab.outside_drive(16)), passes_on(ab.reference(16))))
    out["passes_across"] = {"outside_drive": leaf(0, note="largest amplitude at any time"), "reference": leaf(1), "split": leaf(T.equal("      split", 0, lambda: passes_on(ab.split(16))))}

    # Explicit scope-boundary counterexamples for phi (shift-free 3-order alternating-order lockstep + 2-order negative controls,
    # fixed-order common-sign witness, single do-nothing event fragility, non-washing aperiodic sequences, non-(alpha,beta) & true 6-neighbor degree-6)
    def alt_lockstep_3(m):
        sig8 = (1, -1, 1, -1, -1, 1, -1, 1)
        def one_round(j):
            minus = 1 if sig8[j % 8] == -1 else 0
            order = ((0, 1), (0, 2)) if (j // 2) % 2 == 0 else ((0, 2), (0, 1))
            return ab.ping(order[0][0], order[0][1], minus) + ab.ping(order[1][0], order[1][1], minus)
        return ab.rounds(one_round, m)

    alt3_vals = T.equal("alternating-order 3-account lockstep (one common sign per round): phi = 1/8 at m = 8, 16, 64, 1024",
                        [Fr(1, 8)] * 4, lambda: [ab.phi((0, 1, 2), alt_lockstep_3(m)) for m in (8, 16, 64, 1024)], HAND)

    def alt_lockstep_8(m, use_e0=True):
        """Shift-free explicit 8-account common-round-sign schedule.
        Round 0 (when use_e0=True): E0 = (03, 02, 35, 01, 34), sign +1.
        Later even rounds 2i: E = (02, 35, 03, 01, 34), sign (-1)^i.
        Odd rounds 2i+1: O = (02, 01, 35, 34, 03), sign (+, +, -)[i mod 3].
        With use_e0=False, all even rounds use E (the literal 2-order periodic control)."""
        E0 = ((0, 3), (0, 2), (3, 5), (0, 1), (3, 4))
        E = ((0, 2), (3, 5), (0, 3), (0, 1), (3, 4))
        O = ((0, 2), (0, 1), (3, 5), (3, 4), (0, 3))
        def one_round(j):
            if j % 2 == 0:
                i = j // 2
                minus = i % 2
                order = E0 if (use_e0 and j == 0) else E
            else:
                i = (j - 1) // 2
                minus = 1 if (1, 1, -1)[i % 3] == -1 else 0
                order = O
            return [e for a, b in order for e in ab.ping(a, b, minus)] + ab.FILL
        return ab.rounds(one_round, m)

    def check_alt8(m, use_e0=True):
        h = alt_lockstep_8(m, use_e0=use_e0)
        edges = ab.edges_of(h)
        ends_ok = tuple(ab.count_ends([a], h) for a in range(8)) == (6 * m, 2 * m, 2 * m, 6 * m, 2 * m, 2 * m, 2 * m, 2 * m)
        persp = sorted(tuple(sorted(B)) for B, _ in ab.perspectives(ab.passing_sets(range(8), edges)))
        return len(h), ends_ok, ab.bottleneck(ab.CLUSTER_M, edges), persp

    alt8_1048 = T.equal("shift-free 3-order matched 8-account lockstep (m = 1048 = 24*43+16): matched length/ends, phi = 43/393 > 1/12",
                        (12 * 1048, True, Fr(43, 393), [(0, 1, 2), (0, 1, 2, 3, 4, 5), (3, 4, 5)]),
                        lambda: check_alt8(1048, use_e0=True), EXACT)
    alt8_8200 = T.equal("shift-free 3-order matched 8-account lockstep (m = 8200 = 24*341+16): matched length/ends, phi = 341/3075 > 1/12",
                        (12 * 8200, True, Fr(341, 3075), [(0, 1, 2), (0, 1, 2, 3, 4, 5), (3, 4, 5)]),
                        lambda: check_alt8(8200, use_e0=True), EXACT)
    alt8_2ord_1032 = T.equal("literal 2-order periodic control (E/O without E0, m = 1032): fails threshold at phi = 85/1548 <= 1/12",
                             (12 * 1032, True, Fr(85, 1548), []),
                             lambda: check_alt8(1032, use_e0=False), EXACT)
    alt8_2ord_8200 = T.equal("literal 2-order periodic control (E/O without E0, m = 8200): fails threshold at phi = 341/6150 <= 1/12",
                             (12 * 8200, True, Fr(341, 6150), [(0, 1, 2), (3, 4, 5)]),
                             lambda: check_alt8(8200, use_e0=False), EXACT)

    def check_fixed_order_common_sign():
        signs = (0, 1, 0, 1, 0, 0, 1, 0)  # (+,-,+,-,+,+,-,+)
        h_fix = [e for s in signs for e in (ab.ping(3, 4, s) + ab.ping(3, 5, s))]
        start_3 = {3: {0: 1}, 4: {1: 1}, 5: {2: 1}}
        return (ab.phi((3, 4, 5), h_fix), ab.count_ends((3, 4, 5), h_fix),
                ab.all_norm_inside((3, 4, 5), h_fix, start_3, at_all_prefixes=False),
                ab.all_norm_inside((3, 4, 5), h_fix, start_3, at_all_prefixes=True),
                ab.takes_part((3, 4, 5), h_fix, start_3)[0])
    fix_common = T.equal("fixed-order 8-round common-sign triple (+,-,+,-,+,+,-,+): wrap key gives phi = 3/16, 64 ends, C1-C4 all pass",
                         (Fr(3, 16), 64, True, True, True), check_fixed_order_common_sign, HAND)

    def check_single_self_loop_fragility():
        h_ref = ab.reference(8200)
        idx = 12 * 2050 + 1  # between (0, 1, SWAP) and (1, 0, SWAP/FLIP) of round 2050
        h_frag = h_ref[:idx] + [(1, 1, ab.SWAP)] + h_ref[idx:]
        phi_before = ab.phi(ab.CLUSTER_M, h_ref)
        edges_f = ab.edges_of(h_frag)
        phi_after = ab.bottleneck(ab.CLUSTER_M, edges_f)
        persp_after = sorted(tuple(sorted(B)) for B, _ in ab.perspectives(ab.passing_sets(range(8), edges_f)))
        ev_diff = max(abs(ab.evolve(h_ref, {a: 1}).get(b, 0) - ab.evolve(h_frag, {a: 1}).get(b, 0)) for a in range(8) for b in range(8))
        return phi_before, phi_after, ev_diff, persp_after
    frag = T.equal("single do-nothing event (1->1; X) inside round 2050 of h_ref(8200): phi(M) collapses 683/4100 -> 1/24600, ev_diff = 0, perspective shrinks to (0,2,3,4,5)",
                   (Fr(683, 4100), Fr(1, 24600), 0, [(0, 2, 3, 4, 5)]), check_single_self_loop_fragility, EXACT)

    def sq_defect_star(m):
        def one_round(j):
            d = -1 if (j > 0 and isqrt(j) ** 2 == j) else 1
            return ab.ping(0, 1, 1 if d * ((-1) ** j) == -1 else 0) + ab.ping(0, 2, 1 if d * ((-1) ** (j // 2)) == -1 else 0)
        edges = ab.edges_of(ab.rounds(one_round, m))
        w_within = dict((k, w) for w, _, k, _ in edges)[(0, (1,), (2,))]
        return w_within, ab.bottleneck((0, 1, 2), edges)

    sq_1032 = T.equal("aperiodic square-defect signs on 3-account star (m = 1032): within-round weight and phi = 17025/88408 (~0.1926 > 1/12)",
                      (Fr(17025, 88408), Fr(17025, 88408)), lambda: sq_defect_star(1032), EXACT)
    sq_8200 = T.equal("aperiodic square-defect signs on 3-account star (m = 8200): within-round 2560413/11201200 (~0.2286), phi = 7683199/33603600 (> 1/12)",
                      (Fr(2560413, 11201200), Fr(7683199, 33603600)), lambda: sq_defect_star(8200), EXACT)

    def irrational_rot_star(m):
        phi_g, rt3 = (1 + mp.sqrt(5)) / 2, mp.sqrt(3)
        return ab.phi((0, 1, 2), ab.rounds(lambda j: ab.ping(0, 1, 1 if (j * phi_g) % 1 >= mpf("0.5") else 0) + ab.ping(0, 2, 1 if (j * rt3) % 1 >= mpf("0.5") else 0), m))
    irr_4074 = T.equal("aperiodic irrational-rotation signs (j*(1+sqrt 5)/2, j*sqrt 3 mod 1 >= 1/2, m = 4074): phi = 474601/2763530 (~0.1717 > 1/12)",
                       Fr(474601, 2763530), lambda: irrational_rot_star(4074), EXACT)
    irr_4105 = T.equal("aperiodic irrational-rotation horizon sensitivity (same rule at m = 4105): dips below threshold to 4356/8419355 (~0.000517)",
                       Fr(4356, 8419355), lambda: irrational_rot_star(4105), EXACT)

    def star_alt_p3(spokes, m):
        return ab.rounds(lambda j: [e for s in range(spokes) for e in ab.ping(0, s + 1, j % 2 if s % 2 == 0 else (1 if (1, 1, -1)[j % 3] == -1 else 0))], m)
    s6_p3 = T.equal("6-spoke star with period-2/period-3 voices (m = 15): phi = 4/45 > 1/12", Fr(4, 45), lambda: ab.phi(range(7), star_alt_p3(6, 15)), HAND)
    s7_p3 = T.equal("7-spoke star with period-2/period-3 voices (m = 27): phi = 16/189 > 1/12", Fr(16, 189), lambda: ab.phi(range(8), star_alt_p3(7, 27)), HAND)

    def check_true_deg6():
        h_d6 = ab.three(0, 1, 2, 16) + ab.three(3, 0, 4, 8) + ab.three(5, 0, 6, 8) + ab.three(7, 0, 8, 8) + ab.three(9, 0, 10, 8)
        nbrs0 = sorted({b if a == 0 else a for a, b, _ in h_d6 if 0 in (a, b) and a != b})
        return nbrs0, len(nbrs0), ab.phi(range(11), h_d6)
    deg6_nonunif = T.equal("non-uniform 6-neighbor concatenation h3(0,1,2;16)||h3(3,0,4;8)||h3(5,0,6;8)||h3(7,0,8;8)||h3(9,0,10;8): vertex 0 has 6 neighbors {1,2,3,5,7,9}, phi = 3/32 > 1/12",
                           ([1, 2, 3, 5, 7, 9], 6, Fr(3, 32)), check_true_deg6, HAND)

    out["limitations"] = {
        "alt_lockstep_3_phi": leaf(alt3_vals[0], note="3-account alternating-order lockstep at m = 8, 16, 64, 1024"),
        "alt_lockstep_8_m1048_phi": leaf(alt8_1048[2], note="shift-free 3-order E0/E/O matched 8-account lockstep at m = 1048 (q = 43, m = 24q + 16)"),
        "alt_lockstep_8_k2049_phi": leaf(alt8_8200[2], note="shift-free 3-order E0/E/O matched 8-account lockstep at m = 8200 (q = 341, m = 24q + 16)"),
        "alt_lockstep_8_two_order_m1032_phi": leaf(alt8_2ord_1032[2], note="literal 2-order E/O periodic control without E0 at m = 1032 (fails threshold <= 1/12)"),
        "alt_lockstep_8_two_order_m8200_phi": leaf(alt8_2ord_8200[2], note="literal 2-order E/O periodic control without E0 at m = 8200 (fails threshold <= 1/12)"),
        "fixed_order_common_sign_8_phi": leaf(fix_common[0], note="8-round fixed-order common-sign triple (+,-,+,-,+,+,-,+); passes C1-C4"),
        "fixed_order_common_sign_8_ends": leaf(fix_common[1], note="total ends on {3,4,5} in the 8-round fixed-order common-sign triple"),
        "single_self_loop_fragility_before_phi": leaf(frag[0], note="h_ref(8200) baseline before inserting one (1->1; X) event"),
        "single_self_loop_fragility_after_phi": leaf(frag[1], note="h_ref(8200) after inserting one (1->1; X) inside round 2050 ping 0->1->0"),
        "single_self_loop_fragility_ev_diff": leaf(frag[2], note="max final amplitude difference across all 8 basis inputs after inserting (1->1; X)"),
        "single_self_loop_fragility_perspective": words(" ".join(map(str, frag[3][0])), note="surviving perspective after inserting (1->1; X)"),
        "aperiodic_square_defect_k257_within": leaf(sq_1032[0]),
        "aperiodic_square_defect_k2049_within": leaf(sq_8200[0]),
        "aperiodic_square_defect_k2049_phi": leaf(sq_8200[1]),
        "aperiodic_irrational_rotation_4074_phi": leaf(irr_4074),
        "aperiodic_irrational_rotation_4105_phi": leaf(irr_4105),
        "six_spoke_period3_m15_phi": leaf(s6_p3),
        "seven_spoke_period3_m27_phi": leaf(s7_p3),
        "nonuniform_degree6_phi": leaf(deg6_nonunif[2]),
        "nonuniform_degree6_neighbors_of_0": leaf(deg6_nonunif[1]),
    }
    return out


def ladder(T):
    T.head("Perspectives inside one another")
    out = {"rule": words("phi(B) > theta, and every strict superset C > B has phi(C) < phi(B)", POST), "scope": words("two perspectives of one history are apart, or one lies inside the other", note="proved for every history and every threshold that is not negative")}
    for k in (257, 2049):
        edges = ab.edges_of(ab.embedded(4 * k + 4))
        passing = ab.passing_sets(range(9), edges)
        steps = ab.perspectives(passing)
        T.equal(f"k = {k}: of the 502 sets of two or more of nine accounts, how many score above 1/12", 6, lambda: len(passing), OTHER)
        T.equal("      the perspectives and their scores", [(0, 1, 2, 3), Fr(k, 6 * (k + 1)), (0, 1, 2, 3, 4, 5), Fr(k, 8 * (k + 1))], lambda: [y for B, s in steps for y in (tuple(sorted(B)), s)])
        T.equal("      sets above the threshold that lie in no larger one", [(0, 1, 2, 3, 4, 5)], lambda: [tuple(sorted(B)) for B, _ in passing if not any(B < C for C, _ in passing)])
        found = {"inner": leaf(steps[0][1]), "outer": leaf(steps[1][1]), "sets_tested": leaf(502, INPUT), "sets_above": leaf(len(passing)), "inner_accounts": words("0 1 2 3"), "outer_accounts": words("0 1 2 3 4 5"),
                 "above": table("all sets above the threshold", ["accounts", "phi"], [[" ".join(map(str, sorted(B))), s] for B, s in passing], column_tags=[None, CALC], exact_rows=[[" ".join(map(str, sorted(B))), str(s)] for B, s in passing])}
        if k == 257:
            out.update(found)
        out[f"k{k}"] = found

    # Exact rational precision regression tests (gaps ~1.25e-61 and ~1.25e-45 below 50-digit mpf precision)
    def exact_rational_case(N, round_idx):
        g = ab.three(0, 1, 2, 8) + ab.three(3, 2, 4, 8)
        d, s = Fr(2 * N, N * N + 1), Fr(N * N - 1, N * N + 1)
        g[32 + 4 * round_idx] = (3, 2, ((d, s), (s, -d)))
        edges = ab.edges_of(g)
        persp = sorted(tuple(sorted(B)) for B, _ in ab.perspectives(ab.passing_sets(range(5), edges)))
        return ab.bottleneck(range(5), edges), persp, d * d / 32

    T.equal("exact rational ordering at N = 10^30, round 0 (gap ~1.25e-61): bottleneck stays exactly 1/8", Fr(1, 8), lambda: exact_rational_case(10 ** 30, 0)[0], HAND)
    T.equal("exact rational strict-superset drop at N = 10^22, round 1 (gap ~1.25e-45): (0, 1, 2) stays a strict perspective",
            (True, [(0, 1, 2), (0, 1, 2, 3, 4)]),
            lambda: (lambda s, p, gap: (s == Fr(1, 8) - gap and s < Fr(1, 8), p))(*exact_rational_case(10 ** 22, 1)), HAND)

    def glue():
        """min(phi(A), phi(B)) <= phi(A and B together) for sets with an account in common, on chance histories"""
        dice, broken, tried, alive = ab.Dice(20265), 0, 0, 0
        for _ in range(6):
            h = []
            for _ in range(2000):                                               # a chance hub (0 more often than 4), a chance partner, a chance sign
                a = min(dice.pick(0, 4), dice.pick(0, 6))
                h += ab.ping(a, (a + dice.pick(1, 4)) % 5, dice.pick(0, 1))
            edges = ab.edges_of(h)
            sets = [frozenset(a for a in range(5) if n >> a & 1) for n in range(1, 32)]
            score = {B: ab.bottleneck(B, edges) for B in sets}
            for A in sets:
                for B in sets:
                    if A & B and len(A) > 1 and len(B) > 1:
                        tried += 1
                        least = min(score[A], score[B], key=ab.high)
                        alive += least > 0
                        broken += ab.above(least, score[A | B])
        return broken, tried, alive > 1400
    got = T.equal("overlapping sets of 6 chance histories: how often the union scores less than both, how many pairs there are (6 x 626), and whether in more than 1400 of the 1536 pairs of sets of three or more accounts both score above zero", (0, 3756, True), glue)
    out["overlap"] = {"formula": words("min(phi(A), phi(B)) <= phi(A and B together), when A and B share an account"), "pairs": leaf(got[1], INPUT), "broken": leaf(got[0])}
    return out


def same_weights(h, g, names=None):
    """largest difference of the weights of two histories over all pairs of returns"""
    def weights(h):
        return {key: w for w, _, key, _ in ab.edges_of(h)}
    one, two = weights(h), weights(g)
    if names:
        one = {(names[a], tuple(names[x] for x in p), tuple(names[x] for x in q)): w for (a, p, q), w in one.items()}
    return max((abs(ab.high(one.get(k, 0)) - ab.high(two.get(k, 0))) for k in set(one) | set(two)), default=mpf(0))


def unchanged(T):
    T.head("What leaves the score as it is")
    dice = ab.Dice(20266)
    tries = [ab.embedded(16), ab.bath_only(24), ab.reference(16)]
    unit = lambda: mp.expjpi(dice.between(-1, 1))
    cases = {}

    def phases():
        out = mpf(0)
        for h in tries:
            g = [unit() for _ in range(9)]
            turned = [(a, b, tuple(tuple(ab.high(U[i][j]) * (g[a], g[b])[i] * mp.conj((g[a], g[b])[j]) for j in (0, 1)) for i in (0, 1))) for a, b, U in h]
            out = max(out, same_weights(h, turned))
        return out
    cases["account_phases"] = ("every account has a phase of its own", T.under("a phase for every account, 3 histories: all weights", DEEP, phases, HAND))

    def common():
        return max(same_weights(h, [(a, b, tuple(tuple(ab.high(x) * f for x in row) for row in U)) for (a, b, U), f in ((e, unit()) for e in h)]) for h in tries)
    cases["common_factor"] = ("every exchange has a common phase of its own", T.under("a common phase for every exchange", DEEP, common, HAND))

    def u2_frames():
        """Post-extraction U(2) transfer-frame conjugation T(e) -> G_b T(e) G_a^dagger across all 9 accounts."""
        out = mpf(0)
        for h in tries:
            G = [tuple(tuple(x for x in row) for row in ab.lossless(dice, 2)) for _ in range(9)]
            G_adj = [ab.adjoint(g) for g in G]
            # Trace every return pair directly using conjugated 2 x 2 transfer matrices
            ends, rows_ref = ab.pairs_of_returns(h)
            marks = [ab.times(G[b], ab.times(ab.transfer_matrix(U), G_adj[a])) for a, b, U in h]
            class Mat:
                def __init__(self, m):
                    self.m = m
                def __mul__(self, other):
                    return Mat(ab.times(other.m, self.m)) if isinstance(other, Mat) else self
                def __rmul__(self, other):
                    return self
                @property
                def real(self):
                    return ab.value_of_loop(self.m)
            _, rows_conj = ab.pairs_of_returns(h, [Mat(m) for m in marks])
            for key, z_ref in rows_ref.items():
                w_ref = ab.weight(z_ref, ends[key[0]])
                w_conj = ab.weight(rows_conj[key], ends[key[0]])
                out = max(out, abs(ab.high(w_ref) - ab.high(w_conj)))
        return out
    cases["u2_transfer_frame"] = ("post-extraction U(2) frame conjugation G_b T(e) G_a^dagger at every account", T.under("a U(2) transfer frame for every account, 3 histories: all weights", DEEP, u2_frames, HAND))

    def names():
        out = mpf(0)
        for h in tries:
            order = list(range(9))
            for i in range(8, 0, -1):
                j = dice.pick(0, i)
                order[i], order[j] = order[j], order[i]
            out = max(out, same_weights(h, ab.renamed(h, order), order))
        return out
    cases["names"] = ("the accounts get other names", T.under("other names for the accounts", DEEP, names, HAND))

    def order():
        out, trades = mpf(0), 0
        for h in tries:
            g, n = h, 0
            for _ in range(3):
                g, more = ab.commuted(g)
                n += more
            trades += n
            out = max(out, same_weights(h, g))
            for a in range(9):
                p, q = ab.evolve(h, {a: 1}), ab.evolve(g, {a: 1})
                out = max(out, max(abs(ab.high(p.get(b, 0)) - ab.high(q.get(b, 0))) for b in range(9)))
        return out, trades
    got = order()
    T.equal("neighbors without a common account trade places: at least 300 such trades were made", True, lambda: got[1] >= 300)
    cases["order"] = ("exchanges without a common account are listed in another order", T.under("      all weights, and what the history does to every amplitude", DEEP, lambda: got[0], HAND))
    out = {name: dict({"what": words(what)}, **miss(m)) for name, (what, m) in cases.items()}
    out["trades"] = leaf(got[1])
    return out


def obstructions(T):
    T.head("What the score does not survive")
    h = ab.three(0, 1, 2, 8)
    g = ab.upward(h)
    same = lambda x, y: max(abs(ab.evolve(x, {a: 1}).get(b, 0) - ab.evolve(y, {a: 1}).get(b, 0)) for a in range(3) for b in range(3))
    a = T.equal("8 rounds of a hub with two leaves, and the same exchanges all written from the lower to the higher number: the scores", (Fr(1, 8), 0), lambda: (ab.phi((0, 1, 2), h), ab.phi((0, 1, 2), g)))
    T.equal("      the largest difference in what the two do to any amplitude, and the ends", (0, (32, 16, 16), (32, 16, 16)), lambda: (same(h, g), tuple(ab.count_ends([x], h) for x in range(3)), tuple(ab.count_ends([x], g) for x in range(3))))
    after_every = T.equal("      also after every single exchange", 0, lambda: max(same(h[:n], g[:n]) for n in range(len(h) + 1)))
    up, down = ab.lift(ab.SWAP, 1), ab.lift(ab.SWAP, -1)
    p = T.equal("one full trade between two accounts that may both be full, with +1 or -1 for the full pair: what the second shows of the first", [1, 1, 1, 1, 0, 0], lambda: ab.passed_on(up) + ab.passed_on(down), HAND, DEEP)
    T.equal("      the number tau is the same", (1, 1), lambda: (ab.tau(ab.SWAP), ab.tau(tuple(tuple(x) for x in (down[2][2:0:-1], down[1][2:0:-1])))))
    one = T.equal("all three accounts merged into one: the score", 0, lambda: ab.phi((0,), ab.renamed(h, [0, 0, 0])))
    apart = [(2 * n, 2 * n + 1, U) for n, (_, _, U) in enumerate(h)]
    T.equal("every exchange on two accounts of its own, and these 64 accounts merged into three: the scores", (0, Fr(1, 8)), lambda: (max((w for w, *_ in ab.edges_of(apart)), default=0), ab.phi((0, 1, 2), [(h[a // 2][0], h[a // 2][1], U) for a, _, U in apart])))
    return {"orientation": {"what": words("the same exchanges, each written from the lower to the higher number, its table turned over with it"), "before": leaf(a[0]), "after": leaf(a[1]), "difference_of_evolution": leaf(after_every), "exchanges": leaf(len(h), INPUT)},
            "lift": {"what": words("a full trade between two accounts that may be empty or full; two full accounts get the factor +1 or -1"), "plus": words("1, 1, 1"), "minus": words("1, 0, 0"), "tau": leaf(1)},
            "merging": {"what": words("merging accounts can take the score away, and splitting them can too"), "three_accounts": leaf(Fr(1, 8)), "merged_into_one": leaf(one), "all_apart": leaf(0), "accounts_apart": leaf(64, INPUT), "merged_back": leaf(Fr(1, 8))}}


# ================================================================================================ Part 3. The whole, and after a part falls silent

def whole(T):
    T.head("The whole")
    m, k = 1032, 257
    form = Fr(k, 6 * (k + 1))
    joined, parted = ab.web(m), ab.web(m, False)
    J, P = ab.edges_of(joined), ab.edges_of(parted)
    everything = ab.CLUSTER_M
    T.equal("six accounts and nothing else, joined by the bridge: score of the whole", form, lambda: ab.bottleneck(everything, J))
    T.equal("the bridge is gone: the whole, and the two islands", (0, form, form), lambda: (ab.bottleneck(everything, P), ab.bottleneck(ab.LEFT, P), ab.bottleneck(ab.RIGHT, P)))
    ends = T.equal("      ends in the parted window", 20 * m, lambda: ab.count_ends(everything, parted))
    touch = T.equal("accounts 1 and 5 never meet in the joined history", 0, lambda: sum({a, b} == {1, 5} for a, b, _ in joined))
    silent = T.equal("one account more that takes part in nothing: score of all seven", 0, lambda: ab.bottleneck(range(7), J))
    five = ab.three(0, 1, 2, 8) + ab.three(3, 4, 2, 8)
    got = T.equal("a history in two halves of time, 0 1 2 first and 3 4 2 after: each half alone, and both together", (0, 0, Fr(1, 8)), lambda: (ab.phi(range(5), ab.three(0, 1, 2, 8)), ab.phi(range(5), ab.three(3, 4, 2, 8)), ab.phi(range(5), five)))
    kinds = T.equal("the four kinds of whole: joined, parted into two bound islands, one silent account, no exchange at all", (True, False, False, False),
                    lambda: tuple(ab.above(s, ab.THETA) for s in (ab.bottleneck(everything, J), ab.bottleneck(everything, P), ab.bottleneck(range(7), J), ab.phi(range(6), []))))
    return {"rule": words("conditional on Postulate 2, the whole is one perspective if and only if phi(everything) > theta", POST), "k": leaf(k, INPUT), "joined": leaf(form), "parted": leaf(0), "island": leaf(form), "ends_when_parted": leaf(ends), "one_silent_account": leaf(silent),
            "pairs_that_never_meet": leaf(touch, note="exchanges between the accounts 1 and 5 of the joined web, which is one all the same"), "no_exchange": leaf(0),
            "two_windows": {"first": leaf(got[0]), "second": leaf(got[1]), "together": leaf(got[2])},
            "kinds": table("computed threshold truth values phi(whole) > theta (conditional on Postulate 2, one perspective)", ["whole", "phi", "one_perspective"], [["joined by a bridge", form, "yes" if kinds[0] else "no"], ["parted into two bound islands", 0, "yes" if kinds[1] else "no"], ["one account takes part in nothing", 0, "yes" if kinds[2] else "no"], ["no exchange at all", 0, "yes" if kinds[3] else "no"]], column_tags=[None, CALC, CALC], exact_rows=[["joined by a bridge", str(form), "yes" if kinds[0] else "no"], ["parted into two bound islands", "0", "yes" if kinds[1] else "no"], ["one account takes part in nothing", "0", "yes" if kinds[2] else "no"], ["no exchange at all", "0", "yes" if kinds[3] else "no"]])}


def continuity(T):
    T.head("After a part falls silent")
    out = {"rule": words("chosen mathematical active-participation predicate C4: phi(B, after) > theta and, for every nonzero input state and every cut of B, at least one key above theta crossing the cut meets the propagated state in every one of its observations", CALC), "table": {}}
    expected = {  # phi, ends after the handover, handed over, least ever on the set, back at the end, met by the scored exchanges, takes part
        "witness": (Fr(3, 16), 128, 1, 1, 1, 1, True), "dead_wire": (Fr(3, 16), 128, 0, 0, 0, 0, False), "parked_outside": (Fr(2, 11), 134, 1, 0, 1, 0, False), "parked_inside": (Fr(12, 97), 390, 1, 1, 1, 0, False),
        "fetched_back_first": (Fr(2, 11), 134, 1, 0, 1, 1, True), "sent_off_at_the_end": (Fr(12, 65), 129, 1, 0, 0, 1, True)}
    what = {"witness": "the accounts beyond take over and go on", "dead_wire": "they go on, but nothing was handed over", "parked_outside": "what was handed over waits outside while they go on, and comes back at the end",
            "parked_inside": "seven accounts: what was handed over always waits on the part that is not busy", "fetched_back_first": "parked outside and fetched back before they go on", "sent_off_at_the_end": "they go on with it, and one amplitude leaves at the end",
            "swap_empty": "handed over, empty post-history (C1 false control)", "dead_wire_empty": "nothing handed over, empty post-history (C1 false control)", "double_park": "handed over, parked outside and returned with no active triple (C1 false control)"}

    def facts(name, m):
        B, hand, after = ab.continuity(name, m)
        start = {a: v for a, v in ab.carried(hand, ab.INPUTS)[1].items() if v}
        full = ab.three(0, 1, 2, m) + hand + after
        future = ab.causal_future(ab.LOCAL, full)
        states, end = ab.carried(after, start)
        inputs = ab.LOCAL
        on = lambda v: min(ab.weight_in(B, {a: x.get(i, 0) for a, x in v.items()}) for i in inputs)
        met, (yes, _, idle) = 0, ab.takes_part(B, after, start)
        scored = scored_exchanges(after, B)
        met = max((ab.weight_in(set(after[n][:2]), {a: x.get(i, 0) for a, x in states[n].items()}) for n in scored for i in inputs), default=0)
        least_val, end_val = ab.least_weight(B, after, start), on(end)
        assert ab.all_norm_inside(B, after, start, at_all_prefixes=True) == (least_val == 1)
        assert ab.all_norm_inside(B, after, start, at_all_prefixes=False) == (end_val == 1)
        return {"phi": ab.phi(B, future), "ends": ab.count_ends(B, future), "handed": on(start), "least": least_val, "end": end_val, "met": met, "yes": yes, "same": future == after, "silent": ab.count_ends(ab.LOCAL, after), "idle": idle, "accounts": len(B)}
    all_facts = {}
    for name, want in expected.items():
        f = facts(name, 16)
        all_facts[name] = f
        T.equal(f"{name.replace('_', ' ')}, 16 rounds: {what[name]}. The score, the new ends, handed over, least ever there, there at the end, most met by a scored exchange, takes part", want,
                lambda: (f["phi"], f["ends"], f["handed"], f["least"], f["end"], f["met"], f["yes"]), HAND)
        T.equal("      what comes after the handover is all that the first accounts can reach and that lies in no past of theirs, and they have no end in it", (True, 0), lambda: (f["same"], f["silent"]))
        out["table"][name] = {"what": words(what[name]), "accounts_beyond": leaf(f["accounts"], INPUT), "phi": leaf(f["phi"]), "new_ends": leaf(f["ends"]), "handed_over": leaf(f["handed"], note="least squared size over the three inputs"), "left_behind": leaf(1 - f["handed"]),
                              "least_there": leaf(f["least"], note="least squared size on the accounts beyond at any moment afterwards"), "there_at_the_end": leaf(f["end"]), "met_in_scored_rounds": leaf(f["met"], note="most squared size at the two ends of a scored exchange"), "takes_part": words("yes" if f["yes"] else "no")}
    controls_expected = {"swap_empty": (Fr(0), 0, 1, 1, 1, 0, False), "dead_wire_empty": (Fr(0), 0, 0, 0, 0, 0, False), "double_park": (Fr(0), 6, 1, 0, 1, 0, False)}
    out["c1_false_controls"] = {}
    for name, want in controls_expected.items():
        f = facts(name, 16)
        all_facts[name] = f
        T.equal(f"C1-false control {name.replace('_', ' ')}: score, ends, handed over, least, end, met, takes part", want,
                lambda: (f["phi"], f["ends"], f["handed"], f["least"], f["end"], f["met"], f["yes"]), HAND)
        out["c1_false_controls"][name] = {"what": words(what[name]), "accounts_beyond": leaf(f["accounts"], INPUT), "phi": leaf(f["phi"]), "new_ends": leaf(f["ends"]), "handed_over": leaf(f["handed"]), "least_there": leaf(f["least"]), "there_at_the_end": leaf(f["end"]), "met_in_scored_rounds": leaf(f["met"]), "takes_part": words("yes" if f["yes"] else "no")}
    long = {}
    for name in ("witness", "dead_wire"):
        f = facts(name, 1032)
        T.equal(f"{name.replace('_', ' ')}, 1032 rounds: the score, the new ends, handed over, least, end, met, takes part",
                (Fr(257, 1032), 8256, expected[name][2], expected[name][3], expected[name][4], expected[name][5], expected[name][6]),
                lambda: (f["phi"], f["ends"], f["handed"], f["least"], f["end"], f["met"], f["yes"]), OTHER)
        long[name] = {"phi": leaf(f["phi"]), "new_ends": leaf(f["ends"]), "handed_over": leaf(f["handed"]), "least_there": leaf(f["least"]), "there_at_the_end": leaf(f["end"]), "met_in_scored_rounds": leaf(f["met"]), "takes_part": words("yes" if f["yes"] else "no")}
    out["k257"] = long

    # Dynamically compute all 12 ordered pairwise implications from the 9 realized predicate truth tuples
    preds = {name: (ab.above(f["phi"], ab.THETA), f["end"] == 1, f["least"] == 1, f["yes"]) for name, f in all_facts.items()}
    names_p = ("score", "back at the end", "never away", "at work")
    T.equal("all 9 truth assignments consistent with (at work => score) and (never away => back at the end) are realized", 9,
            lambda: len({v for v in preds.values() if (not v[3] or v[0]) and (not v[2] or v[1])}), HAND)
    imp_rows = []
    for i, p_from in enumerate(names_p):
        for j, p_to in enumerate(names_p):
            if i == j:
                continue
            cex = next((nm for nm, v in preds.items() if v[i] and not v[j]), "")
            imp_rows.append([p_from, p_to, "no" if cex else "yes", cex])
    T.equal("exactly 2 of 12 ordered pairwise implications hold (at work => score, never away => back at the end)",
            [("at work", "score"), ("never away", "back at the end")],
            lambda: sorted((r[0], r[1]) for r in imp_rows if r[2] == "yes"), HAND)
    out["implications"] = {"what": words("all 12 ordered pairwise implications among C1..C4 derived dynamically from the 9 realized histories"),
        "rows": table("score (C1): phi > theta. back at the end (C2): unit norm on B at end. never away (C3): unit norm on B throughout. at work (C4): active participation", ["from", "to", "follows", "why_not"], imp_rows, column_tags=[None, None, CALC, None])}

    # Mixed-input Gram spectrum guard + exact rational Gram leakage regressions (N = 10^30 and N = 10^80)
    mixed_start = {3: {0: Fr(3, 5), 1: Fr(4, 5)}, 4: {0: Fr(-4, 5), 1: Fr(3, 5)}}
    T.equal("mixed orthogonal input superpositions on account 3: exact Gram infimum is 0 (not basis minimum 9/25)", mpf(0), lambda: ab.least_weight([3], [], mixed_start), HAND, DEEP)

    for exp_n in (30, 80):
        N = 10 ** exp_n
        d_n, s_n = Fr(2 * N, N * N + 1), Fr(N * N - 1, N * N + 1)
        start_n = {3: {0: 1}, 4: {1: 1}, 5: {2: 1}}
        leaky_n = [(4, 6, ((s_n, -d_n), (d_n, s_n)))]
        inv_n = [(4, 6, ((s_n, d_n), (-d_n, s_n)))]
        inv_start = {4: {1: s_n}, 6: {1: d_n}}
        T.equal(f"exact rational Gram leakage at N = 10^{exp_n} (loss ~4e-{2 * exp_n}): least_weight == s^2 < 1, all_norm_inside False, inverse most_weight == 1",
                (True, False, False, True, True),
                lambda: (ab.least_weight([3, 4, 5], leaky_n, start_n) == s_n * s_n and ab.least_weight([3, 4, 5], leaky_n, start_n) < 1,
                         ab.all_norm_inside([3, 4, 5], leaky_n, start_n, at_all_prefixes=True),
                         ab.all_norm_inside([3, 4, 5], leaky_n, start_n, at_all_prefixes=False),
                         ab.most_weight([3, 4, 5], inv_n, inv_start) == 1,
                         ab.all_norm_inside([3, 4, 5], inv_n, inv_start, at_all_prefixes=False)), HAND)

    # Degeneracy witnesses (inactive side & self-loop flip with exact per-key stream verification)
    cycles = [e for j in range(8) for e in [(3, 4, ab.SWAP), (4, 5, ab.SWAP), (5, 6, ab.SWAP), (6, 3, ab.FLIP if j % 2 else ab.SWAP), (3, 7, ab.SWAP), (7, 8, ab.SWAP), (8, 9, ab.SWAP), (9, 3, ab.FLIP if (j // 2) % 2 else ab.SWAP)]]
    inact_start = {4: {0: 1}, 5: {1: 1}, 6: {2: 1}}
    T.equal("inactive-side degeneracy on 7 accounts: score 1/8, 128 ends, takes part yes", (Fr(1, 8), 128, True),
            lambda: (ab.phi(range(3, 10), cycles), ab.count_ends(range(3, 10), cycles), ab.takes_part(range(3, 10), cycles, inact_start)[0]), HAND)
    sl_h = ab.ping(3, 6, 0) + [(5, 6, ab.SWAP)] + ab.ping(3, 4, 0) + ab.ping(3, 5, 0) + [(6, 5, ab.SWAP), (3, 3, ab.SWAP)]
    for j in range(28):
        sl_h += ab.ping(3, 4, j % 2) + ab.ping(3, 5, 1 if (j + int(j >= 14)) % 3 == 2 else 0) + ab.ping(3, 6, 1 if j % 3 == 2 else 0)
    sl_after = sl_h[:4] + [(4, 4, ab.SWAP)] + sl_h[4:]
    T.equal("self-loop sensitivity degeneracy: phi = 1/11 both ways, C4 flips from no (354 ends) to yes (356 ends)",
            (Fr(1, 11), 354, False, Fr(1, 11), 356, True),
            lambda: (ab.phi(range(3, 7), sl_h), ab.count_ends(range(3, 7), sl_h), ab.takes_part(range(3, 7), sl_h, inact_start)[0],
                     ab.phi(range(3, 7), sl_after), ab.count_ends(range(3, 7), sl_after), ab.takes_part(range(3, 7), sl_after, inact_start)[0]), HAND)

    def sl_key_stats(h):
        ends, rows = ab.pairs_of_returns(h)
        states, _ = ab.carried(h, inact_start)
        flags = [0 if any(1 in now.get(place, {}) for place in e[:2]) else 1 for e, now in zip(h, states)]
        frows = ab.pairs_of_returns(h, flags)[1]
        keys = ((3, (6,), (4,)), (3, (4,), (5,)), (3, (5,), (6,)))
        return tuple((len(rows[k]), ab.weight(rows[k], ends[3]), frows[k].count((1, 1))) for k in keys)

    sl_before_stats = T.equal("self-loop before (354 ends), input on leaf 5: exact stream (length, weight, idle) for keys (6,4), (4,5), (5,6)",
                              ((28, Fr(1, 11), 28), (29, Fr(12, 143), 1), (28, Fr(1, 11), 0)), lambda: sl_key_stats(sl_h), HAND)
    sl_after_stats = T.equal("self-loop after (356 ends), input on leaf 5: exact stream (length, weight, idle) for keys (6,4), (4,5), (5,6)",
                             ((27, Fr(2, 11), 27), (28, Fr(1, 11), 0), (28, Fr(1, 11), 0)), lambda: sl_key_stats(sl_after), HAND)

    def pack_stream(triple):
        return {"length": leaf(triple[0]), "weight": leaf(triple[1]), "idle_leaf5": leaf(triple[2])}

    out["degeneracies"] = {"inactive_side": {"phi": leaf(Fr(1, 8)), "new_ends": leaf(128), "takes_part": words("yes")},
                           "self_loop_before": {"phi": leaf(Fr(1, 11)), "new_ends": leaf(354), "takes_part": words("no")},
                           "self_loop_after": {"phi": leaf(Fr(1, 11)), "new_ends": leaf(356), "takes_part": words("yes")},
                           "self_loop_streams": {
                               "before": {"k_6_4": pack_stream(sl_before_stats[0]), "k_4_5": pack_stream(sl_before_stats[1]), "k_5_6": pack_stream(sl_before_stats[2])},
                               "after": {"k_6_4": pack_stream(sl_after_stats[0]), "k_4_5": pack_stream(sl_after_stats[1]), "k_5_6": pack_stream(sl_after_stats[2])},
                           }}
    m = 1032
    idle = {"nothing_happens": ("the state is handed over and nothing happens", (3, 4, 5), [], 0), "only_with_others": ("every exchange has its other end outside the set", (3, 4, 5), ab.three(6, 3, 4, m), 4 * m), "one_way_out": ("each account gives once and nothing returns", (3, 4, 5), ab.swaps((3, 6), (4, 7), (5, 8)), 3),
            "with_themselves": ("each account exchanges only with itself", (3, 4, 5), ab.rounds(lambda j: ab.swaps((3, 3), (4, 4), (5, 5)), m), 6 * m), "one_account": ("all exchanges on one account", (3,), ab.rounds(lambda j: ab.swaps((3, 3), (3, 3), (3, 3), (3, 3)), m), 8 * m)}
    out["too_little"] = {}
    for name, (text, B, after, ends) in idle.items():
        T.equal(f"{text}: new ends and score", (ends, 0), lambda: (ab.count_ends(B, after), ab.phi(B, after)))
        out["too_little"][name] = {"what": words(text), "new_ends": leaf(ends), "phi": leaf(0)}
    return out


def scored_exchanges(h, B):
    """places in the list of all exchanges on the returns of pairs that lie inside B and weigh more than the threshold"""
    heavy = {key for w, V, key, _ in ab.edges_of(h) if ab.above(w, ab.THETA) and V <= frozenset(B)}
    mark = [{n} for n in range(len(h))]

    class Trace(frozenset):
        """collects the places instead of multiplying numbers"""
        def __mul__(self, other):
            return Trace(self | other)
        __rmul__ = lambda self, other: self
        real = property(lambda self: self)
    rows = ab.pairs_of_returns(h, [Trace(x) for x in mark])[1]
    return sorted({n for key in heavy for z in rows[key] for part in z for n in part})


# ================================================================================================ curves, lists, and what is open

def curves(T):
    T.head("Curves for the drawings")
    V = [Fr(n, 100) for n in range(101)]
    even_rows = [[v, ab.share_even(v), 1 - ab.share_even(v), ab.signature(v)] for v in V]
    T.equal("the curve of the share climbs all the way", True, lambda: all(a[1] < b[1] for a, b in zip(even_rows, even_rows[1:])))
    ps = (Fr(1, 2), Fr(7, 10), Fr(9, 10), Fr(99, 100))
    return {"even": table("share, outside and best score", ["V", "share", "outside", "signature"], even_rows, column_tags=[INPUT, CALC, CALC, CALC]),
            "uneven": table("share for the weights p = 1/2, 7/10, 9/10, 99/100", ["V", "p_1_2", "p_7_10", "p_9_10", "p_99_100"], [[v] + [ab.share_uneven(p, v) for p in ps] for v in V[::2]], column_tags=[INPUT, CALC, CALC, CALC, CALC]),
            "dial": table("V = 1/sqrt 2, by degrees", ["t_degrees", "sin2_t", "share", "outside", "signature"], [[d, s, ab.share_turned(ROOT_HALF, s), 1 - ab.share_turned(ROOT_HALF, s), ab.signature_turned(ROOT_HALF, s)] for d in range(0, 91, 2) for s in [mp.sin(mp.radians(d)) ** 2]], column_tags=[INPUT, CALC, CALC, CALC, CALC]),
            "binding": table("closed forms for odd k = 1, 3, 5, ...", ["k", "rounds", "reference", "embedded", "three_accounts"], [[k, 4 * k + 4, Fr(k, 6 * (k + 1)), Fr(k, 8 * (k + 1)), Fr(k, 4 * (k + 1))] for k in range(1, 42, 2)], column_tags=[INPUT, INPUT, CALC, CALC, CALC], exact_rows=[[k, 4 * k + 4, str(Fr(k, 6 * (k + 1))), str(Fr(k, 8 * (k + 1))), str(Fr(k, 4 * (k + 1)))] for k in range(1, 42, 2)])}


def lists(T):
    small = {name: ab.letters(make(16)) for name, make in SHAPES.items()}
    small["three_accounts"] = ab.letters(ab.three(0, 1, 2, 8))
    small["three_accounts_upward"] = ab.letters(ab.upward(ab.three(0, 1, 2, 8)))
    for name in ("witness", "dead_wire", "parked_outside", "parked_inside", "fetched_back_first", "sent_off_at_the_end", "swap_empty", "dead_wire_empty", "double_park"):
        B, hand, after = ab.continuity(name, 16)
        small[name] = {"accounts_beyond": list(B), "handover": ab.letters(hand), "after": ab.letters(after)}
    return {"what": "Histories as lists of [a, b, letter]: a gives, b receives. X = ((0, 1), (1, 0)), F = ((0, 1), (-1, 0)), F_rev = ((0, -1), (1, 0)) = X F X = -F, Z = ((1, 0), (0, -1)), acting on (amplitude at a, amplitude at b). The six matched histories have 16 rounds (k = 3).",
            "tag": INPUT, "lists": small}


def still_open(T):
    return {
        "threshold": words("The threshold 1/12 is a chosen parameter setting.", INPUT),
        "scope_notes": {
            "score_not_unique": "No proof singles this score out among all scores that separate the bound history from the five decoys.",
            "matter": "Which exchanges of living matter play these parts is open; all histories here are synthetic.",
            "going_on": "That such exchanges go on beyond a body is not shown here; what is shown is what would have to hold under the stated continuity predicate on finite exchange histories.",
            "clinic": "No number here is compared with a reading of a biological brain.",
        },
    }


# ------------------------------------------------------------------------------------------------ names of the numbers

def keys_of(x, path=""):
    if isinstance(x, dict):
        if "value" in x or "text" in x:
            if isinstance(x.get("value", x.get("text")), dict):
                raise ValueError(f"{path}: a group must not have a member called value or text")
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
        return d["exact"] if d["exact"].lstrip("-").isdigit() else f"{d['exact']} or {v:.5g}"
    return str(v) if d["tag"] == INPUT and isinstance(v, int) else f"{v:.5g}"


def write_keys(path, F):
    with open(path, "w", encoding="utf-8") as f:
        f.write("Keys for the paper: \\val{key}{printed text}. One line for each number in fixtures.json that has a name.\n"
                "Printed text: an integer, a decimal (compared at the printed rounding), a/b or \\frac{a}{b}, 2.1225\\times10^{-6}, or an inequality <10^{-14}.\n"
                "Second column: the tag. Third column: one way to print it.\n\n")
        for k, d in keys_of({k: v for k, v in F.items() if k != "meta"}):
            f.write(f"{k:62s} {d['tag']:30s} {how_to_print(d)}{'   (' + d['note'] + ')' if d.get('note') and 'print the bound' not in d['note'] else ''}\n")


META = {
    "title": "Numbers of the aperture law, the binding score and what goes on",
    "engine": "aperture_binding_engine.py " + ab.VERSION,
    "leaf": "A leaf is an object with 'value'. 'exact' is the same number as a fraction, when it is one. 'tol' is the per-cell comparison tolerance: exact integers and fraction strings match literally; nonzero floating values match within relative tolerance tol (|new - old| <= tol * |old|); zero floating values match within absolute tolerance tol (|new| <= tol). A leaf without 'tol' depends on rounding or is a bound. Numbers inside a table take the per-column 'column_tags' (or 'tag') and the 'tol' of the table.",
    "text": "A leaf with 'text' instead of 'value' is a formula or a word.",
    "tags": {CALC: "computed by the programs beside this file, or proved from the definitions", INPUT: "a setting of the example, a count of cases, or a limit", POST: "a sentence that is put in as a postulate", EST: "found by trying, without a proof or an error that is computed", ASSUMED: "put in, not derived"},
    "tags_used": "Every number here is [Calculated] or [Model input / derived bound]. Only the perspective-identification bridge (Postulate 2 and its conditional whole corollary) carries [Postulate]; mathematical continuity predicate C4 is a chosen definition with [Calculated] evaluations.",
    "matrices": "X = ((0, 1), (1, 0)), F = ((0, 1), (-1, 0)), F_rev = ((0, -1), (1, 0)) = X F X = -F, Z = ((1, 0), (0, -1)), acting on (amplitude at the giver, amplitude at the receiver)",
    "chance": "Only the bath of the embedded history is made by chance exchanges, from the rule x -> 48271 x mod (2^31 - 1) with the seed " + str(ab.BATH_SEED) + ". None of the printed scores depends on it.",
    "words": {"V": "the likeness of the outside on the two sides of the thing: 1 when nothing outside tells them apart, 0 when something does for certain", "share": "[S(R) + S(A) - S(RA)]/(2 S(R)), from 0 to 1", "signature": "the best score in the two-question test, from 2 to 2 sqrt 2",
              "signal": "the largest change of the chance of any reading", "phi": "the binding score", "ends": "an account has one end in every exchange that it gives or receives in", "k": "4 k + 4 rounds"},
}


def build(folder):
    os.makedirs(folder, exist_ok=True)
    where = lambda name: os.path.join(folder, name)
    T = Log(where("TESTS.txt.part"))
    T.write("Tests of the aperture and binding engine")
    T.write("Every line EXPECTED was written to this file before its comparison callback executed, and the line GOT after it.")
    T.write("The word in brackets says where the expected value comes from:")
    for k, v in ((HAND, "worked out on paper from the definitions"), (BOOK, "standard mathematics or physics, by a route that does not use the function tested"), (TWO, "found on another route: a formula on one side, the joint state on the other"),
                 (OTHER, "a number that a separate program gave and that is typed in here"), (WRONG, "a wrong rule, or a right one outside its conditions, put in on purpose; it has to miss"),
                 (EXACT, "exact rational fraction evaluated independently from the finite definition")):
        T.write(f"  {k:24s} {v}")
    F = {"meta": META}
    for name, part in (("aperture", aperture), ("binding", binding), ("ladder", ladder), ("unchanged", unchanged), ("obstructions", obstructions), ("whole", whole), ("continuity", continuity), ("curves", curves), ("histories", lists), ("open", still_open)):
        F[name] = part(T)
    for name in ("ladder", "unchanged", "obstructions"):
        F["binding"][name] = F.pop(name)
    T.write(f"\n{T.passed + len(T.failed)} tests, {T.passed} passed, {len(T.failed)} failed" + (": " + ", ".join(T.failed) if T.failed else ""))
    T.file.close()
    F["meta"]["tests"] = {"passed": leaf(T.passed, CALC), "failed": leaf(len(T.failed), CALC)}
    with open(where("fixtures.json.part"), "w", encoding="utf-8") as f:
        json.dump(F, f, indent=1, ensure_ascii=False)
        f.write("\n")
    write_keys(where("PAPER_KEYS.txt.part"), F)
    for name in ("TESTS.txt", "fixtures.json", "PAPER_KEYS.txt"):          # nobody ever reads a half-written file
        os.replace(where(name + ".part"), where(name))
    return T, F


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    log, _ = build(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    print(f"{log.passed} tests passed, {len(log.failed)} failed", *log.failed)
    sys.exit(1 if log.failed else 0)
