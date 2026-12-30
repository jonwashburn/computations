"""Adversarial checks on the numbers, model signs and input domains."""
from pathlib import Path
import unittest

from check_paper import check_text
from model import compute, gas, mp, optical
from reproduce import fresh

ROOT = Path(__file__).resolve().parents[1]


class SourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tex = (ROOT / "main.tex").read_text(encoding="utf8")
        cls.values = compute()
        check_text(cls.tex, cls.values)

    def bad(self, before, after):
        self.assertIn(before, self.tex)
        with self.assertRaises(ValueError):
            check_text(self.tex.replace(before, after, 1), self.values)

    def test_update_sign(self):
        self.bad(r"p=2r-\ell-\frac", r"p=2r-\ell+\frac")

    def test_pressure_sign(self):
        self.bad(r"q^2(\rho+P)", r"q^2(\rho-P)")

    def test_residual_sign(self):
        self.bad("$+18.20$", "$-18.20$")

    def test_truncation_bound(self):
        self.bad(r"\leq\frac{\pi}{2}\frac{w_", r"\geq\frac{\pi}{2}\frac{w_")

    def test_determinant_directions(self):
        self.bad("b<0.815", "b>0.815")
        self.bad("b>1.096", "b<1.096")

    def test_table_order(self):
        row1, row2 = [line for line in self.tex.splitlines()
                      if "6.857508633201" in line or "6.969258049606" in line]
        self.bad(row1 + "\n" + row2, row2 + "\n" + row1)

    def test_significant_digits(self):
        self.bad("6.6744214640", "6.674421464")
        self.bad("6.67430(15)", "6.67430(16)")

    def test_units(self):
        self.bad(r"10^{23}\Phi^{(K)}", r"10^{22}\Phi^{(K)}")

    def test_gas(self):
        self.bad(r"1.35\times10^{-7}", r"1.36\times10^{-7}")

    def test_schematic(self):
        self.bad(".63/1.44/1.97", ".63/1.44/1.96")


class DomainTests(unittest.TestCase):
    def test_invalid_series_lengths(self):
        for count in (-1, 0, 2.5, 10**7):
            with self.subTest(count=count), self.assertRaises(ValueError):
                optical(count)

    def test_invalid_channel_counts(self):
        for channels in (0, -1, 1.5, mp.inf):
            with self.subTest(channels=channels), self.assertRaises(ValueError):
                optical(12, channels)

    def test_invalid_gas_inputs(self):
        for value in (-1, 0, mp.inf, mp.nan):
            with self.subTest(value=value), self.assertRaises(ValueError):
                gas(value)
            with self.subTest(value=value), self.assertRaises(ValueError):
                gas(1, value)

    def test_refuse_cached_directory(self):
        with self.assertRaises(ValueError):
            fresh(ROOT)


if __name__ == "__main__":
    unittest.main()
