"""Unit tests verifying exact conservation, sharpness witnesses, bundle grouping,
contact cuts, passive history identity, optical dark margin, tile rigidity,
yo-yo dynamics, train initialization counterexample, continuous Hermitian maximum,
and surviving microscopic loopholes.
"""
from __future__ import annotations

import math
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import engine as e  # noqa: E402


class TestFlatWebBounds(unittest.TestCase):
    def test_crossing_rays_saturate_ordinary_bound(self) -> None:
        w = e.witness_crossing_rays()
        self.assertTrue(w["conserved"] and w["cuts_valid"] and w["ordinary"] and w["bundle_compatible"])
        self.assertEqual(w["L"], F(4))
        self.assertEqual(w["two_RM"], F(4))
        self.assertEqual(w["C"], F(0))
        self.assertEqual(w["A"], F(0))

    def test_bare_and_zero_relay_diamonds_fail_local_conservation(self) -> None:
        bare = e.witness_diamond(F(7, 3), [])
        zero = e.witness_diamond(F(7, 3), [0])
        self.assertFalse(bare["conserved"])
        self.assertFalse(zero["conserved"])
        self.assertEqual(bare["interior_residuals"]["1"], ["0", "2", "0", "0"])
        self.assertEqual(bare["interior_residuals"]["2"], ["0", "-2", "0", "0"])
        self.assertEqual(zero["interior_residuals"]["1"], ["0", "2", "0", "0"])
        self.assertEqual(zero["interior_residuals"]["2"], ["0", "-2", "0", "0"])

    def test_counterflow_diamond_saturates_cone_bound_and_repeats_confined(self) -> None:
        for s in (F(1), F(7, 3)):
            w = e.witness_diamond(s, [-1])
            self.assertTrue(w["conserved"] and w["cuts_valid"] and w["all_causal"])
            self.assertFalse(w["ordinary"])
            self.assertFalse(w["bundle_compatible"])
            self.assertEqual(w["R"], F(0))
            self.assertEqual(w["L"], 4 * s)
            self.assertEqual(w["C"], 4 * s)
            self.assertEqual(w["A"], -4 * s)
            self.assertEqual(2 * w["L"], w["Mt"] + w["two_RM"])

        # Repeated counterflow diamonds stay within radius R = s for all vertices (attaining equality at tips)
        rep = e.witness_repeated_counterflow_diamonds(F(1), 5, cut_radius=F(1))
        self.assertTrue(rep["conserved"] and rep["cuts_valid"] and rep["all_causal"] and rep["all_vertices_within_R"])
        self.assertEqual(rep["max_vertex_radius_sq"], F(1))
        self.assertEqual(rep["M"], F(4))
        self.assertEqual(rep["t"], F(10))
        self.assertEqual(rep["L"], F(20))
        self.assertEqual(rep["C"], F(20))
        self.assertEqual(rep["A"], F(-20))

    def test_noncausal_boundary_cuts_violate_ledger_bound(self) -> None:
        # Stationary wall carriers at x = +/-1 absorbing momentum residuals +/-2k give A = 0 and L = 4k > 2RM,
        # violating future-causal boundary cuts (proving causal cuts are essential in Theorem 1).
        places = [
            (F(0), F(0), F(0), F(0)), (F(0), F(1), F(0), F(0)), (F(0), F(-1), F(0), F(0)),
            (F(1), F(1), F(0), F(0)), (F(1), F(-1), F(0), F(0)),
            (F(2), F(0), F(0), F(0)), (F(2), F(1), F(0), F(0)), (F(2), F(-1), F(0), F(0)),
        ]
        # Repeat 3 diamonds with stationary side carriers acquiring p_x = +/-6
        k = 3
        places = [(F(0), F(0), F(0), F(0)), (F(0), F(1), F(0), F(0)), (F(0), F(-1), F(0), F(0))]
        edges = []
        light_edges = set()
        c_idx, r_idx, l_idx = 0, 1, 2
        p_r, p_l = F(0), F(0)
        for j in range(k):
            t_mid = F(2 * j + 1)
            t_end = F(2 * j + 2)
            rm = len(places); places.append((t_mid, F(1), F(0), F(0)))
            lm = len(places); places.append((t_mid, F(-1), F(0), F(0)))
            cn = len(places); places.append((t_end, F(0), F(0), F(0)))
            # Stationary carriers before impulse
            edges.append((r_idx, rm, (F(1), p_r, F(0), F(0))))
            edges.append((l_idx, lm, (F(1), p_l, F(0), F(0))))
            # Light legs of diamond j
            for a, b, sgn in [(c_idx, rm, F(1)), (c_idx, lm, F(-1)), (rm, cn, F(-1)), (lm, cn, F(1))]:
                light_edges.add(len(edges))
                edges.append((a, b, (F(1), sgn, F(0), F(0))))
            p_r += F(2)
            p_l -= F(2)
            r_idx, l_idx, c_idx = rm, lm, cn
        r_end = len(places); places.append((F(2 * k), F(1), F(0), F(0)))
        l_end = len(places); places.append((F(2 * k), F(-1), F(0), F(0)))
        edges.append((r_idx, r_end, (F(1), p_r, F(0), F(0))))
        edges.append((l_idx, l_end, (F(1), p_l, F(0), F(0))))
        w = e.evaluate_web(places, edges, {0, 1, 2}, {c_idx, r_end, l_end}, light_edges, F(2 * k), F(1))
        self.assertTrue(w["conserved"] and w["rays_valid"] and w["ordinary"])
        self.assertFalse(w["cuts_valid"])
        self.assertEqual(w["M"], F(4))
        self.assertEqual(w["A"], F(0))
        self.assertGreater(w["L"], w["two_RM"])

    def test_mixed_sign_nonnegative_aggregate_A_obeys_ordinary_bound(self) -> None:
        # One negative-moment auxiliary edge (-1) offset by a positive-moment auxiliary edge (+2) -> A = +1 >= 0,
        # not edgewise ordinary, yet L <= 2RM still holds.
        places = [
            (F(0), F(-1), F(0), F(0)), (F(0), F(1), F(0), F(0)),
            (F(2), F(1), F(0), F(0)), (F(2), F(-1), F(0), F(0)),
        ]
        edges = [
            (0, 2, (F(1), F(1), F(0), F(0))),    # light edge: L += 2
            (0, 2, (F(1), F(-1), F(0), F(0))),   # negative-moment aux: A += -2
            (1, 3, (F(2), F(-2), F(0), F(0))),   # positive-moment aux: A += +4
        ]
        w = e.evaluate_web(places, edges, {0, 1}, {2, 3}, {0}, F(2), F(1))
        self.assertTrue(w["conserved"] and w["cuts_valid"] and w["rays_valid"] and w["all_causal"])
        self.assertFalse(w["ordinary"])
        self.assertEqual(w["A"], F(2))
        self.assertLessEqual(w["L"], w["two_RM"])

    def test_bundle_theorem_requires_individual_causality(self) -> None:
        # Negative-energy auxiliary edges cancel each light leg inside a compatible bundle,
        # violating individual causality and exceeding L > 2RM once k > 2.
        s = F(1)
        k = 3
        places = [(F(0), F(0), F(0), F(0))]
        edges = []
        light_edges = set()
        center = 0
        t_now = F(0)
        for _ in range(k):
            up = len(places)
            places.append((t_now + s, s, F(0), F(0)))
            dn = len(places)
            places.append((t_now + s, -s, F(0), F(0)))
            nxt = len(places)
            places.append((t_now + 2 * s, F(0), F(0), F(0)))
            for a, b, sgn in [(center, up, F(1)), (center, dn, F(-1)), (up, nxt, F(-1)), (dn, nxt, F(1))]:
                light_edges.add(len(edges))
                edges.append((a, b, (F(1), sgn, F(0), F(0))))
                edges.append((a, b, (F(-1), -sgn, F(0), F(0))))
            center = nxt
            t_now += 2 * s
        # Stationary carrier carrying (4, 0, 0, 0) from initial center to final center
        edges.append((0, center, (F(4), F(0), F(0), F(0))))
        w = e.evaluate_web(places, edges, {0}, {center}, light_edges, t_now, s)
        self.assertTrue(w["conserved"] and w["cuts_valid"] and w["bundle_compatible"] and w["all_vertices_within_R"])
        self.assertFalse(w["all_causal"])
        self.assertGreater(w["L"], w["two_RM"])

    def test_translated_stationary_bundle_grouping_matches_theorem2(self) -> None:
        # Two spatially translated stationary edges with equal dx=(2,0,0,0) and opposite momenta
        # form one compatible displacement bundle (sum P = (2,0,0,0), P*dt == E*dx).
        places = [
            (F(0), F(-1), F(0), F(0)),
            (F(2), F(-1), F(0), F(0)),
            (F(0), F(1), F(0), F(0)),
            (F(2), F(1), F(0), F(0)),
        ]
        edges = [
            (0, 1, (F(1), F(1), F(0), F(0))),
            (2, 3, (F(1), F(-1), F(0), F(0))),
        ]
        w = e.evaluate_web(places, edges, {0, 2}, {1, 3}, set(), F(2), F(1))
        self.assertTrue(w["conserved"] and w["all_causal"] and w["bundle_compatible"])

    def test_finite_radius_caps_and_growing_energy(self) -> None:
        ord_cap = e.witness_finite_radius_ordinary_cap(F(1), F(6))
        self.assertTrue(ord_cap["conserved"] and ord_cap["rays_valid"] and ord_cap["ordinary"] and ord_cap["bundle_compatible"])
        self.assertEqual(ord_cap["L"], ord_cap["two_RM"])

        ord_r0 = e.witness_finite_radius_ordinary_cap(F(0), F(4))
        self.assertTrue(ord_r0["conserved"] and ord_r0["rays_valid"] and ord_r0["ordinary"] and ord_r0["all_vertices_within_R"])
        self.assertEqual(ord_r0["L"], F(0))

        cone_cap = e.witness_finite_radius_cone_cap(F(1), 2)
        self.assertTrue(cone_cap["conserved"] and cone_cap["all_causal"] and cone_cap["all_vertices_within_R"] and not cone_cap["ordinary"])
        self.assertEqual(2 * cone_cap["L"], cone_cap["Mt"] + cone_cap["two_RM"])

        # Arbitrary rational finite-radius cone cap (R = 3/2, t = 11, M = 5):
        # bridge vertices lie within s = 4/3 < R = 3/2, while outer boundary vertices sit at +/-R (distinguishing s vs R!)
        arb = e.witness_finite_radius_cone_cap_arbitrary(F(3, 2), F(11), F(5))
        self.assertTrue(arb["conserved"] and arb["cuts_valid"] and arb["all_causal"] and arb["rays_valid"])
        self.assertTrue(arb["all_vertices_within_R"])
        self.assertTrue(arb["bridge_vertices_within_s"])
        self.assertEqual(arb["bridge_s"], F(4, 3))
        self.assertEqual(arb["max_vertex_radius_sq"], F(9, 4))
        self.assertGreater(arb["max_vertex_radius_sq"], arb["bridge_s"] ** 2)
        self.assertEqual(arb["M"], F(5))
        self.assertEqual(arb["t"], F(11))
        self.assertEqual(2 * arb["L"], arb["Mt"] + arb["two_RM"])

        for n in (1, 2, 4, 8):
            g = e.witness_growing_energy(n, F(1), F(1))
            self.assertTrue(g["conserved"] and g["ordinary"])
            self.assertEqual(g["avg_light_energy"], F(2))
            self.assertEqual(g["light_fraction"], F(1, n))


class TestContactsPassiveAndOpticalMargin(unittest.TestCase):
    def test_cross_cut_contact_identity_and_unoccupied_partition(self) -> None:
        z = complex(3 / 5, 4 / 5)
        bal = e.holding_cut_analysis(
            [(1 + 0j, 0j), (0j, 1 + 0j), (3 / 5 + 0j, 4 * z / 5), (-4 * z.conjugate() / 5, 3 / 5 + 0j)],
            [0, 1],
        )
        self.assertAlmostEqual(bal["p_cross_direct"], 0.5, places=12)
        self.assertAlmostEqual(bal["p_cross_formula"], 0.5, places=12)

        mom = e.holding_cut_analysis(
            [(math.sqrt(8 / 5) + 0j, 0j), (0j, math.sqrt(2 / 5) + 0j), (math.sqrt(2 / 5) + 0j, 0j), (0j, math.sqrt(8 / 5) + 0j)],
            [0, 1],
        )
        self.assertAlmostEqual(mom["p_cross_direct"], 0.68, places=12)
        self.assertGreater(mom["p_cross_direct"], mom["product_floor"])

        # Unoccupied side gives P_cross == 0 (demonstrating occupied-row hypothesis in Theorem 4)
        empty_side = e.holding_cut_analysis([(1 + 0j, 0j), (0j, 1 + 0j), (0j, 0j)], [2])
        self.assertAlmostEqual(empty_side["p_cross_direct"], 0.0, places=12)

        # Singleton occupied sides cannot attain 2 E1 E2 / M^2 = 1/2 (H = I_2 gives P_cross = 1)
        singleton = e.holding_cut_analysis([(1 + 0j, 0j), (0j, 1 + 0j)], [0])
        self.assertAlmostEqual(singleton["p_cross_direct"], 1.0, places=12)

        # Scaled non-center-frame regression test: G1 = G2 = 2^{-24} diag(4, 1) has |p_tot|^2 = 9 * 2^{-48} < 1e-12
        # yet is NOT in the center frame (true P_x = 0.5 < 2 E1 E2 / M^2 = 25/32); product_floor must be None.
        scaled = e.holding_cut_analysis(
            [(2.0 ** -11 + 0j, 0j), (0j, 2.0 ** -12 + 0j), (2.0 ** -11 + 0j, 0j), (0j, 2.0 ** -12 + 0j)],
            [0, 1],
        )
        self.assertFalse(scaled["is_center_frame"])
        self.assertIsNone(scaled["product_floor"])
        self.assertAlmostEqual(scaled["p_cross_direct"], 0.5, places=12)
        self.assertAlmostEqual(scaled["p_cross_formula"], 0.5, places=12)

        # Ill-conditioned holding H = [[1, 1], [0, 2^-30]] loses binary64 Gram precision; must raise ValueError cleanly.
        with self.assertRaises(ValueError):
            e.holding_cut_analysis([(1 + 0j, 1 + 0j), (0j, 2.0 ** -30 + 0j)], [0])

    def test_passive_two_account_histories_identical_across_masses(self) -> None:
        p1 = e.passive_two_account_distribution([(2 + 0j, -1 + 0j), (2 + 0j, 1 + 0j)], horizon=3)
        p2 = e.passive_two_account_distribution([(4 + 0j, -2 + 0j), (4 + 0j, 2 + 0j)], horizon=3)
        self.assertEqual(p1["m_sq"], 16.0)
        self.assertEqual(p2["m_sq"], 256.0)
        self.assertEqual(p1["n_histories"], 64)
        self.assertNotAlmostEqual(p1["first_dark_zero"], p2["first_dark_zero"])
        self.assertEqual(p1["history_table"], p2["history_table"])

        # Counterexample showing directional symmetry alone is insufficient without joint mass blindness:
        # b = d XOR 1_{m^2 > 100} has fair direction & bit marginals yet distinguishes m^2 = 16 from 256 in 1 step.
        c1 = e.passive_correlated_bit_counterexample([(2 + 0j, -1 + 0j), (2 + 0j, 1 + 0j)])
        c2 = e.passive_correlated_bit_counterexample([(4 + 0j, -2 + 0j), (4 + 0j, 2 + 0j)])
        self.assertNotEqual(c1["history_table"], c2["history_table"])
        for c in (c1, c2):
            t = c["history_table"]
            self.assertAlmostEqual(t["(0,0)"]["prob"] + t["(0,1)"]["prob"], 0.5, places=12)
            self.assertAlmostEqual(t["(0,0)"]["prob"] + t["(1,0)"]["prob"], 0.5, places=12)

    def test_optical_aliasing_and_uniform_margin_separation(self) -> None:
        q = 16.0
        a = e.first_dark_zero(q)
        eps = 1e-4
        ref = e.two_arm_intensity(q, a + eps, 1.0 + eps, eps)
        for k in (3, 7, 15, 31):
            self.assertAlmostEqual(e.two_arm_intensity(q, k * a + eps, 1.0 + eps, eps), ref, places=12)
        floor = eps * eps / (8.0 * (1.0 + (1.0 + eps) ** 2))
        self.assertAlmostEqual(e.two_arm_intensity(q, a, 1.0 + eps, 0.0), floor, places=15)
        self.assertLess(e.two_arm_intensity(q, a - eps / (2.0 * q), 1.0, eps), 1e-24)
        eps_u = e.fixed_orbit_margin_eps(q, a)
        for b in (0.1, 0.5, 1.0, 2.0, 10.0):
            for d in (-eps_u, 0.0, eps_u):
                for h in (-eps_u, 0.0, eps_u):
                    self.assertLess(e.two_arm_intensity(q, a * (1.0 + d), b, h), 0.125)
        for n in range(1, 12):
            idx = e.escaping_dark_index(n)
            delta = e.escaping_spike_delta(n)
            self.assertAlmostEqual(e.two_arm_intensity(q, idx * a * (1.0 + delta), 1.0, 0.0), 0.25, places=14)


class TestAxialStripAndMicroscopicWalls(unittest.TestCase):
    def test_tile_rigidity_and_missing_budget_counterexample(self) -> None:
        # Three connected cells totaling D^2/2 = 8 (D=4, m=2 -> f=1/2), including a null interface (1, 1)
        res = e.verify_tile_rigidity(
            F(2), F(4),
            [F(2), F(3), F(3)],
            [F(1, 2), F(1, 2), F(1, 2)],
            [F(0), F(0), F(0)],
            [F(-1, 2), F(-1, 2), F(-1, 2)],
            [(0, 1, F(1), F(1)), (1, 2, F(0), F(1))],
        )
        self.assertTrue(res["null_ok"] and res["en_ok"] and res["pr_ok"] and res["flux_ok"] and res["connected"] and res["uniform_forced"])

        # Without the energy budget match, e = 2m/D, p = -m/D, j = 0 obeys null & interface conditions
        no_budget = e.verify_tile_rigidity(
            F(2), F(4),
            [F(4), F(4)],
            [F(1), F(1)],
            [F(0), F(0)],
            [F(-1, 2), F(-1, 2)],
            [(0, 1, F(1), F(0))],
        )
        self.assertTrue(no_budget["null_ok"] and no_budget["pr_ok"] and no_budget["flux_ok"] and no_budget["connected"])
        self.assertFalse(no_budget["en_ok"])
        self.assertFalse(no_budget["uniform_forced"])

        # Without pointwise null inequalities, a two-cell tiling with e_1 = f + eta, e_2 = f - eta,
        # p_1 = p_2 = -f, j_1 = j_2 = 0 matches both integrated budgets and the vertical interface (0, 1)
        # while breaking uniformity (Remark 2).
        no_null = e.verify_tile_rigidity(
            F(2), F(4),
            [F(4), F(4)],
            [F(3, 4), F(1, 4)],
            [F(0), F(0)],
            [F(-1, 2), F(-1, 2)],
            [(0, 1, F(0), F(1))],
        )
        self.assertTrue(no_null["en_ok"] and no_null["pr_ok"] and no_null["flux_ok"] and no_null["connected"])
        self.assertFalse(no_null["null_ok"])
        self.assertFalse(no_null["uniform_forced"])

    def test_exact_yoyo_cells_and_uninitialized_train_counterexample(self) -> None:
        for k in (1, 3, 7):
            c = e.yoyo_exact_cell(F(5, 3), F(5, 3) / (2 * F(k)))
            self.assertEqual(c["int_strip_energy"], c["int_force_moment"])
            self.assertEqual(c["int_strip_energy"] + c["int_force_moment"], c["budget_Tm2"])

        # Verify why E_n(0)=P_n(0)=m/2 is required in Definition 4:
        # With m=1, f_n=1, r_{n+1}=3 (D=6), E(t)=f_n(D/2-X(t)) and P(t)=f_n(D/2-t) satisfy EVERY cut
        # equation (Eq. 21), E(t)=|P(t)| across [0, D], and reversed return P(D)=-E(D), yet E(0)=3 != 1/2
        # and 2 f_n r_{n+1} = 6 != 1.
        m = F(1)
        f_n = F(1)
        r_next = F(3)
        D = 2 * m * r_next
        X = lambda t: min(t, D - t)
        E = lambda t: f_n * (D / 2 - X(t))
        P = lambda t: f_n * (D / 2 - t)
        for num in range(13):
            t = D * F(num, 12)
            self.assertEqual(E(t), abs(P(t)))
        self.assertEqual(P(D), -E(D))
        x_cut = F(-1, 5)
        for a_frac, b_frac in [(F(1, 6), F(1, 2)), (F(1, 3), F(5, 6))]:
            ta, tb = a_frac * D, b_frac * D
            self.assertLessEqual(abs(x_cut), min(X(ta), X(tb)))
            self.assertEqual(E(tb) + f_n * (X(tb) - x_cut), E(ta) + f_n * (X(ta) - x_cut))
            self.assertEqual(P(tb) - P(ta), -f_n * (tb - ta))
        self.assertNotEqual(E(F(0)), m / 2)
        self.assertNotEqual(2 * f_n * r_next, F(1))

    def test_dark_trains_indexing_and_reversible_drift(self) -> None:
        rows = e.dark_train_comparison(1.0, 16)
        self.assertEqual([row["esc_index"] for row in rows[:8]], [1, 3, 7, 15, 31, 63, 127, 255])
        self.assertEqual(rows[-1]["esc_index"], 65535)
        for row in rows:
            self.assertAlmostEqual(row["f_prev_esc_over_fref"] * row["r_esc_over_a"], 1.0, places=14)
            self.assertAlmostEqual(row["I_esc_at_spike"], 0.25, places=14)
        self.assertLess(rows[7]["I_fix_at_spike"], 1e-5)

        # Beyond binary64 integer precision limit (2^54 - 1 and 2^80 - 1): exact modular reduction preserves parity!
        for exp in (54, 80):
            j_huge = (1 << exp) - 1
            self.assertEqual(e.two_arm_intensity_dark_reduced(j_huge, F(0)), 0.0)
            self.assertAlmostEqual(e.two_arm_intensity_dark_reduced(j_huge, F(1)), 0.25, places=14)
            self.assertAlmostEqual(e.two_arm_intensity_dark_reduced(j_huge, F(1, j_huge)), 0.25, places=14)

        dr = e.reversible_drift_exact(4096, 4096)
        self.assertTrue(dr["between_2_and_3"])
        self.assertAlmostEqual(dr["gain_float"], 2.7179500811896657, places=12)
        # Verify generic drift parameters outside (2, 3) do not fail internally
        dr_small = e.reversible_drift_exact(10, 2)
        self.assertFalse(dr_small["between_2_and_3"])

    def test_continuous_hermitian_maximum_exceeds_grid20(self) -> None:
        cont = e.finite_hermitian_continuous_max_gap(1.0)
        gap_cont = cont["max_abs_diff_continuous"]
        gap_grid20 = max(e.finite_hermitian_two_level_demo(k / 20.0, 1.0, 1.0)["abs_diff"] for k in range(21))
        gap_one_ninth = e.finite_hermitian_two_level_demo(1.0 / 9.0, 1.0, 1.0)["abs_diff"]
        self.assertGreater(gap_one_ninth, gap_grid20)
        self.assertGreater(gap_cont, gap_one_ninth)
        self.assertAlmostEqual(gap_cont, 0.1052568, places=6)

    def test_smooth_onset_and_surviving_loopholes(self) -> None:
        for n in (4, 16, 64, 256, 4096):
            s = e.smooth_onset_rational(n)
            self.assertLessEqual(s["absorbed_over_target"], s["upper_bound_4z"] + 1e-18)
            self.assertAlmostEqual(s["sqrt_onset_ratio"], 1.0, places=14)
        loop = e.discrete_cyclic_shift_loophole(8)
        self.assertEqual([x["overlap"] for x in loop], [0, 1, 2, 3, 4, 3, 2, 1, 0])
        for k in range(17):
            ns = e.nonsmooth_unitary_loophole(k / 16.0, 1.5, 2.0)
            self.assertAlmostEqual(ns["phi"], ns["target"], places=12)
        # Endpoint-stable check near t = 0 and t = D (t = 1e-10 would fail naive acos(cos(...)))
        ns_near0 = e.nonsmooth_unitary_loophole(1e-10, 1.0, 1.0)
        self.assertAlmostEqual(ns_near0["phi"], ns_near0["target"], places=20)
        self.assertAlmostEqual(ns_near0["phi"], 2e-10, places=15)
        ns_nearD = e.nonsmooth_unitary_loophole(1.0 - 1e-10, 1.0, 1.0)
        self.assertAlmostEqual(ns_nearD["phi"], ns_nearD["target"], places=15)
        self.assertAlmostEqual(ns_nearD["phi"], 2e-10, places=15)


if __name__ == "__main__":
    unittest.main()
