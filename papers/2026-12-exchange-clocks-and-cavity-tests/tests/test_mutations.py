"""Adversarial mutation tests verifying that check_paper.py and engine.py
reject sign errors, full row swaps, flipped inequalities, wrong-direction
bound rounding, false numerical biconditionals, altered displayed-equation
coefficients, deleted curve grid points, and invalid solver inputs.
"""
from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "model"))
import check_paper as cp  # noqa: E402
import engine as e  # noqa: E402


class TestAdversarialMutations(unittest.TestCase):
    def setUp(self) -> None:
        self.tex = (ROOT / "main.tex").read_text(encoding="utf-8")

    def test_clean_manuscript_passes(self) -> None:
        n = cp.check(self.tex, ROOT / "data")
        self.assertGreater(n, 250)

    def test_mutated_sign_in_chou_table_rejected(self) -> None:
        bad = self.tex.replace("& $-0.8068$ \\\\", "& $0.8068$ \\\\", 1)
        self.assertNotEqual(bad, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

    def test_swapped_rows_in_chou_table_rejected(self) -> None:
        row0 = "$0$ & $-4.7100$ & $721$ & $2041$ & $1896$ & $30$ & $157$ & $155$ & $4845$ & $0.0299$ & $0.0290$ \\\\"
        row1 = "$1$ & $-4.0371$ & $661$ & $3290$ & $679$ & $58$ & $159$ & $153$ & $4847$ & $0.5387$ & $0.5222$ \\\\"
        self.assertIn(row0, self.tex)
        self.assertIn(row1, self.tex)
        bad = self.tex.replace(row0 + "\n" + row1, row1 + "\n" + row0, 1)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

    def test_swapped_material_rows_rejected(self) -> None:
        alice = "Alice & $7.16$ & $3.1457\\times 10^{13}$ & $2.527\\times 10^{-28}$ \\\\"
        bob = "Bob & $6.76$ & $3.3319\\times 10^{13}$ & $2.252\\times 10^{-28}$ \\\\"
        self.assertIn(alice, self.tex)
        self.assertIn(bob, self.tex)
        bad = self.tex.replace(alice + "\n" + bob, bob + "\n" + alice, 1)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

    def test_wrong_direction_bound_rounding_and_false_biconditional_rejected(self) -> None:
        # Upward-rounded lower bound 18,447.3 must fail
        bad_lo = self.tex.replace(r"M_{\mathrm{high}} \ge 18{,}447.2\,\mathrm{u}", r"M_{\mathrm{high}} \ge 18{,}447.3\,\mathrm{u}", 1)
        self.assertNotEqual(bad_lo, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_lo, ROOT / "data")

        # Downward-rounded upper bound 2.526e-28 must fail
        bad_hi = self.tex.replace(
            r"Alice & $7.16$ & $3.1457\times 10^{13}$ & $2.527\times 10^{-28}$",
            r"Alice & $7.16$ & $3.1457\times 10^{13}$ & $2.526\times 10^{-28}$",
            1,
        )
        self.assertNotEqual(bad_hi, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_hi, ROOT / "data")

        # Re-inserting a false numerical biconditional between separately rounded bounds must fail
        bad_iff = self.tex.replace(
            r"F \ge 4.1549\times 10^{27}\,\mathrm{Hz}, \qquad M_{\mathrm{high}} \ge 18{,}447.2\,\mathrm{u}",
            r"F \ge 4.1549\times 10^{27}\,\mathrm{Hz} \Longleftrightarrow M_{\mathrm{high}} \ge 18{,}447.2\,\mathrm{u}",
            1,
        )
        self.assertNotEqual(bad_iff, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_iff, ROOT / "data")

    def test_altered_displayed_equation_coefficient_and_inequality_rejected(self) -> None:
        # Mutating 2 f^2 t / F to 3 f^2 t / F must fail
        bad_coef = self.tex.replace(r"-\frac{2 f^2 t}{F}", r"-\frac{3 f^2 t}{F}", 1)
        self.assertNotEqual(bad_coef, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_coef, ROOT / "data")

        # Reversing V <= exp(...) to V >= exp(...) must fail
        bad_dir = self.tex.replace(r"V \le \exp\!\left(-\frac{2 f^2 t}{F}\right)", r"V \ge \exp\!\left(-\frac{2 f^2 t}{F}\right)", 1)
        self.assertNotEqual(bad_dir, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_dir, ROOT / "data")

        # Reversing cavity ceiling <= 250/333 to >= 250/333 must fail
        bad_cav = self.tex.replace(r"\le \frac{250}{333}\bigl(\|a\|^2", r"\ge \frac{250}{333}\bigl(\|a\|^2", 1)
        self.assertNotEqual(bad_cav, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_cav, ROOT / "data")

    def test_flipped_chernoff_inequality_rejected(self) -> None:
        bad = self.tex.replace(
            r"2.3531\times 10^{-7} \le 2.354\times 10^{-7} < 10^{-6}$",
            r"2.3531\times 10^{-7} \le 2.354\times 10^{-7} > 10^{-6}$",
            1,
        )
        self.assertNotEqual(bad, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

    def test_flipped_calcium_mass_inequality_rejected(self) -> None:
        bad = self.tex.replace(r"M_{\mathrm{high}} \ge 18{,}447.2\,\mathrm{u}", r"M_{\mathrm{high}} \le 18{,}447.2\,\mathrm{u}", 1)
        self.assertNotEqual(bad, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

    def test_rounding_drift_in_calcium_table_rejected(self) -> None:
        bad = self.tex.replace("$18447.3$", "$18447.4$", 1)
        self.assertNotEqual(bad, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

    def test_mutated_or_deleted_tikz_plot_point_rejected(self) -> None:
        bad = self.tex.replace("(0.000,-0.8068)", "(0.000,-0.7500)", 1)
        self.assertNotEqual(bad, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

        # Deleting a point from the canonical 24-point certificate floor curve must fail
        bad_del = self.tex.replace("(0.50,0.7500) ", "", 1)
        self.assertNotEqual(bad_del, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_del, ROOT / "data")

        # Count-preserving grid corruption (duplicating one point and dropping another) must fail
        bad_dup = self.tex.replace("(0.50,0.7500)", "(0.45,0.7230)", 1)
        self.assertNotEqual(bad_dup, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_dup, ROOT / "data")

        # Wrong-direction Brandl graphical lower bound rounding (0.502893 > 0.502892979...) must fail
        bad_geom = self.tex.replace("0.502892)$", "0.502893)$", 1)
        self.assertNotEqual(bad_geom, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad_geom, ROOT / "data")

    def test_mutated_schug_figure_bar_rejected(self) -> None:
        bad = self.tex.replace("0.72*3.8377", "0.72*2.5000", 1)
        self.assertNotEqual(bad, self.tex)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

    def test_full_row_swap_in_schug_table_rejected(self) -> None:
        row_lam = r"$\Lambda$ (common excited) & $5.1951$ & $2.5607$ & $-2.8584$ & $3.8377$ & $0.7866$ & $[3.0511,\; 4.6243]$ \\"
        row_v = r"$V$ (orthogonal excited) & $3.0904$ & $-0.0312$ & $0.1564$ & $0.1595$ & $0.6483$ & $[0.0000,\; 0.8078]$ \\"
        self.assertIn(row_lam, self.tex)
        self.assertIn(row_v, self.tex)
        bad = self.tex.replace(row_lam + "\n" + row_v, row_v + "\n" + row_lam, 1)
        with self.assertRaises(cp.Mismatch):
            cp.check(bad, ROOT / "data")

    def test_engine_rejects_invalid_boost_and_floor_inputs(self) -> None:
        inv_s2 = 1.0 / math.sqrt(2.0)
        L45 = ((inv_s2, inv_s2), (-inv_s2, inv_s2))
        L_swap = ((0j, 1 + 0j), (1 + 0j, 0j))
        L_non_unitary = ((1.2 + 0j, 0.5 + 0j), (-0.5 + 0j, 1.2 + 0j))
        B = ((math.sqrt(2.0), 0j), (0j, math.sqrt(4.0)))  # d = 2
        with self.assertRaises(ValueError):
            e.quadrature_boost_collision(B, L45, a=1.0, b=1.999)  # genuinely below d = 2
        with self.assertRaises(ValueError):
            e.quadrature_boost_collision(B, L_swap, a=1.0, b=3.0)  # alpha = 0 (no deflection)
        with self.assertRaises(ValueError):
            e.quadrature_boost_collision(B, L_non_unitary, a=1.0, b=3.0)  # non-unitary L
        with self.assertRaises(ValueError):
            e.certificate_floor(-0.1)


if __name__ == "__main__":
    unittest.main()
