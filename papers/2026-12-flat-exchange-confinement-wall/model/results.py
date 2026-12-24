"""Generate results.json and fixtures.json from engine.py with explicit epistemic provenance tags."""
from __future__ import annotations

import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine as e  # noqa: E402


def _fmt_frac(v: F) -> str:
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def _serialize_web(name: str, w: dict) -> dict:
    return {
        "name": name,
        "M": _fmt_frac(w["M"]),
        "t": _fmt_frac(w["t"]),
        "R": _fmt_frac(w["R"]),
        "L": _fmt_frac(w["L"]),
        "C": _fmt_frac(w["C"]),
        "A": _fmt_frac(w["A"]),
        "N": _fmt_frac(w["N"]),
        "B": _fmt_frac(w["B"]),
        "Mt": _fmt_frac(w["Mt"]),
        "two_RM": _fmt_frac(w["two_RM"]),
        "max_vertex_radius_sq": _fmt_frac(w["max_vertex_radius_sq"]),
        "all_vertices_within_R": w["all_vertices_within_R"],
        "conserved": w["conserved"],
        "cuts_valid": w["cuts_valid"],
        "all_causal": w["all_causal"],
        "rays_valid": w["rays_valid"],
        "ordinary": w["ordinary"],
        "bundle_compatible": w["bundle_compatible"],
        "interior_residuals": w["interior_residuals"],
    }


def build_results() -> dict:
    # 1. Web witnesses
    web_witnesses = [
        _serialize_web("crossing_rays", e.witness_crossing_rays()),
        _serialize_web("bare_diamond_7_3", e.witness_diamond(F(7, 3), [])),
        _serialize_web("zero_momentum_relay_7_3", e.witness_diamond(F(7, 3), [0])),
        _serialize_web("counterflow_diamond_1", e.witness_diamond(F(1), [-1])),
        _serialize_web("counterflow_diamond_7_3", e.witness_diamond(F(7, 3), [-1])),
        _serialize_web("finite_radius_ordinary_cap", e.witness_finite_radius_ordinary_cap(F(1), F(6))),
        _serialize_web("finite_radius_cone_cap", e.witness_finite_radius_cone_cap(F(1), 2)),
    ]

    growing_energy = []
    for n in (1, 2, 4, 8):
        g = e.witness_growing_energy(n, F(1), F(1))
        growing_energy.append({
            "n_pairs": n,
            "M": _fmt_frac(g["M"]),
            "t": _fmt_frac(g["t"]),
            "L": _fmt_frac(g["L"]),
            "A": _fmt_frac(g["A"]),
            "avg_light_energy": _fmt_frac(g["avg_light_energy"]),
            "light_fraction": float(g["light_fraction"]),
        })

    # 2. Stress-ratio bound table
    kappa_table = []
    for k in (0.0, 0.25, 0.5, 1.0, 2.0, 3.0):
        kappa_table.append({
            "kappa": k,
            "bound_R_over_t_0": e.kappa_light_fraction_bound(k, 0.0),
            "bound_R_over_t_01": e.kappa_light_fraction_bound(k, 0.1),
        })

    # 3. Cross-cut contact probability witnesses & passive pair comparison
    z = complex(3 / 5, 4 / 5)
    cut_balanced = e.holding_cut_analysis(
        [(1 + 0j, 0j), (0j, 1 + 0j), (3 / 5 + 0j, 4 * z / 5), (-4 * z.conjugate() / 5, 3 / 5 + 0j)],
        [0, 1],
    )
    cut_momentum = e.holding_cut_analysis(
        [
            (math.sqrt(8 / 5) + 0j, 0j),
            (0j, math.sqrt(2 / 5) + 0j),
            (math.sqrt(2 / 5) + 0j, 0j),
            (0j, math.sqrt(8 / 5) + 0j),
        ],
        [0, 1],
    )
    cut_asymmetric = e.holding_cut_analysis(
        [
            (math.sqrt(0.5) + 0j, 0j),
            (0j, math.sqrt(0.5) + 0j),
            (math.sqrt(1.5) + 0j, 0j),
            (0j, math.sqrt(1.5) + 0j),
        ],
        [0, 1],
    )
    p1 = e.passive_two_account_distribution([(2 + 0j, -1 + 0j), (2 + 0j, 1 + 0j)], horizon=3)
    p2 = e.passive_two_account_distribution([(4 + 0j, -2 + 0j), (4 + 0j, 2 + 0j)], horizon=3)
    assert p1["history_table"] == p2["history_table"]
    c1 = e.passive_correlated_bit_counterexample([(2 + 0j, -1 + 0j), (2 + 0j, 1 + 0j)])
    c2 = e.passive_correlated_bit_counterexample([(4 + 0j, -2 + 0j), (4 + 0j, 2 + 0j)])
    assert c1["history_table"] != c2["history_table"]
    passive_pair = {
        "m1_sq": p1["m_sq"],
        "a1": p1["first_dark_zero"],
        "m2_sq": p2["m_sq"],
        "a2": p2["first_dark_zero"],
        "horizon": p1["horizon"],
        "n_joint_histories": p1["n_histories"],
        "identical_horizon3_joint_tables": p1["history_table"] == p2["history_table"],
        "correlated_bit_counterexample_distinguishes": c1["history_table"] != c2["history_table"],
    }

    # 4. Optical aliasing & fractional timing spikes
    q_ref = 16.0
    a_ref = e.first_dark_zero(q_ref)
    eps_add = 1e-4
    additive_test = {
        "q": q_ref,
        "a": a_ref,
        "eps": eps_add,
        "arm_floor": e.two_arm_intensity(q_ref, a_ref, 1.0 + eps_add, 0.0),
        "phase_only": e.two_arm_intensity(q_ref, a_ref, 1.0, eps_add),
        "timing_only": e.two_arm_intensity(q_ref, a_ref + eps_add, 1.0, 0.0),
        "combined_n1": e.two_arm_intensity(q_ref, a_ref + eps_add, 1.0 + eps_add, eps_add),
        "combined_n3": e.two_arm_intensity(q_ref, 7.0 * a_ref + eps_add, 1.0 + eps_add, eps_add),
        "retimed_cancel": e.two_arm_intensity(q_ref, a_ref - eps_add / (2.0 * q_ref), 1.0, eps_add),
        "fixed_uniform_eps": e.fixed_orbit_margin_eps(q_ref, a_ref),
    }

    dark_trains = e.dark_train_comparison(m=1.0, n_turns=8)

    # 5. Exact rational yo-yo cells for m = 5/3 and physical half-widths 1, 3, 7
    yoyo_cells = []
    for k in (1, 3, 7):
        f_val = F(5, 3) / (2 * F(k))
        c = e.yoyo_exact_cell(F(5, 3), f_val)
        yoyo_cells.append({
            "R_phys": str(k),
            "m": _fmt_frac(c["m"]),
            "D": _fmt_frac(c["D"]),
            "f": _fmt_frac(c["f"]),
            "int_strip_energy": _fmt_frac(c["int_strip_energy"]),
            "int_force_moment": _fmt_frac(c["int_force_moment"]),
            "budget_Tm2": _fmt_frac(c["budget_Tm2"]),
        })

    # 6. Reversible multiplicative drift
    drift = e.reversible_drift_exact(4096, 4096)

    # 7. Smooth onset rational illustration, exact continuous Hermitian maximum, and surviving loopholes
    smooth_onset = [e.smooth_onset_rational(n) for n in (4, 16, 64, 256, 4096)]
    hermitian_samples = [e.finite_hermitian_two_level_demo(k / 20.0, 1.0, 1.0) for k in range(21)]
    sampled_max = max(pt["abs_diff"] for pt in hermitian_samples)
    cont_max = e.finite_hermitian_continuous_max_gap(1.0)
    discrete_loophole = e.discrete_cyclic_shift_loophole(8)
    nonsmooth_loophole = [e.nonsmooth_unitary_loophole(k / 8.0, 1.0, 1.0) for k in range(9)]

    return {
        "[Calculated]": {
            "web_witnesses": web_witnesses,
            "growing_energy": growing_energy,
            "kappa_table": kappa_table,
            "contact_cuts": {
                "balanced_spectator": cut_balanced,
                "momentum_split": cut_momentum,
                "asymmetric_energy": cut_asymmetric,
                "passive_pair": passive_pair,
            },
            "optical_additive": additive_test,
            "dark_trains": dark_trains,
            "yoyo_cells": yoyo_cells,
            "reversible_drift": drift,
            "smooth_onset": smooth_onset,
            "hermitian_demo": {
                "x_star": cont_max["x_star"],
                "max_abs_diff_continuous": cont_max["max_abs_diff_continuous"],
                "max_abs_diff_grid20": sampled_max,
                "samples": hermitian_samples,
            },
            "discrete_shift_loophole": discrete_loophole,
            "nonsmooth_unitary_loophole": nonsmooth_loophole,
        },
        "[Model input / derived bound]": [
            "Two-signal center-frame calibrated mass identity M^2 = Delta(2W + Delta)/4 on imported domain W >= 0, Delta >= 0 and bare two-contact standing response R(q, r) = (1 + cos(2 q r))/8 imported from From Meaning to Matter (Washburn 2026, doi:10.5281/zenodo.25582092).",
            "Local four-momentum conservation and causal cone geometry in flat Minkowski spacetime from Exchange Physics from Reversible Pairs to Causal Histories (Washburn 2026, doi:10.5281/zenodo.25574765).",
            "Holding Gram-matrix energy-momentum identification G = H^dagger H = E I_2 + p . sigma (M^2 = det G) and determinant-weighted next-contact selection probability P({i, j}) = |det(H_i, H_j)|^2 / M^2 imported for Theorem 4.",
            "Mass-blind joint conditional event-bit transition kernel K(e, b | h) (symmetric directional marginal 1/2 each way; simulated over all 4^3 = 64 joint event-bit histories with deterministic writing-table updates) imported for Theorem 5.",
            "Stationary diamond integrated stress split (strip energy mD/2, strip pressure -mD/2, ray energy mD/2, ray pressure +mD/2) used as the input target for conditional tile rigidity (Theorem 7).",
        ],
        "[Assumed]": [
            "Part I bounds assume a finite four-flow web in a single flat inertial frame with simultaneous future-causal constant-time cuts (-b_v in C_+ at t=0, b_v in C_+ at t) inside radius R, complete accounting of all recoil carriers in M, and no omitted external wall impulses; interior event positions are unconstrained by the cut definition and checked separately for each witness.",
            "Theorem 4(2) assumes convex branchwise probability mixing with nonnegative weights |psi_a|^2; Theorem 4(3) holds in a general frame for Eq. (13) and additionally assumes the center frame p1 + p2 = 0 for the reduced formula and lower bound Eq. (14).",
            "The perturbed two-arm intensity I(q, r, b, h) extends the bare equal-arm response R(q, r) as an explicit optical diagnostic; no dynamical return map follows from readout probabilities alone.",
            "Theorem 7 assumes a finite connected positive-area constant-state tiling of a prescribed diamond of area D^2/2, zero transverse stresses, pointwise axial null energy inequalities e + p >= 2|j|, exact integrated strip energy and pressure budgets, and source-free interface flux matching.",
            "Theorem 8 separately assumes a constant positive traction f > 0, center-cut energy and impulse balances, symmetric launch E(0) = P(0) = m/2, and the null-tip condition E = |P| (or prescribed diamond geometry with reversed return P(D) = -E(D)); Definition 4 and Theorem 10 assume repeated fixed-mass launch initialization on every excursion.",
            "Theorem 9(2) assumes an additive on-shell reduced action A(m, D) = m D without junction terms or retained pinch state.",
            "Theorem 11 applies to any finite closed row-unitary holding funded externally (internal redistribution within an enlarged holding remains open); Theorem 12 applies to finite-dimensional time-independent Hermitian generators with fixed globally real-analytic nonnegative readouts; Theorem 13(1) applies to right-differentiable initially empty amplitudes in any real inner-product or Hilbert space (and finite weighted sums thereof). Fixed continuous non-analytic readouts, infinite-mode non-differentiable step packets, discrete-tick cyclic shifts, moving observation regions, flat continuum fields, and dynamical spacetime curvature escape those premises.",
        ],
    }


def build_fixtures(res: dict) -> dict:
    """Numeric dataset exported for interactive plots and figures, preserving full epistemic provenance."""
    calc = res["[Calculated]"]
    kappa_curve_r0 = [
        {"kappa": round(0.05 * i, 3), "L_over_Mt": round(e.kappa_light_fraction_bound(0.05 * i, 0.0), 6)}
        for i in range(61)
    ]
    kappa_curve_r01 = [
        {"kappa": round(0.05 * i, 3), "L_over_Mt": round(e.kappa_light_fraction_bound(0.05 * i, 0.1), 6)}
        for i in range(61)
    ]
    m_demo = 1.0
    f0 = 1.0 / math.pi
    D0 = math.pi
    yoyo_curve = [e.yoyo_profile_point(m_demo, f0, D0 * k / 40.0) for k in range(41)]
    dark_6 = calc["dark_trains"][:6]
    optical_curve = [
        {"r_over_a": round(0.05 * i, 3), "I": round(e.two_arm_intensity(1.0, (0.05 * i) * (math.pi / 2.0)), 6)}
        for i in range(161)
    ]
    return {
        "schema_version": 3,
        "slug": "flat-exchange-confinement-wall",
        "title": "Why Ordinary Flat Exchange Webs Cannot Confine Light",
        "[Calculated]": {
            "web_witnesses": calc["web_witnesses"],
            "growing_energy": calc["growing_energy"],
            "kappa_table": calc["kappa_table"],
            "kappa_curve_r0": kappa_curve_r0,
            "kappa_curve_r01": kappa_curve_r01,
            "contact_cuts": calc["contact_cuts"],
            "optical_additive": calc["optical_additive"],
            "optical_curve": optical_curve,
            "dark_trains": calc["dark_trains"],
            "dark_6": dark_6,
            "yoyo_cells": calc["yoyo_cells"],
            "yoyo_curve": yoyo_curve,
            "reversible_drift": calc["reversible_drift"],
            "smooth_onset": calc["smooth_onset"],
            "hermitian_demo": calc["hermitian_demo"],
            "discrete_shift_loophole": calc["discrete_shift_loophole"],
            "nonsmooth_unitary_loophole": calc["nonsmooth_unitary_loophole"],
        },
        "[Model input / derived bound]": res["[Model input / derived bound]"],
        "[Assumed]": res["[Assumed]"],
    }


def main() -> None:
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    res = build_results()
    fix = build_fixtures(res)
    (out_dir / "results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    (out_dir / "fixtures.json").write_text(json.dumps(fix, indent=2) + "\n", encoding="utf-8")
    print(f"[Calculated] Wrote {out_dir / 'results.json'} and {out_dir / 'fixtures.json'}")


if __name__ == "__main__":
    main()
