"""Generate deterministic results.json and fixtures.json from model/engine.py.

Usage:
    python3 model/results.py [out_dir]
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import engine  # noqa: E402


def build_all() -> tuple[dict, dict]:
    q_ex = 1.0 / 512.0
    Q_ex = 4.0 * q_ex  # 1/128
    T_ex = 4.0 * math.pi
    eps_ex = 1.0
    d_turn = math.pi / 2.0

    # 1. Autonomous Fourier clock sweep (exact continuous max MSE = 2/n) + direct coupled expm check
    clock_sweep = []
    for n in (4, 8, 16, 32, 64, 128):
        e_hand = engine.clock_launch_energy_per_hand(n, T_ex)
        exact_max = engine.clock_exact_max_mse(n)
        # Verify closed-form MSE identity against direct Fourier sum at t = T / n (where sin^2(n*pi*t/(2T)) = 1)
        t_peak = T_ex / float(n)
        mom_peak = engine.clock_pointer_moments(n, T_ex, t_peak)
        clock_sweep.append({
            "n": n,
            "launch_energy_per_hand": e_hand,
            "launch_energy_4_hands": 4.0 * e_hand,
            "exact_max_mse": exact_max,
            "verified_peak_mse": mom_peak["mse"],
            "bound_4_over_n": 4.0 / n,
            "mse_within_bound": exact_max <= 4.0 / n + 1e-12,
        })

    coupled_clock_expm = engine.coupled_autonomous_clock_convergence(T=T_ex, p_val=0.5, dial_sizes=(12, 24, 48))
    probe_sign_check = engine.finite_page_probe_check(L_prog=64, x_pos=0.5, q_probe=math.pi)
    rk4_phase_check = engine.resonant_dynamical_phase_rk4_check()

    rotor_max_err = 0.0
    rotor_samples = []
    for i in range(41):
        t = T_ex * i / 40.0
        x = math.cos(math.pi * t / T_ex)
        v_alg = engine.clock_rotor_velocity(x)
        v_ideal = engine.ideal_returning_pulse(t, r=2.0 * math.pi)
        rotor_max_err = max(rotor_max_err, abs(v_alg - v_ideal))
        rotor_samples.append({"t_over_pi": t / math.pi, "x": x, "v_y": v_alg})

    # 2. Radiation bounds, phase-corrected C_c^inf normal-line calibration & commutator
    rad_bounds = engine.radiation_resource_bounds(Q_ex, T_ex, eps_ex)
    normal_line = engine.normal_line_bounds(q=q_ex, T=T_ex, G_hi=2.0)
    G_star = normal_line["calibrated_G_star_for_cont_lower"]
    s_probe = 2.0 * math.pi + 0.25 * math.pi
    t_probe = 2.0 * math.pi + 0.75 * math.pi
    comm_center = engine.shared_mode_commutator_im(G_star, s_probe, t_probe, 0.0, 0.0, q=q_ex)
    comm_edge = engine.shared_mode_commutator_im(G_star, s_probe, t_probe, 0.5, -0.5, q=q_ex)
    comm_G1_center = engine.shared_mode_commutator_im(1.0, s_probe, t_probe, 0.0, 0.0, q=q_ex)
    comm_G1_edge = engine.shared_mode_commutator_im(1.0, s_probe, t_probe, 0.5, -0.5, q=q_ex)

    # 3. Massive transition current & spectral lower bound / positive-observable upper budget
    v_test = (0.0, 0.5, 0.0)
    p_test = (0.2, -0.3, 0.1)
    q_test = (-0.1, 0.4, -0.2)
    mass_convergence = [engine.massive_offset_limit_check(m, v_test, p_test, q_test) for m in (10.0, 100.0, 1000.0, 10000.0)]
    energy_budget_n32 = engine.energy_budget_bill(K=0.01, m=12.0, n=32, Q=Q_ex, eps=eps_ex)
    energy_budget_n64 = engine.energy_budget_bill(K=0.01, m=12.0, n=64, Q=Q_ex, eps=eps_ex)

    # 4. Five-turn source, 64-cell relative-coordinate carrier, Lorentz reversal & all-trials Bell
    source_check = engine.verify_five_turn_bell_source()
    launch_check = engine.carrier_launch_and_marginal_check(n=64, d=d_turn)
    boosts = {
        "minus_3_5": engine.bell_voyage_boost_schedule(-0.6, cells=16, d=d_turn),
        "lab_0": engine.bell_voyage_boost_schedule(0.0, cells=16, d=d_turn),
        "plus_3_5": engine.bell_voyage_boost_schedule(0.6, cells=16, d=d_turn),
    }

    V_lower_15_16 = 15.0 / 16.0
    V_uncal_91_100 = 91.0 / 100.0
    V_cont_lower = normal_line["continuum_visibility_lower"]
    V_g2_upper = normal_line["normal_line_G2_upper_bound"]
    bell_scores = {
        "calibrated_cont_lower": engine.bell_chsh_noisy_all_trials(0.4, V_cont_lower, 0.90, 0.01),
        "uncalibrated_G2_upper": engine.bell_chsh_noisy_all_trials(0.4, V_g2_upper, 0.90, 0.01),
        "worst_packet_15_16": engine.bell_chsh_noisy_all_trials(0.4, V_lower_15_16, 0.90, 0.01),
        "uncalibrated_floor_91_100": engine.bell_chsh_noisy_all_trials(0.4, V_uncal_91_100, 0.90, 0.01),
        "retained_copy_V0": engine.bell_chsh_noisy_all_trials(0.4, 0.0, 0.90, 0.01),
        "ideal_noiseless_V1": engine.bell_chsh_noisy_all_trials(0.4, 1.0, 1.0, 0.0),
    }
    joint_table = engine.bell_joint_table(0.4, V_cont_lower, 0.90, 0.01)
    chsh_from_table = 0.0
    for row in joint_table:
        sign_xy = 1.0 if row["x"] == row["y"] else -1.0
        coeff_st = -1.0 if (row["s"] == 1 and row["t"] == 1) else 1.0
        chsh_from_table += 4.0 * coeff_st * sign_xy * row["prob"]
    table_prob_sum = sum(r["prob"] for r in joint_table)

    # Half-tick relative-coordinate carrier leakage
    leak_half_64 = [engine.carrier_dirichlet_prob(64, cell, 0.5, direction=1) for cell in range(64)]
    leak_tick_64 = [engine.carrier_dirichlet_prob(64, cell, 1.0, direction=1) for cell in range(64)]
    half_tick_min_64 = min(leak_half_64)
    half_tick_max_64 = max(leak_half_64)
    half_tick_floor_64 = 1.0 / (64.0 * 64.0)
    half_tick_sweep = []
    for n in (8, 16, 32, 64, 128):
        probs = [engine.carrier_dirichlet_prob(n, c, 0.5, direction=1) for c in range(n)]
        half_tick_sweep.append({
            "n": n,
            "floor_1_over_n2": 1.0 / (n * n),
            "min_prob_at_half_tick": min(probs),
            "max_prob_at_half_tick": max(probs),
            "antipodal_prob": probs[n // 2],
        })

    # 5. Optical ring single-mode 64/81, unit-calibrated polynomial checks, Chebyshev quotients & log floor
    single_mode = engine.ring_single_mode_64_81(survival=0.80, hit=0.90, dark=0.01)
    ring_poly_checks = {
        "odd_only_j1": engine.ring_unit_calibrated_polynomial_check((0j, 1.0 + 0j), phi=0.3, T=0.25),
        "mixed_j012": engine.ring_unit_calibrated_polynomial_check(
            (math.sqrt(0.5) + 0j, math.sqrt(0.3) * 1j, math.sqrt(0.2) + 0j), phi=-0.4, T=0.25
        ),
        "odd_mixed_j13": engine.ring_unit_calibrated_polynomial_check(
            (0j, math.sqrt(0.6) + 0j, 0j, math.sqrt(0.4) + 0j), phi=1.1, T=0.25
        ),
    }
    cheb_31 = engine.ring_chebyshev_quotients(n=30, S=1.0 / 3.0, G=4000.0, C=30.0)
    ring_floor_ref = engine.ring_discrepancy_floor(T=0.25, E=2.0, eta=0.9)
    ring_passband_ref = engine.ring_passband_floor(T=0.25, E=2.0)
    ring_energy_tradeoff = []
    for E_val in (1.0, 2.0, 4.0, 8.0, 16.0):
        fl = engine.ring_discrepancy_floor(T=0.25, E=E_val, eta=0.9)
        pb = engine.ring_passband_floor(T=0.25, E=E_val)
        ring_energy_tradeoff.append({
            "E": E_val,
            "log10_prob_floor": fl["log10_prob_floor"],
            "suppressed_below_exp_minus_700": fl["suppressed_below_exp_minus_700"],
            "passband_floor_F": pb,
        })

    # 6. Analyticity, early-information hiding & exponential-tail finite-difference bound
    horizon_ref = engine.horizon_single_input_floor(W=2.0, eta=0.8, c=0.5, t=2.0, d=0.4)
    early_hiding = engine.smooth_bump_early_hiding(R=0.5, t_arrive=2.0, early_end=1.0, freq_cutoffs=(6, 12, 24, 48))
    bw_bound_ref = engine.bandwidth_finite_difference_bound(eta=0.5, R_tail=2.0)
    bw_bound_tight = engine.bandwidth_finite_difference_bound(eta=0.8, R_tail=1.5)

    results = {
        "[Calculated]": {
            "clock_sweep": clock_sweep,
            "coupled_clock_expm": coupled_clock_expm,
            "probe_sign_check": probe_sign_check,
            "rk4_phase_check": rk4_phase_check,
            "rotor_max_error": rotor_max_err,
            "radiation_bounds": rad_bounds,
            "normal_line": normal_line,
            "commutator_G_star_center": comm_center,
            "commutator_G_star_edge": comm_edge,
            "commutator_G1_center": comm_G1_center,
            "commutator_G1_edge": comm_G1_edge,
            "mass_convergence": mass_convergence,
            "energy_budget_n32": energy_budget_n32,
            "energy_budget_n64": energy_budget_n64,
            "source_check": source_check,
            "launch_check": launch_check,
            "boosts": boosts,
            "bell_scores": bell_scores,
            "bell_joint_table_16": joint_table,
            "table_prob_sum": table_prob_sum,
            "chsh_from_table": chsh_from_table,
            "half_tick_min_64": half_tick_min_64,
            "half_tick_max_64": half_tick_max_64,
            "half_tick_floor_64": half_tick_floor_64,
            "tick1_arrival_prob_64": leak_tick_64[1],
            "tick1_offsite_max_64": max(leak_tick_64[0], *leak_tick_64[2:]),
            "half_tick_sweep": half_tick_sweep,
            "single_mode_64_81": single_mode,
            "ring_polynomial_checks": ring_poly_checks,
            "chebyshev_31_quotients": cheb_31,
            "ring_floor_ref": ring_floor_ref,
            "ring_passband_ref": ring_passband_ref,
            "ring_energy_tradeoff": ring_energy_tradeoff,
            "horizon_ref": horizon_ref,
            "early_hiding": early_hiding,
            "bandwidth_bound_ref": bw_bound_ref,
            "bandwidth_bound_tight": bw_bound_tight,
        },
        "[Model input / derived bound]": [
            "Model units set c = hbar = 1; four-charge guarded preparation uses charge magnitude q = 1/512 (Q = 1/128), duration T = 4*pi, and physical smoothing length eps = 1.",
            "Continuum target visibility lower endpoint V >= exp(-8*pi*q^2) is taken as an input target bound for the separate single-line normal-mode calibration theorem (0 <= G <= 2, single-line form constant C_line = 4 Q^2 G).",
            "Bell station noise model uses independent click probability eta = 9/10, bit-flip rate delta = 1/100, Bob analyzer ratio t_B = 2/5, and maps missed clicks to +1.",
            "Returning carrier channels use n = 64 ring cells on the zero-total-momentum relative-coordinate sector, turn duration d = pi/2, 16-cell outbound/return flights, 4-turn station windows [16d, 20d], and boosts v = +/- 3/5.",
            "Single-mode optical-ring noisy gap uses externally chosen reporting parameters (survival 0.80, hit 0.90, dark 0.01); optical-ring Chebyshev meeting bounds 4(GC)^2 R_n and single-pair bound 4(pi/2)^2 R_n are evaluated conditionally as derived device-level bounds from prior optical-ring theory.",
        ],
        "[Scope boundary]": [
            "The guarded multi-ray autonomous massive generator (Theorems 1-4) and the single-line band-repaired calibration model (Proposition 5, Theorem 6) are separate constructions; no single monolithic theorem combines exact single-line calibration with finite-n, finite-m, finite-page autonomous dynamics.",
            "Theorem 2(c) approximates the finite-box central-character state Psi_box and selected observables on l^2(S), distinct from norm convergence of an arbitrary smooth offset packet in L^2.",
            "Theorem 9(b) is an abstract extremal polynomial bound at |P(1)|=1 outside the exact-attainment regime of the purely off-diagonal rectangular pulse model.",
            "Theorem 7 establishes boost-reversed kinematic station ordering and order-independent scheduled circuit statistics on relative-coordinate sectors, not a full Lorentz transformation law on the carrier-reference Hilbert space.",
        ],
        "[Assumed]": [
            "Macro-stage handoffs (5-turn Z_2 source preparation, auxiliary relay copy/reset, central charged evolution, carrier launch, station turns, return, and hub XOR relays) are externally scheduled; only the continuous charged trajectory stage runs autonomously under one fixed generator.",
            "Station operations act on the relative-coordinate carrier-reference sector rather than standalone reference-free local reception on H_C alone (where the equal-amplitude launched marginal is maximally mixed I_C/n).",
            "Identifying reversed sequential optical-ring pulse orderings with boosted observer charts, fresh product setting registers, independent wing noise channels, and positive spatial smoothing cutoff eps > 0 remain unproved physical premises.",
        ],
    }

    fixtures = {
        "schema_version": 2,
        "slug": "autonomous-clocks-and-relativistic-bell",
        "constants": {
            "q": q_ex,
            "Q": Q_ex,
            "T": T_ex,
            "eps": eps_ex,
            "d_turn": d_turn,
            "ring_cells": 64,
            "flight_cells": 16,
            "t_bob": 0.4,
            "eta": 0.90,
            "delta": 0.01,
            "em_budget_const": 5.0 / (16384.0 * math.pi),
        },
        "clock_sweep": clock_sweep,
        "coupled_clock_expm": coupled_clock_expm,
        "rotor_samples": rotor_samples,
        "radiation_bounds": rad_bounds,
        "normal_line": normal_line,
        "commutator": {
            "s_over_pi": s_probe / math.pi,
            "t_over_pi": t_probe / math.pi,
            "G_star": G_star,
            "im_center_G_star": comm_center,
            "im_edge_G_star": comm_edge,
            "im_center_G1": comm_G1_center,
            "im_edge_G1": comm_G1_edge,
        },
        "energy_budget": {
            "n32": energy_budget_n32,
            "n64": energy_budget_n64,
        },
        "bell": {
            "source": source_check,
            "launch": launch_check,
            "boosts": boosts,
            "scores": bell_scores,
            "chsh_from_table": chsh_from_table,
            "table_prob_sum": table_prob_sum,
        },
        "carrier_leakage": {
            "half_tick_sweep": half_tick_sweep,
            "n64_half_tick_probs": leak_half_64,
            "n64_tick1_probs": leak_tick_64,
        },
        "ring": {
            "single_mode": single_mode,
            "chebyshev_31": cheb_31,
            "floor_ref": ring_floor_ref,
            "passband_ref": ring_passband_ref,
            "tradeoff": ring_energy_tradeoff,
        },
        "tails": {
            "horizon_ref": horizon_ref,
            "early_hiding": early_hiding,
            "bandwidth_bound_ref": bw_bound_ref,
            "bandwidth_bound_tight": bw_bound_tight,
        },
    }
    return results, fixtures


def main() -> None:
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE
    out_dir.mkdir(parents=True, exist_ok=True)
    results, fixtures = build_all()
    (out_dir / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    (out_dir / "fixtures.json").write_text(json.dumps(fixtures, indent=2) + "\n", encoding="utf-8")
    print(f"[Calculated] Wrote {out_dir / 'results.json'} and {out_dir / 'fixtures.json'}")


if __name__ == "__main__":
    main()
