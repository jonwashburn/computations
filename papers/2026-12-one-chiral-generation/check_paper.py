#!/usr/bin/env python3
"""Automated LaTeX-to-code manuscript verification for:
'One Chiral Generation and the Mass Wall: Anomaly Cancellation and Mass Freedom
in Five-Switch Exchange Slots' (Jonathan Washburn, 2026).

Parses `paper/main.tex` directly and verifies:
  1. Theorem 1 inline multiplet table (all 6 rows, all 8 columns),
  2. Table 2 (tab:16slots): all 16 rows, all 11 columns including Color/Weak
     and Multiplet labels, plus the bottom sum row,
  3. Table 3 (tab:stress): all 14 rows across all 7 numerical columns
     (computed dynamically from engine.py with zero hard-coded expected values),
  4. Table 4 (tab:gauss): all 7 rows including parsing each 2x2 Gaussian-integer
     witness matrix and directly verifying det(M) = 1 and ||M||_F^2 = k,
  5. Table 5 (tab:leptons): measured ratios, uncertainties, log_phi, brackets,
     nearest rung exponent, SIGNED percentage gaps, sigma deviations, and the
     PDG 2022 sensitivity row,
  6. Displayed polynomials in Theorem 3(a) (eq:lw_polys) parsed and evaluated
     numerically across rational test points against direct sums in engine.py,
     plus displayed inequalities in Theorem 9 (eq:brackets) and Proposition 10
     (eq:running_chain) parsed and numerically evaluated link by link.

Fails loudly (non-zero exit) on any mismatch, sign flip, witness defect, or
false intermediate bound.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


def _enforce_runtime_guards() -> None:
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit("ERROR: Refusing to run under -O or PYTHONOPTIMIZE.")


def _clean_tex_cell(raw: str) -> str:
    s = raw.strip()
    s = s.replace(r"\texttt{", "").replace(r"\textbf{", "").replace(r"\emph{", "")
    s = s.replace("$", "").replace(r"\,", "").replace(r"\;", "").replace(r"\ ", " ")
    s = s.replace("{", "").replace("}", "")
    s = s.replace(r"\pm", "+/-").replace(r"\times", "x").replace(r"\sigma", "sigma")
    s = s.replace(r"\varphi", "phi").replace(r"\%", "%")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _parse_fraction_cell(raw: str) -> Fraction:
    s = _clean_tex_cell(raw).replace("+", "").replace(" ", "")
    return Fraction(s)


def _split_row_cells(line: str) -> List[str]:
    cells: List[str] = []
    buf: List[str] = []
    env_depth = 0
    i = 0
    n = len(line)
    while i < n:
        if line.startswith(r"\begin{", i):
            env_depth += 1
        elif line.startswith(r"\end{", i):
            env_depth = max(0, env_depth - 1)
        if line[i] == "&" and env_depth == 0:
            cells.append("".join(buf).strip())
            buf = []
        else:
            buf.append(line[i])
        i += 1
    cells.append("".join(buf).strip())
    return cells


def _extract_tabular_rows(block: str, include_multicolumn_summary: bool = False) -> Tuple[List[List[str]], List[str]]:
    m_tab = re.search(r"\\midrule(.*?)\\bottomrule", block, re.DOTALL)
    if not m_tab:
        raise AssertionError("Could not locate \\midrule .. \\bottomrule")
    body = m_tab.group(1)
    rows: List[List[str]] = []
    specials: List[str] = []
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("%") or line.startswith(r"\midrule"):
            continue
        if line.startswith(r"\multicolumn"):
            if include_multicolumn_summary:
                specials.append(line)
            continue
        line = re.sub(r"\\\\\s*$", "", line)
        cells = _split_row_cells(line)
        if len(cells) >= 2:
            rows.append(cells)
    return rows, specials


def _extract_table_by_label(tex: str, label: str, include_specials: bool = False) -> Tuple[List[List[str]], List[str]]:
    blocks = re.findall(r"\\begin\{table\}.*?\\end\{table\}", tex, re.DOTALL)
    matches = [b for b in blocks if f"\\label{{{label}}}" in b]
    if len(matches) != 1:
        raise AssertionError(f"Expected exactly 1 table with \\label{{{label}}}, found {len(matches)}")
    return _extract_tabular_rows(matches[0], include_multicolumn_summary=include_specials)


def _normalize_rep_pair(raw: str) -> Tuple[str, str]:
    s = raw.replace("$", "").replace(r"\,", "").replace("(", "").replace(")", "").replace(" ", "")
    s = s.replace(r"\bar{\mathbf{3}}", "3bar").replace(r"\mathbf{3}", "3").replace(r"\mathbf{2}", "2").replace(r"\mathbf{1}", "1")
    parts = s.split(",")
    assert len(parts) == 2, f"Expected 2 rep entries in {raw}, got {parts}"
    return (parts[0], parts[1])


def _normalize_multiplet_label(raw: str) -> str:
    s = raw.replace("$", "").replace(r"\,", "").strip()
    s = s.split("(", 1)[0].strip()
    mapping = {
        r"Q_L": "Q_L",
        r"u_R^c": "u_R^c",
        r"d_R^c": "d_R^c",
        r"L_L": "L_L",
        r"e_R^c": "e_R^c",
        r"\nu_R^c": "nu_R^c",
    }
    assert s in mapping, f"Unrecognized multiplet cell: {raw!r} -> {s!r}"
    return mapping[s]


def _parse_gaussian_int(tok: str) -> complex:
    s = tok.strip().replace(" ", "")
    if s == "i":
        return 1j
    if s == "-i":
        return -1j
    m = re.match(r"^([+-]?\d+)([+-]\d*)i$", s)
    if m:
        re_part = int(m.group(1))
        im_tok = m.group(2)
        im_part = 1 if im_tok == "+" else (-1 if im_tok == "-" else int(im_tok))
        return complex(re_part, im_part)
    if s.endswith("i"):
        return complex(0, int(s[:-1]))
    return complex(int(s), 0)


def check_theorem1_summary_table(tex: str, bundle: Dict[str, object]) -> int:
    """Verify the 6-row multiplet table inside Theorem 1."""
    m = re.search(r"\\begin\{theorem\}\[Even-parity chiral count.*?\\end\{theorem\}", tex, re.DOTALL)
    assert m, "Could not find Theorem 1 block"
    rows, _ = _extract_tabular_rows(m.group(0))
    expected = bundle["even_slots"]["multiplet_summary"]
    assert len(rows) == 6, f"Theorem 1 table expected 6 rows, found {len(rows)}"
    checked = 0
    for idx, (tex_row, exp) in enumerate(zip(rows, expected)):
        assert len(tex_row) == 8, f"Theorem 1 row {idx} expected 8 columns, got {len(tex_row)}"
        assert _normalize_multiplet_label(tex_row[0]) == exp["multiplet"]
        nc_nw = re.match(r"^\((\d+),(\d+)\)$", _clean_tex_cell(tex_row[1]).replace(" ", ""))
        assert nc_nw and int(nc_nw.group(1)) == exp["n_c"] and int(nc_nw.group(2)) == exp["n_w"]
        assert _normalize_rep_pair(tex_row[2]) == (exp["color_rep"], exp["weak_rep"])
        assert int(_clean_tex_cell(tex_row[3])) == exp["count"]
        assert int(_clean_tex_cell(tex_row[4]).replace("+", "")) == exp["6Y"]
        assert _parse_fraction_cell(tex_row[5]) == Fraction(exp["Y"])
        q_cells = [_parse_fraction_cell(q) for q in _clean_tex_cell(tex_row[6]).split(",")]
        assert q_cells == [Fraction(q) for q in exp["Q_values"]]
        assert _parse_fraction_cell(tex_row[7]) == Fraction(exp["B_minus_L"])
        checked += 8
    return checked


def check_table2_16slots(tex: str, bundle: Dict[str, object]) -> int:
    """Verify all 16 rows, all 11 columns, and the bottom sum row of Table 2 (tab:16slots)."""
    rows, specials = _extract_table_by_label(tex, "tab:16slots", include_specials=True)
    expected_rows = bundle["even_slots"]["rows"]
    assert len(rows) == 16, f"Table 2 expected 16 rows, found {len(rows)}"
    checked = 0
    for idx, (tex_row, exp) in enumerate(zip(rows, expected_rows)):
        assert len(tex_row) == 11, f"Table 2 row {idx} expected 11 columns, got {len(tex_row)}"
        assert int(_clean_tex_cell(tex_row[0])) == exp["index"]
        assert _clean_tex_cell(tex_row[1]) == exp["bits"]
        nc_nw_m = re.match(r"^\((\d+),(\d+)\)$", _clean_tex_cell(tex_row[2]).replace(" ", ""))
        assert nc_nw_m and int(nc_nw_m.group(1)) == exp["n_c"] and int(nc_nw_m.group(2)) == exp["n_w"]
        assert _normalize_rep_pair(tex_row[3]) == (exp["color_rep"], exp["weak_rep"])
        assert _normalize_multiplet_label(tex_row[4]) == exp["multiplet"]
        assert _parse_fraction_cell(tex_row[5]) == Fraction(exp["T3"])
        assert int(_clean_tex_cell(tex_row[6]).replace("+", "")) == exp["6Y"]
        assert _parse_fraction_cell(tex_row[7]) == Fraction(exp["Y"])
        assert _parse_fraction_cell(tex_row[8]) == Fraction(exp["Q"])
        assert _parse_fraction_cell(tex_row[9]) == Fraction(exp["B_minus_L"])
        assert int(_clean_tex_cell(tex_row[10]).replace("+", "")) == exp["(6Y)^3"]
        checked += 11

    assert len(specials) == 1, f"Expected 1 summary row in Table 2, got {len(specials)}"
    sum_line = re.sub(r"\\\\\s*$", "", specials[0])
    sum_cells = _split_row_cells(sum_line)
    assert len(sum_cells) == 8, f"Table 2 sum row expected 8 cells, got {len(sum_cells)}"
    assert "16 states" in _clean_tex_cell(sum_cells[1])
    for col_idx in range(2, 8):
        assert _parse_fraction_cell(sum_cells[col_idx]) == Fraction(0)
        checked += 1
    checked += 1
    return checked


def check_table3_stress(tex: str, bundle: Dict[str, object]) -> int:
    """Verify all 14 rows and all 7 numeric columns of Table 3 (tab:stress) dynamically."""
    rows, _ = _extract_table_by_label(tex, "tab:stress")
    es = bundle["even_slots"]
    st = bundle["stress_tests"]
    wd = st["whole_multiplet_deletions"]
    sd = st["single_slot_deletions"]
    sweep = {r["lambda_c_over_lambda_w"]: r for r in bundle["weight_ratio_uniqueness"]["count_linear_sweep"]}

    def _from_dict(d: Dict[str, object], slots: int | None = None, bl: str | None = None) -> Tuple[int, str, str, str, str, str, str]:
        return (
            slots if slots is not None else int(d["remaining_slots"]),
            str(d["gravitational_Y"]),
            str(d["cubic_Y3"]),
            str(d["mixed_color_Y"]),
            str(d["mixed_weak_Y"]),
            str(d["cubic_SU3"]),
            bl if bl is not None else str(d["B_minus_L"]),
        )

    expected = [
        _from_dict(es["anomalies"], slots=int(es["even_parity_count"])),
        _from_dict(wd["Q_L"]),
        _from_dict(wd["u_R^c"]),
        _from_dict(wd["d_R^c"]),
        _from_dict(wd["L_L"]),
        _from_dict(wd["e_R^c"]),
        _from_dict(wd["nu_R^c"]),
        _from_dict(sd["Q_L"]),
        _from_dict(st["nu_R_single_bit_swap_to_10000"]),
        _from_dict(st["fixed_switch_w2_eq_0"]),
        _from_dict(st["low_weight_le_2"]),
        _from_dict(st["counterexample_replace_00000_with_11111"]),
        _from_dict(sweep["1/2"], slots=int(es["even_parity_count"]), bl=str(es["anomalies"]["B_minus_L"])),
        _from_dict(sweep["1"], slots=int(es["even_parity_count"]), bl=str(es["anomalies"]["B_minus_L"])),
    ]
    assert len(rows) == len(expected), f"Table 3 expected {len(expected)} rows, got {len(rows)}"
    checked = 0
    for idx, (tex_row, exp) in enumerate(zip(rows, expected)):
        assert len(tex_row) == 8, f"Table 3 row {idx} expected 8 columns, got {len(tex_row)}"
        assert int(_clean_tex_cell(tex_row[1])) == exp[0], f"Table 3 row {idx} slot count mismatch"
        checked += 1
        for col_i in range(6):
            got = _parse_fraction_cell(tex_row[2 + col_i])
            want = Fraction(exp[1 + col_i])
            assert got == want, f"Table 3 row {idx} col {col_i+2} mismatch: {got} != {want}"
            checked += 1
    return checked


def check_table4_gaussian(tex: str, bundle: Dict[str, object]) -> int:
    """Verify all 7 rows of Table 4 (tab:gauss) including witness det=1 and ||M||_F^2=k."""
    rows, _ = _extract_table_by_label(tex, "tab:gauss")
    spec = bundle["gaussian_shear"]["spectrum"]
    assert len(rows) == len(spec), f"Table 4 expected {len(spec)} rows, got {len(rows)}"
    checked = 0
    for idx, (tex_row, exp) in enumerate(zip(rows, spec)):
        assert len(tex_row) == 7, f"Table 4 row {idx} expected 7 columns, got {len(tex_row)}"
        k_val = int(_clean_tex_cell(tex_row[0]))
        p_val = _parse_fraction_cell(tex_row[1])
        c_unit = int(_clean_tex_cell(tex_row[2]))
        c_sl2 = int(_clean_tex_cell(tex_row[3]))
        assert k_val == exp["frob_sq"]
        assert p_val == Fraction(exp["price"])
        assert c_unit == exp["unit_det_count"]
        assert c_sl2 == exp["sl2_count"]
        checked += 4
        if c_sl2 > 0:
            x_num = float(re.match(r"([0-9]+\.[0-9]+)", _clean_tex_cell(tex_row[4])).group(1))
            s_num = float(re.match(r"([0-9]+\.[0-9]+)", _clean_tex_cell(tex_row[5])).group(1))
            assert abs(x_num - float(exp["x_max_sq_singular"])) < 1e-6
            assert abs(s_num - float(exp["sigma_max"])) < 1e-6
            wm = re.search(r"\\begin\{smallmatrix\}(.*?)\\end\{smallmatrix\}", tex_row[6], re.DOTALL)
            assert wm, f"Table 4 row {idx} missing witness smallmatrix: {tex_row[6]}"
            mat_rows = wm.group(1).split(r"\\")
            assert len(mat_rows) == 2
            a, b = (_parse_gaussian_int(t) for t in mat_rows[0].split("&"))
            c, d = (_parse_gaussian_int(t) for t in mat_rows[1].split("&"))
            det_val = a * d - b * c
            frob_sq = int(round(abs(a) ** 2 + abs(b) ** 2 + abs(c) ** 2 + abs(d) ** 2))
            assert det_val == complex(1, 0), f"Table 4 row {idx} witness det={det_val} != 1"
            assert frob_sq == k_val, f"Table 4 row {idx} witness ||M||_F^2={frob_sq} != {k_val}"
            checked += 4
        else:
            assert "unattained" in _clean_tex_cell(tex_row[4]).lower()
            assert "none" in _clean_tex_cell(tex_row[6]).lower()
            checked += 2
    return checked


def check_table5_leptons(tex: str, bundle: Dict[str, object]) -> int:
    """Verify Table 5 (tab:leptons): measured ratios, uncertainties, log_phi, brackets,
    nearest rung, SIGNED percentage gaps, sigma deviations, and PDG 2022 sensitivity row.
    """
    rows, specials = _extract_table_by_label(tex, "tab:leptons", include_specials=True)
    ratios = bundle["lepton_ladder_falsification"]["ratios"]
    keys = ["m_tau_over_m_mu", "m_mu_over_m_e", "m_tau_over_m_e"]
    assert len(rows) == 3, f"Table 5 expected 3 rows, got {len(rows)}"
    checked = 0
    for idx, (tex_row, key) in enumerate(zip(rows, keys)):
        assert len(tex_row) == 8, f"Table 5 row {idx} expected 8 columns, got {len(tex_row)}"
        exp = ratios[key]
        meas_clean = _clean_tex_cell(tex_row[1])
        m_pm = re.match(r"^([0-9]+\.[0-9]+)\s*\+/-\s*([0-9]+\.[0-9]+)$", meas_clean)
        assert m_pm, f"Table 5 row {idx} expected 'val +/- err', got {meas_clean!r}"
        meas_val, err_val = float(m_pm.group(1)), float(m_pm.group(2))
        exp_meas, exp_err = float(exp["measured"]), float(exp["uncertainty"])
        tol = 1e-2 if exp_meas > 1000 else (1e-7 if key == "m_mu_over_m_e" else 1e-4)
        err_tol = 1e-2 if exp_err > 0.05 else (1e-4 if exp_err > 1e-4 else 1e-7)
        assert abs(meas_val - exp_meas) < tol, f"Table 5 {key} value mismatch: {meas_val} vs {exp_meas}"
        assert abs(err_val - exp_err) < err_tol, f"Table 5 {key} uncertainty mismatch: {err_val} vs {exp_err}"

        logp_val = float(_clean_tex_cell(tex_row[2]))
        assert abs(logp_val - float(exp["log_phi"])) < 1e-4

        br_m = re.match(r"^\[([0-9]+\.[0-9]+),([0-9]+\.[0-9]+)\]$", _clean_tex_cell(tex_row[3]).replace(" ", ""))
        assert br_m
        lo_v, hi_v = float(br_m.group(1)), float(br_m.group(2))
        assert lo_v < meas_val < hi_v
        assert abs(lo_v - float(exp["phi_low"])) < 1e-2
        assert abs(hi_v - float(exp["phi_high"])) < 1e-2

        near_m = re.match(r"^phi\^(\d+)$", _clean_tex_cell(tex_row[4]).replace(" ", ""))
        assert near_m and int(near_m.group(1)) == exp["nearest_n"]

        rung_gap = float(_clean_tex_cell(tex_row[5]).replace("%", "").replace(" ", ""))
        meas_gap = float(_clean_tex_cell(tex_row[6]).replace("%", "").replace(" ", ""))
        exp_rung_gap = float(exp["signed_gap_vs_rung_pct"])
        exp_meas_gap = float(exp["signed_gap_vs_measured_pct"])
        assert abs(rung_gap - exp_rung_gap) < 0.015
        assert abs(meas_gap - exp_meas_gap) < 0.015

        dev_clean = _clean_tex_cell(tex_row[7]).replace("sigma", "").replace(" ", "")
        if "x10^" in dev_clean:
            base, exp_p = dev_clean.split("x10^")
            dev_val = float(base) * (10.0 ** int(exp_p))
            dev_tol = 0.01 * dev_val
        else:
            dev_val = float(dev_clean)
            dev_tol = 1.0
        assert abs(dev_val - float(exp["sigma_deviation"])) <= dev_tol
        checked += 10

    assert len(specials) == 1, "Expected 1 PDG 2022 sensitivity row in Table 5"
    sens_clean = _clean_tex_cell(specials[0])
    r22 = ratios["m_tau_over_m_mu_pdg2022"]
    m22 = re.search(
        r"1776\.86\s*\+/-\s*0\.12.*16\.8170\s*\+/-\s*0\.0011.*(-6\.28)%.*\((\d+)\s*sigma\)",
        sens_clean,
    )
    assert m22, f"PDG 2022 sensitivity row malformed: {sens_clean}"
    assert abs(float(m22.group(1)) - float(r22["signed_gap_vs_rung_pct"])) < 0.015
    assert abs(float(m22.group(2)) - float(r22["sigma_deviation"])) < 1.0
    checked += 3
    return checked


def check_evaluated_equations_and_inequalities(tex: str, bundle: Dict[str, object]) -> int:
    """Parse and NUMERICALLY EVALUATE:
      1. The 4 anomaly polynomials in eq:lw_polys against direct engine.py sums
         across multiple independent rational points (lambda_c, lambda_w),
      2. All 3 strict bracket chains in Theorem 9 (eq:brackets),
      3. Both links of Proposition 10's running obstruction (eq:running_chain).
    """
    from model.engine import (  # noqa: E402
        EVEN_SLOTS,
        PDG_2024_LEPTONS,
        anomaly_sums,
        count_linear_hypercharge,
        fibonacci_pair,
        phi_power_decimal,
        phi_power_rational_interval,
    )

    checked = 0

    # 1. Parse coefficients of eq:lw_polys and evaluate numerically against direct E_16 sums
    m_poly = re.search(r"\\begin\{equation\}\\label\{eq:lw_polys\}(.*?)\\end\{equation\}", tex, re.DOTALL)
    assert m_poly, "Missing eq:lw_polys block"
    pblock = m_poly.group(1)
    m_lin_g = re.search(r"\\sum_\{E_\{16\}\}\s*Y_\{\\lambda_c,\\lambda_w\}\s*&=\s*(\d+)\((\d+)\\lambda_w\s*-\s*(\d+)\\lambda_c\)", pblock)
    m_lin_c = re.search(r"\\sum_\{\\mathrm\{col\}\}\s*Y_\{\\lambda_c,\\lambda_w\}\s*&=\s*(\d+)\((\d+)\\lambda_w\s*-\s*(\d+)\\lambda_c\)", pblock)
    m_lin_w = re.search(r"\\sum_\{\\mathrm\{dbl\}\}\s*Y_\{\\lambda_c,\\lambda_w\}\s*&=\s*(\d+)\((\d+)\\lambda_w\s*-\s*(\d+)\\lambda_c\)", pblock)
    m_cub = re.search(
        r"\\sum_\{E_\{16\}\}\s*Y_\{\\lambda_c,\\lambda_w\}\^3\s*&=\s*\((\d+)\\lambda_w\s*-\s*(\d+)\\lambda_c\)\\bigl\((\d+)\\lambda_c\^2\s*-\s*(\d+)\\lambda_c\\lambda_w\s*\+\s*(\d+)\\lambda_w\^2\\bigr\)",
        pblock,
    )
    assert m_lin_g and m_lin_c and m_lin_w and m_cub, "Could not parse polynomial coefficients in eq:lw_polys"
    c_g, a_g, b_g = map(int, m_lin_g.groups())
    c_c, a_c, b_c = map(int, m_lin_c.groups())
    c_w, a_w, b_w = map(int, m_lin_w.groups())
    a_3, b_3, q_cc, q_cw, q_ww = map(int, m_cub.groups())

    # Evaluate the parsed LaTeX polynomials against direct E_16 sums at 5 independent rational points!
    test_points = [
        (Fraction(0), Fraction(1)),
        (Fraction(1), Fraction(0)),
        (Fraction(1, 3), Fraction(1, 2)),
        (Fraction(1, 4), Fraction(1, 2)),
        (Fraction(5, 7), Fraction(3, 11)),
    ]
    for lc, lw in test_points:
        direct = anomaly_sums(EVEN_SLOTS, count_linear_hypercharge(lc, lw))
        assert c_g * (a_g * lw - b_g * lc) == direct["gravitational_Y"]
        assert c_c * (a_c * lw - b_c * lc) == direct["mixed_color_Y"]
        assert c_w * (a_w * lw - b_w * lc) == direct["mixed_weak_Y"]
        assert (a_3 * lw - b_3 * lc) * (q_cc * lc**2 - q_cw * lc * lw + q_ww * lw**2) == direct["cubic_Y3"]
        checked += 4

    # 2. Parse AND numerically evaluate all 3 strict inequality chains in eq:brackets
    m_br = re.search(r"\\begin\{equation\}\\label\{eq:brackets\}(.*?)\\end\{equation\}", tex, re.DOTALL)
    assert m_br, "Missing eq:brackets block"
    br_lines = [ln.strip() for ln in m_br.group(1).splitlines() if r"\varphi^" in ln]
    assert len(br_lines) == 3
    ratio_keys = ["m_tau_over_m_mu", "m_mu_over_m_e", "m_tau_over_m_e"]
    ratios = bundle["lepton_ladder_falsification"]["ratios"]

    line_pat = re.compile(
        r"\\varphi\^\{(\d+)\}\s*&?=\s*([0-9]+\.[0-9]+)\\ldots\s*([<>])\s*\\frac\{[^}]+\}\{[^}]+\}\s*=\s*"
        r"([0-9]+\.[0-9]+)\s*\\pm\s*([0-9]+\.[0-9]+)\s*([<>])\s*([0-9]+\.[0-9]+)\\ldots\s*=\s*\\varphi\^\{(\d+)\}"
    )
    for ln, rkey in zip(br_lines, ratio_keys):
        m = line_pat.search(ln)
        assert m, f"Could not parse bracket inequality line: {ln}"
        n_lo, v_lo, op1, meas, err, op2, v_hi, n_hi = (
            int(m.group(1)),
            Decimal(m.group(2)),
            m.group(3),
            Decimal(m.group(4)),
            Decimal(m.group(5)),
            m.group(6),
            Decimal(m.group(7)),
            int(m.group(8)),
        )
        assert op1 == "<" and op2 == "<"
        assert n_hi == n_lo + 1
        p_lo = phi_power_decimal(n_lo)
        p_hi = phi_power_decimal(n_hi)
        assert abs(v_lo - p_lo) < Decimal("1e-5")
        assert abs(v_hi - p_hi) < Decimal("1e-5")
        assert p_lo < meas - 3 * err and meas + 3 * err < p_hi
        exp = ratios[rkey]
        tol = Decimal("0.01") if meas > 1000 else (Decimal("1e-7") if rkey == "m_mu_over_m_e" else Decimal("0.0001"))
        assert abs(meas - Decimal(exp["measured"])) < tol, f"eq:brackets {rkey} value mismatch: {meas} vs {exp['measured']}"
        checked += 4

    # 2b. Parse and check PDG 2024 input masses in eq:pdg2024 against engine constants
    m_pdg = re.search(r"\\begin\{equation\}\\label\{eq:pdg2024\}(.*?)\\end\{equation\}", tex, re.DOTALL)
    assert m_pdg, "Missing eq:pdg2024 block"
    pdg_block = m_pdg.group(1)
    pdg_specs = [
        (r"m_e\s*&=\s*([0-9.]+)\s*\\pm\s*([0-9.]+)", PDG_2024_LEPTONS["m_e_MeV"], PDG_2024_LEPTONS["m_e_err_MeV"], Decimal("1e-11")),
        (r"m_\\mu\s*&=\s*([0-9.]+)\s*\\pm\s*([0-9.]+)", PDG_2024_LEPTONS["m_mu_MeV"], PDG_2024_LEPTONS["m_mu_err_MeV"], Decimal("1e-7")),
        (r"m_\\tau\s*=\s*([0-9.]+)\s*\\pm\s*([0-9.]+)", PDG_2024_LEPTONS["m_tau_MeV"], PDG_2024_LEPTONS["m_tau_err_MeV"], Decimal("1e-2")),
    ]
    for pat, exp_v, exp_e, tol_d in pdg_specs:
        mp = re.search(pat, pdg_block)
        assert mp, f"Could not parse PDG 2024 constant matching {pat}"
        assert abs(Decimal(mp.group(1)) - exp_v) < tol_d, f"eq:pdg2024 value mismatch for {pat}"
        assert abs(Decimal(mp.group(2)) - exp_e) < tol_d, f"eq:pdg2024 error mismatch for {pat}"
        checked += 2

    # 2c. Parse and check all 6 exact rational Fibonacci brackets in Theorem 9 proof
    m_th9_proof = re.search(r"\\label\{thm:falsified\}.*?\\begin\{proof\}(.*?)\\end\{proof\}", tex, re.DOTALL)
    assert m_th9_proof, "Missing Theorem 9 proof block"
    proof9 = m_th9_proof.group(1)
    for n_exp in (5, 6, 11, 12, 16, 17):
        fn, fn1 = fibonacci_pair(n_exp)
        rat_lo, rat_hi = phi_power_rational_interval(n_exp)
        pat_n = rf"\\varphi\^\{{{n_exp}\}}\s*&=\s*{fn}\\varphi\s*\+\s*{fn1}\s*\\in\s*\(([0-9.]+),\\,\s*([0-9.]+)\)" if n_exp >= 10 else rf"\\varphi\^{n_exp}\s*&=\s*{fn}\\varphi\s*\+\s*{fn1}\s*\\in\s*\(([0-9.]+),\\,\s*([0-9.]+)\)"
        mn = re.search(pat_n, proof9)
        assert mn, f"Could not parse Theorem 9 proof rational bracket for phi^{n_exp}"
        lo_p, hi_p = Decimal(mn.group(1)), Decimal(mn.group(2))
        assert abs(lo_p - Decimal(str(float(rat_lo)))) < Decimal("1e-5")
        assert abs(hi_p - Decimal(str(float(rat_hi)))) < Decimal("1e-5")
        p_exact = phi_power_decimal(n_exp)
        assert lo_p < p_exact < hi_p
        checked += 2

    # 2d. Parse and check Theorem 9 statement and Abstract percentages & sigma counts
    m_th9_blk = re.search(r"\\label\{thm:falsified\}(.*?)\\end\{theorem\}", tex, re.DOTALL)
    assert m_th9_blk
    m_th9_nums = re.search(
        r"miss by \$(-[0-9.]+)\\%\$ \(\$([0-9]+)\\,\\sigma\$ below \$\\varphi\^6\$\), "
        r"\$(\+[0-9.]+)\\%\$ \(\$([0-9.]+)\s*\\times\s*10\^6\\,\\sigma\$ above \$\\varphi\^\{11\}\$\), and "
        r"\$(-[0-9.]+)\\%\$ \(\$([0-9]+)\\,\\sigma\$ below \$\\varphi\^\{17\}\$\)",
        m_th9_blk.group(1),
    )
    assert m_th9_nums, "Could not parse Theorem 9 statement percentages and sigma counts"
    assert abs(float(m_th9_nums.group(1)) - float(ratios["m_tau_over_m_mu"]["signed_gap_vs_rung_pct"])) < 0.015
    assert abs(float(m_th9_nums.group(2)) - float(ratios["m_tau_over_m_mu"]["sigma_deviation"])) < 1.0
    assert abs(float(m_th9_nums.group(3)) - float(ratios["m_mu_over_m_e"]["signed_gap_vs_rung_pct"])) < 0.015
    assert abs(float(m_th9_nums.group(4)) * 1e6 - float(ratios["m_mu_over_m_e"]["sigma_deviation"])) < 1e4
    assert abs(float(m_th9_nums.group(5)) - float(ratios["m_tau_over_m_e"]["signed_gap_vs_rung_pct"])) < 0.015
    assert abs(float(m_th9_nums.group(6)) - float(ratios["m_tau_over_m_e"]["sigma_deviation"])) < 1.0
    checked += 6

    m_abs_pole = re.search(
        r"miss their nearest integer rungs by \$(-[0-9.]+)\\%\$ \(\$([0-9]+)\\,\\sigma\$ for \$m_\\tau/m_\\mu\$ below \$\\varphi\^6\$\) "
        r"and \$(\+[0-9.]+)\\%\$ \(\$([0-9.]+)\\times 10\^6\\,\\sigma\$ for \$m_\\mu/m_e\$ above \$\\varphi\^\{11\}\$\)",
        tex,
    )
    assert m_abs_pole, "Could not parse Abstract pole-ratio percentages and sigma counts"
    assert abs(float(m_abs_pole.group(1)) - float(ratios["m_tau_over_m_mu"]["signed_gap_vs_rung_pct"])) < 0.015
    assert abs(float(m_abs_pole.group(2)) - float(ratios["m_tau_over_m_mu"]["sigma_deviation"])) < 1.0
    assert abs(float(m_abs_pole.group(3)) - float(ratios["m_mu_over_m_e"]["signed_gap_vs_rung_pct"])) < 0.015
    assert abs(float(m_abs_pole.group(4)) * 1e6 - float(ratios["m_mu_over_m_e"]["sigma_deviation"])) < 1e4
    checked += 4

    # 2e. Parse and check one-loop QED / Yukawa running percentages and abstract common-scale gaps
    est = bundle["lepton_ladder_falsification"]["one_loop_running_estimates"]
    m_qed = re.search(
        r"\\approx\s*\+([0-9.]+)\\%\$\s*\(a factor of about \$([0-9.]+)\$ below the \$([0-9.]+)\\%\$ gap\).*?"
        r"\\approx\s*([0-9.]+)\\%\$.*?"
        r"upward by \$\+([0-9.]+)\\%\$.*?"
        r"where a \$\+([0-9.]+)\\%\$ upward QED shift moves \$3477\.4\$ to \$\\approx ([0-9.]+)\$, just \$(\+[0-9.]+)\\%\$ above",
        tex,
        re.DOTALL,
    )
    assert m_qed, "Could not parse one-loop QED/Yukawa running estimates paragraph"
    assert abs(float(m_qed.group(1)) - float(est["qed_tau_mu_shift_pct"])) < 0.01
    assert abs(float(m_qed.group(2)) - float(est["tau_mu_gap_over_qed_factor"])) < 0.1
    assert abs(float(m_qed.group(3)) - float(bundle["lepton_ladder_falsification"]["running_obstruction"]["delta_needed_pct"])) < 0.01
    assert abs(float(m_qed.group(4)) - float(est["yukawa_1loop_MPl_to_MZ_shift_pct"])) < 0.001
    assert abs(float(m_qed.group(5)) - float(est["qed_mu_e_shift_pct"])) < 0.01
    assert abs(float(m_qed.group(6)) - float(est["qed_tau_e_shift_pct"])) < 0.01
    assert abs(float(m_qed.group(7)) - float(est["qed_tau_e_shifted_value"])) < 0.1
    assert abs(float(m_qed.group(8)) - float(est["qed_tau_e_shifted_gap_pct"])) < 0.02
    checked += 8

    m_abs_qed = re.search(r"discrepancies of about \$(-[0-9.]+)\\%\$ and \$(\+[0-9.]+)\\%\$", tex)
    assert m_abs_qed, "Could not parse abstract common-scale QED discrepancies"
    assert abs(float(m_abs_qed.group(1)) - float(est["qed_tau_mu_common_scale_gap_pct"])) < 0.1
    assert abs(float(m_abs_qed.group(2)) - float(est["qed_mu_e_common_scale_gap_pct"])) < 0.1
    checked += 2

    # 3. Parse AND numerically evaluate BOTH links of Proposition 10 (eq:running_chain)
    m_rc = re.search(r"\\begin\{equation\}\\label\{eq:running_chain\}(.*?)\\end\{equation\}", tex, re.DOTALL)
    assert m_rc, "Missing eq:running_chain block in Proposition 10"
    rc_pat = re.compile(
        r"\\varphi\^6\s*e\^\{-\s*\\delta\}\s*([<>])\s*([0-9]+\.[0-9]+)\s*([<>])\s*"
        r"\\Bigl\(\\frac\{m_\\tau\}\{m_\\mu\}\\Bigr\)_\{\\mathrm\{PDG\\,2024\}\}\s*\+\s*(\d+)\\,\\sigma"
    )
    mrc = rc_pat.search(m_rc.group(1))
    assert mrc, f"Could not parse Proposition 10 inequality chain: {m_rc.group(1)}"
    op1, mid_val, op2, k_sigma = mrc.group(1), Decimal(mrc.group(2)), mrc.group(3), int(mrc.group(4))
    assert op1 == ">" and op2 == ">"

    ro = bundle["lepton_ladder_falsification"]["running_obstruction"]
    tau_mu = ratios["m_tau_over_m_mu"]
    lhs_rat_lb = Decimal(ro["phi6_times_exp_minus_0064_rat_lb"])
    lhs_exact = Decimal(ro["phi6_times_exp_minus_0064"])
    rhs_ksigma = Decimal(tau_mu["measured"]) + Decimal(k_sigma) * Decimal(tau_mu["uncertainty"])

    assert lhs_rat_lb > mid_val, f"Proposition 10 left link FALSE: {lhs_rat_lb} <= {mid_val}"
    assert lhs_exact > mid_val, f"Proposition 10 left link FALSE: {lhs_exact} <= {mid_val}"
    assert mid_val > rhs_ksigma, f"Proposition 10 right link FALSE: {mid_val} <= {rhs_ksigma}"
    checked += 4

    for tag in (
        r"\texttt{[Calculated]}",
        r"\texttt{[Model input / derived bound]}",
        r"\texttt{[Estimated]}",
        r"\texttt{[Assumed]}",
    ):
        assert tag in tex, f"Missing provenance tag {tag}"
        checked += 1

    return checked


def verify_paper(paper_path: Path, outputs_dir: Path | None = None) -> Dict[str, int]:
    """Run all manuscript-to-code checks against main.tex."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from model.engine import build_full_verification_bundle  # noqa: E402

    fresh_bundle = build_full_verification_bundle()
    if outputs_dir is not None:
        summary_file = outputs_dir / "summary.json"
        if not summary_file.is_file():
            raise AssertionError(f"Expected summary.json not found in --outputs directory: {summary_file}")
        disk_bundle = json.loads(summary_file.read_text(encoding="utf-8"))
        assert disk_bundle == fresh_bundle, "outputs/summary.json disagrees with fresh engine computation!"
    bundle = fresh_bundle

    tex = paper_path.read_text(encoding="utf-8")
    counts = {
        "theorem1_summary_table": check_theorem1_summary_table(tex, bundle),
        "table2_16slots": check_table2_16slots(tex, bundle),
        "table3_stress": check_table3_stress(tex, bundle),
        "table4_gaussian": check_table4_gaussian(tex, bundle),
        "table5_leptons": check_table5_leptons(tex, bundle),
        "evaluated_equations_and_inequalities": check_evaluated_equations_and_inequalities(tex, bundle),
    }
    counts["total_checks"] = sum(counts.values())
    return counts


def main() -> None:
    _enforce_runtime_guards()
    parser = argparse.ArgumentParser(description="Manuscript verifier for paper/main.tex.")
    parser.add_argument(
        "--paper",
        type=Path,
        default=Path(__file__).resolve().parent / "paper" / "main.tex",
        help="Path to main.tex",
    )
    parser.add_argument(
        "--outputs",
        type=Path,
        default=None,
        help="Optional outputs directory from reproduce.py to cross-check against fresh calculation.",
    )
    args = parser.parse_args()
    paper_p = args.paper
    if not paper_p.is_file():
        alt = Path(__file__).resolve().parent.parent / "paper" / "main.tex"
        if alt.is_file():
            paper_p = alt
        else:
            raise SystemExit(f"ERROR: Manuscript not found at {paper_p}")
    counts = verify_paper(paper_p, args.outputs)
    display_paper = paper_p.as_posix() if not paper_p.is_absolute() else f"paper/{paper_p.name}"
    print(f"MANUSCRIPT VERIFICATION PASSED: {counts['total_checks']} checks verified across {display_paper}")
    for k, v in counts.items():
        if k != "total_checks":
            print(f"  - {k}: {v} checks PASS")


if __name__ == "__main__":
    main()
