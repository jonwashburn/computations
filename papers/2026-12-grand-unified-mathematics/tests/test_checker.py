"""Mutation tests call the numerical comparison before the release digest check."""
from fractions import Fraction as Q
import os
import subprocess
import sys
import unittest

import check_paper as paper
from arithmetic import cost, nearest, reading
from triangle import block_cost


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

    def test_wrong_sign(self):
        self.reject("-601/864", "601/864", "Cubic factors")

    def test_swap_rows(self):
        lines = self.tex.splitlines()
        idx = next(i for i, line in enumerate(lines) if line.startswith(r"\(B_2(k)\) &"))
        self.reject("\n".join(lines[idx:idx+2]), "\n".join(reversed(lines[idx:idx+2])),
                    "First ambiguity")

    def test_wrong_inequality(self):
        self.reject(r"2k^2-3k\ge n", r"2k^2-3k\le n", "triangle mismatch")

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
