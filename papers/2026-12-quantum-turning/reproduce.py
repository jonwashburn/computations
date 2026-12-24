#!/usr/bin/env python3
"""Hermetic from-scratch reproduction script for:
Unitary Phase Turning, Spin-1/2, and the Born Rule on Reversible Complex Pairs.

Usage:
    python reproduce.py --from-scratch /tmp/quantum_turning_out
    python reproduce.py --in-place
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


if not __debug__ or os.environ.get("PYTHONOPTIMIZE", "") not in ("", "0"):
    sys.stderr.write("ERROR: Optimized execution (-O or PYTHONOPTIMIZE) is forbidden; assertions must remain active.\n")
    sys.exit(2)

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
os.environ["PYTHONHASHSEED"] = "0"


SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))


def run_expected_first_tests(results: dict[str, Any]) -> tuple[list[str], int]:
    """Run all numerical assertions with expected values logged before each assertion."""
    lines: list[str] = []
    passed = 0

    lines.append("QUANTUM TURNING COMPANION TEST SUITE")
    lines.append("Provenance: [Calculated] directly from model/engine.py equations")
    lines.append("Rule: Expected value is printed BEFORE every assertion.")
    lines.append("=" * 74)

    def check_close(name: str, expected: float, actual: float, tol: float = 1e-12) -> None:
        nonlocal passed
        exp_f = float(expected)
        act_f = float(actual)
        lines.append(f"[TEST] {name}")
        lines.append(f"  expected : {exp_f!r} (tol={tol:g})")
        lines.append(f"  actual   : {act_f!r}")
        assert abs(act_f - exp_f) <= tol, f"{name}: expected {exp_f}, got {act_f}"
        lines.append("  status   : PASS")
        passed += 1

    def check_eq(name: str, expected: Any, actual: Any) -> None:
        nonlocal passed
        lines.append(f"[TEST] {name}")
        lines.append(f"  expected : {expected!r}")
        lines.append(f"  actual   : {actual!r}")
        assert actual == expected, f"{name}: expected {expected!r}, got {actual!r}"
        lines.append("  status   : PASS")
        passed += 1

    def check_lt(name: str, label: str, bound: float, actual: float) -> None:
        nonlocal passed
        bnd_f = float(bound)
        act_f = float(actual)
        lines.append(f"[TEST] {name}")
        lines.append(f"  expected : {label} < {bnd_f!r}")
        lines.append(f"  actual   : {act_f!r}")
        assert act_f < bnd_f, f"{name}: expected < {bnd_f}, got {act_f}"
        lines.append("  status   : PASS")
        passed += 1

    def check_gt(name: str, label: str, bound: float, actual: float) -> None:
        nonlocal passed
        bnd_f = float(bound)
        act_f = float(actual)
        lines.append(f"[TEST] {name}")
        lines.append(f"  expected : {label} > {bnd_f!r}")
        lines.append(f"  actual   : {act_f!r}")
        assert act_f > bnd_f, f"{name}: expected > {bnd_f}, got {act_f}"
        lines.append("  status   : PASS")
        passed += 1

    # 1. Reversible pairs, zero-price non-unitary control, & bounded non-unitary counterexample
    rp = results["reversible_pairs"]
    check_close("boost_diag_2_price_eq_9_8", 1.125, rp["boost_price"])
    check_close("boost_diag_2_reversible", rp["boost_price"], rp["boost_inv_price"])
    check_close("boost_price_eq_J4", rp["boost_J4"], rp["boost_price"])
    check_close("unit_shear_price_half", 0.5, rp["shear_price"])
    check_close("golden_ratio_sq_J_half", 0.5, rp["J_phi_sq"])
    check_close("complex_unimodular_det_1", 1.0, rp["complex_det"])
    check_close("complex_unimodular_reversible", rp["complex_price"], rp["complex_inv_price"])
    check_close("complex_price_eq_sum_of_squares", rp["complex_sos_price"], rp["complex_price"])
    check_close("complex_price_eq_J_sigma_max_sq", rp["complex_J_sigma_max_sq"], rp["complex_price"])
    check_close("unitary_zero_price", 0.0, rp["unitary_price"])
    check_close("price_basis_invariance", 0.0, rp["basis_invariance_err"])
    check_close("nonreversible_forward_price", 1.5, rp["nonrev_price"])
    check_close("nonreversible_inverse_price", -0.375, rp["nonrev_inv_price"])
    check_close("pauli_average_composition_law", rp["pauli_avg_rhs"], rp["pauli_avg_lhs"])
    check_close("three_component_M_price_2_3", 2.0 / 3.0, rp["three_component_price_M"])
    check_close("three_component_Minv_price_1", 1.0, rp["three_component_price_Minv"])

    zp = results["zero_price_nonunitary_control"]
    check_close("zero_price_nonunitary_price_0", 0.0, zp["price"])
    check_close("zero_price_nonunitary_abs_det_sqrt3_2", zp["expected_abs_det"], zp["abs_det"])
    check_close("zero_price_nonunitary_err_0p5", 0.5, zp["unitary_err"])
    check_eq("zero_price_nonunitary_is_unitary_false", False, zp["is_unitary"])

    bc = results["bounded_nonunitary_counterexample"]
    check_close("bounded_nonunitary_det_1", 1.0, bc["M_det_re"])
    check_close("bounded_nonunitary_M2_neg_I", 0.0, bc["M_sq_neg_I_err"])
    check_close("bounded_nonunitary_M4_pos_I", 0.0, bc["M_pow4_I_err"])
    check_eq("bounded_nonunitary_price_frac", "225/32", bc["M_price_frac"])
    check_close("bounded_nonunitary_price_7p03125", 7.03125, bc["M_price_matrix"])
    check_close("bounded_nonunitary_reversible", bc["M_price_matrix"], bc["M_inv_price_matrix"])
    check_close("bounded_continuous_group_law", 0.0, bc["continuous_group_err"])
    check_close("bounded_continuous_price_formula", 0.0, bc["continuous_price_formula_err"])
    check_close("bounded_continuous_max_sval_4", 4.0, bc["continuous_max_singular_val"], tol=1e-9)
    check_close("bounded_continuous_min_sval_0p25", 0.25, bc["continuous_min_singular_val"], tol=1e-9)

    # 2. Five-point counterexample, reciprocal kernel, zero-crossing, and Hankel check
    fp = results["five_point_counterexample"]
    check_eq("five_point_J_1_exact", "9/56", fp["J_frac"][1])
    check_eq("five_point_J_2_exact", "1089/1568", fp["J_frac"][2])
    check_eq("five_point_J_3_exact", "77841/43904", fp["J_frac"][3])
    check_eq("five_point_J_4_exact", "4601025/1229312", fp["J_frac"][4])
    check_eq("five_point_cubic_base_u1_trunc8", "0.96061777", fp["decimal_enclosure"]["cubic_base_u1_trunc8"])
    check_eq("five_point_cubic_base_u3_trunc8", "0.64047397", fp["decimal_enclosure"]["cubic_base_u3_trunc8"])
    check_lt("exp_neg_J_Q_strictly_negative", "Q_exp(c)", -0.08, fp["Q_exp_exact"])
    check_close("exp_neg_J_Q_matrix_matches_mp", fp["Q_exp_exact"], fp["Q_exp_matrix"], tol=1e-12)
    check_lt("exp_neg_J_taylor_ub_negative", "Q_exp_taylor_ub", -0.011, fp["Q_exp_taylor_ub_float"])
    check_close("exp_neg_J_decimal_ub_exact", -0.00936, fp["decimal_enclosure"]["Q_exp_decimal_ub_float"], tol=1e-15)
    check_lt("exp_neg_J_min_eigenvalue_negative", "lambda_min(G_exp)", -0.001, fp["G_exp_min_eig"])
    check_lt("exp_neg_J_min_eig_mp_matches_np", "|mp - np|", 1e-12, fp["G_exp_eig_mp_np_err"])
    check_close("exp_neg_J_min_eig_6dec", -0.003214, fp["G_exp_min_eig_mp"], tol=5e-7)
    check_close("exp_neg_J_moment_cs_violation_m4sq_minus_m2m6", 3.0, fp["moment_cs_gap_m4sq_minus_m2m6"], tol=1e-9)
    for mt in fp["multi_t_checks"]:
        t_tag = str(mt["t"]).replace(".", "p")
        check_close(f"multi_t_m4sq_minus_m2m6_formula_t{t_tag}", mt["formula_m4sq_minus_m2m6"], mt["m4sq_minus_m2m6"], tol=1e-9)
        check_lt(f"multi_t_gram_n9_min_eig_neg_t{t_tag}", f"lambda_min(t={mt['t']})", -1e-3, mt["gram_n9_r7_4_min_eig"])
    check_close("exp_neg_J_eighth_deriv_neg43", -43.0, fp["d8_exp_neg_J_at_zero"], tol=1e-9)
    check_gt("exp_neg_J_bessel_xi0_positive", "2 K_0(1)", 0.8, fp["bessel_2K_xi0"])
    check_lt("exp_neg_J_bessel_xi4_negative", "2 K_{4i}(1)", -0.004, fp["bessel_2K_xi4"])
    check_lt("exp_neg_J_r1p9_still_negative", "Q_exp(1.9)", 0.0, fp["Q_exp_at_r1p9"])
    check_gt("exp_neg_J_r2p0_positive", "Q_exp(2.0)", 0.2, fp["Q_exp_at_r2p0"])
    check_gt("reciprocal_K_J_Q_strictly_positive", "Q_J(c)", 0.5, fp["Q_J_exact"])
    check_close("reciprocal_K_J_Q_matrix_matches_frac", fp["Q_J_exact"], fp["Q_J_matrix"], tol=1e-12)
    check_lt("reciprocal_K_J_laplace_integral_err", "|Q_J - Q_laplace|", 1e-12, fp["Q_J_laplace_err"])
    check_gt("reciprocal_K_J_min_eigenvalue_positive", "lambda_min(G_J)", 0.0, fp["G_J_min_eig"])
    check_lt("reciprocal_K_J_min_eig_mp_matches_np", "|mp - np|", 1e-12, fp["G_J_eig_mp_np_err"])
    check_close("reciprocal_K_J_min_eig_6dec", 0.012113, fp["G_J_min_eig_mp"], tol=5e-7)
    check_lt("reciprocal_K_J_hankel_det_negative", "sech(2) - sech(1)^2", -0.15, fp["K_J_hankel_det_b1"])

    # 3. Two-mirror unitary turning law, N^-2 scaling, comparison faces, and scalar turn-vs-shrink
    for row in results["two_mirror_table"]:
        tag = f"E={row['E']}"
        check_close(f"two_mirror_R1_hermitian_{tag}", 0.0, row["R1_hermitian_err"])
        check_close(f"two_mirror_R1_involution_{tag}", 0.0, row["R1_involution_err"])
        check_close(f"two_mirror_R2_hermitian_{tag}", 0.0, row["R2_hermitian_err"])
        check_close(f"two_mirror_R2_involution_{tag}", 0.0, row["R2_involution_err"])
        check_close(f"two_mirror_U_price_zero_{tag}", 0.0, row["U_price"])
        check_close(f"two_mirror_U_det_one_{tag}", 1.0, row["U_det_re"])
        check_close(f"two_mirror_U_matches_gudermannian_rot_{tag}", 0.0, row["U_rot_match_err"])
        check_close(f"two_mirror_half_angle_sech_{tag}", 0.0, row["cos_phi_err"])
        check_close(f"two_mirror_half_angle_tanh_{tag}", 0.0, row["sin_phi_err"])

    for tr in results["trotter_convergence"]:
        if tr["N"] in (16, 64, 256):
            check_close(f"trotter_N{tr['N']}_inverse_N2_scaling", 1.0, tr["deficit_to_asymptotic_ratio"], tol=1e-3)
        if tr["N"] == 256:
            check_lt("trotter_N256_matrix_err", "max|U_step^256 - rot(1)|", 1e-6, tr["matrix_err"])

    check_close("two_mirror_linear_alt_exact_rot", 0.0, results["two_mirror_linear_alt"]["max_linear_rot_match_err"])

    for fc in results["comparison_faces"]:
        check_close(f"comparison_faces_reconstruct_x_{fc['x_str']}", 0.0, fc["reconstruct_err"])
        check_close(f"comparison_faces_hyperbolic_x_{fc['x_str']}", 0.0, fc["hyperbolic_id_err"])
    check_close("comparison_faces_complex_extension", 0.0, results["complex_face_err"])

    for ts in results["turn_vs_shrink"]:
        if ts["t"] == 4.0:
            check_close(f"scalar_turn_shrink_a={ts['a']}_t=4", ts["exp_at"], ts["abs_val"])

    # 4. Spin-1/2, Hopf, and BOTH U(2) counterexamples (V_z and W_z)
    sp = results["spin_half"]
    check_close("hopf_future_null_cone", 0.0, sp["hopf_null_err"])
    check_close("hopf_outer_eq_herm", 0.0, sp["hopf_herm_err"])
    check_close("hopf_global_phase_invariance", 0.0, sp["hopf_phase_inv_err"])
    check_close("spin_half_2pi_is_minus_I", 0.0, sp["quarter_turns"][4]["dist_to_neg_I"])
    check_close("spin_half_4pi_is_plus_I", 0.0, sp["quarter_turns"][8]["dist_to_I"])
    check_close("spin_half_off_axis_2pi_minus_I", 0.0, sp["off_axis_2pi_neg_I_err"])
    check_close("spin_half_off_axis_4pi_plus_I", 0.0, sp["off_axis_4pi_pos_I_err"])
    u2ce = sp["u2_no_sign_flip_counterexample"]
    check_close("u2_Vz_zero_price", 0.0, u2ce["Vz_price"])
    check_close("u2_Vz_same_SO3_action", 0.0, u2ce["Vz_same_spatial_action_err"])
    check_close("u2_Vz_2pi_is_plus_I", 0.0, u2ce["Vz_2pi_pos_I_err"])
    wce = sp["u2_nonunit_det_sign_flip_counterexample"]
    check_close("u2_Wz_zero_price", 0.0, wce["Wz_price"])
    check_gt("u2_Wz_det_ne_1", "|det W(1.2) - 1|", 1.0, wce["Wz_det_dist_from_1"])
    check_close("u2_Wz_same_SO3_action", 0.0, wce["Wz_same_spatial_action_err"])
    check_close("u2_Wz_2pi_is_minus_I", 0.0, wce["Wz_2pi_neg_I_err"])
    check_close("u2_Wz_4pi_is_plus_I", 0.0, wce["Wz_4pi_pos_I_err"])
    check_close("u2_Wz_fringe_at_pi_2_is_zero", 0.0, wce["Wz_fringe_at_pi_2"])
    dce = sp["su2_discontinuous_countermodel"]
    check_close("su2_disc_zero_price", 0.0, dce["Ud_price"])
    check_close("su2_disc_det_1", 1.0, dce["Ud_det_re"])
    check_close("su2_disc_same_SO3_action", 0.0, dce["Ud_same_spatial_action_err"])
    check_close("su2_disc_0_is_plus_I", 0.0, dce["Ud_0_pos_I_err"])
    check_close("su2_disc_2pi_is_plus_I", 0.0, dce["Ud_2pi_pos_I_err"])
    yce = sp["u2_no_4pi_return_counterexample"]
    check_close("u2_Yz_zero_price", 0.0, yce["Yz_price"])
    check_close("u2_Yz_same_SO3_action", 0.0, yce["Yz_same_spatial_action_err"])
    check_close("u2_Yz_0_is_plus_I", 0.0, yce["Yz_0_pos_I_err"])
    check_close("u2_Yz_2pi_is_minus_I", 0.0, yce["Yz_2pi_neg_I_err"])
    check_close("u2_Yz_4pi_is_still_minus_I", 0.0, yce["Yz_4pi_neg_I_err"])

    # 5. Born rule, normalized countermodel, incompatibility, CHSH / Tsirelson
    for br in results["born_sweep"]:
        if br["p"] == 2.0:
            check_close("born_p2_zero_residual", 0.0, br["max_abs_residual"])
        else:
            check_gt(f"born_p{br['p']}_breaks_additivity", "max_abs_residual", 1e-3, br["max_abs_residual"])

    bn = results["born_normalized_countermodel"]
    check_eq("born_norm_ce_g_9_25_frac", "4617/15625", bn["g_9_25_frac"])
    check_eq("born_norm_ce_g_16_25_frac", "11008/15625", bn["g_16_25_frac"])
    check_eq("born_norm_ce_sum_1", "1", bn["sum_345_frac"])
    check_close("born_norm_ce_basis_sum_err", 0.0, bn["max_normalized_basis_sum_err"])
    check_eq("born_norm_ce_unnorm_lhs", "11/128", bn["unnorm_lhs_frac"])
    check_eq("born_norm_ce_unnorm_rhs", "5/32", bn["unnorm_rhs_frac"])
    check_eq("born_norm_ce_c3_unit_vec_fails", "13/16", bn["c3_unit_vec_sum_frac"])
    check_eq("born_c3_unit_vec_born_normalized", "1", bn["c3_born_sum_frac"])

    inc = results["incompatibility"]
    check_close("incompat_plus_X_before_dephase", 1.0, inc["tr_rho_plus_X"])
    check_close("incompat_plus_X_after_Z_dephase", 0.0, inc["tr_dephased_plus_X"])
    check_close("incompat_Z_preserved_under_Z_dephase", inc["tr_rho_arb_Z"], inc["tr_dephased_arb_Z"])

    ch_cl = results["chsh_classical"]
    check_eq("chsh_classical_16_assignments", 16, ch_cl["num_assignments"])
    check_eq("chsh_classical_max_2", 2, ch_cl["max_abs_S"])

    ch_opt = results["chsh_optimal"]
    check_close("chsh_sos_identity_exact", 0.0, ch_opt["sos_identity_err"])
    check_close("chsh_tsirelson_attained_2sqrt2", 2.0 * math.sqrt(2.0), ch_opt["S_bell"])
    check_close("chsh_bell_M1_annihilated", 0.0, ch_opt["M1_bell_norm_sq"])
    check_close("chsh_bell_M2_annihilated", 0.0, ch_opt["M2_bell_norm_sq"])

    # 6. Real-only countermodel
    rc = results["real_countermodel"]
    check_close("real_SO2_commutes", 0.0, rc["so2_commutator_norm"])
    check_gt("real_O2_reflections_nonabelian", "||[R1, R2]||", 0.5, rc["o2_reflection_commutator_norm"])
    check_gt("complex_SU2_nonabelian", "||[Rx, Rz]||", 0.5, rc["su2_commutator_norm"])

    # 7. Randomized matrix checks & negative controls (including spectral norm ||S||_2)
    rs = results["randomized_suite"]
    check_lt("rand_25_unimodular_reversibility", "max_rev_err", 1e-11, rs["max_reversibility_err"])
    check_lt("rand_25_unimodular_sos", "max_sos_err", 1e-11, rs["max_sos_err"])
    check_lt("rand_25_unimodular_J_sigma", "max_J_err", 1e-11, rs["max_J_sigma_err"])
    check_gt("rand_10_nonunimodular_controls", "min_price_gap", 0.2, rs["min_nonreversible_price_gap"])
    check_lt("rand_25_pauli_average_law", "max_pauli_err", 1e-11, rs["max_pauli_avg_err"])
    check_lt("rand_15_tsirelson_sos", "max_tsir_sos_err", 1e-11, rs["max_tsirelson_sos_err"])
    check_lt("rand_15_tsirelson_spectral_norm_bound", "max(||S||_2 - 2*sqrt(2))", 1e-11, rs["max_tsirelson_excess"])

    lines.append("=" * 74)
    lines.append(f"SUMMARY: {passed}/{passed} assertions PASSED | fixtures={len(results['fixtures'])}")
    return lines, passed


def write_csv_tables(results: dict[str, Any], tables_dir: Path) -> None:
    """Export all tables as provenance-tagged CSV files."""
    tables_dir.mkdir(parents=True, exist_ok=True)

    fp = results["five_point_counterexample"]
    with (tables_dir / "table_five_point_kernels.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["provenance", "step_m", "ratio_frac", "J_frac", "J_float", "K_exp", "K_J_frac", "K_J_float", "toeplitz_coeff"])
        for m in range(5):
            w.writerow([
                "[Calculated]",
                m,
                fp["points_frac"][m],
                fp["J_frac"][m],
                f"{fp['J_float'][m]:.10f}",
                f"{fp['k_exp_float'][m]:.10f}",
                fp["k_J_frac"][m],
                f"{fp['k_J_float'][m]:.10f}",
                fp["toeplitz_coeffs"][m],
            ])

    with (tables_dir / "table_two_mirror_turning.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["provenance", "E", "d", "phi_half_rad", "theta_rad", "cos_theta", "sin_theta", "linear_deficit", "U_price"])
        for row in results["two_mirror_table"]:
            w.writerow([
                "[Calculated]",
                f"{row['E']:.4f}",
                f"{row['d']:.10f}",
                f"{row['phi_half_angle']:.10f}",
                f"{row['theta_full_angle']:.10f}",
                f"{row['cos_theta']:.10f}",
                f"{row['sin_theta']:.10f}",
                f"{row['linear_error']:.10f}",
                f"{row['U_price']:.2e}",
            ])

    with (tables_dir / "table_trotter_convergence.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["provenance", "E", "N", "total_angle", "angle_deficit", "asymptotic_E3_24N2", "matrix_err"])
        for row in results["trotter_convergence"]:
            w.writerow([
                "[Calculated]",
                f"{row['E']:.4f}",
                row["N"],
                f"{row['total_angle']:.10f}",
                f"{row['angle_deficit']:.10e}",
                f"{row['asymptotic_prediction']:.10e}",
                f"{row['matrix_err']:.10e}",
            ])

    with (tables_dir / "table_spin_half.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["provenance", "quarter_turns", "angle_deg", "spatial_x", "spatial_y", "spinor_overlap_re", "price"])
        for row in results["spin_half"]["quarter_turns"]:
            w.writerow([
                "[Calculated]",
                row["quarter_turns"],
                f"{row['angle_deg']:.1f}",
                f"{row['spatial_x']:.10f}",
                f"{row['spatial_y']:.10f}",
                f"{row['spinor_overlap_re']:.10f}",
                f"{row['price']:.2e}",
            ])

    with (tables_dir / "table_born_sweep.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["provenance", "p", "w_half_sum", "residual_equal", "residual_345"])
        for row in results["born_sweep"]:
            w.writerow([
                "[Calculated]",
                f"{row['p']:.2f}",
                f"{row['w_half_sum']:.10f}",
                f"{row['residual_equal']:.10f}",
                f"{row['residual_345']:.10f}",
            ])

    with (tables_dir / "table_chsh_sweep.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["provenance", "beta_deg", "S_bell", "S_product_00", "sos_identity_err"])
        for row in results["chsh_sweep"]:
            w.writerow([
                "[Calculated]",
                f"{row['beta_deg']:.2f}",
                f"{row['S_bell']:.10f}",
                f"{row['S_product_00']:.10f}",
                f"{row['sos_identity_err']:.2e}",
            ])


def execute_pipeline(out_dir: Path, sync_model_dir: Path | None = None, sync_paper_figs: Path | None = None) -> dict[str, Any]:
    """Run model calculations, assertions, CSV export, and figure generation into out_dir."""
    from model import engine, figures

    out_dir.mkdir(parents=True, exist_ok=True)
    results = engine.run_all_calculations()
    test_lines, passed = run_expected_first_tests(results)
    results["meta"]["assertion_count"] = passed
    results["meta"]["fixture_count"] = len(results["fixtures"])

    (out_dir / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    fixtures_payload = {
        "provenance": "[Calculated]",
        "fixture_count": len(results["fixtures"]),
        "fixtures": results["fixtures"],
    }
    (out_dir / "fixtures.json").write_text(json.dumps(fixtures_payload, indent=2) + "\n", encoding="utf-8")
    (out_dir / "TESTS.txt").write_text("\n".join(test_lines) + "\n", encoding="utf-8")

    write_csv_tables(results, out_dir / "tables")
    fig_paths = figures.generate_all_figures(results, out_dir / "figs")

    if sync_model_dir is not None:
        sync_model_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out_dir / "fixtures.json", sync_model_dir / "fixtures.json")
        shutil.copy2(out_dir / "TESTS.txt", sync_model_dir / "TESTS.txt")

    if sync_paper_figs is not None:
        sync_paper_figs.mkdir(parents=True, exist_ok=True)
        for fp in fig_paths:
            shutil.copy2(fp, sync_paper_figs / fp.name)

    print(f"[Calculated] Reproduced all outputs into {out_dir}")
    print(f"[Calculated] Assertions: {passed}/{passed} PASS | Fixtures: {len(results['fixtures'])} | Figures: {len(fig_paths)}")
    return results


def run_from_scratch(target_dir: Path) -> None:
    """Copy ONLY source files into a brand-new directory and execute hermetically from scratch."""
    target_dir = target_dir.resolve()
    if target_dir.exists() and any(target_dir.iterdir()):
        sys.stderr.write(
            f"ERROR: --from-scratch target '{target_dir}' already exists and is non-empty.\n"
            "Refusing to run with pre-existing files or cached intermediates.\n"
        )
        sys.exit(1)

    required_sources = [
        ("reproduce.py", "reproduce.py"),
        ("check_paper.py", "check_paper.py"),
        ("requirements.txt", "requirements.txt"),
        ("LICENSE", "LICENSE"),
        ("model/__init__.py", "model/__init__.py"),
        ("model/engine.py", "model/engine.py"),
        ("model/figures.py", "model/figures.py"),
        ("paper/main.tex", "paper/main.tex"),
    ]
    missing = [rel_src for rel_src, _ in required_sources if not (SCRIPT_DIR / rel_src).exists()]
    if missing:
        sys.stderr.write(f"ERROR: Required source/manuscript files missing for --from-scratch verification: {missing}\n")
        sys.exit(2)

    target_dir.mkdir(parents=True, exist_ok=True)
    src_copy = target_dir / "src"
    (src_copy / "model").mkdir(parents=True, exist_ok=True)
    (src_copy / "paper").mkdir(parents=True, exist_ok=True)

    for rel_src, rel_dst in required_sources:
        shutil.copy2(SCRIPT_DIR / rel_src, src_copy / rel_dst)

    outputs_dir = target_dir / "outputs"
    cmd = [sys.executable, str(src_copy / "reproduce.py"), "--_worker-out", str(outputs_dir)]
    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    env["NUMEXPR_NUM_THREADS"] = "1"
    env["PYTHONHASHSEED"] = "0"
    env.pop("PYTHONOPTIMIZE", None)

    proc = subprocess.run(cmd, cwd=str(src_copy), env=env, check=False)
    if proc.returncode != 0:
        sys.exit(proc.returncode)

    chk_cmd = [
        sys.executable,
        str(src_copy / "check_paper.py"),
        "--tex", str(src_copy / "paper" / "main.tex"),
        "--results", str(outputs_dir / "results.json"),
    ]
    chk = subprocess.run(chk_cmd, cwd=str(src_copy), env=env, check=False)
    if chk.returncode != 0:
        sys.exit(chk.returncode)


def main() -> None:
    parser = argparse.ArgumentParser(description="Hermetic reproduction for Unitary Phase Turning.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--from-scratch", type=Path, help="Brand-new output directory for hermetic reproduction.")
    group.add_argument("--in-place", action="store_true", help="Regenerate companion outputs and sync model/figs.")
    group.add_argument("--_worker-out", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.from_scratch is not None:
        run_from_scratch(args.from_scratch)
    elif args.in_place:
        out_dir = SCRIPT_DIR / "outputs"
        paper_figs = SCRIPT_DIR.parent / "paper" / "figs"
        execute_pipeline(
            out_dir=out_dir,
            sync_model_dir=SCRIPT_DIR / "model",
            sync_paper_figs=paper_figs if paper_figs.parent.exists() else None,
        )
    else:
        execute_pipeline(out_dir=args._worker_out)


if __name__ == "__main__":
    main()
