#!/usr/bin/env python3
"""
Automated LaTeX-to-code consistency checker for:
"Thermodynamics and the Arrow of Time Alongside Zero-Erasure Causal Histories"
by Jonathan Washburn (2026).

Performs two explicitly separated classes of checks on main.tex:
1. Automated numerical consistency checks: every column (including labels and
   subsystem sets) of Table 1, panel headings and every cell of Tables 2A and 2B,
   every cell and mode-gain header of Table 3, numerical claims in the Figure 2
   and Figure 3 captions, and sentence-anchored prose values dynamically
   formatted from results.json.
2. LaTeX text-presence checks: presence of stated theorem inequality formulas
   and epistemic provenance tags inside their respective sections.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import re
from typing import Dict, List, Tuple

if (not __debug__) or (__import__("os").environ.get("PYTHONOPTIMIZE", "").strip() not in ("", "0")):
    raise SystemExit("ERROR: Refusing optimized Python execution (-O / PYTHONOPTIMIZE).")


def _strip_tex_num(cell: str) -> str:
    """Normalize a LaTeX numeric cell into plain text."""
    s = cell.strip()
    s = s.replace("$", "")
    s = s.replace(r"\,", "")
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _normalize_tex_text(cell: str) -> str:
    """Normalize a LaTeX text/set cell for exact comparison against Table 1 strings."""
    s = cell.strip()
    s = s.replace(r"\{", "{").replace(r"\}", "}")
    s = s.replace("$", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _fmt_sci2(val: float) -> str:
    """Format positive float into canonical 2-decimal scientific string 'a.bce+e'."""
    if val == 0.0:
        return "0.00e+00"
    exp = int(math.floor(math.log10(abs(val))))
    mant = val / (10.0 ** exp)
    if round(mant, 2) >= 10.0:
        mant /= 10.0
        exp += 1
    return f"{mant:.2f}e{exp:+d}"


def _fmt_tex_sci2(val: float) -> str:
    """Format positive float into canonical LaTeX 'a.bc \\times 10^{e}'."""
    mant_s, exp_s = _fmt_sci2(val).split("e")
    return f"{mant_s} \\times 10^{{{int(exp_s)}}}"


def _fmt_sci2_from_log10(log10_val: float) -> str:
    """Format 10**log10_val into canonical 2-decimal scientific string without overflow."""
    exp = int(math.floor(log10_val))
    mant = 10.0 ** (log10_val - exp)
    if round(mant, 2) >= 10.0:
        mant /= 10.0
        exp += 1
    return f"{mant:.2f}e{exp:+d}"


def _fmt_tex_sci2_from_log10(log10_val: float) -> str:
    """Format 10**log10_val into LaTeX 'a.bc \\times 10^{e}'."""
    mant_s, exp_s = _fmt_sci2_from_log10(log10_val).split("e")
    return f"{mant_s} \\times 10^{{{int(exp_s)}}}"


def _parse_tex_sci2(cell: str) -> str:
    """Normalize a LaTeX scientific cell 'a.bc \\times 10^{e}' to 'a.bce+e'."""
    s = _strip_tex_num(cell)
    m = re.fullmatch(r"([+-]?\d+\.\d{2})\s*\\times\s*10\^([+-]?\d+)", s)
    if not m:
        raise AssertionError(f"Expected 2-decimal scientific notation, got {cell!r}")
    return f"{float(m.group(1)):.2f}e{int(m.group(2)):+d}"


def _fmt_ceil(val: float, decimals: int) -> str:
    """Safe upper-bound rounding (ceiling) to a fixed number of decimal places."""
    scale = 10 ** decimals
    return f"{math.ceil(val * scale - 1e-12) / scale:.{decimals}f}"


def _fmt_floor(val: float, decimals: int) -> str:
    """Safe lower-bound rounding (floor) to a fixed number of decimal places."""
    scale = 10 ** decimals
    return f"{math.floor(val * scale + 1e-12) / scale:.{decimals}f}"


def _extract_env_by_label(tex: str, env_name: str, label: str) -> str:
    """Extract the full \\begin{env_name}...\\end{env_name} block containing \\label{label}."""
    pattern = re.compile(rf"\\begin\{{{env_name}\}}.*?\\end\{{{env_name}\}}", re.DOTALL)
    for match in pattern.finditer(tex):
        block = match.group(0)
        if f"\\label{{{label}}}" in block:
            return block
    raise AssertionError(f"Could not find {env_name} with \\label{{{label}}} in manuscript")


def _extract_section_prose_by_label(tex: str, label: str) -> str:
    """Extract section body with table and figure floats stripped so prose checks cannot hit floats."""
    marker = f"\\label{{{label}}}"
    idx = tex.find(marker)
    if idx < 0:
        raise AssertionError(f"Could not find section with {marker}")
    start = tex.rfind(r"\section", 0, idx)
    next_sec = tex.find(r"\section", idx + len(marker))
    if next_sec < 0:
        next_sec = tex.find(r"\begin{thebibliography}", idx + len(marker))
    body = tex[start : next_sec if next_sec > 0 else len(tex)]
    body = re.sub(r"\\begin\{table\}.*?\\end\{table\}", "", body, flags=re.DOTALL)
    body = re.sub(r"\\begin\{figure\}.*?\\end\{figure\}", "", body, flags=re.DOTALL)
    return body


def _extract_tabular_data_rows(table_block: str) -> List[List[str]]:
    """Return data rows (excluding rules, headers, and multicolumn banners)."""
    m = re.search(r"\\begin\{tabular\}\{.*?\}(.*?)\\end\{tabular\}", table_block, re.DOTALL)
    if not m:
        raise AssertionError("No tabular environment found inside table block")
    body = m.group(1)
    rows: List[List[str]] = []
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("%"):
            continue
        if any(tok in line for tok in (r"\toprule", r"\midrule", r"\bottomrule", r"\multicolumn")):
            continue
        if not line.endswith(r"\\"):
            continue
        line = line[:-2].strip()
        cols = [c.strip() for c in line.split("&")]
        rows.append(cols)
    return rows


def check_table1(tex: str, results: Dict[str, object]) -> int:
    """Verify ALL 7 columns (labels, subsystem set, and 5 counts) of Table 1."""
    block = _extract_env_by_label(tex, "table", "tab:flux_vs_ends")
    rows = _extract_tabular_data_rows(block)
    assert rows[0][0].startswith("Diagnostic"), f"Unexpected Table 1 header: {rows[0]}"
    data_rows = rows[1:]
    expected = results["table1_flux_vs_ends"]
    assert len(data_rows) == len(expected), (
        f"Table 1 row count mismatch: tex has {len(data_rows)}, results has {len(expected)}"
    )
    checks = 0
    for tex_row, exp in zip(data_rows, expected):
        assert len(tex_row) == 7, f"Expected 7 columns in Table 1 row: {tex_row}"
        case_tex = _normalize_tex_text(tex_row[0])
        sub_tex = _normalize_tex_text(tex_row[1])
        assert case_tex == exp["case"], f"Table 1 case label mismatch: {case_tex!r} vs {exp['case']!r}"
        assert sub_tex == exp["subsystem"], f"Table 1 subsystem mismatch in {exp['case']!r}: {sub_tex!r} vs {exp['subsystem']!r}"
        vals = [int(_strip_tex_num(tex_row[i])) for i in range(2, 7)]
        exp_vals = [exp["events_L"], exp["I_B"], exp["X_B"], exp["O_B"], exp["Phi_B"]]
        assert vals == exp_vals, f"Table 1 count mismatch in {exp['case']!r}: tex={vals}, exp={exp_vals}"
        checks += 7
    return checks


def check_table2(tex: str, results: Dict[str, object]) -> int:
    """Verify Table 2 panel headings and every cell of both Model I and Model II."""
    block = _extract_env_by_label(tex, "table", "tab:heat_flow")
    b_peak = results["binary_peak_N50"]
    e_peak = results["einstein_peak_20_40_60"]

    # Check both panel headings (sizes, U, mode, and exact mean)
    heading_a = (
        f"\\textbf{{A. Model I: Binary Occupation Cells}} "
        f"($N_A = N_B = 50$, $U = 50$, exact mode $E_A^* = {b_peak['peaks'][0]}$)"
    )
    heading_b = (
        f"\\textbf{{B. Model II: Einstein-Solid Oscillators}} "
        f"($N_A = 20$, $N_B = 40$, $U = 60$, mode $E_A^* = {e_peak['peaks'][0]}$, "
        f"mean ${int(e_peak['exact_mean_float'])}$)"
    )
    assert heading_a in block, f"Table 2A panel heading mismatch: expected {heading_a!r}"
    assert heading_b in block, f"Table 2B panel heading mismatch: expected {heading_b!r}"
    checks = 2

    rows = _extract_tabular_data_rows(block)
    data_rows = [r for r in rows if _strip_tex_num(r[0]) != "E_A"]
    exp_bin = results["table2_model1_binary"]
    exp_ein = results["table2_model2_einstein"]
    assert len(data_rows) == len(exp_bin) + len(exp_ein), (
        f"Table 2 row count mismatch: tex={len(data_rows)}, expected={len(exp_bin) + len(exp_ein)}"
    )
    for tex_row, exp in zip(data_rows[: len(exp_bin)], exp_bin):
        assert len(tex_row) == 8, f"Expected 8 columns in Table 2A: {tex_row}"
        ea = int(_strip_tex_num(tex_row[0]))
        eb = int(_strip_tex_num(tex_row[1]))
        assert (ea, eb) == (exp["EA"], exp["EB"]), "Table 2A (EA,EB) mismatch"
        assert _strip_tex_num(tex_row[2]) == f"{exp['S_joint']:.3f}", f"Table 2A S mismatch at EA={ea}"
        assert _strip_tex_num(tex_row[3]) == f"{exp['beta_minus_A']:+.3f}", f"Table 2A beta_-^A mismatch at EA={ea}"
        assert _strip_tex_num(tex_row[4]) == f"{exp['beta_plus_B']:+.3f}", f"Table 2A beta_+^B mismatch at EA={ea}"
        assert _strip_tex_num(tex_row[5]) == exp["ratio_exact"], f"Table 2A ratio mismatch at EA={ea}"
        assert _strip_tex_num(tex_row[6]) == f"{exp['delta_S_A_to_B']:+.3f}", f"Table 2A deltaS mismatch at EA={ea}"
        expected_dir = "Yes" if exp["favors_A_to_B"] else "No"
        assert tex_row[7].strip() == expected_dir, f"Table 2A direction mismatch at EA={ea}"
        checks += 8

    for tex_row, exp in zip(data_rows[len(exp_bin) :], exp_ein):
        assert len(tex_row) == 8, f"Expected 8 columns in Table 2B: {tex_row}"
        ea = int(_strip_tex_num(tex_row[0]))
        eb = int(_strip_tex_num(tex_row[1]))
        assert (ea, eb) == (exp["EA"], exp["EB"]), "Table 2B (EA,EB) mismatch"
        assert _strip_tex_num(tex_row[2]) == f"{exp['S_joint']:.3f}", f"Table 2B S mismatch at EA={ea}"
        assert _strip_tex_num(tex_row[3]) == f"{exp['beta_minus_A']:.4f}", f"Table 2B beta_-^A mismatch at EA={ea}"
        assert _strip_tex_num(tex_row[4]) == f"{exp['beta_plus_B']:.4f}", f"Table 2B beta_+^B mismatch at EA={ea}"
        assert _strip_tex_num(tex_row[5]) == exp["ratio_exact"], f"Table 2B ratio mismatch at EA={ea}"
        assert _strip_tex_num(tex_row[6]) == f"{exp['delta_S_A_to_B']:+.4f}", f"Table 2B deltaS mismatch at EA={ea}"
        expected_dir = "Yes" if exp["favors_A_to_B"] else "No"
        assert tex_row[7].strip() == expected_dir, f"Table 2B direction mismatch at EA={ea}"
        checks += 8
    return checks


def check_table3(tex: str, results: Dict[str, object]) -> int:
    """Verify every cell and mode-gain header of Table 3, including Hoeffding and elementary bounds."""
    block = _extract_env_by_label(tex, "table", "tab:scaling")
    rows = _extract_tabular_data_rows(block)
    assert _strip_tex_num(rows[0][0]) == "N", f"Unexpected Table 3 header: {rows[0]}"
    assert r"\Delta S^*" in rows[0][3], f"Table 3 col 4 must be Delta S^*: {rows[0][3]}"
    data_rows = rows[1:]
    expected = results["table3_scaling"]
    assert len(data_rows) == len(expected), (
        f"Table 3 row count mismatch: tex={len(data_rows)}, expected={len(expected)}"
    )
    checks = 0
    for tex_row, exp in zip(data_rows, expected):
        assert len(tex_row) == 8, f"Expected 8 columns in Table 3: {tex_row}"
        n_val = int(_strip_tex_num(tex_row[0]))
        assert n_val == exp["N"], f"Table 3 N mismatch: {n_val} vs {exp['N']}"
        if n_val == 4:
            assert int(_strip_tex_num(tex_row[1])) == int(exp["omega_peak_str"])
            assert int(_strip_tex_num(tex_row[2])) == int(exp["omega_tot_str"])
        else:
            assert _parse_tex_sci2(tex_row[1]) == _fmt_sci2_from_log10(exp["log10_omega_peak"]), (
                f"Table 3 Omega_peak mismatch at N={n_val}"
            )
            assert _parse_tex_sci2(tex_row[2]) == _fmt_sci2_from_log10(exp["log10_omega_tot"]), (
                f"Table 3 Omega_tot mismatch at N={n_val}"
            )
        assert _strip_tex_num(tex_row[3]) == f"{exp['delta_s_star']:.3f}", f"Table 3 delta_S mismatch at N={n_val}"
        assert _parse_tex_sci2(tex_row[4]) == _fmt_sci2(exp["p_start"]), f"Table 3 p_start mismatch at N={n_val}"
        assert _parse_tex_sci2(tex_row[5]) == _fmt_sci2(exp["tail_prob"]), f"Table 3 tail_prob mismatch at N={n_val}"
        assert _parse_tex_sci2(tex_row[6]) == _fmt_sci2(exp["hoeffding_bound"]), f"Table 3 Hoeffding mismatch at N={n_val}"
        assert _parse_tex_sci2(tex_row[7]) == _fmt_sci2(exp["tail_bound"]), f"Table 3 elem bound mismatch at N={n_val}"
        checks += 8
    return checks


def check_figure_captions(tex: str, results: Dict[str, object]) -> int:
    """Verify numerical claims in Figure 2 and Figure 3 captions dynamically from results.json."""
    b_peak = results["binary_peak_N50"]
    e_peak = results["einstein_peak_20_40_60"]
    traj = results["trajectory_summary"]
    sc50 = next(r for r in results["table3_scaling"] if r["N"] == 50)
    ein_row_20 = next(r for r in results["table2_model2_einstein"] if r["EA"] == 20)

    fig2 = _extract_env_by_label(tex, "figure", "fig:reservoirs")
    fig2_checks = [
        ("fig2_inter_s", f"S_0 = {traj['inter_s_start']:.2f}"),
        ("fig2_bin_peak_s", f"S^* = {b_peak['peak_entropy']:.2f}"),
        ("fig2_ratio_peak_start", _fmt_tex_sci2_from_log10(sc50["log10_omega_peak"])),
        ("fig2_ein_mean", f"\\mathbb{{E}}[E_A] = {int(e_peak['exact_mean_float'])}"),
        ("fig2_ein_mode", f"E_A^* = {e_peak['peaks'][0]}"),
        ("fig2_ein_peak_s", f"S^* = {e_peak['peak_entropy']:.2f}"),
        ("fig2_ein_step_ratio", ein_row_20["ratio_exact"]),
    ]
    for name, snippet in fig2_checks:
        assert snippet in fig2, f"Figure 2 caption mismatch ({name}): expected {snippet!r}"

    fig3 = _extract_env_by_label(tex, "figure", "fig:equilibrium_scaling")
    fig3_checks = [
        ("fig3_filename", "figures/fig3_equilibrium_scaling.pdf"),
        ("fig3_min_final_s", f"S(400) = {traj['min_s_final']:.2f}"),
        ("fig3_min_final_ea", f"E_A = {traj['min_ea_final']}"),
        ("fig3_zero_bit_err", f"${traj['reverse_bit_errors']}$ bit errors"),
        ("fig3_inter_s0", f"S_0 = {traj['inter_s_start']:.2f}"),
        ("fig3_inter_s_end", f"to ${traj['inter_s_final']:.2f}$"),
        ("fig3_inter_delta", f"\\Delta S = +{traj['inter_mean_delta_s']:.2f}"),
        ("fig3_peak_max", f"\\max\\Delta S = {traj['peak_max_delta_s']:.2f}"),
        ("fig3_peak_mean", f"\\Delta S = {traj['peak_mean_delta_s']:+.2f}"),
        ("fig3_unif_mean", f"\\Delta S = {traj['unif_mean_delta_s']:+.2f} \\pm {traj['unif_se_delta_s']:.2f}"),
        ("fig3_hoeffding", "2e^{-0.08N}"),
    ]
    for name, snippet in fig3_checks:
        assert snippet in fig3, f"Figure 3 caption mismatch ({name}): expected {snippet!r}"

    return len(fig2_checks) + len(fig3_checks)


def check_dynamic_prose_and_text_presence(
    tex: str,
    results: Dict[str, object],
    fixtures: List[Dict[str, object]],
) -> Tuple[int, int]:
    """Return (sentence_anchored_numerical_prose_checks, latex_text_presence_checks)."""
    sec3 = _extract_section_prose_by_label(tex, "sec:conservation")
    sec5 = _extract_section_prose_by_label(tex, "sec:thermo")
    sec6 = _extract_section_prose_by_label(tex, "sec:irreversibility")
    sec7_full = _extract_env_by_label(tex, "table", "tab:epistemic") + "\n" + _extract_section_prose_by_label(tex, "sec:scope")
    repro_idx = tex.find(r"\section*{Reproducing the Calculations}")
    assert repro_idx > 0, "Missing Reproducing the Calculations section"
    repro_sec = tex[repro_idx:]

    traj = results["trajectory_summary"]
    rswap = results["random_swap_ensemble_summary"]
    exh = results["exhaustive_equilibrium_N4"]
    b_peak = results["binary_peak_N50"]
    e_peak = results["einstein_peak_20_40_60"]
    e_nc = results["einstein_fixed_n_nonconcentration"]
    e_asym = results["einstein_asymmetric_beta24"]
    e_var = results["einstein_symmetric_variance"]
    ch50 = results["exact_swap_chain_N50_T400"]
    ch40 = results["exact_swap_chain_N50_T400_start40"]
    pos_ch = results["positive_temperature_chain_N50_U20_T400"]
    uneq = results["unequal_binary_chains_and_pos_temp"]
    inv_b = results["binary_inversion_boundaries"]
    floors = results["fixed_bijection_tv_floors"]
    cex = results["drift_counterexamples"]
    qgrid = results["count_quotients_grid"]
    total_quotients = qgrid["binary_quotients_checked"] + qgrid["einstein_quotients_checked"]
    inv_pairs = inv_b["pairs_checked_N1_to_12"]

    sc50 = next(r for r in results["table3_scaling"] if r["N"] == 50)
    sc100 = next(r for r in results["table3_scaling"] if r["N"] == 100)
    sc200 = next(r for r in results["table3_scaling"] if r["N"] == 200)
    m1_40 = next(r for r in results["table2_model1_binary"] if r["EA"] == 40)
    m2_20 = next(r for r in results["table2_model2_einstein"] if r["EA"] == 20)

    omega_40_10 = math.comb(50, 40) * math.comb(50, 10)
    tex_omega_40_10 = _fmt_tex_sci2(float(omega_40_10))
    tex_min_ein = _fmt_tex_sci2(float(int(e_peak["min_omega_str"])))
    ein_min_n_top = e_peak["n_a"] + e_peak["min_ea"] - 1
    ein_min_k = e_peak["min_ea"]
    g100_str = f"{results['landau_g_100']:,}".replace(",", "{,}")
    tex_lfreq = _fmt_tex_sci2(results["landau_min_freq"])
    n10_ea6_cnt = f"{math.comb(10, 6) * math.comb(10, 4):,}".replace(",", "{,}")
    n10_mode_cnt = f"{math.comb(10, 5) * math.comb(10, 5):,}".replace(",", "{,}")

    c_drifts = cex["N4_cell_perm_drifts_c0_to_c4"]
    c_drifts_tex = (
        f"{c_drifts[0]:.3f}, {c_drifts[1]:+.3f}, {c_drifts[2]:+.3f}, "
        f"{c_drifts[3]:+.3f}, {c_drifts[4]:.3f}"
    )

    # 1. Sentence-anchored dynamic numerical prose checks (prevents repeated numbers from masking edits)
    numerical_prose: List[Tuple[str, str, str]] = [
        (
            "sec5_ein_min_and_mode",
            sec5,
            f"\\Omega = \\binom{{{ein_min_n_top}}}{{{ein_min_k}}} = {tex_min_ein}$ and "
            f"$S = {e_peak['min_entropy']:.3f}$ (well below the mode $S^* = {e_peak['peak_entropy']:.3f}$",
        ),
        (
            "sec5_partner_cex",
            sec5,
            f"drops $B$'s multiplicity from $2$ to $1$ and joint multiplicity from "
            f"${inv_b['partner_cex_omega_before']}$ to ${inv_b['partner_cex_omega_after']}$",
        ),
        (
            "sec5_ein_sym_cheb_u_n2",
            sec5,
            f"Chebyshev gives $P_\\pi(|E_A - U/2| \\ge 0.2 U) \\le {_fmt_ceil(e_var['cheb_n100_u10000_delta02'], 4)}$",
        ),
        (
            "sec5_ein_beta22_and_u1000",
            sec5,
            f"2\\int_0^{{0.3}} 6u(1-u)\\,du = {e_nc['beta22_limit']:.3f}$ "
            f"(\\textbf{{[Proved]}}; exact finite value ${e_nc['exact_tail_prob']:.4f}$ at $U = 1000$",
        ),
        (
            "sec5_ein_beta24_u1000",
            sec5,
            f"limiting variance ${e_asym['beta24_limit_var_num']}/{e_asym['beta24_limit_var_den']} "
            f"\\approx {e_asym['beta24_limit_var']:.4f}$, and limiting tail "
            f"$\\lim_{{U \\to \\infty}} P_\\pi(|E_A/U - 1/3| \\ge 0.2) = {e_asym['beta24_limit_tail']:.4f}$ "
            f"(\\textbf{{[Proved]}}; exact finite tail ${e_asym['exact_tail_prob']:.4f}$ and variance "
            f"${e_asym['exact_var']:.4f}$ at $U = 1000$",
        ),
        (
            "sec5_m1_40_10_sentence",
            sec5,
            f"multiplies joint multiplicity by ${m1_40['ratio_exact']} \\approx {m1_40['ratio_float']:.2f}$ "
            f"($\\Delta S = {m1_40['delta_S_A_to_B']:+.3f}$)",
        ),
        (
            "sec5_m2_shift_sentence",
            sec5,
            f"\\frac{{{m2_20['ratio_exact'].split('/')[0]}}}{{{m2_20['ratio_exact'].split('/')[1]}}} > 1$, "
            f"shifting the discrete mode by $1$ quantum to $E_A^* = {e_peak['peaks'][0]}$",
        ),
        (
            "sec6_N100_sentence",
            sec6,
            f"At $N = 100$, $p_{{\\mathrm{{start}}}} = {_fmt_tex_sci2(sc100['p_start'])}$ and "
            f"$P_\\pi(|E_A - 50| \\ge 20) = {_fmt_tex_sci2(sc100['tail_prob'])}$",
        ),
        (
            "sec6_N200_sentence",
            sec6,
            f"at $N = 200$, $p_{{\\mathrm{{start}}}} = {_fmt_tex_sci2(sc200['p_start'])}$ and "
            f"the tail drops to ${_fmt_tex_sci2(sc200['tail_prob'])}$",
        ),
        (
            "sec6_landau_sentence",
            sec6,
            f"Landau's function $g(100) = {g100_str}$ (\\textbf{{[Calculated]}} \\cite{{landau1903}}), "
            f"so the start $(50, 0)$ recurs with time frequency at least $g(100)^{{-1}} \\approx {tex_lfreq}$, "
            f"more than twenty orders of magnitude above $p_{{\\mathrm{{start}}}}(50) = {_fmt_tex_sci2(sc50['p_start'])}$",
        ),
        (
            "sec6_point_mass_tv_floor",
            sec6,
            f"by at least $1 - \\pi_{{\\mathrm{{macro}}}}(N/2)$ (${floors['point_mass_tv_floor']:.4f}$ at $N = 50$",
        ),
        (
            "sec6_centered_perm_var_and_tv",
            sec6,
            f"centered cell-permutation variance is ${floors['centered_cell_perm_var']:.4f}$ vs.\\ "
            f"stationary ${floors['stationary_var_v']:.4f}$, and for this $c = 25$ centered cell permutation "
            f"the macrostate distance is $d_{{\\mathrm{{TV}}}} = {floors['centered_cell_perm_tv']:.4f}$",
        ),
        (
            "sec6_sched_avg_ref",
            sec6,
            f"Section~\\ref{{sec:controls}} (${_fmt_tex_sci2(ch50['d_tv_macro'])}$ and "
            f"${_fmt_tex_sci2(ch40['d_tv_macro'])}$)",
        ),
        (
            "sec6_cex_N10_single_swap",
            sec6,
            f"at $N = 10$, $S_{{\\mathrm{{eq}}}} = {cex['N10_s_eq']:.3f} < {cex['N10_s_ea6']:.3f} = S(E_A = 6)$, "
            f"yet swapping one $1$ in $A$ with one $0$ in $B$ moves $E_A : 6 \\to 5$ for "
            f"single-state drift $+{cex['N10_single_swap_6_to_5_drift']:.3f}$",
        ),
        (
            "sec6_cex_N4_single_swap",
            sec6,
            f"at $N = 4$, $S(E_A = 3) = \\ln 16 = {cex['N4_s_ea3']:.3f} < {cex['N4_s_eq']:.3f} = S_{{\\mathrm{{eq}}}}$, "
            f"yet swapping one $0$ in $A$ with one $1$ in $B$ moves $E_A : 3 \\to 4$ for "
            f"single-state drift ${cex['N4_single_swap_3_to_4_drift']:.3f}$",
        ),
        (
            "sec6_cex_N4_cell_perm_drifts",
            sec6,
            f"crossing counts $c = 0, \\dots, 4$ give class-mean drifts ${c_drifts_tex}$",
        ),
        (
            "sec6_cex_N10_arb_bij",
            sec6,
            f"mapping all ${n10_ea6_cnt}$ states of $E_A = 6$ injectively into the ${n10_mode_cnt}$ mode states "
            f"gives class-mean drift $+{cex['N10_above_eq_positive_drift']:.3f}$",
        ),
        (
            "sec6_cex_N4_arb_bij",
            sec6,
            f"with $(4, 0)$ and $(0, 4)$ gives class-mean drift ${cex['N4_below_eq_negative_2swap_drift']:.3f}$",
        ),
        (
            "sec6_asym_boundary_200_100",
            sec6,
            f"mean one-step drift is ${uneq['asym_boundary_200_100_drift_num']}/"
            f"{uneq['asym_boundary_200_100_drift_den']} < 0$ ($A \\to B$) while the one-step "
            f"multiplicity ratio is ${uneq['asym_boundary_200_100_ratio_num']}/"
            f"{uneq['asym_boundary_200_100_ratio_den']} < 1$",
        ),
        (
            "sec6_unequal_2_20_remark",
            sec6,
            f"decreases multiplicity by the exact ratio ${uneq['unequal_2_20_U10_ratio_1_to_0_num']}/"
            f"{uneq['unequal_2_20_U10_ratio_1_to_0_den']} < 1$",
        ),
        (
            "sec6_controls_header_S",
            sec6,
            f"on $N_A = N_B = U = 50$ ($S^* = {b_peak['peak_entropy']:.3f}$, "
            f"$S_{{\\mathrm{{eq}}}} = {b_peak['s_eq_mean']:.3f}$)",
        ),
        (
            "sec6_chain50_dtv_mean_y2",
            sec6,
            f"macrostate law $\\nu_{{400}}$ has numerical $d_{{\\mathrm{{TV}}}}(\\nu_{{400}}, \\pi_{{\\mathrm{{macro}}}}) = "
            f"{_fmt_tex_sci2(ch50['d_tv_macro'])}$, exact mean $\\mathbb{{E}}[E_A(400)] = {ch50['mean_ea']:.3f}$, "
            f"exact second moment $\\mathbb{{E}}[y_{{400}}^2] = {ch50['second_moment_y2']:.4f}$ "
            f"(vs.\\ stationary $v = {ch50['stationary_variance_v']:.4f}$)",
        ),
        (
            "sec6_chain50_cheb_typ_lb_egap",
            sec6,
            f"direct Chebyshev bound $P(|E_A(400) - 25| \\ge 10) \\le {_fmt_ceil(ch50['chebyshev_bound'], 4)}$ "
            f"(numerical tail ${_fmt_tex_sci2(ch50['exact_tail_prob'])}$), meaning at least "
            f"${_fmt_floor(100.0 * ch50['typicality_chebyshev_fraction'], 2)}\\%$ "
            f"(numerical ${100.0 * ch50['typicality_exact_fraction']:.3f}\\%$) of all individual length-$400$ "
            f"reversible swap schedules carry $(50, 0)$ into $|E_A - 25| < 10$; the direct monotone-band "
            f"entropy bound \\eqref{{eq:cheb_entropy_lb}} (with $k_{{0.2}} = {ch50['band_k_boundary']}, "
            f"S({ch50['band_k_boundary']}) = {ch50['band_min_entropy']:.3f}$) yields "
            f"$\\mathbb{{E}}[S(E_A(400))] \\ge {_fmt_floor(ch50['chebyshev_entropy_lower_bound'], 3)}$ "
            f"(proving positive mean drift from both $S_0 = 0$ and $(40, 10)$'s $S_0 = {traj['inter_s_start']:.3f}$ "
            f"without finite-$t$ $d_{{\\mathrm{{TV}}}}$ bounds), while the numerical mean entropy gap satisfies "
            f"$|\\mathbb{{E}}_{{\\nu_{{400}}}}[S] - S_{{\\mathrm{{eq}}}}| = {_fmt_tex_sci2(ch50['entropy_gap'])} "
            f"\\le d_{{\\mathrm{{TV}}}} S^* = {ch50['entropy_gap_bound']:.4f}$",
        ),
        (
            "sec6_chain40_sentence",
            sec6,
            f"Starting from $(40, 10)$ gives numerical $d_{{\\mathrm{{TV}}}}(\\nu_{{400}}, \\pi_{{\\mathrm{{macro}}}}) = "
            f"{_fmt_tex_sci2(ch40['d_tv_macro'])}$ and entropy gap "
            f"${_fmt_tex_sci2(ch40['entropy_gap'])} \\le {ch40['entropy_gap_bound']:.4f}$",
        ),
        (
            "sec6_pos_temp_sentence",
            sec6,
            f"starting at $(18, 2)$ ($\\beta_+^A = +{pos_ch['beta_plus_A_start']:.3f} > 0$, "
            f"$\\beta_+^B = +{pos_ch['beta_plus_B_start']:.3f} > 0$, "
            f"equilibrium $\\mu_A = {int(pos_ch['mu_A'])}$ with "
            f"$\\beta_+^{{\\mathrm{{eq}}}} = +{pos_ch['beta_plus_A_eq']:.3f} > 0$) at $T = 400$ yields "
            f"$\\mathbb{{E}}[E_A(400)] = {pos_ch['mean_ea']:.3f}$, "
            f"$\\mathbb{{E}}[z_{{400}}^2] = {pos_ch['second_moment_z2']:.4f}$ "
            f"(vs.\\ stationary $v_{{20}} = {pos_ch['stationary_variance_v']:.4f}$), numerical "
            f"$d_{{\\mathrm{{TV}}}}(\\nu_{{400}}, \\pi_{{\\mathrm{{macro}}}}) = {_fmt_tex_sci2(pos_ch['d_tv_macro'])}$, "
            f"and mean entropy rising from $S(18) = {pos_ch['s_start']:.3f}$ to ${pos_ch['mean_entropy']:.3f}$ "
            f"(gain $+{pos_ch['mean_entropy_gain']:.3f}$, matching $S_{{\\mathrm{{eq}}}} = {pos_ch['s_eq']:.3f}$). "
            f"Unequal sizes $(N_A, N_B, U) = (30, 50, 20)$ from $(15, 5)$ at $T = 300$ likewise match "
            f"\\eqref{{eq:gen_mean}} ($\\mathbb{{E}}[E_A(300)] = {uneq['unequal_30_50_U20_mean_T300']:.3f}$ "
            f"vs.\\ $\\mu_A = {uneq['unequal_30_50_U20_mu_A']:.1f}$, numerical "
            f"$d_{{\\mathrm{{TV}}}} = {_fmt_tex_sci2(uneq['unequal_30_50_U20_d_tv_T300'])}$)",
        ),
        (
            "sec6_traj_min_sentence",
            sec6,
            f"$S(0) = {traj['min_s_start']:.3f}$ rises to $S(400) = {traj['min_s_final']:.3f}$ "
            f"($E_A(400) = {traj['min_ea_final']}$, $\\Delta S = +{traj['min_delta_s']:.3f}$). "
            f"Applying $h^{{\\mathrm{{rev}}}}$ recovers all $100$ initial bits with exactly "
            f"${traj['reverse_bit_errors']}$ bit errors",
        ),
        (
            "sec6_inter_sentence",
            sec6,
            f"Starting at $S(0) = {traj['inter_s_start']:.3f}$ ($\\Omega = {tex_omega_40_10} \\gg 1$), "
            f"the ensemble rises to $\\bar{{S}}(400) = {traj['inter_s_final']:.3f}$ "
            f"(mean $\\Delta S = +{traj['inter_mean_delta_s']:.3f} \\pm {traj['inter_se_delta_s']:.3f}$)",
        ),
        (
            "sec6_peak_control_sentence",
            sec6,
            f"Mode starts $(25, 25)$ begin at $S(0) = {traj['peak_s_start']:.3f}$, "
            f"end at $\\bar{{S}}(400) = {traj['peak_s_final']:.3f}$ "
            f"(mean $\\Delta S = {traj['peak_mean_delta_s']:+.3f}$), "
            f"and satisfy $\\max \\Delta S = {traj['peak_max_delta_s']:.3f}$",
        ),
        (
            "sec6_unif_control_sentence",
            sec6,
            f"Uniform starts begin at $\\bar{{S}}(0) = {traj['unif_s_start']:.3f}$ and "
            f"end at $\\bar{{S}}(400) = {traj['unif_s_final']:.3f}$ "
            f"(mean $\\Delta S = {traj['unif_mean_delta_s']:+.3f} \\pm {traj['unif_se_delta_s']:.3f}$",
        ),
        (
            "sec6_rswap_t50_sentence",
            sec6,
            f"$t = 50$: ${rswap['empirical_means']['50']:.3f} \\pm {rswap['empirical_ses']['50']:.3f}$ "
            f"vs.\\ exact ${rswap['exact_means']['50']:.3f}$",
        ),
        (
            "sec6_rswap_t100_sentence",
            sec6,
            f"$t = 100$: ${rswap['empirical_means']['100']:.3f} \\pm {rswap['empirical_ses']['100']:.3f}$ "
            f"vs.\\ ${rswap['exact_means']['100']:.3f}$",
        ),
        (
            "sec6_rswap_t200_sentence",
            sec6,
            f"$t = 200$: ${rswap['empirical_means']['200']:.3f} \\pm {rswap['empirical_ses']['200']:.3f}$ "
            f"vs.\\ ${rswap['exact_means']['200']:.3f}$",
        ),
        (
            "sec6_rswap_t400_sentence",
            sec6,
            f"$t = 400$: ${rswap['empirical_means']['400']:.3f} \\pm {rswap['empirical_ses']['400']:.3f}$ "
            f"vs.\\ ${rswap['exact_means']['400']:.3f}$",
        ),
        (
            "sec6_rswap_final_s_sentence",
            sec6,
            f"with mean final entropy ${rswap['mean_final_entropy']:.3f} \\pm {rswap['se_final_entropy']:.3f}$ "
            f"and minimum ${rswap['min_final_entropy']:.3f}$ across all $200$ schedules "
            f"(this minimum equals $S(15) = S(35)$, reflecting at least one schedule landing at or outside "
            f"$|E_A - 25| = 10$; the single-draw tail probability of $|E_A - 25| \\ge 10$ is "
            f"${_fmt_tex_sci2(ch50['exact_tail_prob'])}$, giving a "
            f"${100.0 * (1.0 - (1.0 - ch50['exact_tail_prob']) ** 200):.1f}\\%$ chance",
        ),
        (
            "sec6_exh_N4_sentence",
            sec6,
            f"($\\Omega_{{\\mathrm{{tot}}}} = {exh['omega_tot']}$):}} Applying a $20$-swap bijection to all "
            f"$70$ microstates confirms exact bijectivity, exact zero uniform drift "
            f"($\\mathbb{{E}}[\\Delta S] = {exh['exact_uniform_mean_delta_s']:.6f}$), "
            f"non-increase on all ${exh['peak_microstate_count']}$ mode states "
            f"($\\max \\Delta S = {exh['peak_max_delta_s']:.6f}$ as an implementation check, "
            f"${exh['peak_strict_drops']}$ strict decreases), positive total drift "
            f"$+{exh['non_mode_total_delta_s']:.3f}$ (mean $+{exh['non_mode_mean_delta_s']:.3f}$) "
            f"across all ${exh['non_mode_count']}$ non-mode states "
            f"(direct verification of Corollary~\\ref{{cor:non_mode}}), and "
            f"$\\Delta S = +{exh['min_start_delta_s']:.3f}$ from $(4, 0)$; for this particular schedule, "
            f"the ${exh['intermediate_microstate_count']}$ intermediate states ($E_A \\in \\{{1, 3\\}}$) "
            f"also average $+{exh['intermediate_mean_delta_s']:.3f}$",
        ),
        ("repro_fixtures", repro_sec, f"${results['n_fixtures']}$ deterministic regression fixtures"),
        ("repro_assertions", repro_sec, f"${results['n_tests_passed']}$ pre-stated assertions"),
        ("repro_quotients", repro_sec, f"${total_quotients}$ direct count-quotient checks"),
        ("repro_inv_cnt", repro_sec, f"${inv_pairs}$ inversion-boundary checks"),
    ]
    for name, section_text, snippet in numerical_prose:
        assert snippet in section_text, (
            f"Sentence-anchored numerical prose check failed ({name}): expected {snippet!r}"
        )
    assert len(fixtures) == results["n_fixtures"], "Fixture count mismatch"

    # 2. LaTeX text-presence checks (inequality formulas and provenance tags)
    text_presence: List[Tuple[str, str, str]] = [
        ("txt_sec3_flux_le", sec3, r"|\Flux_B(h)| \le X_B(h)"),
        ("txt_sec5_strict_inv", sec5, r"(N + 1)/2 < E \le N - 1"),
        ("txt_sec5_hf_bin_coldness", sec5, r"&\;\iff\; \beta_+^{\mathrm{bin}}(N_B, E_B) > \beta_-^{\mathrm{bin}}(N_A, E_A)"),
        ("txt_sec5_hf_bin_poly", sec5, r"E_A(N_B - E_B) > (N_A - E_A + 1)(E_B + 1)"),
        ("txt_sec5_hf_bin_thresh", sec5, r"E_A > \frac{(N_A + 1)(U + 1)}{N_A + N_B + 2}"),
        ("txt_sec5_hf_ein_coldness", sec5, r"\beta_+^{\mathrm{Ein}}(N_B, E_B) > \beta_-^{\mathrm{Ein}}(N_A, E_A)"),
        ("txt_sec5_hf_ein_poly", sec5, r"E_A(E_B + N_B) > (E_A + N_A - 1)(E_B + 1)"),
        ("txt_sec5_hf_ein_thresh", sec5, r"E_A > \frac{(N_A - 1)(U + 1)}{N_A + N_B - 2}"),
        ("txt_sec6_p_start", sec6, r"\frac{1}{\binom{2N}{N}} \le (2N + 1)\, 4^{-N}"),
        ("txt_sec6_peak_ge", sec6, r"\binom{2m}{m}^2 \ge \frac{4^N}{(N + 1)^2}"),
        ("txt_sec6_gauss_le", sec6, r"\frac{\Omega_{\mathrm{joint}}(m \pm k)}{\Omega_{\mathrm{joint}}(m)} \le \exp\!\left(-\frac{2k^2}{N}\right)"),
        ("txt_sec6_tail_le", sec6, r"P_{\pi}\bigl(|E_A - N/2| \ge \delta N\bigr) \le N \exp\!\left(-2\delta^2 N\right)"),
        ("txt_sec6_hoeffding", sec6, r"P_\pi(|E_A - N/2| \ge \delta N) \le 2\exp(-2\delta^2 N)"),
        ("txt_sec6_tv_macro", sec6, r"P_{\nu}\bigl(|E_A - N/2| \ge \delta N\bigr) \le N \exp\!\left(-2\delta^2 N\right) + \varepsilon"),
        ("txt_sec6_y2_formula", sec6, r"\mathbb{E}[y_t^2] = v + (y_0^2 - v)\left(1 - \frac{2}{N}\right)^t"),
        ("txt_sec6_cheb_formula", sec6, r"P\bigl(|E_A(t) - N/2| \ge \delta N\bigr) \le \frac{\mathbb{E}[y_t^2]}{\delta^2 N^2}"),
        ("txt_sec6_cheb_ent_lb", sec6, r"\ge \left(1 - \frac{\mathbb{E}[y_t^2]}{\delta^2 N^2}\right) S(k_\delta)"),
        ("txt_sec6_gen_mean", sec6, r"\mathbb{E}[E_A(t) - \mu_A] = \bigl(E_A(0) - \mu_A\bigr)\left(1 - \frac{2}{N_{\mathrm{tot}} - 1}\right)^t"),
        ("txt_sec6_thresh_gap", sec6, r"\theta_A - \mu_A = \frac{N_{\mathrm{tot}}(N_A + 1) + U(N_B - N_A)}{N_{\mathrm{tot}}(N_{\mathrm{tot}} + 2)} \in (0, 1)"),
        ("txt_sec6_drift_tv", sec6, r"\bigl|\mathbb{E}_{\nu}[S] - S_{\mathrm{eq}}\bigr| \le \varepsilon\,(S^* - S_{\min})"),
        ("txt_sec7_tag_proved", sec7_full, "[Proved]"),
        ("txt_sec7_tag_cited", sec7_full, "[Cited]"),
        ("txt_sec7_tag_argued", sec7_full, "[Argued]"),
        ("txt_sec7_tag_calculated", sec7_full, "[Calculated]"),
        ("txt_sec7_tag_model_input", sec7_full, "[Model input]"),
        ("txt_sec7_tag_assumed", sec7_full, "[Assumed]"),
    ]
    for name, section_text, snippet in text_presence:
        assert snippet in section_text, (
            f"LaTeX text-presence check failed ({name}): expected {snippet!r}"
        )

    return len(numerical_prose) + 1, len(text_presence)


def verify_manuscript(paper_path: Path, results_path: Path, fixtures_path: Path) -> Dict[str, int]:
    """Run automated numerical consistency checks and LaTeX text-presence checks against main.tex."""
    tex = paper_path.read_text(encoding="utf-8")
    results = json.loads(results_path.read_text(encoding="utf-8"))
    fixtures = json.loads(fixtures_path.read_text(encoding="utf-8"))

    c1 = check_table1(tex, results)
    c2 = check_table2(tex, results)
    c3 = check_table3(tex, results)
    c4 = check_figure_captions(tex, results)
    c5_num, c5_txt = check_dynamic_prose_and_text_presence(tex, results, fixtures)
    num_total = c1 + c2 + c3 + c4 + c5_num
    return {
        "table1_cells": c1,
        "table2_cells": c2,
        "table3_cells": c3,
        "figure_caption_checks": c4,
        "dynamic_prose_checks": c5_num,
        "numerical_consistency_total": num_total,
        "latex_text_presence_checks": c5_txt,
        "total_checks": num_total + c5_txt,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify main.tex numerical consistency against model outputs.")
    parser.add_argument("--paper", type=Path, required=True, help="Path to main.tex")
    parser.add_argument("--results", type=Path, required=True, help="Path to results.json")
    parser.add_argument("--fixtures", type=Path, required=True, help="Path to fixtures.json")
    args = parser.parse_args()

    summary = verify_manuscript(args.paper, args.results, args.fixtures)
    print(
        "[Calculated] Manuscript consistency verification PASSED: "
        f"{summary['numerical_consistency_total']} numerical checks "
        f"(Table 1: {summary['table1_cells']}, "
        f"Table 2: {summary['table2_cells']}, "
        f"Table 3: {summary['table3_cells']}, "
        f"Figure Captions: {summary['figure_caption_checks']}, "
        f"Sentence-Anchored Prose: {summary['dynamic_prose_checks']}) + "
        f"{summary['latex_text_presence_checks']} LaTeX text-presence checks "
        f"= {summary['total_checks']} total."
    )


if __name__ == "__main__":
    main()
