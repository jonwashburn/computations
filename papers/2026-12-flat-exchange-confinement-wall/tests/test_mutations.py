"""Adversarial mutation tests verifying check_paper.py and engine.py reject
sign flips, swapped rows, wrong column header indexing, flipped inequality directions,
digit corruption, corrupted plot coordinates, unbalanced interior vertices, and invalid inputs.
"""
from __future__ import annotations

import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "model"))
import check_paper  # noqa: E402
import engine as e  # noqa: E402
import reproduce  # noqa: E402


class TestAdversarialMutations(unittest.TestCase):
    def setUp(self) -> None:
        self.tex = (ROOT / "main.tex").read_text(encoding="utf-8")

    def test_clean_manuscript_passes(self) -> None:
        self.assertGreater(check_paper.check(self.tex), 150)

    def test_rejects_sign_flip_in_webs_table(self) -> None:
        mutated = self.tex.replace("Counterflow diamond ($s=1$) & $4$ & $2$ & $0$ & $4$ & $4$ & $-4$",
                                   "Counterflow diamond ($s=1$) & $4$ & $2$ & $0$ & $4$ & $4$ & $4$")
        self.assertNotEqual(mutated, self.tex)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_rejects_wrong_tension_index_in_table_header(self) -> None:
        mutated = self.tex.replace(r"$f_{n-1}^{\mathrm{esc}}/f_{\mathrm{ref}}$",
                                   r"$f_{n}^{\mathrm{esc}}/f_{\mathrm{ref}}$")
        self.assertNotEqual(mutated, self.tex)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_rejects_corrupted_onset_table_header(self) -> None:
        mutated = self.tex.replace(r"Upper bound $4z$", r"Upper bound $2z$")
        self.assertNotEqual(mutated, self.tex)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_compare_tree_enforces_exact_int_and_type_equality(self) -> None:
        self.assertEqual(reproduce.compare_tree({"n": 10**9}, {"n": 10**9}), 1)
        with self.assertRaises(SystemExit):
            reproduce.compare_tree({"n": 10**9}, {"n": 10**9 + 1})
        with self.assertRaises(SystemExit):
            reproduce.compare_tree({"n": 1}, {"n": 1.0})

    def test_rejects_swapped_rows_in_dark_trains_table(self) -> None:
        row2 = r"$2$ & $3$ & $0.3333$ & $2$ & $4$ & $0.333333$ & $0.2500$ & $0.062500$ \\"
        row3 = r"$3$ & $7$ & $0.1429$ & $3$ & $11$ & $0.142857$ & $0.2500$ & $0.012379$ \\"
        self.assertIn(row2, self.tex)
        self.assertIn(row3, self.tex)
        mutated = self.tex.replace(row2 + "\n" + row3, row3 + "\n" + row2)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_rejects_flipped_inequality_direction(self) -> None:
        mutated = self.tex.replace(r"2 L \le M t + 2 R M", r"2 L \ge M t + 2 R M", 1)
        self.assertNotEqual(mutated, self.tex)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_rejects_inline_continuous_max_replaced_by_grid_sample(self) -> None:
        mutated = self.tex.replace(r"continuous maximum of $0.1053\,m$", r"continuous maximum of $0.1045\,m$")
        self.assertNotEqual(mutated, self.tex)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_rejects_tikz_curve_corruption(self) -> None:
        mutated = self.tex.replace("(1.00,1.000)", "(1.00,1.150)", 1)
        self.assertNotEqual(mutated, self.tex)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_rejects_duplicated_tikz_abscissa(self) -> None:
        mutated = self.tex.replace("(1.4,2.000)", "(0.7,2.000)", 1)
        self.assertNotEqual(mutated, self.tex)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_rejects_altered_bare_diamond_label(self) -> None:
        mutated = self.tex.replace("Bare diamond ($s=7/3$)", "Bare diamond ($s=9/3$)", 1)
        self.assertNotEqual(mutated, self.tex)
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_rejects_missing_marker_block(self) -> None:
        mutated = self.tex.replace("% table:onset\n", "")
        with self.assertRaises(check_paper.Mismatch):
            check_paper.check(mutated)

    def test_engine_catches_interior_conservation_and_spacelike_defects(self) -> None:
        # Genuine interior vertex (1) with nonzero momentum residual
        places = [(F(0), F(0), F(0), F(0)), (F(1), F(1), F(0), F(0)), (F(2), F(0), F(0), F(0))]
        edges = [(0, 1, (F(1), F(1), F(0), F(0))), (1, 2, (F(1), F(-1), F(0), F(0)))]
        unbal = e.evaluate_web(places, edges, {0}, {2}, {0, 1}, F(2), F(0))
        self.assertFalse(unbal["conserved"])
        self.assertEqual(unbal["interior_residuals"]["1"], ["0", "2", "0", "0"])

        # Spacelike edge mislabeled as light ray
        sp = e.evaluate_web([(F(0), F(0), F(0), F(0)), (F(1), F(2), F(0), F(0))], [(0, 1, (F(1), F(2), F(0), F(0)))], {0}, {1}, {0}, F(1), F(2))
        self.assertFalse(sp["all_causal"])
        self.assertFalse(sp["rays_valid"])
        self.assertFalse(sp["cuts_valid"])

    def test_engine_rejects_invalid_domains(self) -> None:
        with self.assertRaises(AssertionError):
            e.yoyo_exact_cell(F(-1), F(1))
        with self.assertRaises(AssertionError):
            e.yoyo_exact_cell(F(1), F(-1))
        with self.assertRaises(AssertionError):
            e.two_arm_intensity(1.0, 1.0, b=-0.5)
        with self.assertRaises(AssertionError):
            e.kappa_light_fraction_bound(-1.0, 0.1)
        with self.assertRaises(AssertionError):
            e.kappa_light_fraction_bound(1.0, -0.1)


if __name__ == "__main__":
    unittest.main()
