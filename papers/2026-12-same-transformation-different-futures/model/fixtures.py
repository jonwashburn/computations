"""Values shared by the paper's page and film.

Rational quantities are written as fraction strings. Supplies, depths and
sample points are chosen here. Every other value is computed with engine.py
and counts.py.
"""
import random
from fractions import Fraction as Fr
from math import exp, pi

from . import counts as C
from . import engine as E


def s(x):
    return str(Fr(x))


def r(x, k=9):
    return float("%.*g" % (k, x))


def path(word, right):
    sig, a, b = E.SEED, Fr(5), Fr(right)
    rows = [[s(sig[1]), s(sig[2]), s(a), s(b)]]
    for x in word:
        sig, a, b = E.step(sig, a, b, x)
        rows.append([s(sig[1]), s(sig[2]), s(a), s(b)])
    return rows


def opening(_=None):
    cut = exp(E.pulse(2.0, 1.0, steps=256)[0])
    return {
        "X": path(E.X, 5), "Y": path(E.Y, 5),
        "fourth": {"X": float(E.run(E.X + "q", right=5)[1][2]), "Y": r(cut, 6)},
        "ends_at": [[k / 4, bool(E.run(E.X + "q", right=Fr(k, 4))[0]),
                     bool(E.run(E.Y + "q", right=Fr(k, 4))[0])] for k in range(12, 33)],
        "samples": [[v, u, r(exp(E.pulse(v, u, steps=256)[0]), 7)]
                    for v in (0.0, 0.5, 1.0, 2.0, 2.75, 3.0, 4.25) for u in (0.25, 1.0)],
    }


def histories(n):
    """`digits` counts binary digits, 2n of them. `letters_each` is how often
    each of p, q and r occurs in H_m. The identity words have 12n + 10 r and s."""
    M = 4 ** n
    out = {"digits": 2 * n, "letters_each": 6 * n + 5,
           "costs": [s(E.history_cost(m, n)) for m in range(M)],
           "words": {str(m): E.H(m, n) for m in sorted({0, 1, M // 2 - 2, M - 1})},
           "identity_words": {str(m): E.T(m, n) for m in sorted({0, 1, M // 2 - 2, M - 1})}}
    if n < 4:
        rows = []
        for m in range(M):
            sig, l, right = E.run(E.H(m, n))[1:4]
            rows.append("".join("1" if E.run(E.H(M - 1 - k, n), sig, l, right)[0] else "0" for k in range(M)))
        out["rows"] = rows
    return out


def stray(n):
    M = 4 ** n
    out = {}
    for name, fam, right in (("plain", E.H, 21), ("echo", E.W, 42), ("shared", E.T, 21)):
        if name != "shared" and n == 4:
            continue
        yes, no = E.stray_limits(fam, n, right0=Fr(right))
        out[name] = {"yes": s(yes), "no": s(no), "limit": r(min(yes, no))}
    # Whole comparison tables at a few stray intensities, both outer ports lit.
    if n < 3:
        out["tables"] = []
        for k in (0, 1, 2, 4, 8, 16, 64):
            z = Fr(k) * Fr(1, 32 * 8 ** n)
            rows = []
            for m in range(M):
                rows.append("".join(
                    "1" if E.run(E.T(m, n) + E.T(M - 1 - j, n), (z, Fr(1), Fr(1), z))[0] else "0"
                    for j in range(M)))
            out["tables"].append({"intensity": s(z), "rows": rows, "distinct": len(set(rows))})
    return out


def long_tests(_=None):
    out = {"loss": [[d, r(E.loss(d))] for d in (0.02, 0.05, 0.0625, 0.08, 0.1, 0.125, 0.2, 0.25, 0.4, 0.5, 0.7)]}
    u = 1 / 16
    rows = []
    for k in (128, 120, 112, 104, 96, 92, 88, 84, 80, 78, 76, 74):
        D = Fr(k, 1024)
        low = C.pulse_floor(D, Fr(1, 16))
        _, high, _, _ = C.long_test(Fr(3, 2), D, Fr(1, 16))
        rows.append([float(D), u, low, high])
    out["bounds"] = rows
    # Every setting of the page's brightness control that shows a full count.
    out["control"] = []
    for k in range(4, 185):
        n = C.pulse_floor(Fr(1, 8), Fr(k, 200) / 8)
        if n >= 10 ** 6:
            break
        out["control"].append([k, n])
    # The infinite sum of the bounds of Eq. 42: an upper bound on any test's loss.
    out["ceilings"] = []
    for D in (Fr(1, 8), Fr(1, 4)):
        for ratio in (Fr(1), Fr(5, 4), Fr(3, 2), Fr(2), Fr(4)):
            z = C.ceiling(D, ratio * D)
            out["ceilings"].append([float(D), float(ratio * D), r(float((z.lo + z.hi) / 2)), 1])
    # The dim signal's return after each visit in one low run.
    stages, N, y, J = C.long_test(Fr(3, 2), Fr(1, 8), Fr(1, 16))
    y = float(y)
    b = c = 1.0
    v = 1.5 - 1 / 8
    trace = []
    for word, reps in stages:
        for i in range(reps):
            b, c, v = E.drive(word, v, E.loss, 16, b, c)
            if word == "qrpr" and (i % 40 == 0 or i == reps - 1):
                trace.append([i + 1, r(c / y, 7), r(v, 7)])
    out["run"] = {"start": 1.5 - 1 / 8, "pulses": N, "dim": y, "visits": J, "trace": trace,
                  "final": [r(b, 7), r(c, 7)]}
    out["count_law"] = [[4 ** n, r(C.pulse_floor(Fr(2, 4 ** n), Fr(1, 4 ** n)), 6), r(exp(4 ** n / 2) / (2 * exp(1)), 6)]
                        for n in (2, 3, 4)]
    return out


def phase(_=None):
    rng = random.Random(20)
    grid = [[r(-pi + i * pi / 12), r(E.meter(-pi + i * pi / 12))] for i in range(25)]
    ceil = [[c, d, rho, b, r(E.error_ceiling(c, d, rho, b))]
            for c, d, rho, b in ((rng.randint(1, 40) / 4, rng.randint(1, 8) / 8, rng.randint(0, 4) / 10,
                                  rng.randint(0, 4) / 20) for _ in range(24))]
    return {"meter": grid, "ceilings": ceil}


def curve_samples(_=None):
    return [[a, t, r(E.contrast(a, t))] for a in (0.25, 0.5, 1.0, 1.5, 2.0) for t in (0.5, 1.0, 2.0, 2.5, 4.0, 8.0)]


PARTS = ([("opening", opening, None), ("long_tests", long_tests, None), ("phase", phase, None),
          ("curve", curve_samples, None)]
         + [("histories_%d" % n, histories, n) for n in (1, 2, 3, 4)]
         + [("stray_%d" % n, stray, n) for n in (1, 2, 3, 4)])
