#!/usr/bin/env python3
"""Automated manuscript-to-code numerical checker for Unitary Phase Turning.

Parses main.tex directly and verifies:
  - Tables 1-3 (every row, fraction, numerical cell, sign, and the N=256 deficit 6.36e-7)
  - Section 2 worked values: boost 9/8 = J(4) = 1.125, shear price 1/2,
    Proposition 2(iii) 3-component prices 2/3 and 1, and zero-price control diag(sqrt(3/2), sqrt(1/2))
  - Displayed fractions u_1..u_4, cubic bases, exact Taylor directions (\ge / \le),
    and 8-digit Taylor intermediate values in Theorem 5
  - Section 3.1 general-t moments (m_2=t, m_4=3t^2-t, m_6=15t^3-15t^2+t, 0<t<3/2),
    t=1 Bessel values 2K_0(1) and 2K_{4i}(1), eighth derivative f^(8)(0) = -43,
    zero-crossing bracket r in (1.9, 2.0), 50-digit Q_exp, lambda_min(G_exp), and Hankel det at b=1
  - Section 4 algebraic rotation formulas eq:U-alg and Taylor expansion eq:theta-taylor
  - Section 5 countermodel families V_z, W_z, U_disc, and Y_z in Theorem 11
  - Counterexample values in the Abstract, Proposition 4 (225/32 in both (i) and (ii)),
    Proposition 13 (4617/15625, 11008/15625, 11/128, 5/32), and Proposition 14 (13/16)
  - Tightly anchored equation inequalities in Theorems 1, 5, 6, and 16.
Exits non-zero loudly on any mismatch.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import os
import re
import sys
from pathlib import Path
from typing import Any


if not __debug__ or os.environ.get("PYTHONOPTIMIZE", "") not in ("", "0"):
    sys.stderr.write("ERROR: Optimized execution (-O or PYTHONOPTIMIZE) is forbidden.\n")
    sys.exit(2)


def _strip_tex_math(cell: str) -> str:
    """Clean a single LaTeX table cell into a bare numeric or fraction token."""
    s = cell.strip()
    s = re.sub(r"\\multicolumn\{[^}]*\}\{[^}]*\}\{([^}]*)\}", r"\1", s)
    s = s.replace("$", "").replace(r"^\circ", "").replace(r"\,", "").strip()
    return s


def _extract_equation_by_label(tex: str, label: str) -> str:
    """Extract the exact single \\begin{equation}...\\end{equation} block containing \\label{<label>}."""
    pattern = re.compile(r"\\begin\{equation\}(.*?)\\end\{equation\}", re.DOTALL)
    for match in pattern.finditer(tex):
        body = match.group(1)
        if f"\\label{{{label}}}" in body:
            return body
    raise ValueError(f"Equation with \\label{{{label}}} not found in LaTeX source")


def _extract_table_block(tex: str, label: str) -> tuple[str, str]:
    """Return (tabular_body, caption_text) for the table containing \\label{<label>}."""
    pattern = re.compile(r"\\begin\{table\}.*?\\end\{table\}", re.DOTALL)
    for match in pattern.finditer(tex):
        block = match.group(0)
        if f"\\label{{{label}}}" in block:
            tab_m = re.search(r"\\begin\{tabular\}\{[^}]*\}(.*?)\\end\{tabular\}", block, re.DOTALL)
            cap_m = re.search(r"\\caption\{(.*?)\}\s*\\label", block, re.DOTALL)
            if not tab_m:
                raise ValueError(f"Could not locate tabular inside table '{label}'")
            return tab_m.group(1), (cap_m.group(1) if cap_m else "")
    raise ValueError(f"Table with \\label{{{label}}} not found in LaTeX source")


def _parse_tabular_rows(tabular_body: str) -> list[list[str]]:
    """Parse LaTeX tabular rows into lists of cleaned cells, skipping rules/headers."""
    rows: list[list[str]] = []
    for raw_line in tabular_body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("%"):
            continue
        if any(line.startswith(cmd) for cmd in (r"\toprule", r"\midrule", r"\bottomrule", r"\cmidrule")):
            continue
        if r"\\" not in line:
            continue
        content = line.split(r"\\")[0].strip()
        if not content:
            continue
        cells = [_strip_tex_math(c) for c in content.split("&")]
        rows.append(cells)
    return rows


def check_close_str(label: str, tex_token: str, expected: float, decimals: int, errors: list[str]) -> None:
    """Verify tex_token matches expected rounded to the given decimal places, including sign."""
    try:
        parsed = float(tex_token)
    except ValueError:
        errors.append(f"{label}: could not parse float from '{tex_token}'")
        return
    tol = 0.51 * (10.0 ** (-decimals))
    if abs(parsed - expected) > tol:
        errors.append(f"{label}: TeX has {tex_token} ({parsed}), expected {expected:.{decimals}f} (diff={abs(parsed - expected):.3e})")
    if abs(expected) > 10.0 ** (-decimals) and ((parsed < 0) != (expected < 0)):
        errors.append(f"{label}: SIGN MISMATCH! TeX has {tex_token}, expected {expected:.{decimals}f}")


def check_exact_frac(label: str, tex_token: str, expected_frac: str, errors: list[str]) -> None:
    """Verify exact rational fraction equality."""
    try:
        f_tex = Fraction(tex_token)
        f_exp = Fraction(expected_frac)
    except ValueError:
        errors.append(f"{label}: invalid fraction '{tex_token}' vs expected '{expected_frac}'")
        return
    if f_tex != f_exp:
        errors.append(f"{label}: fraction mismatch! TeX has {tex_token}, expected {expected_frac}")


def verify_manuscript(tex_path: Path, results_path: Path) -> list[str]:
    """Run all manuscript-to-code checks and return list of error strings (empty means PASS)."""
    tex = tex_path.read_text(encoding="utf-8")
    results: dict[str, Any] = json.loads(results_path.read_text(encoding="utf-8"))
    errors: list[str] = []

    # 1. Abstract numerical claims and inequalities.
    fp = results["five_point_counterexample"]
    m_abs_q = re.search(r"quadratic form\s*\$(-?[0-9]+(?:\.[0-9]+)?)\s*([<>])\s*0\$", tex)
    if not m_abs_q:
        errors.append("Abstract: missing quadratic form inequality")
    else:
        val_s, op = m_abs_q.group(1), m_abs_q.group(2)
        if op != "<":
            errors.append(f"Abstract: quadratic form inequality flipped ('{op}')")
        check_close_str("Abstract Q_exp", val_s, fp["Q_exp_exact"], 4, errors)

    m_abs_eig = re.search(r"minimum Gram eigenvalue\s*\$(-?[0-9]+(?:\.[0-9]+)?)\s*([<>])\s*0\$", tex)
    if not m_abs_eig:
        errors.append("Abstract: missing minimum Gram eigenvalue inequality")
    else:
        val_s, op = m_abs_eig.group(1), m_abs_eig.group(2)
        if op != "<":
            errors.append(f"Abstract: eigenvalue inequality flipped ('{op}')")
        check_close_str("Abstract lambda_min", val_s, fp["G_exp_min_eig"], 5, errors)

    # 2. Tightly anchored single-equation inequality and algebraic checks.
    try:
        eq_sos = _extract_equation_by_label(tex, "eq:price-sos")
        if not re.search(r"\\ge\s*0\s*\.", eq_sos) or re.search(r"\\le(?![a-zA-Z])", eq_sos):
            errors.append("Theorem 1 (eq:price-sos): missing '\\ge 0.' or flipped inequality")
    except ValueError as e:
        errors.append(str(e))

    try:
        eq_exp_neg = _extract_equation_by_label(tex, "eq:exp-neg-bound")
        m_b = re.search(r"([<>])\s*(-?[0-9]+(?:\.[0-9]+)?)\s*([<>])\s*0\s*\.", eq_exp_neg)
        if not m_b:
            errors.append("Theorem 5 (eq:exp-neg-bound): missing inequality '< -0.00936 < 0.'")
        else:
            op1, bound_s, op2 = m_b.group(1), m_b.group(2), m_b.group(3)
            if op1 != "<" or op2 != "<":
                errors.append(f"Theorem 5 (eq:exp-neg-bound): flipped inequality ('{op1}', '{op2}')")
            check_close_str("Theorem 5 decimal upper bound", bound_s, fp["decimal_enclosure"]["Q_exp_decimal_ub_float"], 5, errors)
    except ValueError as e:
        errors.append(str(e))

    try:
        eq_kj = _extract_equation_by_label(tex, "eq:KJ-psd")
        if not re.search(r"ds\s*\\ge\s*0\s*\.", eq_kj) or re.search(r"\\le(?![a-zA-Z])", eq_kj):
            errors.append("Theorem 6 (eq:KJ-psd): missing 'ds \\ge 0.' or flipped inequality")
    except ValueError as e:
        errors.append(str(e))

    try:
        eq_ualg = _extract_equation_by_label(tex, "eq:U-alg")
        if r"c(d)=\frac{6d^2-1-d^4}{(1+d^2)^2}" not in eq_ualg or r"s(d)=\frac{4d(1-d^2)}{(1+d^2)^2}" not in eq_ualg:
            errors.append("Theorem 7 (eq:U-alg): c(d) or s(d) algebraic expression missing or altered")
    except ValueError as e:
        errors.append(str(e))

    try:
        eq_tay = _extract_equation_by_label(tex, "eq:theta-taylor")
        if r"\varphi(E)=E-\frac{E^3}{24}+O(E^5)" not in eq_tay:
            errors.append("Theorem 7 (eq:theta-taylor): Taylor expansion missing or altered")
    except ValueError as e:
        errors.append(str(e))

    try:
        eq_chsh_cl = _extract_equation_by_label(tex, "eq:chsh-classical")
        if not re.search(r"\\le\s*2\s*\.", eq_chsh_cl) or re.search(r"\\ge(?![a-zA-Z])", eq_chsh_cl):
            errors.append("Theorem 16(i) (eq:chsh-classical): missing exact '\\le 2.' or flipped inequality")
    except ValueError as e:
        errors.append(str(e))

    try:
        eq_tsir = _extract_equation_by_label(tex, "eq:tsirelson")
        if not re.search(r"\\le\s*2\\sqrt\{2\}\\,\\\|v\\\|\^2\s*\.", eq_tsir) or re.search(r"\\ge(?![a-zA-Z])", eq_tsir):
            errors.append("Theorem 16(ii) (eq:tsirelson): missing exact '\\le 2\\sqrt{2}\\,\\|v\\|^2.' or flipped inequality")
    except ValueError as e:
        errors.append(str(e))

    # 3. Section 3.1 moments (general t & t=1), Bessel values, Theorem 5 u_1..u_4, cubic bases, Taylor bounds, -43, crossing, Hankel.
    if "$m_2=t$, $m_4=3t^2-t$, and $m_6=15t^3-15t^2+t$" not in tex or "$0<t<3/2$" not in tex:
        errors.append("Section 3.1 prose: missing general-t moment formulas or 0 < t < 3/2 threshold")

    m_mom = re.search(r"at \$t=1\$,\s*\$m_2=([0-9]+)\$,\s*\$m_4=([0-9]+)\$,\s*and\s*\$m_6=([0-9]+)\$", tex)
    if not m_mom:
        errors.append("Section 3.1 prose: missing t=1 even moments m_2=1, m_4=2, m_6=1")
    else:
        for idx, name in enumerate(("m_2", "m_4", "m_6")):
            check_close_str(f"Section 3.1 moment {name}", m_mom.group(idx + 1), fp["moments_m2_m4_m6"][idx], 6, errors)

    m_bes = re.search(r"2K_0\(1\)=([0-9.]+)\s*>\s*0\$\s*whereas\s*\$2K_\{4i\}\(1\)=(-?[0-9.]+)\s*<\s*0", tex)
    if not m_bes:
        errors.append("Section 3.1 prose: missing Bessel Fourier transform values 2K_0(1) and 2K_{4i}(1)")
    else:
        check_close_str("Section 3.1 2K_0(1)", m_bes.group(1), fp["bessel_2K_xi0"], 6, errors)
        check_close_str("Section 3.1 2K_{4i}(1)", m_bes.group(2), fp["bessel_2K_xi4"], 6, errors)

    for m_idx in (1, 2, 3, 4):
        pat_u = re.compile(rf"u_{m_idx}&:=J\([^)]+\)=\\frac\{{(\d+)\}}\{{(\d+)\}}")
        m_u = pat_u.search(tex)
        if not m_u:
            errors.append(f"Theorem 5 proof: missing displayed fraction for u_{m_idx}")
        else:
            check_exact_frac(f"Theorem 5 proof u_{m_idx}", f"{m_u.group(1)}/{m_u.group(2)}", fp["J_frac"][m_idx], errors)

    enc = fp["decimal_enclosure"]
    m_cb = re.search(r"cubic bases are \$([0-9]+\.[0-9]+)\\dots\$ and \$([0-9]+\.[0-9]+)\\dots\$", tex)
    if not m_cb:
        errors.append("Theorem 5 proof: missing printed cubic bases")
    else:
        if m_cb.group(1) != enc["cubic_base_u1_trunc8"]:
            errors.append(f"Theorem 5 cubic base u1 mismatch: TeX has {m_cb.group(1)}, expected {enc['cubic_base_u1_trunc8']}")
        if m_cb.group(2) != enc["cubic_base_u3_trunc8"]:
            errors.append(f"Theorem 5 cubic base u3 mismatch: TeX has {m_cb.group(2)}, expected {enc['cubic_base_u3_trunc8']}")

    enclosure_checks = [
        ("k_1", r"\ge", ">", enc["b1_lb_trunc8"], float(Fraction(enc["k1_lb"])), 5),
        ("k_2", r"\le", "<", enc["b2_ub_trunc8"], float(Fraction(enc["k2_ub"])), 4),
        ("k_3", r"\ge", ">", enc["b3_lb_trunc8"], float(Fraction(enc["k3_lb"])), 4),
        ("k_4", r"\le", "<", enc["b4_ub_trunc8"], float(Fraction(enc["k4_ub"])), 3),
    ]
    for sym, exp_rel1, exp_op, exp_trunc8, exp_val, dec in enclosure_checks:
        pat = re.compile(rf"{sym}\s*&(\\(?:ge|le)).*?=\s*([0-9]+\.[0-9]+)\\dots\s*([<>])\s*([0-9]+(?:\.[0-9]+)?)")
        m = pat.search(tex)
        if not m:
            errors.append(f"Theorem 5 proof: missing Taylor relation + 8-digit intermediate + bound for {sym}")
        else:
            rel1, mid_s, op, val_s = m.group(1), m.group(2), m.group(3), m.group(4)
            if rel1 != exp_rel1:
                errors.append(f"Theorem 5 proof {sym}: wrong Taylor direction '{rel1}', expected '{exp_rel1}'")
            if mid_s != exp_trunc8:
                errors.append(f"Theorem 5 proof {sym} 8-digit intermediate mismatch: TeX has {mid_s}, expected {exp_trunc8}")
            if op != exp_op:
                errors.append(f"Theorem 5 proof {sym}: wrong bound direction '{op}', expected '{exp_op}'")
            check_close_str(f"Theorem 5 proof {sym}", val_s, exp_val, dec, errors)

    if not re.search(r"Q_\{\\exp\}\(c\)\s*=\s*70\s*-\s*112\s*k_1\s*\+\s*56\s*k_2\s*-\s*16\s*k_3\s*\+\s*2\s*k_4", tex):
        errors.append("Theorem 5 proof: Toeplitz formula missing or altered")

    m_hp_q = re.search(r"Fifty-digit evaluation of the \$r=7/4\$ witness gives\s*\$Q_\{\\exp\}\(c\)\s*=\s*(-?[0-9]+(?:\.[0-9]+)?)\$", tex)
    if not m_hp_q:
        errors.append("Section 3.1 prose: missing 50-digit Q_exp(c)")
    else:
        check_close_str("Section 3.1 prose Q_exp(c)", m_hp_q.group(1), fp["Q_exp_exact"], 10, errors)

    m_hp_eig = re.search(r"\\lambda_\{\\min\}\(G_\{\\exp\}\)\s*=\s*(-?[0-9]+(?:\.[0-9]+)?)\s*([<>])\s*0", tex)
    if not m_hp_eig:
        errors.append("Section 3.1 prose: missing lambda_min(G_exp)")
    else:
        if m_hp_eig.group(2) != "<":
            errors.append(f"Section 3.1 prose: lambda_min(G_exp) inequality flipped ('{m_hp_eig.group(2)}')")
        check_close_str("Section 3.1 prose lambda_min(G_exp)", m_hp_eig.group(1), fp["G_exp_min_eig_mp"], 6, errors)

    m_d8 = re.search(r"f\^\{\(8\)\}\(0\)=(-?[0-9]+)\s*<\s*0", tex)
    if not m_d8:
        errors.append("Section 3.1 prose: missing eighth derivative f^(8)(0) = -43 < 0")
    else:
        check_close_str("Section 3.1 f^(8)(0)", m_d8.group(1), fp["d8_exp_neg_J_at_zero"], 6, errors)

    m_cross = re.search(r"crosses zero between \$r=([0-9.]+)\$ and \$r=([0-9.]+)\$", tex)
    if not m_cross:
        errors.append("Section 3.1 prose: missing zero-crossing bracket between r=1.9 and r=2.0")
    else:
        check_close_str("Section 3.1 crossing lower r", m_cross.group(1), 1.9, 2, errors)
        check_close_str("Section 3.1 crossing upper r", m_cross.group(2), 2.0, 2, errors)
        if not (fp["Q_exp_at_r1p9"] < 0.0 < fp["Q_exp_at_r2p0"]):
            errors.append("Model mismatch: Q_exp does not cross zero between 1.9 and 2.0")

    m_hank = re.search(r"at \$b=1\$,\s*\$(-?[0-9]+\.[0-9]+)\s*<\s*0\$", tex)
    if not m_hank:
        errors.append("Section 3.1 prose: missing Hankel determinant value at b=1")
    else:
        check_close_str("Section 3.1 Hankel det at b=1", m_hank.group(1), fp["K_J_hankel_det_b1"], 6, errors)

    # 4. Section 2 worked values & counterexamples (Propositions 2(iii), 4, 13, 14, and Theorem 11).
    rp = results["reversible_pairs"]
    if r"M_{\mathrm{zero}}=\diag(\sqrt{3/2},\sqrt{1/2})" not in tex or r"|\det M_{\mathrm{zero}}|=\sqrt{3}/2\neq 1" not in tex:
        errors.append("Section 2: zero-price non-unitary control diag(sqrt(3/2), sqrt(1/2)) missing or altered")

    m_p2_3 = re.search(r"\\pr_3\(M_3\)=(\d+/\d+)\\neq\s*(\d+)=\\pr_3\(M_3\^\{-1\}\)", tex)
    if not m_p2_3:
        errors.append("Proposition 2(iii): missing 3-component prices 2/3 != 1")
    else:
        check_exact_frac("Proposition 2(iii) P_3(M_3)", m_p2_3.group(1), "2/3", errors)
        check_exact_frac("Proposition 2(iii) P_3(M_3^-1)", m_p2_3.group(2), "1", errors)
        if abs(rp["three_component_price_M"] - 2.0 / 3.0) > 1e-12 or abs(rp["three_component_price_Minv"] - 1.0) > 1e-12:
            errors.append("Model mismatch on Proposition 2(iii) prices")

    if "9/8=J(4)=1.125" not in tex:
        errors.append("Section 2: worked boost example 9/8=J(4)=1.125 missing or altered")
    elif abs(rp["boost_price"] - 1.125) > 1e-12:
        errors.append("Model mismatch on boost price 1.125")

    m_sh = re.search(r"\\pr\(S\)=(\d+/\d+)=J\\bigl\(\(\\tfrac\{1\+\\sqrt\{5\}\}\{2\}\)\^2\\bigr\)", tex)
    if not m_sh:
        errors.append("Section 2: worked unit shear price 1/2 missing or altered")
    else:
        check_exact_frac("Section 2 unit shear price", m_sh.group(1), "1/2", errors)
        if abs(rp["shear_price"] - 0.5) > 1e-12:
            errors.append("Model mismatch on shear price 1/2")

    # Section 5 Theorem 11 countermodels present
    for sym_check in (
        r"V_z(\theta):=\diag(1,e^{i\theta})",
        r"W_z(\theta):=e^{i\theta}R_z(\theta)=\diag(e^{i\theta/2},e^{3i\theta/2})",
        r"U_{\mathrm{disc}}(\theta):=R_z(\theta\bmod 2\pi)",
        r"Y_z(\theta):=e^{i\theta(\theta-2\pi)/(8\pi)}R_z(\theta)",
    ):
        if sym_check not in tex:
            errors.append(f"Theorem 11(ii): missing countermodel definition '{sym_check}'")

    bc = results["bounded_nonunitary_counterexample"]
    m_abs_bce = re.search(r"price\s*\$(\d+/\d+)=([0-9.]+)\$", tex)
    if not m_abs_bce:
        errors.append("Abstract: missing bounded counterexample price 225/32=7.03125")
    else:
        check_exact_frac("Abstract bounded counterexample frac", m_abs_bce.group(1), bc["M_price_frac"], errors)
        check_close_str("Abstract bounded counterexample float", m_abs_bce.group(2), bc["M_price_float"], 5, errors)

    try:
        eq_bce = _extract_equation_by_label(tex, "eq:bounded-ce")
        m_bce = re.search(r"\\frac\{(\d+)\}\{(\d+)\}\s*=\s*([0-9.]+)\s*=\s*J\(16\)\s*>\s*0", eq_bce)
        if not m_bce:
            errors.append("Proposition 4(i) (eq:bounded-ce): missing price 225/32 = 7.03125 = J(16) > 0")
        else:
            check_exact_frac("Proposition 4(i) price frac", f"{m_bce.group(1)}/{m_bce.group(2)}", bc["M_price_frac"], errors)
            check_close_str("Proposition 4(i) price float", m_bce.group(3), bc["M_price_float"], 5, errors)
    except ValueError as e:
        errors.append(str(e))

    m_prop4_ii = re.search(r"\\pr\(G\(t\)\)=\\frac\{(\d+)\}\{(\d+)\}\\sin\^2 t>0", tex)
    if not m_prop4_ii:
        errors.append("Proposition 4(ii): missing continuous price coefficient frac{225}{32} sin^2 t > 0")
    else:
        check_exact_frac("Proposition 4(ii) coefficient", f"{m_prop4_ii.group(1)}/{m_prop4_ii.group(2)}", bc["M_price_frac"], errors)

    bn = results["born_normalized_countermodel"]
    try:
        eq_born = _extract_equation_by_label(tex, "eq:born-ce")
        m_g1 = re.search(r"g\(9/25\)=\\frac\{(\d+)\}\{(\d+)\}=([0-9.]+)", eq_born)
        m_g2 = re.search(r"g\(16/25\)=\\frac\{(\d+)\}\{(\d+)\}=([0-9.]+)", eq_born)
        if not m_g1 or not m_g2:
            errors.append("Proposition 13 (eq:born-ce): missing g(9/25) or g(16/25) values")
        else:
            check_exact_frac("Proposition 13 g(9/25) frac", f"{m_g1.group(1)}/{m_g1.group(2)}", bn["g_9_25_frac"], errors)
            check_close_str("Proposition 13 g(9/25) float", m_g1.group(3), bn["g_9_25_float"], 6, errors)
            check_exact_frac("Proposition 13 g(16/25) frac", f"{m_g2.group(1)}/{m_g2.group(2)}", bn["g_16_25_frac"], errors)
            check_close_str("Proposition 13 g(16/25) float", m_g2.group(3), bn["g_16_25_float"], 6, errors)
    except ValueError as e:
        errors.append(str(e))

    m_unnorm = re.search(r"2g\(1/8\)=(\d+/\d+)\\neq\s*(\d+/\d+)=g\(1/4\)", tex)
    if not m_unnorm:
        errors.append("Proposition 13: missing unnormalized failure fractions 2g(1/8)=11/128 != 5/32=g(1/4)")
    else:
        check_exact_frac("Proposition 13 unnorm LHS", m_unnorm.group(1), bn["unnorm_lhs_frac"], errors)
        check_exact_frac("Proposition 13 unnorm RHS", m_unnorm.group(2), bn["unnorm_rhs_frac"], errors)

    m_c3 = re.search(r"g\(1/4\)\+g\(1/4\)\+g\(1/2\)=(\d+/\d+)\\neq\s*1", tex)
    if not m_c3:
        errors.append("Proposition 14 follow-up: missing C^3 countermodel failure fraction 13/16 != 1")
    else:
        check_exact_frac("Proposition 14 C^3 Born countermodel sum", m_c3.group(1), bn["c3_unit_vec_sum_frac"], errors)

    # 5. Table 1 (tab:five-point) row-by-row.
    tab1_body, tab1_cap = _extract_table_block(tex, "tab:five-point")
    tab1_rows = _parse_tabular_rows(tab1_body)
    data_rows_1 = [r for r in tab1_rows if r and r[0].isdigit()]
    if len(data_rows_1) != 5:
        errors.append(f"Table 1: expected 5 ladder rows, found {len(data_rows_1)}")
    else:
        for m, row in enumerate(data_rows_1):
            if int(row[0]) != m:
                errors.append(f"Table 1 row {m}: step index mismatch ({row[0]})")
            check_exact_frac(f"Table 1 m={m} ratio", row[1], fp["points_frac"][m], errors)
            check_exact_frac(f"Table 1 m={m} J(r^m)", row[2], fp["J_frac"][m], errors)
            check_close_str(f"Table 1 m={m} K_exp", row[3], fp["k_exp_float"][m], 6, errors)
            check_exact_frac(f"Table 1 m={m} K_J exact", row[4], fp["k_J_frac"][m], errors)
            check_close_str(f"Table 1 m={m} K_J float", row[5], fp["k_J_float"][m], 6, errors)
            if int(row[6]) != fp["toeplitz_coeffs"][m]:
                errors.append(f"Table 1 m={m} Toeplitz weight: TeX has {row[6]}, expected {fp['toeplitz_coeffs'][m]}")

    summary_rows_1 = [r for r in tab1_rows if r and ("Quadratic form" in r[0] or "Minimum Gram" in r[0])]
    if len(summary_rows_1) != 2:
        errors.append(f"Table 1: expected 2 summary rows, found {len(summary_rows_1)}")
    else:
        check_close_str("Table 1 Q_exp", summary_rows_1[0][1], fp["Q_exp_exact"], 6, errors)
        check_close_str("Table 1 Q_J", summary_rows_1[0][2], fp["Q_J_exact"], 6, errors)
        check_close_str("Table 1 lambda_min(G_exp)", summary_rows_1[1][1], fp["G_exp_min_eig_mp"], 6, errors)
        check_close_str("Table 1 lambda_min(G_J)", summary_rows_1[1][2], fp["G_J_min_eig_mp"], 6, errors)

    m_qj_frac = re.search(r"Q_J\(c\)=([0-9]+/[0-9]+)", tab1_cap)
    if not m_qj_frac:
        errors.append("Table 1 caption: missing exact rational Q_J(c)")
    else:
        check_exact_frac("Table 1 caption Q_J(c)", m_qj_frac.group(1), fp["Q_J_frac"], errors)

    # 6. Table 2 (tab:turning) row-by-row + caption Trotter angles + N=256 deficit 6.36e-7.
    tab2_body, tab2_cap = _extract_table_block(tex, "tab:turning")
    tab2_rows = [r for r in _parse_tabular_rows(tab2_body) if r and re.match(r"^-?[0-9]+\.[0-9]+$", r[0])]
    expected_mirror = results["two_mirror_table"]
    if len(tab2_rows) != len(expected_mirror):
        errors.append(f"Table 2: expected {len(expected_mirror)} rows, found {len(tab2_rows)}")
    else:
        for idx, (row, exp) in enumerate(zip(tab2_rows, expected_mirror)):
            check_close_str(f"Table 2 row {idx} E", row[0], exp["E"], 2, errors)
            check_close_str(f"Table 2 row {idx} d", row[1], exp["d"], 6, errors)
            check_close_str(f"Table 2 row {idx} phi", row[2], exp["phi_half_angle"], 6, errors)
            check_close_str(f"Table 2 row {idx} varphi", row[3], exp["theta_full_angle"], 6, errors)
            check_close_str(f"Table 2 row {idx} cos_varphi", row[4], exp["cos_theta"], 6, errors)
            check_close_str(f"Table 2 row {idx} sin_varphi", row[5], exp["sin_theta"], 6, errors)
            check_close_str(f"Table 2 row {idx} E-varphi", row[6], exp["linear_error"], 6, errors)

    trotter_by_N = {r["N"]: r for r in results["trotter_convergence"]}
    cap_angles = re.findall(r"\$(0\.[0-9]{6})\$", tab2_cap)
    expected_Ns = [1, 4, 16, 64, 256]
    if len(cap_angles) != len(expected_Ns):
        errors.append(f"Table 2 caption: expected {len(expected_Ns)} Trotter angles, found {len(cap_angles)}")
    else:
        for N, tok in zip(expected_Ns, cap_angles):
            check_close_str(f"Table 2 caption Trotter N={N}", tok, trotter_by_N[N]["total_angle"], 6, errors)

    m_def = re.search(r"down to \$([0-9]+\.[0-9]+)\\times 10\^\{(-?[0-9]+)\}\$", tab2_cap)
    if not m_def:
        errors.append("Table 2 caption: missing N=256 deficit in scientific notation (6.36 x 10^-7)")
    else:
        mant, exp_i = m_def.group(1), int(m_def.group(2))
        if exp_i != -7:
            errors.append(f"Table 2 caption: N=256 deficit exponent mismatch ({exp_i}, expected -7)")
        else:
            check_close_str("Table 2 caption N=256 deficit mantissa", mant, trotter_by_N[256]["angle_deficit"] * 1e7, 2, errors)

    # 7. Table 3 (tab:born-chsh) row-by-row.
    tab3_body, _ = _extract_table_block(tex, "tab:born-chsh")
    tab3_rows = [r for r in _parse_tabular_rows(tab3_body) if r and re.match(r"^[0-9]+\.[0-9]+$", r[0])]
    exp_born = results["born_sweep"]
    exp_chsh = results["chsh_sweep"]
    if len(tab3_rows) != len(exp_born) or len(tab3_rows) != len(exp_chsh):
        errors.append(f"Table 3: row count mismatch (TeX={len(tab3_rows)}, Born={len(exp_born)}, CHSH={len(exp_chsh)})")
    else:
        for idx, (row, br, cs) in enumerate(zip(tab3_rows, exp_born, exp_chsh)):
            check_close_str(f"Table 3 row {idx} p", row[0], br["p"], 1, errors)
            check_close_str(f"Table 3 row {idx} 2w_p", row[1], br["w_half_sum"], 6, errors)
            check_close_str(f"Table 3 row {idx} res_eq", row[2], br["residual_equal"], 6, errors)
            check_close_str(f"Table 3 row {idx} res_345", row[3], br["residual_345"], 6, errors)
            check_close_str(f"Table 3 row {idx} beta", row[4], cs["beta_deg"], 1, errors)
            check_close_str(f"Table 3 row {idx} S_bell", row[5], cs["S_bell"], 6, errors)
            check_close_str(f"Table 3 row {idx} S_00", row[6], cs["S_product_00"], 6, errors)

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify main.tex numerical tables and expressions against results.json.")
    parser.add_argument("--tex", type=Path, default=Path("paper/main.tex"), help="Path to LaTeX manuscript.")
    parser.add_argument("--results", type=Path, default=Path("outputs/results.json"), help="Path to results.json.")
    args = parser.parse_args()

    if not args.tex.exists():
        sys.stderr.write(f"ERROR: LaTeX file not found: {args.tex}\n")
        sys.exit(2)
    if not args.results.exists():
        sys.stderr.write(f"ERROR: Results file not found: {args.results}\n")
        sys.exit(2)

    errors = verify_manuscript(args.tex, args.results)
    if errors:
        sys.stderr.write(f"MANUSCRIPT CHECK FAILED ({len(errors)} error(s)):\n")
        for err in errors:
            sys.stderr.write(f"  - {err}\n")
        sys.exit(1)

    print(f"[Calculated] check_paper.py PASS: all checked tables, fractions, Taylor bounds, counterexamples, and anchored inequalities in {args.tex} match {args.results}.")


if __name__ == "__main__":
    main()
