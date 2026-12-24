"""Adversarial mutation tests verifying check_paper.py and engine.py detect specific defects."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "model"))

import check_paper  # noqa: E402
import engine  # noqa: E402


class TestAdversarialMutations(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tex = (ROOT / "main.tex").read_text(encoding="utf-8")
        cls.calc = json.loads((ROOT / "model" / "results.json").read_text(encoding="utf-8"))["[Calculated]"]

    def _assert_error_mentions(self, mutated_tex: str, expected_substr: str) -> None:
        errs = check_paper.check_tex(mutated_tex, self.calc)
        self.assertTrue(
            any(expected_substr in e for e in errs),
            f"Expected diagnostic containing {expected_substr!r}, got {errs!r}",
        )

    def test_clean_manuscript_passes(self) -> None:
        self.assertEqual(check_paper.check_tex(self.tex, self.calc), [])

    def test_mutated_bell_score_rejected(self) -> None:
        bad = self.tex.replace("2.2195", "2.3500")
        self._assert_error_mentions(bad, "downward-rounded calibrated Bell score")

    def test_full_clock_table_row_swap_rejected(self) -> None:
        lines = self.tex.splitlines()
        i4 = next(i for i, ln in enumerate(lines) if ln.startswith("4   & 0.375"))
        i8 = next(i for i, ln in enumerate(lines) if ln.startswith("8   & 0.875"))
        p4 = lines[i4].split("&")
        p8 = lines[i8].split("&")
        p4[1:5], p8[1:5] = p8[1:5], p4[1:5]
        lines[i4] = "&".join(p4)
        lines[i8] = "&".join(p8)
        self._assert_error_mentions("\n".join(lines), "clock_E_hand(n=4)")

    def test_flipped_inequality_operator_rejected(self) -> None:
        bad = self.tex.replace(r"S_{\mathrm{obs}} \ge 2.2195 > 43/20", r"S_{\mathrm{obs}} \ge 2.2195 < 43/20")
        self._assert_error_mentions(bad, "downward-rounded calibrated Bell score")

    def test_mutated_ward_residual_rejected(self) -> None:
        bad = self.tex.replace(r"2.2\times 10^{-16}", r"9.9\times 10^{-16}")
        self._assert_error_mentions(bad, "mass_ward")

    def test_mutated_tiny_bandwidth_threshold_rejected(self) -> None:
        bad = self.tex.replace(r"1.214\times 10^{-15}", r"1.500\times 10^{-15}")
        self._assert_error_mentions(bad, "bw_d")

    def test_mutated_chebyshev_quotient_rejected(self) -> None:
        bad = self.tex.replace(r"4.196\times 10^{-4}", r"6.000\times 10^{-4}")
        self._assert_error_mentions(bad, "31-mode Chebyshev quotients")

    def test_mutated_exp_tail_table_rejected(self) -> None:
        bad = self.tex.replace("17{,}731.18", "17.73")
        self._assert_error_mentions(bad, "bump_B05(m=48)")

    def test_reversed_probe_sign_and_dropped_tail_hypothesis_rejected(self) -> None:
        bad_probe = self.tex.replace(r"\psi(p + q, m)\,\mathbf{1}_{S}(p + q, m)", r"\psi(p - q, m)\,\mathbf{1}_{S}(p - q, m)")
        self._assert_error_mentions(bad_probe, "forward-shift probe definition")
        bad_tail = self.tex.replace(r"B_{8w}(x), B_{8w}(y) \le R$ on both inputs", r"B_{8w}(x) \le R$")
        self._assert_error_mentions(bad_tail, "Abstract two-input tail hypothesis")

    def test_forbidden_em_dash_or_missing_tag_rejected(self) -> None:
        self._assert_error_mentions(self.tex + "\n% \u2014\n", "em dash")
        self._assert_error_mentions(self.tex.replace(r"\texttt{[Assumed]}", ""), r"\texttt{[Assumed]}")

    def test_negative_coupling_and_voyage_schedule_mutation_rejected(self) -> None:
        bad_g = self.tex.replace(r"0 \le G \le 2", r"\abs{G} \le 2", 1)
        self._assert_error_mentions(bad_g, "negative-coupling domain")
        bad_sched = self.tex.replace("$0$ to $16$", "$0$ to $15$", 1)
        self._assert_error_mentions(bad_sched, "Row 1 turn window mismatch")

    def test_unphysical_engine_inputs_rejected(self) -> None:
        with self.assertRaises(ValueError):
            engine.bell_voyage_boost_schedule(1.05)
        with self.assertRaises(ValueError):
            engine.clock_launch_energy_per_hand(0, 1.0)
        with self.assertRaises(ValueError):
            engine.massive_offset_limit_check(-1.0, (0.0, 0.5, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 0.0))
        with self.assertRaises(ValueError):
            engine.ring_passband_floor(0.25, 0.5)
        with self.assertRaises(ValueError):
            engine.shared_mode_commutator_im(-1.0, 7.0, 8.5, 0.0, 0.0)
        with self.assertRaises(ValueError):
            engine._normal_line_full_overlap(-0.5, 1.0 / 512.0, 8)
        with self.assertRaises(ValueError):
            engine.normal_line_bounds(T=1.0)


if __name__ == "__main__":
    unittest.main()
