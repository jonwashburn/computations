"""Automated LaTeX-to-code lockstep checker for marked blocks in main.tex.

Checks the following explicitly delimited blocks against freshly computed outputs
of model/engine.py:
  - Tables 1-6 (summary assertions, every cell of Tables 2-5, disposition assertions)
  - Marked displayed equations (cavity_ceiling, mass_budget, window_bound),
    including both inequality directions and numeric coefficients
  - Marked inline blocks (ratio, mixture, chou_hr, chernoff, b_cross, counter,
    ca_mass with no false biconditional, ca_share, window) with directed rounding
  - Marked TikZ plot blocks in Figures 1-3 (boost_fig, boost_circle, chou,
    exact-grid floor, exact-grid ca_v50 & ca_v86, and all 16 schug_bars values)

Unmarked prose and symbolic algebraic proof steps are checked by human and
independent referee inspection rather than by this script.
"""
from __future__ import annotations

import math
import re
import sys
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "model"))
import engine as e  # noqa: E402


class Mismatch(AssertionError):
    pass


def need(ok: bool, msg: str) -> None:
    if not ok:
        raise Mismatch(msg)


def extract_block(tex: str, kind: str, name: str) -> str:
    found = re.findall(
        r"% " + re.escape(kind) + ":" + re.escape(name) + r"\n(.*?)% end:" + re.escape(name) + r"\n",
        tex,
        re.S,
    )
    need(len(found) == 1, f"Expected exactly one {kind}:{name} block, found {len(found)}")
    return found[0]


def table_rows(block_text: str) -> list[list[str]]:
    body = block_text.split(r"\midrule", 1)[1].split(r"\bottomrule", 1)[0]
    out = []
    for raw_line in body.replace("\n", " ").split(r"\\"):
        line = raw_line.strip()
        if not line:
            continue
        out.append([c.strip() for c in line.split("&")])
    return out


def parse_plain_num(cell: str) -> str:
    m = re.fullmatch(r"\$(-?)(\d+(?:\.\d+)?)\$", cell)
    need(m is not None, f"Expected plain LaTeX number cell, got {cell!r}")
    return m.group(1) + m.group(2)


def parse_sci_num(cell: str) -> tuple[str, int]:
    m = re.fullmatch(r"\$(-?\d+(?:\.\d+)?)\\times\s*10\^\{(-?\d+)\}\$", cell)
    need(m is not None, f"Expected scientific-notation LaTeX cell, got {cell!r}")
    return m.group(1), int(m.group(2))


def _dec(printed: str) -> Decimal:
    return Decimal(printed.replace("{,}", "").replace(",", ""))


def check_rounded(printed: str, actual: float, label: str) -> int:
    d = _dec(printed)
    q = Decimal(repr(actual)).quantize(Decimal(1).scaleb(d.as_tuple().exponent), ROUND_HALF_EVEN)
    need(q == d, f"{label}: paper prints {printed}, model gives {actual!r} (rounded {q})")
    return 1


def check_lower_bound(printed: str, actual: float, label: str) -> int:
    """Verify a certified lower bound: printed <= actual and matches floor at printed precision."""
    d = _dec(printed)
    q_floor = Decimal(repr(actual)).quantize(Decimal(1).scaleb(d.as_tuple().exponent), ROUND_FLOOR)
    need(Decimal(repr(actual)) >= d, f"{label}: certified lower bound {printed} exceeds actual {actual!r}")
    need(q_floor == d, f"{label}: lower bound {printed} != tight floor {q_floor} of {actual!r}")
    return 1


def check_upper_bound(printed: str, actual: float, label: str) -> int:
    """Verify a certified upper bound: printed >= actual and matches ceiling at printed precision."""
    d = _dec(printed)
    q_ceil = Decimal(repr(actual)).quantize(Decimal(1).scaleb(d.as_tuple().exponent), ROUND_CEILING)
    need(Decimal(repr(actual)) <= d, f"{label}: certified upper bound {printed} is below actual {actual!r}")
    need(q_ceil == d, f"{label}: upper bound {printed} != tight ceiling {q_ceil} of {actual!r}")
    return 1


def check_sci(mantissa_str: str, exp_int: int, actual: float, label: str) -> int:
    scaled = actual / (10.0 ** exp_int)
    return check_rounded(mantissa_str, scaled, f"{label} (x10^{exp_int})")


def check_sci_lower(mantissa_str: str, exp_int: int, actual: float, label: str) -> int:
    scaled = actual / (10.0 ** exp_int)
    return check_lower_bound(mantissa_str, scaled, f"{label} (x10^{exp_int})")


def check_sci_upper(mantissa_str: str, exp_int: int, actual: float, label: str) -> int:
    scaled = actual / (10.0 ** exp_int)
    return check_upper_bound(mantissa_str, scaled, f"{label} (x10^{exp_int})")


def check(tex: str, data_root: Path | None = None) -> int:
    if data_root is None:
        data_root = HERE / "data"
    res = e.run_all(data_root)
    calc = res["[Calculated]"]
    ca = calc["calcium_optical"]
    sc = calc["schug_2014_ols"]
    checked = 0

    # 1. Table 1 (summary) with explicit inequality-direction checks
    sum_rows = table_rows(extract_block(tex, "table", "summary"))
    need(len(sum_rows) == 6, f"Expected 6 summary rows, got {len(sum_rows)}")
    need(r"\le 250/333 \approx 75.08" in sum_rows[1][1], "Summary row 2 ceiling inequality mismatch")
    need(r"3961/5000 = 79.22" in sum_rows[1][2] and r"p \le 2.354\times 10^{-7}" in sum_rows[1][2], "Summary row 2 Chou stats/inequality mismatch")
    checked += check_sci_upper("2.354", -7, calc["chernoff_at_ceiling"]["tail_bound"], "Summary Chernoff upper bound")
    need("1-4\\epsilon = 99.6" in sum_rows[2][1] and "B=498.5" in sum_rows[2][1], "Summary row 3 counterexample missing")
    need("0.597" in sum_rows[2][2] and r"\le 2.527\times 10^{-28}" in sum_rows[2][2], "Summary row 3 floor/deficit inequality mismatch")
    checked += check_sci_upper("2.527", -28, calc["material"]["cavities"][0]["max_deficit_below_unity"], "Summary Alice deficit upper")
    need(r"F \ge 2f^2 t/(-\ln V)" in sum_rows[3][1] and r"\ge 18{,}447.2" in sum_rows[3][2], "Summary row 4 Ca inequality mismatch")
    checked += check_lower_bound("18,447.2", ca["conservative_9ms_v050"]["min_mass_u"], "Summary Ca mass lower")
    need(r"\le 6/(\delta\omega T) \approx 0.00597 \le 1/160" in sum_rows[4][1], "Summary row 5 window inequality mismatch")
    checked += check_rounded("0.00597", ca["uniform_window_10ms"]["bound"], "Summary window bound")
    need("3.84" in sum_rows[5][2] and "0.16" in sum_rows[5][2], "Summary row 6 Schug mismatch")
    checked += 6

    # 2. Table 2 (Chou: all 15 rows x 11 columns)
    chou_rows = table_rows(extract_block(tex, "table", "chou"))
    settings = calc["chou_2024"]["settings"]
    need(len(chou_rows) == len(settings) == 15, f"Expected 15 Chou rows, got {len(chou_rows)}")
    for row, s in zip(chou_rows, settings):
        need(len(row) == 11, f"Expected 11 columns in Chou table, got {len(row)}")
        need(int(parse_plain_num(row[0])) == s["index"], f"Chou index mismatch at {s['index']}")
        checked += 1
        checked += check_rounded(parse_plain_num(row[1]), s["phi_rad"], f"Chou phi[{s['index']}]")
        for col_idx, key in ((2, "c00"), (3, "c01"), (4, "c10"), (5, "c11"), (6, "cA"), (7, "cFSP"), (8, "initialized")):
            need(int(parse_plain_num(row[col_idx])) == s[key], f"Chou {key}[{s['index']}] mismatch")
            checked += 1
        checked += check_rounded(parse_plain_num(row[9]), s["signed_init"], f"Chou signed_init[{s['index']}]")
        checked += check_rounded(parse_plain_num(row[10]), s["signed_attempt"], f"Chou signed_attempt[{s['index']}]")

    # 3. Table 3 (material: Alice & Bob 1 u scales, certified upper bounds on 1-U)
    mat_rows = table_rows(extract_block(tex, "table", "material"))
    cavs = calc["material"]["cavities"]
    need(len(mat_rows) == len(cavs) == 2, "Expected 2 cavity rows in material table")
    for row, cav in zip(mat_rows, cavs):
        need(row[0] == cav["mode"], f"Material mode mismatch: {row[0]} vs {cav['mode']}")
        checked += check_rounded(parse_plain_num(row[1]), cav["freq_ghz"], f"{cav['mode']} freq")
        m_q, e_q = parse_sci_num(row[2])
        checked += check_sci(m_q, e_q, cav["quanta_per_u"], f"{cav['mode']} quanta/u")
        m_d, e_d = parse_sci_num(row[3])
        checked += check_sci_upper(m_d, e_d, cav["max_deficit_below_unity"], f"{cav['mode']} certified deficit upper")

    # 4. Table 4 (calcium: 4 optical rows, nearest-rounded evaluations)
    ca_rows = table_rows(extract_block(tex, "table", "calcium"))
    expected_ca = [
        ("conservative", ca["conservative_9ms_v050"]),
        ("lower edge", ca["lower_edge_96876ms_v050289"]),
        ("glyph center", ca["glyph_center_10ms_v052357"]),
        ("Chwalla", ca["chwalla_1ms_v086"]),
    ]
    need(len(ca_rows) == len(expected_ca), "Expected 4 rows in calcium table")
    for row, (label, item) in zip(ca_rows, expected_ca):
        need(label in row[0], f"Calcium row label mismatch: {label!r} not in {row[0]!r}")
        checked += check_rounded(parse_plain_num(row[1]), item["delay_ms"], f"Ca {label} delay")
        checked += check_rounded(parse_plain_num(row[2]), item["contrast"], f"Ca {label} contrast")
        m_f, e_f = parse_sci_num(row[3])
        checked += check_sci(m_f, e_f, item["f_min_hz"], f"Ca {label} F_min")
        checked += check_rounded(parse_plain_num(row[4]), item["min_mass_u"], f"Ca {label} mass_u")

    # 5. Table 5 (Schug: Lambda & V)
    schug_rows = table_rows(extract_block(tex, "table", "schug"))
    need(len(schug_rows) == 2, "Expected 2 rows in Schug table")
    for row, (tag, prefix) in zip(schug_rows, ((r"\Lambda", "lambda"), ("V", "v"))):
        need(tag in row[0], f"Schug row tag mismatch: {tag} not in {row[0]}")
        checked += check_rounded(parse_plain_num(row[1]), sc[f"{prefix}_constant_pp"], f"Schug {prefix} const")
        checked += check_rounded(parse_plain_num(row[2]), sc[f"{prefix}_cosine_pp"], f"Schug {prefix} cos")
        checked += check_rounded(parse_plain_num(row[3]), sc[f"{prefix}_sine_pp"], f"Schug {prefix} sin")
        checked += check_rounded(parse_plain_num(row[4]), sc[f"{prefix}_amplitude_pp"], f"Schug {prefix} amp")
        checked += check_rounded(parse_plain_num(row[5]), sc[f"{prefix}_radius_pp"], f"Schug {prefix} rad")
        m_iv = re.fullmatch(r"\$\[(\d+\.\d+),\\;\s*(\d+\.\d+)\]\$", row[6])
        need(m_iv is not None, f"Bad Schug interval: {row[6]!r}")
        checked += check_rounded(m_iv.group(1), sc[f"{prefix}_range_pp"][0], f"Schug {prefix} lo")
        checked += check_rounded(m_iv.group(2), sc[f"{prefix}_range_pp"][1], f"Schug {prefix} hi")

    # 6. Table 6 (Disposition)
    disp_rows = table_rows(extract_block(tex, "table", "disposition"))
    need(len(disp_rows) == 4, f"Expected 4 disposition rows, got {len(disp_rows)}")
    need("79.22\\%" in disp_rows[1][1] and "75.08\\%" in disp_rows[1][1], "Disposition cavity stats mismatch")
    need("0.597" in disp_rows[1][1] and "498.5" in disp_rows[1][1] and "restores near-unit" not in disp_rows[1][1], "Disposition cavity floor wording error")
    need("18{,}447.2" in disp_rows[2][1] and "1/400" in disp_rows[2][1], "Disposition Ca stats mismatch")
    need("3.84" in disp_rows[3][1] and "0.16" in disp_rows[3][1], "Disposition Schug stats mismatch")
    checked += 4

    # 7. Key displayed equation coefficients AND inequality directions
    eq_cav = extract_block(tex, "eq", "cavity_ceiling")
    need(r"\le \frac{250}{333}" in eq_cav and "0.750751" in eq_cav, "Displayed cavity ceiling inequality or value altered")
    checked += check_rounded("0.750751", calc["cavity_first_access"]["ceiling_float"], "eq cavity ceiling")

    eq_mass = extract_block(tex, "eq", "mass_budget")
    need(
        r"V \le \exp\!\left(-\frac{2 f^2 t}{F}\right)" in eq_mass
        and r"F \ge \frac{2 f^2 t}{-\ln V}" in eq_mass,
        "Displayed mass-budget inequality or coefficient altered",
    )
    checked += 2

    eq_win = extract_block(tex, "eq", "window_bound")
    need(r"\le \frac{6}{\delta\,\omega\,T}" in eq_win, "Displayed window-bound inequality or coefficient altered")
    checked += 1

    # 8. Inline formulas, directed inequalities, and numbers
    b_ratio = extract_block(tex, "inline", "ratio")
    need(r"\frac{4000}{11991} \approx 0.3335835 < \frac{167}{500} = 0.334" in b_ratio, "Ratio inequality mismatch")
    checked += check_rounded("0.3335835", calc["cavity_first_access"]["ratio_exact_max_float"], "ratio max")

    b_mix = extract_block(tex, "inline", "mixture")
    ms = calc["chou_2024"]["mixture_sensitivity"]
    need(r"\frac{1873}{41500}" in b_mix and r"\frac{1873}{166500}" in b_mix, "Mixture 0.762 exact fractions missing")
    need(r"\frac{69013}{415000}" in b_mix and r"\frac{69013}{1665000}" in b_mix, "Mixture 0.7922 exact fractions missing")
    m_e762 = re.search(r"\\eta > ([\d.]+)\\%", b_mix)
    m_d762 = re.search(r"\\delta > ([\d.]+)\$ pp", b_mix)
    m_eobs = re.search(r"\\eta \\ge ([\d.]+)\\%", b_mix)
    m_dobs = re.search(r"\\delta \\ge ([\d.]+)\$ pp", b_mix)
    need(all((m_e762, m_d762, m_eobs, m_dobs)), "Mixture directed bounds missing")
    checked += check_lower_bound(m_e762.group(1), 100.0 * ms["eta_for_0762"], "eta>0.762 lower")
    checked += check_lower_bound(m_d762.group(1), 100.0 * ms["delta_for_0762"], "delta>0.762 lower")
    checked += check_lower_bound(m_eobs.group(1), 100.0 * ms["eta_for_observed"], "eta>=obs lower")
    checked += check_lower_bound(m_dobs.group(1), 100.0 * ms["delta_for_observed"], "delta>=obs lower")

    b_hr = extract_block(tex, "inline", "chou_hr")
    need(r"\frac{3961}{5000} = 0.7922" in b_hr and "(79.22\\%)" in b_hr, "Chou half-range mismatch")
    checked += check_rounded("0.7922", calc["chou_2024"]["half_range_attempted"], "Chou half-range")

    b_ch = extract_block(tex, "inline", "chernoff")
    m1 = re.search(r"250/333.*?\\approx ([\d.]+)\\times 10\^\{(-?\d+)\} \\le ([\d.]+)\\times 10\^\{(-?\d+)\} < 10\^\{-6\}", b_ch, re.S)
    need(m1 is not None, "Chernoff ceiling directed bound missing or flipped")
    checked += check_sci(m1.group(1), int(m1.group(2)), calc["chernoff_at_ceiling"]["tail_bound"], "Chernoff 250/333 approx")
    checked += check_sci_upper(m1.group(3), int(m1.group(4)), calc["chernoff_at_ceiling"]["tail_bound"], "Chernoff 250/333 upper")
    m2 = re.search(r"0\.762.*?\\approx ([\d.]+)\\times 10\^\{(-?\d+)\} \\le ([\d.]+)\\times 10\^\{(-?\d+)\} < 10\^\{-2\}", b_ch, re.S)
    need(m2 is not None, "Chernoff 0.762 directed bound missing or flipped")
    checked += check_sci(m2.group(1), int(m2.group(2)), calc["chernoff_at_0762"]["tail_bound"], "Chernoff 0.762 approx")
    checked += check_sci_upper(m2.group(3), int(m2.group(4)), calc["chernoff_at_0762"]["tail_bound"], "Chernoff 0.762 upper")

    b_bc = extract_block(tex, "inline", "b_cross")
    mbc = re.search(r"\\approx ([\d.]+)", b_bc)
    need(mbc is not None, "B_cross value missing")
    checked += check_rounded(mbc.group(1), calc["material"]["b_cross_quanta"], "B_cross")

    b_cnt = extract_block(tex, "inline", "counter")
    mcnt = re.search(r"B = ([\d.]+).*?1-4\\epsilon = ([\d.]+)", b_cnt, re.S)
    need(mcnt is not None, "Counterexample inline numbers missing")
    checked += check_rounded(mcnt.group(1), calc["large_bg_counterexample"]["eps_1e_3"]["background_quanta"], "Counterexample B")
    checked += check_rounded(mcnt.group(2), calc["large_bg_counterexample"]["eps_1e_3"]["visibility"], "Counterexample vis")

    b_bg = extract_block(tex, "inline", "brandl_geom")
    bc = calc["brandl_2016_converted_coords"]
    m_bg = re.search(r"lower bounds \$\(([\d.]+)\\,\\mathrm\{ms\},\\;\s*([\d.]+)\)\$", b_bg)
    need(m_bg is not None, "Brandl graphical lower bounds missing")
    checked += check_lower_bound(m_bg.group(1), bc["lower_edge_ms"], "Brandl lower_edge_ms directed bound")
    checked += check_lower_bound(m_bg.group(2), bc["lower_edge_contrast"], "Brandl lower_edge_contrast directed bound")

    b_cam = extract_block(tex, "inline", "ca_mass")
    need(r"\Longleftrightarrow" not in b_cam, "False numerical biconditional between separately rounded bounds")
    mcam = re.search(r"F \\ge ([\d.]+)\\times 10\^\{(\d+)\}.*?M_\{\\mathrm\{high\}\} \\ge ([\d{,}]+(?:\.\d+)?)", b_cam, re.S)
    need(mcam is not None, "Calcium mass inline inequality missing or flipped")
    checked += check_sci_lower(mcam.group(1), int(mcam.group(2)), ca["conservative_9ms_v050"]["f_min_hz"], "Ca conservative F_min lower")
    checked += check_lower_bound(mcam.group(3), ca["conservative_9ms_v050"]["min_mass_u"], "Ca conservative M_min lower")
    mctr = re.search(r"glyph center.*?F \\ge ([\d.]+)\\times 10\^\{(\d+)\}.*?M_\{\\mathrm\{high\}\} \\ge ([\d{,}]+(?:\.\d+)?)", b_cam, re.S)
    need(mctr is not None, "Calcium glyph-center lower bounds missing")
    checked += check_sci_lower(mctr.group(1), int(mctr.group(2)), ca["glyph_center_10ms_v052357"]["f_min_hz"], "Ca center F_min lower")
    checked += check_lower_bound(mctr.group(3), ca["glyph_center_10ms_v052357"]["min_mass_u"], "Ca center M_min lower")

    b_cas = extract_block(tex, "inline", "ca_share")
    mcas = re.search(r"\\approx ([\d.]+) \\le ([\d.]+) < \\frac\{1\}\{400\}", b_cas, re.S)
    need(mcas is not None, "Calcium reverse cycle-share inequality missing or flipped")
    checked += check_rounded(mcas.group(1), ca["conservative_9ms_v050"]["max_resolved_fraction_at_1e25_hz"], "Ca max fraction approx")
    checked += check_upper_bound(mcas.group(2), ca["conservative_9ms_v050"]["max_resolved_fraction_at_1e25_hz"], "Ca max fraction upper")

    b_win = extract_block(tex, "inline", "window")
    mwin = re.search(r"\\approx ([\d.]+) \\le \\frac\{1\}\{160\} = 0\.00625", b_win, re.S)
    need(mwin is not None, "Uniform window inequality missing or flipped")
    checked += check_rounded(mwin.group(1), ca["uniform_window_10ms"]["bound"], "Uniform window bound")

    # 9. TikZ plot coordinates (Figure 1, Figure 2, Figure 3) with exact grid checks
    b_boost = extract_block(tex, "plot", "boost_fig")
    ba = calc["boost_phase"]["quadrature_asym_80_20"]
    tr = calc["boost_phase"]["threshold_removal"]
    for tok in (
        "(1.0, {3.0/1.2})",
        "(1.4, {2.6/1.2})",
        "(2.0, {2.0/1.2})",
        "(0.4, {1.2/1.2})",
        "(0.4, {5.4/1.2})",
        "(0.8, {5.0/1.2})",
        "(1.2, {5.0/1.2})",
        "(0.8, {5.4/1.2})",
    ):
        need(tok in b_boost, f"Figure 1(a) coordinate {tok} missing")
        checked += 1
    checked += check_rounded("1.4", ba["e_out_0"], "Fig 1 boost e_out_0")
    checked += check_rounded("2.6", ba["e_out_1"], "Fig 1 boost e_out_1")
    checked += check_rounded("5.0", tr["h"], "Fig 1 lift h")
    b_bcir = extract_block(tex, "plot", "boost_circle")
    sw = calc["boost_phase"]["swap_vs_deflect"]
    need("(-1.45,0)" in b_bcir and "(1.45,0)" in b_bcir and "(0,1.45)" in b_bcir, "Figure 1(b) unit-circle points missing")
    checked += check_rounded("-1.0", sw["chi_lin_E2"][0], "Fig 1b lin E=2 Re")
    checked += check_rounded("1.0", sw["chi_quad_E2"][0], "Fig 1b quad E=2 Re")

    pts_chou = re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", extract_block(tex, "plot", "chou"))
    need(len(pts_chou) == 15, f"Expected 15 plotted Chou points, got {len(pts_chou)}")
    for (x_s, y_s), s in zip(pts_chou, settings):
        checked += check_rounded(x_s, s["phi_rad"], f"plot chou x[{s['index']}]")
        checked += check_rounded(y_s, s["signed_attempt"], f"plot chou y[{s['index']}]")

    expected_floor_grid = [
        "0.00", "0.05", "0.10", "0.15", "0.20", "0.25", "0.30", "0.35", "0.40", "0.45", "0.50",
        "0.55", "0.60", "0.70", "0.80", "0.90", "1.00", "1.20", "1.40", "1.60", "1.80", "2.00", "2.50", "3.00",
    ]
    pts_floor = re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", extract_block(tex, "plot", "floor"))
    need([x for x, _ in pts_floor] == expected_floor_grid, f"Floor plot abscissas differ from canonical 24-pt grid: {[x for x, _ in pts_floor]}")
    for x_s, y_s in pts_floor:
        checked += check_rounded(y_s, e.certificate_floor(float(x_s)), f"plot floor at B={x_s}")

    expected_ca_grid = [
        "0.5", "1.0", "2.0", "3.0", "4.0", "5.0", "6.0", "7.0", "8.0", "9.0", "10.0", "12.0", "15.0", "18.0", "20.0",
    ]
    for pname, v_val in (("ca_v50", 0.50), ("ca_v86", 0.86)):
        pts = re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", extract_block(tex, "plot", pname))
        need([x for x, _ in pts] == expected_ca_grid, f"{pname} abscissas differ from canonical 15-pt grid: {[x for x, _ in pts]}")
        for t_s, logm_s in pts:
            actual = math.log10(e.calcium_mass_budget(float(t_s) / 1000.0, v_val)["min_mass_u"])
            checked += check_rounded(logm_s, actual, f"plot {pname} at t={t_s}")

    b_sbars = extract_block(tex, "plot", "schug_bars")
    snums = re.findall(r"0\.72\*([\d.]+)", b_sbars)
    need(len(snums) == 16, f"Expected 16 Schug bar coordinates, got {len(snums)}")
    for idx in (0, 1):
        checked += check_rounded(snums[idx], sc["lambda_amplitude_pp"], f"Fig 3b Lambda bar[{idx}]")
    for idx in (2, 4, 5):
        checked += check_rounded(snums[idx], sc["lambda_range_pp"][0], f"Fig 3b Lambda lo[{idx}]")
    for idx in (3, 6, 7, 8):
        checked += check_rounded(snums[idx], sc["lambda_range_pp"][1], f"Fig 3b Lambda hi[{idx}]")
    for idx in (9, 10):
        checked += check_rounded(snums[idx], sc["v_amplitude_pp"], f"Fig 3b V bar[{idx}]")
    checked += check_rounded(snums[11], sc["v_range_pp"][0], "Fig 3b V lo[11]")
    for idx in (12, 13, 14, 15):
        checked += check_rounded(snums[idx], sc["v_range_pp"][1], f"Fig 3b V hi[{idx}]")

    return checked


def main() -> None:
    tex_path = HERE / "main.tex"
    n = check(tex_path.read_text(encoding="utf-8"))
    print(f"[Calculated] {n} marked table cells, equations, directed inequalities, and plot coordinates in main.tex agree with model/engine.py.")


if __name__ == "__main__":
    main()
