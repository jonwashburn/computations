"""Mutation tests call the numerical comparison before the release digest check."""
from fractions import Fraction as Q
import os
import subprocess
import sys
import unittest

import check_paper as paper
from arithmetic import cost, nearest, reading
from triangle import block_cost, height_at_most


class Mutations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tex = paper.SOURCE.read_text(encoding="utf-8")
        cls.generated = paper.regenerate()
        paper.compare(cls.tex, cls.generated)

    def reject(self, old, new, reason):
        self.assertIn(old, self.tex)
        with self.assertRaisesRegex(ValueError, reason):
            paper.compare(self.tex.replace(old, new, 1), self.generated)

    def test_partial_loss(self):
        self.reject("(6,12,24)", "(6,12,25)", "joint mismatch")

    def test_rate(self):
        self.reject(r"\epsilon_r^{1/r}=m/n", r"\epsilon_r^{1/r}=n/m", "joint mismatch")

    def test_ramified_prime(self):
        self.reject(r"13\equiv8^2", r"13\equiv7^2", "joint mismatch")

    def test_triple_trace(self):
        self.reject("T_X(f,h,k)=4", "T_X(f,h,k)=2", "joint mismatch")

    def test_rank_inverse(self):
        self.reject(r"t=n-p\sum_H m_H+pu", r"t=n-p\sum_H m_H-pu", "joint mismatch")

    def test_wrong_sign(self):
        self.reject("-601/864", "601/864", "Cubic factors")

    def test_swap_rows(self):
        lines = self.tex.splitlines()
        idx = next(i for i, line in enumerate(lines) if line.startswith(r"\(B_2(k)\) &"))
        self.reject("\n".join(lines[idx:idx+2]), "\n".join(reversed(lines[idx:idx+2])),
                    "First ambiguity")

    def test_wrong_inequality(self):
        self.reject(r"2k^2-3k\ge n", r"2k^2-3k\le n", "triangle mismatch")

    def test_ambiguity_floor(self):
        self.reject(r"M=1+\lfloor n/B\rfloor", r"M=1+\lceil n/B\rceil",
                    "ambiguity mismatch")

    def test_distinct_tables(self):
        self.reject("a(n)-a(n-B)", "a(n)+a(n-B)", "ambiguity mismatch")

    def test_global_quotient(self):
        self.reject(r"\lfloor |X^E|/p\rfloor", r"\lfloor |X^E|/B\rfloor",
                    "ambiguity mismatch")

    def test_fibre_endpoints(self):
        rows = self.generated[3]
        self.assertEqual(rows[0], (0, 1, 1, 1, {1: 1}))
        self.assertEqual(rows[6], (6, 24, 23, 2, {1: 22, 2: 1}))
        self.assertEqual(rows[30][:4], (30, 2160, 1124, 6))

    def test_flattening_product(self):
        self.reject(r"d_A d_B d_C\ge N^3", r"d_A d_B d_C\ge N^2", "triangle mismatch")

    def test_euclidean_loss(self):
        self.reject(r"N-s_n2^{2W_n/3}", r"N+s_n2^{2W_n/3}", "triangle mismatch")

    def test_reserve_direction(self):
        self.reject(r"s_n^d\le 2^n", r"s_n^d\ge 2^n", "triangle mismatch")

    def test_repeated_address(self):
        self.reject(r"a(M+1)", r"aM", "triangle mismatch")

    def test_scalar_precision(self):
        self.reject(r"\right|\le2^{-cn}", r"\right|\le2^{cn}", "triangle mismatch")

    def test_signed_projection(self):
        self.reject(r"and \(-1/8\)", r"and \(1/8\)", "triangle mismatch")

    def test_height(self):
        for L in (-1, Q(3, 2), 2.0):
            with self.assertRaises(ValueError):
                height_at_most(Q(1, 2), L)
        self.assertFalse(height_at_most(Q(1, 3), 2))
        self.assertFalse(height_at_most(Q(1, 8), 2))
        self.assertFalse(height_at_most(5, 2))
        self.assertTrue(height_at_most(Q(1, 4), 2))

    def test_summand_penalty(self):
        self.reject(r"-\frac{3\log_2 s_n}{2n}", r"+\frac{3\log_2 s_n}{2n}",
                    "triangle mismatch")

    def test_zero_norm_limit(self):
        self.reject(r"\|L_n\|_F/\sqrt N\longrightarrow0",
                    r"\|L_n\|_F/\sqrt N\longrightarrow1", "triangle mismatch")

    def test_open_endpoint(self):
        self.reject(r"n\ge 6\) & 4", r"n>6\) & 4", "Biquadratic fields")

    def test_rounding(self):
        self.reject("7805/44928", "0.174", "cubic mismatch")

    def test_omitted_coordinate(self):
        self.reject("(y_i,z_i)", "(y_i,y_i)", "Wire incidence")

    def test_joint_count(self):
        self.reject(r"\(Y\) & 6 & 2 & 2 & 0", r"\(Y\) & 6 & 2 & 2 & 2",
                    "Common fixed points")

    def test_calibration(self):
        self.reject("J(x^2)/4 & 1 & 8", "J(x^2)/4 & 1 & 2", "Cost calibration")

    def test_source_pin(self):
        with self.assertRaisesRegex(ValueError, "differs from the release"):
            paper.verify((self.tex + "\n").encode("utf-8"))

    def test_invalid_inputs(self):
        for x in (0, -1, float("inf"), float("nan"), 1.0):
            with self.assertRaises(ValueError):
                cost(x)
        for r in (0, 1, -2, float("inf")):
            with self.assertRaises(ValueError):
                reading(r, Q(8, 27))
        for n in (-1, 0, 1.5, float("inf")):
            with self.assertRaises(ValueError):
                block_cost(n)

    def test_tie_at_noise_threshold(self):
        rows = self.generated[0][-1][1][1:]
        values = [row[4] for row in rows]
        a, b = min(zip(values, values[1:]), key=lambda pair: pair[1]-pair[0])
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            nearest((a+b)/2, values)
        self.assertEqual(nearest(a+Q(1, 4), values), values.index(b))

    def test_optimized_python_rejected(self):
        for args, env in [(["-O"], {}), ([], {"PYTHONOPTIMIZE": "2"})]:
            proc = subprocess.run([sys.executable, "-B", "-S", *args, str(paper.__file__)],
                                  env={**os.environ, **env}, capture_output=True)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn(b"without optimization", proc.stderr)
