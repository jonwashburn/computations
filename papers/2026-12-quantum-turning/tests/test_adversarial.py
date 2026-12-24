"""Adversarial test suite for Unitary Phase Turning.

Verifies:
  1. Clean manuscript passes check_paper.py and regenerated fixtures match shipped
     model/fixtures.json (exact equality on int/str/bool fields, 1e-12 tolerance on floats).
  2. Sign flip in the Abstract and anchored inequality flips in Theorems 1, 5, 6, and 16
     (including classical CHSH <= 20 and <= 2*sqrt(2)) are rejected by check_paper.py.
  3. All four displayed fractions u_1..u_4 and all four Taylor directions k_1..k_4 in
     Theorem 5's proof are rejected when individually corrupted.
  4. Typos in cubic bases, 8-digit Taylor intermediates, general-t moments, eighth
     derivative -43, zero-crossing bracket r in (1.9, 2.0), Bessel values, mirror
     equations (eq:U-alg and eq:theta-taylor), and Table 2 N=256 deficit 6.36e-7
     are rejected when mutated.
  5. Swapped Table 2 rows and corrupted Section 2 / counterexample values (2/3, 1/2,
     9/56, 0.295488, 11/128, 5/32, 13/16, 7.03125, 225/32, Y_z) are rejected.
  6. Direct verification of all countermodels (zero-price non-unitary control, bounded
     non-unitary discrete/continuous counterexamples, five-point Gram-PSD refutation,
     50-digit mpmath.eigsy eigenvalue agreement, multi-t Gram-PSD failures at t=0.5,1,2,
     K_J Hankel failure, linear mirror parametrization d = tan(pi/4 - E/4), discontinuous
     SU(2) countermodel U_disc, continuous no-4pi-return countermodel Y_z, W_z fringe
     discrepancy, and normalized-pair Born countermodel g(u)=3u^2-2u^3 + C^3 failure 13/16).
  7. Refusal of -O execution, non-empty scratch directories, and missing main.tex.
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

COMPANION_DIR = Path(__file__).resolve().parent.parent
if str(COMPANION_DIR) not in sys.path:
    sys.path.insert(0, str(COMPANION_DIR))

from model import engine
import check_paper
import reproduce


def _assert_fixtures_close(tc: unittest.TestCase, expected: Any, actual: Any, path: str = "root", tol: float = 1e-12) -> None:
    """Recursively compare fixture structures: strict equality on non-floats, tight tolerance on floats."""
    if isinstance(expected, bool) or isinstance(actual, bool):
        tc.assertIs(type(actual), type(expected), f"Type mismatch at {path}")
        tc.assertEqual(actual, expected, f"Bool mismatch at {path}")
    elif isinstance(expected, int) and isinstance(actual, int):
        tc.assertEqual(actual, expected, f"Int mismatch at {path}")
    elif isinstance(expected, float) or isinstance(actual, float):
        tc.assertIsInstance(expected, (int, float), f"Numeric type mismatch at {path}")
        tc.assertIsInstance(actual, (int, float), f"Numeric type mismatch at {path}")
        scale = max(1.0, abs(float(expected)), abs(float(actual)))
        tc.assertLessEqual(
            abs(float(actual) - float(expected)),
            tol * scale,
            f"Float mismatch at {path}: expected {expected!r}, got {actual!r}",
        )
    elif isinstance(expected, str):
        tc.assertIsInstance(actual, str, f"Str type mismatch at {path}")
        tc.assertEqual(actual, expected, f"Str mismatch at {path}")
    elif isinstance(expected, list):
        tc.assertIsInstance(actual, list, f"List type mismatch at {path}")
        tc.assertEqual(len(actual), len(expected), f"List length mismatch at {path}")
        for idx, (e_item, a_item) in enumerate(zip(expected, actual)):
            _assert_fixtures_close(tc, e_item, a_item, f"{path}[{idx}]", tol=tol)
    elif isinstance(expected, dict):
        tc.assertIsInstance(actual, dict, f"Dict type mismatch at {path}")
        tc.assertEqual(set(actual.keys()), set(expected.keys()), f"Dict key mismatch at {path}")
        for k in expected:
            _assert_fixtures_close(tc, expected[k], actual[k], f"{path}.{k}", tol=tol)
    else:
        tc.assertEqual(actual, expected, f"Value mismatch at {path}")


class AdversarialTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.results = engine.run_all_calculations()
        _, passed = reproduce.run_expected_first_tests(cls.results)
        cls.results["meta"]["assertion_count"] = passed
        cls.results["meta"]["fixture_count"] = len(cls.results["fixtures"])
        cls.tmp = tempfile.TemporaryDirectory()
        cls.tmp_path = Path(cls.tmp.name)
        cls.results_path = cls.tmp_path / "results.json"
        cls.results_path.write_text(json.dumps(cls.results, indent=2), encoding="utf-8")
        cls.tex_path = COMPANION_DIR / "paper" / "main.tex"
        if not cls.tex_path.exists():
            cls.tex_path = COMPANION_DIR.parent / "paper" / "main.tex"
        cls.clean_tex = cls.tex_path.read_text(encoding="utf-8")

    @classmethod
    def tearDownClass(cls) -> None:
        cls.tmp.cleanup()

    def _run_checker_on_mutated_tex(self, mutated: str, name: str) -> list[str]:
        p = self.tmp_path / f"{name}.tex"
        p.write_text(mutated, encoding="utf-8")
        return check_paper.verify_manuscript(p, self.results_path)

    def test_01_clean_manuscript_and_shipped_fixtures_match(self) -> None:
        errors = check_paper.verify_manuscript(self.tex_path, self.results_path)
        self.assertEqual(errors, [], f"Clean manuscript failed check_paper: {errors}")

        shipped_path = COMPANION_DIR / "model" / "fixtures.json"
        self.assertTrue(shipped_path.exists(), "Shipped model/fixtures.json missing")
        shipped = json.loads(shipped_path.read_text(encoding="utf-8"))
        regenerated = {
            "provenance": "[Calculated]",
            "fixture_count": len(self.results["fixtures"]),
            "fixtures": self.results["fixtures"],
        }
        _assert_fixtures_close(self, regenerated, shipped, path="fixtures.json", tol=1e-12)

    def test_02_checker_catches_sign_flip_in_abstract(self) -> None:
        mutated = self.clean_tex.replace("-0.0801 < 0", "+0.0801 < 0", 1)
        self.assertNotEqual(mutated, self.clean_tex)
        self.assertTrue(self._run_checker_on_mutated_tex(mutated, "sign_flip_abs"))

    def test_03_checker_catches_anchored_inequality_flips_in_theorems_1_5_6_16(self) -> None:
        mut1 = self.clean_tex.replace(r"\Bigr)\ge 0.", r"\Bigr)\le 0.", 1)
        self.assertNotEqual(mut1, self.clean_tex)
        self.assertTrue(self._run_checker_on_mutated_tex(mut1, "flip_thm1"))

        mut5 = self.clean_tex.replace("< -0.00936 < 0", "> -0.00936 < 0", 1)
        self.assertNotEqual(mut5, self.clean_tex)
        self.assertTrue(self._run_checker_on_mutated_tex(mut5, "flip_thm5"))

        mut6 = self.clean_tex.replace(r"\right)^2 ds \ge 0.", r"\right)^2 ds \le 0.", 1)
        self.assertNotEqual(mut6, self.clean_tex)
        self.assertTrue(self._run_checker_on_mutated_tex(mut6, "flip_thm6"))

        mut16a = self.clean_tex.replace(r"|a_0 b_0 + a_0 b_1 + a_1 b_0 - a_1 b_1|\le 2.",
                                        r"|a_0 b_0 + a_0 b_1 + a_1 b_0 - a_1 b_1|\le 20.", 1)
        self.assertNotEqual(mut16a, self.clean_tex)
        self.assertTrue(self._run_checker_on_mutated_tex(mut16a, "chsh_20"))

        mut16b = self.clean_tex.replace(r"|a_0 b_0 + a_0 b_1 + a_1 b_0 - a_1 b_1|\le 2.",
                                        r"|a_0 b_0 + a_0 b_1 + a_1 b_0 - a_1 b_1|\le 2\sqrt{2}.", 1)
        self.assertNotEqual(mut16b, self.clean_tex)
        self.assertTrue(self._run_checker_on_mutated_tex(mut16b, "chsh_2sqrt2"))

        mut16c = self.clean_tex.replace(r"\bigl|\langle v, S v\rangle\bigr|\le 2\sqrt{2}\,\|v\|^2.",
                                        r"\bigl|\langle v, S v\rangle\bigr|\ge 2\sqrt{2}\,\|v\|^2.", 1)
        self.assertNotEqual(mut16c, self.clean_tex)
        self.assertTrue(self._run_checker_on_mutated_tex(mut16c, "flip_tsirelson"))

    def test_04_checker_catches_all_u1_to_u4_and_k1_to_k4_taylor_directions(self) -> None:
        u_mutations = [
            ("u1", r"u_1&:=J(7/4)=\frac{9}{56}", r"u_1&:=J(7/4)=\frac{9}{55}"),
            ("u2", r"u_2&:=J(49/16)=\frac{1089}{1568}", r"u_2&:=J(49/16)=\frac{1089}{1567}"),
            ("u3", r"u_3&:=J(343/64)=\frac{77841}{43904}", r"u_3&:=J(343/64)=\frac{77841}{43903}"),
            ("u4", r"u_4&:=J(2401/256)=\frac{4601025}{1229312}", r"u_4&:=J(2401/256)=\frac{4601025}{1229311}"),
        ]
        for label, old, new in u_mutations:
            mut = self.clean_tex.replace(old, new, 1)
            self.assertNotEqual(mut, self.clean_tex, f"Replacement failed for {label}")
            self.assertTrue(self._run_checker_on_mutated_tex(mut, f"bad_{label}_proof"), f"Failed to catch {label}")

        k_mutations = [
            ("k1", r"k_1 &\ge \Bigl(", r"k_1 &\le \Bigl("),
            ("k2", r"k_2 &\le \Bigl(", r"k_2 &\ge \Bigl("),
            ("k3", r"k_3 &\ge \Bigl(", r"k_3 &\le \Bigl("),
            ("k4", r"k_4 &\le \Bigl(", r"k_4 &\ge \Bigl("),
        ]
        for label, old, new in k_mutations:
            mut = self.clean_tex.replace(old, new, 1)
            self.assertNotEqual(mut, self.clean_tex, f"Replacement failed for {label}")
            self.assertTrue(self._run_checker_on_mutated_tex(mut, f"flip_{label}_dir"), f"Failed to catch {label}")

    def test_05_checker_catches_typos_in_moments_taylor_mirrors_and_deficit(self) -> None:
        mutations = [
            ("cubic_base_typo", "0.64047397", "0.64049"),
            ("taylor_mid_typo", "0.16826970", "0.16828700"),
            ("general_t_moment_typo", "$m_2=t$, $m_4=3t^2-t$, and $m_6=15t^3-15t^2+t$", "$m_2=t$, $m_4=3t^2+t$, and $m_6=15t^3-15t^2+t$"),
            ("d8_typo", "f^{(8)}(0)=-43<0", "f^{(8)}(0)=-42<0"),
            ("crossing_typo", "between $r=1.9$ and $r=2.0$", "between $r=1.7$ and $r=2.0$"),
            ("bessel_typo", "2K_{4i}(1)=-0.004321<0", "2K_{4i}(1)=-0.009999<0"),
            ("mirror_cd_typo", r"c(d)=\frac{6d^2-1-d^4}{(1+d^2)^2}", r"c(d)=\frac{5d^2-1-d^4}{(1+d^2)^2}"),
            ("mirror_taylor_typo", r"\varphi(E)=E-\frac{E^3}{24}+O(E^5)", r"\varphi(E)=E-\frac{E^3}{12}+O(E^5)"),
            ("deficit_typo", r"down to $6.36\times 10^{-7}$", r"down to $9.99\times 10^{-7}$"),
        ]
        for label, old, new in mutations:
            mut = self.clean_tex.replace(old, new, 1)
            self.assertNotEqual(mut, self.clean_tex, f"Replacement failed for {label}")
            self.assertTrue(self._run_checker_on_mutated_tex(mut, label), f"Failed to catch {label}")

    def test_06_checker_catches_swapped_table2_rows(self) -> None:
        row_05 = "$0.50$ & $0.778801$ & $0.247436$ & $0.494872$ & $0.880030$ & $0.474919$ & $0.005128$ \\\\"
        row_10 = "$1.00$ & $0.606531$ & $0.480381$ & $0.960762$ & $0.572895$ & $0.819628$ & $0.039238$ \\\\"
        mutated = self.clean_tex.replace(row_05 + "\n" + row_10, row_10 + "\n" + row_05, 1)
        self.assertNotEqual(mutated, self.clean_tex)
        self.assertTrue(self._run_checker_on_mutated_tex(mutated, "swap_table2"))

    def test_07_checker_catches_section2_and_counterexample_corruptions(self) -> None:
        mutations = [
            ("bad_prop2_iii", r"\pr_3(M_3)=2/3\neq 1=\pr_3(M_3^{-1})", r"\pr_3(M_3)=1/3\neq 1=\pr_3(M_3^{-1})"),
            ("bad_shear_price", r"\pr(S)=1/2=J\bigl(", r"\pr(S)=1/4=J\bigl("),
            ("bad_frac_table1", "$9/56$", "$9/55$"),
            ("bad_born_ce", "0.295488", "0.360000"),
            ("bad_born_11_128", "2g(1/8)=11/128", "2g(1/8)=13/128"),
            ("bad_born_5_32", r"\neq 5/32=g(1/4)", r"\neq 7/32=g(1/4)"),
            ("bad_born_c3_13_16", r"g(1/4)+g(1/4)+g(1/2)=13/16\neq 1", r"g(1/4)+g(1/4)+g(1/2)=15/16\neq 1"),
            ("bad_bounded_abs", "7.03125", "7.00000"),
            ("bad_bounded_prop4ii", r"\pr(G(t))=\frac{225}{32}\sin^2 t>0", r"\pr(G(t))=\frac{225}{16}\sin^2 t>0"),
            ("bad_Yz_def", r"Y_z(\theta):=e^{i\theta(\theta-2\pi)/(8\pi)}R_z(\theta)", r"Y_z(\theta):=e^{i\theta(\theta-2\pi)/(4\pi)}R_z(\theta)"),
        ]
        for label, old, new in mutations:
            mut = self.clean_tex.replace(old, new, 1)
            self.assertNotEqual(mut, self.clean_tex, f"Replacement failed for {label}")
            self.assertTrue(self._run_checker_on_mutated_tex(mut, label), f"Failed to catch {label}")

    def test_08_all_countermodels_and_alt_constructions_verified_directly(self) -> None:
        # Zero-price non-unitary negative control
        zp = engine.zero_price_nonunitary_control()
        self.assertAlmostEqual(zp["price"], 0.0, places=14)
        self.assertFalse(zp["is_unitary"])

        # Bounded non-unitary periodic & continuous counterexamples
        bc = engine.bounded_nonunitary_counterexample()
        self.assertEqual(bc["M_price_frac"], "225/32")
        self.assertAlmostEqual(bc["M_price_matrix"], 7.03125, places=12)
        self.assertTrue(bc["M4_eq_I"])
        self.assertAlmostEqual(bc["continuous_min_singular_val"], 0.25, places=9)

        # Five-point Gram-PSD obstruction, 50-digit eigsy agreement, multi-t checks, moments, Bessel, Hankel
        fp = engine.five_point_counterexample(Fraction(7, 4))
        self.assertLess(fp["Q_exp_exact"], -0.08)
        self.assertLess(fp["G_exp_eig_mp_np_err"], 1e-12)
        self.assertLess(fp["G_J_eig_mp_np_err"], 1e-12)
        self.assertAlmostEqual(fp["G_exp_min_eig_mp"], -0.003213928681927, places=12)
        self.assertAlmostEqual(fp["G_J_min_eig_mp"], 0.012113017115438, places=12)
        self.assertFalse(fp["G_exp_is_psd"])
        self.assertTrue(fp["G_J_is_psd"])
        self.assertFalse(fp["K_J_hankel_is_psd"])
        for mt in fp["multi_t_checks"]:
            self.assertAlmostEqual(mt["m4sq_minus_m2m6"], mt["formula_m4sq_minus_m2m6"], places=9)
            self.assertFalse(mt["is_gram_psd"])
            self.assertLess(mt["gram_n9_r7_4_min_eig"], -1e-3)
        self.assertGreater(fp["bessel_2K_xi0"], 0.8)
        self.assertLess(fp["bessel_2K_xi4"], -0.004)
        self.assertLess(fp["Q_exp_at_r1p9"], 0.0)
        self.assertGreater(fp["Q_exp_at_r2p0"], 0.2)

        # Alternative linear mirror parametrization d = tan(pi/4 - E/4)
        lin_alt = engine.evaluate_linear_mirror_parametrization()
        self.assertLess(lin_alt["max_linear_rot_match_err"], 1e-13)

        # Discontinuous SU(2) countermodel U_disc and continuous no-4pi-return countermodel Y_z
        Ud_2pi = engine.su2_discontinuous_z(2.0 * math.pi)
        self.assertLess(float(abs(Ud_2pi[0, 0] - 1.0) + abs(Ud_2pi[1, 1] - 1.0)), 1e-13)
        self.assertAlmostEqual(engine.exchange_price(Ud_2pi), 0.0, places=14)

        Yz_2pi = engine.u2_no_4pi_return_z(2.0 * math.pi)
        Yz_4pi = engine.u2_no_4pi_return_z(4.0 * math.pi)
        self.assertLess(float(abs(Yz_2pi[0, 0] + 1.0) + abs(Yz_2pi[1, 1] + 1.0)), 1e-13)
        self.assertLess(float(abs(Yz_4pi[0, 0] + 1.0) + abs(Yz_4pi[1, 1] + 1.0)), 1e-13)

        # W_z interferometric fringe discrepancy at pi/2
        Wz_pi2 = engine.u2_nonunit_det_sign_flip_z(math.pi / 2.0)
        self.assertAlmostEqual(float(0.5 * (Wz_pi2[0, 0] + Wz_pi2[1, 1]).real), 0.0, places=14)

        # Normalized-pair Born countermodel g(u) = 3u^2 - 2u^3 and its C^3 failure 13/16 != 1
        bn = engine.born_normalized_countermodel()
        self.assertEqual(bn["g_9_25_frac"], "4617/15625")
        self.assertEqual(bn["g_16_25_frac"], "11008/15625")
        self.assertEqual(bn["sum_345_frac"], "1")
        self.assertNotEqual(bn["unnorm_lhs_frac"], bn["unnorm_rhs_frac"])
        self.assertEqual(bn["c3_unit_vec_sum_frac"], "13/16")
        self.assertEqual(bn["c3_born_sum_frac"], "1")

    def test_09_born_breaks_for_non_quadratic_exponents_and_bad_J_inputs(self) -> None:
        bad_exponents = [0.25, 0.5, 1.0, 1.5, 1.99, 2.01, 2.5, 3.0, 4.0, 6.0]
        for row in engine.born_exponent_sweep(bad_exponents):
            self.assertFalse(row["satisfies_additivity"])
            self.assertGreater(row["max_abs_residual"], 1e-3)
        self.assertTrue(engine.born_exponent_sweep([2.0])[0]["satisfies_additivity"])
        with self.assertRaises(ValueError):
            engine.J_cost(0.0)
        with self.assertRaises(ValueError):
            engine.J_cost(-1.5)

    def test_10_reproduce_refuses_optimized_dirty_and_missing_manuscript(self) -> None:
        proc_opt = subprocess.run(
            [sys.executable, "-O", str(COMPANION_DIR / "reproduce.py"), "--from-scratch", str(self.tmp_path / "opt_out")],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(proc_opt.returncode, 0, "reproduce.py allowed -O execution")

        dirty_dir = self.tmp_path / "dirty_dir"
        dirty_dir.mkdir(exist_ok=True)
        (dirty_dir / "stale.json").write_text("{}", encoding="utf-8")
        proc_dirty = subprocess.run(
            [sys.executable, str(COMPANION_DIR / "reproduce.py"), "--from-scratch", str(dirty_dir)],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(proc_dirty.returncode, 0, "reproduce.py allowed non-empty scratch dir")

        incomplete = self.tmp_path / "incomplete_pkg"
        (incomplete / "model").mkdir(parents=True, exist_ok=True)
        for rel in ("reproduce.py", "check_paper.py", "requirements.txt", "LICENSE",
                    "model/__init__.py", "model/engine.py", "model/figures.py"):
            shutil.copy2(COMPANION_DIR / rel, incomplete / rel)
        proc_missing = subprocess.run(
            [sys.executable, str(incomplete / "reproduce.py"), "--from-scratch", str(self.tmp_path / "missing_out")],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(proc_missing.returncode, 0, "reproduce.py silently skipped missing main.tex")


if __name__ == "__main__":
    unittest.main(verbosity=2)
