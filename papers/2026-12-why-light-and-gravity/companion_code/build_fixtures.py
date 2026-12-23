"""Runs every test of the engine and writes three files:

  TESTS.txt       one entry per test. The line EXPECTED is flushed to disk before its computation runs.
  fixtures.json   the numbers for the manuscript and verification package, every numeric component explicitly tagged.
  PAPER_KEYS.txt  the name of every number, and one way to print it.

    python3 build_fixtures.py [folder for the three files]

Standard library only. Random draws have fixed seeds and are used only where the answer is a count or a yes or no; every set of ends
behind a printed number stands in fixtures.json itself.
"""
from __future__ import annotations

import json
import math
import os
import random
import sys
from fractions import Fraction as Fr

import counts_engine as ce
from counts_engine import Q, area, pair

CALC, INPUT, EST, ASSUMED = "[Calculated]", "[Model input / derived bound]", "[Estimated]", "[Assumed]"
SEED = 20261222
HAND, BOOK, TWO, WRONG = "by hand", "textbook", "two routes", "must fail"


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
    return f"{x:.15g}"


def distance(a, b):
    if isinstance(a, (tuple, list)):
        return max((distance(x, y) for x, y in zip(a, b)), default=0.0) if len(a) == len(b) else math.inf
    return abs(float(a) - float(b))


class Log:
    def __init__(self, path):
        self.file = open(path, "w", encoding="utf-8")
        self.passed, self.failed, self.section, self.number = 0, [], 0, 0
        self.checks = {"what": "One line for each result: what was tried and how often. 'exactly' means in fractions, without rounding."}

    def write(self, text=""):
        self.file.write(text + "\n")
        self.file.flush()

    def head(self, title):
        self.section, self.number = self.section + 1, 0
        self.write(f"\n{self.section}. {title}\n" + "-" * (len(title) + 3))

    def test(self, what, expected, compute, source=HAND, tol=0.0):
        """tol = 0: exactly equal. Otherwise |got - expected| <= tol x max(|expected|, 1 if expected is 0). The computed value is returned."""
        self.number += 1
        name = f"{self.section}.{self.number:02d}"
        self.write(f"{name}  {what}")
        self.write(f"      EXPECTED  {show(expected)}{f'   within {tol:g}' if tol else '   exactly'}   [{source}]")
        got = compute()
        if tol:
            size = distance(expected, [0] * len(expected)) if isinstance(expected, (tuple, list)) else abs(float(expected))
            ok = distance(got, expected) <= tol * (size or 1)
        else:
            ok = type(got) is not float and (got == expected or (isinstance(got, (tuple, list)) and list(got) == list(expected)))
        self.write(f"      GOT       {show(got)}")
        self.write("      PASS" if ok else "      FAIL")
        if ok:
            self.passed += 1
        else:
            self.failed.append(name)
        return got

    def note(self, name, what, cases, limit="exactly"):
        self.checks[name] = {"what": what, "cases": leaf(cases), "limit": words(limit)}


# ------------------------------------------------------------------------------------------------ leaves of the fixtures

def num(x):
    if isinstance(x, Q):
        return [float(x.re), float(x.im)]
    if isinstance(x, (bool, int)):
        return x
    if isinstance(x, Fr):
        return int(x) if x.denominator == 1 else float(x)
    return float(x)


def exact(x):
    return [str(x.re), str(x.im)] if isinstance(x, Q) else str(x)


def leaf(x, tag=CALC, tol=1e-12, note=None, source=None):
    if isinstance(x, Q) and x.im == 0:
        x = x.re
    d = {"value": num(x)}
    if isinstance(x, (Q, Fr, int)) and not isinstance(x, bool):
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
    d = {"value": num(x), "exact": exact(x), "tag": tag, "tol": tol}
    if note:
        d["note"] = note
    return d


def words(t, tag=CALC, note=None):
    return dict({"text": t, "tag": tag}, **({"note": note} if note else {}))


def yes(b, tag=CALC, note=None):
    return words("yes" if b else "no", tag, note)


def table(what, columns, rows, tag=CALC, tol=1e-12, column_tags=None):
    d = {"what": what, "tag": tag, "tol": tol, "columns": columns, "rows": [[x if isinstance(x, str) else num(x) for x in r] for r in rows]}
    if column_tags is not None:
        assert len(column_tags) == len(columns)
        d["column_tags"] = list(column_tags)
    return d


def spinors(ends, names=None):
    """the ends of a process: for each one its pairs l and t, as decimals and as fractions"""
    out = []
    for i, (l, t) in enumerate(ends):
        d = {"name": names[i]} if names else {}
        d.update({"l": [num(x) for x in l], "t": [num(x) for x in t], "l_exact": [exact(x) for x in l], "t_exact": [exact(x) for x in t]})
        out.append(d)
    return out


def ends_from(whole):
    return [(pair(Q(*l[0]), Q(*l[1])), pair(Q(*t[0]), Q(*t[1]))) for l, t in whole]


# ------------------------------------------------------------------------------------------------ 1. the ladder of counts

# count: helicity, areas n/2, powers n/2 - 1, room 2 - n/2, energy power of the strongest act, mirror sign, strengths free at four ends
LADDER = {0: ("0", "0", "-1", "2", "-1", 1, 4), 1: ("1/2", "1/2", "-1/2", None, "-1/2", None, None), 2: ("1", "1", "0", "1", "-1", -1, 3),
          3: ("3/2", "3/2", "1/2", None, "-1/2", None, None), 4: ("2", "2", "1", "0", "-1", 1, 1), 5: ("5/2", "5/2", "3/2", None, "3/2", None, None),
          6: ("3", "3", "2", "-1", "2", -1, 0), 7: ("7/2", "7/2", "5/2", None, "5/2", None, None), 8: ("4", "4", "3", "-2", "3", 1, 0)}
LONG_RANGE = {0: "undecided", 1: "no", 2: "yes", 3: "no", 4: "yes", 5: "no", 6: "no", 7: "no", 8: "no"}
FAILS_FIRST = {0: "nothing", 1: "whole number of areas", 2: "nothing", 3: "whole number of areas", 4: "nothing", 5: "whole number of areas", 6: "balance at an angle",
               7: "whole number of areas", 8: "balance at an angle"}
READS = {0: "nothing", 1: "nothing", 2: "a plain number", 3: "half of energy and momentum", 4: "energy and momentum, once", 5: "nothing", 6: "nothing", 7: "nothing", 8: "nothing"}
VERDICT = {0: "Nothing limits it, because it reads nothing that has to balance. Whether one exists is open.",
           1: "An odd count changes the count of whatever takes it in. This is matter.",
           2: "Light. It reads a plain number: the charge.",
           3: "An odd count changes the count of whatever takes it in. Whether one exists is open. It would need gravity, and a twin for every particle.",
           4: "Gravity. It reads energy and momentum once, with one strength for everything.",
           5: "An odd count changes the count of whatever takes it in, and no act of this count reads anything.",
           6: "It would read energy and momentum twice. After two bodies deflect at an angle, only the strength zero is left.",
           7: "An odd count changes the count of whatever takes it in, and no act of this count reads anything.",
           8: "It would read energy and momentum three times. After two bodies deflect at an angle, only the strength zero is left."}
SEEN = {0: "none seen", 1: "electrons, neutrinos, quarks", 2: "light, gluons", 3: "none seen", 4: "gravity", 5: "none seen", 6: "none seen", 7: "none seen", 8: "none seen"}


def counts(T, four):
    T.head("The ladder of counts, 0 to 8")
    F = {"what": "One line for each count n. The count is twice the helicity. A quantum that leaves the count of its account as it was enters with n/2 areas and reads energy and momentum n/2 - 1 times."}
    acts = ce.reading_acts(8)
    for n, (h, k, p, room, faint, sign, free) in LADDER.items():
        whole = n % 2 == 0
        d = {"count": leaf(n, INPUT), "helicity": leaf(T.test(f"count {n}: helicity", Fr(h), lambda: Fr(n, 2)), CALC)}
        d["brackets"] = leaf(T.test(f"count {n}: areas in an act that leaves the account's count as it was, half the sum of (n, c, -c) for c = 0 and 2", (Fr(k),) * 2, lambda: tuple(ce.areas_of((n, c, -c)) for c in (0, 2)))[0])
        d["brackets_whole"] = yes(T.test(f"count {n}: is that a whole number?", whole, lambda: ce.areas_of((n, 1, -1)).denominator == 1))
        d["powers_read"] = leaf(T.test(f"count {n}: powers of energy and momentum, n/2 - 1", Fr(p), lambda: ce.powers_read(n)), note=None if n in (2, 4) else "the formula n/2 - 1; no act of this count reads that much")
        d["faint_power"] = leaf(T.test(f"count {n}: the weight of its strongest act goes like the energy of the quantum to this power (-1 is felt at any distance)", Fr(faint), lambda: ce.strongest(n, acts)))
        if whole:
            d["room"] = leaf(T.test(f"count {n}: degree left for the weight of (quantum + account -> quantum + account) after its three places are taken", Fr(room), lambda: Fr(ce.room(n))), note="less than zero: no weight fits")
            d["mirror_sign"] = leaf(T.test(f"count {n}: sign with which the mirror image of an account is read", sign, lambda: ce.mirror_sign(n)))
            d["free_strengths"] = leaf(T.test(f"count {n}: strengths left free by one meeting of two light-like particles that deflect at an angle", free, lambda: ce.free_strengths([four], n)))
        else:
            for x in ("room", "mirror_sign", "free_strengths"):
                d[x] = words("none", note="an odd count cannot leave the count of its account as it was")
        # the verdict follows from the numbers: a whole number of areas, and a strength left after a meeting at an angle; count 0 reads nothing
        T.test(f"count {n}: felt at any distance by accounts that stay what they are?", LONG_RANGE[n], lambda: "no" if not whole or ce.free_strengths([four], n) == 0 else "undecided" if ce.powers_read(n) < 0 else "yes")
        d.update({"long_range": words(LONG_RANGE[n]), "fails_first": words(FAILS_FIRST[n]), "reads": words(READS[n]), "verdict": words(VERDICT[n]), "seen_in_nature": words(SEEN[n], INPUT)})
        F[str(n)] = d
    T.test("all acts with counts up to 8: reading nothing, left, struck out", (54, 11, 159), lambda: (len(acts["reads nothing"]), len(acts["left"]), sum(len(acts[x]) for x in ("frame", "room", "passes", "chain"))), TWO)
    T.test("the 11 acts that read something: three of count 2, three of count 3, five of count 4", (3, 3, 5), lambda: tuple(sum(max(a) == n for a in acts["left"]) for n in (2, 3, 4)))
    F["acts"] = {"what": "All acts of three ends whose counts lie between -8 and 8 and add up to a positive even number.", "all": leaf(224), "read_nothing": leaf(54), "struck_out": leaf(159), "left": leaf(11),
                 "left_count_2": leaf(3), "left_count_3": leaf(3), "left_count_4": leaf(5), "by_rule": {k: leaf(len(acts[k])) for k in ("frame", "room", "passes", "chain")},
                 "list": table("the acts that read something: the three counts and the number of areas", ["count 1", "count 2", "count 3", "areas"], [[*a, sum(a) // 2] for a in sorted(acts["left"])])}
    return F


# ------------------------------------------------------------------------------------------------ 2. two particles deflect at an angle

R = math.sqrt
MISS = {30: (0, 0, Fr(1, 2), R(6) / 4), 45: (0, 0, R(2) / 2, R(3) / 2), 60: (0, 0, R(3) / 2, 3 * R(2) / 4), 90: (0, 0, Fr(1), R(6) / 2), 120: (0, 0, R(3) / 2, 3 * R(2) / 4), 180: (0, 0, 0, 0)}


def tensors(cosine, sine, m):
    """the same miss from the four-vectors themselves: all products of m components, in less out"""
    vectors = ((1, 0, 0, 1), (1, 0, 0, -1)), ((1, sine, 0, cosine), (1, -sine, 0, -cosine))
    index = [()]
    for _ in range(m):
        index = [i + (j,) for i in index for j in range(4)]
    total = lambda side: [sum(math.prod((p[j] for j in i), start=Fr(1)) for p in side) for i in index]
    a, b = total(vectors[0]), total(vectors[1])
    return sum((x - y) ** 2 for x, y in zip(a, b)), sum(x * x for x in a)


def deflection(T):
    T.head("Two particles of energy 1 meet head on and leave at an angle")
    F = {"what": "Each particle brings the product of n/2 - 1 of its four-vectors (1, direction), all with the same strength. The miss is the length of what comes in less what goes out, over the length of what comes in.",
         "formula": {"count_2": words("0"), "count_4": words("0"), "count_6": words("sin(theta)"), "count_8": words("sqrt(3/2) sin(theta)")}, "angles": {}}
    for deg, want in MISS.items():
        d = {"theta_deg": leaf(deg, INPUT)}
        for n, w in zip((2, 4, 6, 8), want):
            d[f"count_{n}"] = leaf(w if isinstance(w, (int, Fr)) else float(T.test(f"{deg} degrees, count {n}", w, lambda: ce.miss(deg, n), tol=1e-14)))
            if isinstance(w, (int, Fr)):
                T.test(f"{deg} degrees, count {n}", w, lambda: ce.miss(deg, n), tol=2e-15)
        F["angles"][str(deg)] = d
    c, s = Fr(3, 5), Fr(4, 5)
    for n, want in ((2, Fr(0)), (4, Fr(0)), (6, Fr(16, 25)), (8, Fr(24, 25))):
        T.test(f"cosine 3/5, sine 4/5, count {n}: square of the miss", want, lambda: ce.missing_square(c, n) / ce.arriving_square(c, n))
        T.test(f"      the same from all products of {n // 2 - 1} components of the four-vectors", want, lambda: (lambda x: x[0] / x[1])(tensors(c, s, n // 2 - 1)), TWO)
    F["at_3_4_5"] = {"cos_theta": leaf(c, INPUT), "sin_theta": leaf(s, INPUT), "count_6": leaf(s), "count_6_square": leaf(Fr(16, 25)), "count_8_square": leaf(Fr(24, 25))}
    T.test("count 6 at 60 degrees: the four ways a list of strengths can miss; the first is the list of equal strengths", (Fr(3, 2), Fr(13, 2), Fr(2), Fr(6)), lambda: ce.eigenvalues_of_the_miss(Fr(1, 2), 6))
    T.test("count 4 at 60 degrees: the same; equal strengths miss by nothing, every other list misses", (Fr(0), Fr(4), Fr(1), Fr(3)), lambda: ce.eigenvalues_of_the_miss(Fr(1, 2), 4))
    F["best_strengths"] = words("equal strengths", note="no other list of four strengths of the same size misses by less, at any angle and any even count from 4 on")
    def check_angles_best():
        worst = 0
        for n in (4, 6, 8, 10):
            for c in [Fr(i, 20) for i in range(-19, 20)]:
                e = ce.eigenvalues_of_the_miss(c, n)
                worst += not (e[0] == min(e) and (e[0] == 0) == (n == 4))
        return worst
    T.test("39 angles, counts 4 to 10: cases in which equal strengths are not the best list, or miss by nothing at count 6 and above", 0, check_angles_best)
    T.note("equal_strengths_are_best", "At every angle no list of four strengths misses by less than equal strengths. The least miss is zero for count 4 and more than zero for counts 6, 8 and 10.", 4 * 39)
    F["curve"] = table("the miss for equal strengths against the angle", ["theta_deg", "count 2", "count 4", "count 6", "count 8"], [[d, 0, 0, abs(math.sin(math.radians(d))) if d % 180 else 0, R(1.5) * abs(math.sin(math.radians(d))) if d % 180 else 0] for d in range(0, 181, 5)], column_tags=[INPUT, CALC, CALC, CALC, CALC])
    return F


# ------------------------------------------------------------------------------------------------ 3. ends in general position

FIRST = [(((-1, 0), (-1, 1)), ((-2, 1), (1, -1))), (((-1, 1), (1, 0)), ((2, 2), (2, 1))), (((1, 1), (-2, -1)), ((0, -2), (0, 1))), (((0, 2), (1, 0)), ((0, -2), (0, 0))),
         (((-2, 1), (1, 1)), ((1, 0), (-1, 1))), (((2, 0), (1, 1)), ((-1, 0), (2, 1)))]          # small whole numbers, chosen so that no two ends are parallel
WAYS = {4: (3, 1, 0, 0), 5: (4, 1, 0, 0), 6: (5, 2, 0, 0), 7: (6, 3, 0, 0), 8: (7, 4, 0, 0)}


def drawn(r, n, size=5):
    """a random process with n ends in general position, in whole numbers"""
    while True:
        g = lambda: Q(r.randint(-size, size), r.randint(-size, size))
        ends = ce.with_last_two([((g(), g()), (g(), g())) for _ in range(n - 2)])
        if ce.in_general_position(ends):
            return ends


def conserved(T):
    T.head("How many strengths stay free: 4 to 8 light-like ends in general position")
    F = {"what": "One strength for each end. The number of lists that satisfy the sum over the ends of strength x (energy and momentum) taken n/2 - 1 times = 0, for every direction the quantum can come from.",
         "one_process": {}, "every_process": {}}
    K = {"what": "Every set of ends behind a number of this file. Each end is two pairs of complex numbers, l and t; its energy and momentum are the table l t. All ends are listed as coming in. *_exact are the same numbers as fractions.", "tag": INPUT, "ends": {}}
    r = random.Random(SEED)
    for n, want in WAYS.items():
        ends = ce.with_last_two(ends_from(FIRST[:n - 2]))
        T.test(f"{n} ends: energy and momentum add up to zero, and no two ends are parallel", (True, True), lambda: (ce.closes(ends), ce.in_general_position(ends)))
        got = T.test(f"{n} ends: free strengths for counts 2, 4, 6, 8 in this one process", want, lambda: tuple(ce.free_strengths([ends], c) for c in (2, 4, 6, 8)), TWO)
        F["one_process"][str(n)] = {f"count_{c}": leaf(g) for c, g in zip((2, 4, 6, 8), got)}
        K["ends"][str(n)] = spinors(ends)
        many = [ends] + [drawn(r, n) for _ in range(3)]
        got = T.test(f"{n} ends: the same for one list that has to do in four processes with the same ends", (n - 1, 1, 0, 0), lambda: tuple(ce.free_strengths(many, c) for c in (2, 4, 6, 8)))
        F["every_process"][str(n)] = {f"count_{c}": leaf(g) for c, g in zip((2, 4, 6, 8), got)}
        T.test(f"{n} ends: at count 4 that list is equal strengths", True, lambda: (lambda b: len(b) == 1 and all(x == b[0][0] and x != 0 for x in b[0]))(ce.ways(many, 1, 1)))
    for n, want in ((9, 0), (10, 1)):
        ends = drawn(r, n)
        got = T.test(f"{n} ends: free strengths for count 6 in one process", want, lambda: ce.free_strengths([ends], 6))
        F["one_process"][str(n)] = {"count_6": leaf(got)}
    ten = [drawn(r, 10) for _ in range(2)]
    F["every_process"]["10"] = {"count_6": leaf(T.test("10 ends, count 6: one list that has to do in two processes", 0, lambda: ce.free_strengths(ten, 6)))}
    F["note_on_many_ends"] = words("With six or more ends a single process lets unequal lists pass at count 4, and with ten or more ends one list at count 6. A strength belongs to a kind of particle and is the same in every process. Then only equal strengths are left at count 4, and none at count 6.")
    T.test("60 random processes with 4 ends: how many do not give 4, 3, 1, 0, 0 for counts 0, 2, 4, 6, 8", 0, lambda: sum(1 for _ in range(60) for e in [drawn(r, 4)] if tuple(ce.free_strengths([e], c) for c in (0, 2, 4, 6, 8)) != (4, 3, 1, 0, 0)))
    T.note("four_ends", "Four light-like ends in general position leave 4, 3, 1, 0, 0 strengths free for the counts 0, 2, 4, 6, 8.", 60)
    T.test("half of energy and momentum, one pair l, at four ends (count 3)", 2, lambda: len(ce.ways([ce.with_last_two(ends_from(FIRST[:2]))], 1, 0)))
    F["half_at_four_ends"] = leaf(2, note="count 3 reads one pair l: half of energy and momentum")
    # Degenerate Veronese locus: non-parallel spinors and nonzero partial determinants drop rank already at r = 5, 6, 10
    v5, v6, v10 = (1, -1, -3, 5, -2), (1, -4, 9, -13, 10, -3), (2, -5, 10, -17, 26, -37, 50, -75, 72, -26)
    def check_veronese(weights):
        ends = ce.veronese_ends(weights)
        assert ce.closes(ends) and ce.in_general_position(ends)
        for sz in range(2, len(weights) - 1):
            for J in ce.itertools.combinations(range(len(weights)), sz):
                assert ce.determinant(ce.total([ends[i] for i in J])) != 0
        return (ce.free_strengths([ends], 4), ce.free_strengths([ends], 6))
    d5 = T.test("5-end Veronese rank-drop record (non-parallel, all 20 partial dets nonzero): (dim V1, dim V2)", (2, 0), lambda: check_veronese(v5), WRONG)
    d6 = T.test("6-end Veronese rank-drop record (non-parallel, all 50 partial dets nonzero): (dim V1, dim V2)", (3, 1), lambda: check_veronese(v6), WRONG)
    d10 = T.test("10-end Veronese rank-drop record (non-parallel, all 1002 partial dets nonzero): (dim V1, dim V2)", (7, 5), lambda: check_veronese(v10), WRONG)
    F["veronese_rank_drop"] = {"what": "Explicit closed records (starting at r = 5, plus r = 6 and r = 10) with pairwise distinct non-parallel spinors and all partial determinants nonzero that drop monomial rank because l_i and t_i are collinear; generic maximal rank is a Zariski-open condition.",
                               "ends_5_count_4": leaf(d5[0]), "ends_5_count_6": leaf(d5[1]),
                               "ends_6_count_4": leaf(d6[0]), "ends_6_count_6": leaf(d6[1]),
                               "ends_10_count_4": leaf(d10[0]), "ends_10_count_6": leaf(d10[1])}
    return F, K


# ------------------------------------------------------------------------------------------------ 4. one more, very faint quantum

def faint(T, K):
    T.head("One more, very faint quantum: does the answer depend on the arbitrary reference?")
    z = Q(Fr(3, 10), Fr(4, 10))
    four = ce.head_on(z)
    q = ce.direction(Q(Fr(1, 3), Fr(2, 3)))
    refs = [pair(1, 0), pair(0, 1), pair(1, 1)]
    T.test("the meeting with cosine 3/5: energies and directions", ((1, 0, 0, 1), (1, 0, 0, -1), (-1, Fr(-12, 25), Fr(-16, 25), Fr(-3, 5)), (-1, Fr(12, 25), Fr(16, 25), Fr(3, 5))), lambda: tuple(ce.four_vector(e) for e in four))
    K["deflected"] = {"what": "Two particles of energy 1 come in along the axis and go out with cosine 3/5 to it, at an azimuth with cosine 3/5 and sine 4/5.", "direction_number": pair_leaf(z, INPUT, note="tan(theta/2) times the phase of the azimuth"),
                      "ends": spinors(four, ["in, up the axis", "in, down the axis", "out", "out, opposite"])}
    K["faint"] = {"what": "The faint quantum and three references, pairs t that may be chosen freely.", "quantum": spinors([q])[0], "references": [[num(x) for x in p] for p in refs]}
    F = {"what": "Positive-helicity (+n) soft factor with dotted reference spinors (poles at [q,a] = 0, D1 weight t^(+n), anti-holomorphic soft scaling eps^(-n/2-1), physical scaling E_q^(-1)), plus negative-helicity (-n) dual factor with undotted references (poles at <q,a> = 0, D1 weight t^(-n)). If the reference shows, the strengths fail conservation (*).",
         "strengths": words("those of the ends as listed, all coming in: an end that goes out counts with the mirror sign")}
    one = Fr(1)
    tip = Fr(101, 100)
    cases = {"count_2_charges": (2, (1, -1, -1, 1), True, "charges 1 and -1 before and after"), "count_2_lost": (2, (1, -1, -1, 2), False, "a charge that is not conserved"),
             "count_4_equal": (4, (1, 1, 1, 1), True, "one strength for all"), "count_4_tipped": (4, (tip, one, tip, one), False, "one strength is one percent larger"),
             "count_6_equal": (6, (1, 1, -1, -1), False, "equal strengths"), "count_8_equal": (8, (1, 1, 1, 1), False, "equal strengths")}
    for name, (n, g, free, text) in cases.items():
        values = [ce.faint_sum(four, g, q, x, n) for x in refs]
        T.test(f"count +{n}, {text}: the same for three dotted references?", free, lambda: values[0] == values[1] == values[2])
        T.test("      and the sum (*) vanishes for every pair of directions?", free, lambda: all(ce.not_conserved(four, g, pair(*y), pair(*b), n) == 0 for y in ((1, 0), (0, 1), (1, 1), (1, 2), (2, 1)) for b in ((1, 0), (0, 1), (1, 1), (1, 3), (3, 1))), TWO)
        F[name] = {"what": text, "tag": INPUT, "strengths": [num(Fr(x)) for x in g], "reference_1": pair_leaf(values[0]), "reference_2": pair_leaf(values[1]), "reference_3": pair_leaf(values[2]), "reference_shows": yes(not free)}
    # Explicit D1 little-group scaling, single-spinor soft scaling, and physical 1/E_q scaling checks for both +n and -n helicities
    def scale_q(ql_mul, qt_mul):
        return (ce.scaled(Q.of(ql_mul), q[0]), ce.scaled(Q.of(qt_mul), q[1]))
    pos_d1 = T.test("positive helicity (+2, +4): D1 scaling under (l_q, t_q) -> (2 l_q, 1/2 t_q)", (Q(4), Q(16)),
                    lambda: tuple(ce.faint_sum(four, g, scale_q(2, Fr(1, 2)), refs[0], n) / ce.faint_sum(four, g, q, refs[0], n) for n, g in ((2, (1, -1, -1, 1)), (4, (1, 1, 1, 1)))))
    pos_ah = T.test("positive helicity (+2, +4): anti-holomorphic pole scaling t_q -> 1/2 t_q", (Q(4), Q(8)),
                    lambda: tuple(ce.faint_sum(four, g, scale_q(1, Fr(1, 2)), refs[0], n) / ce.faint_sum(four, g, q, refs[0], n) for n, g in ((2, (1, -1, -1, 1)), (4, (1, 1, 1, 1)))))
    pos_phys = T.test("positive helicity (+2, +4): physical soft scaling (l_q, t_q) -> 1/2 (l_q, t_q)", (Q(4), Q(4)),
                      lambda: tuple(ce.faint_sum(four, g, scale_q(Fr(1, 2), Fr(1, 2)), refs[0], n) / ce.faint_sum(four, g, q, refs[0], n) for n, g in ((2, (1, -1, -1, 1)), (4, (1, 1, 1, 1)))))
    neg_d1 = T.test("negative helicity (-2, -4): D1 scaling under (l_q, t_q) -> (2 l_q, 1/2 t_q)", (Q(Fr(1, 4)), Q(Fr(1, 16))),
                    lambda: tuple(ce.faint_sum_negative(four, g, scale_q(2, Fr(1, 2)), refs[0], n) / ce.faint_sum_negative(four, g, q, refs[0], n) for n, g in ((2, (1, -1, -1, 1)), (4, (1, 1, 1, 1)))))
    neg_hol = T.test("negative helicity (-2, -4): holomorphic pole scaling l_q -> 1/2 l_q", (Q(4), Q(8)),
                     lambda: tuple(ce.faint_sum_negative(four, g, scale_q(Fr(1, 2), 1), refs[0], n) / ce.faint_sum_negative(four, g, q, refs[0], n) for n, g in ((2, (1, -1, -1, 1)), (4, (1, 1, 1, 1)))))
    neg_phys = T.test("negative helicity (-2, -4): physical soft scaling (l_q, t_q) -> 1/2 (l_q, t_q)", (Q(4), Q(4)),
                      lambda: tuple(ce.faint_sum_negative(four, g, scale_q(Fr(1, 2), Fr(1, 2)), refs[0], n) / ce.faint_sum_negative(four, g, q, refs[0], n) for n, g in ((2, (1, -1, -1, 1)), (4, (1, 1, 1, 1)))))
    neg_sec = {"what": "Negative-helicity (-n) dual soft sums with undotted reference spinors (poles at <q,a> = 0, D1 weight t^(-n))."}
    for name in ("count_2_charges", "count_2_lost", "count_4_equal", "count_4_tipped"):
        n, g, free, text = cases[name]
        nvals = [ce.faint_sum_negative(four, g, q, x, n) for x in refs]
        T.test(f"count -{n}, {text}: the same for three undotted references?", free, lambda: nvals[0] == nvals[1] == nvals[2])
        neg_sec[name] = {"what": text, "reference_1": pair_leaf(nvals[0]), "reference_2": pair_leaf(nvals[1]), "reference_3": pair_leaf(nvals[2]), "reference_shows": yes(not free)}
    F["scaling"] = {"what": "Exact scaling ratios for count +2, +4 and -2, -4 under D1 little-group (t = 2), pole-side spinor halving, and physical energy quartering (both spinors halved).",
                    "pos_d1_count_2": leaf(pos_d1[0]), "pos_d1_count_4": leaf(pos_d1[1]), "pos_pole_half_count_2": leaf(pos_ah[0]), "pos_pole_half_count_4": leaf(pos_ah[1]),
                    "neg_d1_count_2": leaf(neg_d1[0]), "neg_d1_count_4": leaf(neg_d1[1]), "neg_pole_half_count_2": leaf(neg_hol[0]), "neg_pole_half_count_4": leaf(neg_hol[1]),
                    "physical_quarter_energy_ratio": leaf(pos_phys[0])}
    F["negative_helicity"] = neg_sec
    def check_random_faint():
        r = random.Random(SEED + 1)
        bad = tried = 0
        for n in (4, 5, 6, 7, 8):
            for _ in range(12):
                ends = drawn(r, n, 3)
                k = (Q(r.randint(1, 5), r.randint(1, 5)), Q(r.randint(1, 5), r.randint(-5, -1)))
                faintq = (k, (Q(r.randint(1, 5), r.randint(1, 5)), Q(r.randint(1, 5), r.randint(-5, -1))))
                x = [pair(Q(r.randint(1, 9), r.randint(1, 9)), Q(r.randint(1, 9), r.randint(-9, -1))) for _ in range(2)]
                if any(area(k, l) == 0 or area(faintq[1], t) == 0 for l, t in ends) or any(area(faintq[1], y) == 0 for y in x):
                    continue
                charge = [r.randint(-4, 4) for _ in range(n - 1)]
                for c, g, want in ((2, charge + [-sum(charge)], True), (2, charge + [1 - sum(charge)], False), (4, [1] * n, True), (4, [2] + [1] * (n - 1), False), (6, [1] * n, False), (8, [1] * n, False)):
                    tried += 1
                    bad += (ce.faint_sum(ends, g, faintq, x[0], c) == ce.faint_sum(ends, g, faintq, x[1], c)) != want
        return tried, bad
    tried, _ = T.test("positive-helicity (+n) random cases with 4 to 8 ends: (cases tested, exceptions) for count 2 conserved, count 4 equal, 6 and 8 failing", (348, 0), check_random_faint)
    T.note("references", "Positive-helicity (+n) soft reference independence with dotted reference spinors across 4 to 8 ends: drops out iff charge conserved at count 2 and equal strengths at count 4; shows at counts 6 and 8.", tried)
    def check_random_faint_negative():
        r = random.Random(SEED + 11)
        bad = tried_neg = 0
        for n in (4, 5, 6, 7, 8):
            done = 0
            while done < 12:
                ends = drawn(r, n, 3)
                k = (Q(r.randint(1, 5), r.randint(1, 5)), Q(r.randint(1, 5), r.randint(-5, -1)))
                faintq = (k, (Q(r.randint(1, 5), r.randint(1, 5)), Q(r.randint(1, 5), r.randint(-5, -1))))
                x = [pair(Q(r.randint(1, 9), r.randint(1, 9)), Q(r.randint(1, 9), r.randint(-9, -1))) for _ in range(2)]
                if any(area(k, l) == 0 or area(faintq[1], t) == 0 for l, t in ends) or any(area(k, y) == 0 for y in x):
                    continue
                done += 1
                charge = [r.randint(-4, 4) for _ in range(n - 1)]
                for c, g, want in ((2, charge + [-sum(charge)], True), (2, charge + [1 - sum(charge)], False), (4, [1] * n, True), (4, [2] + [1] * (n - 1), False), (6, [1] * n, False), (8, [1] * n, False)):
                    tried_neg += 1
                    bad += (ce.faint_sum_negative(ends, g, faintq, x[0], c) == ce.faint_sum_negative(ends, g, faintq, x[1], c)) != want
        return tried_neg, bad
    tried_neg, _ = T.test("negative-helicity (-n) random cases with 4 to 8 ends: (cases tested, exceptions) with undotted references", (360, 0), check_random_faint_negative)
    T.note("references_negative", "Negative-helicity (-n) soft reference independence with undotted reference spinors across 4 to 8 ends and counts 2, 4, 6, 8.", tried_neg)
    return F, four


# ------------------------------------------------------------------------------------------------ 5. the mirror

def mirror(T):
    T.head("A thing and its mirror image")
    F = {"what": "The same act, read from its other end. Under the unified graded crossing and slot-symmetric conjugation law, a particle and its mirror image carry soft strengths g and (-1)^(n/2) g for both bosonic and fermionic accounts."}
    r = random.Random(SEED + 2)
    g = lambda: Q(r.randint(-9, 9) or 1, r.randint(-9, 9) or 1)
    for n, sign in ((2, -1), (4, 1), (6, -1), (8, 1)):
        def check_mirror(n=n, sign=sign):
            bad = 0
            for c in range(-n // 2, n // 2 + 1):
                for _ in range(4):
                    e, q, o = (((g(), g()), (g(), g())) for _ in range(3))
                    s = g()
                    bad += ce.takes_in(s, n, c, e, q, o) != ce.takes_in(sign * s, n, -c, o, q, e)
                    bad += ce.takes_in(s, n, c, e, q, o) == ce.takes_in(-sign * s, n, -c, o, q, e)
            return bad
        T.test(f"count {n}: random acts whose other end is not read with the sign {sign:+d}, or is read with the other sign too", 0, check_mirror)
        both = T.test(f"count {n}: a charge 1 and its mirror image together", 1 + sign, lambda: 1 + ce.mirror_sign(n))
        F[f"count_{n}"] = {"sign": leaf(sign), "charge_and_mirror": leaf(both)}
    T.test("odd preserving count (0, 3, 0): act, takes_in, and takes_in_mirror all agree on 0", (Q(0), Q(0), Q(0)),
           lambda: (lambda e: (ce.act(1, (0, 3, 0), (e["f"][0], e["p"][0], e["n"][0])), ce.takes_in(1, 3, 0, e["f"], e["p"], e["n"]), ce.takes_in_mirror(1, 3, 0, e["f"], e["p"], e["n"])))(ce.chart(1, 1, 1, 1)))
    gv = T.test("unified graded crossing, slot-symmetric conjugation, (3,0,1)<->(3,1,0) relabeling, 504 Theorem 3.6 triples, Count-3 SUSY, h=1,2 cuts, and 180 six-branch factorizations: failures",
                (0, 0, 504, 0, 0, Q(Fr(5, 6)), Q(Fr(25, 36)), 0, 180, 0),
                lambda: (lambda d: (d["relabel_failures"], d["mirror_failures"], d["thm36_count"], d["thm36_failures"], d["susy_failures"], d["h1_s_residue"], d["h2_s_residue"], d["h_failures"], d["branch_count"], d["branch_failures"]))(ce.graded_sew_verify()),
                TWO)
    F["graded_crossing"] = {
        "what": "Exact verification of the unified pure-real graded crossing, slot-symmetric conjugation g_tilde = (-1)^K conj(g), and pole-sewing law sigma(c_M) = (-1)^(c_M(c_M-1)/2).",
        "relabel_301_310_failures": leaf(gv[0]),
        "theorem_3_6_triples": leaf(gv[2]),
        "h1_s_residue": leaf(gv[5]),
        "h2_s_residue": leaf(gv[6]),
        "six_branch_checks": leaf(gv[8]),
    }
    T.note("mirror", "An act read from its other end has the strength times (-1)^(n/2) (bracket reversal checks; unified graded crossing verified separately).", 4 * sum(2 * (n // 2) + 1 for n in (2, 4, 6, 8)))
    return F


# ------------------------------------------------------------------------------------------------ 6. one strength for everything

def equal_strength(T):
    T.head("One strength for everything that exchanges anything")
    F = {"what": "Count 4. Strength x (energy, momentum) has to add up before and after every exchange. The heavy body has mass 7, the light one mass 1, the speed of light is 1.",
         "kinds": {"hammer_mass": leaf(7, INPUT), "feather_mass": leaf(1, INPUT)}}
    H, L = ce.light_on_body(7, 7), ce.light_on_body(1, 1)
    B = ce.bodies_meet(7, 1, Fr(12, 5), Fr(3, 5), Fr(4, 5))
    T.test("light of energy 7 meets the heavy body and leaves at a right angle with energy", Fr(7, 2), lambda: H[1][1][0])
    T.test("light of energy 1 meets the light body and leaves at a right angle with energy", Fr(1, 2), lambda: L[1][1][0])
    T.test("the two bodies meet head on with momentum 12/5: their energies", (Fr(37, 5), Fr(13, 5)), lambda: (B[0][0][0], B[0][1][0]))
    for name, (a, b), masses in (("hammer and light", H, (49, 0)), ("feather and light", L, (1, 0)), ("hammer and feather", B, (49, 1))):
        T.test(f"{name}: energy and momentum balance, and the masses are the same before and after", (True, masses, masses), lambda: (all(sum(p[i] for p in a) == sum(p[i] for p in b) for i in range(4)), tuple(ce.mass2(p) for p in a), tuple(ce.mass2(p) for p in b)))
    v = lambda ps: [[num(x) for x in p] for p in ps]
    F["exchanges"] = {"what": "(energy, x, y, z) of both partners before and after", "tag": CALC, "tol": 1e-12, "hammer_and_light": {"before": v(H[0]), "after": v(H[1])}, "feather_and_light": {"before": v(L[0]), "after": v(L[1])},
                      "hammer_and_feather": {"before": v(B[0]), "after": v(B[1])}}
    z = Q(Fr(3, 10), Fr(4, 10))
    G = [tuple(x.re for x in ce.four_vector(e)) for e in ce.head_on(z)]
    G = (G[:2], [tuple(-x for x in p) for p in G[2:]])
    kinds = ["hammer", "feather", "light", "gravity's quantum"]
    web = [(("hammer", "light"), *H), (("feather", "light"), *L), (("light", "gravity's quantum"), *G)]
    linked = T.test("hammer, feather, light and gravity's quantum, linked by three exchanges: strengths left free", 1, lambda: len(ce.free_in_web(kinds, web)))
    T.test("      and the one list is equal strengths", True, lambda: (lambda b: all(x == b[0][0] != 0 for x in b[0]))(ce.free_in_web(kinds, web)))
    apart = T.test("the feather exchanges nothing with the others: strengths left free", 2, lambda: len(ce.free_in_web(kinds, [web[0], web[2]])))
    F["free_strengths"] = {"all_linked": leaf(linked), "feather_not_linked": leaf(apart)}
    F["bodies"] = {"what": "Four ends with mass at an interior deflection angle (0 < theta < pi): per-leg strengths left free. Backscatter (theta = pi) is also recorded as an endpoint exception."}
    for n, want in ((2, 3), (4, 1), (6, 0)):
        F["bodies"][f"count_{n}"] = leaf(T.test(f"bodies with mass, interior deflection, count {n}: strengths left free (hammer and feather; hammer and light)", (want, want), lambda: (ce.free_for_bodies(*B, n // 2 - 1), ce.free_for_bodies(*H, n // 2 - 1)))[0])
    back_eq = ce.bodies_meet(4, 4, 3, -1, 0)
    back_uneq = ce.bodies_meet(7, 1, Fr(12, 5), -1, 0)
    be_dims = T.test("exact backscatter (theta = pi), equal masses (m = 4, p = 3): per-leg nullities at counts 2, 4, 6", (3, 2, 2), lambda: tuple(ce.free_for_bodies(*back_eq, m) for m in (0, 1, 2)), WRONG)
    bu_dims = T.test("exact backscatter (theta = pi), unequal masses (m = 7, 1): per-leg nullities at counts 2, 4, 6", (3, 2, 1), lambda: tuple(ce.free_for_bodies(*back_uneq, m) for m in (0, 1, 2)), WRONG)
    F["bodies"]["backscatter_equal_mass"] = {"count_2": leaf(be_dims[0]), "count_4": leaf(be_dims[1]), "count_6": leaf(be_dims[2])}
    F["bodies"]["backscatter_unequal_mass"] = {"count_2": leaf(bu_dims[0]), "count_4": leaf(bu_dims[1]), "count_6": leaf(bu_dims[2])}
    F["tipped"] = {"what": "Two light-like particles of energy 1 meet head on. One of them has the strength 1 + delta, before and after. The miss is the length of the energy and momentum that do not add up: 2 |delta| sin(theta/2).", "formula": words("2 |delta| sin(theta/2)"),
                   "delta": leaf(Fr(1, 100), INPUT)}
    for deg, want in ((60, Fr(1, 100)), (90, R(2) / 100), (180, Fr(1, 50))):
        got = T.test(f"one strength one percent larger, {deg} degrees", want, lambda: ce.tipped(deg, 0.01), tol=1e-14)
        T.test("      the same from the four-vectors", want, lambda: R(max(ce.missing_square(ce.cosine_of(deg), 4, (Fr(101, 100), 1, Fr(101, 100), 1)), 0)), TWO, tol=1e-12)
        F["tipped"][f"deg_{deg}"] = leaf(want if isinstance(want, Fr) else got)
    tip = Fr(1, 100)
    F["tipped"]["hammer_and_light"] = {"what": "the hammer one percent stronger, light of energy 7 at a right angle: (energy, x, y, z) that do not add up", "tag": CALC, "tol": 1e-12,
                                       "missing": [num(x) for x in T.test("hammer one percent stronger, light at a right angle: what is missing", (Fr(-7, 200), Fr(7, 200), 0, Fr(-7, 100)), lambda: tuple(tip * (a - b) for a, b in zip(H[0][0], H[1][0])))]}
    F["tipped"]["curve"] = table("miss against the angle for three tips", ["theta_deg", "delta 0.01", "delta 0.05", "delta -0.2"], [[d, *(ce.tipped(d, x) for x in (0.01, 0.05, -0.2))] for d in range(0, 181, 15)], column_tags=[INPUT, CALC, CALC, CALC])
    return F


# ------------------------------------------------------------------------------------------------ 7. quanta that act on their own kind

def self_action(T, four):
    T.head("Quanta that act on their own kind")
    F = {"what": "Four quanta of one kind of helicity, at lowest order. Finitely many kinds, both hands, an act with the hands reversed has the conjugate strength, every kind in the middle counts positively.", "counts": {}}
    solvable = {0: False, 1: True, 2: True, 3: False, 4: False}
    for h in range(5):
        # S of a pair with itself is a sum of squares. The relation allows S > 0 only for helicity 1 (S = T - U) and 2 (S = T = U).
        n = 2 * h
        ok = T.test(f"count {n}: can quanta of this count act on one another at all?", solvable[h], lambda: any(ce.own_relations(h, 1, a, b) for a in (-1, 0, 1, 2) for b in (-1, 0, 1, 2)))
        own = T.test(f"count {n}: may a kind act on itself? Exchanging two like quanta must not change the sign", h % 2 == 0, lambda: (-1) ** h == 1)
        F["counts"][str(n)] = {"balances": yes(ok), "source_of_its_own_kind": yes(own), "both": yes(ok and own)}
    F["counts_that_balance"] = words("2 and 4")
    F["count_with_both"] = leaf(4)
    one = [[[Fr(5)]]]
    T.test("one kind with strength 5 at count 4 passes, at counts 0, 2, 6, 8 it does not", (True, False, False, False, False), lambda: (ce.own_ledger_closes(2, one), *(ce.own_ledger_closes(h, one) for h in (0, 1, 3, 4))))
    T.test("count 2 with two kinds: of 80 tables of whole numbers up to 4, those that pass", 0, lambda: sum(ce.own_ledger_closes(1, [[[0, 0], [x, y]], [[-x, -y], [0, 0]]]) for x in range(-4, 5) for y in range(-4, 5) if (x, y) != (0, 0)))
    T.test("count 2 with three kinds and the strengths of the turns in space passes; no kind acts on itself", (True, True), lambda: (lambda t: (ce.own_ledger_closes(1, t), all(t[a][a][a] == 0 for a in range(3))))(ce.turning_table()))
    tried, closed, compact, split, degenerate = T.test("count 2 with three kinds over {-1,0,1}: full Killing matrix classification (tried, pass, compact so(3), split sl(2,R), degenerate)", (19682, 20, 2, 18, 0), ce.classify_tables_of_three, TWO)
    sl2 = ce.table_of_three(((1, 0, 0), (0, 1, 0), (0, 0, -1)))
    T.test("non-compact real witness diag(1,1,-1): passes S = T - U with Killing diagonal (2, 2, -2), det(B) = -8, trace +2", (True, (2, 2, -2), -8, 2),
           lambda: (lambda B: (ce.own_ledger_closes(1, sl2), tuple(B[i][i] for i in range(3)), ce.det3(B), sum(B[i][i] for i in range(3))))(ce.killing_matrix(sl2)), WRONG)
    sl2_offdiag_M = ((1, 0, 0), (0, 0, 1), (0, 1, 0))
    sl2_offdiag = ce.table_of_three(sl2_offdiag_M)
    T.test("off-diagonal split sl(2,R) witness M=[[1,0,0],[0,0,1],[0,1,0]]: diagonal (2,0,0) yet full Killing det = -8, trace = +2, rank(M) = 3",
           (True, (2, 0, 0), -8, 2, 3),
           lambda: (lambda B: (ce.own_ledger_closes(1, sl2_offdiag), tuple(B[i][i] for i in range(3)), ce.det3(B), sum(B[i][i] for i in range(3)), ce.rank(sl2_offdiag_M)))(ce.killing_matrix(sl2_offdiag)), WRONG)
    F["kinds_needed"] = {"count_2": leaf(3), "count_4": leaf(1)}
    F["tables_of_three_kinds"] = {
        "tried": leaf(tried), "pass": leaf(closed), "unitary_so3": leaf(closed, note="all 20 closing tables rotate explicitly by exact Gaussian-rational U in U(3) to a unit phase times compact so(3) epsilon_{abc}"),
        "compact_so3": leaf(compact), "split_sl2r": leaf(split), "degenerate_solvable": leaf(degenerate),
        "positive_killing_entry": leaf(split), "killing_det": leaf(-8),
        "compact_trace": leaf(-6), "split_trace": leaf(2),
    }
    F["light_on_light"] = leaf(T.test("one quantum of light: its strength on its own kind, which has to be minus itself", 0, lambda: next(x for x in (0, 1) if x == -x)))
    turns = (((0, Fr(1, 2)), (Fr(1, 2), 0)), ((0, Q(0, Fr(-1, 2))), (Q(0, Fr(1, 2)), 0)), ((Fr(1, 2), 0), (0, Fr(-1, 2))))
    times = lambda A, B: [[sum((Q.of(A[i][k]) * B[k][j] for k in (0, 1)), Q(0)) for j in (0, 1)] for i in (0, 1)]
    ab, ba = times(turns[0], turns[1]), times(turns[1], turns[0])
    T.test("two weak quanta on an account of two labels, first label: one order, the other order, their difference", (Q(0, Fr(1, 4)), Q(0, Fr(-1, 4)), Q(0, Fr(1, 2))), lambda: (ab[0][0], ba[0][0], ab[0][0] - ba[0][0]))
    T.test("      the difference is i times the third quantum", True, lambda: all(ab[i][j] - ba[i][j] == Q(0, 1) * turns[2][i][j] for i in (0, 1) for j in (0, 1)))
    F["order"] = {"what": "Count 2. What passes between two quanta is the one order less the other order. For two weak quanta on an account with two labels, first label; and for light on a charge 2 and then a charge 3.",
                  "one_then_the_other": pair_leaf(Q(0, Fr(1, 4))), "the_other_then_one": pair_leaf(Q(0, Fr(-1, 4))), "difference": pair_leaf(Q(0, Fr(1, 2))), "difference_for_light": leaf(T.test("light: 2 x 3 - 3 x 2", 0, lambda: 2 * 3 - 3 * 2))}
    # the weight of four quanta, for two of energy 1 each that meet head on; T and U are the sums over what stands in between
    F["weights"] = {"what": "Size of the weight of four quanta, two of energy 1 of one hand coming in head on, at the angle theta. Count 4 with strength 1: 16/sin(theta)^2. Count 2 for one order of the labels: 2/(1 - cos(theta)); for the other order 2/(1 + cos(theta)); light: 0.",
                    "formula_count_4": words("16/sin(theta)^2"), "formula_count_2": words("2/(1 - cos(theta))"), "at_3_4_5": {}}
    ends = list(four)
    s, t, u, _ = ce.invariants(ends)
    T.test("invariants at cosine 3/5: the size of <12>[12], and <14>[14], <13>[13] over it: -(1 + 3/5)/2 and -(1 - 3/5)/2", (Fr(4), Fr(-4, 5), Fr(-1, 5)), lambda: (abs(s.re), (t / s).re, (u / s).re))
    T.test("count 4, one kind with strength 1, cosine 3/5: square of the size of the weight, (16/sin^2)^2", Fr(625), lambda: ce.own_size_square(2, ends))
    T.test("count 2, one order of the labels, cosine 3/5: square of the size, (2/(1 - 3/5))^2", Fr(25), lambda: ce.own_size_square(1, ends, T=0, U=1))
    T.test("count 2, the other order: square of the size, (2/(1 + 3/5))^2", Fr(25, 16), lambda: ce.own_size_square(1, ends, T=1, U=0))
    T.test("light: nothing stands in between, so the weight is", 0, lambda: ce.own_weight(1, ends, T=0, U=0))
    F["weights"]["at_3_4_5"] = {"count_4": leaf(25), "count_2_one_order": leaf(5), "count_2_other_order": leaf(Fr(5, 4)), "light": leaf(0)}
    for deg, a, b in ((60, Fr(64, 3), Fr(4)), (90, Fr(16), Fr(2))):
        c = ce.cosine_of(deg)
        F["weights"][f"deg_{deg}"] = {
            "count_4": leaf(T.test(f"count 4 at {deg} degrees (angular formula)", a, lambda: 16 / (1 - c * c))),
            "count_2_one_order": leaf(T.test(f"count 2 at {deg} degrees (angular formula)", b, lambda: Fr(2) / (1 - c))),
        }
    ends_90 = ce.head_on(Q(1))
    T.test("count 4 and count 2 at 90 degrees directly from spinors head_on(1): squared sizes (16^2, 2^2)", (Fr(256), Fr(4)),
           lambda: (ce.own_size_square(2, ends_90), ce.own_size_square(1, ends_90, T=0, U=1)), TWO)
    def check_gravity_places():
        r = random.Random(SEED + 3)
        g = lambda: Q(Fr(r.randint(1, 6) * r.choice((-1, 1)), r.randint(1, 4)), Fr(r.randint(-6, 6), r.randint(1, 4)))
        tried = bad = off = 0
        for c in range(5):
            for _ in range(12):
                al, be, ga, de, k = g(), g(), g(), g(), g()
                for name, (x, y) in ce.places(4, c, al, be, ga, de, k).items():
                    tried, bad = tried + 1, bad + (x != y)
                off += sum(x != y for name, (x, y) in ce.places(4, c, al, be, ga, de, k, own=2 * k).items() if name.startswith("passing"))
        return tried, bad, off
    tried, _, _ = T.test("gravity's quantum acts on itself as strongly as on anything else: (240 places, failures, mismatches when own = 2k)", (240, 0, 120), check_gravity_places)
    F["gravity_on_itself_over_on_everything"] = leaf(Fr(1))
    T.note("gravity_places", "At count 4 every place where one more particle can stand holds the product of the two acts, with one strength for the account and for the quantum itself.", tried)
    # impostors that pass, and what they say
    twofold = [[[1, 0], [0, 0]], [[0, 0], [0, 5]]]
    ghost = [[[1, 1], [1, 1]], [[1, 1], [1, 1]]]
    F["impostors"] = {"what": "Five explicit counterexamples clarifying the hypotheses of the four-quantum test and the active-gravity cutoff."}
    T.test("two kinds of count 4 with strengths 1 and 5 that never meet: passes", True, lambda: ce.own_ledger_closes(2, twofold), WRONG)
    F["impostors"]["two_gravities"] = {"passes": words("yes"), "strength_1": leaf(1, INPUT), "strength_2": leaf(5, INPUT), "needs": words("one strength for everything needs any two kinds to be able to meet in an exchange")}
    T.test("two kinds, one of them counted negatively in the middle: passes at counts 4 and 8 with every kind a source of itself", (True, True), lambda: tuple(ce.own_ledger_closes(h, ghost, [1, -1]) for h in (2, 4)), WRONG)
    T.test("      with both counted positively count 8 does not pass", False, lambda: ce.own_ledger_closes(4, ghost))
    F["impostors"]["negative_kind"] = {"passes_at_count_8": words("yes"), "needs": words("every kind in the middle counts positively")}
    c, s_ = Fr(3, 5), Fr(4, 5)
    own2, held = T.test("two kinds seen as a mixture 3/5, 4/5 of a source and a kind that does nothing: own strength squared, and what the weight of four holds", (Fr(729, 15625), Fr(81, 625)), lambda: ((c ** 3) ** 2, c ** 4))
    F["impostors"]["mixture"] = {"own_strength_squared": leaf(own2), "strength_in_the_weight": leaf(held), "needs": words("the strength on itself equals the strength of giving out only when there is exactly one kind")}
    # Counterexamples without gravity: count-8 webs (8,8,8) K=12, (8,8,0) K=8, and (+8,0,-8,0) K=8 obey D4 on all 6 pole branches
    c8_scales = T.test("count-8 webs without gravity: (8,8,8) K=12 and (8,8,0) K=8 (correct scalar slot) little-group invariant at scales 1, 2, 3",
                       ((Q(1), Q(1)), (Q(1), Q(1)), (Q(1), Q(1))),
                       lambda: tuple(ce.count8_web_check(2, 3, 1, 5, scale=sc) for sc in (1, 2, 3)), WRONG)
    c8_total, _, c8_8080 = T.test("count-8 all six pole branches across 5 frame/unit transforms for (8,8,8), (8,8,0), and (+8,0,-8,0): (90 cuts, 0 failures, ratio_8080 = 1)",
                                  (90, 0, Q(1)), ce.count8_all_branches_check, WRONG)
    F["impostors"]["count_8_without_gravity"] = {
        "ratio_888": leaf(c8_scales[0][0]), "ratio_880": leaf(c8_scales[0][1]),
        "ratio_8080": leaf(c8_8080), "all_branch_cuts": leaf(c8_total),
        "needs": words("the |c| <= 4 cutoff requires an active count-4 graviton of nonzero strength on the connected web"),
    }
    # Fourth impostor: h=0 scalar g^2(1/s + 1/t + 1/u) + C evaluated across t = 1, 3, 5, 100, 1000
    def check_scalar_model():
        lim = ce.scalar_fixed_s_limit(1, 2, 3)
        for t_val in (1, 3, 5, 100, 1000):
            w_val = ce.scalar_fixed_s_weight(1, 2, t_val, 3)
            assert w_val - lim == Fr(2, t_val * (t_val + 2))
        return lim
    sc_lim = T.test("h = 0 scalar g^2(1/s + 1/t + 1/u) + C evaluated at g = 1, s = 2, C = 3 across t = 1, 3, 5, 100, 1000: exact residual 2/(t(t+2)) and limit g^2/s + C = 7/2", Fr(7, 2), check_scalar_model, WRONG)
    F["impostors"]["scalar_fixed_s"] = {"fixed_s_limit": leaf(sc_lim), "needs": words("vanishing (not mere boundedness) as |t| -> inf at fixed s excludes count-0 scalar self-interaction")}
    return F


# ------------------------------------------------------------------------------------------------ 8. the one missing rule

def missing_rule(T):
    T.head("The one missing rule: are a charge and its mirror image, taken together, still read?")
    F = {"what": "Count 1 accounts such as an electron of one hand. Whatever they can read counts 2 or 4. The sum of a charge and its mirror image is 0 at count 2 and 2 g at count 4. So the rule is the same as: there is gravity."}
    can = lambda c: [n for n in (0, 2, 4, 6, 8) if (n >= abs(c) or c == 0) and ce.room(n) >= 0]
    for c, want in ((0, [0, 2, 4]), (1, [2, 4]), (2, [2, 4]), (3, [4]), (4, [4])):
        T.test(f"an account of count {c}: counts of the quanta it can read or feel and stay what it is", want, lambda: can(c))
    F["readable"] = table("counts of the quanta that an account can take in and stay what it is. 1: yes, 0: no", ["count of the account", "0", "2", "4", "6"], [[c, *(int(n in can(c)) for n in (0, 2, 4, 6))] for c in range(5)], column_tags=[INPUT, CALC, CALC, CALC, CALC])
    F["charge_and_mirror"] = {"count_2": leaf(0), "count_4": leaf(2)}
    T.test("quanta that a count 1 account can read and that still read it together with its mirror image", [4], lambda: [n for n in can(1) if 1 + ce.mirror_sign(n) != 0])
    def check_world_sectors():
        r = random.Random(SEED + 4)
        g = lambda: Q(Fr(r.randint(1, 6) * r.choice((-1, 1)), r.randint(1, 4)), Fr(r.randint(-6, 6), r.randint(1, 4)))
        n2 = b2 = n4 = b4 = z4 = 0
        for _ in range(30):
            al, be, ga, de, k = g(), g(), g(), g(), g()
            # Pure light sector: c in {0, 1} checked across all 3 channel branches (<f,q>=0, [f,q]=0 vanishing, fp=0)
            for c in (0, 1):
                for x, y in ce.places(2, c, al, be, ga, de, k, include_wrong_branch=True).values():
                    n2, b2 = n2 + 1, b2 + (x != y)
            # Pure gravity sector: c in {0, 1, 2, 3} checked across all 5 channel branches (<f,q>=0, [f,q]=0 vanishing, fp=0, fn both hands)
            for c in (0, 1, 2, 3):
                for x, y in ce.places(4, c, al, be, ga, de, k, include_wrong_branch=True).values():
                    n4, b4 = n4 + 1, b4 + (x != y)
                z4 += sum(x != 0 or y != 0 for x, y in ce.places(4, c, al, be, ga, de, 0, include_wrong_branch=True).values())
        return n2, b2, n4, b4, z4
    n2, _, n4, _, _ = T.test("pure light sector (c = 0, 1; 3 branches) and pure gravity sector (c = 0..3; 5 branches): (180, 0, 600, 0, 0)", (180, 0, 600, 0, 0), check_world_sectors)
    c2_wrong = T.test("light on count-2 account at alpha = 0 ([f,q] = 0): cleared fq residue is nonzero (-1, requires extra vector coupling)", Q(-1), lambda: ce.wrong_branch_fq(2, 2, 1, 1, 1, 1), WRONG)
    def check_fp6_generic():
        r = random.Random(SEED + 21)
        nz = lambda: Q(r.randint(1, 5) * r.choice((-1, 1)), r.randint(-4, 4))
        checks = fails = 0
        # Canonical witness plus 19 generic randomized 6th-branch (<f,p>=0, [f,p]!=0) records
        records = [None]
        while len(records) < 20:
            a, b, c_p, k_p, u, v, p0, p1 = (nz() for _ in range(8))
            if a + c_p / k_p != 0 and area((p0, p1), (u, v)) != 0:
                records.append(ce.wrong_branch_fp_record(a, b, c_p, k_p, u, v, p0, p1))
        for rec in records:
            for N_cnt, accs in ((2, (0, 1)), (4, (0, 1, 2, 3))):
                for acc in accs:
                    checks += 1
                    fails += (ce.wrong_branch_fp(N_cnt, acc, 1, ends=rec) != 0)
        return checks, fails
    fp6_checks, fp6_fails = T.test("6th pole branch <f,p> = 0, [f,p] != 0 across 20 generic closed records x 6 (N,c) pairs: (120 checks, 0 failures)", (120, 0), check_fp6_generic)
    # Explicit bare-light fn checks on BOTH fn branches (beta = 0 and gamma = 0) for BOTH c = 0 and c = 1 across 30 charts
    def check_bare_light_fn_both():
        r = random.Random(SEED + 14)
        g = lambda: Q(Fr(r.randint(1, 6) * r.choice((-1, 1)), r.randint(1, 4)), Fr(r.randint(-6, 6), r.randint(1, 4)))
        checks = fails = 0
        for _ in range(30):
            al, be, ga, de, k = g(), g(), g(), g(), g()
            res = ce.bare_light_fn_residues(al, be, ga, de, k)
            checks += len(res)
            fails += sum(x != 0 for x in res)
        return checks, fails
    bl_fn_n, bl_fn_fail = T.test("bare-light fn residues on BOTH branches (beta=0 and gamma=0) for BOTH c=0, 1 across 30 charts: (120 checks, 0 failures)", (120, 0), check_bare_light_fn_both)
    # Mixed scalar (c = 0) + photon (c = 2) -> scalar + photon on BOTH fn branches (beta = 0 and gamma = 0)
    # Derived from universal soft kappa = 1: rescaled couplings g_+(0) = -1, g_+(2) = +1 give -1 on both branches
    mix_b1, mix_b2, mix_l1, mix_l2 = T.test(
        "mixed scalar + photon on BOTH fn branches (beta=0 at (1,0,1,1) and gamma=0 at (1,1,0,1)) from universal soft kappa = 1: (grav_b0, grav_g0, bare_light_b0, bare_light_g0)",
        (Q(-1), Q(-1), Q(0), Q(0)),
        lambda: ce.mixed_scalar_photon_fn(1),
        WRONG,
    )
    F["worlds"] = {"light_alone": {"rules_met": yes(True), "charge_and_mirror_still_read": yes(False), "places_tried": leaf(n2, note="single-sector (a,Q,a',Q'): 30 charts x (c = 0, 1) x 3 branches including [f,q] = 0, plus explicit 120 bare-light fn checks and 120 <f,p> = 0 checks"), "places_that_fail": leaf(0)},
                   "light_and_gravity": {"rules_met": yes(True), "charge_and_mirror_still_read": yes(True), "places_tried": leaf(n4, note="single-sector pure gravity (a,Q,a',Q'): 30 charts x (c = 0, 1, 2, 3) x 5 branches including [f,q] = 0, plus 120 <f,p> = 0 checks; combined multi-species existence for c <= 2 cited from tree Einstein-Maxwell"), "places_that_fail": leaf(0)},
                   "wrong_branch_fp_checks": leaf(fp6_checks, note="20 generic closed records on <f,p> = 0, [f,p] != 0 across light c = 0, 1 and gravity c = 0..3"),
                   "wrong_branch_fp_failures": leaf(fp6_fails, note="6th pole branch <f,p> = 0 vanishes identically across all 20 generic records"),
                   "bare_light_fn_checks": leaf(bl_fn_n, note="30 charts x 2 fn branches (beta=0, gamma=0) x 2 counts (c=0, 1)"),
                   "bare_light_fn_both_branches_failures": leaf(bl_fn_fail),
                   "light_c2_wrong_branch_fq": leaf(c2_wrong, note="at alpha = 0 ([f,q] = 0), bare light formula with c = 2 leaves cleared residue -1; pure abelian light restricts to c in {0, 1}"),
                   "mixed_scalar_photon_fn_gravity": leaf(mix_b1, note="graviton-exchange fn residue at (1,0,1,1) (beta = 0) from universal soft kappa = 1: rescaled couplings g_+(0) = -1, g_+(2) = +1 give -1"),
                   "mixed_scalar_photon_fn_gravity_gamma0": leaf(mix_b2, note="graviton-exchange fn residue on opposite branch gamma = 0 at (1,1,0,1) from universal soft kappa = 1: equals -1"),
                   "mixed_scalar_photon_fn_bare_light": leaf(mix_l1, note="bare light cleared fn residue vanishes (0) on both beta = 0 and gamma = 0 branches"),
                   "what_decides": words("Both single-sector four-end amplitudes meet D4 on all six pole branches; full multi-species tree QED (c <= 1) and Einstein-Maxwell (c <= 2) existence is a cited textbook input. Only the answer to the one question tells them apart.")}
    T.note("both_worlds", "Pure light sector (c = 0, 1; all 3 branches) and pure gravity sector (c = 0..3; all 5 branches) pass all four-point factorization checks.", n2 + n4)
    return F


def shift_clause(T):
    T.head("A rule that is true for light and shuts gravity out")
    F = {"what": "Shift the momentum along the line of the account by z. The weight goes like z to the power n - 2 - c, with n the count of the quantum and c that of the account. The rule 'the weight goes to zero' is met where the power is negative.", "growth": {}}
    al, be, ga, de = 2, 1, 1, 1
    F["sample"] = {"what": "The process with (al, be, ga, de) = (2, 1, 1, 1) and an account of count 1, strength 1, shifted by z.", "z_values": {}, "light": {}, "gravity": {}}
    e = ce.chart(al, be, ga, de)
    for z, light, heavy in ((0, Fr(-1), Fr(4)), (9, Fr(-1, 10), Fr(121, 10)), (99, Fr(-1, 100), Fr(10201, 100)), (999, Fr(-1, 1000), Fr(1002001, 1000))):
        a = T.test(f"shift {z}: weight for light, -1/(1 + z)", light, lambda: ce.meeting(2, 1, ce.shifted(e, z)))
        b = T.test(f"shift {z}: weight for gravity, (2 + z)^2/(1 + z)", heavy, lambda: ce.meeting(4, 1, ce.shifted(e, z)))
        F["sample"]["z_values"][f"z_{z}"] = leaf(z, INPUT)
        F["sample"]["light"][f"z_{z}"], F["sample"]["gravity"][f"z_{z}"] = leaf(a), leaf(b)
    F["sample"]["formula_light"], F["sample"]["formula_gravity"] = words("-1/(1 + z)"), words("(2 + z)^2/(1 + z)")
    F["sample"]["start"] = {"what": "the ends of this process before the shift", "tag": INPUT, "ends": spinors([e[k] for k in "fpnq"], ["account in", "quantum in", "account out", "quantum out"])}
    for n in (2, 4):
        d = {}
        for c in range(n + 1):
            want = {2: (0, -1, -2), 4: (2, 1, 0, -1, -2)}[n][c]
            got = T.test(f"quantum of count {n}, account of count {c}: exact analytic Laurent degree in z", want, lambda n=n, c=c: ce.shift_degree_exact(n, c, al, be, ga, de), TWO)
            T.test("      by the formula n - 2 - c", want, lambda n=n, c=c: ce.growth_under_shift(n, c))
            d[f"on_count_{c}"] = leaf(got)
        F["growth"][f"count_{n}"] = d
    F["met_by"] = {"light_on_count_1": yes(True), "gravity_on_count_1": yes(False), "light_from_account_count": leaf(1), "gravity_from_account_count": leaf(3, note="accounts with |c| <= 2 are shut out under both shift orientations")}
    # Both shift orientations on mirror account c = -1 and account c = +1: min(N - 2 - c, N - 2 + c) = N - 2 - |c|
    l_m1_fwd = T.test("light on mirror account c = -1: forward shift degree (+1, grows) vs conjugate shift degree (-1, decays)", (1, -1),
                      lambda: (ce.shift_degree_exact(2, -1, al, be, ga, de, reverse=False), ce.shift_degree_exact(2, -1, al, be, ga, de, reverse=True)))
    g_m1_both = T.test("gravity on mirror account c = -1: forward (+3) and conjugate (+1) shift degrees both grow", (3, 1),
                       lambda: (ce.shift_degree_exact(4, -1, al, be, ga, de, reverse=False), ce.shift_degree_exact(4, -1, al, be, ga, de, reverse=True)))
    g_p1_both = T.test("gravity on account c = +1: forward (+1) and conjugate (+3) shift degrees both grow", (1, 3),
                       lambda: (ce.shift_degree_exact(4, 1, al, be, ga, de, reverse=False), ce.shift_degree_exact(4, 1, al, be, ga, de, reverse=True)))
    F["both_orientations"] = {"what": "Exact large-z degrees under forward (N - 2 - c) and conjugate (N - 2 + c) shifts; requiring strict decay under at least one orientation gives min = N - 2 - |c| < 0, which bare abelian light meets on spinning accounts |c| = 1 (failing on charged scalars c = 0; c = 2 lies outside the bare abelian sector) while gravity fails for all |c| <= 2.",
                              "light_c_minus_1_forward": leaf(l_m1_fwd[0]), "light_c_minus_1_conjugate": leaf(l_m1_fwd[1]),
                              "gravity_c_minus_1_forward": leaf(g_m1_both[0]), "gravity_c_minus_1_conjugate": leaf(g_m1_both[1]),
                              "gravity_c_plus_1_forward": leaf(g_p1_both[0]), "gravity_c_plus_1_conjugate": leaf(g_p1_both[1])}
    # Boundary shift degree checks: high-degree (+6 at c = +-4), pole at z = 1 on (-1, 1, 1, 1), and all 28 signed cases
    T.test("shift_degree_exact boundaries: (4,4,reverse) = +6, (4,-4,forward) = +6, and pole-at-z=1 chart (2,1,-1,1,1,1) = -1", (6, 6, -1),
           lambda: (ce.shift_degree_exact(4, 4, al, be, ga, de, reverse=True), ce.shift_degree_exact(4, -4, al, be, ga, de, reverse=False), ce.shift_degree_exact(2, 1, -1, 1, 1, 1)))
    T.test("all 28 signed shift degrees (N in {2,4}, c in -N..N, both orientations) match N - 2 - c and N - 2 + c: failures", 0,
           lambda: sum(ce.shift_degree_exact(n, c, al, be, ga, de, reverse=rev) != ce.growth_under_shift(n, c, rev) for n in (2, 4) for c in range(-n, n + 1) for rev in (False, True)))
    # Exact analytic test: shifted gravity amplitude on count 1 vanishes at infinity iff k = 0 (degree is None)
    T.test("gravity's strengths 0, 1, 2, 3 on an account of count 1: those with exact large-z degree < 0 (or identically zero)", [0],
           lambda: [k for k in (0, 1, 2, 3) if (deg := ce.shift_degree_exact(4, 1, al, be, ga, de, k)) is None or deg < 0])
    F["strength_left_for_gravity"] = leaf(0, note="if the rule is demanded of count 4 for accounts of count 0, 1 or 2")
    F["switches"] = table("Two switches. 1 means demanded. The last two columns say whether a world with light alone and a world with light and gravity are allowed.", ["shift rule demanded of count 4", "charge and mirror still read", "light alone", "light and gravity"],
                          [[a, b, int(not b), int(not a)] for a in (0, 1) for b in (0, 1)], column_tags=[INPUT, INPUT, CALC, CALC])
    return F


# ------------------------------------------------------------------------------------------------ 9. the neutral atom

NIST = "CODATA recommended values, 2022, physics.nist.gov/cuu"


def atom(T):
    T.head("Why an atom is neutral, and why it still has weight")
    F = {"what": "One family: up and down quarks in three colors, neutrino, electron. The weak quanta read the left hands of quarks and of leptons and no right hand. Light reads both hands alike. The step between the two members of a weak pair is one charge."}
    solved = T.test("charges of up, down, neutrino, electron from the light ring and the weak ring", (Fr(2, 3), Fr(-1, 3), Fr(0), Fr(-1)), lambda: ce.solve_family())
    q = ce.charges_of(*solved)
    T.test("proton = up up down, neutron = up down down", (Fr(1), Fr(0)), lambda: (q["proton"], q["neutron"]))
    F["charges"] = {k: leaf(v) for k, v in q.items()}
    F["electron_plus_proton"] = leaf(T.test("electron plus proton", Fr(0), lambda: q["electron"] + q["proton"]))
    T.test("the three ring sums: two weak quanta and light, three quanta of light, light and two of count 4", (0, 0, 0), lambda: tuple(ce.ring_sums(*solved).values()))
    F["rings"] = {"what": "Sums that have to vanish because a quantum does not remember who gave it out. Left hands count plus, right hands minus.", "weak": words("3 (up + down) + neutrino + electron = 0"), "light": words("neutrino^3 = 0"), "gravity": words("neutrino = 0")}
    def check_random_families():
        r = random.Random(SEED + 5)
        bad = 0
        for _ in range(200):
            u, v = (Fr(r.randint(-20, 20), r.randint(1, 9)) for _ in range(2))
            x, s = ce.charges_of(u, u - 1, v, v - 1), ce.ring_sums(u, u - 1, v, v - 1)
            bad += not (s["weak"] == 2 * (x["proton"] + x["electron"]) and s["light"] == v ** 3 and s["gravity"] == v)
        return bad
    T.test("200 random families with the weak step 1: weak sum = 2 (proton + electron), light sum = neutrino^3, gravity sum = neutrino. Exceptions", 0, check_random_families)
    T.note("rings", "The weak ring says exactly that proton and electron balance. The ring of light says that the neutrino has no charge.", 200)
    impostor = (1, 0, 0, -1)
    x, s = ce.charges_of(*impostor), ce.ring_sums(*impostor)
    T.test("up 1, down 0, neutrino 0, electron -1: weak, light and gravity sums", (2, 0, 0), lambda: tuple(s.values()), WRONG)
    T.test("      its proton, neutron, and electron plus proton", (2, 1, 1), lambda: (x["proton"], x["neutron"], x["electron"] + x["proton"]))
    F["without_weak_link"] = {"what": "The same without the weak ring. The rings of light and of gravity are satisfied, and an atom of one proton and one electron has a charge.", **{k: leaf(v) for k, v in x.items()}, "electron_plus_proton": leaf(1),
                              "weak_sum": leaf(2), "light_sum": leaf(0), "gravity_sum": leaf(0)}
    F["charges_left_free"] = {"what": "charges left free after each condition", "weak_step": leaf(2), "and_weak_ring": leaf(1), "and_light_ring": leaf(0)}
    # energies, from the source named
    me, mp, ion = Fr("0.51099895069"), Fr("938.27208943"), Fr("13.598434599702")
    whole = T.test("hydrogen: electron + proton - binding energy, in MeV", Fr("938.783074782255400298"), lambda: me + mp - ion / 10 ** 6)
    F["hydrogen"] = {"electron_MeV": leaf(me, INPUT, source=NIST), "proton_MeV": leaf(mp, INPUT, source=NIST), "binding_eV": leaf(ion, INPUT, source="NIST Atomic Spectra Database, ver. 5.12, ionization energy of H I"),
                     "light_reads": leaf(T.test("what light reads of a hydrogen atom from far away, in charges", 0, lambda: q["proton"] + q["electron"])), "gravity_reads_MeV": leaf(whole),
                     "without_mirror_sign_MeV": leaf(T.test("electron and its mirror image, the positron: energies add", Fr("1.02199790138"), lambda: me + ce.mirror_sign(4) * me), note="electron and positron at rest: light reads 0, gravity reads this")}
    e, eps, G, kme, kmp = Fr("1.602176634e-19"), Fr("8.8541878188e-12"), Fr("6.67430e-11"), Fr("9.1093837139e-31"), Fr("1.67262192595e-27")
    ratio = T.test("electric pull over gravity's pull between an electron and a proton", 2.2687e39, lambda: float(e * e / (4 * G * kme * kmp * eps)) / math.pi, BOOK, tol=1e-4)
    F["pull_ratio"] = {"what": "How much stronger light's pull is than gravity's between one electron and one proton, at any distance.", "electron_and_proton": leaf(ratio, tol=1e-12, note="computed from the constants beside it"), "elementary_charge_C": leaf(e, INPUT, source=NIST),
                       "electric_constant_F_per_m": leaf(eps, INPUT, source=NIST), "gravitational_constant_SI": leaf(G, INPUT, source=NIST), "electron_mass_kg": leaf(kme, INPUT, source=NIST), "proton_mass_kg": leaf(kmp, INPUT, source=NIST)}
    return F


# ------------------------------------------------------------------------------------------------ 10. the mark that stays

VIEW = (Fr(2, 3), Fr(1, 3), Fr(2, 3))


def sky(a, b):
    """a direction with fractions for its three parts"""
    n = 1 + a * a + b * b
    return 2 * a / n, 2 * b / n, (a * a + b * b - 1) / n


def marks(T):
    T.head("The mark that stays after everything has passed")
    X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    back = lambda v: tuple(-x for x in v)
    side = lambda v: [(1, 1, v), (1, 1, back(v))]                          # charge, energy, velocity
    IN, A, B = side(Z), side(X), side(Y)
    F = {"what": "Two unit charges of energy 1 come in along z. In history A they leave along x, in history B along y. Charge, energy and momentum at the end are the same. Seen from a direction n: push = sum of q v'/(1 - n.v), shift = sum of E v' v'/(1 - n.v) without its trace, what goes out less what comes in; v' is the part of the velocity v across the line of sight.",
         "view": {"what": "the direction from which the marks below are seen", "x": leaf(VIEW[0], INPUT), "y": leaf(VIEW[1], INPUT), "z": leaf(VIEW[2], INPUT)}}
    T.test("charge, energy and momentum at the end: the same in A and in B, and equal to the start", (True, True), lambda: (ce.closing_totals(A) == ce.closing_totals(B), ce.closing_totals(IN) == ce.closing_totals(A)))
    want = {"a": ((Fr(12, 5), 0, Fr(-12, 5)), ((Fr(2, 5), Fr(-4, 5), 0), (Fr(-4, 5), 0, Fr(4, 5)), (0, Fr(4, 5), Fr(-2, 5)))),
            "b": ((Fr(9, 10), Fr(6, 5), Fr(-3, 2)), ((Fr(-3, 5), Fr(-4, 5), 1), (Fr(-4, 5), Fr(8, 5), 0), (1, 0, -1)))}
    size = {"a": (Fr(288, 25), Fr(72, 25)), "b": (Fr(9, 2), Fr(36, 5))}
    for name, out in (("a", A), ("b", B)):
        k = T.test(f"history {name.upper()}: the push of light, seen from (2/3, 1/3, 2/3)", want[name][0], lambda: ce.push(IN, out, VIEW))
        h = T.test(f"history {name.upper()}: the shift of gravity, seen from there", want[name][1], lambda: ce.stretch(IN, out, VIEW))
        T.test("      squares of their lengths", size[name], lambda: (ce.length2(k), ce.length2(h)))
        T.test("      nothing along the line of sight, and no trace", True, lambda: ce.dot(k, VIEW) == 0 and all(ce.dot(row, VIEW) == 0 for row in h) and sum(h[i][i] for i in range(3)) == 0)
        F[f"history_{name}"] = {"push": {c: leaf(v) for c, v in zip("xyz", k)}, "push_length": leaf(R(size[name][0])), "push_length_square": leaf(size[name][0]),
                                "shift": {a + b: leaf(h[i][j]) for i, a in enumerate("xyz") for j, b in enumerate("xyz") if i <= j}, "shift_length": leaf(R(size[name][1])), "shift_length_square": leaf(size[name][1])}
    grid = [(Fr(a), Fr(b)) for a in (Fr(-3, 2), Fr(-2, 3), Fr(1, 4), Fr(3, 4), 2) for b in (Fr(-5, 4), Fr(-1, 3), Fr(1, 2), Fr(7, 5))]
    rows = []
    def check_sky_grid():
        same = 0
        for a, b in grid:
            n = sky(a, b)
            ka, kb, ha, hb = ce.push(IN, A, n), ce.push(IN, B, n), ce.stretch(IN, A, n), ce.stretch(IN, B, n)
            same += ka == kb or ha == hb
            rows.append([*n, *(R(ce.length2(x)) for x in (ka, kb, ha, hb))])
        return same
    T.test("20 sampled directions over the sky: those from which A and B leave the same push or the same shift", 0, check_sky_grid)
    F["sky"] = table("lengths of push and shift for both histories, seen from 20 sampled directions", ["n_x", "n_y", "n_z", "push A", "push B", "shift A", "shift B"], rows, column_tags=[INPUT, INPUT, INPUT, CALC, CALC, CALC, CALC])
    # Special symmetric directions where shift or norms coincide (scope check)
    n_eq_h = (Fr(3, 5), Fr(4, 5), Fr(0))
    n_eq_len = (Fr(2, 3), Fr(2, 3), Fr(1, 3))
    T.test("special direction (3/5, 4/5, 0): shifts coincide (H_A == H_B) while pushes differ (K_A != K_B)", (True, True),
           lambda: (ce.stretch(IN, A, n_eq_h) == ce.stretch(IN, B, n_eq_h), ce.push(IN, A, n_eq_h) != ce.push(IN, B, n_eq_h)), WRONG)
    T.test("special direction (2/3, 2/3, 1/3): lengths agree (|K_A|=|K_B|, |H_A|=|H_B|) while tensors differ", (True, True, True),
           lambda: (ce.length2(ce.push(IN, A, n_eq_len)) == ce.length2(ce.push(IN, B, n_eq_len)), ce.length2(ce.stretch(IN, A, n_eq_len)) == ce.length2(ce.stretch(IN, B, n_eq_len)), ce.stretch(IN, A, n_eq_len) != ce.stretch(IN, B, n_eq_len)), WRONG)
    F["special_directions"] = {"what": "Symmetric viewing directions showing why distinctness holds generically (for the 20 sampled directions) rather than for every single direction on the sphere.",
                               "equator_345_shift_equal": yes(True), "diagonal_221_lengths_equal": yes(True)}
    T.note("different_marks", "The two histories end with the same charge, energy and momentum and leave different marks at all 20 sampled directions.", len(grid))
    # control: equal ends, another middle. Someone of weight 16 sets out at a third of the speed of light, turns and comes home; or stays
    o, fwd, bwd, v = (0, 0, 0), (1, 0, 0), (-1, 0, 0), Fr(1, 3)
    away = [([(1, 16, o)], [(1, 12, (v, 0, 0)), (0, 4, bwd)]), ([(1, 12, (v, 0, 0))], [(1, 6, (-v, 0, 0)), (0, 6, fwd)]), ([(1, 6, (-v, 0, 0))], [(1, 4, o), (0, 2, bwd)])]
    stay = [([(1, 16, o)], [(1, 4, o), (0, 6, fwd), (0, 6, bwd)])]
    total = lambda steps, f, n: ce_sum(f(a, b, n) for a, b in steps)
    T.test("a round trip: every step balances charge, energy and momentum", True, lambda: all(ce.closing_totals(a) == ce.closing_totals(b) for a, b in away + stay))
    ways = [sky(a, b) for a, b in grid]
    T.test("the round trip and staying at home leave the same push (none) and the same shift, from all 20 directions", (True, True, True),
           lambda: (all(ce.length2(total(away, ce.push, n)) == 0 == ce.length2(total(stay, ce.push, n)) for n in ways), all(total(away, ce.stretch, n) == total(stay, ce.stretch, n) for n in ways), any(ce.length2(total(away, ce.stretch, n)) > 0 for n in ways)))
    F["same_ends"] = {"what": "Control: equal ends, another middle. Someone sets out at a third of the speed of light, turns after 6 and is home at 12; or stays. In both cases light of 6 leaves each way in the end.", "push_away": leaf(0), "push_stay": leaf(0), "shift_difference": leaf(0),
                      "clock_at_home": leaf(12, INPUT), "clock_that_travelled": leaf(float(T.test("a clock that makes the trip shows 12 sqrt(1 - 1/9)", 8 * R(2), lambda: 12 * R(1 - v * v), tol=1e-14)))}
    return F


def ce_sum(parts):
    """adds vectors or tables of the same shape"""
    parts = list(parts)
    if isinstance(parts[0], (tuple, list)):
        return tuple(ce_sum(p) for p in zip(*parts))
    return sum(parts)


# ------------------------------------------------------------------------------------------------ 11. what others have found in nature

def measured():
    m = lambda x, source, note=None: leaf(x, INPUT, None, note, source)
    free, pulsar, moon = "P. Touboul and others, Phys. Rev. Lett. 129, 121102 (2022)", "A. M. Archibald and others, Nature 559, 73 (2018)", "F. Hofmann and J. Mueller, Class. Quantum Grav. 35, 035015 (2018)"
    neutral, speed = "G. Bressi and others, Phys. Rev. A 83, 052101 (2011)", "LIGO, Virgo, Fermi GBM and INTEGRAL, Astrophys. J. Lett. 848, L13 (2017)"
    return {"what": "Quoted from the papers named, each read in its abstract. Nothing here is computed.",
            "atom_neutrality": {"limit": m(1e-21, neutral, "largest charge that electron and proton together can have, in units of the electron's; charge conservation in the decay of the neutron is assumed there")},
            "titanium_and_platinum": {"difference": m(-1.5e-15, free, "relative difference of the free fall"), "statistical_error": m(2.3e-15, free), "systematic_error": m(1.5e-15, free)},
            "gravity_falls_neutron_star": {"limit": m(2.6e-6, pulsar, "relative difference of the free fall of a neutron star and a white dwarf, 95 percent confidence")},
            "gravity_falls_earth_and_moon": {"parameter": m(-0.2e-4, moon, "Nordtvedt parameter: does gravity's own energy fall like everything else? 0 means yes"), "error": m(1.1e-4, moon)},
            "speed_of_gravity": {"lowest": m(-3e-15, speed, "speed of gravity less speed of light, over the speed of light"), "highest": m(7e-16, speed)}}


# ------------------------------------------------------------------------------------------------ 12. what is put in, what is open

def assumed():
    return {"what": "What the paper puts in. None of these is derived here.",
            "lowest_order": words("Lowest order: no closed loops. For the charges of the family one closed ring obeys the rules as well.", ASSUMED),
            "no_mass": words("Every end is light-like. Bodies with mass come in through Weinberg's result of 1964.", ASSUMED),
            "flat_frame": words("Energy and momentum add up in one flat frame that nothing changes.", ASSUMED),
            "no_special_frame": words("No frame is special, moving frames included.", ASSUMED),
            "smooth": words("The weight is differentiable at complex amounts. It is infinite only where one more particle can stand, and there it is the product of the two parts.", ASSUMED),
            "positive": words("An act and its undoing have conjugate strengths, and every kind in the middle counts positively.", ASSUMED),
            "even_ends": words("Two ends of even count change places without a sign (Bose symmetry), and two ends of odd count change sign (Fermi antisymmetry); used in graded pole sewing, count-2 self-interaction, count-4 diagonal uniqueness, and count-3 partner balance.", ASSUMED),
            "one_web": words("Everything is linked to everything else by some chain of exchanges. Used for one strength for all.", ASSUMED),
            "shift_dropped": words("Strict one-sided decay under a momentum shift holds for bare light on spinning accounts (|c| = 1), fails for charged scalars (c = 0), and is not demanded of count 4.", ASSUMED),
            "heavy_weak": words("Heavy weak quanta obey the rules by themselves at energies far above their mass, and no further particles turn up there.", ASSUMED),
            "alike": words("Sufficient empirical modeling absences for macroscopic free-fall universality (not derived here): no massless count-0 scalar force on bodies, no light count-3 partner sector, and no second long-range count-2 force coupled to neutral matter.", ASSUMED)}


def undecided():
    return {"what": "What the rules leave open.",
            "gravity": words("Whether gravity's strength is different from zero. A world with light alone meets the rules.", ASSUMED), "count_0": words("Whether a light quantum of count 0 exists. It could be felt at any distance with any strengths.", ASSUMED),
            "count_3": words("Whether a quantum of count 3 exists. It needs gravity, and a twin for every particle.", ASSUMED), "strengths": words("How strong light and gravity are.", ASSUMED), "loops": words("What happens beyond lowest order.", ASSUMED)}


# ------------------------------------------------------------------------------------------------ all together

def keys_of(x, path=""):
    if isinstance(x, dict):
        if "value" in x or "text" in x:
            assert "tag" in x and not isinstance(x.get("value", x.get("text")), dict), f"{path}: a group must not have a member called value or text"
            yield path, x
            return
        for k, v in x.items():
            yield from keys_of(v, f"{path}.{k}" if path else k)


def how_to_print(d):
    if "text" in d:
        return d["text"]
    v = d["value"]
    if "exact" in d:
        e = d["exact"]
        if isinstance(e, list):
            return f"{e[0]} + ({e[1]}) i"
        f = Fr(e)
        return e if f.denominator < 10 ** 6 and abs(f.numerator) < 10 ** 9 else f"{v:.10g}"
    return f"{v:.5g}"


def write_keys(path, F):
    with open(path, "w", encoding="utf-8") as f:
        f.write("Keys for the paper: \\val{key}{printed text}. One line for each number in fixtures.json that has a name.\n"
                "Printed text: an integer, a decimal (compared at the printed rounding), a/b or \\frac{a}{b}, 2.2687\\times10^{39}, or an inequality <10^{-21}.\n"
                "A complex number has two parts: add .re or .im to its key. Third column: one way to print it.\n\n")
        for k, d in keys_of({k: v for k, v in F.items() if k != "meta"}):
            f.write(f"{k:58s} {d['tag']:31s} \\val{{{k}}}{{{how_to_print(d)}}}{'   (' + d['note'] + ')' if d.get('note') else ''}\n")


META = {
    "title": "Why light and gravity are the only long-range forces: the numbers",
    "engine": "counts_engine.py " + ce.__version__,
    "leaf": "A leaf is an object with 'value'. 'exact' is the same number as a fraction, when it is one. 'tol' is the per-component tolerance: integers must match exactly, nonzero floats within tol x |value|, and floating-point zeros within tol itself.",
    "text": "A leaf with 'text' instead of 'value' is a word or a formula.",
    "complex": "[real part, imaginary part]. Exact complex numbers are two fractions as text.",
    "tags": {CALC: "computed by the programs beside this file", INPUT: "taken from the source named, or a fixed setting", EST: "an estimate with an error that is not computed", ASSUMED: "put in, not derived"},
    "conventions": {"count": "twice the helicity", "area": "<a,b> = a0 b1 - a1 b0 for the pairs l, [a,b] the same for the pairs t", "energy and momentum": "P = l t (a 2 by 2 table); energy = (P00 + P11)/2, x = (P01 + P10)/2, y = (P10 - P01)/(2i), z = (P00 - P11)/2",
                    "listing": "all ends are listed as coming in; an end that goes out has -t",
                    "faint sum (+n)": "sum over ends of g (<q,a> [a,x]/[q,x])^(n/2) / (<q,a> [q,a]), dotted reference x, D1 weight t^(+n), poles at [q,a] = 0",
                    "faint sum (-n)": "sum over ends of g ([q,a] <a,x>/<q,x>)^(n/2) / (<q,a> [q,a]), undotted reference x, D1 weight t^(-n), poles at <q,a> = 0"},
}


def build(folder):
    os.makedirs(folder, exist_ok=True)
    T = Log(os.path.join(folder, "TESTS.txt"))
    T.write("Tests of the counts engine")
    T.write("Every line EXPECTED was written to this file before its test was run, and the line GOT after it.")
    T.write("The word in brackets says where the expected value comes from:")
    for k, v in ((HAND, "worked out on paper"), (BOOK, "standard physics, by a route that does not use the function tested"), (TWO, "found on another route, or by another program, and typed in here"), (WRONG, "a wrong rule or an impostor, put in on purpose; the line says what it does")):
        T.write(f"  {k:11s} {v}")
    F = {"meta": META}
    kin = {}
    four = ce.head_on(Q(Fr(3, 10), Fr(4, 10)))
    F["counts"] = counts(T, four)
    F["deflection"] = deflection(T)
    F["conserved"], kin = conserved(T)
    F["faint"], four = faint(T, kin)
    F["kinematics"] = kin
    F["mirror"] = mirror(T)
    F["equal_strength"] = equal_strength(T)
    F["self_action"] = self_action(T, four)
    F["missing_rule"] = missing_rule(T)
    F["shift_clause"] = shift_clause(T)
    F["atom"] = atom(T)
    F["marks"] = marks(T)
    F["measured"] = measured()
    F["assumed"] = assumed()
    F["undecided"] = undecided()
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
    if not __debug__ or sys.flags.optimize:
        sys.exit("run without -O")
    log, _ = build(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    print(f"{log.passed} tests passed, {len(log.failed)} failed", *log.failed)
    sys.exit(1 if log.failed else 0)
