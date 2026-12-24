"""Verification tests for physics derivations, statistics, digitized fits,
exported curve consistency, and legal Definition-1 adaptive-tree / intertwining models.
"""
from __future__ import annotations

import cmath
import json
import math
import random
import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import engine as e  # noqa: E402
import results as rmod  # noqa: E402


class TestExchangeClockPhysics(unittest.TestCase):
    def test_quadrature_boost_complex_boundary_and_spacelike(self) -> None:
        # Test real 45-deg and general complex unitary L on complex non-diagonal B,
        # including the exact feasibility boundary a*b == |det B|^2 / 4 (a=1, b=2, d=2).
        inv_s2 = 1.0 / math.sqrt(2.0)
        L45 = ((inv_s2, inv_s2), (-inv_s2, inv_s2))
        B_diag = ((math.sqrt(2.0), 0j), (0j, math.sqrt(4.0)))
        boundary = e.quadrature_boost_collision(B_diag, L45, a=1.0, b=2.0)
        self.assertAlmostEqual(boundary["det_g_real"], 1.0, places=12)
        self.assertAlmostEqual(boundary["e_in_0"], 1.0, places=12)
        self.assertAlmostEqual(boundary["e_in_1"], 2.0, places=12)
        self.assertAlmostEqual(boundary["e_out_0"], 1.5, places=12)

        L_list = [
            L45,
            (
                (math.sqrt(0.35) * cmath.exp(0.4j), math.sqrt(0.65) * cmath.exp(-1.1j)),
                (-math.sqrt(0.65) * cmath.exp(0.7j), math.sqrt(0.35) * cmath.exp(-0.8j)),
            ),
        ]
        B_list = [
            B_diag,
            ((1.1 + 0.4j, -0.5 + 0.7j), (0.3 - 0.8j, 1.4 + 0.2j)),
        ]
        for B in B_list:
            d_th = (abs(e.mat2_det(B)) ** 2) / 4.0
            for L in L_list:
                self.assertLess(e.mat2_unitary_error(L), 1e-13)
                for a, b in ((1.0, max(2.5, d_th + 1.0)), (0.8, max(5.0, d_th / 0.8 + 0.5))):
                    out = e.quadrature_boost_collision(B, L, a, b)
                    self.assertAlmostEqual(out["det_g_real"], 1.0, places=12)
                    self.assertAlmostEqual(out["det_g_imag"], 0.0, places=12)
                    self.assertAlmostEqual(out["e_in_0"], a, places=12)
                    self.assertAlmostEqual(out["e_in_1"], b, places=12)
                    self.assertAlmostEqual(out["e_out_0"], out["c_expected"], places=12)
                    self.assertTrue(a < out["e_out_0"] < b)
                    self.assertLess(out["energy_conserved_err"], 1e-12)
                    self.assertLess(out["det_delta_q"], 0.0)
                    self.assertLess(out["spacelike_err"], 1e-12)

    def test_threshold_removal_below_hyperbola(self) -> None:
        demo = e.boost_threshold_removal_demo(a=0.25, b=0.75, d_thresh=3.0)
        self.assertTrue(demo["ab_below_threshold"])
        self.assertTrue(all(v >= 3.0 - 1e-12 for v in demo["pair_products"].values()))
        self.assertLess(demo["linear_midpoint_err"], 1e-13)

    def test_swap_vs_deflect_countermodel(self) -> None:
        cmp_res = e.swap_vs_deflect_phase_comparison()
        self.assertLess(cmp_res["cal_diff_E1"], 1e-14)
        self.assertAlmostEqual(cmp_res["diff_E2"], 2.0, places=12)
        self.assertLess(cmp_res["linear_deflection_err"], 1e-14)
        self.assertGreater(cmp_res["quadratic_deflection_err"], 0.5)

    def test_chou_dataset_exact_counts_and_exact_rational_chernoff(self) -> None:
        chou = e.load_chou_dataset(ROOT / "data" / "chou2024")
        self.assertEqual(chou["longest_delay_us"], 20)
        self.assertEqual(chou["total_attempts"], 75_000)
        self.assertEqual(chou["total_initialized"], 72_766)
        self.assertEqual(chou["half_range_attempted_exact"], "3961/5000")
        self.assertEqual(chou["observed_B"], 17_922)
        ch1 = e.chernoff_ordered_pair_tail(e.SMALL_BG_CEILING, observed_B=17_922)
        ch2 = e.chernoff_ordered_pair_tail(Fraction(762, 1000), observed_B=17_922)
        self.assertTrue(ch1["below_1e_6"])
        self.assertTrue(ch2["below_1e_2"])
        self.assertTrue(ch1["exact_rational_block_below_1e_6"])
        self.assertTrue(ch2["exact_rational_block_below_1e_2"])
        # Verify exact block flags respond faithfully to small observed_B (e.g., B = 0)
        ch_zero = e.chernoff_ordered_pair_tail(e.SMALL_BG_CEILING, observed_B=0)
        self.assertFalse(ch_zero["exact_rational_block_below_1e_6"])
        self.assertFalse(ch_zero["exact_rational_block_below_1e_2"])
        # Direct exact Fraction 80-block arithmetic
        grow1 = Fraction(1, 1) + Fraction(21, 200) * (Fraction(1, 1) + Fraction(250, 333))
        self.assertLessEqual(grow1 ** 125, Fraction(78, 100) * (Fraction(11, 10) ** 224))
        self.assertLess(210 * (Fraction(78, 100) ** 80), Fraction(1, 10 ** 6))
        # Exact common-mixture threshold fractions
        ms = chou["mixture_sensitivity"]
        self.assertEqual(ms["eta_for_0762_exact"], "1873/41500")
        self.assertEqual(ms["delta_for_0762_exact"], "1873/166500")
        self.assertEqual(ms["eta_for_observed_exact"], "69013/415000")
        self.assertEqual(ms["delta_for_observed_exact"], "69013/1665000")

    # Strictly legal Definition 1 four-row, two-configuration small-background apparatus
    # (eps = 1e-3, x = eps/2, y = 3*eps/2): verifies two-row support rule on every active
    # edge, true local intertwining D(t) U_t = U_0 D(t) at every node, strictly diagonal
    # terminal scores f = (+1, -1), separate-rail & simultaneous histories, Thm. 2 & Prop. 3.
    def test_legal_definition1_adaptive_tree_intertwining_and_mixture(self) -> None:
        eps = 1e-3
        x = 0.5 * eps
        y = 1.5 * eps
        # Spectators rows 2 and 3 are IDENTICAL in config 0 and config 1;
        # Rail rows (0, 1) satisfy B_1 = L B_0 with unitary L = [[0, 1], [-1, 0]].
        H0 = [
            (complex(math.sqrt(2 * x), 0.0), 0j),
            (0j, complex(math.sqrt(2 * y), 0.0)),
            (complex(math.sqrt(1.0 - 2 * x), 0.0), 0j),
            (0j, complex(math.sqrt(1.0 - 2 * y), 0.0)),
        ]
        H1 = [
            (0j, complex(math.sqrt(2 * y), 0.0)),
            (complex(-math.sqrt(2 * x), 0.0), 0j),
            (complex(math.sqrt(1.0 - 2 * x), 0.0), 0j),
            (0j, complex(math.sqrt(1.0 - 2 * y), 0.0)),
        ]
        configs = (H0, H1)

        # Verify Q(0) = Q(1) = I and sharp rail energies
        for idx, H in enumerate(configs):
            Q00 = sum(r[0].conjugate() * r[0] for r in H)
            Q11 = sum(r[1].conjugate() * r[1] for r in H)
            Q01 = sum(r[0].conjugate() * r[1] for r in H)
            self.assertAlmostEqual(Q00.real, 1.0, places=14)
            self.assertAlmostEqual(Q11.real, 1.0, places=14)
            self.assertAlmostEqual(abs(Q01), 0.0, places=14)
        self.assertAlmostEqual(e.row_energy(H0[0]), x, places=15)
        self.assertAlmostEqual(e.row_energy(H0[1]), y, places=15)
        self.assertAlmostEqual(e.row_energy(H1[0]), y, places=15)
        self.assertAlmostEqual(e.row_energy(H1[1]), x, places=15)

        pairs = [(u, v) for u in range(4) for v in range(4) if u != v]
        p_cfg = [
            {k: (abs(e.mat2_det((H[k[0]], H[k[1]]))) ** 2) / 2.0 for k in pairs}
            for H in configs
        ]
        self.assertAlmostEqual(sum(p_cfg[0].values()), 1.0, places=14)
        self.assertAlmostEqual(sum(p_cfg[1].values()), 1.0, places=14)

        def check_support_rule(k: tuple[int, int], U: e.Mat2) -> None:
            """Assert Definition 1(3): U is unitary, and every nonzero edge (j, i) preserves
            all spectator rows v not in k and satisfies B_{k,j} = L B_{k,i} with L in U(2).
            """
            self.assertLess(e.mat2_unitary_error(U), 1e-13)
            u_idx, v_idx = k
            for j in (0, 1):
                for i in (0, 1):
                    if abs(U[j][i]) > 1e-14:
                        for row_id in range(4):
                            if row_id not in (u_idx, v_idx):
                                self.assertEqual(configs[j][row_id], configs[i][row_id])
                        Bi = (configs[i][u_idx], configs[i][v_idx])
                        Bj = (configs[j][u_idx], configs[j][v_idx])
                        if abs(e.mat2_det(Bi)) > 1e-15:
                            L_req = e.mat2_mul(Bj, e.mat2_inv(Bi))
                            self.assertLess(e.mat2_unitary_error(L_req), 1e-12)

        inv_s2 = 1.0 / math.sqrt(2.0)
        Hadamard: e.Mat2 = ((inv_s2, inv_s2), (inv_s2, -inv_s2))
        Identity: e.Mat2 = ((1.0 + 0j, 0j), (0j, 1.0 + 0j))

        def diag_phase(t_val: float) -> tuple[complex, complex]:
            return (cmath.exp(1j * t_val * x), cmath.exp(1j * t_val * y))

        def intertwine(U0: e.Mat2, t_val: float) -> e.Mat2:
            d0, d1 = diag_phase(t_val)
            # Exact Proposition 3(1) conjugate U_t = D(t)^{-1} U_0 D(t)
            Ut: e.Mat2 = (
                (d0.conjugate() * U0[0][0] * d0, d0.conjugate() * U0[0][1] * d1),
                (d1.conjugate() * U0[1][0] * d0, d1.conjugate() * U0[1][1] * d1),
            )
            # Explicitly check D(t) U_t == U_0 D(t) entrywise
            for j, dj in ((0, d0), (1, d1)):
                for i, di in ((0, d0), (1, d1)):
                    self.assertLess(abs(dj * Ut[j][i] - U0[j][i] * di), 1e-14)
            return Ut

        # Track whether both separate-rail and simultaneous-rail histories were exercised
        seen_paths: set[str] = set()

        def eval_legal_tree(
            psi: tuple[complex, complex],
            depth: int,
            t_shift: float,
            history: tuple[tuple[int, int], ...],
        ) -> float:
            # Terminal leaf: strictly diagonal score f = (+1, -1) (no hidden unitary!)
            if depth == 0:
                return abs(psi[0]) ** 2 - abs(psi[1]) ** 2
            total = 0.0
            for k in pairs:
                # Choose an adaptive base unitary U0 depending on prior history:
                # - Off-diagonal mixing (Hadamard or phase-shifted Hadamard) ONLY on {0, 1},
                #   where spectators {2, 3} are identical and B_1 = L B_0.
                # - Diagonal phase turns (adaptive on history) on all other contacts so
                #   spectator invariance holds identically.
                if set(k) == {0, 1}:
                    seen_paths.add("simultaneous")
                    # Outcome-dependent adaptive Hadamard conditioned on exact prior contact label
                    prev_sum = sum(history[-1]) if history else 0
                    sign = 1.0 if (prev_sum % 2 == 0) else -1.0
                    U0: e.Mat2 = ((inv_s2, sign * inv_s2), (inv_s2, -sign * inv_s2))
                else:
                    if 0 in k:
                        seen_paths.add("S_only")
                    elif 1 in k:
                        seen_paths.add("T_only")
                    else:
                        seen_paths.add("outside")
                    # Outcome-dependent adaptive diagonal unitary (strictly legal under Definition 1)
                    prev_tag = (history[-1][0] * 4 + history[-1][1]) if history else 0
                    ph0 = cmath.exp(0.3j * (k[0] + prev_tag))
                    ph1 = cmath.exp(-0.2j * (k[1] + prev_tag))
                    U0 = ((ph0, 0j), (0j, ph1))

                Ut = intertwine(U0, t_shift)
                # Verify two-row support rule at EVERY visited node (root and deeper)
                check_support_rule(k, Ut)

                a0 = math.sqrt(p_cfg[0][k]) * psi[0]
                b0 = math.sqrt(p_cfg[1][k]) * psi[1]
                v0 = Ut[0][0] * a0 + Ut[0][1] * b0
                v1 = Ut[1][0] * a0 + Ut[1][1] * b0
                # If mutual contact already occurred at step 1, stop adaptively on {0,1}
                next_depth = 0 if (depth == 2 and set(k) == {0, 1}) else depth - 1
                total += eval_legal_tree((v0, v1), next_depth, t_shift, history + (k,))
            return total

        # Verify late-pulse intertwining M_t(a+b) == M_0(a + e^{i t eps} b) across settings
        for t_val in (0.0, 0.7 / eps, math.pi / eps):
            m_late = eval_legal_tree((inv_s2, inv_s2), 2, t_val, ())
            m_init = eval_legal_tree((inv_s2, inv_s2 * cmath.exp(1j * t_val * eps)), 2, 0.0, ())
            self.assertAlmostEqual(m_late, m_init, places=13)
        self.assertEqual(seen_paths, {"outside", "S_only", "T_only", "simultaneous"})

        # Verify Theorem 2 ceiling 250/333 across input phases
        vals = [
            eval_legal_tree((inv_s2, inv_s2 * cmath.exp(1j * ph)), 2, 0.0, ())
            for ph in (0.0, math.pi / 2.0, math.pi)
        ]
        half_range = 0.5 * (max(vals) - min(vals))
        self.assertGreater(half_range, 0.0)
        self.assertLessEqual(half_range, float(e.SMALL_BG_CEILING) + 1e-12)

        # Verify common-mixture sensitivity bound (Proposition 3(2))
        eta = 0.12
        delta_err = 0.015
        mix_hr = (1.0 - eta) * half_range + eta * 1.0 + delta_err
        self.assertLessEqual(mix_hr, float(e.SMALL_BG_CEILING) + (83.0 / 333.0) * eta + delta_err + 1e-12)

    def test_material_certificate_floor_and_counterexample(self) -> None:
        mat = e.material_cavity_scales()
        self.assertAlmostEqual(mat["b_cross_quanta"], 0.5968499827, places=6)
        for cav in mat["cavities"]:
            self.assertTrue(cav["below_4e_28"])
        # Verify B=0.6 still admits a valid Theorem 2 pricing ceiling near 0.7948 (far below unity)
        eps = 1e-3
        x, y = 0.6 * eps, 1.6 * eps
        c, d = 0.8, 0.301
        self.assertLess(2 * c * x, d * (2 * y - y * y))
        self.assertLess(1.0 / ((1.0 + c) * (1.0 - d)), 0.80)
        for eps in (1e-4, 1e-3, 1e-2, 0.05):
            cex = e.large_background_counterexample(eps=eps)
            self.assertAlmostEqual(cex["visibility"], 1.0 - 4.0 * eps, places=13)
            self.assertLess(cex["total_Q_err"], 1e-13)
            self.assertLess(cex["support_rule_err"], 1e-13)
            self.assertLess(cex["max_formula_err"], 1e-13)

    def test_history_aware_feedback_exceeds_reduced_coherence(self) -> None:
        # Full 36-history Kraus enumeration of Remark 3 on the Proposition 4 3-row apparatus
        # (eps = 1e-3, ion-like group S = {0, 2}), demonstrating explicitly that parity feedback
        # conditioned on dark contact labels beats |z|^2 = r^2 without discarding any trials.
        eps = 1e-3
        r = 1.0 - 4.0 * eps
        def build_H(theta: float) -> list[tuple[complex, complex]]:
            c, s = math.cos(theta), math.sin(theta)
            sr = math.sqrt(r)
            return [(complex(c, 0.0), complex(-s * sr, 0.0)), (complex(s, 0.0), complex(c * sr, 0.0)), (0j, complex(2.0 * math.sqrt(eps), 0.0))]

        H0, H1 = build_H(math.pi / 3.0), build_H(math.pi / 6.0)
        pairs = [(u, v) for u in range(3) for v in range(3) if u != v]
        p0 = {k: (abs(e.mat2_det((H0[k[0]], H0[k[1]]))) ** 2) / 2.0 for k in pairs}
        p1 = {k: (abs(e.mat2_det((H1[k[0]], H1[k[1]]))) ** 2) / 2.0 for k in pairs}
        internal = {k for k in pairs if set(k) == {0, 2}}

        # Verify single-step reduced overlap z = sum_k conj(u_k) v_k == r
        z_step = sum(math.sqrt(p0[k] * p1[k]) * (-1.0 if k in internal else 1.0) for k in pairs)
        self.assertAlmostEqual(z_step, r, places=14)
        reduced_two_step = z_step * z_step

        # Enumerate all 36 two-step dark histories, apply parity feedback before the mutual-contact
        # Hadamard readout step, and sum the unconditional diagonal score f = (+1, -1) over all 216 leaves.
        inv_s2 = 1.0 / math.sqrt(2.0)
        def eval_all_leaves(phi: float) -> float:
            psi_in = (inv_s2, inv_s2 * cmath.exp(1j * phi))
            total = 0.0
            for k1 in pairs:
                s1 = -1.0 if k1 in internal else 1.0
                v1 = (math.sqrt(p0[k1]) * psi_in[0], s1 * math.sqrt(p1[k1]) * psi_in[1])
                for k2 in pairs:
                    s2 = -1.0 if k2 in internal else 1.0
                    v2 = (math.sqrt(p0[k2]) * v1[0], s2 * math.sqrt(p1[k2]) * v1[1])
                    parity = s1 * s2
                    # Reader with access to (k1, k2) corrects dark parity before step 3
                    v2_corr = (v2[0], parity * v2[1])
                    for k3 in pairs:
                        a3 = math.sqrt(p0[k3]) * v2_corr[0]
                        b3 = math.sqrt(p1[k3]) * v2_corr[1]
                        if set(k3) == {0, 1}:
                            w0, w1 = inv_s2 * (a3 + b3), inv_s2 * (a3 - b3)
                        else:
                            w0, w1 = a3, b3
                        total += abs(w0) ** 2 - abs(w1) ** 2
            return total

        hr_feedback = 0.5 * (eval_all_leaves(0.0) - eval_all_leaves(math.pi))
        expected_formula = r * ((r + 2.0 * math.sqrt(3.0) * eps) ** 2)
        self.assertAlmostEqual(hr_feedback, expected_formula, places=13)
        self.assertGreater(hr_feedback, reduced_two_step)

    def test_two_disk_inequalities_interior_boundary_and_zero(self) -> None:
        for x in (0.05, 0.2, 0.5, 0.8):
            for y in (x, min(1.0, x + 0.01), min(1.0, x + 0.2)):
                b_max = math.sqrt((1.0 - x * x) * (1.0 - y * y))
                for b_frac in (0.0, 0.5, 1.0):
                    for rho_frac in (0.0, 0.3, 0.7, 1.0):
                        for k in range(8):
                            theta = -math.pi + (2.0 * math.pi * k) / 8.0
                            res = e.verify_two_disk_inequalities(x, y, b_frac * b_max, theta, rho_frac=rho_frac)
                            self.assertGreaterEqual(res["disk_slack"], -1e-13)
                            self.assertGreaterEqual(res["angle_slack"], -1e-13)
                            self.assertGreaterEqual(res["chord_slack"], -1e-13)
        z0 = e.verify_two_disk_inequalities(0.3, 0.7, 0.0, 0.0, rho_frac=0.0)
        self.assertEqual(z0["norm_z"], 0.0)
        self.assertEqual(z0["abs_arg_z"], 0.0)
        z_cancel = e.verify_two_disk_inequalities(math.sqrt(0.5), math.sqrt(0.5), 0.5, math.pi, rho_frac=1.0)
        self.assertLess(z_cancel["norm_z"], 1e-14)
        self.assertGreaterEqual(z_cancel["angle_slack"], -1e-13)

    def test_brandl_unrounded_conversion_calcium_budget_and_window(self) -> None:
        b_calc, b_in = e.compute_brandl_fig18(ROOT / "data" / "brandl2016_fig18_digitized.json")
        self.assertAlmostEqual(b_calc["glyph_center_ms"], 9.99975081, places=6)
        self.assertAlmostEqual(b_calc["glyph_center_contrast"], 0.52356531, places=7)
        self.assertAlmostEqual(b_calc["lower_edge_ms"], 9.68764017, places=6)
        self.assertAlmostEqual(b_calc["lower_edge_contrast"], 0.50289298, places=7)
        self.assertEqual(b_in["conservative_delay_ms"], 9.0)

        # Verify unrounded propagation at glyph center stays below premature-rounded 21955.6
        ctr = e.calcium_mass_budget(b_calc["glyph_center_ms"] / 1000.0, b_calc["glyph_center_contrast"])
        self.assertAlmostEqual(ctr["min_mass_u"], 21955.2125, places=3)

        cons = e.calcium_mass_budget(0.009, 0.50)
        self.assertGreater(cons["min_mass_u"], 18447.2)
        self.assertLess(cons["max_resolved_fraction_at_1e25_hz"], 1.0 / 400.0)
        win = e.uniform_delay_window_bound(0.010)
        self.assertTrue(win["passes_1_over_160"])

        delta = 0.05
        omega = 2.0 * math.pi * 40.0
        T = 1.0
        y = 0.5
        x = y * (1.0 - delta)
        b_ext = math.sqrt((1.0 - x * x) * (1.0 - y * y))
        z_step = complex(b_ext, 0.0) + (x * y) * cmath.exp(1j * 0.4)
        n = 50
        ts = [T * j / n for j in range(n + 1)]
        A = [1.0 + 0j]
        for _ in range(n):
            A.append(A[-1] * z_step)
        prim = lambda t: (cmath.exp(-1j * omega * t) - 1.0) / (-1j * omega * T)
        integral = sum((prim(ts[j + 1]) - prim(ts[j])) * A[j] for j in range(n))
        self.assertLessEqual(abs(integral), 6.0 / (delta * omega * T) + 1e-12)

    def test_schug_49pt_ols_normal_equations_and_l1_sensitivity(self) -> None:
        schug_path = ROOT / "data" / "schug2014_fig10_digitized.json"
        sc, sc_meta = e.compute_schug_fig10_ols(schug_path)
        self.assertEqual(sc_meta["n_settings"], 49)
        self.assertTrue(sc["separated"])
        self.assertGreater(sc["lambda_range_pp"][0], sc["v_range_pp"][1])
        raw = json.loads(schug_path.read_text(encoding="utf-8"))
        rng = random.Random(20261223)
        for key, prefix in (("Lambda", "lambda"), ("V", "v")):
            pts = raw[key]
            beta = [sc[f"{prefix}_constant_pp"], sc[f"{prefix}_cosine_pp"], sc[f"{prefix}_sine_pp"]]
            X = [[1.0, math.cos(math.pi * ph), math.sin(math.pi * ph)] for ph, _, _ in pts]
            Y = [y for _, y, _ in pts]
            resid = [Y[k] - sum(X[k][j] * beta[j] for j in range(3)) for k in range(len(pts))]
            for j in range(3):
                self.assertLess(abs(sum(X[k][j] * resid[k] for k in range(len(pts)))), 1e-10)
            XtX = [[sum(X[k][i] * X[k][j] for k in range(len(pts))) for j in range(3)] for i in range(3)]
            inv = e._inv3x3(XtX)
            pinv = [[sum(inv[i][m] * X[k][m] for m in range(3)) for k in range(len(pts))] for i in range(3)]
            for _ in range(25):
                dy = [rng.choice((-1.0, 1.0)) * (bar + raw["digitization_margin_pp"]) for _, _, bar in pts]
                db1 = sum(pinv[1][k] * dy[k] for k in range(len(pts)))
                db2 = sum(pinv[2][k] * dy[k] for k in range(len(pts)))
                amp_p = math.hypot(beta[1] + db1, beta[2] + db2)
                self.assertLessEqual(abs(amp_p - sc[f"{prefix}_amplitude_pp"]), sc[f"{prefix}_radius_pp"] + 1e-12)

    def test_exported_curve_equations_consistent(self) -> None:
        # Independently check exported fixture curves against closed-form reference expressions
        # (not just regenerating with the same helper functions).
        fix = json.loads((ROOT / "model" / "fixtures.json").read_text(encoding="utf-8"))
        mass_u_hz = (1.66053906892e-27 * (299792458.0 ** 2)) / 6.62607015e-34
        for pt in fix["background_floor_curve"]:
            b_val = pt["B"]
            expected_floor = 1.0 - 1.0 / ((2.0 * b_val + 1.0) ** 2)
            self.assertAlmostEqual(pt["floor"], expected_floor, places=14)
        for pt in fix["calcium_mass_curve"]:
            t_sec = pt["delay_ms"] / 1000.0
            exp_50 = (2.0 * (4.0e14 ** 2) * t_sec) / (-math.log(0.50) * mass_u_hz)
            exp_86 = (2.0 * (4.0e14 ** 2) * t_sec) / (-math.log(0.86) * mass_u_hz)
            self.assertAlmostEqual(pt["mass_u_at_v050"], exp_50, places=6)
            self.assertAlmostEqual(pt["mass_u_at_v086"], exp_86, places=6)


if __name__ == "__main__":
    unittest.main()
