#!/usr/bin/env python3
"""
Adversarial mutation test suite for:
  Coherent Motion, Fundamental Clocks, and Storage-Ring Bounds

Deliberately injects mathematical, sign, direction, rational-fraction, and
inequality defects into copies of main.tex (when present) and tests exact
admissible boundary witnesses against the solver's inequalities.
"""
from __future__ import annotations

import json
import math
import os
import sys
from fractions import Fraction
from pathlib import Path

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Refusing to run under -O / PYTHONOPTIMIZE; runtime assertions must stay active.")


def main() -> None:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root))
    sys.path.insert(0, str(root / "model"))

    import check_paper
    import engine

    fx = json.loads((root / "model/fixtures.json").read_text(encoding="utf-8"))
    tex_path = root / "main.tex"
    if not tex_path.is_file():
        sibling = root.parent / "paper/main.tex"
        if sibling.is_file():
            tex_path = sibling

    caught = 0
    total_mutations = 0
    if tex_path.is_file():
        tex = tex_path.read_text(encoding="utf-8")

        # Baseline must pass cleanly
        base_fail = check_paper.check_manuscript(tex, fx)
        assert not base_fail, f"Baseline manuscript failed: {base_fail}"

        mutations = [
            ("flip_inequality_radar", "a \\ge \\frac{r-1}{r+1}", "a \\le \\frac{r-1}{r+1}"),
            ("flip_inequality_E821", "a D \\le a^2 T + (1 - a^2)\\varepsilon", "a D \\ge a^2 T + (1 - a^2)\\varepsilon"),
            ("swap_sign_three_arm", "S(a=1) \\le -\\frac{t}{80}", "S(a=1) \\ge +\\frac{t}{80}"),
            ("corrupt_three_arm_137", "\\frac{137}{7488}t", "\\frac{131}{7488}t"),
            ("corrupt_four_count_num", "-5.827 \\times 10^{-7}", "+5.827 \\times 10^{-7}"),
            ("corrupt_sharp_4_25", "\\ge \\frac{4}{25}\\,S", "\\ge \\frac{4}{33}\\,S"),
            ("corrupt_recoil_sign", "\\int_0^t \\ee^{-\\ii d s}", "\\int_0^t \\ee^{+\\ii d s}"),
            ("corrupt_network_ahat", "\\widehat{A}_j(z) = F_j(z)\\ee^{+\\ii x\\sigma_j}", "\\widehat{A}_j(z) = \\ee^{+\\ii x\\sigma_j}F_j(z)"),
            ("corrupt_five_reading_hats", "6(\\widehat{H} - \\widehat{L}) - 5\\widehat{U} + \\widehat{V} + 4\\widehat{Z}", "6(H - L) - 5U + V + 4Z"),
            ("corrupt_first_partner_dir", "decreases by half to $+\\frac{1}{2}\\Delta_{\\mathrm{lab}}$", "rises by $+\\frac{1}{2}\\Delta_{\\mathrm{lab}}$"),
            ("corrupt_MLS_cap_241", "240.625 < 241\\text{ pA}", "240.625 < 541\\text{ pA}"),
            ("corrupt_23_450_floor", "\\frac{23}{450} \\int U", "\\frac{23}{400} \\int U"),
            ("corrupt_1_76800", "1/76800", "1/7680"),
            ("corrupt_twin_ratio_4_9", "4/9", "5/9"),
            ("corrupt_screen_bypass_17_15", "17/15", "16/15"),
            ("corrupt_E821_33p32", "33.32\\text{ m}", "33.20\\text{ m}"),
            ("drop_theorem_tag", "[Two-observer minimax speed bound, \\Calc]", "[Two-observer minimax speed bound]"),
            ("inject_placeholder", "Several results above", "TODO: Several results above"),
            ("inject_em_dash", "the third quantity", "the third quantity---and"),
        ]
        total_mutations = len(mutations)

        for name, old, new in mutations:
            assert old in tex, f"Mutation anchor missing in main.tex for {name}: {old!r}"
            mutated = tex.replace(old, new, 1)
            errs = check_paper.check_manuscript(mutated, fx)
            assert errs, f"Adversarial mutation NOT caught: {name}"
            caught += 1

    # Solver-level adversarial checks (always run, with or without main.tex)
    # 1. Non-positive boost ratio r must be rejected by radar_boost
    try:
        engine.radar_boost(0.0, 1.0, 0.0)
        raise AssertionError("radar_boost failed to reject r = 0")
    except ValueError:
        pass

    # 2. Sub-unit boost ratio r < 1 must be rejected by radar_minimax_cap
    try:
        engine.radar_minimax_cap(0.5)
        raise AssertionError("radar_minimax_cap failed to reject r < 1")
    except ValueError:
        pass

    # 3. Verify 8-diagonal counterexample genuinely breaks cross-momentum conservation
    d_samples = fx["scalar_flight"]["eight_diagonal"]["merger_defect_samples"]
    assert all(abs(row["defect"] - 2.0 * math.sin(row["h"] / math.sqrt(3.0))) < 1e-7 and row["defect"] > 0.1 for row in d_samples)

    # 4. Exact admissible 6-port saturation witness: equality at coeff 18, strict failure at coeff 17
    inv_rt2 = 1.0 / math.sqrt(2.0)
    g_sat = engine.encode_six_port(inv_rt2, inv_rt2)
    f_sat = tuple((9.0 / 7.0 if idx == 0 else 6.0 / 7.0) * g_sat[idx] for idx in range(6))
    nf_sat, jf_sat = engine.six_port_stats(f_sat)
    ndiff_sat = sum(abs(f_sat[k] - g_sat[k]) ** 2 for k in range(6))
    assert abs(nf_sat - 153.0 / 49.0) < 1e-13
    assert abs(jf_sat - 81.0 / 49.0) < 1e-13
    assert abs(ndiff_sat - 6.0 / 49.0) < 1e-13
    assert abs(7.0 * jf_sat - (3.0 * nf_sat + 18.0 * ndiff_sat)) < 1e-13
    assert 7.0 * jf_sat > 3.0 * nf_sat + 17.0 * ndiff_sat

    # 5. Verify E821 bound flips from FAIL to PASS across a = 0.8515
    d_low = 0.85 * 46.0 + ((1.0 - 0.85 ** 2) / 0.85) * 0.1
    d_high = 0.86 * 46.0 + ((1.0 - 0.86 ** 2) / 0.86) * 0.1
    assert d_low < 39.2 < d_high

    # 6. Verify periodic momentum wrapping on L_0 = 12 maps +6 to -6 and -7 to +5
    assert engine.centered_rep(6, 12) == -6
    assert engine.centered_rep(-7, 12) == 5

    # 7. Verify dark-fringe universal 1/9 fails at a = 9/10 and sharp individual optimum 4/25 is attained
    a90 = Fraction(9, 10)
    m90 = Fraction(3, 4) * (1 - a90 * a90)
    b90 = (5 - 3 * a90) / 4
    assert (m90 / b90) ** 2 == Fraction(3249, 52900) < Fraction(1, 9)
    assert fx["radar_and_dark_fringe"]["min_dark_share_sharp_max_setting"] == "4/25"
    assert fx["radar_and_dark_fringe"]["min_random_max_dark_share_300_trials"] >= 0.16 - 1e-9

    # 8. Verify noncommuting trace identity fails for left-multiplication and holds for right-multiplication
    x_test = 0.31
    rot_p = engine.exp_minus_i_pauli(0, -x_test)
    p_hat = engine.mat2_mul(engine.SX, engine.mat2_mul(engine.mat2_dag(engine.SZ), engine.mat2_mul(engine.SZ, rot_p)))
    p_left = engine.mat2_mul(engine.SX, engine.mat2_mul(engine.mat2_dag(engine.SZ), engine.mat2_mul(rot_p, engine.SZ)))
    want = 2j * math.sin(x_test)
    assert abs((p_hat[0][0] + p_hat[1][1]) - want) < 1e-15
    assert abs((p_left[0][0] + p_left[1][1]) - want) > 0.5

    # 9. Verify calibration-transfer counterexample: F(x) = (|x0|^2 - |x1|^2)/2 is unitary-mixing invariant
    #    and vanishes on X0 = (1,1)/sqrt(2), yet F((0,1)) = -1/2 != 0
    def f_dev(row: tuple[complex, complex]) -> float:
        return 0.5 * (abs(row[0]) ** 2 - abs(row[1]) ** 2)

    x0 = (1.0 / math.sqrt(2.0) + 0j, 1.0 / math.sqrt(2.0) + 0j)
    y0 = (0j, 1.0 + 0j)
    assert abs(f_dev(x0)) < 1e-15 and abs(f_dev(y0) - (-0.5)) < 1e-15
    # Arbitrary unitary mix preserves F(x) + F(y) identically
    c_u, s_u = math.cos(0.7), math.sin(0.7) * 1j
    xm = (c_u * x0[0] + s_u * y0[0], c_u * x0[1] + s_u * y0[1])
    ym = (-s_u.conjugate() * x0[0] + c_u * y0[0], -s_u.conjugate() * x0[1] + c_u * y0[1])
    assert abs((f_dev(xm) + f_dev(ym)) - (f_dev(x0) + f_dev(y0))) < 1e-15

    # 10. Verify positive_free_only strictly excludes zero-energy boundary (kin_eff == 0)
    st_zero, _ = engine.build_axial_sector(0, k_max=0, a=1.0, b=0.0, grid_n=0, offset=0.0, positive_free_only=True)
    assert all(pz != 0 for pz, _, _ in st_zero)

    # 11. Construct explicit 4x4 parity-preserving (non-number-preserving) compressed interaction matrix W'
    #     on span{i, f, q=(q0+qH)/sqrt2, r=(r0+rH)/sqrt2} and verify direct matrix multiplication (W')^3
    #     yields unbounded |<f|(W')^3|i>| growing as sqrt(B+2) (explaining Theorem 6's number-preserving condition)
    g = 1.0 / 256.0
    b_large = 100000
    w_fi = g
    w_qi = 1j * g / math.sqrt(2.0)
    w_rf = g / math.sqrt(2.0)
    w_rq = g * math.sqrt(b_large + 2) / 2.0
    W4 = [
        [0j, w_fi.conjugate(), w_qi.conjugate(), 0j],
        [w_fi, 0j, 0j, w_rf.conjugate()],
        [w_qi, 0j, 0j, w_rq.conjugate()],
        [0j, w_rf, w_rq, 0j],
    ]
    # Verify Hermiticity of compressed matrix W4
    for r_i in range(4):
        for c_i in range(4):
            assert abs(W4[r_i][c_i] - W4[c_i][r_i].conjugate()) < 1e-15

    def mat4_mul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]

    W4_3 = mat4_mul(mat4_mul(W4, W4), W4)
    # Entry (f=1, i=0) of W4^3 equals g^3 * (2 + i*sqrt(B+2)/4), exceeding 72*g^3 (= 6 * 12g^3)
    want_fi = (g ** 3) * (2.0 + 1j * math.sqrt(b_large + 2) / 4.0)
    assert abs(W4_3[1][0] - want_fi) < 1e-18
    assert abs(W4_3[1][0]) > 72.0 * (g ** 3)

    if total_mutations:
        print(f"test_adversarial: PASS ({caught}/{total_mutations} manuscript mutations caught + 11/11 solver invariants verified).")
    else:
        print("test_adversarial: PASS (no main.tex present; 11/11 solver invariants verified).")


if __name__ == "__main__":
    main()
