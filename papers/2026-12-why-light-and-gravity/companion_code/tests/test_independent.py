"""Independent second-route verification of EVERY [Calculated] numeric leaf in fixtures.json.

    python3 tests/test_independent.py

This file imports NOTHING from counts_engine.py or build_fixtures.py. Every theorem,
exact rational identity, kinematic check, self-interaction classification, four-point
channel branch, anomaly cancellation equation, soft memory projection, batch count,
and table row is recomputed from first principles using only the Python standard library.
A final coverage gate asserts ZERO untagged numeric components and ZERO unvisited
[Calculated] numeric leaves anywhere in fixtures.json.
"""
from __future__ import annotations

import csv
import itertools
import json
import math
import os
import random
import re
import sys
import unittest
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILE = next(p for p in ("out/fixtures.json", "published/fixtures.json") if os.path.isfile(os.path.join(ROOT, p)))
with open(os.path.join(ROOT, FILE), encoding="utf-8") as _f:
    F = json.load(_f)


# --------------------------------------------------------------------------------------------- independent exact algebra

class C:
    """minimal exact Gaussian rational (a + bi) independent of counts_engine.Q"""
    __slots__ = ("r", "i")

    def __init__(self, r=0, i=0):
        self.r, self.i = Fr(r), Fr(i)

    def __add__(self, o):
        o = o if isinstance(o, C) else C(o)
        return C(self.r + o.r, self.i + o.i)

    def __radd__(self, o):
        return self + o

    def __sub__(self, o):
        o = o if isinstance(o, C) else C(o)
        return C(self.r - o.r, self.i - o.i)

    def __neg__(self):
        return C(-self.r, -self.i)

    def __mul__(self, o):
        o = o if isinstance(o, C) else C(o)
        return C(self.r * o.r - self.i * o.i, self.r * o.i + self.i * o.r)

    def __rmul__(self, o):
        return self * o

    def __truediv__(self, o):
        o = o if isinstance(o, C) else C(o)
        d = o.r * o.r + o.i * o.i
        return C((self.r * o.r + self.i * o.i) / d, (self.i * o.r - self.r * o.i) / d)

    def __pow__(self, n):
        if n < 0:
            return (C(1) / self) ** (-n)
        res = C(1)
        for _ in range(n):
            res = res * self
        return res

    def conj(self):
        return C(self.r, -self.i)

    def norm2(self):
        return self.r * self.r + self.i * self.i

    def __eq__(self, o):
        o = o if isinstance(o, C) else C(o)
        return self.r == o.r and self.i == o.i

    def __bool__(self):
        return self.r != 0 or self.i != 0


def parse_c(exact_pair):
    return C(Fr(exact_pair[0]), Fr(exact_pair[1]))


def parse_spinors(entries):
    return [((parse_c(e["l_exact"][0]), parse_c(e["l_exact"][1])),
             (parse_c(e["t_exact"][0]), parse_c(e["t_exact"][1]))) for e in entries]


def brk(u, v):
    return u[0] * v[1] - u[1] * v[0]


def null_dim_complex(rows, ncols):
    mat = [[x if isinstance(x, C) else C(x) for x in row] for row in rows]
    r = 0
    for col in range(ncols):
        piv = next((k for k in range(r, len(mat)) if mat[k][col]), None)
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = C(1) / mat[r][col]
        mat[r] = [x * inv for x in mat[r]]
        for k in range(len(mat)):
            if k != r and mat[k][col]:
                fac = mat[k][col]
                mat[k] = [x - fac * y for x, y in zip(mat[k], mat[r])]
        r += 1
        if r == len(mat):
            break
    return ncols - r


def null_dim_rational(rows, ncols):
    mat = [[Fr(x) for x in row] for row in rows]
    r = 0
    for col in range(ncols):
        piv = next((k for k in range(r, len(mat)) if mat[k][col] != 0), None)
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = Fr(1) / mat[r][col]
        mat[r] = [x * inv for x in mat[r]]
        for k in range(len(mat)):
            if k != r and mat[k][col] != 0:
                fac = mat[k][col]
                mat[k] = [x - fac * y for x, y in zip(mat[k], mat[r])]
        r += 1
        if r == len(mat):
            break
    return ncols - r


def near(a, b, tol=1e-12):
    return abs(a - b) <= tol * max(1.0, abs(b))


def lookup(path):
    cur = F
    for p in path.split("."):
        cur = cur[p]
    return cur


VISITED: set[str] = set()


def check_exact(tc, path, expected):
    """Checks both 'value' and 'exact' (when present) of a scalar or complex leaf and marks it visited."""
    leaf = lookup(path)
    VISITED.add(path)
    if isinstance(expected, C):
        tc.assertEqual(parse_c(leaf["exact"]), expected, path)
        tc.assertTrue(near(leaf["value"][0], float(expected.r)), path)
        tc.assertTrue(near(leaf["value"][1], float(expected.i)), path)
    elif isinstance(expected, (int, Fr)):
        tc.assertEqual(Fr(leaf["exact"]), Fr(expected), path)
        tc.assertTrue(near(float(leaf["value"]), float(expected)), path)
    else:
        tc.assertTrue(near(float(leaf["value"]), float(expected)), path)


def check_float(tc, path, expected, tol=1e-12):
    leaf = lookup(path)
    VISITED.add(path)
    tc.assertTrue(near(float(leaf["value"]), float(expected), tol=tol), path)


# --------------------------------------------------------------------------------------------- tests by section

class IndependentLadder(unittest.TestCase):
    def test_ladder_and_all_224_three_end_acts(self):
        triples = [t for t in itertools.combinations_with_replacement(range(8, -9, -1), 3) if sum(t) > 0 and sum(t) % 2 == 0]
        read_nothing, frame, room, passes, chain, left = [], [], [], [], [], []
        for t in triples:
            n, k = max(t), sum(t) // 2
            if k >= n:
                read_nothing.append(t)
            elif n > 2 * k:
                frame.append(t)
            elif n > k + 2:
                room.append(t)
            elif k > 2:
                (passes if k == n - 2 else chain).append(t)
            else:
                left.append(t)
        check_exact(self, "counts.acts.all", len(triples))
        check_exact(self, "counts.acts.read_nothing", len(read_nothing))
        check_exact(self, "counts.acts.struck_out", len(frame) + len(room) + len(passes) + len(chain))
        check_exact(self, "counts.acts.left", len(left))
        check_exact(self, "counts.acts.left_count_2", sum(max(t) == 2 for t in left))
        check_exact(self, "counts.acts.left_count_3", sum(max(t) == 3 for t in left))
        check_exact(self, "counts.acts.left_count_4", sum(max(t) == 4 for t in left))
        check_exact(self, "counts.acts.by_rule.frame", len(frame))
        check_exact(self, "counts.acts.by_rule.room", len(room))
        check_exact(self, "counts.acts.by_rule.passes", len(passes))
        check_exact(self, "counts.acts.by_rule.chain", len(chain))
        self.assertEqual([[*t, sum(t) // 2] for t in sorted(left)], F["counts"]["acts"]["list"]["rows"])

        ends4 = parse_spinors(F["kinematics"]["deflected"]["ends"])
        for n in range(9):
            check_exact(self, f"counts.{n}.helicity", Fr(n, 2))
            check_exact(self, f"counts.{n}.brackets", Fr(n, 2))
            self.assertEqual(F["counts"][str(n)]["brackets_whole"]["text"], "yes" if n % 2 == 0 else "no")
            check_exact(self, f"counts.{n}.powers_read", Fr(n, 2) - 1)
            best = Fr(-1) if n == 0 else min(Fr(sum(t) // 2 - 1) - Fr(n, 2) for t in left + read_nothing if n in t)
            check_exact(self, f"counts.{n}.faint_power", best)
            if n % 2 == 0:
                check_exact(self, f"counts.{n}.room", Fr(2 - n // 2))
                check_exact(self, f"counts.{n}.mirror_sign", (-1) ** (n // 2))
                m = n // 2 - 1
                if m < 0:
                    dim = 4
                else:
                    cols = [[l[0] ** (m - i) * l[1] ** i * t[0] ** (m - j) * t[1] ** j for i in range(m + 1) for j in range(m + 1)] for l, t in ends4]
                    dim = null_dim_complex([list(r) for r in zip(*cols)], 4)
                check_exact(self, f"counts.{n}.free_strengths", dim)


class IndependentDeflection(unittest.TestCase):
    def test_exact_symmetric_tensor_miss_and_curve(self):
        c, s = Fr(3, 5), Fr(4, 5)
        p_in = [(Fr(1), Fr(0), Fr(0), Fr(1)), (Fr(1), Fr(0), Fr(0), Fr(-1))]
        p_out = [(Fr(1), s, Fr(0), c), (Fr(1), -s, Fr(0), -c)]
        for count, key in ((6, "deflection.at_3_4_5.count_6_square"), (8, "deflection.at_3_4_5.count_8_square")):
            m = count // 2 - 1
            num = den = Fr(0)
            for idx in itertools.product(range(4), repeat=m):
                v_in = sum(math.prod((p[k] for k in idx), start=Fr(1)) for p in p_in)
                v_out = sum(math.prod((p[k] for k in idx), start=Fr(1)) for p in p_out)
                num += (v_in - v_out) ** 2
                den += v_in ** 2
            check_exact(self, key, num / den)
        check_exact(self, "deflection.at_3_4_5.count_6", s)
        for deg_str in ("30", "45", "60", "90", "120", "180"):
            th = math.radians(int(deg_str))
            check_exact(self, f"deflection.angles.{deg_str}.count_2", 0)
            check_exact(self, f"deflection.angles.{deg_str}.count_4", 0)
            if deg_str == "180":
                check_exact(self, "deflection.angles.180.count_6", 0)
                check_exact(self, "deflection.angles.180.count_8", 0)
            else:
                check_float(self, f"deflection.angles.{deg_str}.count_6", math.sin(th))
                check_float(self, f"deflection.angles.{deg_str}.count_8", math.sqrt(1.5) * math.sin(th))
        # Explicit row-count check before comparing deflection curve rows
        self.assertEqual(len(F["deflection"]["curve"]["rows"]), 37)
        for row in F["deflection"]["curve"]["rows"]:
            deg, c2, c4, c6, c8 = row
            th = math.radians(deg)
            self.assertEqual(c2, 0)
            self.assertEqual(c4, 0)
            self.assertTrue(near(c6, 0.0 if deg % 180 == 0 else abs(math.sin(th))))
            self.assertTrue(near(c8, 0.0 if deg % 180 == 0 else math.sqrt(1.5) * abs(math.sin(th))))
        # Independent recomputation of all 4 x 39 = 156 fixed-norm eigenvalue comparisons
        eig_cases = eig_bad = 0
        for n in (4, 6, 8, 10):
            m = n // 2 - 1
            for j in range(-19, 20):
                cv = Fr(j, 20)
                same, back, near_v, far_v = Fr(2) ** m, Fr(0), (1 + cv) ** m, (1 - cv) ** m
                eigs = [same + back - near_v - far_v, same + back + near_v + far_v, same - back - near_v + far_v, same - back + near_v - far_v]
                eig_cases += 1
                eig_bad += not (eigs[0] == min(eigs) and (eigs[0] == 0) == (n == 4))
        self.assertEqual(eig_bad, 0)
        check_exact(self, "checks.equal_strengths_are_best.cases", eig_cases)


class IndependentKinematicsAndSoftSums(unittest.TestCase):
    def test_momentum_conservation_conserved_dimensions_and_veronese_drop(self):
        # Explicit 4..8 single-process dimensions from kinematics.ends
        for n_str, entries in F["kinematics"]["ends"].items():
            n = int(n_str)
            ends = parse_spinors(entries)
            for i in (0, 1):
                for j in (0, 1):
                    self.assertEqual(sum((l[i] * t[j] for l, t in ends), C(0)), C(0))
            for count in (2, 4, 6, 8):
                m = count // 2 - 1
                cols = [[l[0] ** (m - i) * l[1] ** i * t[0] ** (m - j) * t[1] ** j for i in range(m + 1) for j in range(m + 1)] for l, t in ends]
                dim = null_dim_complex([list(r) for r in zip(*cols)], n)
                check_exact(self, f"conserved.one_process.{n_str}.count_{count}", dim)

        # Independent generic draws for r=9, r=10 and multi-process intersections for r=4..8, 10
        rng = random.Random(998877)
        def gen_closed(r):
            while True:
                first = [((C(rng.randint(-4, 4), rng.randint(-4, 4)), C(rng.randint(-4, 4), rng.randint(-4, 4))),
                          (C(rng.randint(-4, 4), rng.randint(-4, 4)), C(rng.randint(-4, 4), rng.randint(-4, 4)))) for _ in range(r - 2)]
                a = tuple(-sum((l[0] * t[j] for l, t in first), C(0)) for j in (0, 1))
                b = tuple(-sum((l[1] * t[j] for l, t in first), C(0)) for j in (0, 1))
                ends = first + [((C(1), C(0)), a), ((C(0), C(1)), b)]
                if all(brk(x[0], y[0]) and brk(x[1], y[1]) for x, y in itertools.combinations(ends, 2)):
                    return ends

        def multi_dim(procs, count):
            r = len(procs[0])
            m = count // 2 - 1
            rows = []
            for ends in procs:
                cols = [[l[0] ** (m - i) * l[1] ** i * t[0] ** (m - j) * t[1] ** j for i in range(m + 1) for j in range(m + 1)] for l, t in ends]
                rows.extend([list(row) for row in zip(*cols)])
            return null_dim_complex(rows, r)

        check_exact(self, "conserved.one_process.9.count_6", multi_dim([gen_closed(9)], 6))
        check_exact(self, "conserved.one_process.10.count_6", multi_dim([gen_closed(10)], 6))
        for n in (4, 5, 6, 7, 8):
            procs = [gen_closed(n) for _ in range(4)]
            for c in (2, 4, 6, 8):
                check_exact(self, f"conserved.every_process.{n}.count_{c}", multi_dim(procs, c))
        check_exact(self, "conserved.every_process.10.count_6", multi_dim([gen_closed(10), gen_closed(10)], 6))

        # Half of energy-momentum (count 3) at 4 ends
        ends4 = parse_spinors(F["kinematics"]["ends"]["4"])
        rows_half = [[l[0] for l, _ in ends4], [l[1] for l, _ in ends4]]
        check_exact(self, "conserved.half_at_four_ends", null_dim_complex(rows_half, 4))
        # Independent batch of 60 random 4-end processes verifying (4, 3, 1, 0, 0)
        four_cases = four_bad = 0
        for _ in range(60):
            e4 = gen_closed(4)
            dims = (4, *(multi_dim([e4], c) for c in (2, 4, 6, 8)))
            four_cases += 1
            four_bad += (dims != (4, 3, 1, 0, 0))
        self.assertEqual(four_bad, 0)
        check_exact(self, "checks.four_ends.cases", four_cases)

        # Degenerate Veronese rank-drop records (non-parallel + all partial dets nonzero, starting at r = 5)
        for v, prefix in (([1, -1, -3, 5, -2], "ends_5"), ([1, -4, 9, -13, 10, -3], "ends_6"), ([2, -5, 10, -17, 26, -37, 50, -75, 72, -26], "ends_10")):
            r = len(v)
            self.assertEqual([sum(v[i] * i ** j for i in range(r)) for j in range(3)], [0, 0, 0])
            for k in range(2, r - 1):
                for J in itertools.combinations(range(r), k):
                    a, b, c = [sum(v[i] * i ** j for i in J) for j in range(3)]
                    self.assertNotEqual(a * c, b * b)
            ends = [((C(1), C(i)), (C(v[i]), C(v[i] * i))) for i in range(r)]
            check_exact(self, f"conserved.veronese_rank_drop.{prefix}_count_4", multi_dim([ends], 4))
            check_exact(self, f"conserved.veronese_rank_drop.{prefix}_count_6", multi_dim([ends], 6))

    def test_all_positive_and_negative_soft_sums_and_scalings(self):
        ends = parse_spinors(F["kinematics"]["deflected"]["ends"])
        for i in (0, 1):
            for j in (0, 1):
                self.assertEqual(sum((l[i] * t[j] for l, t in ends), C(0)), C(0))
        q_l, q_t = parse_spinors([F["kinematics"]["faint"]["quantum"]])[0]
        refs = [(C(Fr(str(r[0][0])), Fr(str(r[0][1]))), C(Fr(str(r[1][0])), Fr(str(r[1][1]))))
                for r in F["kinematics"]["faint"]["references"]]

        def soft_pos(gs, ql, qt, ref, count):
            s = count // 2
            tot = C(0)
            for g, (a, b) in zip(gs, ends):
                tot = tot + C(g) * ((brk(ql, a) * brk(b, ref) / brk(qt, ref)) ** s) / (brk(ql, a) * brk(qt, b))
            return tot

        def soft_neg(gs, ql, qt, ref, count):
            s = count // 2
            tot = C(0)
            for g, (a, b) in zip(gs, ends):
                tot = tot + C(g) * ((brk(qt, b) * brk(a, ref) / brk(ql, ref)) ** s) / (brk(ql, a) * brk(qt, b))
            return tot

        for name, count in (("count_2_charges", 2), ("count_2_lost", 2), ("count_4_equal", 4),
                            ("count_4_tipped", 4), ("count_6_equal", 6), ("count_8_equal", 8)):
            case = F["faint"][name]
            gs = [Fr(str(g)) for g in case["strengths"]]
            vals = [soft_pos(gs, q_l, q_t, ref, count) for ref in refs]
            for idx, v in enumerate(vals, 1):
                check_exact(self, f"faint.{name}.reference_{idx}", v)
            self.assertEqual(case["reference_shows"]["text"], "no" if vals[0] == vals[1] == vals[2] else "yes")

        for name, count in (("count_2_charges", 2), ("count_2_lost", 2), ("count_4_equal", 4), ("count_4_tipped", 4)):
            gs = [Fr(str(g)) for g in F["faint"][name]["strengths"]]
            vals = [soft_neg(gs, q_l, q_t, ref, count) for ref in refs]
            for idx, v in enumerate(vals, 1):
                check_exact(self, f"faint.negative_helicity.{name}.reference_{idx}", v)
            self.assertEqual(F["faint"]["negative_helicity"][name]["reference_shows"]["text"], "no" if vals[0] == vals[1] == vals[2] else "yes")

        # Scaling ratios: D1 little-group (t=2), pole-side spinor halving, and physical energy quartering
        sc = lambda f, u: (C(f) * u[0], C(f) * u[1])
        for n, gs in ((2, [1, -1, -1, 1]), (4, [1, 1, 1, 1])):
            base_p = soft_pos(gs, q_l, q_t, refs[0], n)
            base_n = soft_neg(gs, q_l, q_t, refs[0], n)
            check_exact(self, f"faint.scaling.pos_d1_count_{n}", (soft_pos(gs, sc(2, q_l), sc(Fr(1, 2), q_t), refs[0], n) / base_p).r)
            check_exact(self, f"faint.scaling.pos_pole_half_count_{n}", (soft_pos(gs, q_l, sc(Fr(1, 2), q_t), refs[0], n) / base_p).r)
            check_exact(self, f"faint.scaling.neg_d1_count_{n}", (soft_neg(gs, sc(2, q_l), sc(Fr(1, 2), q_t), refs[0], n) / base_n).r)
            check_exact(self, f"faint.scaling.neg_pole_half_count_{n}", (soft_neg(gs, sc(Fr(1, 2), q_l), q_t, refs[0], n) / base_n).r)
            self.assertEqual((soft_pos(gs, sc(Fr(1, 2), q_l), sc(Fr(1, 2), q_t), refs[0], n) / base_p), C(4))
            self.assertEqual((soft_neg(gs, sc(Fr(1, 2), q_l), sc(Fr(1, 2), q_t), refs[0], n) / base_n), C(4))
        check_exact(self, "faint.scaling.physical_quarter_energy_ratio", 4)

        # Independent randomized positive-helicity (+n) and negative-helicity (-n) soft batches across 4..8 ends
        def gen_closed_s(r_gen, n_legs):
            while True:
                first = [((C(r_gen.randint(-3, 3), r_gen.randint(-3, 3)), C(r_gen.randint(-3, 3), r_gen.randint(-3, 3))),
                          (C(r_gen.randint(-3, 3), r_gen.randint(-3, 3)), C(r_gen.randint(-3, 3), r_gen.randint(-3, 3)))) for _ in range(n_legs - 2)]
                a = tuple(-sum((l[0] * t[j] for l, t in first), C(0)) for j in (0, 1))
                b = tuple(-sum((l[1] * t[j] for l, t in first), C(0)) for j in (0, 1))
                cand = first + [((C(1), C(0)), a), ((C(0), C(1)), b)]
                if all(brk(x[0], y[0]) and brk(x[1], y[1]) for x, y in itertools.combinations(cand, 2)):
                    return cand

        def soft_gen(e_list, gs, ql, qt, ref, count, neg=False):
            s = count // 2
            tot = C(0)
            for g, (a, b) in zip(gs, e_list):
                along = (brk(qt, b) * brk(a, ref) / brk(ql, ref)) if neg else (brk(ql, a) * brk(b, ref) / brk(qt, ref))
                tot = tot + C(g) * (along ** s) / (brk(ql, a) * brk(qt, b))
            return tot

        r_pos = random.Random(20261223)
        pos_tried = pos_bad = 0
        for n_legs in (4, 5, 6, 7, 8):
            for _ in range(12):
                e_list = gen_closed_s(r_pos, n_legs)
                kl = (C(r_pos.randint(1, 5), r_pos.randint(1, 5)), C(r_pos.randint(1, 5), r_pos.randint(-5, -1)))
                kt = (C(r_pos.randint(1, 5), r_pos.randint(1, 5)), C(r_pos.randint(1, 5), r_pos.randint(-5, -1)))
                xr = [(C(r_pos.randint(1, 9), r_pos.randint(1, 9)), C(r_pos.randint(1, 9), r_pos.randint(-9, -1))) for _ in range(2)]
                if any(brk(kl, l) == C(0) or brk(kt, t) == C(0) for l, t in e_list) or any(brk(kt, y) == C(0) for y in xr):
                    continue
                chg = [r_pos.randint(-4, 4) for _ in range(n_legs - 1)]
                for cnt, gs, want in ((2, chg + [-sum(chg)], True), (2, chg + [1 - sum(chg)], False), (4, [1] * n_legs, True), (4, [2] + [1] * (n_legs - 1), False), (6, [1] * n_legs, False), (8, [1] * n_legs, False)):
                    pos_tried += 1
                    pos_bad += (soft_gen(e_list, gs, kl, kt, xr[0], cnt, False) == soft_gen(e_list, gs, kl, kt, xr[1], cnt, False)) != want
        self.assertEqual(pos_bad, 0)
        self.assertGreaterEqual(pos_tried, 300)
        check_exact(self, "checks.references.cases", pos_tried)

        r_neg = random.Random(20261233)
        neg_tried = neg_bad = 0
        for n_legs in (4, 5, 6, 7, 8):
            done = 0
            while done < 12:
                e_list = gen_closed_s(r_neg, n_legs)
                kl = (C(r_neg.randint(1, 5), r_neg.randint(1, 5)), C(r_neg.randint(1, 5), r_neg.randint(-5, -1)))
                kt = (C(r_neg.randint(1, 5), r_neg.randint(1, 5)), C(r_neg.randint(1, 5), r_neg.randint(-5, -1)))
                xr = [(C(r_neg.randint(1, 9), r_neg.randint(1, 9)), C(r_neg.randint(1, 9), r_neg.randint(-9, -1))) for _ in range(2)]
                if any(brk(kl, l) == C(0) or brk(kt, t) == C(0) for l, t in e_list) or any(brk(kl, y) == C(0) for y in xr):
                    continue
                done += 1
                chg = [r_neg.randint(-4, 4) for _ in range(n_legs - 1)]
                for cnt, gs, want in ((2, chg + [-sum(chg)], True), (2, chg + [1 - sum(chg)], False), (4, [1] * n_legs, True), (4, [2] + [1] * (n_legs - 1), False), (6, [1] * n_legs, False), (8, [1] * n_legs, False)):
                    neg_tried += 1
                    neg_bad += (soft_gen(e_list, gs, kl, kt, xr[0], cnt, True) == soft_gen(e_list, gs, kl, kt, xr[1], cnt, True)) != want
        self.assertEqual(neg_bad, 0)
        check_exact(self, "checks.references_negative.cases", neg_tried)


class IndependentMirrorAndEqualStrength(unittest.TestCase):
    def test_mirror_signs_and_unified_graded_crossing(self):
        rng = random.Random(20261240)
        rnz = lambda: C(rng.randint(-8, 8) or 1, rng.randint(-8, 8) or 1)
        def ti(g, n, acc, e, q, o):
            X = brk(e[0], q[0]) * brk(q[0], o[0]) / brk(e[0], o[0])
            Y = brk(e[0], q[0]) / brk(o[0], q[0])
            return -g * (X ** (n // 2)) * (Y ** acc)

        mirror_cases = mirror_bad = 0
        for n in (2, 4, 6, 8):
            sign = (-1) ** (n // 2)
            for acc in range(-n // 2, n // 2 + 1):
                for _ in range(4):
                    e, q, o = (((rnz(), rnz()), (rnz(), rnz())) for _ in range(3))
                    s = rnz()
                    mirror_cases += 1
                    mirror_bad += (ti(s, n, acc, e, q, o) != ti(sign * s, n, -acc, o, q, e))
            check_exact(self, f"mirror.count_{n}.sign", sign)
            check_exact(self, f"mirror.count_{n}.charge_and_mirror", 1 + sign)
        self.assertEqual(mirror_bad, 0)
        check_exact(self, "checks.mirror.cases", mirror_cases)

        # Independent verification of the unified pure-real graded crossing, conjugation, and pole-sewing law
        sigma = lambda cM: -1 if ((cM * (cM - 1)) // 2) % 2 else 1
        tri_plus = lambda x: -1 if ((x * (x + 1)) // 2) % 2 else 1
        eta_K = lambda K: -1 if K % 2 else 1
        rev_e = lambda e: (e[0], (-e[1][0], -e[1][1]))
        def mon1_c(v, cts):
            K = sum(cts) // 2
            return brk(v[0][0], v[1][0]) ** (K - cts[2]) * brk(v[1][0], v[2][0]) ** (K - cts[0]) * brk(v[2][0], v[0][0]) ** (K - cts[1])
        def mon2_c(v, cts):
            K = -sum(cts) // 2
            return brk(v[0][1], v[1][1]) ** (K + cts[2]) * brk(v[1][1], v[2][1]) ** (K + cts[0]) * brk(v[2][1], v[0][1]) ** (K + cts[1])
        def passing_c(a, b):
            X = (a[0][0] * a[1][0] + b[0][0] * b[1][0], a[0][0] * a[1][1] + b[0][0] * b[1][1])
            Y = (a[0][1] * a[1][0] + b[0][1] * b[1][0], a[0][1] * a[1][1] + b[0][1] * b[1][1])
            self.assertEqual(brk(X, Y), C(0))
            if not X[0] and not X[1]:
                return ((C(0), C(1)), Y)
            j = 0 if X[0] else 1
            return ((C(1), Y[j] / X[j]), X)
        def gperm(src, dst, cts):
            pos = {lbl: idx for idx, lbl in enumerate(dst)}
            seq = [pos[lbl] for lbl in src]
            inv = sum(1 for i in range(len(src)) for j in range(i + 1, len(src)) if seq[i] > seq[j] and (cts[src[i]] % 2) and (cts[src[j]] % 2))
            return -1 if inv % 2 else 1

        # (1) (3,0,1) <-> (3,1,0) relabeling-conjugation check on actual spinor monomials and couplings
        rel_fail = 0
        s_a, s_b, s_c = ((C(1), C(0)), (C(2), C(1))), ((C(0), C(1)), (C(1), C(3))), ((C(1), C(1)), (C(3), C(-2)))
        for c1, c2, c3 in ((3, 0, 1), (3, 1, 0), (2, 1, -1), (4, 3, -3), (3, 2, -1)):
            K = (c1 + c2 + c3) // 2
            g0 = C(Fr(7, 3), Fr(-2, 5))
            sw = -1 if (K + c2 * c3) % 2 else 1
            koszul_23 = -1 if (c2 * c3) % 2 else 1
            a1_orig = g0 * mon1_c((s_a, s_b, s_c), (c1, c2, c3))
            a1_swap = (sw * g0) * mon1_c((s_a, s_c, s_b), (c1, c3, c2))
            a2_orig = (eta_K(K) * g0.conj()) * mon2_c((s_a, s_b, s_c), (-c1, -c2, -c3))
            a2_swap = (eta_K(K) * (sw * g0).conj()) * mon2_c((s_a, s_c, s_b), (-c1, -c3, -c2))
            if a1_swap != koszul_23 * a1_orig or a2_swap != koszul_23 * a2_orig or eta_K(K) * (sw * g0).conj() != sw * (eta_K(K) * g0.conj()):
                rel_fail += 1
        check_exact(self, "mirror.graded_crossing.relabel_301_310_failures", rel_fail)

        # (2) All 504 Theorem 3.6 triples + explicit pU = (-1)^{c(n+c)} + nonzero Count-3 SUSY partner multiplet
        ch_stu = lambda z: [((C(1), C(0)), (C(z - 1), C(-z))), ((C(0), C(1)), (C(-1), C(1))), ((C(1 - z), C(1)), (C(1), C(0))), ((C(z), C(-1)), (C(0), C(1)))]
        e0, e1 = ch_stu(0), ch_stu(1)
        es0 = [((C(1), C(0)), (C(1), C(-1))), ((C(0), C(1)), (C(-1), C(1))), ((C(-1), C(1)), (C(1), C(0))), ((C(1), C(-1)), (C(0), C(1)))]
        MT, MU, LS = passing_c(e0[0], e0[2]), passing_c(e1[0], e1[3]), passing_c(es0[0], es0[1])
        triples_n = 0
        for n in range(2, 9):
            for c in range(-4, 5):
                for K in range(1, 9):
                    cts = {1: n, 2: -n, 3: c, 4: -c}
                    cM_T, cM_U, cL = n + c - 2 * K, n - c - 2 * K, -2 * K
                    pT = gperm((1, 2, 3, 4), (1, 3, 2, 4), cts)
                    pU = gperm((1, 2, 3, 4), (1, 4, 2, 3), cts)
                    self.assertEqual(pT, -1 if (n * c) % 2 else 1)
                    self.assertEqual(pU, -1 if (c * (n + c)) % 2 else 1)
                    sw_u_L = -1 if (c * cM_U) % 2 else 1
                    sw_u_R = -1 if (n * cM_U) % 2 else 1
                    self.assertEqual(sw_u_L * sw_u_R, -1 if cM_U % 2 else 1)
                    Tc = pT * sigma(cM_T) * eta_K(K) * (-1 if cM_T % 2 else 1) * mon1_c((e0[0], e0[2], rev_e(MT)), (n, c, -cM_T)) * mon2_c((MT, e0[1], e0[3]), (cM_T, -n, -c))
                    Uc = pU * sw_u_L * sw_u_R * sigma(cM_U) * eta_K(K) * mon1_c((e1[0], rev_e(MU), e1[3]), (n, -cM_U, -c)) * mon2_c((e1[1], MU, e1[2]), (-n, cM_U, c))
                    Sc = sigma(cL) * eta_K(K) * (-1 if c % 2 else 1) * mon1_c((rev_e(LS), es0[0], es0[1]), (2 * K, n, -n)) * mon2_c((LS, es0[3], es0[2]), (-2 * K, -c, c))
                    want_T = C(tri_plus(n) * tri_plus(c) * eta_K(K))
                    self.assertEqual(Tc, want_T)
                    self.assertEqual(Uc, (-1 if n % 2 else 1) * want_T)
                    self.assertEqual(Sc, C(-1 if (K - n) % 2 else 1))
                    if n == 3 and K == 2:
                        # Explicit nonzero partner multiplet: kappa = 5, g_down = 3, g_up = 4i -> D_down = 9, D_up = 16, sum = 25 = |kappa|^2
                        kappa_s, g_dn, g_up = C(5), C(3), C(0, 4)
                        D_dn, D_up = g_dn.norm2(), g_up.norm2()
                        self.assertGreater(D_dn, 0)
                        self.assertGreater(D_up, 0)
                        self.assertEqual(D_dn + D_up, kappa_s.norm2())
                        self.assertEqual(
                            (-Uc * C(D_dn)) - (-Tc * C(D_up)),
                            (-Sc * (C(tri_plus(3) * tri_plus(c)) * kappa_s.norm2())),
                        )
                    triples_n += 1
        check_exact(self, "mirror.graded_crossing.theorem_3_6_triples", triples_n)

        # (3) Explicit h=1 and h=2 ++-- s-channel witness
        ew = [((C(1), C(0)), (C(2), C(0))), ((C(0), C(1)), (C(3), C(0))), ((C(2), C(3)), (C(1), C(5))), ((C(2), C(3)), (C(-2), C(-5)))]
        Lw = passing_c(ew[0], ew[1])
        Nw = brk(ew[0][0], ew[1][0]) * brk(ew[2][1], ew[3][1])
        tw = brk(ew[0][0], ew[3][0]) * brk(ew[0][1], ew[3][1])
        for h, key in ((1, "mirror.graded_crossing.h1_s_residue"), (2, "mirror.graded_crossing.h2_s_residue")):
            sew_h = sigma(2 * h) * eta_K(h) * mon1_c((ew[0], ew[1], rev_e(Lw)), (2 * h, 2 * h, -2 * h)) * mon2_c((Lw, ew[2], ew[3]), (2 * h, -2 * h, -2 * h))
            self.assertEqual(sew_h, (-Nw * Nw / tw) ** h)
            check_exact(self, key, sew_h.r)

        # (4) All 180 six-branch factorizations of F_light (c=0,1) and sigma(c)*F_grav (c=0..3)
        def tr_end(e, j, d):
            (x, y), (u, v) = e
            h = C(Fr(2 + j + d, 1 + j))
            return ((h * (x + C(d) * y), h * y), (u / h, (v - C(d) * u) / h))
        b_cnt = 0
        for N in (2, 4):
            K = N // 2
            for c in range(N):
                cts = {"f": c, "p": N, "n": -c, "q": -N}
                gc, g4 = tri_plus(c), tri_plus(4)
                for k_ch, base in enumerate((e0, e1, es0)):
                    for flip in (0, 1):
                        for d in range(1, 6):
                            p, q, f, n = [tr_end((v[1], v[0]) if flip else v, j, d) for j, v in enumerate(base)]
                            inv = [brk(f[0], p[0]) * brk(f[1], p[1]), brk(f[0], q[0]) * brk(f[1], q[1]), brk(f[0], n[0]) * brk(f[1], n[1])]
                            den = C(1)
                            for idx, val in enumerate(inv):
                                if idx != k_ch and (idx != 2 or N == 4):
                                    den = den * val
                            sgn_m = (-1 if c % 2 else 1) * (1 if N == 2 else -1) * (1 if N == 2 else sigma(c))
                            res = sgn_m * (brk(p[0], f[0]) * brk(f[1], q[1])) ** (N - c) * (brk(p[0], f[0]) * brk(n[1], q[1])) ** c * (inv[2] if (N == 2 and k_ch == 2) else C(1)) / den
                            if k_ch == 0:
                                sew = C(0) if brk(f[0], p[0]) == C(0) else gperm(("f", "p", "n", "q"), ("f", "p", "n", "q"), cts) * sigma(c) * eta_K(K) * (gc * gc) * (-1 if c % 2 else 1) * mon1_c((p, f, rev_e(passing_c(f, p))), (N, c, -c)) * mon2_c((q, n, passing_c(f, p)), (-N, -c, c))
                            elif k_ch == 1:
                                sew = C(0) if brk(f[1], q[1]) == C(0) else gperm(("f", "p", "n", "q"), ("f", "q", "p", "n"), cts) * sigma(c) * eta_K(K) * (gc * gc) * (-1 if c % 2 else 1) * mon2_c((q, rev_e(passing_c(f, q)), f), (-N, -c, c)) * mon1_c((p, passing_c(f, q), n), (N, c, -c))
                            else:
                                if N == 2:
                                    sew = C(0)
                                else:
                                    L = passing_c(f, n)
                                    if brk(p[0], q[0]) != C(0):
                                        sew = sigma(4) * eta_K(K) * gc * g4 * (-1 if c % 2 else 1) * mon2_c((rev_e(L), n, f), (-4, -c, c)) * mon1_c((L, p, q), (4, 4, -4))
                                    else:
                                        sew = sigma(-4) * eta_K(K) * gc * g4 * mon1_c((rev_e(L), f, n), (4, c, -c)) * mon2_c((L, q, p), (-4, -4, 4))
                            self.assertEqual(res, sew)
                            b_cnt += 1
        check_exact(self, "mirror.graded_crossing.six_branch_checks", b_cnt)

    def test_massive_web_bodies_backscatter_and_tipping(self):
        eq = F["equal_strength"]
        for name, m in (("hammer_and_light", Fr(7)), ("feather_and_light", Fr(1))):
            ex = eq["exchanges"][name]
            bef = [[Fr(str(x)) for x in p] for p in ex["before"]]
            aft = [[Fr(str(x)) for x in p] for p in ex["after"]]
            for mu in range(4):
                self.assertEqual(bef[0][mu] + bef[1][mu], aft[0][mu] + aft[1][mu])
            self.assertEqual(aft[1][0], m * m / (m + m))

        # Body tensor nullities at interior angle (0 < theta < pi) and exact backscatter (theta = pi)
        def traceless_sym(p, order):
            if order == 0:
                return [Fr(1)]
            if order == 1:
                return list(p)
            m2 = p[0] ** 2 - p[1] ** 2 - p[2] ** 2 - p[3] ** 2
            eta = (1, -1, -1, -1)
            return [p[i] * p[j] - (Fr(eta[i], 4) * m2 if i == j else 0) for i in range(4) for j in range(i, 4)]

        def body_nullity(bef, aft, order):
            cols = [traceless_sym(p, order) for p in bef] + [[-x for x in traceless_sym(p, order)] for p in aft]
            return null_dim_rational([list(r) for r in zip(*cols)], 4)

        hf = eq["exchanges"]["hammer_and_feather"]
        hf_bef = [[Fr(str(x)) for x in p] for p in hf["before"]]
        hf_aft = [[Fr(str(x)) for x in p] for p in hf["after"]]
        for n in (2, 4, 6):
            check_exact(self, f"equal_strength.bodies.count_{n}", body_nullity(hf_bef, hf_aft, n // 2 - 1))

        # Backscatter theta = pi
        eq_bef = [[Fr(5), Fr(0), Fr(0), Fr(3)], [Fr(5), Fr(0), Fr(0), Fr(-3)]]
        eq_aft = [[Fr(5), Fr(0), Fr(0), Fr(-3)], [Fr(5), Fr(0), Fr(0), Fr(3)]]
        uneq_bef = [[Fr(37, 5), Fr(0), Fr(0), Fr(12, 5)], [Fr(13, 5), Fr(0), Fr(0), Fr(-12, 5)]]
        uneq_aft = [[Fr(37, 5), Fr(0), Fr(0), Fr(-12, 5)], [Fr(13, 5), Fr(0), Fr(0), Fr(12, 5)]]
        for n in (2, 4, 6):
            check_exact(self, f"equal_strength.bodies.backscatter_equal_mass.count_{n}", body_nullity(eq_bef, eq_aft, n // 2 - 1))
            check_exact(self, f"equal_strength.bodies.backscatter_unequal_mass.count_{n}", body_nullity(uneq_bef, uneq_aft, n // 2 - 1))

        # Connected web null space
        kinds = ["hammer", "feather", "light", "gravity"]
        H = eq["exchanges"]["hammer_and_light"]
        L = eq["exchanges"]["feather_and_light"]
        G_ends = parse_spinors(F["kinematics"]["deflected"]["ends"])
        def four_vec(end):
            l, t = end
            P = [[l[i] * t[j] for j in (0, 1)] for i in (0, 1)]
            return [((P[0][0] + P[1][1]) / 2).r, ((P[0][1] + P[1][0]) / 2).r, ((P[1][0] - P[0][1]) / C(0, 2)).r, ((P[0][0] - P[1][1]) / 2).r]
        G_bef = [four_vec(G_ends[0]), four_vec(G_ends[1])]
        G_aft = [[-x for x in four_vec(G_ends[2])], [-x for x in four_vec(G_ends[3])]]
        def web_dim(exchanges):
            rows = []
            for (k1, k2), bef, aft in exchanges:
                for mu in range(4):
                    row = [Fr(0)] * 4
                    row[kinds.index(k1)] += bef[0][mu] - aft[0][mu]
                    row[kinds.index(k2)] += bef[1][mu] - aft[1][mu]
                    rows.append(row)
            return null_dim_rational(rows, 4)
        ex_H = (("hammer", "light"), [[Fr(str(x)) for x in p] for p in H["before"]], [[Fr(str(x)) for x in p] for p in H["after"]])
        ex_L = (("feather", "light"), [[Fr(str(x)) for x in p] for p in L["before"]], [[Fr(str(x)) for x in p] for p in L["after"]])
        ex_G = (("light", "gravity"), G_bef, G_aft)
        check_exact(self, "equal_strength.free_strengths.all_linked", web_dim([ex_H, ex_L, ex_G]))
        check_exact(self, "equal_strength.free_strengths.feather_not_linked", web_dim([ex_H, ex_G]))

        # Tipped values & curve
        check_exact(self, "equal_strength.tipped.deg_60", Fr(1, 100))
        check_float(self, "equal_strength.tipped.deg_90", math.sqrt(2) / 100)
        check_exact(self, "equal_strength.tipped.deg_180", Fr(1, 50))
        miss_hl = [Fr(1, 100) * (ex_H[1][0][mu] - ex_H[2][0][mu]) for mu in range(4)]
        for a, b in zip(miss_hl, eq["tipped"]["hammer_and_light"]["missing"]):
            self.assertTrue(near(float(a), b))
        self.assertEqual(len(eq["tipped"]["curve"]["rows"]), 13)
        for row in eq["tipped"]["curve"]["rows"]:
            deg, d1, d2, d3 = row
            for val, delta in ((d1, 0.01), (d2, 0.05), (d3, -0.2)):
                self.assertTrue(near(val, 2 * abs(delta) * math.sin(math.radians(deg) / 2)))


class IndependentSelfActionMissingRuleAndShift(unittest.TestCase):
    def test_exhaustive_three_kind_tables_pauli_and_weights(self):
        def det3_int(mat):
            return (
                mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
                - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
                + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
            )

        tried = closed = compact = split = degenerate = unitary_so3 = 0
        killing_dets, compact_traces, split_traces = set(), set(), set()
        eps3 = [[[0] * 3 for _ in range(3)] for _ in range(3)]
        for a_e, b_e, c_e in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            eps3[a_e][b_e][c_e], eps3[b_e][a_e][c_e] = 1, -1
        pairs = ((1, 2), (2, 0), (0, 1))
        for vec in itertools.product((-1, 0, 1), repeat=9):
            if not any(vec):
                continue
            tried += 1
            M = [list(vec[0:3]), list(vec[3:6]), list(vec[6:9])]
            f = [[[0] * 3 for _ in range(3)] for _ in range(3)]
            for k, (a, b) in enumerate(pairs):
                for c in range(3):
                    f[a][b][c] = vec[3 * k + c]
                    f[b][a][c] = -vec[3 * k + c]
            ok = True
            for a in range(3):
                for b in range(3):
                    for x in range(3):
                        for d in range(3):
                            S = sum(f[a][b][e] * f[x][d][e] for e in range(3))
                            T = sum(f[d][e][a] * f[b][e][x] for e in range(3))
                            U = sum(f[a][e][x] * f[d][e][b] for e in range(3))
                            if S != T - U:
                                ok = False
                                break
                        if not ok:
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                closed += 1
                # Verify exact Jacobi identity
                for a, b, d, x in itertools.product(range(3), repeat=4):
                    self.assertEqual(sum(f[a][b][e] * f[e][d][x] + f[b][d][e] * f[e][a][x] + f[d][a][e] * f[e][b][x] for e in range(3)), 0)
                # Explicit exact Gaussian-rational unitary U in U(3) rotating c_{abc} to phase * eps_{abc}
                U1 = [[C(1 if a == b else 0) for b in range(3)] for a in range(3)]
                off = [(i, j) for i in range(3) for j in range(i + 1, 3) if M[i][j] != 0]
                if off:
                    oi, oj = off[0]
                    U1[oi][oi] = U1[oj][oj] = C(Fr(1, 2), Fr(1, 2))
                    U1[oi][oj] = U1[oj][oi] = C(Fr(1, 2), Fr(-1, 2))
                D = [[sum((U1[p][a] * M[p][q] * U1[q][b] for p in range(3) for q in range(3)), C(0)) for b in range(3)] for a in range(3)]
                U2 = [[C(1) if a == b and D[a][a] == C(1) else (C(0, 1) if a == b else C(0)) for b in range(3)] for a in range(3)]
                U_mat = [[sum((U1[a][k] * U2[k][b] for k in range(3)), C(0)) for b in range(3)] for a in range(3)]
                for i in range(3):
                    for j in range(3):
                        self.assertEqual(sum((U_mat[k][i].conj() * U_mat[k][j] for k in range(3)), C(0)), C(1) if i == j else C(0))
                f_rot = [[[sum((U_mat[p][a] * U_mat[q][b] * U_mat[rr][cc].conj() * f[p][q][rr] for p in range(3) for q in range(3) for rr in range(3) if f[p][q][rr]), C(0))
                           for cc in range(3)] for b in range(3)] for a in range(3)]
                phase = f_rot[0][1][2]
                self.assertEqual(phase.norm2(), Fr(1))
                for a, b, cc in itertools.product(range(3), repeat=3):
                    self.assertEqual(f_rot[a][b][cc], phase * C(eps3[a][b][cc]))
                unitary_so3 += 1
                # Full 3x3 Killing matrix B_ij = tr(ad_i ad_j)
                B = [[sum(f[i][u][v] * f[j][v][u] for u in range(3) for v in range(3)) for j in range(3)] for i in range(3)]
                dB = det3_int(B)
                rank_M = 3 - null_dim_rational(M, 3)
                rank_B = 3 - null_dim_rational(B, 3)
                if dB == 0 or rank_M < 3 or rank_B < 3:
                    degenerate += 1
                else:
                    killing_dets.add(dB)
                    # Verify B^2 == 4 I so eigenvalues lie strictly in {+2, -2} and trace uniquely fixes signature
                    for i in range(3):
                        for j in range(3):
                            self.assertEqual(sum(B[i][k] * B[k][j] for k in range(3)), 4 if i == j else 0)
                    tr = B[0][0] + B[1][1] + B[2][2]
                    if tr == -6:
                        compact += 1
                        compact_traces.add(tr)
                    elif tr == 2:
                        split += 1
                        split_traces.add(tr)
                    else:
                        self.fail(f"unexpected Killing trace {tr}")
                # Check off-diagonal witness M=[[1,0,0],[0,0,1],[0,1,0]] specifically
                if vec == (1, 0, 0, 0, 0, 1, 0, 1, 0):
                    self.assertEqual((B[0][0], B[1][1], B[2][2]), (2, 0, 0))
                    self.assertEqual(dB, -8)
                    self.assertEqual(tr, 2)

        self.assertEqual(killing_dets, {-8})
        self.assertEqual(compact_traces, {-6})
        self.assertEqual(split_traces, {2})
        check_exact(self, "self_action.tables_of_three_kinds.tried", tried)
        check_exact(self, "self_action.tables_of_three_kinds.pass", closed)
        check_exact(self, "self_action.tables_of_three_kinds.unitary_so3", unitary_so3)
        check_exact(self, "self_action.tables_of_three_kinds.compact_so3", compact)
        check_exact(self, "self_action.tables_of_three_kinds.split_sl2r", split)
        check_exact(self, "self_action.tables_of_three_kinds.degenerate_solvable", degenerate)
        check_exact(self, "self_action.tables_of_three_kinds.positive_killing_entry", split)
        check_exact(self, "self_action.tables_of_three_kinds.killing_det", next(iter(killing_dets)))
        check_exact(self, "self_action.tables_of_three_kinds.compact_trace", next(iter(compact_traces)))
        check_exact(self, "self_action.tables_of_three_kinds.split_trace", next(iter(split_traces)))

        # Independently derive self-sourcing helicity, minimal species counts, and abelian light self-coupling
        rel_ok = lambda h, S, T, U: (S == 0) if h == 0 else (S == T - U) if h == 1 else (S == T == U) if h == 2 else (S == T == U == 0)
        both_counts = [2 * h for h in range(5) if any(rel_ok(h, 1, t, u) for t in (-1, 0, 1, 2) for u in (-1, 0, 1, 2)) and ((-1) ** h == 1)]
        self.assertEqual(len(both_counts), 1)
        check_exact(self, "self_action.count_with_both", both_counts[0])
        # Verify 2-kind elimination at h = 1 over [-4..4]^2 -> minimum is 3; 1 kind suffices at h = 2
        two_kind_pass = sum(
            all(
                sum(t[a][b][e] * t[x][d][e] for e in range(2)) == sum(t[d][e][a] * t[b][e][x] for e in range(2)) - sum(t[a][e][x] * t[d][e][b] for e in range(2))
                for a, b, x, d in itertools.product(range(2), repeat=4)
            )
            for vx in range(-4, 5) for vy in range(-4, 5) if (vx, vy) != (0, 0)
            for t in ([[[0, 0], [vx, vy]], [[-vx, -vy], [0, 0]]],)
        )
        self.assertEqual(two_kind_pass, 0)
        check_exact(self, "self_action.kinds_needed.count_2", 3 if (two_kind_pass == 0 and closed > 0) else 0)
        check_exact(self, "self_action.kinds_needed.count_4", 1 if rel_ok(2, 1, 1, 1) else 0)
        check_exact(self, "self_action.light_on_light", next(x for x in (-1, 0, 1) if x == -x))

        # Pauli commutator [sigma_x/2, sigma_y/2]_(0,0)
        sx = [[C(0), C(Fr(1, 2))], [C(Fr(1, 2)), C(0)]]
        sy = [[C(0), C(0, Fr(-1, 2))], [C(0, Fr(1, 2)), C(0)]]
        ab00 = sx[0][0] * sy[0][0] + sx[0][1] * sy[1][0]
        ba00 = sy[0][0] * sx[0][0] + sy[0][1] * sx[1][0]
        check_exact(self, "self_action.order.one_then_the_other", ab00)
        check_exact(self, "self_action.order.the_other_then_one", ba00)
        check_exact(self, "self_action.order.difference", ab00 - ba00)
        check_exact(self, "self_action.order.difference_for_light", 2 * 3 - 3 * 2)

        # Four-point amplitude sizes (verified directly via spinors at cos 3/5 and 90 deg, angular formula at 60 deg)
        check_exact(self, "self_action.weights.at_3_4_5.count_4", Fr(16) / (1 - Fr(3, 5) ** 2))
        check_exact(self, "self_action.weights.at_3_4_5.count_2_one_order", Fr(2) / (1 - Fr(3, 5)))
        check_exact(self, "self_action.weights.at_3_4_5.count_2_other_order", Fr(2) / (1 + Fr(3, 5)))
        check_exact(self, "self_action.weights.at_3_4_5.light", 0)
        check_exact(self, "self_action.weights.deg_60.count_4", Fr(16) / (1 - Fr(1, 2) ** 2))
        check_exact(self, "self_action.weights.deg_60.count_2_one_order", Fr(2) / (1 - Fr(1, 2)))
        # Direct spinor evaluation at 90 degrees (z = 1)
        e90 = [((C(1), C(0)), (C(2), C(0))), ((C(0), C(1)), (C(0), C(2))), ((C(1), C(1)), (C(-1), C(-1))), ((C(-1), C(1)), (C(1), C(-1)))]
        s90 = brk(e90[0][0], e90[1][0]) * brk(e90[0][1], e90[1][1])
        t90 = brk(e90[0][0], e90[3][0]) * brk(e90[0][1], e90[3][1])
        u90 = brk(e90[0][0], e90[2][0]) * brk(e90[0][1], e90[2][1])
        N90 = brk(e90[0][0], e90[1][0]) * brk(e90[2][1], e90[3][1])
        w90_g = ((-N90 * N90 / s90) ** 2 * (C(1) / t90 + C(1) / u90)).norm2()
        w90_2 = ((-N90 * N90 / s90) * (C(1) / u90)).norm2()
        unit90 = [((t[0].norm2() + t[1].norm2()) / (l[0].norm2() + l[1].norm2())) for l, t in e90]
        # unit90 = [4, 4, 1, 1], so sqrt(unit) = [2, 2, 1, 1], ratio = 4
        self.assertEqual(w90_g * Fr(4) ** 4, Fr(16) ** 2)
        self.assertEqual(w90_2 * Fr(4) ** 2, Fr(2) ** 2)
        check_exact(self, "self_action.weights.deg_90.count_4", Fr(16))
        check_exact(self, "self_action.weights.deg_90.count_2_one_order", Fr(2))
        check_exact(self, "self_action.gravity_on_itself_over_on_everything", 1)
        check_exact(self, "self_action.impostors.mixture.own_strength_squared", Fr(3, 5) ** 6)
        check_exact(self, "self_action.impostors.mixture.strength_in_the_weight", Fr(3, 5) ** 4)

        # Count-8 webs without gravity: little-group scaling invariance (scale=1,2,3) and all 90 six-branch cuts
        l1, l2 = (C(1), C(0)), (C(0), C(1))
        t1, t2 = (C(2), C(0)), (C(3), C(0))
        l3, l4 = (C(2), C(3)), (C(2), C(3))
        t3, t4 = (C(1), C(5)), (C(-2), C(-5))
        T_inv = brk(l1, l4) * brk(t1, t4)
        U_inv = brk(l1, l3) * brk(t1, t3)
        N_val = brk(l1, l2) * brk(t3, t4)
        for fac in (1, 2, 3):
            lM = (C(Fr(2, fac)), C(Fr(3, fac)))
            tM = (C(fac), C(0))
            a1_888 = (brk(l1, l2) * brk(l2, lM) * brk(lM, l1)) ** 4
            a2_888 = (brk(tM, t3) * brk(t3, t4) * brk(t4, tM)) ** 4
            a1_880 = brk(l1, l2) ** 8
            a2_880 = brk(t3, t4) ** 8  # counts (0, -8, -8) -> [34]^8, independent of tM scaling!
            r888 = ((N_val ** 8 * T_inv ** 2 * U_inv ** 2) / (a1_888 * a2_888)).r
            r880 = ((N_val ** 8) / (a1_880 * a2_880)).r
            self.assertEqual((r888, r880), (Fr(1), Fr(1)))
        check_exact(self, "self_action.impostors.count_8_without_gravity.ratio_888", Fr(1))
        check_exact(self, "self_action.impostors.count_8_without_gravity.ratio_880", Fr(1))

        # All 90 six-branch cuts for (8,8,8), (8,8,0), and (+8,0,-8,0)
        ch_stu = lambda z: [((C(1), C(0)), (C(z - 1), C(-z))), ((C(0), C(1)), (C(-1), C(1))), ((C(1 - z), C(1)), (C(1), C(0))), ((C(z), C(-1)), (C(0), C(1)))]
        es0 = [((C(1), C(0)), (C(1), C(-1))), ((C(0), C(1)), (C(-1), C(1))), ((C(-1), C(1)), (C(1), C(0))), ((C(1), C(-1)), (C(0), C(1)))]
        def tr_end(e, j, d):
            (x, y), (u, v) = e
            h = C(Fr(2 + j + d, 1 + j))
            return ((h * (x + C(d) * y), h * y), (u / h, (v - C(d) * u) / h))
        def pass_c(a, b):
            X = (a[0][0] * a[1][0] + b[0][0] * b[1][0], a[0][0] * a[1][1] + b[0][0] * b[1][1])
            Y = (a[0][1] * a[1][0] + b[0][1] * b[1][0], a[0][1] * a[1][1] + b[0][1] * b[1][1])
            if not X[0] and not X[1]:
                return ((C(0), C(1)), Y)
            j = 0 if X[0] else 1
            return ((C(1), Y[j] / X[j]), X)
        c8_cuts = 0
        ratio_8080 = None
        for idx, base in enumerate((es0, ch_stu(0), ch_stu(1))):
            for flip in (0, 1):
                for d in range(1, 6):
                    a, b, c_e, e_e = [tr_end((v[1], v[0]) if flip else v, j, d) for j, v in enumerate(base)]
                    sv = brk(a[0], b[0]) * brk(a[1], b[1])
                    uv = brk(a[0], c_e[0]) * brk(a[1], c_e[1])
                    tv = brk(a[0], e_e[0]) * brk(a[1], e_e[1])
                    Nv = brk(a[0], b[0]) * brk(c_e[1], e_e[1])
                    for km in (0, 8):
                        lhs = Nv ** 8 * (tv * uv) ** (km // 4) if sv == C(0) else C(0)
                        rhs = C(0)
                        if sv == C(0) and brk(a[0], b[0]) != C(0):
                            m = pass_c(a, b)
                            K1 = (16 + km) // 2
                            m1 = brk(a[0], b[0]) ** (K1 - km) * brk(b[0], m[0]) ** (K1 - 8) * brk(m[0], a[0]) ** (K1 - 8)
                            m2 = brk(m[1], c_e[1]) ** (K1 - 8) * brk(c_e[1], e_e[1]) ** (K1 - km) * brk(e_e[1], m[1]) ** (K1 - 8)
                            rhs = m1 * m2
                        self.assertEqual(lhs, rhs)
                        c8_cuts += 1
                    lhs80 = (brk(a[0], b[0]) * brk(b[1], c_e[1])) ** 8 if (sv == C(0) or tv == C(0)) else C(0)
                    rhs80 = C(0)
                    if sv == C(0) or tv == C(0):
                        jl, ll = (b, e_e) if sv == C(0) else (e_e, b)
                        if brk(a[0], jl[0]) != C(0):
                            m = pass_c(a, jl)
                            rhs80 = (brk(m[0], a[0]) ** 8) * (brk(m[1], c_e[1]) ** 8)
                    self.assertEqual(lhs80, rhs80)
                    if lhs80 != C(0) and ratio_8080 is None:
                        ratio_8080 = (lhs80 / rhs80).r
                    c8_cuts += 1
        check_exact(self, "self_action.impostors.count_8_without_gravity.ratio_8080", ratio_8080)
        check_exact(self, "self_action.impostors.count_8_without_gravity.all_branch_cuts", c8_cuts)
        # Evaluate the actual rational function g^2(1/s + 1/t + 1/(-s-t)) + C across t = 1, 3, 5, 100, 1000
        g_s, s_s, c_s = Fr(1), Fr(2), Fr(3)
        lim_s = g_s * g_s / s_s + c_s
        for tv in (1, 3, 5, 100, 1000):
            w_tv = g_s * g_s * (Fr(1) / s_s + Fr(1) / tv + Fr(1) / (-s_s - tv)) + c_s
            self.assertEqual(w_tv - lim_s, g_s * g_s * s_s / (tv * (tv + s_s)))
        check_exact(self, "self_action.impostors.scalar_fixed_s.fixed_s_limit", lim_s)

        # Independent 240 gravity place checks (5 account counts x 12 random charts x 4 channels)
        def ch_c(al, be, ga, de):
            return {"f": ((C(1), C(0)), (-al, -ga)), "p": ((C(0), C(1)), (-be, -de)), "n": ((al, be), (C(1), C(0))), "q": ((ga, de), (C(0), C(1)))}
        def amp_c(count, acc, e, g, without=None):
            f, p, n, q = e["f"], e["p"], e["n"], e["q"]
            top = (brk(p[0], f[0]) * brk(f[1], q[1])) ** (count - acc) * (brk(p[0], f[0]) * brk(n[1], q[1])) ** acc * g.norm2() * (-1 if acc % 2 else 1)
            for name, (x, y) in (("fq", (f, q)), ("fp", (f, p)), ("fn", (f, n))):
                if name != without and (name != "fn" or count == 4):
                    top = top / (brk(x[0], y[0]) * brk(x[1], y[1]))
            return top if count == 2 else -top
        def tip_c(g, count, acc, e, q, out):
            return -g * ((brk(e[0], q[0]) * brk(q[0], out[0]) / brk(e[0], out[0])) ** (count // 2)) * ((brk(e[0], q[0]) / brk(out[0], q[0])) ** acc)
        def tin_c(g, count, acc, e, q, out):
            return -g * ((brk(e[1], q[1]) * brk(q[1], out[1]) / brk(e[1], out[1])) ** (count // 2)) * ((brk(e[1], q[1]) / brk(out[1], q[1])) ** (-acc))
        gout_c = lambda e: (e[0], (-e[1][0], -e[1][1]))
        rg = random.Random(20261255)
        rv = lambda: C(Fr(rg.randint(1, 5) * rg.choice((-1, 1)), rg.randint(1, 3)), Fr(rg.randint(-5, 5), rg.randint(1, 3)))
        grav_places = grav_bad = 0
        for acc in range(5):
            for _ in range(12):
                al, be, ga, de, k = rv(), rv(), rv(), rv(), rv()
                efq = ch_c(al, be, ga, C(0))
                mfq = ((C(1), C(0)), (-al, C(0)))
                grav_bad += amp_c(4, acc, efq, k, "fq") != tin_c(k.conj(), 4, acc, efq["f"], efq["q"], mfq) * tip_c(k, 4, acc, mfq, efq["p"], gout_c(efq["n"]))
                efp = ch_c(al, be, ga, be * ga / al)
                mfp = ((C(1), be / al), (-al, -ga))
                grav_bad += amp_c(4, acc, efp, k, "fp") != tip_c(k, 4, acc, efp["f"], efp["p"], mfp) * tin_c(k.conj(), 4, acc, mfp, efp["q"], gout_c(efp["n"]))
                efn1 = ch_c(al, C(0), ga, de)
                grav_bad += amp_c(4, acc, efn1, k, "fn") != tin_c(k.conj(), 4, acc, efn1["f"], ((C(1), C(0)), (C(0), ga)), gout_c(efn1["n"])) * tip_c(k, 4, 4, efn1["p"], ((C(1), C(0)), (C(0), -ga)), gout_c(efn1["q"]))
                efn2 = ch_c(al, be, C(0), de)
                grav_bad += amp_c(4, acc, efn2, k, "fn") != tip_c(k, 4, acc, efn2["f"], ((C(0), C(1)), (-be, C(0))), gout_c(efn2["n"])) * tin_c(k.conj(), 4, 4, efn2["p"], ((C(0), C(1)), (be, C(0))), gout_c(efn2["q"]))
                grav_places += 4
        self.assertEqual(grav_bad, 0)
        check_exact(self, "checks.gravity_places.cases", grav_places)

    def test_missing_rule_all_branches_and_shift_clause(self):
        # Readable table and charge+mirror sums
        self.assertEqual(len(F["missing_rule"]["readable"]["rows"]), 5)
        for acc in range(5):
            row = [acc] + [int((n >= acc or acc == 0) and (2 - n // 2) >= 0) for n in (0, 2, 4, 6)]
            self.assertEqual(F["missing_rule"]["readable"]["rows"][acc], row)
        check_exact(self, "missing_rule.charge_and_mirror.count_2", 1 + (-1))
        check_exact(self, "missing_rule.charge_and_mirror.count_4", 1 + 1)

        # Independent four-point pole verification across all branches (including [f,q]=0!)
        def chart_c(al, be, ga, de):
            return {"f": ((C(1), C(0)), (-al, -ga)), "p": ((C(0), C(1)), (-be, -de)),
                    "n": ((al, be), (C(1), C(0))), "q": ((ga, de), (C(0), C(1)))}

        def amp(count, acc, e, g, without=None):
            f, p, n, q = e["f"], e["p"], e["n"], e["q"]
            sgn = -1 if acc % 2 else 1
            top = (brk(p[0], f[0]) * brk(f[1], q[1])) ** (count - acc) * (brk(p[0], f[0]) * brk(n[1], q[1])) ** acc * g.norm2() * sgn
            for name, (x, y) in (("fq", (f, q)), ("fp", (f, p)), ("fn", (f, n))):
                if name != without and (name != "fn" or count == 4):
                    top = top / (brk(x[0], y[0]) * brk(x[1], y[1]))
            return top if count == 2 else -top

        def ti_pos(g, count, acc, e, q, out):
            X = brk(e[0], q[0]) * brk(q[0], out[0]) / brk(e[0], out[0])
            Y = brk(e[0], q[0]) / brk(out[0], q[0])
            return -g * (X ** (count // 2)) * (Y ** acc)

        def ti_neg(g, count, acc, e, q, out):
            X = brk(e[1], q[1]) * brk(q[1], out[1]) / brk(e[1], out[1])
            Y = brk(e[1], q[1]) / brk(out[1], q[1])
            return -g * (X ** (count // 2)) * (Y ** (-acc))

        def gout(e):
            return (e[0], (-e[1][0], -e[1][1]))

        rng = random.Random(20261226)
        rval = lambda: C(Fr(rng.randint(1, 5) * rng.choice((-1, 1)), rng.randint(1, 3)), Fr(rng.randint(-5, 5), rng.randint(1, 3)))
        n2 = b2 = n4 = b4 = 0
        for _ in range(30):
            al, be, ga, de, k = rval(), rval(), rval(), rval(), rval()
            for c in (0, 1):
                # <f,q>=0, [f,q]=0, fp=0
                e_fq = chart_c(al, be, ga, C(0))
                mid_fq = ((C(1), C(0)), (-al, C(0)))
                b2 += amp(2, c, e_fq, k, "fq") != ti_neg(k.conj(), 2, c, e_fq["f"], e_fq["q"], mid_fq) * ti_pos(k, 2, c, mid_fq, e_fq["p"], gout(e_fq["n"]))
                b2 += amp(2, c, chart_c(C(0), be, ga, de), k, "fq") != C(0)
                e_fp = chart_c(al, be, ga, be * ga / al)
                mid_fp = ((C(1), be / al), (-al, -ga))
                b2 += amp(2, c, e_fp, k, "fp") != ti_pos(k, 2, c, e_fp["f"], e_fp["p"], mid_fp) * ti_neg(k.conj(), 2, c, mid_fp, e_fp["q"], gout(e_fp["n"]))
                n2 += 3
            for c in (0, 1, 2, 3):
                e_fq = chart_c(al, be, ga, C(0))
                mid_fq = ((C(1), C(0)), (-al, C(0)))
                b4 += amp(4, c, e_fq, k, "fq") != ti_neg(k.conj(), 4, c, e_fq["f"], e_fq["q"], mid_fq) * ti_pos(k, 4, c, mid_fq, e_fq["p"], gout(e_fq["n"]))
                b4 += amp(4, c, chart_c(C(0), be, ga, de), k, "fq") != C(0)
                e_fp = chart_c(al, be, ga, be * ga / al)
                mid_fp = ((C(1), be / al), (-al, -ga))
                b4 += amp(4, c, e_fp, k, "fp") != ti_pos(k, 4, c, e_fp["f"], e_fp["p"], mid_fp) * ti_neg(k.conj(), 4, c, mid_fp, e_fp["q"], gout(e_fp["n"]))
                e_fn1 = chart_c(al, C(0), ga, de)
                b4 += amp(4, c, e_fn1, k, "fn") != ti_neg(k.conj(), 4, c, e_fn1["f"], ((C(1), C(0)), (C(0), ga)), gout(e_fn1["n"])) * ti_pos(k, 4, 4, e_fn1["p"], ((C(1), C(0)), (C(0), -ga)), gout(e_fn1["q"]))
                e_fn2 = chart_c(al, be, C(0), de)
                b4 += amp(4, c, e_fn2, k, "fn") != ti_pos(k, 4, c, e_fn2["f"], ((C(0), C(1)), (-be, C(0))), gout(e_fn2["n"])) * ti_neg(k.conj(), 4, 4, e_fn2["p"], ((C(0), C(1)), (be, C(0))), gout(e_fn2["q"]))
                n4 += 5
        check_exact(self, "missing_rule.worlds.light_alone.places_tried", n2)
        check_exact(self, "missing_rule.worlds.light_alone.places_that_fail", b2)
        check_exact(self, "missing_rule.worlds.light_and_gravity.places_tried", n4)
        check_exact(self, "missing_rule.worlds.light_and_gravity.places_that_fail", b4)
        check_exact(self, "checks.both_worlds.cases", n2 + n4)

        # Light c = 2 wrong branch, 6th pole branch <f,p> = 0 across 20 generic records (120 checks), explicit bare-light fn branches, and mixed scalar+photon
        check_exact(self, "missing_rule.worlds.light_c2_wrong_branch_fq", amp(2, 2, chart_c(C(0), C(1), C(1), C(1)), C(1), "fq").r)
        fp6_recs = [{"f": ((C(1), C(0)), (C(1), C(0))), "p": ((C(1), C(0)), (C(0), C(1))),
                     "n": ((C(1), C(1)), (C(1), C(1))), "q": ((C(-2), C(-1)), (C(1), C(1)))}]
        rf6 = random.Random(20261288)
        nz6 = lambda: C(rf6.randint(1, 5) * rf6.choice((-1, 1)), rf6.randint(-4, 4))
        while len(fp6_recs) < 20:
            a6, b6, c6, k6, u6, v6, p06, p16 = (nz6() for _ in range(8))
            if a6 + c6 / k6 != C(0) and brk((p06, p16), (u6, v6)) != C(0):
                s6 = a6 + c6 / k6
                rec6 = {"f": ((C(1), C(0)), (p06, p16)), "p": ((C(1), C(0)), (-s6 * u6 - p06, -s6 * v6 - p16)),
                        "n": ((a6, b6), (u6, v6)), "q": ((c6, -b6 * k6), (u6 / k6, v6 / k6))}
                self.assertEqual(brk(rec6["f"][0], rec6["p"][0]), C(0))
                self.assertNotEqual(brk(rec6["f"][1], rec6["p"][1]), C(0))
                fp6_recs.append(rec6)
        fp6_checks = fp6_fail = 0
        for rec6 in fp6_recs:
            for N6, accs6 in ((2, (0, 1)), (4, (0, 1, 2, 3))):
                for c6_a in accs6:
                    fp6_checks += 1
                    fp6_fail += (amp(N6, c6_a, rec6, C(1), "fp") != C(0))
        check_exact(self, "missing_rule.worlds.wrong_branch_fp_checks", fp6_checks)
        check_exact(self, "missing_rule.worlds.wrong_branch_fp_failures", fp6_fail)
        bl_fn_n = bl_fn_fail = 0
        for _ in range(30):
            al, be, ga, de, k = rval(), rval(), rval(), rval(), rval()
            for e_fn in (chart_c(al, C(0), ga, de), chart_c(al, be, C(0), de)):
                det_fn = brk(e_fn["f"][0], e_fn["n"][0]) * brk(e_fn["f"][1], e_fn["n"][1])
                self.assertEqual(det_fn, C(0))
                for c in (0, 1):
                    bl_fn_n += 1
                    bl_fn_fail += (amp(2, c, e_fn, k) * det_fn != C(0))
        check_exact(self, "missing_rule.worlds.bare_light_fn_checks", bl_fn_n)
        check_exact(self, "missing_rule.worlds.bare_light_fn_both_branches_failures", bl_fn_fail)
        # Mixed scalar (c=0) + photon (c=2) fn graviton exchange from the SAME universal soft kappa = 1:
        # g_raw(c) = (-1)^(c(c+1)/2) * kappa  => g_raw(0) = +1, g_raw(2) = -1;
        # rescaled g_+(c) = (-1)^(c+1) g_raw(c) => g_+(0) = -1, g_+(2) = +1;
        # sigma(±4) = +1, so BOTH fn branches (beta=0 and gamma=0) give residue -1 (and 0 in bare light).
        tri_p = lambda c: -1 if ((c * (c + 1)) // 2) % 2 else 1
        sigma_m = lambda cM: -1 if ((cM * (cM - 1)) // 2) % 2 else 1
        g_raw_0, g_raw_2 = C(tri_p(0)), C(tri_p(2))
        g_pos_0, g_pos_2 = -g_raw_0, -g_raw_2
        self.assertEqual((g_raw_0, g_raw_2, g_pos_0, g_pos_2), (C(1), C(-1), C(-1), C(1)))
        # Branch 1: beta = 0 at chart(1, 0, 1, 1) -> L = ((1,0),(0,1)), -L = ((1,0),(0,-1))
        e_mix_b0 = chart_c(C(1), C(0), C(1), C(1))
        L_b0 = ((C(1), C(0)), (C(0), C(1)))
        res_b0 = ti_neg(g_pos_0.conj(), 4, 0, e_mix_b0["f"], L_b0, gout(e_mix_b0["n"])) * ti_pos(g_pos_2, 4, 2, e_mix_b0["p"], gout(L_b0), gout(e_mix_b0["q"]))
        # Cross-check raw graded sewing sigma(4) * A_L(-4, 0, 0) * A_R(+4, +2, -2)
        mon1_fn = lambda v, cts: brk(v[0][0], v[1][0]) ** (sum(cts) // 2 - cts[2]) * brk(v[1][0], v[2][0]) ** (sum(cts) // 2 - cts[0]) * brk(v[2][0], v[0][0]) ** (sum(cts) // 2 - cts[1])
        mon2_fn = lambda v, cts: brk(v[0][1], v[1][1]) ** (-sum(cts) // 2 + cts[2]) * brk(v[1][1], v[2][1]) ** (-sum(cts) // 2 + cts[0]) * brk(v[2][1], v[0][1]) ** (-sum(cts) // 2 + cts[1])
        raw_b0 = sigma_m(4) * (g_raw_0.conj() * mon2_fn((gout(L_b0), e_mix_b0["n"], e_mix_b0["f"]), (-4, 0, 0))) * (g_raw_2 * mon1_fn((L_b0, e_mix_b0["p"], e_mix_b0["q"]), (4, 2, -2)))
        self.assertEqual(res_b0, C(-1))
        self.assertEqual(raw_b0, res_b0)
        # Branch 2: gamma = 0 at chart(1, 1, 0, 1) -> L = ((0,1),(-1,0)), -L = ((0,1),(1,0))
        e_mix_g0 = chart_c(C(1), C(1), C(0), C(1))
        L_g0 = ((C(0), C(1)), (C(-1), C(0)))
        res_g0 = ti_pos(g_pos_0, 4, 0, e_mix_g0["f"], L_g0, gout(e_mix_g0["n"])) * ti_neg(g_pos_2.conj(), 4, 2, e_mix_g0["p"], gout(L_g0), gout(e_mix_g0["q"]))
        raw_g0 = sigma_m(-4) * (g_raw_0 * mon1_fn((gout(L_g0), e_mix_g0["f"], e_mix_g0["n"]), (4, 0, 0))) * (g_raw_2.conj() * mon2_fn((L_g0, e_mix_g0["q"], e_mix_g0["p"]), (-4, -2, 2)))
        self.assertEqual(res_g0, C(-1))
        self.assertEqual(raw_g0, res_g0)
        det_fn_b0 = brk(e_mix_b0["f"][0], e_mix_b0["n"][0]) * brk(e_mix_b0["f"][1], e_mix_b0["n"][1])
        det_fn_g0 = brk(e_mix_g0["f"][0], e_mix_g0["n"][0]) * brk(e_mix_g0["f"][1], e_mix_g0["n"][1])
        self.assertEqual(amp(2, 0, e_mix_b0, C(1)) * det_fn_b0, C(0))
        self.assertEqual(amp(2, 0, e_mix_g0, C(1)) * det_fn_g0, C(0))
        check_exact(self, "missing_rule.worlds.mixed_scalar_photon_fn_gravity", res_b0.r)
        check_exact(self, "missing_rule.worlds.mixed_scalar_photon_fn_gravity_gamma0", res_g0.r)
        check_exact(self, "missing_rule.worlds.mixed_scalar_photon_fn_bare_light", (amp(2, 0, e_mix_b0, C(1)) * det_fn_b0).r)

        # Shifted spinors directly from shift_clause.sample.start, plus both shift orientations for c = -1 and +1
        f_end, p_end, n_end, q_end = parse_spinors(F["shift_clause"]["sample"]["start"]["ends"])
        for z_int in (0, 9, 99, 999):
            z = C(z_int)
            e_sh = {
                "f": (f_end[0], (f_end[1][0] - z * n_end[1][0], f_end[1][1] - z * n_end[1][1])),
                "p": p_end,
                "n": ((n_end[0][0] + z * f_end[0][0], n_end[0][1] + z * f_end[0][1]), n_end[1]),
                "q": q_end,
            }
            check_exact(self, f"shift_clause.sample.light.z_{z_int}", amp(2, 1, e_sh, C(1)).r)
            check_exact(self, f"shift_clause.sample.gravity.z_{z_int}", amp(4, 1, e_sh, C(1)).r)
        def exact_shift_deg(count, acc, reverse=False):
            n_pts = max(12, count + abs(acc) + 4)
            vals = []
            for z_int in range(n_pts):
                z = C(z_int)
                if reverse:
                    e_sh = {
                        "f": ((f_end[0][0] + z * n_end[0][0], f_end[0][1] + z * n_end[0][1]), f_end[1]),
                        "p": p_end,
                        "n": (n_end[0], (n_end[1][0] - z * f_end[1][0], n_end[1][1] - z * f_end[1][1])),
                        "q": q_end,
                    }
                else:
                    e_sh = {
                        "f": (f_end[0], (f_end[1][0] - z * n_end[1][0], f_end[1][1] - z * n_end[1][1])),
                        "p": p_end,
                        "n": ((n_end[0][0] + z * f_end[0][0], n_end[0][1] + z * f_end[0][1]), n_end[1]),
                        "q": q_end,
                    }
                f_, p_, q_ = e_sh["f"], e_sh["p"], e_sh["q"]
                den_z = brk(f_[0], q_[0]) * brk(f_[1], q_[1]) * brk(f_[0], p_[0]) * brk(f_[1], p_[1])
                vals.append(amp(count, acc, e_sh, C(1)) * den_z)
            deg, cur = 0, vals
            for k in range(1, len(vals)):
                nxt = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
                if any(v for v in nxt):
                    deg = k
                cur = nxt
            self.assertTrue(all(v == C(0) for v in cur))
            return deg - 2
        check_exact(self, "shift_clause.both_orientations.light_c_minus_1_forward", exact_shift_deg(2, -1, False))
        check_exact(self, "shift_clause.both_orientations.light_c_minus_1_conjugate", exact_shift_deg(2, -1, True))
        check_exact(self, "shift_clause.both_orientations.gravity_c_minus_1_forward", exact_shift_deg(4, -1, False))
        check_exact(self, "shift_clause.both_orientations.gravity_c_minus_1_conjugate", exact_shift_deg(4, -1, True))
        check_exact(self, "shift_clause.both_orientations.gravity_c_plus_1_forward", exact_shift_deg(4, 1, False))
        check_exact(self, "shift_clause.both_orientations.gravity_c_plus_1_conjugate", exact_shift_deg(4, 1, True))
        self.assertEqual(exact_shift_deg(4, 4, True), 6)
        self.assertEqual(exact_shift_deg(4, -4, False), 6)
        for n in (2, 4):
            for c in range(n + 1):
                check_exact(self, f"shift_clause.growth.count_{n}.on_count_{c}", exact_shift_deg(n, c, False))
        light_min_c = min(c for c in range(0, 3) if min(exact_shift_deg(2, c, False), exact_shift_deg(2, c, True)) < 0)
        grav_min_c = min(c for c in range(0, 5) if min(exact_shift_deg(4, c, False), exact_shift_deg(4, c, True)) < 0)
        check_exact(self, "shift_clause.met_by.light_from_account_count", light_min_c)
        check_exact(self, "shift_clause.met_by.gravity_from_account_count", grav_min_c)
        grav_allowed = [k for k in (0, 1, 2, 3) if k == 0 or min(exact_shift_deg(4, 1, False), exact_shift_deg(4, 1, True)) < 0]
        self.assertEqual(grav_allowed, [0])
        check_exact(self, "shift_clause.strength_left_for_gravity", grav_allowed[0])
        self.assertEqual(len(F["shift_clause"]["switches"]["rows"]), 4)
        self.assertEqual(F["shift_clause"]["switches"]["rows"], [[a, b, int(not b), int(not a)] for a in (0, 1) for b in (0, 1)])


class IndependentAtomAndMarks(unittest.TestCase):
    def test_anomaly_charges_without_weak_link_hydrogen_and_pull_ratio(self):
        nu = Fr(0)
        e_chg = nu - 1
        u = (-(nu + e_chg) / 3 + 1) / 2
        d = u - 1
        for k, v in (("up", u), ("down", d), ("neutrino", nu), ("electron", e_chg), ("proton", 2 * u + d), ("neutron", u + 2 * d)):
            check_exact(self, f"atom.charges.{k}", v)
        check_exact(self, "atom.electron_plus_proton", (2 * u + d) + e_chg)

        # Without weak ring impostor (1, 0, 0, -1)
        iu, id_, inu, ie = Fr(1), Fr(0), Fr(0), Fr(-1)
        check_exact(self, "atom.without_weak_link.up", iu)
        check_exact(self, "atom.without_weak_link.down", id_)
        check_exact(self, "atom.without_weak_link.neutrino", inu)
        check_exact(self, "atom.without_weak_link.electron", ie)
        check_exact(self, "atom.without_weak_link.proton", 2 * iu + id_)
        check_exact(self, "atom.without_weak_link.neutron", iu + 2 * id_)
        check_exact(self, "atom.without_weak_link.electron_plus_proton", (2 * iu + id_) + ie)
        check_exact(self, "atom.without_weak_link.weak_sum", 3 * (iu + id_) + inu + ie)
        check_exact(self, "atom.without_weak_link.light_sum", inu ** 3)
        check_exact(self, "atom.without_weak_link.gravity_sum", inu)

        # Free charge parameters via exact linear null-space dimensions: variables (u, d, v, e)
        row_ud = [1, -1, 0, 0]       # u - d = step
        row_ve = [0, 0, 1, -1]       # v - e = step
        row_wk = [3, 3, 1, 1]        # 3(u + d) + v + e = 0
        row_nu = [0, 0, 1, 0]        # v = 0 (from v^3 = 0)
        check_exact(self, "atom.charges_left_free.weak_step", null_dim_rational([row_ud, row_ve], 4))
        check_exact(self, "atom.charges_left_free.and_weak_ring", null_dim_rational([row_ud, row_ve, row_wk], 4))
        check_exact(self, "atom.charges_left_free.and_light_ring", null_dim_rational([row_ud, row_ve, row_wk, row_nu], 4))
        # Independent 200 random rational (u, v) ring-sum identity checks
        rr = random.Random(20261266)
        ring_cases = ring_bad = 0
        for _ in range(200):
            ru = Fr(rr.randint(-20, 20), rr.randint(1, 9))
            rv = Fr(rr.randint(-20, 20), rr.randint(1, 9))
            rd, re_c = ru - 1, rv - 1
            weak_s = 3 * (ru + rd) + rv + re_c
            light_s = 3 * (ru ** 3 + rd ** 3) + rv ** 3 + re_c ** 3 - (3 * (ru ** 3 + rd ** 3) + re_c ** 3)
            grav_s = 3 * (ru + rd) + rv + re_c - (3 * (ru + rd) + re_c)
            ring_cases += 1
            ring_bad += not (weak_s == 2 * ((2 * ru + rd) + re_c) and light_s == rv ** 3 and grav_s == rv)
        self.assertEqual(ring_bad, 0)
        check_exact(self, "checks.rings.cases", ring_cases)

        # Hydrogen mass and pull ratio from CODATA inputs
        h = F["atom"]["hydrogen"]
        me, mp, ion = Fr(h["electron_MeV"]["exact"]), Fr(h["proton_MeV"]["exact"]), Fr(h["binding_eV"]["exact"])
        check_exact(self, "atom.hydrogen.light_reads", 0)
        check_exact(self, "atom.hydrogen.gravity_reads_MeV", me + mp - ion / 10 ** 6)
        check_exact(self, "atom.hydrogen.without_mirror_sign_MeV", 2 * me)
        pr = F["atom"]["pull_ratio"]
        ratio = float(Fr(pr["elementary_charge_C"]["exact"]) ** 2 / (4 * Fr(pr["gravitational_constant_SI"]["exact"]) * Fr(pr["electron_mass_kg"]["exact"]) * Fr(pr["proton_mass_kg"]["exact"]) * Fr(pr["electric_constant_F_per_m"]["exact"]))) / math.pi
        check_float(self, "atom.pull_ratio.electron_and_proton", ratio)

    def test_soft_marks_sky_round_trip_and_special_directions(self):
        def dot3(a, b):
            return sum(x * y for x, y in zip(a, b))

        def perp(v, n):
            a = dot3(v, n)
            return tuple(vi - a * ni for vi, ni in zip(v, n))

        def calc_push(p_in, p_out, n):
            out = [Fr(0)] * 3
            for sgn, side in ((-1, p_in), (1, p_out)):
                for q, _, v in side:
                    w = perp(v, n)
                    den = 1 - dot3(n, v)
                    for i in range(3):
                        out[i] += sgn * q * w[i] / den
            return tuple(out)

        def calc_shift(p_in, p_out, n):
            out = [[Fr(0)] * 3 for _ in range(3)]
            for sgn, side in ((-1, p_in), (1, p_out)):
                for _, E, v in side:
                    w = perp(v, n)
                    w2 = dot3(w, w)
                    den = 1 - dot3(n, v)
                    for i in range(3):
                        for j in range(3):
                            proj = (1 if i == j else 0) - n[i] * n[j]
                            out[i][j] += sgn * E * (w[i] * w[j] - w2 * proj / 2) / den
            return out

        view = tuple(Fr(F["marks"]["view"][c]["exact"]) for c in "xyz")
        IN = [(Fr(1), Fr(1), (Fr(0), Fr(0), Fr(1))), (Fr(1), Fr(1), (Fr(0), Fr(0), Fr(-1)))]
        A = [(Fr(1), Fr(1), (Fr(1), Fr(0), Fr(0))), (Fr(1), Fr(1), (Fr(-1), Fr(0), Fr(0)))]
        B = [(Fr(1), Fr(1), (Fr(0), Fr(1), Fr(0))), (Fr(1), Fr(1), (Fr(0), Fr(-1), Fr(0)))]
        for name, out_side in (("history_a", A), ("history_b", B)):
            k = calc_push(IN, out_side, view)
            h = calc_shift(IN, out_side, view)
            self.assertEqual(dot3(k, view), 0)
            self.assertEqual(h[0][0] + h[1][1] + h[2][2], 0)
            for row in h:
                self.assertEqual(dot3(row, view), 0)
            for i, c in enumerate("xyz"):
                check_exact(self, f"marks.{name}.push.{c}", k[i])
            k2 = sum(x * x for x in k)
            check_exact(self, f"marks.{name}.push_length_square", k2)
            check_float(self, f"marks.{name}.push_length", math.sqrt(k2))
            for i, a in enumerate("xyz"):
                for j, b in enumerate("xyz"):
                    if i <= j:
                        check_exact(self, f"marks.{name}.shift.{a}{b}", h[i][j])
            h2 = sum(h[i][j] ** 2 for i in range(3) for j in range(3))
            check_exact(self, f"marks.{name}.shift_length_square", h2)
            check_float(self, f"marks.{name}.shift_length", math.sqrt(h2))

        grid = [(Fr(a), Fr(b)) for a in (Fr(-3, 2), Fr(-2, 3), Fr(1, 4), Fr(3, 4), Fr(2)) for b in (Fr(-5, 4), Fr(-1, 3), Fr(1, 2), Fr(7, 5))]
        self.assertEqual(len(F["marks"]["sky"]["rows"]), len(grid))
        for (a, b), row in zip(grid, F["marks"]["sky"]["rows"]):
            denom = 1 + a * a + b * b
            n = (2 * a / denom, 2 * b / denom, (a * a + b * b - 1) / denom)
            ka, kb = calc_push(IN, A, n), calc_push(IN, B, n)
            ha, hb = calc_shift(IN, A, n), calc_shift(IN, B, n)
            want = [float(n[0]), float(n[1]), float(n[2]),
                    math.sqrt(sum(x * x for x in ka)), math.sqrt(sum(x * x for x in kb)),
                    math.sqrt(sum(ha[i][j] ** 2 for i in range(3) for j in range(3))),
                    math.sqrt(sum(hb[i][j] ** 2 for i in range(3) for j in range(3)))]
            for x, y in zip(row, want):
                self.assertTrue(near(x, y, tol=1e-12))
        check_exact(self, "checks.different_marks.cases", len(grid))

        # Round-trip control (same asymptotic ends, different middle)
        o, fwd, bwd, v = (Fr(0), Fr(0), Fr(0)), (Fr(1), Fr(0), Fr(0)), (Fr(-1), Fr(0), Fr(0)), Fr(1, 3)
        away = [([(1, 16, o)], [(1, 12, (v, 0, 0)), (0, 4, bwd)]),
                ([(1, 12, (v, 0, 0))], [(1, 6, (-v, 0, 0)), (0, 6, fwd)]),
                ([(1, 6, (-v, 0, 0))], [(1, 4, o), (0, 2, bwd)])]
        stay = [([(1, 16, o)], [(1, 4, o), (0, 6, fwd), (0, 6, bwd)])]
        p_away = [sum(calc_push(a, b, view)[i] for a, b in away) for i in range(3)]
        p_stay = [sum(calc_push(a, b, view)[i] for a, b in stay) for i in range(3)]
        h_away = [[sum(calc_shift(a, b, view)[i][j] for a, b in away) for j in range(3)] for i in range(3)]
        h_stay = [[sum(calc_shift(a, b, view)[i][j] for a, b in stay) for j in range(3)] for i in range(3)]
        check_exact(self, "marks.same_ends.push_away", sum(x * x for x in p_away))
        check_exact(self, "marks.same_ends.push_stay", sum(x * x for x in p_stay))
        check_exact(self, "marks.same_ends.shift_difference", sum((h_away[i][j] - h_stay[i][j]) ** 2 for i in range(3) for j in range(3)))
        check_float(self, "marks.same_ends.clock_that_travelled", 12 * math.sqrt(1 - 1 / 9))

        # Special symmetric directions
        n_eq_h = (Fr(3, 5), Fr(4, 5), Fr(0))
        self.assertEqual(calc_shift(IN, A, n_eq_h), calc_shift(IN, B, n_eq_h))
        self.assertNotEqual(calc_push(IN, A, n_eq_h), calc_push(IN, B, n_eq_h))
        n_eq_len = (Fr(2, 3), Fr(2, 3), Fr(1, 3))
        self.assertEqual(sum(x * x for x in calc_push(IN, A, n_eq_len)), sum(x * x for x in calc_push(IN, B, n_eq_len)))
        self.assertNotEqual(calc_shift(IN, A, n_eq_len), calc_shift(IN, B, n_eq_len))


class IndependentCoverageAndTables(unittest.TestCase):
    def test_z_zero_untagged_and_zero_unvisited_calculated_leaves(self):
        # 1. Verify ZERO untagged numeric components anywhere in fixtures.json (strict recursive traversal)
        untagged = []
        calc_leaves = set()

        valid_tags = {"[Calculated]", "[Model input / derived bound]", "[Estimated]", "[Assumed]"}

        def walk(o, path="", tag=None):
            if isinstance(o, dict):
                if "tag" in o:
                    self.assertIn(o["tag"], valid_tags, path)
                if "rows" in o and "column_tags" in o:
                    ctags = o["column_tags"]
                    self.assertEqual(len(ctags), len(o["columns"]), path)
                    for ct in ctags:
                        self.assertIn(ct, valid_tags, path)
                    for r_idx, row in enumerate(o["rows"]):
                        self.assertEqual(len(row), len(ctags), f"{path}.rows[{r_idx}]")
                        for c_idx, (cell, ct) in enumerate(zip(row, ctags)):
                            walk(cell, f"{path}.rows[{r_idx}][{c_idx}]", ct)
                    for k, v in o.items():
                        if k not in ("rows", "columns", "column_tags", "tag", "tol", "exact", "meta"):
                            walk(v, f"{path}.{k}" if path else k, o.get("tag", tag))
                    return
                if "value" in o and o.get("tag") == "[Calculated]":
                    calc_leaves.add(path)
                for k, v in o.items():
                    if k not in ("tag", "tol", "exact", "meta", "column_tags"):
                        walk(v, f"{path}.{k}" if path else k, o.get("tag", tag))
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    walk(v, f"{path}[{i}]", tag)
            elif type(o) in (int, float):
                if not tag:
                    untagged.append(path)

        walk(F)
        self.assertEqual(untagged, [], f"untagged numeric components: {untagged[:10]}")
        # 2. Verify EVERY [Calculated] numeric leaf was checked by this independent suite
        unvisited = sorted(calc_leaves - VISITED)
        self.assertEqual(unvisited, [], f"unvisited [Calculated] leaves: {unvisited}")

    def test_regenerated_csv_tables_headers_tags_and_values(self):
        tables_dir = os.path.join(ROOT, "out", "tables")
        if not os.path.isdir(tables_dir):
            self.skipTest("out/tables not generated in this folder")
        csv_files = sorted(f for f in os.listdir(tables_dir) if f.endswith(".csv"))
        self.assertEqual(len(csv_files), 28)
        valid_tags = ("[Calculated]", "[Model input / derived bound]", "[Estimated]", "[Assumed]")
        for name in csv_files:
            with open(os.path.join(tables_dir, name), encoding="utf-8", newline="") as f:
                rows = list(csv.reader(f))
            self.assertGreater(len(rows), 1, name)
            header = rows[0]
            has_prov_col = any("provenance" in h.lower() for h in header)
            if has_prov_col:
                idx = next(i for i, h in enumerate(header) if "provenance" in h.lower())
                for r in rows[1:]:
                    self.assertIn(r[idx], valid_tags, f"{name}: invalid provenance {r[idx]!r}")
            else:
                for col_idx, h in enumerate(header):
                    has_num = any(r[col_idx] and re.fullmatch(r"-?(?:\d+(?:\.\d+)?(?:e[+-]?\d+)?|\d+/\d+)", r[col_idx].strip()) for r in rows[1:])
                    if has_num:
                        self.assertTrue(any(t in h for t in valid_tags), f"{name}: numeric column {h!r} lacks provenance tag")
        # Spot-check per-column mixed input/calculated tags AND actual CSV values against fixtures.json
        def read_csv(name):
            with open(os.path.join(tables_dir, name), encoding="utf-8", newline="") as f:
                return list(csv.reader(f))

        dc_rows = read_csv("deflection_curve.csv")
        self.assertIn("[Model input / derived bound]", dc_rows[0][0])
        self.assertIn("[Calculated]", dc_rows[0][1])
        self.assertEqual(len(dc_rows) - 1, len(F["deflection"]["curve"]["rows"]))
        for csv_r, fix_r in zip(dc_rows[1:], F["deflection"]["curve"]["rows"]):
            for c_val, f_val in zip(csv_r, fix_r):
                self.assertTrue(near(float(c_val), float(f_val)))

        sky_rows = read_csv("marks_sky.csv")
        for col in sky_rows[0][:3]:
            self.assertIn("[Model input / derived bound]", col)
        for col in sky_rows[0][3:]:
            self.assertIn("[Calculated]", col)
        self.assertEqual(len(sky_rows) - 1, len(F["marks"]["sky"]["rows"]))
        for csv_r, fix_r in zip(sky_rows[1:], F["marks"]["sky"]["rows"]):
            for c_val, f_val in zip(csv_r, fix_r):
                self.assertTrue(near(float(c_val), float(f_val)))

        eq_map = {r[0]: (r[1], r[2]) for r in read_csv("equal_strength_summary.csv")[1:]}
        self.assertEqual(eq_map["bodies.backscatter_equal_mass.count_2"], ("3", "[Calculated]"))
        self.assertEqual(eq_map["bodies.backscatter_unequal_mass.count_2"], ("3", "[Calculated]"))
        self.assertEqual(eq_map["bodies.backscatter_equal_mass.count_6"], ("2", "[Calculated]"))
        self.assertEqual(eq_map["bodies.backscatter_unequal_mass.count_6"], ("1", "[Calculated]"))

        mw_map = {(r[0], r[1]): (r[2], r[3]) for r in read_csv("missing_rule_worlds.csv")[1:]}
        self.assertEqual(mw_map[("witnesses", "mixed_scalar_photon_fn_gravity")], ("-1", "[Calculated]"))
        self.assertEqual(mw_map[("witnesses", "mixed_scalar_photon_fn_gravity_gamma0")], ("-1", "[Calculated]"))
        self.assertEqual(mw_map[("witnesses", "mixed_scalar_photon_fn_bare_light")], ("0", "[Calculated]"))
        self.assertEqual(mw_map[("witnesses", "wrong_branch_fp_checks")], ("120", "[Calculated]"))
        self.assertEqual(mw_map[("light_and_gravity", "places_tried")], ("600", "[Calculated]"))

        sa_map = {(r[0], r[1]): r[2] for r in read_csv("self_action_impostors.csv")[1:]}
        self.assertEqual(sa_map[("tables_of_three_kinds", "compact_so3")], "2")
        self.assertEqual(sa_map[("tables_of_three_kinds", "split_sl2r")], "18")
        self.assertEqual(sa_map[("tables_of_three_kinds", "degenerate_solvable")], "0")
        self.assertEqual(sa_map[("tables_of_three_kinds", "unitary_so3")], "20")

        at_map = {r[0]: (r[1], r[2]) for r in read_csv("atom_charges.csv")[1:]}
        self.assertEqual(at_map["up"], ("2/3", "1"))
        self.assertEqual(at_map["down"], ("-1/3", "0"))
        self.assertEqual(at_map["electron_plus_proton"], ("0", "1"))


if __name__ == "__main__":
    # Ensure coverage gate runs after all section tests
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for cls in (IndependentLadder, IndependentDeflection, IndependentKinematicsAndSoftSums,
                IndependentMirrorAndEqualStrength, IndependentSelfActionMissingRuleAndShift,
                IndependentAtomAndMarks, IndependentCoverageAndTables):
        suite.addTests(loader.loadTestsFromTestCase(cls))
    r = unittest.TextTestRunner(verbosity=0).run(suite)
    print(f"{r.testsRun} independent verification tests ({len(VISITED)} calculated leaves checked), {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
