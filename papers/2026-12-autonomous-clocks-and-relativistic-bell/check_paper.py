"""Automated LaTeX-to-code lockstep checker for Autonomous Clocks, Charged Trajectories, and Relativistic Bell Violation.

Parses main.tex tables and key numerical displays directly and verifies strict relative-tolerance
agreement (abs_tol=0.0 on all nonzero values) and inequality directions against model/results.json.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_tex(tex: str, calc: dict) -> list[str]:
    errors: list[str] = []

    def require_once(needle: str, desc: str) -> None:
        cnt = tex.count(needle)
        if cnt != 1:
            errors.append(f"Expected {desc} exactly once, found {cnt}: {needle!r}")

    def parse_sci(token: str) -> float:
        tok = token.strip().replace("$", "").replace(",", "").replace("{", "").replace("}", "")
        m = re.fullmatch(r"([+-]?[0-9.]+)\\times\s*10\^([+-]?[0-9]+)", tok)
        if m:
            return float(m.group(1)) * (10.0 ** int(m.group(2)))
        return float(tok)

    def check_rel(label: str, tex_val: float, calc_val: float, rel: float = 2e-3) -> None:
        if calc_val == 0.0:
            if abs(tex_val) > 1e-12:
                errors.append(f"Mismatch [{label}]: main.tex={tex_val} vs computed=0")
            return
        if not math.isclose(tex_val, calc_val, rel_tol=rel, abs_tol=0.0):
            errors.append(f"Mismatch [{label}]: main.tex={tex_val} vs computed={calc_val} (rel>{rel})")

    # 1. Table 1 (Summary table): verify structure and headline numbers
    m_tab1 = re.search(r"\\label\{tab:summary\}.*?\\begin\{tabular\}.*?\\midrule(.*?)\\bottomrule", tex, re.S)
    if not m_tab1:
        errors.append("Could not parse tab:summary")
    else:
        t1 = m_tab1.group(1)
        rows1 = [ln.strip() for ln in t1.splitlines() if "&" in ln]
        if len(rows1) != 8:
            errors.append(f"Expected 8 summary rows in tab:summary, found {len(rows1)}")
        for needle in (r"2.2195>\frac{43}{20}", r"2.1525>\frac{43}{20}", r"2.1230>\frac{21}{10}", r"1.1466<2", r"0.5626>\frac{1}{2}", r"1.161\times 10^{-4}", r"17{,}731", r"-4.0001"):
            if needle not in t1:
                errors.append(f"Missing summary value in tab:summary: {needle}")
        # Verify canonical provenance tags only (no shortened variants)
        for forbidden_tag in (r"\texttt{[Model input]}", r"\texttt{[Derived bound]}"):
            if forbidden_tag in t1:
                errors.append(f"Non-canonical provenance tag in tab:summary: {forbidden_tag}")

    # 2. Benchmark radiation & visibility bounds
    rb = calc["radiation_bounds"]
    require_once(r"\E[N_{\mathrm{ph}}(T)] &\le \frac{\pi}{128} \approx 0.024544 < \frac{1}{32}", "photon number benchmark")
    check_rel("E[N_ph]", 0.024544, rb["expected_number_bound"], rel=1e-4)
    assert rb["expected_number_bound"] < 1.0 / 32.0
    require_once(r"\E[H_{\mathrm{light}}(T)] &\le \frac{\pi}{64} \approx 0.049087 < \frac{1}{16}", "light energy benchmark")
    check_rel("E[H_light]", 0.049087, rb["expected_energy_bound"], rel=1e-4)
    assert rb["expected_energy_bound"] < 1.0 / 16.0
    require_once(r"\abs{U_{\mathrm{pair}}} &\le \frac{1}{16384\pi} \approx 1.9428 \times 10^{-5}", "longitudinal pair benchmark")
    check_rel("|U_pair|", 1.9428e-5, rb["longitudinal_push_bound"], rel=1e-3)
    require_once(r"\abs{1 - K(T)} &\le \frac{1}{2048} + \frac{\pi}{64} \approx 0.049576 < \frac{1}{16}", "coherence deviation benchmark")
    check_rel("|1-K|", 0.049576, rb["coherence_deviation_bound"], rel=1e-4)
    assert rb["coherence_deviation_bound"] < 1.0 / 16.0

    # 3. Coupled autonomous clock expm convergence in Theorem 3 proof
    cc = calc["coupled_clock_expm"]
    require_once("$0.1820$ to $0.1316$ to $0.0827$", "coupled expm convergence numbers")
    check_rel("coupled_n12", 0.1820, cc[0]["l2_error_vs_ideal"], rel=2e-3)
    check_rel("coupled_n24", 0.1316, cc[1]["l2_error_vs_ideal"], rel=2e-3)
    check_rel("coupled_n48", 0.0827, cc[2]["l2_error_vs_ideal"], rel=2e-3)

    # 4. Table 2: Finite Fourier clock sweep (exact 2/n) & massive limit (including Ward residuals!)
    clock_by_n = {row["n"]: row for row in calc["clock_sweep"]}
    mass_by_m = {int(round(row["m"])): row for row in calc["mass_convergence"]}
    m_tab2 = re.search(r"\\label\{tab:clock_energy\}.*?\\begin\{tabular\}.*?\\midrule(.*?)\\bottomrule", tex, re.S)
    if not m_tab2:
        errors.append("Could not parse tab:clock_energy")
    else:
        rows2 = [ln.strip() for ln in m_tab2.group(1).splitlines() if "&" in ln]
        if len(rows2) != 6:
            errors.append(f"Expected 6 data rows in tab:clock_energy, found {len(rows2)}")
        seen_n: set[int] = set()
        seen_m: set[int] = set()
        for ln in rows2:
            cells = [c.strip().rstrip(r"\\").strip() for c in ln.split("&")]
            n = int(cells[0])
            if n in seen_n:
                errors.append(f"Duplicate n={n} in tab:clock_energy")
            seen_n.add(n)
            row_c = clock_by_n[n]
            check_rel(f"clock_E_hand(n={n})", float(cells[1]), row_c["launch_energy_per_hand"], rel=1e-4)
            check_rel(f"clock_4E(n={n})", float(cells[2]), row_c["launch_energy_4_hands"], rel=1e-4)
            check_rel(f"clock_exact_MSE(n={n})", float(cells[3]), row_c["exact_max_mse"], rel=1e-5)
            check_rel(f"clock_4/n(n={n})", float(cells[4]), row_c["bound_4_over_n"], rel=2e-3)
            if len(cells) >= 9:
                m_str = cells[5].replace("$", "").strip()
                m_val = 10 if m_str == "10" else int(round(10 ** int(m_str.split("^")[1].strip("{}"))))
                if m_val in seen_m:
                    errors.append(f"Duplicate m={m_val} in tab:clock_energy")
                seen_m.add(m_val)
                row_m = mass_by_m[m_val]
                check_rel(f"mass_dE(m={m_val})", parse_sci(cells[6]), row_m["energy_error"], rel=3e-3)
                check_rel(f"mass_dJ(m={m_val})", parse_sci(cells[7]), row_m["current_error"], rel=3e-3)
                check_rel(f"mass_ward(m={m_val})", parse_sci(cells[8]), row_m["ward_residual"], rel=6e-2)
        if seen_n != {4, 8, 16, 32, 64, 128}:
            errors.append(f"Unexpected n set in tab:clock_energy: {seen_n}")
        if seen_m != {10, 100, 1000, 10000}:
            errors.append(f"Unexpected m set in tab:clock_energy: {seen_m}")
        eb = calc["energy_budget_n32"]
        check_rel("em_budget", 9.714e-5, eb["em_budget_5_over_16384_pi"], rel=2e-3)
        check_rel("spectral_lower_m12", -4.0001, eb["spectral_lower_bound"], rel=1e-4)
        check_rel("total_upper_n32", 19.5101, eb["total_upper_budget"], rel=1e-4)
        if r"9.714\times 10^{-5}" not in m_tab2.group(1) or "-4.0001" not in m_tab2.group(1) or "19.5101" not in m_tab2.group(1):
            errors.append("Missing energy budget/lower bound entries in tab:clock_energy")

    # 5. Phase-corrected normal-line calibration & spacelike commutator
    nl = calc["normal_line"]
    require_once("0.9998847 < 0.9999041", "normal-line vs continuum ordering")
    check_rel("normal_G2_upper", 0.9998847, nl["normal_line_G2_upper_bound"], rel=1e-6)
    check_rel("cont_vis_lower", 0.9999041, nl["continuum_visibility_lower"], rel=1e-6)
    assert nl["normal_line_G2_upper_bound"] < nl["continuum_visibility_lower"]
    require_once(r"G_* \approx 1.31148", "phase-corrected calibrated G_star")
    check_rel("G_star", 1.31148, nl["calibrated_G_star_for_cont_lower"], rel=1e-4)
    require_once(r"5.13 \times 10^{-10}", "quadrature diff K_hi")
    check_rel("quad_diff_K_hi", 5.13e-10, nl["quad_diff_K_hi_16_vs_24"], rel=1e-2)
    require_once(r"1.251\times 10^{-6}", "commutator center value")
    check_rel("comm_center", 1.251e-6, calc["commutator_G_star_center"], rel=2e-3)
    require_once(r"6.758\times 10^{-7}", "commutator edge value")
    check_rel("comm_edge", 6.758e-7, calc["commutator_G_star_edge"], rel=2e-3)
    assert calc["commutator_G_star_center"] > 0.0 and calc["commutator_G_star_edge"] > 0.0
    if r"\abs{G} \le 2" in tex:
        errors.append("Forbidden negative-coupling domain |G| <= 2 found in main.tex")

    # 6. Table 3 (Scheduled Bell voyage): verify every turn window and parameter against model
    m_tab3 = re.search(r"\\label\{tab:voyage\}.*?\\begin\{tabular\}.*?\\midrule(.*?)\\bottomrule", tex, re.S)
    if not m_tab3:
        errors.append("Could not parse tab:voyage")
    else:
        rows3 = [ln.strip() for ln in m_tab3.group(1).splitlines() if "&" in ln]
        expected_windows = [
            ("-1", "0"), ("0", "16"), ("16", "17"), ("17", "18"), ("18", "19"),
            ("19", "20"), ("20", "36"), ("36", "37"), ("37", "57"),
        ]
        if len(rows3) != len(expected_windows):
            errors.append(f"Expected {len(expected_windows)} schedule rows in tab:voyage, found {len(rows3)}")
        else:
            for idx, (ln, (t_a, t_b)) in enumerate(zip(rows3, expected_windows)):
                m_w = re.search(r"\$(-?[0-9]+)\$\s*to\s*\$([0-9]+)\$", ln)
                if not m_w or (m_w.group(1), m_w.group(2)) != (t_a, t_b):
                    errors.append(f"Row {idx} turn window mismatch in tab:voyage: expected {t_a} to {t_b}, got {ln!r}")
            t3_body = m_tab3.group(1)
            for req in (r"X_L = -16d", r"X_R = +16d", r"\eta = \frac{9}{10}", r"\delta = \frac{1}{100}"):
                if req not in t3_body:
                    errors.append(f"Missing required circuit parameter in tab:voyage: {req}")

    bs = calc["bell_scores"]
    require_once(r"(4d)^2 - (32d)^2 = -1008 d^2 < 0", "Theorem 7(a) spacelike interval bound")
    require_once(r"\Delta s^2 \le -1008\,d^2 < 0", "Figure 2 spacelike interval annotation")
    require_once(r"(T_q \psi)(p, m) := \psi(p + q, m)\,\mathbf{1}_{S}(p + q, m)", "Theorem 2(c) forward-shift probe definition")
    require_once(r"B_{8w}(x), B_{8w}(y) \le R$ on both inputs", "Abstract two-input tail hypothesis")
    check_rel("max_s2", -1008.0, calc["boosts"]["plus_3_5"]["max_interval_sq_in_d2"], rel=1e-9)
    check_rel("boost_gap", 19.0, calc["boosts"]["plus_3_5"]["strict_gap_turns"], rel=1e-9)

    require_once(r"S_{\mathrm{obs}} \ge 2.1230 > 21/10", "downward-rounded uncalibrated Bell score")
    assert bs["uncalibrated_floor_91_100"]["S_observed"] >= 2.1230 and bs["uncalibrated_floor_91_100"]["S_observed"] > 2.1
    require_once(r"\approx 2.12308", "uncalibrated Bell score approx value")
    check_rel("S_uncal_exact", 2.12308, bs["uncalibrated_floor_91_100"]["S_observed"], rel=1e-4)

    require_once(r"S_{\mathrm{obs}} \ge 2.1525 > 43/20", "downward-rounded guarded sample Bell score")
    assert bs["worst_packet_15_16"]["S_observed"] >= 2.1525 and bs["worst_packet_15_16"]["S_observed"] > 2.15
    require_once(r"\approx 2.15258", "guarded Bell score approx value")
    check_rel("S_15_16_exact", 2.15258, bs["worst_packet_15_16"]["S_observed"], rel=1e-4)

    require_once(r"S_{\mathrm{obs}} \ge 2.2195 > 43/20", "downward-rounded calibrated Bell score")
    assert bs["calibrated_cont_lower"]["S_observed"] >= 2.2195
    check_rel("S_table_exact", bs["calibrated_cont_lower"]["S_observed"], calc["chsh_from_table"], rel=1e-12)
    require_once(r"\eta_{\mathrm{crit}} \approx 0.8483", "critical efficiency")
    check_rel("eta_crit", 0.8483, bs["calibrated_cont_lower"]["eta_critical"], rel=2e-4)

    require_once(r"S_{\mathrm{obs}} \approx 1.1466 < 2", "retained orthogonal copy collapse")
    check_rel("S_V0", 1.1466, bs["retained_copy_V0"]["S_observed"], rel=2e-4)
    assert bs["retained_copy_V0"]["S_observed"] < 2.0

    # 7. Half-tick carrier leakage & optical ring
    require_once(r"2.4414\times 10^{-4}", "n=64 half-tick floor")
    check_rel("floor_64", 2.4414e-4, calc["half_tick_floor_64"], rel=1e-3)
    require_once(r"2.4429\times 10^{-4}", "n=64 antipodal prob")
    check_rel("min_64", 2.4429e-4, calc["half_tick_min_64"], rel=1e-3)
    assert calc["half_tick_min_64"] >= calc["half_tick_floor_64"]

    sm = calc["single_mode_64_81"]
    require_once(r"\mathbf{64/81}", "single-mode 64/81 click")
    check_rel("single_64_81", 64.0 / 81.0, sm["p_click_minus_chart"], rel=1e-12)
    require_once(r"\approx 0.56257 > 1/2", "single-mode noisy gap")
    check_rel("single_noisy_gap", 0.56257, sm["noisy_gap"], rel=2e-4)
    assert sm["noisy_gap"] > 0.5

    ch = calc["chebyshev_31_quotients"]
    require_once(r"72{,}010{,}600{,}134{,}783{,}751 \approx 7.201\times 10^{16}", "T_30(2) exact integer and approx")
    check_rel("T_30_2", 7.201e16, ch["T_n"], rel=1e-3)
    require_once(r"7.999\times 10^{-7} < 4.196\times 10^{-4} < 1/2000", "31-mode Chebyshev quotients")
    check_rel("cheb_exact", 7.999e-7, ch["exact_meeting_quotient"], rel=1e-3)
    check_rel("cheb_elem", 4.196e-4, ch["elementary_quotient"], rel=1e-3)
    assert ch["exact_meeting_quotient"] < ch["elementary_quotient"] < 1.0 / 2000.0

    # 8. Table 4: Smooth-bump early hiding (sampled + certified bound) & half-tick sweep & bandwidth bound
    trunc_by_m = {row["n_modes"]: row for row in calc["early_hiding"]["truncations"]}
    ht_by_n = {row["n"]: row for row in calc["half_tick_sweep"]}
    m_tab4 = re.search(r"\\label\{tab:obstructions\}.*?\\begin\{tabular\}.*?\\midrule(.*?)\\bottomrule", tex, re.S)
    if not m_tab4:
        errors.append("Could not parse tab:obstructions")
    else:
        rows4 = [ln.strip() for ln in m_tab4.group(1).splitlines() if "&" in ln]
        if len(rows4) != 5:
            errors.append(f"Expected 5 data rows in tab:obstructions, found {len(rows4)}")
        seen_m4: set[int] = set()
        seen_n4: set[int] = set()
        for idx, ln in enumerate(rows4):
            cells = [c.strip().rstrip(r"\\").strip() for c in ln.split("&")]
            if idx < 4:
                m_val = int(cells[0])
                seen_m4.add(m_val)
                tr = trunc_by_m[m_val]
                check_rel(f"bump_H(m={m_val})", float(cells[1]), tr["mean_energy_state"], rel=2e-3)
                check_rel(f"bump_H2(m={m_val})", float(cells[2]), tr["second_moment_state"], rel=2e-3)
                check_rel(f"bump_sampled(m={m_val})", parse_sci(cells[3]), tr["sampled_max_early_diff"], rel=3e-3)
                check_rel(f"bump_lip(m={m_val})", parse_sci(cells[4]), tr["lipschitz_upper_bound_f64"], rel=3e-3)
                check_rel(f"bump_B05(m={m_val})", parse_sci(cells[5]), tr["exp_tail_norm_alpha_0_5"], rel=3e-3)
                n_val = int(cells[6])
                seen_n4.add(n_val)
                ht = ht_by_n[n_val]
                check_rel(f"ht_floor(n={n_val})", parse_sci(cells[7]), ht["floor_1_over_n2"], rel=3e-3)
                check_rel(f"ht_min(n={n_val})", parse_sci(cells[8]), ht["min_prob_at_half_tick"], rel=3e-3)
            else:
                m_bw = re.search(r"\$n=([0-9]+)\$,\s*\$d=([0-9.]+\\times\s*10\^\{-?[0-9]+\})\$", cells[0])
                if not m_bw:
                    errors.append(f"Could not parse propagation bound cell in tab:obstructions: {cells[0]}")
                else:
                    check_rel("bw_n", int(m_bw.group(1)), calc["bandwidth_bound_ref"]["n_steps"], rel=1e-9)
                    check_rel("bw_d", parse_sci(m_bw.group(2)), calc["bandwidth_bound_ref"]["early_threshold_d"], rel=2e-3)
                n_val = int(cells[-3])
                seen_n4.add(n_val)
                ht128 = ht_by_n[128]
                check_rel("ht_floor(n=128)", parse_sci(cells[-2]), ht128["floor_1_over_n2"], rel=3e-3)
                check_rel("ht_min(n=128)", parse_sci(cells[-1]), ht128["min_prob_at_half_tick"], rel=3e-3)
        if seen_m4 != {6, 12, 24, 48} or seen_n4 != {8, 16, 32, 64, 128}:
            errors.append(f"Unexpected index sets in tab:obstructions: m={seen_m4}, n={seen_n4}")

    # 9. Noisy early-hiding pulse contrast (appears in Theorem 12(c) and its proof)
    require_once("this exceeds $0.78498 > 3/4$", "noisy contrast > 3/4 in Theorem 12(c)")
    check_rel("noisy_contrast", 0.78498, calc["early_hiding"]["noisy_window_lower_bound"], rel=1e-5)

    # 10. Provenance tags and style check
    for tag in (r"\texttt{[Calculated]}", r"\texttt{[Model input", r"\texttt{[Assumed]}"):
        if tag not in tex:
            errors.append(f"Missing provenance tag {tag}")
    if "\u2014" in tex:
        errors.append("Forbidden Unicode em dash found in main.tex")

    return errors


def main() -> None:
    tex_path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "main.tex"
    res_path = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else ROOT / "model" / "results.json"
    tex = tex_path.read_text(encoding="utf-8")
    calc = json.loads(res_path.read_text(encoding="utf-8"))["[Calculated]"]
    errors = check_tex(tex, calc)
    if errors:
        for err in errors:
            print("FAIL:", err, file=sys.stderr)
        raise SystemExit(f"check_paper.py FAILED with {len(errors)} error(s).")
    print("[Calculated] check_paper.py PASSED: all 4 tables, bounds, tolerances, and provenance tags match model/results.json.")


if __name__ == "__main__":
    main()
