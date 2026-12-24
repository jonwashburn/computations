#!/usr/bin/env python3
"""
Hermetic from-scratch reproduction script for:
"Thermodynamics and the Arrow of Time Alongside Zero-Erasure Causal Histories"
by Jonathan Washburn (2026).

Usage:
    python reproduce.py --from-scratch /path/to/new-empty-dir [--paper /path/to/main.tex]
    python reproduce.py --generate-canonical [--paper-fig-dir /path/to/paper/figures]
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
from typing import Dict, List, Tuple

# Refuse optimized execution so all runtime assertions remain active.
if (not __debug__) or os.environ.get("PYTHONOPTIMIZE", "").strip() not in ("", "0"):
    raise SystemExit(
        "ERROR: Optimized Python execution (-O / PYTHONOPTIMIZE) is forbidden. "
        "Re-run without -O and with PYTHONOPTIMIZE unset so all assertions execute."
    )

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
os.environ.setdefault("PYTHONHASHSEED", "0")
os.environ.setdefault("MPLBACKEND", "Agg")


SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from model.engine import (  # noqa: E402
    ExchangeEvent,
    activity_count,
    binary_coldness_minus,
    binary_coldness_plus,
    binary_equilibrium_mean_entropy,
    binary_exact_peak,
    binary_heat_flow_ratio,
    binary_joint_microstates,
    binary_scaling_summary,
    build_all_fixtures,
    einstein_asymmetric_nonconcentration,
    einstein_coldness_minus,
    einstein_coldness_plus,
    einstein_exact_peak,
    einstein_fixed_n_nonconcentration,
    einstein_heat_flow_ratio,
    einstein_joint_microstates,
    exact_swap_chain_distribution,
    flux_from_ends,
    general_binary_swap_chain,
    internal_and_crossing_counts,
    landau_g,
    map_history,
    run_exhaustive_equilibrium_check,
    run_random_swap_ensemble,
    run_trajectory_experiment,
    verify_binary_inversion_boundaries,
    verify_count_quotients_grid,
    verify_drift_counterexamples,
    verify_einstein_symmetric_variance,
    verify_fixed_bijection_tv_floors,
    verify_unequal_chains_and_pos_temp,
)


DEEP_TEAL = "#00647C"
BERRY = "#94184D"
SLATE = "#2B3A42"
AMBER = "#B86B14"
FOREST = "#2A7B4F"
MUTED = "#6E7B85"


def _configure_matplotlib() -> None:
    plt.rcParams.update(
        {
            "font.family": "serif",
            "mathtext.fontset": "stix",
            "font.size": 9.5,
            "axes.titlesize": 10.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 9.5,
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "legend.fontsize": 7.9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#444444",
            "axes.linewidth": 0.75,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.facecolor": "white",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def build_table1_rows() -> List[Dict[str, object]]:
    """[Calculated] Net flux vs. subsystem event-end activity across six diagnostic histories."""
    base_mix = [
        ExchangeEvent(0, 1, "i1"),
        ExchangeEvent(1, 0, "i2"),
        ExchangeEvent(0, 2, "x1"),
        ExchangeEvent(3, 1, "x2"),
        ExchangeEvent(1, 2, "x3"),
        ExchangeEvent(2, 3, "o1"),
    ]
    cases: List[Tuple[str, str, List[int], List[ExchangeEvent]]] = [
        ("Empty history", "{0, 1}", [0, 1], []),
        (
            "Balanced round-trip (k = 1)",
            "{0}",
            [0],
            [ExchangeEvent(0, 1, "a1"), ExchangeEvent(1, 0, "a2")],
        ),
        (
            "Balanced round-trip (k = 5)",
            "{0}",
            [0],
            [
                ExchangeEvent(0, 1, f"f{k}") if i == 0 else ExchangeEvent(1, 0, f"b{k}")
                for k in range(5)
                for i in range(2)
            ],
        ),
        (
            "Closed pair (6 swaps)",
            "{0, 1}",
            [0, 1],
            [
                ExchangeEvent(0, 1, f"p{k}") if k % 2 == 0 else ExchangeEvent(1, 0, f"p{k}")
                for k in range(6)
            ],
        ),
        ("Internal + boundary mix", "{0, 1}", [0, 1], base_mix),
        (
            "Coarse-grained merge",
            "{0'}",
            [0],
            map_history(lambda a: 0 if a in (0, 1) else 1, base_mix),
        ),
    ]
    rows: List[Dict[str, object]] = []
    for name, sub_label, sub, hist in cases:
        ib, xb = internal_and_crossing_counts(sub, hist)
        ob = activity_count(sub, hist)
        phi = flux_from_ends(sub, hist)
        assert ob == 2 * ib + xb
        assert abs(phi) <= xb
        rows.append(
            {
                "case": name,
                "subsystem": sub_label,
                "events_L": len(hist),
                "I_B": ib,
                "X_B": xb,
                "O_B": ob,
                "Phi_B": phi,
                "provenance": "[Calculated]",
            }
        )
    return rows


def build_table2_binary_rows() -> List[Dict[str, object]]:
    """[Calculated] Discrete coldness and multiplicity ratio for Model I (NA=NB=50, U=50)."""
    n_a, n_b, total_u = 50, 50, 50
    sample_ea = [50, 45, 40, 35, 30, 26, 25, 20, 10]
    rows: List[Dict[str, object]] = []
    for ea in sample_ea:
        eb = total_u - ea
        omega = binary_joint_microstates(n_a, n_b, ea, eb)
        s_joint = math.log(omega)
        ratio = binary_heat_flow_ratio(n_a, n_b, ea, eb)
        beta_m_a = binary_coldness_minus(n_a, ea)
        beta_p_b = binary_coldness_plus(n_b, eb)
        delta_s = math.log(ratio.numerator) - math.log(ratio.denominator)
        assert abs(delta_s - (beta_p_b - beta_m_a)) < 1e-12
        rows.append(
            {
                "EA": ea,
                "EB": eb,
                "S_joint": s_joint,
                "beta_minus_A": beta_m_a,
                "beta_plus_B": beta_p_b,
                "ratio_exact": f"{ratio.numerator}/{ratio.denominator}",
                "ratio_float": float(ratio),
                "delta_S_A_to_B": delta_s,
                "favors_A_to_B": bool(ratio > 1),
                "provenance": "[Calculated]",
            }
        )
    return rows


def build_table2_einstein_rows() -> List[Dict[str, object]]:
    """[Calculated] Discrete coldness and mode shift for Model II (NA=20, NB=40, U=60)."""
    n_a, n_b, total_u = 20, 40, 60
    sample_ea = [50, 40, 30, 21, 20, 19, 15, 10]
    rows: List[Dict[str, object]] = []
    for ea in sample_ea:
        eb = total_u - ea
        omega = einstein_joint_microstates(n_a, n_b, ea, eb)
        s_joint = math.log(omega)
        ratio = einstein_heat_flow_ratio(n_a, n_b, ea, eb)
        beta_m_a = einstein_coldness_minus(n_a, ea)
        beta_p_b = einstein_coldness_plus(n_b, eb)
        delta_s = math.log(ratio.numerator) - math.log(ratio.denominator)
        assert abs(delta_s - (beta_p_b - beta_m_a)) < 1e-12
        rows.append(
            {
                "EA": ea,
                "EB": eb,
                "S_joint": s_joint,
                "beta_minus_A": beta_m_a,
                "beta_plus_B": beta_p_b,
                "ratio_exact": f"{ratio.numerator}/{ratio.denominator}",
                "ratio_float": float(ratio),
                "delta_S_A_to_B": delta_s,
                "favors_A_to_B": bool(ratio > 1),
                "provenance": "[Calculated]",
            }
        )
    return rows


def build_table3_scaling_rows() -> List[Dict[str, object]]:
    """[Calculated] Exact exponential suppression scaling for N in {4, 10, 20, 50, 100, 200}."""
    rows: List[Dict[str, object]] = []
    for n_val in [4, 10, 20, 50, 100, 200]:
        sc = binary_scaling_summary(n_val, delta=0.2)
        sc["provenance"] = "[Calculated]"
        rows.append(sc)
    return rows


def generate_fig2(fig_dir: Path) -> None:
    """Generate Figure 2: Exact combinatorial entropy & discrete coldness curves."""
    _configure_matplotlib()
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.05), dpi=300)

    ax = axes[0]
    n_a, n_b, total_u = 50, 50, 50
    ea_vals = list(range(0, total_u + 1))
    s_vals = [math.log(binary_joint_microstates(n_a, n_b, ea, total_u - ea)) for ea in ea_vals]
    s_peak = max(s_vals)
    ax.plot(ea_vals, s_vals, color=DEEP_TEAL, linewidth=2.0, label=r"$S_{\mathrm{joint}}(E_A) = \ln[\binom{50}{E_A}\binom{50}{50-E_A}]$")
    ax.fill_between(ea_vals, 0, s_vals, color=DEEP_TEAL, alpha=0.09)
    ax.scatter([50], [0.0], color=BERRY, s=48, zorder=5, label=r"Single-microstate $(50,0)$: $\Omega_0=1,\ S_0=0$")
    ax.scatter([40], [s_vals[40]], color=FOREST, s=44, zorder=5, label=rf"Intermediate $(40,10)$: $S_0 = {s_vals[40]:.2f}$")
    ax.scatter([25], [s_peak], color=AMBER, s=52, zorder=5, label=rf"Mode $(25,25)$: $S^* = {s_peak:.2f}$")

    s42 = s_vals[42]
    s31 = s_vals[31]
    ax.annotate(
        "",
        xy=(30.5, s31 + 2.4),
        xytext=(43.5, s42 + 4.2),
        arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.55", color=BERRY, lw=1.6),
    )
    ax.text(
        42.3,
        62.5,
        r"Multiplicity rises $A \to B$" + "\n" + r"($\beta_+^B > \beta_-^A$)",
        color=BERRY,
        fontsize=8.1,
        ha="center",
        va="center",
    )
    ax.annotate(
        r"$\Omega_{\mathrm{peak}}/\Omega_{\mathrm{start}} \approx 1.60\times 10^{28}$",
        xy=(24.3, s_peak + 0.3),
        xytext=(10.5, 69.5),
        fontsize=8.0,
        color=SLATE,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=SLATE, lw=0.85),
    )
    ax.set_title("A. Binary Occupation Cells ($N_A = N_B = 50,\\ U = 50$)")
    ax.set_xlabel(r"Subsystem $A$ excitation $E_A$")
    ax.set_ylabel(r"Joint Boltzmann entropy $S_{\mathrm{joint}}$ ($k_B = 1$)")
    ax.set_xlim(-1, 52)
    ax.set_ylim(-3, s_peak + 12.0)
    ax.grid(True, linestyle=":", alpha=0.35)
    ax.legend(loc="lower center", frameon=True, framealpha=0.94, edgecolor="#cccccc")

    ax = axes[1]
    na2, nb2, u2 = 20, 40, 60
    ea2 = list(range(0, u2 + 1))
    s2 = [math.log(einstein_joint_microstates(na2, nb2, ea, u2 - ea)) for ea in ea2]
    s2_peak = max(s2)
    peak_idx = ea2[s2.index(s2_peak)]
    assert peak_idx == 19

    ax.plot(ea2, s2, color=DEEP_TEAL, linewidth=2.0, label=r"$S_{\mathrm{Ein}}(E_A) = \ln[\binom{E_A+19}{E_A}\binom{99-E_A}{60-E_A}]$")
    ax.fill_between(ea2, min(s2) - 4, s2, color=DEEP_TEAL, alpha=0.09)
    ax.axvline(20, color=MUTED, linestyle="--", linewidth=1.0, label=r"Exact mean $\mathbb{E}[E_A] = 20$")
    ax.scatter([peak_idx], [s2_peak], color=AMBER, s=52, zorder=5, label=rf"Discrete mode $E_A^* = 19$ ($S^* = {s2_peak:.2f}$)")
    ax.scatter([50], [s2[50]], color=BERRY, s=44, zorder=5, label=r"Low-entropy $(50,10)$: $\Delta S_{50\to 49} = \ln(2500/759)$")

    ax.annotate(
        "",
        xy=(27.0, s2[27] + 1.8),
        xytext=(46.5, s2[46] + 2.5),
        arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.55", color=BERRY, lw=1.6),
    )
    ax.text(
        46.0,
        80.5,
        r"Multiplicity rises $A \to B$" + "\n" + r"Step $20\to 19$: $\times \frac{1600}{1599}$",
        color=BERRY,
        fontsize=8.1,
        ha="center",
        va="center",
    )
    ax.set_title("B. Einstein-Solid Oscillators ($N_A = 20,\\ N_B = 40,\\ U = 60$)")
    ax.set_xlabel(r"Subsystem $A$ quanta $E_A$")
    ax.set_ylabel(r"Joint Boltzmann entropy $S_{\mathrm{joint}}$ ($k_B = 1$)")
    ax.set_xlim(-1, 61)
    ax.set_ylim(min(s2) - 3, s2_peak + 10.5)
    ax.grid(True, linestyle=":", alpha=0.35)
    ax.legend(loc="lower left", frameon=True, framealpha=0.94, edgecolor="#cccccc")

    fig.tight_layout(w_pad=2.2)
    fig.savefig(fig_dir / "fig2_reservoir_entropy.pdf", bbox_inches="tight")
    fig.savefig(fig_dir / "fig2_reservoir_entropy.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def generate_fig3(fig_dir: Path, traj: Dict[str, object]) -> None:
    """Generate Figure 3: Reversible swap controls and uniform-measure exponential concentration."""
    _configure_matplotlib()
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.15), dpi=300)

    ax = axes[0]
    steps = list(range(len(traj["min_s"])))
    s_peak = float(traj["s_peak_exact"])

    ax.axhline(s_peak, color=MUTED, linestyle=":", linewidth=1.1, label=rf"Equilibrium mode $S^* = {s_peak:.2f}$")
    ax.plot(steps, traj["min_s"], color=DEEP_TEAL, linewidth=2.0, label="Single-microstate $(50, 0)$, forward $h$")
    ax.plot(
        steps,
        list(reversed(traj["rev_s"])),
        color=AMBER,
        linestyle="--",
        linewidth=1.3,
        alpha=0.95,
        label="Exact reverse-inverse $h^{\\mathrm{rev}}$ (0 bit errors)",
    )
    ax.plot(steps, traj["inter_mean_s"], color=FOREST, linewidth=1.8, label="Intermediate start $(40, 10)$ (mean of 200)")
    ax.plot(steps, traj["peak_mean_s"], color=BERRY, linewidth=1.6, label="Mode starts $(25, 25)$ (mean of 200)")
    ax.plot(steps, traj["unif_mean_s"], color=SLATE, linestyle="-.", linewidth=1.4, label="Uniform starts (mean of 200)")
    ax.annotate(
        "Uniform starts:\nzero mean drift",
        xy=(225, traj["unif_mean_s"][225]),
        xytext=(290, 52.0),
        fontsize=7.9,
        color=SLATE,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=SLATE, lw=0.85),
    )

    ax.set_title("A. Reversible Swap History ($N_A=N_B=50$, 400 Swaps)")
    ax.set_xlabel("Elementary reversible swap step $t$")
    ax.set_ylabel(r"Macrostate entropy $S(E_A(t))$ ($k_B = 1$)")
    ax.set_xlim(0, len(steps) - 1)
    ax.set_ylim(-3, s_peak + 7)
    ax.grid(True, linestyle=":", alpha=0.35)
    ax.legend(loc="lower right", frameon=True, framealpha=0.94, edgecolor="#cccccc")

    ax = axes[1]
    n_grid = [4, 10, 20, 30, 40, 50, 70, 100, 140, 200]
    log10_p_start = []
    log10_p_start_bd = []
    log10_tail = []
    log10_tail_bd = []
    log10_hoeffding = []
    for n_val in n_grid:
        omega_tot = math.comb(2 * n_val, n_val)
        log10_p_start.append(-math.log10(omega_tot))
        log10_p_start_bd.append(math.log10(2 * n_val + 1) - n_val * math.log10(4.0))
        half = n_val // 2
        tail_cnt = sum(
            binary_joint_microstates(n_val, n_val, ea, n_val - ea)
            for ea in range(0, n_val + 1)
            if abs(ea - half) >= 0.2 * n_val - 1e-12
        )
        log10_tail.append(math.log10(tail_cnt) - math.log10(omega_tot))
        log10_tail_bd.append(math.log10(n_val) - (0.08 * n_val) / math.log(10.0))
        log10_hoeffding.append(math.log10(2.0) - (0.08 * n_val) / math.log(10.0))

    ax.plot(n_grid, log10_p_start, "o-", color=DEEP_TEAL, linewidth=1.9, markersize=4.5, label=r"Exact $\log_{10} p_{\mathrm{start}}(N) = -\log_{10}\binom{2N}{N}$")
    ax.plot(n_grid, log10_p_start_bd, "--", color=DEEP_TEAL, linewidth=1.1, alpha=0.8, label=r"Bound $\log_{10}[(2N+1)4^{-N}]$")
    ax.plot(n_grid, log10_tail, "s-", color=BERRY, linewidth=1.9, markersize=4.3, label=r"Exact $\log_{10} P_{\pi}(|E_A - N/2| \geq 0.2N)$")
    ax.plot(n_grid, log10_hoeffding, ":", color=FOREST, linewidth=1.5, label=r"Hoeffding $\log_{10}[2 e^{-0.08N}]$")
    ax.plot(n_grid, log10_tail_bd, "--", color=BERRY, linewidth=1.1, alpha=0.8, label=r"Elementary $\log_{10}[N e^{-0.08N}]$")

    ax.set_title("B. Exponential Concentration Under Uniform Measure")
    ax.set_xlabel(r"Reservoir size $N$ ($N_A = N_B = U = N$)")
    ax.set_ylabel(r"Base-10 logarithm of microstate fraction")
    ax.set_xlim(0, 208)
    ax.set_ylim(-128, 8)
    ax.grid(True, linestyle=":", alpha=0.35)
    ax.legend(loc="lower left", frameon=True, framealpha=0.94, edgecolor="#cccccc")

    fig.tight_layout(w_pad=2.2)
    fig.savefig(fig_dir / "fig3_equilibrium_scaling.pdf", bbox_inches="tight")
    fig.savefig(fig_dir / "fig3_equilibrium_scaling.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def run_tests_and_write_log(
    fixtures: List[Dict[str, object]],
    out_path: Path,
) -> int:
    """Run explicit pre-stated assertions over all 58 fixtures and write TESTS.txt."""
    by_id = {str(fx["id"]): fx["outputs"] for fx in fixtures}
    lines: List[str] = [
        "Verification Test Transcript: Zero-Erasure Thermodynamics Reference Model",
        "Provenance: [Calculated] from model/engine.py",
        "Rule: Expected value is stated before every assertion.",
        "=" * 78,
        "",
    ]
    n_pass = 0

    def check_eq(test_name: str, expected: object, actual: object) -> None:
        nonlocal n_pass
        lines.append(f"[{test_name}]")
        lines.append(f"  Expected: {expected!r}")
        lines.append(f"  Computed: {actual!r}")
        assert actual == expected, f"FAIL {test_name}: expected {expected!r}, got {actual!r}"
        lines.append("  Status:   PASS")
        lines.append("")
        n_pass += 1

    def check_close(test_name: str, expected: float, actual: float, tol: float = 1e-12) -> None:
        nonlocal n_pass
        lines.append(f"[{test_name}]")
        lines.append(f"  Expected: {expected:.15g} (tol={tol:g})")
        lines.append(f"  Computed: {actual:.15g}")
        assert abs(actual - expected) <= tol, f"FAIL {test_name}: expected {expected}, got {actual}"
        lines.append("  Status:   PASS")
        lines.append("")
        n_pass += 1

    def check_le(test_name: str, bound_desc: str, actual: float, upper: float) -> None:
        nonlocal n_pass
        lines.append(f"[{test_name}]")
        lines.append(f"  Expected: <= {upper:.15g} ({bound_desc})")
        lines.append(f"  Computed: {actual:.15g}")
        assert actual <= upper, f"FAIL {test_name}: {actual} > {upper}"
        lines.append("  Status:   PASS")
        lines.append("")
        n_pass += 1

    def check_ge(test_name: str, bound_desc: str, actual: float, lower: float) -> None:
        nonlocal n_pass
        lines.append(f"[{test_name}]")
        lines.append(f"  Expected: >= {lower:.15g} ({bound_desc})")
        lines.append(f"  Computed: {actual:.15g}")
        assert actual >= lower, f"FAIL {test_name}: {actual} < {lower}"
        lines.append("  Status:   PASS")
        lines.append("")
        n_pass += 1

    # Category 1 tests
    f01 = by_id["F01_list_position_non_invariance"]
    check_eq("T01_list_position_schedules_differ", False, f01["schedules_equal"])
    check_eq("T02_list_position_trace_equiv", True, f01["trace_equivalent"])
    check_eq("T03_list_position_local_histories", True, f01["all_local_histories_equal"])
    check_le("T04_list_position_unitary_match", "exact global unitary match", float(f01["global_unitary_diff_norm"]), 1e-14)
    check_eq("T05_trace_equiv_pqr_qpr", True, by_id["F02_trace_equiv_pqr_vs_qpr"]["trace_equivalent"])
    check_eq("T06_trace_inequiv_pqr_prq", False, by_id["F03_trace_inequiv_pqr_vs_prq"]["trace_equivalent"])
    check_eq("T07_cyclic_orders_unrealizable", False, by_id["F04_cyclic_local_lists_unrealizable"]["realizable"])
    check_eq("T08_acyclic_orders_realizable", True, by_id["F05_acyclic_local_lists_realizable"]["realizable"])
    check_eq("T09_whole_containment_vs_coarse_merge", [True, False, 4], [
        by_id["F06_record_adjacency_and_disconnected_whole"]["linked_01"],
        by_id["F06_record_adjacency_and_disconnected_whole"]["linked_02"],
        by_id["F06_record_adjacency_and_disconnected_whole"]["whole_activity_count"],
    ])

    # Category 2 tests
    f07 = by_id["F07_double_entry_conservation_5_accounts"]
    check_eq("T10_double_entry_global_sum_zero", 0, f07["global_sum"])
    check_eq("T11_whole_activity_twice_length", 14, f07["whole_activity_count"])
    f08 = by_id["F08_balanced_round_trip_k1"]
    check_eq("T12_round_trip_k1_flux_blind_activity_sees", [0, 0, 0, 2, 4], [
        f08["empty_flux_acct0"],
        f08["active_flux_acct0"],
        f08["empty_activity_acct0"],
        f08["active_activity_acct0"],
        f08["active_activity_whole"],
    ])
    f09 = by_id["F09_balanced_round_trip_k5"]
    check_eq("T13_round_trip_k5_counts", [0, 10, 20], [
        f09["active_flux_whole"],
        f09["active_activity_acct0"],
        f09["active_activity_whole"],
    ])
    f10 = by_id["F10_balance_only_ledger_countermodel"]
    check_eq("T14_balance_only_ledger_countermodel", [True, True, 0, True, True], [
        f10["histories_distinct"],
        f10["balances_equal"],
        f10["balance_value"],
        f10["linear_step_equal"],
        f10["quadratic_step_equal"],
    ])
    f11 = by_id["F11_self_loop_blindness"]
    check_eq("T15_self_loop_zero_flux_two_ends", [0, 0, 0, 0, 2], [
        f11["flux_empty"],
        f11["flux_acct0"],
        f11["flux_acct1"],
        f11["flux_whole"],
        f11["activity_acct0"],
    ])
    f12 = by_id["F12_internal_and_crossing_identity"]
    check_eq("T16_internal_crossing_2I_plus_X", [2, 3, 7, -1, True, True], [
        f12["I_B"],
        f12["X_B"],
        f12["O_B"],
        f12["Phi_B"],
        f12["identity_2I_plus_X_eq_O"],
        f12["abs_Phi_le_X"],
    ])
    f13 = by_id["F13_disjoint_additivity"]
    check_eq("T17_disjoint_additivity_O_and_Phi", [12, 0], [
        f13["O_B1"] + f13["O_B2"],
        f13["Phi_B1"] + f13["Phi_B2"],
    ])
    f14 = by_id["F14_coarse_graining_functor_and_laws"]
    check_eq("T18_coarse_graining_functor_and_laws", [7, 7, -1, -1, 2, True, True], [
        f14["fine_O_preimage"],
        f14["coarse_O_B"],
        f14["fine_Phi_preimage"],
        f14["coarse_Phi_B"],
        f14["coarse_self_loops_in_0"],
        f14["identity_law_holds"],
        f14["composition_law_holds"],
    ])
    f15 = by_id["F15_merged_pair_becomes_preserved_loop"]
    check_eq("T19_merged_pair_preserved_loop", [True, 2, 0], [
        f15["is_self_loop"],
        f15["coarse_activity"],
        f15["coarse_flux"],
    ])
    f16 = by_id["F16_non_erasing_append_and_inactive_epoch"]
    check_eq("T20_inactive_epoch_invariance", [3, 3, -1, -1, True], [
        f16["O_before"],
        f16["O_after"],
        f16["Phi_before"],
        f16["Phi_after"],
        f16["prior_ends_preserved"],
    ])
    f17 = by_id["F17_trace_invariance_of_subsystem_ends"]
    check_eq("T21_trace_invariance_subsystem_ends", [3, 3, -1, -1], [
        f17["O_h1"],
        f17["O_h2"],
        f17["Phi_h1"],
        f17["Phi_h2"],
    ])
    f18 = by_id["F18_coarse_graining_breaks_trace_equivalence"]
    check_eq("T22_coarse_graining_breaks_trace_equiv", [True, False, ["e1", "e2"], ["e2", "e1"]], [
        f18["fine_trace_equivalent"],
        f18["coarse_trace_equivalent"],
        f18["coarse_local_0_h1"],
        f18["coarse_local_0_h2"],
    ])
    f19 = by_id["F19_coarse_graining_non_injective_on_events"]
    check_eq("T23_coarse_graining_non_injective", [True, True], [
        f19["fine_events_distinct"],
        f19["coarse_images_equal"],
    ])

    # Category 3 tests
    f20 = by_id["F20_pair_unitary_composition_and_reverse_inverse"]
    check_le("T24_pair_left_inverse", "unitary exact left inverse", float(f20["left_inverse_err"]), 1e-14)
    check_le("T25_pair_norm_preserved", "unitary norm preservation", float(f20["norm_sq_diff"]), 1e-14)
    check_le("T26_pair_state_recovery", "exact state recovery", float(f20["state_recovery_err"]), 1e-14)
    f21 = by_id["F21_global_unitary_4_accounts"]
    check_le("T27_global_4acct_unitary", "4-account unitarity", float(f21["unitarity_err"]), 1e-14)
    check_close("T28_global_4acct_det_modulus", 1.0, float(f21["det_modulus"]), 1e-14)
    check_le("T28b_ledger_operator_reversal_err", "P U^dagger P inverse error", float(f21["reversed_operator_err"]), 1e-14)
    check_eq("T28c_ledger_reversal_cancels_balances", [True, True, True], [
        f21["combined_all_balances_zero"],
        f21["combined_sub_flux_zero"],
        f21["combined_sub_activity_doubled"],
    ])
    f22 = by_id["F22_swap_reset_projection_no_erasure"]
    check_eq("T29_swap_reset_bijective_projection", [True, True, True, [0, 0], [0, 1], True, True], [
        f22["is_bijection"],
        f22["is_involution"],
        f22["initial_system_distinct"],
        f22["image_x0"],
        f22["image_x1"],
        f22["final_system_reset_to_zero"],
        f22["final_environment_distinct"],
    ])
    check_le("T30_shannon_invariance", "bijection preserves Shannon entropy", float(by_id["F23_fine_grained_shannon_invariance"]["abs_diff"]), 1e-14)
    check_le("T31_von_neumann_invariance", "unitary preserves von Neumann entropy", float(by_id["F24_von_neumann_entropy_invariance"]["abs_diff"]), 1e-14)

    # Category 4 tests
    check_eq("T32_zero_excitation_binary", [1, 0.0], [
        by_id["F25_zero_excitation_binary_N50"]["omega"],
        by_id["F25_zero_excitation_binary_N50"]["entropy"],
    ])
    check_eq("T33_zero_excitation_einstein", [1, 0.0], [
        by_id["F26_zero_excitation_einstein_N40"]["omega"],
        by_id["F26_zero_excitation_einstein_N40"]["entropy"],
    ])
    check_eq("T34_strict_positivity_binary_E1", 50, by_id["F27_strict_positivity_binary_N50_E1"]["omega"])
    check_eq("T35_strict_positivity_einstein_E1", 40, by_id["F28_strict_positivity_einstein_N40_E1"]["omega"])
    check_eq("T36_binary_growth_ratio_N50_E10", [40, 11], [
        by_id["F29_growth_ratio_binary_N50_E10"]["ratio_num"],
        by_id["F29_growth_ratio_binary_N50_E10"]["ratio_den"],
    ])
    check_eq("T37_binary_strict_inversion_E35", [5, 12, True], [
        by_id["F30_negative_coldness_binary_N50_E35"]["ratio_num"],
        by_id["F30_negative_coldness_binary_N50_E35"]["ratio_den"],
        by_id["F30_negative_coldness_binary_N50_E35"]["is_strictly_inverted"],
    ])
    f30b = by_id["F30b_binary_inversion_boundaries_and_partner_cex"]
    check_eq("T37b_inversion_odd_even_boundary_and_partner_cex", [90, 0.0, False, False, True, False, 8, 6, 3, 4], [
        f30b["pairs_checked_N1_to_12"],
        f30b["odd_N3_E2_beta_minus"],
        f30b["odd_N3_E2_strictly_inverted"],
        f30b["even_N4_E2_strictly_inverted"],
        f30b["even_N4_E3_strictly_inverted"],
        f30b["boundary_N4_E4_strictly_inverted"],
        f30b["partner_cex_omega_before"],
        f30b["partner_cex_omega_after"],
        f30b["partner_cex_ratio_num"],
        f30b["partner_cex_ratio_den"],
    ])
    check_eq("T38_binary_ratio_40_10", [1600, 121, True], [
        by_id["F31_multiplicity_ratio_binary_40_10"]["ratio_num"],
        by_id["F31_multiplicity_ratio_binary_40_10"]["ratio_den"],
        by_id["F31_multiplicity_ratio_binary_40_10"]["increases_multiplicity"],
    ])
    check_eq("T39_binary_ratio_10_40_rejected", [100, 1681, False], [
        by_id["F33_multiplicity_ratio_binary_10_40_rejected"]["ratio_num"],
        by_id["F33_multiplicity_ratio_binary_10_40_rejected"]["ratio_den"],
        by_id["F33_multiplicity_ratio_binary_10_40_rejected"]["increases_multiplicity"],
    ])
    check_eq("T40_binary_mode_N50_U50", [[25], False, 625, 676], [
        by_id["F34_binary_exact_mode_and_vandermonde_N50"]["peaks"],
        by_id["F34_binary_exact_mode_and_vandermonde_N50"]["is_tie"],
        by_id["F34_binary_exact_mode_and_vandermonde_N50"]["step_away_ratio_num"],
        by_id["F34_binary_exact_mode_and_vandermonde_N50"]["step_away_ratio_den"],
    ])
    check_eq("T41_binary_tied_mode_N10_U9", [[4, 5], True, 1, 1], [
        by_id["F35_binary_exact_tied_mode_N10_U9"]["peaks"],
        by_id["F35_binary_exact_tied_mode_N10_U9"]["is_tie"],
        by_id["F35_binary_exact_tied_mode_N10_U9"]["ratio_5_to_4_num"],
        by_id["F35_binary_exact_tied_mode_N10_U9"]["ratio_5_to_4_den"],
    ])
    check_eq("T42_einstein_ratio_50_10", [2500, 759, True], [
        by_id["F36_multiplicity_ratio_einstein_50_10"]["ratio_num"],
        by_id["F36_multiplicity_ratio_einstein_50_10"]["ratio_den"],
        by_id["F36_multiplicity_ratio_einstein_50_10"]["increases_multiplicity"],
    ])
    check_eq("T43_einstein_mode_shift_20_40", [1600, 1599, True], [
        by_id["F37_einstein_mode_shift_at_mean_20_40"]["ratio_num"],
        by_id["F37_einstein_mode_shift_at_mean_20_40"]["ratio_den"],
        by_id["F37_einstein_mode_shift_at_mean_20_40"]["increases_multiplicity"],
    ])
    f38 = by_id["F38_einstein_exact_mode_mean_and_min_20_40_60"]
    check_eq("T44_einstein_exact_mode_mean_min", [[19], False, 20.0, 60, 27, 28], [
        f38["peaks"],
        f38["is_tie"],
        f38["exact_mean_float"],
        f38["min_ea"],
        f38["step_19_to_18_num"],
        f38["step_19_to_18_den"],
    ])
    f39 = by_id["F39_independent_count_quotients_grid"]
    check_eq("T45_independent_count_quotients_grid", [75, 76], [
        f39["binary_quotients_checked"],
        f39["einstein_quotients_checked"],
    ])
    f40 = by_id["F40_einstein_fixed_N2_nonconcentration_U1000"]
    check_close("T46_einstein_fixed_N2_beta22_limit", 0.432, float(f40["beta22_limit"]), tol=1e-12)
    check_close("T47_einstein_fixed_N2_U1000_no_decay", 0.432, float(f40["exact_tail_prob"]), tol=5e-3)
    check_eq("T47b_einstein_symmetric_variance_cases", 4, f40["cases_checked"])

    f40b = by_id["F40b_einstein_asymmetric_beta24_U1000"]
    expected_beta24_tail = (1.0 - ((13.0 / 15.0) ** 4) * (23.0 / 15.0)) + (((7.0 / 15.0) ** 4) * (47.0 / 15.0))
    check_eq("T47c_einstein_asym_beta24_var_exact", [2, 63], [
        f40b["beta24_limit_var_num"],
        f40b["beta24_limit_var_den"],
    ])
    check_close("T47d_einstein_asym_beta24_U1000", expected_beta24_tail, float(f40b["exact_tail_prob"]), tol=5e-3)

    # Category 5 tests (analytical closed-form expected values, not read back from fixtures)
    for idx, n_val in enumerate([4, 10, 20, 50, 100, 200], start=41):
        sc = by_id[f"F{idx:02d}_scaling_N{n_val}"]
        p_start_bd = (2 * n_val + 1) * (4.0 ** (-n_val))
        elem_bd = n_val * math.exp(-0.08 * n_val)
        hoeff_bd = 2.0 * math.exp(-0.08 * n_val)
        check_le(f"T48_scaling_p_start_bound_N{n_val}", "(2N+1)*4^-N", float(sc["p_start"]), p_start_bd)
        check_le(f"T49_scaling_tail_bound_N{n_val}", "N*exp(-0.08*N)", float(sc["tail_prob"]), elem_bd + 1e-15)
        check_le(f"T50_scaling_hoeffding_bound_N{n_val}", "2*exp(-0.08*N)", float(sc["tail_prob"]), hoeff_bd + 1e-15)
        check_le(f"T51_pointwise_gaussian_bound_N{n_val}", "all k<=N/2 <= exp(-2k^2/N)", float(sc["pointwise_max_log_excess"]), 1e-13)

    check_eq("T52_landau_g100_exact", 232792560, by_id["F47_landau_permutation_order_g100"]["landau_g_100"])

    f48 = by_id["F48_exact_macrostate_chain_N50_T400"]
    expected_mean_50_400 = 25.0 + 25.0 * ((1.0 - 2.0 / 99.0) ** 400)
    expected_v_50 = 2500.0 / 396.0
    expected_y2_50_400 = expected_v_50 + (625.0 - expected_v_50) * ((1.0 - 2.0 / 50.0) ** 400)
    expected_s_star_50 = 2.0 * math.log(math.comb(50, 25))
    check_close("T53_exact_chain_N50_mean_match", expected_mean_50_400, float(f48["mean_ea"]), tol=1e-11)
    check_close("T54_exact_chain_N50_y2_match", expected_y2_50_400, float(f48["second_moment_y2"]), tol=1e-10)
    check_le("T55_exact_chain_N50_chebyshev", "exact_tail <= Chebyshev", float(f48["exact_tail_prob"]), expected_y2_50_400 / 100.0 + 1e-14)
    check_le("T56_exact_chain_N50_entropy_tv_bound", "|E[S] - S_eq| <= 0.002 * S*", float(f48["entropy_gap"]), 0.002 * expected_s_star_50)
    check_le("T57_exact_chain_N50_d_tv_small", "d_TV(nu_400, pi_macro) < 0.002", float(f48["d_tv_macro"]), 0.002)
    check_ge("T57b_typicality_chebyshev_fraction_N50", "1 - E[y^2]/(0.2N)^2 >= 0.936", float(f48["typicality_chebyshev_fraction"]), 0.936)
    expected_cheb_s_lb = (1.0 - expected_y2_50_400 / 100.0) * (2.0 * math.log(math.comb(50, 15)))
    check_ge("T57c_direct_chebyshev_entropy_lower_bound", "E[S(400)] >= (1-Cheb)*S(15) >= 53.2", float(f48["chebyshev_entropy_lower_bound"]), 53.2)
    check_close("T57d_direct_chebyshev_entropy_formula", expected_cheb_s_lb, float(f48["chebyshev_entropy_lower_bound"]), tol=1e-10)

    f49 = by_id["F49_exact_macrostate_chain_N50_T400_start40"]
    check_le("T58_exact_chain_start40_entropy_tv_bound", "|E[S] - S_eq| <= 0.001 * S*", float(f49["entropy_gap"]), 0.001 * expected_s_star_50)

    f49b = by_id["F49b_positive_temperature_binary_chain_N50_U20_T400"]
    exp_pos_mean = 10.0 + 8.0 * ((1.0 - 2.0 / 99.0) ** 400)
    exp_pos_v = 400.0 / 99.0
    exp_pos_z2 = exp_pos_v + (64.0 - exp_pos_v) * ((1.0 - 2.0 / 50.0) ** 400)
    check_close("T58b_pos_temp_N50_U20_mean", exp_pos_mean, float(f49b["mean_ea"]), tol=1e-11)
    check_close("T58c_pos_temp_N50_U20_z2", exp_pos_z2, float(f49b["second_moment_z2"]), tol=1e-10)
    check_ge("T58d_pos_temp_both_positive_coldness", "min(beta_+^A, beta_+^B, beta_+^eq) > 0.5", min(float(f49b["beta_plus_A_start"]), float(f49b["beta_plus_B_start"]), float(f49b["beta_plus_A_eq"])), 0.5)
    check_le("T58e_pos_temp_d_tv_small", "d_TV < 0.001", float(f49b["d_tv_macro"]), 0.001)
    check_ge("T58f_pos_temp_entropy_gain", "mean entropy gain >= 7.5", float(f49b["mean_entropy_gain"]), 7.5)

    f49c = by_id["F49c_unequal_binary_chains_and_pos_temp_checks"]
    exp_30_50_mean = 7.5 + 7.5 * ((1.0 - 2.0 / 79.0) ** 300)
    check_close("T58g_unequal_30_50_U20_mean", exp_30_50_mean, float(f49c["unequal_30_50_U20_mean_T300"]), tol=1e-11)
    check_eq("T58h_unequal_exact_second_none_and_ratio", [True, 11, 20], [
        f49c["unequal_30_50_U20_exact_second_is_none"],
        f49c["unequal_2_20_U10_ratio_1_to_0_num"],
        f49c["unequal_2_20_U10_ratio_1_to_0_den"],
    ])
    check_le("T58i_unequal_2_20_mode_vs_mean_drift", "mean drift at E_A=1 < -0.008", float(f49c["unequal_2_20_U10_mean_drift_at_1"]), -0.008)
    check_eq("T58j_pos_temp_bound_checks", [True, False, False], [
        f49c["pos_temp_N50_U20_all_states_positive"],
        f49c["pos_temp_N50_U40_all_states_positive"],
        f49c["pos_temp_N3_U1_all_states_positive"],
    ])
    check_eq("T58k_asym_boundary_200_100_opposite_sign", [67, 68, -2, 897, 503, 906], [
        f49c["asym_boundary_200_100_ratio_num"],
        f49c["asym_boundary_200_100_ratio_den"],
        f49c["asym_boundary_200_100_drift_num"],
        f49c["asym_boundary_200_100_drift_den"],
        f49c["asym_boundary_200_100_gap_num"],
        f49c["asym_boundary_200_100_gap_den"],
    ])

    f50 = by_id["F50_drift_direction_counterexamples_N10_and_N4"]
    check_ge("T59a_counterexample_N10_S6_above_Seq", "S(6) - S_eq > 0.1", float(f50["N10_s_ea6"]) - float(f50["N10_s_eq"]), 0.1)
    check_ge("T59_counterexample_N10_above_eq_positive", "single-swap/bij drift > 0.3", float(f50["N10_single_swap_6_to_5_drift"]), 0.3)
    check_ge("T60a_counterexample_N4_S3_below_Seq", "S_eq - S(3) > 0.3", float(f50["N4_s_eq"]) - float(f50["N4_s_ea3"]), 0.3)
    check_le("T60_counterexample_N4_below_eq_negative", "70-state bij drift < -0.3", float(f50["N4_below_eq_negative_2swap_drift"]), -0.3)
    check_le("T60b_counterexample_N4_single_swap_negative", "single swap 3->4 drift < -2.7", float(f50["N4_single_swap_3_to_4_drift"]), -2.7)
    check_ge("T60c_fixed_bijection_point_mass_tv_floor", "1 - pi_macro(25) >= 0.84", float(f50["floor_point_mass_tv_floor"]), 0.84)
    check_close("T60d_centered_cell_perm_var_40_10", 200.0 / 49.0, float(f50["floor_centered_cell_perm_var"]), tol=1e-11)

    f51 = by_id["F51_reversible_trajectory_min_and_inter_N50"]
    check_eq("T61_reversible_trajectory_zero_bit_errors", 0, f51["reverse_bit_errors"])
    check_ge("T62_reversible_trajectory_min_start_gain", "delta_S >= 55", float(f51["min_delta_s"]), 55.0)
    check_ge("T63_reversible_trajectory_intermediate_40_10_gain", "mean delta_S >= 15", float(f51["inter_mean_delta_s"]), 15.0)

    f52 = by_id["F52_equilibrium_controls_N50"]
    check_le("T64_mode_control_non_increase", "max delta_S <= 0", float(f52["peak_max_delta_s"]), 1e-12)
    check_le(
        "T65_uniform_control_drift_near_zero",
        "|mean delta_S| <= 0.3",
        abs(float(f52["unif_mean_delta_s"])),
        0.3,
    )

    f53 = by_id["F53_random_swap_ensemble_N50"]
    for t_int in (50, 100, 200, 400):
        t_str = str(t_int)
        exact_t = 25.0 + 25.0 * ((1.0 - 2.0 / 99.0) ** t_int)
        diff = abs(float(f53["empirical_means"][t_str]) - exact_t)
        check_le(f"T66_random_swap_mean_t{t_str}", "|emp - analytical| <= 0.6", diff, 0.6)

    f54 = by_id["F54_exhaustive_equilibrium_check_N4"]
    check_eq("T67_exhaustive_N4_bijective_70", [70, True], [f54["omega_tot"], f54["bijective"]])
    check_close("T68_exhaustive_N4_exact_zero_uniform_drift", 0.0, float(f54["exact_uniform_mean_delta_s"]), 1e-14)
    check_le("T69_exhaustive_N4_mode_non_increase", "peak_max_delta_s <= 0", float(f54["peak_max_delta_s"]), 1e-14)
    check_eq("T70_exhaustive_N4_non_mode_count_34", 34, f54["non_mode_count"])
    check_ge("T71_exhaustive_N4_corollary1_34_state_sum", "34-state non-mode sum > 20", float(f54["non_mode_total_delta_s"]), 20.0)
    check_ge("T72_exhaustive_N4_schedule_32_inter_mean", "32-state schedule mean > 0.4", float(f54["intermediate_mean_delta_s"]), 0.4)

    lines.append("=" * 78)
    lines.append(f"TOTAL ASSERTIONS PASSED: {n_pass} / {n_pass}")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return n_pass


def _write_csv(path: Path, rows: List[Dict[str, object]]) -> None:
    if not rows:
        return
    fieldnames = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow(r)


def _compare_structured_values(expected: object, actual: object, path: str = "root") -> None:
    """Compare nested JSON structures: exact on int/str/bool, tolerant on floats."""
    if isinstance(expected, bool) or isinstance(actual, bool):
        if type(expected) is not type(actual) or expected != actual:
            raise AssertionError(f"Mismatch at {path}: {expected!r} != {actual!r}")
        return
    if isinstance(expected, int) and isinstance(actual, int):
        if expected != actual:
            raise AssertionError(f"Integer mismatch at {path}: {expected} != {actual}")
        return
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
        if not math.isclose(float(expected), float(actual), rel_tol=1e-11, abs_tol=1e-13):
            raise AssertionError(f"Float mismatch at {path}: {expected!r} vs {actual!r}")
        return
    if isinstance(expected, str) and isinstance(actual, str):
        if expected != actual:
            raise AssertionError(f"String mismatch at {path}: {expected!r} != {actual!r}")
        return
    if isinstance(expected, list) and isinstance(actual, list):
        if len(expected) != len(actual):
            raise AssertionError(f"List length mismatch at {path}: {len(expected)} != {len(actual)}")
        for i, (e_item, a_item) in enumerate(zip(expected, actual)):
            _compare_structured_values(e_item, a_item, f"{path}[{i}]")
        return
    if isinstance(expected, dict) and isinstance(actual, dict):
        if list(expected.keys()) != list(actual.keys()):
            raise AssertionError(f"Dict keys mismatch at {path}: {list(expected.keys())} != {list(actual.keys())}")
        for k in expected:
            _compare_structured_values(expected[k], actual[k], f"{path}.{k}")
        return
    raise AssertionError(f"Type mismatch at {path}: {type(expected).__name__} vs {type(actual).__name__}")


def execute_pipeline(out_dir: Path) -> Dict[str, object]:
    """Regenerate all fixtures, tests, tables, JSON outputs, and figures in out_dir."""
    tables_dir = out_dir / "tables"
    figures_dir = out_dir / "figures"
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    fixtures = build_all_fixtures()
    (out_dir / "fixtures.json").write_text(
        json.dumps(fixtures, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )

    n_tests = run_tests_and_write_log(fixtures, out_dir / "TESTS.txt")

    table1 = build_table1_rows()
    table2_bin = build_table2_binary_rows()
    table2_ein = build_table2_einstein_rows()
    table3 = build_table3_scaling_rows()
    traj = run_trajectory_experiment(n_each=50, n_steps=400, n_ensemble=200)
    rswap = run_random_swap_ensemble(n_each=50, n_steps=400, n_schedules=200)
    exh = run_exhaustive_equilibrium_check(n_each=4, n_steps=20, seed=20261225)
    b_peak = binary_exact_peak(50, 50, 50)
    e_peak = einstein_exact_peak(20, 40, 60)
    e_nonconc = einstein_fixed_n_nonconcentration(u_val=1000, delta=0.2)
    e_asym_beta24 = einstein_asymmetric_nonconcentration(n_a=2, n_b=4, u_val=1000, delta=0.2)
    e_var = verify_einstein_symmetric_variance()
    qgrid = verify_count_quotients_grid()
    g100 = landau_g(100)
    chain_50 = exact_swap_chain_distribution(n_each=50, n_steps=400, start_ea=50, delta=0.2)
    chain_50_inter = exact_swap_chain_distribution(n_each=50, n_steps=400, start_ea=40, delta=0.2)
    pos_temp_50 = general_binary_swap_chain(n_a=50, n_b=50, total_u=20, n_steps=400, start_ea=18)
    unequal_checks = verify_unequal_chains_and_pos_temp()
    inv_bounds = verify_binary_inversion_boundaries()
    cex = verify_drift_counterexamples()
    floors = verify_fixed_bijection_tv_floors(n_each=50, start_k=40)

    _write_csv(tables_dir / "table1_flux_vs_ends.csv", table1)
    _write_csv(tables_dir / "table2_model1_binary.csv", table2_bin)
    _write_csv(tables_dir / "table2_model2_einstein.csv", table2_ein)
    _write_csv(tables_dir / "table3_scaling.csv", table3)

    traj_rows = [
        {
            "step": t,
            "min_EA": traj["min_ea"][t],
            "min_S": traj["min_s"][t],
            "rev_EA": traj["rev_ea"][t],
            "rev_S": traj["rev_s"][t],
            "inter_mean_S": traj["inter_mean_s"][t],
            "peak_mean_S": traj["peak_mean_s"][t],
            "unif_mean_S": traj["unif_mean_s"][t],
            "provenance": "[Calculated]",
        }
        for t in range(len(traj["min_s"]))
    ]
    _write_csv(tables_dir / "trajectory_reversible.csv", traj_rows)

    generate_fig2(figures_dir)
    generate_fig3(figures_dir, traj)

    results = {
        "provenance_note": "All outputs are [Calculated] from model/engine.py; physical premises and schedule randomness are tagged [Model input], [Assumed], or [Cited] in the manuscript.",
        "n_fixtures": len(fixtures),
        "n_tests_passed": n_tests,
        "count_quotients_grid": qgrid,
        "landau_g_100": g100,
        "landau_min_freq": 1.0 / g100,
        "table1_flux_vs_ends": table1,
        "table2_model1_binary": table2_bin,
        "table2_model2_einstein": table2_ein,
        "table3_scaling": table3,
        "binary_peak_N50": {
            "peaks": b_peak["peaks"],
            "peak_omega_str": str(b_peak["peak_omega"]),
            "total_omega_str": str(b_peak["total_omega"]),
            "peak_entropy": b_peak["peak_entropy"],
            "total_entropy": b_peak["total_entropy"],
            "s_eq_mean": binary_equilibrium_mean_entropy(50),
        },
        "einstein_peak_20_40_60": e_peak,
        "einstein_fixed_n_nonconcentration": e_nonconc,
        "einstein_asymmetric_beta24": e_asym_beta24,
        "einstein_symmetric_variance": e_var,
        "exact_swap_chain_N50_T400": chain_50,
        "exact_swap_chain_N50_T400_start40": chain_50_inter,
        "positive_temperature_chain_N50_U20_T400": pos_temp_50,
        "unequal_binary_chains_and_pos_temp": unequal_checks,
        "binary_inversion_boundaries": inv_bounds,
        "fixed_bijection_tv_floors": floors,
        "drift_counterexamples": cex,
        "trajectory_summary": {
            k: v
            for k, v in traj.items()
            if k not in ("min_ea", "min_s", "rev_ea", "rev_s", "inter_mean_s", "peak_mean_s", "unif_mean_s")
        },
        "random_swap_ensemble_summary": rswap,
        "exhaustive_equilibrium_N4": exh,
    }
    (out_dir / "results.json").write_text(
        json.dumps(results, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )
    return results


def run_from_scratch(target_dir: Path, paper_tex: Path | None) -> None:
    """Copy ONLY fresh source scripts and main.tex into a new directory and verify end-to-end."""
    target_dir = target_dir.resolve()
    if target_dir.exists():
        existing = list(target_dir.iterdir())
        if existing:
            raise SystemExit(
                f"ERROR: --from-scratch requires a new or empty directory, but {target_dir} "
                f"already contains {len(existing)} item(s). Refusing cached intermediates."
            )

    if paper_tex is None:
        bundled = SCRIPT_DIR / "paper" / "main.tex"
        if bundled.exists():
            paper_tex = bundled
        else:
            raise SystemExit(
                "ERROR: --from-scratch requires main.tex for manuscript consistency checks. "
                "Supply --paper /path/to/main.tex or place main.tex at companion/paper/main.tex."
            )
    paper_tex = paper_tex.resolve()
    if not paper_tex.exists():
        raise SystemExit(f"ERROR: Manuscript not found at {paper_tex}")

    src_dir = target_dir / "src"
    (src_dir / "model").mkdir(parents=True, exist_ok=True)
    (src_dir / "tests").mkdir(parents=True, exist_ok=True)
    paper_dst = target_dir / "paper"
    paper_dst.mkdir(parents=True, exist_ok=True)

    for rel in [
        "requirements.txt",
        "reproduce.py",
        "check_paper.py",
        "model/__init__.py",
        "model/engine.py",
        "tests/test_adversarial.py",
    ]:
        src_file = SCRIPT_DIR / rel
        if not src_file.exists():
            raise SystemExit(f"ERROR: Required source file missing: {src_file}")
        shutil.copy2(src_file, src_dir / rel)

    shutil.copy2(paper_tex, paper_dst / "main.tex")

    out_dir = target_dir / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    env["NUMEXPR_NUM_THREADS"] = "1"
    env["PYTHONHASHSEED"] = "0"
    env["MPLBACKEND"] = "Agg"

    cmd = [sys.executable, str(src_dir / "reproduce.py"), "--internal-run", str(out_dir)]
    subprocess.run(cmd, check=True, env=env, cwd=str(src_dir))

    # Structured comparison against shipped canonical fixtures.json (exact on int/str/bool, tolerant on floats)
    shipped_fx = SCRIPT_DIR / "model" / "fixtures.json"
    regen_fx = out_dir / "fixtures.json"
    if not shipped_fx.is_file():
        raise SystemExit(
            f"ERROR: Shipped regression file missing at {shipped_fx}; refusing to report regression PASS."
        )
    shipped_data = json.loads(shipped_fx.read_text(encoding="utf-8"))
    regen_data = json.loads(regen_fx.read_text(encoding="utf-8"))
    _compare_structured_values(shipped_data, regen_data, "fixtures")

    # Run adversarial test suite inside the fresh copy
    adv_script = src_dir / "tests" / "test_adversarial.py"
    adv_proc = subprocess.run(
        [sys.executable, str(adv_script)],
        check=True,
        env=env,
        cwd=str(src_dir),
        capture_output=True,
        text=True,
    )
    sys.stdout.write(adv_proc.stdout)
    sys.stderr.write(adv_proc.stderr)

    # Run check_paper.py against copied main.tex
    chk_proc = subprocess.run(
        [
            sys.executable,
            str(src_dir / "check_paper.py"),
            "--paper",
            str(paper_dst / "main.tex"),
            "--results",
            str(out_dir / "results.json"),
            "--fixtures",
            str(out_dir / "fixtures.json"),
        ],
        check=True,
        env=env,
        cwd=str(src_dir),
        capture_output=True,
        text=True,
    )
    sys.stdout.write(chk_proc.stdout)
    sys.stderr.write(chk_proc.stderr)

    # Record full verification summary in outputs/TESTS.txt
    adv_lines = [
        ln.strip().split(" in ")[0] if ln.strip().startswith("Ran ") else ln.strip()
        for ln in adv_proc.stderr.splitlines()
        if ln.strip().startswith("Ran ") or ln.strip() == "OK"
    ]
    adv_summary = " / ".join(adv_lines) if adv_lines else "PASS"
    summary_block = "\n".join(
        [
            "",
            "=" * 78,
            "END-TO-END FROM-SCRATCH VERIFICATION SUMMARY",
            "=" * 78,
            "Fixture regression comparison vs shipped model/fixtures.json: PASS (exact int/str/bool, tol 1e-11/1e-13 float)",
            chk_proc.stdout.strip(),
            f"Regression and manuscript-corruption test suite (tests/test_adversarial.py): {adv_summary}",
            "=" * 78,
            "",
        ]
    )
    with (out_dir / "TESTS.txt").open("a", encoding="utf-8") as fh:
        fh.write(summary_block)

    print(f"[Calculated] From-scratch reproduction succeeded in {target_dir}")
    print(f"  Outputs:  {out_dir}")
    print(f"  Fixtures: {regen_fx}")
    print(f"  Tests:    {out_dir / 'TESTS.txt'}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Hermetic reproduction for Zero-Erasure Thermodynamics."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--from-scratch",
        type=Path,
        help="Path to a new/empty directory for hermetic from-scratch reproduction.",
    )
    group.add_argument(
        "--generate-canonical",
        action="store_true",
        help="Generate canonical model/fixtures.json, model/TESTS.txt, and figures.",
    )
    group.add_argument(
        "--internal-run",
        type=Path,
        help=argparse.SUPPRESS,
    )
    parser.add_argument(
        "--paper",
        type=Path,
        default=None,
        help="Path to main.tex (defaults to bundled companion/paper/main.tex under --from-scratch).",
    )
    parser.add_argument(
        "--paper-fig-dir",
        type=Path,
        default=None,
        help="Optional destination directory to copy generated PDF figures for LaTeX.",
    )
    args = parser.parse_args()

    if args.from_scratch is not None:
        run_from_scratch(args.from_scratch, args.paper)
        return

    if args.internal_run is not None:
        if any(args.internal_run.iterdir()):
            raise SystemExit(f"ERROR: Internal output dir {args.internal_run} must be empty.")
        res = execute_pipeline(args.internal_run)
        print(
            f"[Calculated] Generated {res['n_fixtures']} fixtures and passed "
            f"{res['n_tests_passed']} pre-stated assertions."
        )
        return

    if args.generate_canonical:
        build_dir = SCRIPT_DIR / "_canonical_build"
        if build_dir.exists():
            shutil.rmtree(build_dir)
        build_dir.mkdir(parents=True, exist_ok=True)
        res = execute_pipeline(build_dir)
        shutil.copy2(build_dir / "fixtures.json", SCRIPT_DIR / "model" / "fixtures.json")
        shutil.copy2(build_dir / "TESTS.txt", SCRIPT_DIR / "model" / "TESTS.txt")
        bundled_tex = SCRIPT_DIR / "paper" / "main.tex"
        if bundled_tex.is_file():
            env = dict(os.environ)
            env.update(
                {
                    "OMP_NUM_THREADS": "1",
                    "OPENBLAS_NUM_THREADS": "1",
                    "MKL_NUM_THREADS": "1",
                    "NUMEXPR_NUM_THREADS": "1",
                    "PYTHONHASHSEED": "0",
                    "MPLBACKEND": "Agg",
                }
            )
            env.pop("PYTHONOPTIMIZE", None)
            adv_proc = subprocess.run(
                [sys.executable, str(SCRIPT_DIR / "tests" / "test_adversarial.py")],
                check=True,
                env=env,
                cwd=str(SCRIPT_DIR),
                capture_output=True,
                text=True,
            )
            chk_proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT_DIR / "check_paper.py"),
                    "--paper",
                    str(bundled_tex),
                    "--results",
                    str(build_dir / "results.json"),
                    "--fixtures",
                    str(build_dir / "fixtures.json"),
                ],
                check=True,
                env=env,
                cwd=str(SCRIPT_DIR),
                capture_output=True,
                text=True,
            )
            adv_lines = [
        ln.strip().split(" in ")[0] if ln.strip().startswith("Ran ") else ln.strip()
        for ln in adv_proc.stderr.splitlines()
        if ln.strip().startswith("Ran ") or ln.strip() == "OK"
    ]
            adv_summary = " / ".join(adv_lines) if adv_lines else "PASS"
            with (SCRIPT_DIR / "model" / "TESTS.txt").open("a", encoding="utf-8") as fh:
                fh.write(
                    "\n".join(
                        [
                            "",
                            "=" * 78,
                            "CANONICAL END-TO-END VERIFICATION SUMMARY",
                            "=" * 78,
                            chk_proc.stdout.strip(),
                            f"Regression and manuscript-corruption test suite (tests/test_adversarial.py): {adv_summary}",
                            "=" * 78,
                            "",
                        ]
                    )
                )
        if args.paper_fig_dir is not None:
            args.paper_fig_dir.mkdir(parents=True, exist_ok=True)
            for fname in ("fig2_reservoir_entropy.pdf", "fig3_equilibrium_scaling.pdf"):
                shutil.copy2(build_dir / "figures" / fname, args.paper_fig_dir / fname)
        print(
            f"[Calculated] Canonical generation complete: {res['n_fixtures']} fixtures, "
            f"{res['n_tests_passed']} assertions passed."
        )


if __name__ == "__main__":
    main()
