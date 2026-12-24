#!/usr/bin/env python3
"""Automated LaTeX-to-code lockstep checker for:
'Light Modes, Identical Electrons, and Finite Preparation in Charged Exchange Dynamics'.

Parses main.tex directly and verifies all displayed numerical cells across Tables 2
through 9 (both fixed-decimal and scientific-notation strings at displayed precision),
short-time ratios inside Table 4's caption, derived prose values, and targeted
equation/inequality substrings against model/fixtures.json.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

if not __debug__ or sys.flags.optimize:
    raise SystemExit("Refusing optimized run (-O / PYTHONOPTIMIZE).")


def extract_table_block(tex: str, label: str) -> str:
    m = re.search(rf"\\label\{{{re.escape(label)}\}}(.*?)\\end\{{table\}}", tex, re.S)
    if not m:
        raise AssertionError(f"Could not locate table with \\label{{{label}}}")
    return m.group(1)


def extract_full_table_env(tex: str, label: str) -> str:
    m = re.search(rf"\\begin\{{table\}}[^\n]*\n(?:(?!\\end\{{table\}}).)*?\\label\{{{re.escape(label)}\}}.*?\\end\{{table\}}", tex, re.S)
    if not m:
        raise AssertionError(f"Could not locate full table environment for \\label{{{label}}}")
    return m.group(0)


def parse_tabular_rows(block: str) -> list[list[str]]:
    rows = []
    for line in block.splitlines():
        s = line.strip()
        if "&" not in s or s.startswith("%") or "\\multicolumn" in s:
            continue
        if any(
            tok in s
            for tok in (
                "\\theta",
                "Grid $N$",
                "$N$ & $M$",
                "Vacancy shear",
                "$b$ &",
                "$t$ &",
                "$w$ &",
                "$N$ & Sites",
            )
        ):
            continue
        s = re.sub(r"\\\\.*$", "", s).strip()
        cells = [c.strip() for c in s.split("&")]
        rows.append(cells)
    return rows


def check_exact_str(got: str, expected: float, decimals: int, ctx: str) -> None:
    s = got.replace("$", "").strip()
    exp_str = f"{expected:.{decimals}f}"
    if s != exp_str:
        raise AssertionError(f"Rounding/value mismatch at {ctx}: TeX has {s!r}, expected {exp_str!r}")


def check_sci_str(got: str, expected: float, decimals: int, ctx: str) -> None:
    """Exact formatted string check for TeX scientific notation such as $3.95\\times 10^{-30}$."""
    s = got.strip()
    mant_str, exp_str = f"{expected:.{decimals}e}".split("e")
    exp_int = int(exp_str)
    if decimals == 0 and mant_str == "1":
        exp_tex = f"$1\\times 10^{{{exp_int}}}$"
    else:
        exp_tex = f"${mant_str}\\times 10^{{{exp_int}}}$"
    if s != exp_tex:
        raise AssertionError(f"Scientific notation mismatch at {ctx}: TeX has {s!r}, expected {exp_tex!r}")


def check_interval_str(got: str, lo: float, hi: float, decimals: int, ctx: str) -> None:
    s = got.replace("$", "").strip()
    exp_str = f"[{lo:.{decimals}f},{hi:.{decimals}f}]"
    if s != exp_str:
        raise AssertionError(f"Interval mismatch at {ctx}: TeX has {s!r}, expected {exp_str!r}")


def verify(tex_path: Path, fixtures_path: Path) -> dict[str, int]:
    tex = tex_path.read_text(encoding="utf-8")
    fx = json.loads(fixtures_path.read_text(encoding="utf-8"))
    checks = 0

    # 1. Table tab:part1-spec (pulse spectrum + Lienard power + box modes)
    t1 = parse_tabular_rows(extract_table_block(tex, "tab:part1-spec"))
    assert len(t1) == 5, f"Expected 5 rows in tab:part1-spec, got {len(t1)}"
    pulse = fx["part1_pulse"]["table"]
    lien = fx["part1_lienard_box"]["lienard_rows"]
    box = fx["part1_lienard_box"]["box_rows"]
    for i in range(4):
        assert t1[i][0] == f"${pulse[i]['theta_deg']}^\\circ$", f"Angle row mismatch at {i}: {t1[i][0]}"
        check_exact_str(t1[i][1], pulse[i]["s_1"], 6, f"tab:part1-spec row {i} s=1")
        check_exact_str(t1[i][2], pulse[i]["s_3_2"], 6, f"tab:part1-spec row {i} s=3/2")
        checks += 3
    for i in range(5):
        check_exact_str(t1[i][3], lien[i]["beta"], 1, f"tab:part1-spec row {i} beta")
        check_exact_str(t1[i][4], lien[i]["exact_dimless_power"], 6, f"tab:part1-spec row {i} P_dimless")
        check_exact_str(t1[i][5], lien[i]["larmor_ratio"], 6, f"tab:part1-spec row {i} Larmor ratio")
        checks += 3
    for i in range(4):
        assert int(t1[i][6]) == box[i]["L"], f"Box L mismatch at {i}"
        check_exact_str(t1[i][7], box[i]["modes_per_volume"], 6, f"tab:part1-spec row {i} box density")
        checks += 2
    assert t1[4][6] == r"$\infty$", f"Continuum box label mismatch: {t1[4][6]!r}"
    check_exact_str(t1[4][7], fx["part1_lienard_box"]["box_continuum_density"], 6, "tab:part1-spec continuum box")
    checks += 2

    # 2. Table tab:part1-free (3-state free book H_b)
    t2 = parse_tabular_rows(extract_table_block(tex, "tab:part1-free"))
    fb = fx["part1_free_book"]["rows"]
    assert len(t2) == len(fb) == 4
    for i, r in enumerate(fb):
        check_exact_str(t2[i][0], r["b"], 1, f"tab:part1-free row {i} b")
        check_exact_str(t2[i][1], r["transfer_rate_over_t2"], 6, f"tab:part1-free row {i} transfer")
        check_exact_str(t2[i][2], r["photon_rate_over_t2"], 6, f"tab:part1-free row {i} photon")
        check_exact_str(t2[i][3], r["exact_photon_limit"], 6, f"tab:part1-free row {i} exact")
        checks += 4

    # 3. Table tab:part2-box24 (24-page book evolution + caption-scoped short-time ratios)
    t3_full = extract_full_table_env(tex, "tab:part2-box24")
    t3 = parse_tabular_rows(extract_table_block(tex, "tab:part2-box24"))
    b24 = fx["part2_box24"]["table_rows"]
    assert len(t3) == len(b24) == 5
    for i, r in enumerate(b24):
        check_exact_str(t3[i][0], r["t"], 2, f"tab:part2-box24 row {i} t")
        check_exact_str(t3[i][1], r["D_sq"], 6, f"tab:part2-box24 row {i} D_sq")
        check_exact_str(t3[i][2], r["P_par_minus"], 6, f"tab:part2-box24 row {i} P_-")
        check_exact_str(t3[i][3], r["P_opp_minus"], 6, f"tab:part2-box24 row {i} P_opp")
        check_exact_str(t3[i][4], r["P_par_plus"], 6, f"tab:part2-box24 row {i} P_+")
        check_exact_str(t3[i][5], r["P_emit_minus"], 6, f"tab:part2-box24 row {i} emit")
        checks += 6
    st = fx["part2_box24"]["short_time_ratios"]
    for lbl, key in [
        (r"P_{+,\parallel}/t^2=", "P_par_plus_over_t2"),
        (r"P_{\pm,\perp}/t^2=", "P_opp_over_t2"),
        (r"P_{\rm emit,+}/t^2=", "P_emit_plus_over_t2"),
        (r"P_{\rm emit,-}/t^2=", "P_emit_minus_over_t2"),
    ]:
        exp_frag = f"{lbl}{st[key]:.6f}"
        if exp_frag not in t3_full:
            raise AssertionError(f"Short-time ratio mismatch inside Table 4 caption: expected {exp_frag!r}")
        checks += 1

    # 4. Table tab:part2-mix (two-writing mixture P = 2wI)
    t4 = parse_tabular_rows(extract_table_block(tex, "tab:part2-mix"))
    mx = fx["part2_box24"]["mixture_rows"]
    assert len(t4) == len(mx) == 6
    for i, r in enumerate(mx):
        check_exact_str(t4[i][0], r["w"], 2, f"tab:part2-mix row {i} w")
        check_exact_str(t4[i][1], r["init_page0_prob"], 6, f"tab:part2-mix row {i} p0")
        check_exact_str(t4[i][2], r["init_page1_prob"], 6, f"tab:part2-mix row {i} p1")
        check_exact_str(t4[i][3], r["P_coinc"], 6, f"tab:part2-mix row {i} P_coinc")
        check_exact_str(t4[i][4], r["ratio_over_I"], 6, f"tab:part2-mix row {i} ratio")
        checks += 5

    # 5. Table tab:part2-rank (exact formatted decimal and scientific-notation strings)
    t5 = parse_tabular_rows(extract_table_block(tex, "tab:part2-rank"))
    vs = fx["part2_vacancy_rank"]["vacancy_shear"]
    rk = fx["part2_vacancy_rank"]["rank_one_silent_pair"]
    assert len(t5) == 5
    # Verify Table 6 descriptive labels (modes, pairs, and exposure durations) against fixture
    assert "$n=2$ antisym, $(0,1)$" in t5[0][0] and "$n=2$ sym, $(0,1)$" in t5[1][0]
    assert "$n=4$" in t5[2][0] and "2 modes" in t5[2][0] and "+vacant" in t5[3][0]
    assert "$P_2(t=1)$" in t5[0][2] and "U(1)" in t5[1][2]
    assert f"$t={rk['t_small']:.2f}$" in t5[2][2] and f"$t={rk['t_small']:.2f}$" in t5[3][2]
    assert "Singlet $P_2(t=1)$" in t5[4][2]
    checks += 5
    check_exact_str(t5[0][1], vs["n2_antisym_excess_01"], 6, "tab:part2-rank n2 antisym")
    check_exact_str(t5[1][1], vs["n2_sym_excess_01"], 6, "tab:part2-rank n2 sym")
    check_exact_str(t5[2][1], vs["n4_eps_eps_2modes_excess"], 6, "tab:part2-rank n4 2modes")
    check_exact_str(t5[3][1], vs["n4_eps_eps_with_vacant_excess"], 6, "tab:part2-rank n4 vacant")
    check_sci_str(t5[0][3], rk["rank1_dark_P2_at_t1"], 2, "tab:part2-rank rank1 dark t=1 P2")
    check_exact_str(t5[0][4], rk["fullrank_dark_P2_at_t1"], 6, "tab:part2-rank fullrank dark t=1 P2")
    check_sci_str(t5[1][3], rk["rank1_dark_state_drift_at_t1"], 2, "tab:part2-rank rank1 dark t=1 drift")
    check_exact_str(t5[1][4], rk["fullrank_dark_state_drift_at_t1"], 6, "tab:part2-rank fullrank dark t=1 drift")
    check_sci_str(t5[2][3], rk["rank1_dark_P2_over_t4"], 2, "tab:part2-rank rank1 dark rate")
    check_exact_str(t5[2][4], rk["fullrank_dark_P2_over_t4"], 6, "tab:part2-rank fullrank dark rate")
    check_exact_str(t5[3][3], rk["rank1_bright_P2_over_t4"], 6, "tab:part2-rank rank1 bright")
    check_exact_str(t5[3][4], rk["fullrank_bright_P2_over_t4"], 6, "tab:part2-rank fullrank bright")
    check_sci_str(t5[4][3], rk["rank1_singlet_P2_at_t1"], 2, "tab:part2-rank rank1 singlet")
    check_sci_str(t5[4][4], rk["fullrank_singlet_P2_at_t1"], 2, "tab:part2-rank fullrank singlet")
    checks += 14

    # 6. Table tab:part3-sim (exact string checks including scientific-notation cells)
    t6 = parse_tabular_rows(extract_table_block(tex, "tab:part3-sim"))
    ap = fx["part3_aperture"]["grid_rows"]
    cp = fx["part3_simulations"]["coupled_axial_rows"]
    s3 = fx["part3_simulations"]["sim3d_taper_rows"]
    assert len(t6) == 5 + 2 + 2
    for i, r in enumerate(ap):
        assert int(t6[i][0]) == r["N"]
        check_exact_str(t6[i][1], r["taper_accept_prob"], 6, f"tab:part3-sim ap {i} taper acc")
        check_exact_str(t6[i][2], r["taper_slab_overlap"], 6, f"tab:part3-sim ap {i} taper ov")
        check_exact_str(t6[i][3], r["screen_accept_prob"], 6, f"tab:part3-sim ap {i} screen acc")
        check_exact_str(t6[i][4], r["screen_slab_overlap"], 6, f"tab:part3-sim ap {i} screen ov")
        checks += 5
    for i, r in enumerate(cp):
        row = t6[5 + i]
        assert int(row[0]) == r["N"]
        check_exact_str(row[1], r["orig_meter_prob"], 6, f"tab:part3-sim coupled {i} orig")
        check_exact_str(row[2], r["ord_meter_prob"], 6, f"tab:part3-sim coupled {i} ord")
        if r["div_meter_prob"] == 0.0:
            check_exact_str(row[3], 0.0, 6, f"tab:part3-sim coupled {i} div")
        else:
            check_sci_str(row[3], r["div_meter_prob"], 0, f"tab:part3-sim coupled {i} div")
        check_sci_str(row[4], r["orig_emitted_light_prob"], 3, f"tab:part3-sim coupled {i} light")
        checks += 5
    for i, r in enumerate(s3):
        row = t6[7 + i]
        assert int(row[0]) == r["N"]
        check_exact_str(row[1], r["original_hit"], 6, f"tab:part3-sim 3d {i} orig")
        check_exact_str(row[2], r["ordered_hit"], 6, f"tab:part3-sim 3d {i} ord")
        check_exact_str(row[3], r["divided_hit"], 6, f"tab:part3-sim 3d {i} div")
        check_exact_str(row[4], r["div_minus_ord"], 6, f"tab:part3-sim 3d {i} diff")
        checks += 5

    # 7. Table tab:part3-ctrl (exact integer controller, calibrated +-1 range, 6300-launch tree)
    t7_block = extract_table_block(tex, "tab:part3-ctrl")
    t7 = parse_tabular_rows(t7_block)
    ct = fx["part3_controller_tree"]["controller_rows"]
    dc = fx["part3_controller_tree"]["decision_6300"]
    assert len(t7) == 3
    for i in range(3):
        r = ct[i]
        assert int(t7[i][0]) == r["N"]
        assert int(t7[i][1]) == r["sites_checked"]
        check_interval_str(t7[i][2], r["min_out_over_a"], r["max_out_over_a"], 6, f"tab:part3-ctrl {i} exact")
        check_interval_str(t7[i][3], r["cal_min_out_over_a"], r["cal_max_out_over_a"], 6, f"tab:part3-ctrl {i} cal")
        checks += 4
    r128 = ct[3]
    row128_frag = f"128 & 1536 & $[{r128['min_out_over_a']:.6f},{r128['max_out_over_a']:.6f}]$ & $[{r128['cal_min_out_over_a']:.6f},{r128['cal_max_out_over_a']:.6f}]$"
    if row128_frag not in t7_block:
        raise AssertionError(f"N=128 controller row mismatch in tab:part3-ctrl: expected {row128_frag!r}")
    checks += 4
    assert f"({dc['launches']}" in t7_block or f"m={dc['launches']}, k={dc['threshold_hits']}" in t7_block
    assert f"2\\ee^{{-15/16}})^{{{dc['threshold_hits']}}}" in t7[0][4]
    assert f"\\ee^{{1/4}}/2)^{{{dc['threshold_hits']}}}" in t7[1][4]
    assert f"(4/5)^{{{dc['threshold_hits']}}}" in t7[2][4]
    checks += 4
    check_exact_str(t7[0][5], dc["orig_wrong_group_bound"], 6, "tab:part3-ctrl orig err")
    check_exact_str(t7[1][5], dc["low_wrong_group_bound"], 6, "tab:part3-ctrl low err")
    check_exact_str(t7[2][5], dc["common_four_fifths_21"], 6, "tab:part3-ctrl 4/5^21")
    checks += 3

    # 8. Table tab:part3-lamp (admissible multi-grid 1<=M<=N + N=2 width progression)
    t8 = parse_tabular_rows(extract_table_block(tex, "tab:part3-lamp"))
    ad = fx["part3_simulations"]["lamp_admissible_rows"]
    lp = fx["part3_simulations"]["lamp_cube_rows"]
    assert len(t8) == len(ad) == 7
    for i, r in enumerate(ad):
        assert int(t8[i][0]) == r["N"] and int(t8[i][1]) == r["M"]
        check_exact_str(t8[i][2], r["ordered_lamp"], 6, f"tab:part3-lamp adm {i} ord")
        check_exact_str(t8[i][3], r["divided_lamp"], 6, f"tab:part3-lamp adm {i} div")
        check_exact_str(t8[i][4], r["abs_diff"], 6, f"tab:part3-lamp adm {i} diff")
        checks += 5
    for i, r in enumerate(lp):
        assert int(t8[i][5]) == r["M"]
        check_exact_str(t8[i][6], r["ordered_lamp"], 6, f"tab:part3-lamp N2 {i} ord")
        check_exact_str(t8[i][7], r["divided_lamp"], 6, f"tab:part3-lamp N2 {i} div")
        check_exact_str(t8[i][8], r["abs_diff"], 6, f"tab:part3-lamp N2 {i} diff")
        checks += 4

    # 9. Context-scoped fixture-derived prose numbers (computed dynamically from fixtures.json)
    lb = fx["part3_controller_tree"]["lamp_bounds"]
    pf = fx["part1_pushforward"]
    ex_hz = fx["part1_pulse"]["absolute_per_hz_examples"]
    tw = fx["part3_simulations"]["transverse_wraparound_check"]
    sc = fx["part3_simulations"]["single_channel_recoil_check"]
    i3 = fx["part3_simulations"]["interacting_3d_lemma3_check"]
    inv_g2 = round(1.0 / sc["gamma_sq_exact"])
    inv_4g2 = round(1.0 / (4.0 * sc["gamma_sq_exact"]))
    pulse_max_diff = fx["part1_pulse"]["max_quadrature_vs_series_diff"]
    lien_max_diff = fx["part1_lienard_box"]["max_lienard_err"]
    pm_m, pm_e = f"{pulse_max_diff:.2e}".split("e")
    lm_m, lm_e = f"{lien_max_diff:.2e}".split("e")
    derived_prose = [
        f"exact value $8\\pi^2 = {pf['exact_value']:.8f}$",
        f"on $\\CC^2$ (${pf['lhs_c2_quadrature']:.8f}$)",
        f"on the light cone (${pf['rhs_cone_quadrature']:.8f}$)",
        f"shifted down to ${pulse[1]['s_1']:.6f}$ by the retarded time delay",
        f"between the two methods is ${pm_m}\\times 10^{{{int(pm_e)}}}$",
        f"maximum discrepancy ${lm_m}\\times 10^{{{int(lm_e)}}}$",
        f"continuum limit $R^3/(3\\pi^2)={fx['part1_lienard_box']['box_continuum_density']:.6f}$",
        f"$2\\pi D_* = {ex_hz[0]['per_hz_density']:.2f}$ (${ex_hz[1]['per_hz_density']:.2f}$)",
        f"M_{{\\rm c}} J M_{{\\rm c}}^{{\\mathsf T}}\\|_F^2 = {rk['complex_M_gen_exact_t4']:.6f}",
        f"P_2(t)/t^4 = {rk['complex_M_gen_num_t4_at_tiny']:.6f}",
        f"the {rk['noncollision_counterexample_states']}-state momentum-conserving",
        f"numerically ${rk['noncollision_counterexample_num_t4']:.6f}$ at $t={rk['noncollision_counterexample_t']:.2f}$",
        f"\\gamma^2 = 1/{inv_g2}$, summing to $4\\gamma^2 = 1/{inv_4g2}$",
        f"-\\frac{{7}}{{25}}\\cos(2\\pi/15)\\approx {tw['asymptotic_wrapped_real']:.6f}",
        f"\\cos(2\\pi/15)\\approx {tw['asymptotic_continuous_real']:.6f}",
        f"\\frac{{32}}{{25}}\\cos(2\\pi/15)\\approx {tw['asymptotic_discrepancy_limit']:.6f} > 1.16",
        f"discrepancy ${tw['wrap_discrepancy']:.6f}$ at the seam versus ${tw['interior_discrepancy']:.6f}$ at interior block",
        f"reaching ${i3['rows'][4]['divided_err']:.6f}$ / ${i3['rows'][4]['ordered_err']:.6f}$ at $N=48, s=0$",
        f"and ${i3['rows'][5]['divided_err']:.6f}$ / ${i3['rows'][5]['ordered_err']:.6f}$ at $N=48, s=1$",
        f"which at $k=21$ equals ${dc['common_four_fifths_21']:.6f} < 0.01$",
        f"2-2\\cos(r) = {lb['divided_score_lower']:.6f}",
        f"sampled maximum ${lb['open_box_sampled_max_grad_alpha_ord']:.6f} < 0.68$",
        f"\\frac{{1}}{{512\\pi^3}} = {lb['open_box_normalized_vol'] * 1e5:.4f}\\times 10^{{-5}}",
        f"\\Delta = (1/136)^2 - (1/150)^2 = {lb['gap'] * 1e6:.4f}\\times 10^{{-6}} > 1/105000",
    ]
    for frag in derived_prose:
        if frag not in tex:
            raise AssertionError(f"Fixture-derived prose value missing or altered in main.tex: {frag}")
        checks += 1

    # 10. Targeted equation signs, Frobenius formula, seam exclusions, and structural inequalities
    required_formulas = [
        r"\frac{\pi}{4}\int_{\RR^3\setminus\{0\}}",
        r"-\ImPart G_\epsilon(t,x) = +C\pi^2 F'_\epsilon(t)",
        r"\dd\mu = \frac{\dd^3p}{4\pi^2 K}",
        r"P(u,t;z,s)",
        r"P_\parallel(\psi; u, t) = 2 w\,I(u,t)",
        r"\frac{1}{2}\sum_{r\in R}\sum_{u}\bigl\|M J_{r,u} M^{\mathsf T}\bigr\|_F^2",
        r"H_z(K) + H_x(K) + H_y(K) = 3\,H_{\rm div}(K)",
        r"P_{\rm pass} \ge 1/432",
        r"P_{\rm orig} \ge 1/144",
        r"P_{\rm pass} P_{\rm orig} \ge 1/62208",
        r"1/288",
        r"|B_x\pm 6N| > |\ell_x|+1",
        r"12/g_{\rm ord}(q)",
        r"g_{\rm div}(q) = 2|\sin|q|| \le 2|q|",
        r"4\bigl(1 - \RePart\langle V, W\Psi_{K'}\rangle\bigr)",
        r"2 - 2\cos(0.5200) > 0.2643",
    ]
    for frag in required_formulas:
        if frag not in tex:
            raise AssertionError(f"Required formula fragment missing or altered in main.tex: {frag}")
        checks += 1

    # 11. Per-section provenance tag counts OUTSIDE the notation-key paragraph
    s1 = tex.split(r"\section{Part I:", 1)[1]
    p1, rest = s1.split(r"\section{Part II:", 1)
    p2, rest2 = rest.split(r"\section{Part III:", 1)
    p3, _syn = rest2.split(r"\section{Synthesis,", 1)
    section_mins = [
        ("Part I", p1, {r"\calc": 5, r"\assumed": 5}),
        ("Part II", p2, {r"\calc": 8, r"\given": 1, r"\assumed": 1}),
        ("Part III", p3, {r"\calc": 11, r"\given": 2, r"\assumed": 4}),
    ]
    for sec_name, sec_txt, mins in section_mins:
        for tag, min_cnt in mins.items():
            actual_cnt = sec_txt.count(tag)
            if actual_cnt < min_cnt:
                raise AssertionError(
                    f"Provenance tag {tag} count in {sec_name} dropped to {actual_cnt} (expected >= {min_cnt})"
                )
            checks += 1

    return {"tables_checked": 8, "assertions_passed": checks}


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: check_paper.py <main.tex> <fixtures.json>")
    res = verify(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
    print(f"check_paper.py PASS: {json.dumps(res)}", flush=True)


if __name__ == "__main__":
    main()
