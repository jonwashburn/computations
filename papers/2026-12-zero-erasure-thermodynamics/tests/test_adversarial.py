#!/usr/bin/env python3
"""
Standalone regression and manuscript-corruption test suite for:
"Thermodynamics and the Arrow of Time Alongside Zero-Erasure Causal Histories"
by Jonathan Washburn (2026).

Runs directly on the shipped package without requiring pre-generated caches.
Mutates signs, swaps reservoir coldnesses, tests equilibrium invariance alongside
intermediate non-minimal growth, checks numerical (N+1)-state macrostate d_TV,
verifies fixed-bijection TV floors and drift counterexamples, tests coarse-graining
trace failure and self-loop deletion, perturbs unitarity, verifies -O / missing-paper
refusal, and injects 10 corruptions into temporary copies of main.tex to confirm
check_paper.py rejects all ten injected corruptions loudly.
"""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

if (not __debug__) or os.environ.get("PYTHONOPTIMIZE", "").strip() not in ("", "0"):
    raise SystemExit("ERROR: Refusing optimized Python execution (-O / PYTHONOPTIMIZE).")

SCRIPT_DIR = Path(__file__).resolve().parent.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from check_paper import verify_manuscript  # noqa: E402
from model.engine import (  # noqa: E402
    BalanceOnlyLedger,
    ExchangeEvent,
    activity_count,
    are_trace_equivalent,
    binary_coldness_minus,
    binary_coldness_plus,
    binary_heat_flow_ratio,
    binary_is_strictly_inverted,
    compose_pair_unitary,
    einstein_asymmetric_nonconcentration,
    einstein_exact_peak,
    einstein_fixed_n_nonconcentration,
    einstein_heat_flow_ratio,
    exact_swap_chain_distribution,
    flux_from_ends,
    general_binary_swap_chain,
    landau_g,
    map_history,
    reverse_inverse_pair_unitary,
    run_exhaustive_equilibrium_check,
    run_trajectory_experiment,
    swap_reset_bijection,
    verify_binary_inversion_boundaries,
    verify_count_quotients_grid,
    verify_drift_counterexamples,
    verify_einstein_symmetric_variance,
    verify_fixed_bijection_tv_floors,
    verify_ledger_and_operator_reversal,
    verify_pointwise_gaussian_bound,
    verify_unequal_chains_and_pos_temp,
)
from reproduce import execute_pipeline  # noqa: E402


class TestAdversarialModelAndChecker(unittest.TestCase):
    """Adversarial mutations against the physics engine and manuscript checker."""

    def test_01_swap_coldnesses_reverses_heat_flow_sign(self) -> None:
        """Swapping hot and cold binary reservoirs flips ratio across 1 and flips delta_S sign."""
        hot_to_cold = binary_heat_flow_ratio(50, 50, 40, 10)
        cold_to_hot = binary_heat_flow_ratio(50, 50, 10, 40)
        self.assertGreater(hot_to_cold, 1)
        self.assertLess(cold_to_hot, 1)
        self.assertGreater(binary_coldness_plus(50, 10), binary_coldness_minus(50, 40))
        self.assertLess(binary_coldness_plus(50, 40), binary_coldness_minus(50, 10))
        qgrid = verify_count_quotients_grid()
        self.assertEqual(qgrid["binary_quotients_checked"] + qgrid["einstein_quotients_checked"], 151)
        inv = verify_binary_inversion_boundaries()
        self.assertEqual(inv["pairs_checked_N1_to_12"], 90)
        self.assertEqual(inv["odd_N3_E2_beta_minus"], 0.0)
        self.assertFalse(binary_is_strictly_inverted(3, 2))
        self.assertFalse(binary_is_strictly_inverted(4, 2))
        self.assertTrue(binary_is_strictly_inverted(4, 3))
        self.assertFalse(binary_is_strictly_inverted(4, 4))
        self.assertEqual((inv["partner_cex_omega_before"], inv["partner_cex_omega_after"]), (8, 6))

    def test_02_einstein_mode_and_fixed_n_nonconcentration(self) -> None:
        """Asymmetric Einstein mode E_A*=19 rejects both neighbors; fixed N_A=N_B=2 does not concentrate."""
        peak = einstein_exact_peak(20, 40, 60)
        self.assertEqual(peak["peaks"], [19])
        self.assertEqual(peak["exact_mean_float"], 20.0)
        r_20_to_19 = einstein_heat_flow_ratio(20, 40, 20, 40)
        r_19_to_18 = einstein_heat_flow_ratio(20, 40, 19, 41)
        self.assertEqual((r_20_to_19.numerator, r_20_to_19.denominator), (1600, 1599))
        self.assertGreater(r_20_to_19, 1)
        self.assertEqual((r_19_to_18.numerator, r_19_to_18.denominator), (27, 28))
        self.assertLess(r_19_to_18, 1)
        nc = einstein_fixed_n_nonconcentration(u_val=1000, delta=0.2)
        self.assertAlmostEqual(float(nc["beta22_limit"]), 0.432, places=12)
        self.assertGreater(float(nc["exact_tail_prob"]), 0.43)
        nc24 = einstein_asymmetric_nonconcentration(n_a=2, n_b=4, u_val=1000, delta=0.2)
        self.assertEqual((nc24["beta24_limit_var_num"], nc24["beta24_limit_var_den"]), (2, 63))
        self.assertLess(abs(float(nc24["exact_tail_prob"]) - float(nc24["beta24_limit_tail"])), 5e-3)
        evar = verify_einstein_symmetric_variance()
        self.assertEqual(evar["cases_checked"], 4)
        self.assertLess(float(evar["cheb_n100_u10000_delta02"]), 0.032)

    def test_03_equilibrium_invariance_exact_chain_and_corollary1(self) -> None:
        """Verify zero equilibrium drift, 34-state Corollary 1 sum, exact chain d_TV, and Chebyshev bound."""
        exh = run_exhaustive_equilibrium_check(n_each=4, n_steps=20, seed=20261225)
        self.assertTrue(exh["bijective"])
        self.assertAlmostEqual(float(exh["exact_uniform_mean_delta_s"]), 0.0, places=14)
        self.assertLessEqual(float(exh["peak_max_delta_s"]), 0.0)
        self.assertEqual(int(exh["non_mode_count"]), 34)
        self.assertGreater(float(exh["non_mode_total_delta_s"]), 20.0)
        self.assertGreater(float(exh["min_start_delta_s"]), 3.0)

        exh2 = run_exhaustive_equilibrium_check(n_each=4, n_steps=35, seed=999999)
        self.assertAlmostEqual(float(exh2["exact_uniform_mean_delta_s"]), 0.0, places=14)
        self.assertLessEqual(float(exh2["peak_max_delta_s"]), 0.0)

        chain = exact_swap_chain_distribution(n_each=50, n_steps=400, start_ea=50, delta=0.2)
        self.assertLess(float(chain["d_tv_macro"]), 0.002)
        self.assertLessEqual(float(chain["exact_tail_prob"]), float(chain["chebyshev_bound"]) + 1e-14)
        self.assertLessEqual(float(chain["entropy_gap"]), float(chain["entropy_gap_bound"]) + 1e-12)
        self.assertGreater(float(chain["typicality_chebyshev_fraction"]), 0.936)
        self.assertGreater(float(chain["chebyshev_entropy_lower_bound"]), 53.2)
        self.assertLessEqual(float(chain["chebyshev_entropy_lower_bound"]), float(chain["mean_entropy"]))

        pos_ch = general_binary_swap_chain(n_a=50, n_b=50, total_u=20, n_steps=400, start_ea=18)
        self.assertGreater(float(pos_ch["beta_plus_A_start"]), 0.5)
        self.assertGreater(float(pos_ch["beta_plus_B_start"]), 2.5)
        self.assertGreater(float(pos_ch["beta_plus_A_eq"]), 1.2)
        self.assertTrue(pos_ch["all_macrostates_positive_beta_plus"])
        self.assertLess(float(pos_ch["d_tv_macro"]), 0.001)
        self.assertGreater(float(pos_ch["mean_entropy_gain"]), 7.5)

        uneq = verify_unequal_chains_and_pos_temp()
        self.assertTrue(uneq["unequal_30_50_U20_exact_second_is_none"])
        self.assertEqual((uneq["unequal_2_20_U10_ratio_1_to_0_num"], uneq["unequal_2_20_U10_ratio_1_to_0_den"]), (11, 20))
        self.assertLess(float(uneq["unequal_2_20_U10_mean_drift_at_1"]), 0.0)
        self.assertEqual((uneq["asym_boundary_200_100_ratio_num"], uneq["asym_boundary_200_100_ratio_den"]), (67, 68))
        self.assertEqual((uneq["asym_boundary_200_100_drift_num"], uneq["asym_boundary_200_100_drift_den"]), (-2, 897))
        self.assertTrue(uneq["pos_temp_N50_U20_all_states_positive"])
        self.assertFalse(uneq["pos_temp_N50_U40_all_states_positive"])
        self.assertFalse(uneq["pos_temp_N3_U1_all_states_positive"])

        floors = verify_fixed_bijection_tv_floors(n_each=50, start_k=40)
        self.assertGreater(floors["point_mass_tv_floor"], 0.84)
        self.assertAlmostEqual(floors["centered_cell_perm_var"], 200.0 / 49.0, places=11)
        self.assertGreater(floors["centered_cell_perm_tv"], 0.10)

        cex = verify_drift_counterexamples()
        self.assertGreater(float(cex["N10_single_swap_6_to_5_drift"]), 0.36)
        self.assertLess(float(cex["N4_single_swap_3_to_4_drift"]), -2.7)
        self.assertLess(float(cex["N10_cell_perm_max_nontrivial_drift"]), 0.0)
        self.assertTrue(all(d >= -1e-14 for d in cex["N4_cell_perm_drifts_c0_to_c4"]))

        traj = run_trajectory_experiment(n_each=50, n_steps=400, n_ensemble=50)
        self.assertEqual(traj["reverse_bit_errors"], 0)
        self.assertLessEqual(float(traj["peak_max_delta_s"]), 1e-12)
        self.assertGreater(float(traj["min_delta_s"]), 50.0)
        self.assertGreater(float(traj["inter_mean_delta_s"]), 15.0)
        self.assertEqual(landau_g(100), 232792560)
        self.assertTrue(verify_pointwise_gaussian_bound(50)["all_satisfied"])

    def test_04_coarse_graining_self_loop_deletion_and_trace_failure(self) -> None:
        """Deleting merged self-loops breaks activity conservation; merging unrelated accounts breaks trace equiv."""
        hist = [
            ExchangeEvent(0, 1, "i1"),
            ExchangeEvent(1, 0, "i2"),
            ExchangeEvent(0, 2, "x1"),
            ExchangeEvent(3, 1, "x2"),
            ExchangeEvent(1, 2, "x3"),
        ]
        merge = lambda a: 0 if a in (0, 1) else 1
        coarse_exact = map_history(merge, hist)
        coarse_broken = [e for e in coarse_exact if e.src != e.dst]

        self.assertEqual(activity_count({0}, coarse_exact), activity_count({0, 1}, hist))
        self.assertEqual(flux_from_ends({0}, coarse_exact), flux_from_ends({0, 1}, hist))
        self.assertEqual(flux_from_ends({0}, coarse_broken), flux_from_ends({0, 1}, hist))
        self.assertEqual(activity_count({0, 1}, hist) - activity_count({0}, coarse_broken), 4)

        e1 = ExchangeEvent(0, 1, "e1")
        e2 = ExchangeEvent(2, 3, "e2")
        self.assertTrue(are_trace_equivalent([e1, e2], [e2, e1]))
        merge_02 = lambda a: 0 if a in (0, 2) else a
        self.assertFalse(are_trace_equivalent(map_history(merge_02, [e1, e2]), map_history(merge_02, [e2, e1])))

    def test_05_noncommuting_swap_ledger_forgery_and_swap_reset(self) -> None:
        """Overlapping swaps fail trace equiv, forged ledger raises, and swap-reset collapses S bijectively."""
        p = ExchangeEvent(0, 1, "p")
        r = ExchangeEvent(1, 2, "r")
        self.assertFalse(are_trace_equivalent([p, r], [r, p]))
        with self.assertRaises(ValueError):
            BalanceOnlyLedger(balance=10, transactions=(50, -50))
        x0, x1 = (0, 0), (1, 0)
        y0 = swap_reset_bijection(x0)
        y1 = swap_reset_bijection(x1)
        self.assertNotEqual(x0[0], x1[0])
        self.assertEqual((y0[0], y1[0]), (0, 0))
        self.assertNotEqual(y0[1], y1[1])

    def test_06_nonunitary_perturbation_breaks_norm_conservation(self) -> None:
        """Perturbing a unitary composition out of U(2) breaks reverse-inverse and norm."""
        u = compose_pair_unitary(["H", "S", "R30"])
        u_rev = reverse_inverse_pair_unitary(["H", "S", "R30"])
        self.assertLess(float(np.linalg.norm(u_rev @ u - np.eye(2))), 1e-14)
        rev_4 = verify_ledger_and_operator_reversal(
            4,
            [ExchangeEvent(0, 1, "e1", "H"), ExchangeEvent(1, 2, "e2", "Ugen"), ExchangeEvent(0, 3, "e3", "S")],
        )
        self.assertLess(float(rev_4["reversed_operator_err"]), 1e-14)
        self.assertTrue(rev_4["combined_all_balances_zero"])
        self.assertTrue(rev_4["combined_sub_flux_zero"])
        u_damped = 0.9 * u
        v = np.array([1.0, 0.0], dtype=np.complex128)
        self.assertGreater(abs(float(np.vdot(u_damped @ v, u_damped @ v).real) - 1.0), 0.15)
        self.assertGreater(float(np.linalg.norm(u_rev @ u_damped - np.eye(2))), 0.1)

    def test_07_reproduce_refuses_optimized_nonempty_and_missing_paper(self) -> None:
        """reproduce.py must refuse -O, PYTHONOPTIMIZE, non-empty scratch, and missing main.tex."""
        repro = SCRIPT_DIR / "reproduce.py"
        with tempfile.TemporaryDirectory() as tmp:
            non_empty = Path(tmp) / "already_has_file"
            non_empty.mkdir()
            (non_empty / "cached.json").write_text("{}", encoding="utf-8")

            proc_o = subprocess.run(
                [sys.executable, "-O", str(repro), "--from-scratch", str(Path(tmp) / "fresh")],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(proc_o.returncode, 0)

            env = os.environ.copy()
            env["PYTHONOPTIMIZE"] = "1"
            proc_env = subprocess.run(
                [sys.executable, str(repro), "--from-scratch", str(Path(tmp) / "fresh2")],
                capture_output=True,
                text=True,
                env=env,
            )
            self.assertNotEqual(proc_env.returncode, 0)

            env.pop("PYTHONOPTIMIZE", None)
            proc_ne = subprocess.run(
                [sys.executable, str(repro), "--from-scratch", str(non_empty)],
                capture_output=True,
                text=True,
                env=env,
            )
            self.assertNotEqual(proc_ne.returncode, 0)

            proc_missing_tex = subprocess.run(
                [
                    sys.executable,
                    str(repro),
                    "--from-scratch",
                    str(Path(tmp) / "fresh3"),
                    "--paper",
                    str(Path(tmp) / "nonexistent_main.tex"),
                ],
                capture_output=True,
                text=True,
                env=env,
            )
            self.assertNotEqual(proc_missing_tex.returncode, 0)

    def test_08_check_paper_catches_injected_manuscript_defects(self) -> None:
        """Standalone test: generate outputs if absent, then inject 10 corruptions; all ten must fail."""
        paper_candidates = [
            SCRIPT_DIR / "paper" / "main.tex",
            SCRIPT_DIR.parent / "paper" / "main.tex",
            SCRIPT_DIR.parent.parent / "paper" / "main.tex",
        ]
        paper_path = next((p for p in paper_candidates if p.exists()), None)
        self.assertIsNotNone(paper_path, "main.tex must be present for adversarial manuscript checks")
        assert paper_path is not None

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            res_candidates = [
                SCRIPT_DIR / "_canonical_build" / "results.json",
                SCRIPT_DIR.parent / "outputs" / "results.json",
            ]
            fx_candidates = [
                SCRIPT_DIR / "model" / "fixtures.json",
                SCRIPT_DIR.parent / "outputs" / "fixtures.json",
            ]
            res_path = next((p for p in res_candidates if p.exists()), None)
            fx_path = next((p for p in fx_candidates if p.exists()), None)
            if res_path is None or fx_path is None:
                # Standalone fallback: build fresh outputs in tmp_path
                out_tmp = tmp_path / "standalone_out"
                out_tmp.mkdir(parents=True, exist_ok=True)
                execute_pipeline(out_tmp)
                res_path = out_tmp / "results.json"
                fx_path = out_tmp / "fixtures.json"

            original_tex = paper_path.read_text(encoding="utf-8")
            baseline = verify_manuscript(paper_path, res_path, fx_path)
            self.assertGreater(baseline["total_checks"], 280)

            mutations = [
                ("table1_subsystem_label",
                 "Internal + boundary mix & $\\{0, 1\\}$ & $6$ & $2$ & $3$ & $7$ & $-1$",
                 "Internal + boundary mix & $\\{0, 2\\}$ & $6$ & $2$ & $3$ & $7$ & $-1$"),
                ("table1_sign_flip",
                 "Internal + boundary mix & $\\{0, 1\\}$ & $6$ & $2$ & $3$ & $7$ & $-1$",
                 "Internal + boundary mix & $\\{0, 1\\}$ & $6$ & $2$ & $3$ & $7$ & $+1$"),
                ("table2b_panel_heading_mean_corrupt",
                 "mode $E_A^* = 19$, mean $20$",
                 "mode $E_A^* = 19$, mean $21$"),
                ("table2b_fraction_swap",
                 "$20$ & $40$ & $77.295$ & $0.6678$ & $0.6685$ & $1600/1599$ & $+0.0006$ & Yes",
                 "$20$ & $40$ & $77.295$ & $0.6678$ & $0.6685$ & $1599/1600$ & $+0.0006$ & Yes"),
                ("table2a_direction_flip",
                 "$40$ & $10$ & $46.105$ & $-1.291$ & $+1.291$ & $1600/121$ & $+2.582$ & Yes",
                 "$40$ & $10$ & $46.105$ & $-1.291$ & $+1.291$ & $1600/121$ & $+2.582$ & No"),
                ("table3_hoeffding_drift",
                 "$50$  & $1.60 \\times 10^{28}$ & $1.01 \\times 10^{29}$  & $64.941$  & $9.91 \\times 10^{-30}$  & $1.21 \\times 10^{-4}$  & $3.66 \\times 10^{-2}$",
                 "$50$  & $1.60 \\times 10^{28}$ & $1.01 \\times 10^{29}$  & $64.941$  & $9.91 \\times 10^{-30}$  & $1.21 \\times 10^{-4}$  & $3.76 \\times 10^{-2}$"),
                ("fig3_caption_corruption",
                 "mean $\\Delta S = +18.33$",
                 "mean $\\Delta S = +19.33$"),
                ("sec6_prose_N100_pstart",
                 "At $N = 100$, $p_{\\mathrm{start}} = 1.10 \\times 10^{-59}$",
                 "At $N = 100$, $p_{\\mathrm{start}} = 1.20 \\times 10^{-59}$"),
                ("sec6_repeated_25007_first_only",
                 "exact mean $\\mathbb{E}[E_A(400)] = 25.007$",
                 "exact mean $\\mathbb{E}[E_A(400)] = 25.107$"),
                ("theorem7_intermediate_ineq_flip",
                 r"&\;\iff\; \beta_+^{\mathrm{bin}}(N_B, E_B) > \beta_-^{\mathrm{bin}}(N_A, E_A)",
                 r"&\;\iff\; \beta_+^{\mathrm{bin}}(N_B, E_B) < \beta_-^{\mathrm{bin}}(N_A, E_A)"),
            ]

            for name, old, new in mutations:
                self.assertIn(old, original_tex, f"Mutation anchor missing for {name}")
                corrupted = tmp_path / f"corrupted_{name}.tex"
                corrupted.write_text(original_tex.replace(old, new, 1), encoding="utf-8")
                with self.assertRaises(AssertionError, msg=f"check_paper.py failed to catch {name}"):
                    verify_manuscript(corrupted, res_path, fx_path)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestAdversarialModelAndChecker)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        sys.exit(1)
