"""Adversarial examples for the manuscript, numerical procedures and source envelope."""

import csv
from decimal import Decimal as D
from fractions import Fraction as F
from hashlib import sha256
import io
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.dont_write_bytecode = True
from check_paper import TABLE, comparison_csv, in_text, table_values, uncomment
from physics import (BOUND, CALC, INVERSE_ALPHA, MASS, budgets, compare, curve, direct,
                     direct_chain, example, log_gamma, moment, shape)
from reproduce import FILES, outside, validate, version


BASE = Path(__file__).resolve().parents[1]


class Paper(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = uncomment((BASE / "main.tex").read_text(encoding="utf8"))
        cls.values = example()
        cls.math = TABLE.sub("", cls.raw)
        cls.limits = budgets()
        table_values(cls.raw, cls.values)
        in_text(cls.math, cls.limits, cls.values)

    def alter(self, old, new):
        self.assertIn(old, self.raw)
        changed = self.raw.replace(old, new)
        with self.assertRaises(ValueError):
            table_values(changed, self.values)

    def test_probability_sign(self):
        self.alter(r"$P_y\ge 1/4$", r"$P_y\le 1/4$")

    def test_work_sign_and_magnitude(self):
        self.assertIn("499", self.math)
        for token in ("-499", "498"):
            with self.assertRaises(ValueError):
                in_text(self.math.replace("499", token), self.limits, self.values)

    def test_displayed_quantities(self):
        for old, new in ((r"|W(T)|\le", r"|W(T)|\ge"),
                         (r"-\frac{k}{2000}", r"+\frac{k}{2000}"),
                         (r"g=m\sqrt", r"g=2m\sqrt"),
                         (r"|\psi(i)|^2>0", r"|\psi(i)|^2<0"),
                         (r"T/2&1s&1&0", r"T/2&1s&0&1"),
                         (r"a&E_*&a", r"a&E_*&0"),
                         ("24.95", "24.950"),
                         (r"1-P_z(T)\simeq", r"1+P_z(T)\simeq"),
                         ("3.76", "3.77"), ("0.500000001", "0.5000000"),
                         ("3.31", "-3.31"), ("13.613054", "13.613053"),
                         ("-3.38", "3.38"), ("-3.38", "-3.380"),
                         ("within $10^{-12}$", "within $10^{-9}$"),
                         ("13.598433", "13.59844"),
                         ("1215.66824", "1215.67364")):
            with self.subTest(change=new):
                self.assertIn(old, self.math)
                with self.assertRaises(ValueError):
                    in_text(self.math.replace(old, new, 1), self.limits, self.values)

    def test_changed_table(self):
        for old, new in (("13.613054", "-13.613054"),
                         ("0.00071470870", "0.0007147087"),
                         ("7847.5029", "7847.5028"),
                         (r"\mathrm{eV}^{-1}", r"\mathrm{eV}"),
                         ("511000", "511001"), ("1/137", "1/136"),
                         ("$g$ &", "$b$ &"),
                         ("resonant comparison.", "full system.")):
            self.alter(old, new)

    def test_row_swap(self):
        lines = self.raw.splitlines()
        i = next(n for n, s in enumerate(lines) if "510986.39" in s and "&" in s)
        j = next(n for n, s in enumerate(lines) if "13.613054" in s and "&" in s)
        lines[i], lines[j] = lines[j], lines[i]
        with self.assertRaises(ValueError):
            table_values("\n".join(lines), self.values)

    def test_unexamined_table(self):
        with self.assertRaises(ValueError):
            table_values(self.raw + r"\begin{tabular}{c}2\\\end{tabular}", self.values)

    def test_curve_scope(self):
        rows = list(csv.DictReader(io.StringIO(comparison_csv())))
        self.assertEqual(len(rows), 101)
        self.assertTrue(all(r["provenance"] == CALC for r in rows))
        self.assertEqual([(r["t/T"], r["full_source"], r["full_event"], r["relation"],
                           r["probability"]) for r in rows if r["full_event"]],
                         [("0", BOUND, "x", "=", "1"),
                          ("1/2", BOUND, "y", ">=", "1/4"),
                          ("1", BOUND, "z", ">=", "1/4")])
        self.assertEqual(curve(F(1, 2)), (F(1, 4), F(1, 2), F(1, 4)))
        self.assertEqual(curve(F(1)), (0, 0, 1))


class Numerics(unittest.TestCase):
    def test_domain_and_runaway(self):
        for m, inv in ((0, 137), (-1, 137), (MASS, 99), (10**1000, 137),
                       (MASS, 10**1000), (MASS, float("nan"))):
            with self.assertRaises(ValueError):
                example(m, inv)
        for t in (-1.0, 1e200, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                direct_chain(t)
        with self.assertRaises(ValueError):
            shape(D(1)/137, D(10)**20)
        with self.assertRaises(ValueError):
            moment(D(2), D(-2))
        with self.assertRaises(ValueError):
            log_gamma(D("Infinity"))
        with self.assertRaises(ValueError):
            direct(1.0, -0.001)
        with self.assertRaises(ValueError):
            direct(float("inf"), 0.01)

    def test_corrupt_crosscheck(self):
        ref = example()
        alt = direct(MASS, 1/INVERSE_ALPHA)
        for result in (-alt["a"], alt["a"]*1.000001, float("nan")):
            with self.assertRaises(ValueError):
                compare(ref, {**alt, "a": result})

    def test_work_arithmetic(self):
        b = budgets()
        self.assertEqual(b["probability_floor"]-b["work_limit"], F(499, 2000))
        self.assertEqual(b["net_percent"], F(499, 20))


class Envelope(unittest.TestCase):
    def test_integrity(self):
        body = b"example"
        line = f"{sha256(body).hexdigest()}  test\n".encode("ascii")
        valid = {FILES: line, "test": body}
        validate(valid)
        for change in ({"test": b"changed"}, {FILES: line*2}, {"extra": b"stale"}):
            with self.assertRaises(ValueError):
                validate({**valid, **change})

    def test_optimized_and_existing(self):
        with patch.dict(os.environ, {"PYTHONOPTIMIZE": "1"}):
            with self.assertRaises(ValueError):
                version()
        for path in (BASE, BASE / "new-results"):
            with self.assertRaises(ValueError):
                outside(path, BASE)


if __name__ == "__main__":
    unittest.main(failfast=True)
