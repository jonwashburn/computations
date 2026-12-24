"""Unit tests for companion/model/engine.py."""
from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "model"))

import engine  # noqa: E402


class TestAutonomousClocksAndBell(unittest.TestCase):
    def test_clock_launch_energy_and_exact_mse_identity(self) -> None:
        T = 4.0 * math.pi
        for n in (4, 8, 16, 32, 64):
            self.assertAlmostEqual(engine.clock_launch_energy_per_hand(n, T), (n - 1) / 8.0, places=12)
            for frac in (0.0, 0.13, 0.25, 0.5, 0.77, 1.0):
                t = frac * T
                m = engine.clock_pointer_moments(n, T, t)
                self.assertAlmostEqual(m["norm_sum"], 1.0, places=11)
                self.assertAlmostEqual(m["mse"], engine.clock_exact_mse(n, T, t), places=11)
                self.assertLessEqual(m["mse"], 2.0 / n + 1e-12)
            # Peak attained at t = T / n
            m_peak = engine.clock_pointer_moments(n, T, T / n)
            self.assertAlmostEqual(m_peak["mse"], 2.0 / n, places=11)

    def test_coupled_autonomous_clock_expm_converges(self) -> None:
        rows = engine.coupled_autonomous_clock_convergence(T=4.0 * math.pi, p_val=0.5, dial_sizes=(12, 24, 48))
        for r in rows:
            self.assertAlmostEqual(r["coupled_norm"], 1.0, places=10)
        self.assertGreater(rows[0]["l2_error_vs_ideal"], rows[1]["l2_error_vs_ideal"])
        self.assertGreater(rows[1]["l2_error_vs_ideal"], rows[2]["l2_error_vs_ideal"])
        self.assertLess(rows[2]["l2_error_vs_ideal"], 0.10)

    def test_algebraic_rotor_identity(self) -> None:
        r = 2.0 * math.pi
        T = 2.0 * r
        for i in range(101):
            t = T * i / 100.0
            x = math.cos(math.pi * t / T)
            self.assertAlmostEqual(engine.clock_rotor_velocity(x), engine.ideal_returning_pulse(t, r), places=13)

    def test_finite_page_probe_sign_and_rk4_phase(self) -> None:
        # Distinguishes exp(-i q.X) = -i from wrong sign +i at q.X = pi/2
        pr = engine.finite_page_probe_check(L_prog=64, x_pos=0.5, q_probe=math.pi)
        self.assertAlmostEqual(pr["target_im"], -1.0, places=12)
        self.assertLess(pr["error_vs_exact_box"], 1e-13)
        self.assertLess(pr["error_vs_target"], 1.0 / 64.0 + 1e-12)
        self.assertGreater(pr["error_vs_wrong_sign"], 1.9)
        # Independent RK4 ODE verification of resonant dynamical radiation phase
        rk = engine.resonant_dynamical_phase_rk4_check()
        self.assertLess(rk["rel_error"], 1e-10)

    def test_phase_corrected_normal_line_quadrature_convergence(self) -> None:
        nl = engine.normal_line_bounds()
        self.assertLess(nl["quad_diff_K_hi_16_vs_24"], 1e-9)
        self.assertLess(nl["quad_diff_G_star_16_vs_24"], 1e-5)
        self.assertTrue(0.0 < nl["calibrated_G_star_for_cont_lower"] < 2.0)
        self.assertAlmostEqual(nl["calibrated_K_at_G_star"], nl["continuum_visibility_lower"], places=11)
        self.assertTrue(nl["lipschitz_bound_9_over_200_valid"])
        # Verify parameter-dependent derivative bound tracks larger q honestly
        nl_bigq = engine.normal_line_bounds(q=0.1, T=4.0 * math.pi, G_hi=2.0)
        self.assertFalse(nl_bigq["lipschitz_bound_9_over_200_valid"])
        self.assertGreater(nl_bigq["derivative_bound"], 0.2)

    def test_massive_ward_and_offset_convergence(self) -> None:
        v = (0.0, 0.5, 0.0)
        p = (0.3, -0.4, 0.2)
        q = (-0.2, 0.1, 0.5)
        e_prev = 1e9
        for m in (10.0, 100.0, 1000.0, 10000.0):
            r = engine.massive_offset_limit_check(m, v, p, q)
            self.assertLess(r["ward_residual"], 1e-11)
            self.assertLess(r["current_norm"], 1.0)
            self.assertLess(r["energy_error"], e_prev)
            e_prev = r["energy_error"]
        self.assertLess(e_prev, 1e-4)
        eb = engine.energy_budget_bill(0.01, 12.0, 32)
        self.assertLess(eb["spectral_lower_bound"], -4.0)
        self.assertAlmostEqual(eb["total_upper_budget"], 19.5100971404682, places=10)

    def test_five_turn_source_and_relay(self) -> None:
        s = engine.verify_five_turn_bell_source()
        self.assertLess(s["preparation_l2_error"], 1e-14)
        self.assertLess(s["relay_max_l2_error"], 1e-14)
        self.assertLess(s["nonzero_momentum_weight"], 1e-30)

    def test_householder_launch_marginal_and_boost_reversal(self) -> None:
        lc = engine.carrier_launch_and_marginal_check(64, math.pi / 2.0)
        self.assertLess(lc["err_e0_to_u"], 1e-14)
        self.assertLess(lc["err_u_to_e0"], 1e-14)
        self.assertLess(lc["partial_trace_max_err_from_I_over_n"], 1e-14)
        self.assertLess(lc["carrier_only_site_prob_max_dev"], 1e-14)
        self.assertAlmostEqual(lc["carrier_only_site_prob_min"], 1.0 / 64.0, places=14)
        self.assertAlmostEqual(lc["carrier_only_site_prob_max"], 1.0 / 64.0, places=14)
        self.assertGreater(lc["min_energy"], 0.0)
        self.assertLess(lc["max_energy"], lc["ceiling_4pi_over_d"])

        bp = engine.bell_voyage_boost_schedule(0.6)
        bm = engine.bell_voyage_boost_schedule(-0.6)
        self.assertEqual(bp["order"], "right_before_left")
        self.assertEqual(bm["order"], "left_before_right")
        self.assertAlmostEqual(bp["strict_gap_turns"], 19.0, places=12)
        self.assertAlmostEqual(bp["max_interval_sq_in_d2"], -1008.0, places=10)

    def test_all_trials_chsh_table_matches_formula(self) -> None:
        V = 0.96
        eta = 0.90
        delta = 0.01
        t_bob = 0.4
        res = engine.bell_chsh_noisy_all_trials(t_bob, V, eta, delta)
        table = engine.bell_joint_table(t_bob, V, eta, delta)
        self.assertEqual(len(table), 16)
        self.assertAlmostEqual(sum(r["prob"] for r in table), 1.0, places=12)
        chsh = 0.0
        for r in table:
            sgn = 1.0 if r["x"] == r["y"] else -1.0
            c = -1.0 if (r["s"] == 1 and r["t"] == 1) else 1.0
            chsh += 4.0 * c * sgn * r["prob"]
        self.assertAlmostEqual(chsh, res["S_observed"], places=12)
        self.assertGreater(chsh, 2.15)
        # Verify ALL 4 no-signaling marginals (Alice for both settings, Bob for both settings)
        for s_val in (0, 1):
            for x_val in (0, 1):
                p_t0 = sum(r["prob"] for r in table if r["s"] == s_val and r["t"] == 0 and r["x"] == x_val)
                p_t1 = sum(r["prob"] for r in table if r["s"] == s_val and r["t"] == 1 and r["x"] == x_val)
                self.assertAlmostEqual(p_t0, p_t1, places=12)
        for t_val in (0, 1):
            for y_val in (0, 1):
                p_s0 = sum(r["prob"] for r in table if r["s"] == 0 and r["t"] == t_val and r["y"] == y_val)
                p_s1 = sum(r["prob"] for r in table if r["s"] == 1 and r["t"] == t_val and r["y"] == y_val)
                self.assertAlmostEqual(p_s0, p_s1, places=12)

    def test_half_tick_leakage_and_integer_tick_localization(self) -> None:
        for n in (8, 16, 32, 64):
            for cell in range(n):
                p_half = engine.carrier_dirichlet_prob(n, cell, 0.5, direction=1)
                self.assertGreaterEqual(p_half, 1.0 / (n * n) - 1e-15)
                p_tick = engine.carrier_dirichlet_prob(n, cell, 3.0, direction=1)
                expected = 1.0 if (cell % n == 3 % n) else 0.0
                self.assertAlmostEqual(p_tick, expected, places=12)

    def test_commutator_strictly_positive_across_aperture(self) -> None:
        s = 2.0 * math.pi + 0.25 * math.pi
        t = 2.0 * math.pi + 0.75 * math.pi
        for zA in (-0.5, -0.25, 0.0, 0.25, 0.5):
            for zB in (-0.5, -0.25, 0.0, 0.25, 0.5):
                val = engine.shared_mode_commutator_im(1.31, s, t, zA, zB)
                self.assertGreater(val, 0.0)

    def test_optical_ring_single_mode_chebyshev_and_log_floors(self) -> None:
        sm = engine.ring_single_mode_64_81()
        self.assertAlmostEqual(sm["p_click_minus_chart"], 64.0 / 81.0, places=12)
        self.assertAlmostEqual(sm["transferred_amp_magnitude"], 2.0 * math.sqrt(2.0) / 3.0, places=12)
        self.assertAlmostEqual(sm["p_click_plus_chart"], 0.0, places=15)
        self.assertLess(sm["dephasing_invariance_err"], 1e-14)
        self.assertGreater(sm["noisy_gap"], 0.5)
        # Verify Theorem 9(b) unit-calibrated polynomial Q(z) across odd, even, and mixed parity supports
        for amps, phi in (
            ((1.0 + 0j,), 0.0),
            ((0j, 1.0 + 0j), 0.3),
            ((math.sqrt(0.5) + 0j, math.sqrt(0.3) * 1j, math.sqrt(0.2) + 0j), -0.4),
            ((0j, math.sqrt(0.6) + 0j, 0j, math.sqrt(0.4) + 0j), 1.1),
        ):
            pc = engine.ring_unit_calibrated_polynomial_check(amps, phi=phi, T=0.25)
            self.assertAlmostEqual(pc["abs_P1"], 1.0, places=12)
            self.assertLess(pc["Q_at_1_err"], 1e-13)
            self.assertLess(pc["Q_prime_1_err"], 1e-13)
            self.assertLess(pc["max_Q_identity_err"], 1e-12)
            self.assertTrue(pc["obeys_floor"])
        ch = engine.ring_chebyshev_quotients()
        self.assertEqual(ch["T_n_int"], 72010600134783751)
        self.assertLess(ch["elementary_quotient"], 1.0 / 2000.0)
        self.assertLess(ch["exact_meeting_quotient"], ch["elementary_quotient"])
        # Logarithmic floor stays finite and negative even when < exp(-700)
        fl16 = engine.ring_discrepancy_floor(T=0.25, E=16.0, eta=0.9)
        self.assertTrue(fl16["suppressed_below_exp_minus_700"])
        self.assertTrue(math.isfinite(fl16["log10_prob_floor"]) and fl16["log10_prob_floor"] < -300.0)
        # Verify cancellation-free large-E evaluation
        fl_big = engine.ring_discrepancy_floor(T=0.25, E=1e9, eta=0.9)
        self.assertTrue(math.isfinite(fl_big["theta"]) and fl_big["theta"] > 0.0)
        hr = engine.horizon_single_input_floor(W=2.0, eta=0.8, c=0.5, t=2.0, d=0.4)
        self.assertTrue(hr["suppressed_below_exp_minus_700"])
        self.assertTrue(math.isfinite(hr["log10_B_sq"]) and hr["log10_B_sq"] < -100000.0)

    def test_early_hiding_certified_bounds_and_bandwidth_propagation(self) -> None:
        eh = engine.smooth_bump_early_hiding()
        self.assertLess(eh["full_early_re_max"], 1e-7)
        self.assertGreater(eh["full_early_im_max"], 0.1)
        self.assertGreater(eh["noisy_window_lower_bound"], 0.75)
        tr = eh["truncations"]
        for i in range(len(tr) - 1):
            self.assertGreater(tr[i]["lipschitz_upper_bound_f64"], tr[i + 1]["lipschitz_upper_bound_f64"])
            self.assertGreaterEqual(tr[i]["lipschitz_upper_bound_f64"], tr[i]["sampled_max_early_diff"])
            self.assertLess(tr[i]["exp_tail_norm_alpha_0_5"], tr[i + 1]["exp_tail_norm_alpha_0_5"])
        bw = engine.bandwidth_finite_difference_bound(eta=0.5, R_tail=2.0)
        self.assertLess(bw["reconstructed_upper_bound"], 0.5)
        self.assertGreater(bw["early_threshold_d"], 0.0)


if __name__ == "__main__":
    unittest.main()
