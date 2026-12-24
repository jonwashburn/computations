"""Lockstep manuscript verifier for "Why Ordinary Flat Exchange Webs Cannot Confine Light".

Reads main.tex and verifies:
  - The three marked numerical tables (webs, dark_trains, onset), including exact
    column headers (e.g. tension index f_{n-1}^{esc}/f_{ref}) and every numerical cell.
  - The marked inline summary block (contact probabilities, optical aliasing,
    rational yo-yo cells, reversible drift gain, and continuous Hermitian maximum).
  - Key displayed theorem formulas and absence of flipped inequality directions.
  - The six marked TikZ curve blocks against freshly computed values (ordinate tolerance 0.002).
"""
from __future__ import annotations

import math
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "model"))
import engine as e  # noqa: E402
import results as r  # noqa: E402


class Mismatch(AssertionError):
    pass


def need(ok: bool, message: str) -> None:
    if not ok:
        raise Mismatch(message)


def extract_block(tex: str, kind: str, name: str) -> str:
    found = re.findall(r"% " + re.escape(kind) + ":" + re.escape(name) + r"\n(.*?)% end:" + re.escape(name) + r"\n", tex, re.S)
    need(len(found) == 1, f"Expected exactly one {kind}:{name} block, found {len(found)}")
    return found[0]


def parse_table_header_and_rows(block: str) -> tuple[list[str], list[list[str]]]:
    head_part, rest = block.split(r"\midrule", 1)
    head_line = head_part.split(r"\toprule", 1)[1].split(r"\\", 1)[0].strip()
    headers = [c.strip() for c in head_line.split("&")]
    body = rest.split(r"\bottomrule", 1)[0]
    raw_rows = [row.strip() for row in body.replace("\n", " ").split(r"\\") if row.strip()]
    rows = [[c.strip() for c in row.split("&")] for row in raw_rows]
    return headers, rows


def parse_math_token(cell: str) -> str:
    m = re.fullmatch(r"\$(.+)\$", cell.strip())
    need(m is not None, f"Expected math cell, got {cell!r}")
    return m.group(1).strip()


def check_decimal_match(token: str, value: float, label: str) -> int:
    sci = re.fullmatch(r"(-?\d+(?:\.\d+)?)\s*\\times\s*10\^\{(-?\d+)\}", token)
    if sci:
        mant_str, exp = sci.group(1), int(sci.group(2))
        scaled = value / (10.0 ** exp)
        d_printed = Decimal(mant_str)
        d_model = Decimal(repr(scaled)).quantize(Decimal(1).scaleb(d_printed.as_tuple().exponent), ROUND_HALF_UP)
        need(d_model == d_printed, f"{label}: printed {token}, model gives {value!r} (scaled {d_model})")
        return 1
    d_printed = Decimal(token)
    d_model = Decimal(repr(value)).quantize(Decimal(1).scaleb(d_printed.as_tuple().exponent), ROUND_HALF_UP)
    need(d_model == d_printed, f"{label}: printed {token}, model gives {value!r} (rounded {d_model})")
    return 1


def check(tex: str) -> int:
    data = r.build_results()["[Calculated]"]
    checked = 0

    # 1. Table: webs (headers + exact rational values on all 7 witnesses)
    web_headers, web_rows = parse_table_header_and_rows(extract_block(tex, "table", "webs"))
    need(
        web_headers == ["Witness web", "$M$", "$t$", "$R$", "$L$", "$C$", "$A$", "$B$", "$2RM$", "Bal.", "Ord."],
        f"Unexpected webs table headers: {web_headers}",
    )
    checked += 1
    need(len(web_rows) == len(data["web_witnesses"]), f"webs row count mismatch: {len(web_rows)}")
    expected_labels = [
        "Crossing rays",
        "Bare diamond ($s=7/3$)",
        "Zero-momentum relay ($s=7/3$)",
        "Counterflow diamond ($s=1$)",
        "Counterflow diamond ($s=7/3$)",
        "Finite-radius ordinary cap",
        "Finite-radius cone cap",
    ]
    for row, w, lbl in zip(web_rows, data["web_witnesses"], expected_labels):
        need(row[0] == lbl, f"webs exact label mismatch: expected {lbl!r}, got {row[0]!r}")
        for idx, key in enumerate(["M", "t", "R", "L", "C", "A", "B", "two_RM"], start=1):
            tok = parse_math_token(row[idx])
            need(F(tok) == F(w[key]), f"{w['name']} {key}: printed {tok} != {w[key]}")
            checked += 1
        need(row[9] in ("yes", "no") and (row[9] == "yes") == w["conserved"], f"{w['name']} conserved flag mismatch: {row[9]!r}")
        need(row[10] in ("yes", "no") and (row[10] == "yes") == w["ordinary"], f"{w['name']} ordinary flag mismatch: {row[10]!r}")
        checked += 2

    # 2. Table: dark_trains (all 8 column headers including f_{n-1} + all 8 turns)
    dt_headers, dt_rows = parse_table_header_and_rows(extract_block(tex, "table", "dark_trains"))
    expected_dt_headers = [
        r"Turn $n$",
        r"$r_n^{\mathrm{esc}}/a$",
        r"$f_{n-1}^{\mathrm{esc}}/f_{\mathrm{ref}}$",
        r"$\sum D^{\mathrm{fix}}/D_{\mathrm{ref}}$",
        r"$\sum D^{\mathrm{esc}}/D_{\mathrm{ref}}$",
        r"$\delta_n$",
        r"$I_{\mathrm{esc}}(\delta_n)$",
        r"$I_{\mathrm{fix}}(\delta_n)$",
    ]
    need(
        dt_headers == expected_dt_headers,
        f"dark_trains headers mismatch: got {dt_headers!r}, expected {expected_dt_headers!r}",
    )
    checked += len(expected_dt_headers)
    need(len(dt_rows) == len(data["dark_trains"]), "dark_trains row count mismatch")
    for row, d in zip(dt_rows, data["dark_trains"]):
        n = int(parse_math_token(row[0]))
        idx = int(parse_math_token(row[1]))
        need(n == d["turn"] and idx == d["esc_index"] and idx == (1 << n) - 1, f"turn/index mismatch: {row[:2]}")
        checked += 2
        checked += check_decimal_match(parse_math_token(row[2]), d["f_prev_esc_over_fref"], f"turn {n} f_{{n-1}}/f_ref")
        need(int(parse_math_token(row[3])) == d["cum_time_fix_over_Dref"], f"cum_fix mismatch turn {n}")
        need(int(parse_math_token(row[4])) == d["cum_time_esc_over_Dref"], f"cum_esc mismatch turn {n}")
        checked += 2
        checked += check_decimal_match(parse_math_token(row[5]), d["spike_delta"], f"turn {n} delta")
        checked += check_decimal_match(parse_math_token(row[6]), d["I_esc_at_spike"], f"turn {n} I_esc")
        checked += check_decimal_match(parse_math_token(row[7]), d["I_fix_at_spike"], f"turn {n} I_fix")

    # 3. Table: onset (all 5 column headers + all 5 rational smooth-onset cases)
    on_headers, on_rows = parse_table_header_and_rows(extract_block(tex, "table", "onset"))
    expected_on_headers = [
        r"$n$",
        r"$z = t/X_{\max}$",
        r"Smooth ratio $\sin^2\theta / z$",
        r"Upper bound $4z$",
        r"$\sqrt{2ft}$ ratio",
    ]
    need(
        on_headers == expected_on_headers,
        f"Unexpected onset headers: got {on_headers!r}, expected {expected_on_headers!r}",
    )
    checked += len(expected_on_headers)
    need(len(on_rows) == len(data["smooth_onset"]), "onset row count mismatch")
    for row, s in zip(on_rows, data["smooth_onset"]):
        need(int(parse_math_token(row[0])) == s["n"], f"onset n mismatch: {row[0]}")
        need(F(parse_math_token(row[1])) == F(s["z_str"]), f"onset z mismatch: {row[1]}")
        checked += 2
        checked += check_decimal_match(parse_math_token(row[2]), s["absorbed_over_target"], f"onset n={s['n']} ratio")
        checked += check_decimal_match(parse_math_token(row[3]), s["upper_bound_4z"], f"onset n={s['n']} bound")
        checked += check_decimal_match(parse_math_token(row[4]), s["sqrt_onset_ratio"], f"onset n={s['n']} sqrt")

    # 4. Inline quantitative summary block (bind input parameters AND outputs dynamically)
    inline = extract_block(tex, "inline", "summary_numbers")
    cc = data["contact_cuts"]
    oa = data["optical_additive"]
    dr = data["reversible_drift"]
    hd = data["hermitian_demo"]
    checks_inline = [
        (r"P_\\times = ([0-9.]+)", cc["balanced_spectator"]["p_cross_direct"], "balanced spectator P_x"),
        (r"gives \$P_\\times = ([0-9.]+)\$", cc["momentum_split"]["p_cross_direct"], "momentum split P_x"),
        (r"cut \(\$E_1 = 0\.5, E_2 = 1\.5\$\) gives \$P_\\times = ([0-9.]+)\$", cc["asymmetric_energy"]["p_cross_direct"], "asymmetric P_x"),
        (r"identically to \$([0-9.]+ \\times 10\^\{-[0-9]+\})\$", oa["arm_floor"], "arm floor"),
        (r"identical response \$([0-9.]+ \\times 10\^\{-[0-9]+\})\$", oa["combined_n1"], "additive alias response"),
        (r"amplify the radius by \$([0-9.]+)\$", dr["gain_float"], "reversible drift gain"),
        (r"continuous maximum of \$([0-9.]+)\\,m\$", hd["max_abs_diff_continuous"], "continuous hermitian max gap"),
    ]
    for pattern, expected, label in checks_inline:
        m = re.search(pattern, inline)
        need(m is not None, f"Missing inline number for {label}")
        checked += check_decimal_match(m.group(1), expected, label)
    # Bind inline input parameters explicitly against recomputed data
    need(f"$q = m^2 = {int(oa['q'])}$" in inline, "Missing optical q parameter in inline summary")
    need(r"$\varepsilon = 10^{-4}$" in inline and math.isclose(oa["eps"], 1e-4, rel_tol=0, abs_tol=1e-18), "Missing optical eps parameter")
    need(r"$b = 1 + \varepsilon$, $u = h = 0$" in inline, "Missing arm-imbalance input specification")
    need(r"$u = \varepsilon$, $b = 1 + \varepsilon$, $h = \varepsilon$" in inline, "Missing combined-perturbation input specification")
    expected_m_str = data["yoyo_cells"][0]["m"]
    expected_r_str = r"R_{\mathrm{phys}} \in \{" + ", ".join(c["R_phys"] for c in data["yoyo_cells"]) + r"\}"
    expected_f_str = "f \\in \\{" + ", ".join(c["f"] for c in data["yoyo_cells"]) + "\\}"
    expected_b_str = "T m^2 \\in \\{" + ", ".join(c["budget_Tm2"] for c in data["yoyo_cells"]) + "\\}"
    need(f"$m = {expected_m_str}$" in inline, f"Missing yo-yo mass m={expected_m_str}")
    need(expected_r_str in inline, f"Missing yo-yo radii: {expected_r_str}")
    need(expected_f_str in inline, f"Missing exact rational yo-yo tractions: expected {expected_f_str!r}")
    need(expected_b_str in inline, f"Missing exact rational yo-yo budgets: expected {expected_b_str!r}")
    need(f"$\\lambda = {dr['lam_str']}$, ${dr['steps']}$ cycles" in inline, "Missing reversible drift input parameters")
    checked += 9

    # 5. Theorem-scoped inequalities & whitespace-normalized flip guards
    def extract_theorem(label: str) -> str:
        pat = r"\\begin\{theorem\}.*?\\label\{" + re.escape(label) + r"\}(.*?)\\end\{theorem\}"
        hits = re.findall(pat, tex, re.S)
        need(len(hits) == 1, f"Expected single theorem block for {label}, found {len(hits)}")
        return hits[0]

    def norm_math(s: str) -> str:
        return re.sub(r"\s+", "", s)

    theorem_checks = [
        ("thm:ledger", r"L+C=Mt,\qquadL+A=B,\qquad|B|\le2RM"),
        ("thm:ledger", r"(1+\kappa)L\le\kappaMt+2RM"),
        ("thm:ledger", r"2L\leMt+2RM"),
        ("thm:ledger", r"C\ge\frac{Mt}{2}-RM"),
        ("thm:cut", r"P_\times=\frac{2E_1E_2+|\vp_1|^2+|\vp_2|^2}{M^2}"),
        ("thm:rigid", r"e_i+p_i\ge2|j_i|"),
        ("thm:trains", r"2f_nr_{n+1}=1"),
    ]
    for lbl, expected_norm in theorem_checks:
        blk = norm_math(extract_theorem(lbl))
        need(expected_norm in blk, f"Missing key formula inside theorem {lbl}: {expected_norm}")
        checked += 1

    tex_norm = norm_math(tex)
    forbidden_flips_norm = [
        r"2L\geMt+2RM",
        r"2L\geqMt+2RM",
        r"C\le\frac{Mt}{2}-RM",
        r"C\leq\frac{Mt}{2}-RM",
        r"(1+\kappa)L\ge\kappaMt+2RM",
        r"|B|\ge2RM",
        r"|B|\geq2RM",
        r"e_i+p_i\le2|j_i|",
        r"e_i+p_i\leq2|j_i|",
    ]
    for bad in forbidden_flips_norm:
        need(bad not in tex_norm, f"Flipped inequality detected: {bad}")
        checked += 1

    # 6. TikZ plotted curves: verify exact abscissa sequence + ordinates (tolerance 0.002)
    curve_specs = [
        (
            "kappa_r0",
            [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0],
            lambda x: 2.0 * e.kappa_light_fraction_bound(x, 0.0),
            2e-3,
        ),
        (
            "kappa_r01",
            [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0],
            lambda x: 2.0 * e.kappa_light_fraction_bound(x, 0.1),
            2e-3,
        ),
        (
            "optical",
            [round(0.1 * i, 3) for i in range(65)],
            lambda x: 8.0 * e.two_arm_intensity(1.0, (x / 0.8) * (math.pi / 2.0)),
            2e-3,
        ),
        (
            "spike_esc",
            [round(0.7 * i, 3) for i in range(1, 9)],
            lambda x: 8.0 * data["dark_trains"][round(x / 0.7) - 1]["I_esc_at_spike"],
            2e-3,
        ),
        (
            "spike_fix",
            [round(0.7 * i, 3) for i in range(1, 9)],
            lambda x: 8.0 * data["dark_trains"][round(x / 0.7) - 1]["I_fix_at_spike"],
            2e-3,
        ),
        (
            "hermitian_curve",
            [round(0.3 * i, 3) for i in range(21)],
            lambda x: 2.6 * e.finite_hermitian_two_level_demo(x / 6.0, 1.0, 1.0)["S_analytic"],
            2e-3,
        ),
    ]
    for name, expected_xs, fn, tol in curve_specs:
        blk = extract_block(tex, "plot", name)
        pts = [(float(xs), float(ys)) for xs, ys in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", blk)]
        need(len(pts) == len(expected_xs), f"plot:{name} has {len(pts)} points, expected exact grid size {len(expected_xs)}")
        for (gx, gy), ex in zip(pts, expected_xs):
            need(abs(gx - ex) <= 1e-6, f"plot:{name} abscissa mismatch: printed {gx}, expected {ex}")
            exp = fn(gx)
            need(abs(gy - exp) <= tol, f"plot:{name} ordinate mismatch at x={gx}: printed {gy}, expected {exp:.6f}")
            checked += 1

    return checked


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    n = check((here / "main.tex").read_text(encoding="utf-8"))
    print(f"[Calculated] {n} checked items in main.tex agree with the companion model.")
