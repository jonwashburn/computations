#!/usr/bin/env python3
"""
Automated LaTeX-to-code consistency verifier for:
  Coherent Motion, Fundamental Clocks, and Storage-Ring Bounds

Reads main.tex and regenerated fixtures.json, checking a comprehensive suite of
displayed rational fractions, numerical values, inequality directions, theorem
and table provenance tags, and counterexamples. Exits nonzero on any mismatch.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Refusing to run under -O / PYTHONOPTIMIZE; runtime assertions must stay active.")


def check_manuscript(tex_text: str, fx: dict) -> list[str]:
    failures: list[str] = []

    def require_pattern(label: str, pattern: str) -> None:
        if not re.search(pattern, tex_text, flags=re.S):
            failures.append(f"MISSING/MISMATCH [{label}]: pattern {pattern!r} not found in main.tex")

    def forbid_pattern(label: str, pattern: str) -> None:
        m = re.search(pattern, tex_text, flags=re.I)
        if m:
            failures.append(f"FORBIDDEN [{label}]: matched {m.group(0)!r}")

    # 1. Exact SI speed of light
    assert fx["si_c_m_s"] == 299792458
    require_pattern("SI speed of light", r"299\\,792\\,458")

    # 2. Radar & dark-fringe five settings (including sharp 4/25, sum-avg 4/33, and a=9/10 qualification)
    rd = fx["radar_and_dark_fringe"]
    assert rd["up_coeff_sq_sum"] == "11/4"
    assert rd["down_coeff_sq_sum"] == "89/100"
    assert rd["min_dark_share_conservative"] == "1/9"
    assert rd["min_dark_share_sum_avg"] == "4/33"
    assert rd["min_dark_share_sharp_max_setting"] == "4/25"
    assert rd["a90_ratio_exact"] == "3249/52900"
    require_pattern("minimax bound", r"a\s*\\ge\s*\\frac\{r-1\}\{r\+1\}")
    require_pattern("moving zero boosted (3/2, 7/6)", r"\(3/2,0,0,7/6\)")
    require_pattern("reference boosted (3/4, 5/4)", r"\(3/4,0,0,5/4\)")
    require_pattern("contrast bound 11/4 <= 3", r"&\\le\s*\\frac\{11\}\{4\}\\left\[S.*&\\le\s*3\\left\[S")
    require_pattern("sharp sum 11/4 witness", r"\\partial_t\\psi_0\s*=\s*-8/3.*\\partial_z\\psi_0\s*=\s*6")
    require_pattern("sharp max dark 4/25", r"\\ge\s*\\frac\{4\}\{25\}\\,S")
    require_pattern("sharp 4/25 witness", r"\\partial_t\\psi_0\s*=\s*-5/3.*\\partial_z\\psi_0\s*=\s*3")
    require_pattern("up coeff sum 11/4", r"\\frac\{11\}\{4\}\s*\\le\s*3")
    require_pattern("down coeff sum 89/100", r"\\frac\{89\}\{100\}\s*\\le\s*3")
    require_pattern("a=9/10 dark-to-bright ratio", r"dark-to-bright ratio.*3249/52900")
    forbid_pattern("inverted bright-to-dark phrase", r"bright-to-dark ratio vanishes")
    require_pattern("varying eps 1/800", r"L u\^2/800")

    # 3. Clock-free finite discriminators (including corrected 137/7488 & four-count numbers)
    cf = fx["clock_free"]
    assert cf["three_arm"]["s13_exact_coeff"] == "137/7488"
    assert cf["three_arm"]["s1_exact_coeff"] == "-35/2496"
    s_t1 = next(x for x in cf["three_arm"]["samples"] if x["t"] == 1.0)
    assert abs(s_t1["S_a1"] - (-0.05964487)) < 1e-6
    assert abs(s_t1["S_a13"] - 0.14645981) < 1e-6
    s4_pi4 = next(x for x in cf["strict_positive_four_count"]["samples"] if abs(x["t"] - 0.785398) < 1e-4)
    assert abs(s4_pi4["F4_a1"] - (-5.82728687e-7)) < 1e-9
    assert abs(s4_pi4["F4_a13"] - 8.61357455e-7) < 1e-9
    require_pattern("three-arm S bounds +-t/80", r"S\(a=1\)\s*\\le\s*-\\frac\{t\}\{80\}.*S\(a=1/3\)\s*\\ge\s*\+\\frac\{t\}\{80\}")
    require_pattern("three-arm exact -35/2496", r"-\\frac\{35\}\{2496\}t")
    require_pattern("three-arm exact 137/7488", r"\\frac\{137\}\{7488\}t")
    forbid_pattern("stale erroneous 131/7488", r"131/7488|\\frac\{131\}\{7488\}")
    require_pattern("three-arm K=1 numerical S_a1", r"-0\.059645")
    require_pattern("three-arm K=1 numerical S_a13", r"\+0\.146460")
    require_pattern("recoil bit margin 1/1200", r"\\frac\{g\^2 t\^4\}\{1200\}")
    require_pattern("recoil bit 15/34", r"\\frac\{15\}\{34\}\(U - V\)")
    require_pattern("recoil signed first-order phase", r"-\\ii\s*\\frac\{b\}\{256\}\\,\\ee\^\{-\\ii t E_f\}\s*\\int_0\^t\s*\\ee\^\{-\\ii d s\}")
    require_pattern("recoil number-preserving compression", r"preserving each fixed photon-number subspace")
    require_pattern("recoil explicit binary instrument", r"\\frac\{16\}\{17\}U\s*\+\s*\\frac\{1\}\{17\}V")
    require_pattern("strict positive offset -1/16", r"-1/16")
    require_pattern("strict spectral floor 1/192", r"\\frac\{1\}\{192\}")
    require_pattern("strict Gershgorin K=1", r"0\.013021")
    require_pattern("four-count margin 1/68", r"-g\^2 t\^4/68")
    require_pattern("four-count tol 1/374", r"M/374")
    require_pattern("four-count rounded 0.0401", r"\+0\.0401\s*>\s*\+\\frac\{1\}\{30\}")
    require_pattern("four-count numerical F4_a1", r"-5\.827\s*\\times\s*10\^\{-7\}")
    require_pattern("four-count numerical F4_a13", r"\+8\.614\s*\\times\s*10\^\{-7\}")

    # 4. Scalar-flight network (with right-multiplied A_hat) & 8-diagonal counterexample
    sf = fx["scalar_flight"]
    assert sf["floor_wrong_prob_exact"] == "1/76800"
    assert sf["noncommuting_trace_identity_err"] < 1e-14
    assert abs(sf["lhs_at_h01"] - 0.53910045) < 1e-6
    assert abs(sf["rhs_at_delta_1_160"] - 0.5375) < 1e-6
    require_pattern("finite network bound", r"6\(1 - h\)\|?\\sin x\|?\s*\\le\s*2h \+ 15h\^2 \+ 30\\delta")
    require_pattern("repaired input-side A_hat_j", r"\\widehat\{A\}_j\(z\)\s*=\s*F_j\(z\)\\ee\^\{\+\\ii x\\sigma_j\}")
    require_pattern("1/76800 in abstract", r"error floor \$>\s*1/76800\$")
    require_pattern("1/76800 in summary table", r"\\le 1/3\$;\s*\$>\s*1/76800\$")
    require_pattern("1/76800 in Theorem 7", r"exceeds \$1/76800\$")
    require_pattern("1/76800 in proof", r"= 1/76800")
    require_pattern("lhs 0.539100", r"0\.539100")
    require_pattern("rhs 0.537500", r"0\.537500")
    require_pattern("staged actual err 0.004438", r"0\.004438")
    require_pattern("eight-diag speed 1/sqrt(3)", r"1/\\sqrt\{3\}\s*\\approx\s*0\.57735")
    require_pattern("eight-diag merger defect", r"2\\sin\(h/\\sqrt\{3\}\)")

    # 5. Brookhaven E821 & Bertozzi
    e8 = fx["e821_ring"]
    assert e8["a085_lhs_m"] == 33.32
    assert e8["a085_rhs_m"] == 33.26275
    assert abs(e8["stride_d_cap_m"] - 37.9467) < 1e-3
    require_pattern("E821 radius 7.112 m", r"7\.112\\text\{ m\}")
    require_pattern("E821 period 149 ns", r"149\\text\{ ns\}")
    require_pattern("E821 light travel 44.669 m", r"44\.669\\text\{ m\}")
    require_pattern("E821 chord sum 39.2 m", r"39\.2\\text\{ m\}")
    require_pattern("E821 a=0.85 LHS 33.32", r"33\.32\\text\{ m\}")
    require_pattern("E821 a=0.85 RHS 33.26275", r"33\.26275\\text\{ m\}")
    require_pattern("E821 inequality sign", r"a D\s*\\le\s*a\^2 T \+ \(1 - a\^2\)\\varepsilon")
    require_pattern("E821 root 0.851472", r"0\.851472")
    require_pattern("E821 stride cap 2846/75", r"\\frac\{2846\}\{75\}\s*\\approx\s*37\.947")
    require_pattern("E821 nominal a_min 0.9002", r"0\.9002")
    require_pattern("Bertozzi 141.45 < 192", r"141\.45\s*<\s*3\\cdot 8\^2\s*=\s*192")

    # 6. Berlin MLS & 23/450 six-port distance floor + saturation witness
    ml = fx["mls_meter_and_leak"]
    assert ml["a13_theorem_cap_exact_pA"] == 240.625
    assert ml["coherent_six_route_floor_exact"] == "23/450"
    assert ml["boosted_mean_speed_floor"] == "14/25"
    assert ml["six_route_saturation_witness"]["N_f"] == "153/49"
    assert ml["six_route_saturation_witness"]["J_f"] == "81/49"
    assert ml["six_route_saturation_witness"]["N_diff"] == "6/49"
    require_pattern("MLS circumference 48 m", r"48\\text\{ m\}")
    require_pattern("MLS bend radius 1.528 m", r"1\.528\\text\{ m\}")
    require_pattern("MLS freq 6.25 MHz", r"6\.25\\text\{ MHz\}")
    require_pattern("MLS counted inventory 541 pA", r"f Q\s*=\s*541\\text\{ pA\}")
    require_pattern("MLS optical transfer 527 pA", r"527\\text\{ pA\}")
    require_pattern("MLS a=1/3 240.625 < 241 pA", r"240\.625\s*<\s*241\\text\{ pA\}")
    require_pattern("MLS exact formula 8503/36 ~ 236.19 pA", r"\\frac\{8503\}\{36\}\s*\\approx\s*236\.19\\text\{ pA\}")
    require_pattern("MLS |a| > 7/10 = 0.70", r"\|a\|\s*>\s*7/10\s*=\s*0\.70")
    require_pattern("MLS a_crit 0.7237", r"0\.7237")
    require_pattern("MLS nominal 0.9748", r"0\.9748")
    require_pattern("MLS incoherent 1/3", r"\\int Y\^0\s*>\s*\\frac\{1\}\{3\}\s*T Q")
    require_pattern("MLS boosted mean 14/25", r"\\frac\{14\}\{25\}\s*\\int U")
    require_pattern("6-route 7|J| <= 3N + 18N", r"7\|\\vJ\(f_l\)\|\s*\\le\s*3 N\(f_l\) \+ 18 N\(f_l - g_l\)")
    require_pattern("6-route saturation 153/49, 81/49, 6/49", r"153/49.*81/49.*6/49")
    require_pattern("coherent 23/450 floor", r"\\frac\{23\}\{450\}\s*\\int U")
    require_pattern("six-port orthogonal projection", r"\\tfrac\{1\}\{3\}C C\^\\dagger f_l")
    require_pattern("23/450 pct 5.111%", r"5\.111\\%")

    # 7. Tilted-box representation counterexample, five-row tag-sorted imitation & twins
    im = fx["imitation_and_twins"]
    assert im["a13_twin_ratio_exact"] == "4/9"
    require_pattern("slower single-mode counterexample", r"S_\{a,k\}.*\(a - 1\)k\\sigma_z")
    require_pattern("five-row isometry", r"\\mathcal\{C\}_a\(r\)")
    require_pattern("direct down share (1-a)/2", r"\\frac\{1 - a\}\{2\}")
    require_pattern("bright z-approach path", r"bright \$z\$-approach \$\(0,0,0,u\)\$")
    forbid_pattern("retracted calibration-transfer claim", r"4F\(X\)\s*\+\s*F\(Y\)\s*=\s*0")
    require_pattern("twin ratio 4/9 in abstract", r"\(ratio \$4/9\$\)")
    require_pattern("twin ratio 4/9 in theorem", r"equals \$4/9\$ at \$a = 1/3\$")
    require_pattern("twin ratio 4/9 in proof", r"equal to \$4/9\$ at \$a = 1/3\$")

    # 8. Recoil ladder, screen bypass witness, moving dark plane, first partner direction, single donor
    rp = fx["recoil_passing_partners"]
    assert rp["screen_bypass_a13"]["lab_odds_ratio"] == "17/15"
    assert rp["moving_dark_plane"]["unseen_sum_a13"] == "8/9"
    assert rp["first_partner"]["a1_at_beta_3_5_behavior"] == "positive_half_of_lab"
    assert rp["single_donor"]["a13_exact_p_over_g"] == "2/3"
    require_pattern("dispersion curvature (1-a^2)(rg)^2", r"\(1 - a\^2\)\(r g\)\^2")
    require_pattern("cumulative recoil deficit (1-a)mg", r"E\(0\) - P\(0\)\s*\\ge\s*\(1 - a\) m g")
    require_pattern("screen bypass equal matrix witness", r"A\s*=\s*B\s*=\s*\\operatorname\{diag\}\(\\sqrt\{2/3\},\s*\\sqrt\{1/3\}\)")
    require_pattern("screen bypass 17/15", r"exactly \$17/15\$ of the screen inference")
    require_pattern("moving dark plane premise Delta E = a Delta P", r"\\Delta E\s*=\s*a\\Delta P")
    require_pattern("moving dark plane 8/9", r"\\frac\{8\}\{9\}\\Delta P")
    require_pattern("first partner formula", r"a\s*=\s*1 \+ \\frac\{2\(H - L - U\)\}\{U \+ V\}")
    require_pattern("first partner direction decreases by half", r"decreases by half to \$\+\\frac\{1\}\{2\}\\Delta_\{\\mathrm\{lab\}\}\$")
    forbid_pattern("erroneous first partner rise", r"rises by \$\+\\frac\{1\}\{2\}\\Delta")
    require_pattern("five-reading score distinct measured hats", r"S_5\s*=\s*6\(\\widehat\{H\}\s*-\s*\\widehat\{L\}\)\s*-\s*5\\widehat\{U\}\s*\+\s*\\widehat\{V\}\s*\+\s*4\\widehat\{Z\}")
    require_pattern("five-reading score error 22", r"22\\varepsilon")
    require_pattern("single donor p = 2/3 g", r"\\frac\{2\}\{3\}g")

    # 9. Provenance tags attached to theorems/tables/sections (not merely macro definitions)
    body = tex_text.split(r"\begin{document}", 1)[-1]
    assert fx["physical_identifications"]["provenance"] == "[Assumed]"
    assert len(fx["physical_identifications"]["items"]) >= 10
    thm_headers = re.findall(r"\\begin\{(?:theorem|proposition|lemma)\}\[([^\]]+)\]", body)
    if len(thm_headers) < 12:
        failures.append(f"Expected >= 12 tagged theorem/lemma/proposition headers, found {len(thm_headers)}")
    for hdr in thm_headers:
        if not any(tag in hdr for tag in (r"\Calc", r"\Input", r"\Assumed")):
            failures.append(f"UNTAGGED THEOREM HEADER: {hdr!r}")
    if body.count(r"\Calc") < 12 or body.count(r"\Input") < 4 or body.count(r"\Assumed") < 5:
        failures.append("Insufficient provenance tag usage inside document body.")

    # 10. Typography & hygiene
    forbid_pattern("em dash", r"\u2014|---")
    forbid_pattern("unresolved placeholder", r"\b(TODO|FIXME|TBD|XXX)\b")

    return failures


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: check_paper.py <main.tex> <fixtures.json>")
    tex_path = Path(sys.argv[1]).resolve()
    fx_path = Path(sys.argv[2]).resolve()
    tex_text = tex_path.read_text(encoding="utf-8")
    fx = json.loads(fx_path.read_text(encoding="utf-8"))
    failures = check_manuscript(tex_text, fx)
    if failures:
        print(f"check_paper: FAILED with {len(failures)} error(s):")
        for f in failures:
            print("  -", f)
        raise SystemExit(1)
    print(f"check_paper: PASS (all checked fractions, numerical values, inequality directions, counterexamples, and theorem tags verified in {tex_path.name}).")


if __name__ == "__main__":
    main()
