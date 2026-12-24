#!/usr/bin/env python3
"""Pure-Python standard-library verification engine for:
'Light Modes, Identical Electrons, and Finite Preparation in Charged Exchange Dynamics'
by Jonathan Washburn (Recognition Physics Research Institute, Austin, Texas).

Zero third-party dependencies. Deterministic single-threaded arithmetic.
Refuses -O / PYTHONOPTIMIZE so all runtime assertions remain active.
"""
from __future__ import annotations

import cmath
import hashlib
import json
import math
import sys
from itertools import product
from pathlib import Path
from typing import Any

if not __debug__ or sys.flags.optimize:
    raise SystemExit("Refusing optimized run (-O / PYTHONOPTIMIZE).")

# ---------------------------------------------------------------------------
# Pure-Python dense complex linear algebra and matrix exponential
# ---------------------------------------------------------------------------

CMat = list[list[complex]]
CVec = list[complex]


def zeros(n: int) -> CMat:
    return [[0.0j for _ in range(n)] for _ in range(n)]


def eye(n: int) -> CMat:
    m = zeros(n)
    for i in range(n):
        m[i][i] = 1.0 + 0.0j
    return m


def mat_add(a: CMat, b: CMat) -> CMat:
    n = len(a)
    return [[a[i][j] + b[i][j] for j in range(n)] for i in range(n)]


def mat_scale(c: complex, a: CMat) -> CMat:
    n = len(a)
    return [[c * a[i][j] for j in range(n)] for i in range(n)]


def mat_mul(a: CMat, b: CMat) -> CMat:
    n = len(a)
    out = zeros(n)
    for i in range(n):
        ai = a[i]
        oi = out[i]
        for k in range(n):
            aik = ai[k]
            if aik == 0.0j:
                continue
            bk = b[k]
            for j in range(n):
                oi[j] += aik * bk[j]
    return out


def mat_vec(a: CMat, v: CVec) -> CVec:
    return [sum(row[j] * v[j] for j in range(len(v))) for row in a]


def mat_dag(a: CMat) -> CMat:
    n = len(a)
    return [[a[j][i].conjugate() for j in range(n)] for i in range(n)]


def mat_frob(a: CMat) -> float:
    return math.sqrt(sum(abs(x) ** 2 for row in a for x in row))


def mat_max_diff(a: CMat, b: CMat) -> float:
    n = len(a)
    return max(abs(a[i][j] - b[i][j]) for i in range(n) for j in range(n))


def mat_expm(a: CMat, order: int = 20) -> CMat:
    """Scaling-and-squaring degree-20 Taylor matrix exponential in double precision."""
    fnorm = mat_frob(a)
    s = max(0, math.ceil(math.log2(max(fnorm, 1e-16) / 0.25))) if fnorm > 0.25 else 0
    scaled = mat_scale(1.0 / (2 ** s), a)
    res = eye(len(a))
    term = eye(len(a))
    for k in range(1, order + 1):
        term = mat_scale(1.0 / k, mat_mul(term, scaled))
        res = mat_add(res, term)
    for _ in range(s):
        res = mat_mul(res, res)
    return res


def exp_minus_i_t_H(H: CMat, t: float) -> CMat:
    """Verify Hermiticity of H, compute exp(-i t H), and verify unitarity residual < 1e-12."""
    h_err = mat_max_diff(H, mat_dag(H))
    assert h_err < 1e-13, f"Non-Hermitian generator error {h_err}"
    U = mat_expm(mat_scale(-1j * t, H))
    err = mat_max_diff(mat_mul(mat_dag(U), U), eye(len(H)))
    assert err < 1e-12, f"Unitarity error {err}"
    return U


# ---------------------------------------------------------------------------
# PART I: Counting Modes of Light & Static-to-Radiative Calibration
# ---------------------------------------------------------------------------

def part1_pushforward_check() -> dict[str, Any]:
    """Verify exact pushforward d^2a d^2b -> (pi/4) d^3p / |p| on the smooth test function
    f(K, p) = (K^2 + p_3^2) exp(-K) = 2(x^2 + y^2) exp(-(x + y)), exact integral 8 pi^2.
    """
    exact = 8.0 * math.pi ** 2
    M = 2000
    R = 36.0

    def simp(fn, a: float, b: float, n: int) -> float:
        step = (b - a) / n
        acc = fn(a) + fn(b)
        for k in range(1, n):
            acc += (4.0 if k % 2 == 1 else 2.0) * fn(a + k * step)
        return acc * step / 3.0

    i0 = simp(lambda x: math.exp(-x), 0.0, R, M)
    i2 = simp(lambda x: (x * x) * math.exp(-x), 0.0, R, M)
    lhs = (math.pi ** 2) * 4.0 * i2 * i0
    radial = simp(lambda K: (K ** 3) * math.exp(-K), 0.0, R, M)
    angular = simp(lambda mu: 1.0 + mu * mu, -1.0, 1.0, 200)
    rhs = (math.pi ** 2 / 2.0) * radial * angular
    assert abs(lhs - exact) < 1e-6 and abs(rhs - exact) < 1e-6
    return {
        "provenance": "[Calculated]",
        "exact_value": round(exact, 12),
        "lhs_c2_quadrature": round(lhs, 12),
        "rhs_cone_quadrature": round(rhs, 12),
        "abs_diff_lhs_exact": abs(lhs - exact),
        "abs_diff_rhs_exact": abs(rhs - exact),
    }


def part1_free_book_three_state() -> dict[str, Any]:
    """Direct matrix exponential of the 3-state momentum-conserving Hamiltonian H_b."""
    t = 1e-3
    rows = []
    for b in [0.0, 0.5, 1.0, 2.0]:
        H = [
            [0.0 + 0j, 1.0 + 0j, b + 0j],
            [1.0 + 0j, 2.0 + 0j, b + 0j],
            [b + 0j, b + 0j, 2.0 + 0j],
        ]
        U = exp_minus_i_t_H(H, t)
        p_transfer = abs(U[1][0]) ** 2 / (t * t)
        p_photon = abs(U[2][0]) ** 2 / (t * t)
        assert abs(p_transfer - 1.0) < 2e-5
        assert abs(p_photon - b * b) < 2e-4
        rows.append({
            "b": b,
            "t": t,
            "transfer_rate_over_t2": round(p_transfer, 8),
            "photon_rate_over_t2": round(p_photon, 8),
            "exact_photon_limit": round(b * b, 8),
        })
    return {
        "provenance": "[Calculated]",
        "rows": rows,
    }


def _pulse_integral_simpson(s: float, beta: float, mu: float, panels: int = 2048) -> complex:
    """Composite Simpson quadrature of I = int_0^{2pi} sin(x) exp(i s [x - beta*mu*(1 - cos x)]) dx."""
    assert panels % 2 == 0
    h = 2.0 * math.pi / panels
    acc = 0.0j
    for k in range(panels + 1):
        x = k * h
        w = 1.0 if (k == 0 or k == panels) else (4.0 if k % 2 == 1 else 2.0)
        val = math.sin(x) * cmath.exp(1j * s * (x - beta * mu * (1.0 - math.cos(x))))
        acc += w * val
    return acc * (h / 3.0)


def _pulse_integral_series(s: float, beta: float, mu: float, deg: int = 26) -> tuple[float, float]:
    """Double-precision degree-26 Fourier-series evaluation of D/D_* = (s*(1-mu^2)/pi^2) |I|^2
    with analytic series truncation remainder bound 4|z|^{deg+1}/(deg+1)!.

    Dropping the constant phase exp(-i s beta mu), with z = s * beta * mu:
      I_0 = int_0^{2pi} sin(x) exp(i s x) exp(i z cos x) dx.
    Expanding exp(i z cos x) = sum_{n=0}^{deg} (i z)^n / n! * 2^{-n} sum_{k=0}^n C(n,k) exp(i(2k-n)x),
    each elementary integral uses the exact formula:
      int_0^{2pi} sin(x) exp(i alpha x) dx = (1 - exp(2pi i alpha)) / (1 - alpha^2)  (alpha != +-1),
      +i pi at alpha = +1, and -i pi at alpha = -1.
    """
    z = s * beta * mu
    total = 0.0j
    fact = 1.0
    for n in range(deg + 1):
        if n > 0:
            fact *= n
        coeff_n = ((1j * z) ** n) / (fact * (2.0 ** n))
        inner = 0.0j
        binom = 1
        for k in range(n + 1):
            if k > 0:
                binom = binom * (n - k + 1) // k
            alpha = s + (2 * k - n)
            if abs(alpha - 1.0) < 1e-13:
                jval = 1j * math.pi
            elif abs(alpha + 1.0) < 1e-13:
                jval = -1j * math.pi
            else:
                jval = (1.0 - cmath.exp(2j * math.pi * alpha)) / (1.0 - alpha * alpha)
            inner += binom * jval
        total += coeff_n * inner
    rem = 4.0 * (abs(z) ** (deg + 1)) / math.factorial(deg + 1)
    pref = s * (1.0 - mu * mu) / (math.pi ** 2)
    val = pref * (abs(total) ** 2)
    trunc_err = pref * (2.0 * abs(total) * rem + rem * rem)
    return val, trunc_err


def part1_pulse_spectrum() -> dict[str, Any]:
    """Directional photon spectrum table, series-vs-Simpson check, and continuous angular curves."""
    beta_ref = 0.6
    angles_deg = [0, 30, 60, 90]
    table_rows = []
    max_method_diff = 0.0
    for deg in angles_deg:
        theta = math.radians(deg)
        mu = math.cos(theta)
        row: dict[str, Any] = {"theta_deg": deg, "mu": round(mu, 10)}
        for label, s in [("s_1", 1.0), ("s_3_2", 1.5)]:
            I_simp = _pulse_integral_simpson(s, beta_ref, mu, panels=2048)
            v_simp = (s * (1.0 - mu * mu) / (math.pi ** 2)) * (abs(I_simp) ** 2)
            v_ser, err_ser = _pulse_integral_series(s, beta_ref, mu, deg=26)
            diff = abs(v_simp - v_ser)
            max_method_diff = max(max_method_diff, diff)
            assert diff < 1e-11, f"Spectrum mismatch at deg={deg}, s={s}: {diff}"
            assert err_ser < 1e-12, f"Series truncation remainder too large: {err_ser}"
            row[label] = round(v_ser, 6)
            row[label + "_full"] = v_ser
            row[label + "_series_trunc_bound"] = err_ser
        table_rows.append(row)

    assert table_rows[0]["s_1"] == 0.0 and table_rows[0]["s_3_2"] == 0.0
    assert table_rows[1]["s_1"] == 0.233592 and table_rows[1]["s_3_2"] == 0.117698
    assert table_rows[2]["s_1"] == 0.733282 and table_rows[2]["s_3_2"] == 0.314300
    assert table_rows[3]["s_1"] == 1.000000 and table_rows[3]["s_3_2"] == 0.389073

    curves: dict[str, list[dict[str, float]]] = {}
    for beta in [0.0, 0.3, 0.6, 0.8]:
        for s in [1.0, 1.5]:
            key = f"beta_{beta:.1f}_s_{s:.1f}"
            pts = []
            for deg in range(0, 181, 3):
                mu = math.cos(math.radians(deg))
                v_ser, _ = _pulse_integral_series(s, beta, mu, deg=26)
                pts.append({"theta_deg": deg, "ratio": round(v_ser, 8)})
            curves[key] = pts

    abs_examples = [
        {"q_sq": 1.0, "beta": 0.6, "per_hz_density": round(1.0 * 0.36 / 4.0, 6)},
        {"q_sq": 2.0, "beta": 0.6, "per_hz_density": round(2.0 * 0.36 / 4.0, 6)},
    ]
    assert abs_examples[0]["per_hz_density"] == 0.09
    assert abs_examples[1]["per_hz_density"] == 0.18

    return {
        "provenance": "[Calculated]",
        "beta_ref": beta_ref,
        "table": table_rows,
        "max_quadrature_vs_series_diff": max_method_diff,
        "absolute_per_hz_examples": abs_examples,
        "curves": curves,
    }


def part1_lienard_and_box_modes() -> dict[str, Any]:
    """Verify cycle-averaged Lienard power closed form and periodic-box mode count convergence."""
    power_rows = []
    max_power_err = 0.0
    for beta in [0.0, 0.2, 0.4, 0.6, 0.8]:
        exact = (4.0 - 3.0 * beta * beta) / (12.0 * ((1.0 - beta * beta) ** 1.5))
        M = 2048
        h = math.pi / M
        acc = 0.0
        for k in range(M + 1):
            x = k * h
            w = 1.0 if (k == 0 or k == M) else (4.0 if k % 2 == 1 else 2.0)
            s = math.sin(x)
            c = math.cos(x)
            acc += w * (c * c) / ((1.0 - beta * beta * s * s) ** 3)
        num = (2.0 / (3.0 * math.pi)) * acc * (h / 3.0)
        err = abs(num - exact)
        max_power_err = max(max_power_err, err)
        assert err < 1e-12
        power_rows.append({
            "beta": beta,
            "exact_dimless_power": round(exact, 10),
            "quadrature_dimless_power": round(num, 10),
            "abs_err": err,
            "larmor_ratio": round(exact / (1.0 / 3.0), 8),
        })

    R = 10.0
    continuum = (R ** 3) / (3.0 * math.pi ** 2)
    box_rows = []
    for L in [4, 8, 12, 16]:
        nmax = int(math.floor(R * L / (2.0 * math.pi)))
        r2_lim = (R * L / (2.0 * math.pi)) ** 2 + 1e-12
        cnt = 0
        for mx in range(-nmax, nmax + 1):
            for my in range(-nmax, nmax + 1):
                for mz in range(-nmax, nmax + 1):
                    if mx == 0 and my == 0 and mz == 0:
                        continue
                    if mx * mx + my * my + mz * mz <= r2_lim:
                        cnt += 1
        density = 2.0 * cnt / (L ** 3)
        box_rows.append({
            "L": L,
            "nonzero_lattice_points": cnt,
            "total_polarized_modes": 2 * cnt,
            "modes_per_volume": round(density, 6),
            "continuum_limit": round(continuum, 6),
            "rel_err": round(abs(density - continuum) / continuum, 6),
        })
    return {
        "provenance": "[Calculated]",
        "lienard_rows": power_rows,
        "max_lienard_err": max_power_err,
        "box_R": R,
        "box_continuum_density": round(continuum, 6),
        "box_rows": box_rows,
    }


# ---------------------------------------------------------------------------
# PART II: Identical Electrons: 24-Page Book, Mixtures, Vacancy & Rank-1 Silence
# ---------------------------------------------------------------------------

def _bare_6x6(u: float) -> CMat:
    """Exact 6x6 block B(u) of the 24-page interacting charged book."""
    return [
        [1.0 + 0j, u / 4.0 + 0j, u / 2.0 + 0j, u / 2.0 + 0j, 1.0 + 0j, 0.0 + 0j],
        [u / 4.0 + 0j, 1.0 + 0j, u / 2.0 + 0j, u / 2.0 + 0j, 0.0 + 0j, 1.0 + 0j],
        [u / 2.0 + 0j, u / 2.0 + 0j, 1.0 + 0j, u / 4.0 + 0j, 0.0 + 0j, 0.0 + 0j],
        [u / 2.0 + 0j, u / 2.0 + 0j, u / 4.0 + 0j, 1.0 + 0j, 0.0 + 0j, 0.0 + 0j],
        [1.0 + 0j, 0.0 + 0j, 0.0 + 0j, 0.0 + 0j, 1.5 + 0j, u + 0j],
        [0.0 + 0j, 1.0 + 0j, 0.0 + 0j, 0.0 + 0j, u + 0j, 1.5 + 0j],
    ]


def part2_twenty_four_page_book() -> dict[str, Any]:
    """Build full 24x24 interacting charged book H(u), verify symmetries, exact amplitudes,
    time curves, unrounded short-time Taylor limits, and two-writing mixtures P = 2 w I.
    """
    u = 1.0
    B = _bare_6x6(u)
    H24 = zeros(24)
    for s in range(4):
        for i in range(6):
            for j in range(6):
                H24[s * 6 + i][s * 6 + j] = B[i][j]

    spin_flip = [0, 2, 1, 3]
    base_flip = [1, 0, 3, 2, 5, 4]
    P_rho = zeros(24)
    for s in range(4):
        for b in range(6):
            P_rho[spin_flip[s] * 6 + base_flip[b]][s * 6 + b] = 1.0 + 0j

    base_mirror = [0, 1, 3, 2, 4, 5]
    P_mir = zeros(24)
    for s in range(4):
        for b in range(6):
            P_mir[s * 6 + base_mirror[b]][s * 6 + b] = 1.0 + 0j

    comm_rho = mat_max_diff(mat_mul(P_rho, H24), mat_mul(H24, P_rho))
    comm_mir = mat_max_diff(mat_mul(P_mir, H24), mat_mul(H24, P_mir))
    assert comm_rho < 1e-15 and comm_mir < 1e-15

    inv_s2 = 1.0 / math.sqrt(2.0)
    B_plus = [
        [1.0 + u / 4.0 + 0j, u + 0j, 1.0 + 0j],
        [u + 0j, 1.0 + u / 4.0 + 0j, 0.0 + 0j],
        [1.0 + 0j, 0.0 + 0j, 1.5 + u + 0j],
    ]
    B_minus = [
        [1.0 - u / 4.0 + 0j, 0.0 + 0j, 1.0 + 0j],
        [0.0 + 0j, 1.0 - u / 4.0 + 0j, 0.0 + 0j],
        [1.0 + 0j, 0.0 + 0j, 1.5 - u + 0j],
    ]

    def eval_raw_at_t(t: float) -> dict[str, float]:
        U24 = exp_minus_i_t_H(H24, t)
        psi_plus = [0.0j] * 24
        psi_plus[0] = inv_s2
        psi_plus[1] = inv_s2
        psi_minus = [0.0j] * 24
        psi_minus[0] = inv_s2
        psi_minus[1] = -inv_s2
        psi_opp_m = [0.0j] * 24
        psi_opp_m[1 * 6 + 0] = inv_s2
        psi_opp_m[2 * 6 + 1] = -inv_s2
        psi_opp_p = [0.0j] * 24
        psi_opp_p[1 * 6 + 0] = inv_s2
        psi_opp_p[2 * 6 + 1] = inv_s2

        out_p = mat_vec(U24, psi_plus)
        out_m = mat_vec(U24, psi_minus)
        out_om = mat_vec(U24, psi_opp_m)
        out_op = mat_vec(U24, psi_opp_p)

        def coinc_prob(v: CVec) -> float:
            return sum(abs(v[s * 6 + 2]) ** 2 + abs(v[s * 6 + 3]) ** 2 for s in range(4))

        def emit_prob(v: CVec) -> float:
            return sum(abs(v[s * 6 + 4]) ** 2 + abs(v[s * 6 + 5]) ** 2 for s in range(4))

        D = U24[2][0]
        X = U24[2][1]
        assert abs(D - X) < 1e-14, f"Reflection symmetry D==X violated: {abs(D - X)}"
        d2 = abs(D) ** 2

        p_par_m = coinc_prob(out_m)
        p_par_p = coinc_prob(out_p)
        p_opp_m = coinc_prob(out_om)
        p_opp_p = coinc_prob(out_op)
        e_p = emit_prob(out_p)
        e_m = emit_prob(out_m)

        Up3 = exp_minus_i_t_H(B_plus, t)
        Um3 = exp_minus_i_t_H(B_minus, t)
        assert abs(p_par_m) < 1e-26
        assert abs(p_par_p - 4.0 * d2) < 1e-13
        assert abs(p_par_p - abs(Up3[1][0]) ** 2) < 1e-13
        assert abs(p_opp_m - 2.0 * d2) < 1e-13
        assert abs(p_opp_p - 2.0 * d2) < 1e-13
        assert abs(e_p - abs(Up3[2][0]) ** 2) < 1e-13
        assert abs(e_m - abs(Um3[2][0]) ** 2) < 1e-13

        return {
            "t": t,
            "D_sq": d2,
            "P_par_minus": p_par_m,
            "P_par_plus": p_par_p,
            "P_opp_minus": p_opp_m,
            "P_opp_plus": p_opp_p,
            "P_emit_plus": e_p,
            "P_emit_minus": e_m,
        }

    def round_row(raw: dict[str, float]) -> dict[str, float]:
        return {
            "t": round(raw["t"], 6),
            "D_sq": round(raw["D_sq"], 10),
            "P_par_minus": round(raw["P_par_minus"], 12),
            "P_par_plus": round(raw["P_par_plus"], 10),
            "P_opp_minus": round(raw["P_opp_minus"], 10),
            "P_opp_plus": round(raw["P_opp_plus"], 10),
            "P_emit_plus": round(raw["P_emit_plus"], 10),
            "P_emit_minus": round(raw["P_emit_minus"], 10),
        }

    # Unrounded short-time scaling check at t = 1e-3 against exact O(t^2) Taylor expansions
    t_st = 1e-3
    st_raw = eval_raw_at_t(t_st)
    r_par_plus = st_raw["P_par_plus"] / (t_st * t_st)
    r_opp = st_raw["P_opp_minus"] / (t_st * t_st)
    r_emit_plus = st_raw["P_emit_plus"] / (t_st * t_st)
    r_emit_minus = st_raw["P_emit_minus"] / (t_st * t_st)
    # Exact Taylor series at u=1:
    #   P_{+,||}/t^2 = 1 - (2/3) t^2 + O(t^4)
    #   P_{opp}/t^2  = 1/2 - (1/3) t^2 + O(t^4)
    #   P_{emit,+}/t^2 = 1 - (51/64) t^2 + O(t^4)
    #   P_{emit,-}/t^2 = 1 - (65/192) t^2 + O(t^4)
    assert abs(r_par_plus - (1.0 - (2.0 / 3.0) * t_st * t_st)) < 1e-10
    assert abs(r_opp - (0.5 - (1.0 / 3.0) * t_st * t_st)) < 1e-10
    assert abs(r_emit_plus - (1.0 - (51.0 / 64.0) * t_st * t_st)) < 1e-10
    assert abs(r_emit_minus - (1.0 - (65.0 / 192.0) * t_st * t_st)) < 1e-10

    table_times = [0.1, 0.25, 0.5, 1.0, 1.5]
    table_rows = [round_row(eval_raw_at_t(t)) for t in table_times]
    curve_rows = [round_row(eval_raw_at_t(i * 0.05)) for i in range(61)]

    t_mix = 0.5
    U_mix = exp_minus_i_t_H(H24, t_mix)
    I_ref = 2.0 * (abs(U_mix[2][0]) ** 2)
    mix_rows = []
    for w in [0.0, 0.1, 0.25, 0.5, 0.75, 1.0]:
        psi_w = [0.0j] * 24
        sw = math.sqrt(w)
        s1w = math.sqrt(1.0 - w)
        psi_w[0] = (sw + 1j * s1w) * inv_s2
        psi_w[1] = (sw - 1j * s1w) * inv_s2
        p0_init = abs(psi_w[0]) ** 2
        p1_init = abs(psi_w[1]) ** 2
        assert abs(p0_init - 0.5) < 1e-14 and abs(p1_init - 0.5) < 1e-14
        out_w = mat_vec(U_mix, psi_w)
        p_coinc = sum(abs(out_w[s * 6 + 2]) ** 2 + abs(out_w[s * 6 + 3]) ** 2 for s in range(4))
        expected = 2.0 * w * I_ref
        assert abs(p_coinc - expected) < 1e-14
        mix_rows.append({
            "w": w,
            "init_page0_prob": round(p0_init, 8),
            "init_page1_prob": round(p1_init, 8),
            "P_coinc": round(p_coinc, 10),
            "exact_2wI": round(expected, 10),
            "ratio_over_I": round(p_coinc / I_ref, 8),
        })

    return {
        "provenance": "[Calculated]",
        "u": u,
        "commutator_rho": comm_rho,
        "commutator_mirror": comm_mir,
        "short_time_t": t_st,
        "short_time_ratios": {
            "P_par_plus_over_t2": round(r_par_plus, 10),
            "P_opp_over_t2": round(r_opp, 10),
            "P_emit_plus_over_t2": round(r_emit_plus, 10),
            "P_emit_minus_over_t2": round(r_emit_minus, 10),
        },
        "table_rows": table_rows,
        "mix_t": t_mix,
        "mix_I_ref": round(I_ref, 10),
        "mixture_rows": mix_rows,
        "curve_rows": curve_rows,
    }


def part2_vacancy_and_rank_one() -> dict[str, Any]:
    """1. Verify whole-state vacancy shear bound (C, D with divisor sqrt(3/2)) on n=2 and
          the n=4 two-mode counterexample eps(v0,v1)*eps(v2,v3) with/without a vacant mode.
       2. Build exact 15-state conserved-sector Hamiltonian for the resting-pair two-photon
          apparatus, compare rank-1 vs full-rank I_2 and an unequal complex full-rank matrix
          directly against the exact analytical Frobenius formula (1/2) ||M (F + F^T) M^T||_F^2.
    """
    def shear_excess(n_slots: int, n_modes: int, amp: dict[tuple[int, ...], complex], x: int, y: int) -> float:
        orig = sum(abs(v) ** 2 for v in amp.values())
        norm_c = 0.0
        norm_d = 0.0
        for u in product(range(n_modes), repeat=n_slots):
            has_x = x in u
            has_y = y in u
            div2 = 1.5 if (has_x != has_y) else 1.0
            choices_c = [[(x, 1.0), (y, 1.0)] if m == x else [(m, 1.0)] for m in u]
            choices_d = [[(x, -1.0), (y, 1.0)] if m == y else [(m, 1.0)] for m in u]
            val_c = 0.0j
            for pick in product(*choices_c):
                tup = tuple(p[0] for p in pick)
                w = 1.0
                for p in pick:
                    w *= p[1]
                val_c += w * amp.get(tup, 0.0j)
            val_d = 0.0j
            for pick in product(*choices_d):
                tup = tuple(p[0] for p in pick)
                w = 1.0
                for p in pick:
                    w *= p[1]
                val_d += w * amp.get(tup, 0.0j)
            norm_c += (abs(val_c) ** 2) / div2
            norm_d += (abs(val_d) ** 2) / div2
        return 0.5 * (norm_c + norm_d) - orig

    inv_s2 = 1.0 / math.sqrt(2.0)
    amp_anti = {(0, 1): inv_s2, (1, 0): -inv_s2}
    amp_sym = {(0, 1): inv_s2, (1, 0): inv_s2}
    ex_anti_01 = shear_excess(2, 3, amp_anti, 0, 1)
    ex_anti_02 = shear_excess(2, 3, amp_anti, 0, 2)
    ex_sym_01 = shear_excess(2, 3, amp_sym, 0, 1)
    ex_sym_02 = shear_excess(2, 3, amp_sym, 0, 2)
    assert abs(ex_anti_01) < 1e-14 and abs(ex_anti_02) < 1e-14
    # Exact weighted excess for normalized symmetric (0,1)+(1,0) on pair (0,1) is (2/3)|1/sqrt(2)+1/sqrt(2)|^2 = 4/3.
    assert abs(ex_sym_01 - 4.0 / 3.0) < 1e-14
    assert abs(ex_sym_02) < 1e-14

    eps = {(0, 1): 1.0, (1, 0): -1.0}
    amp_4 = {}
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                for d in (0, 1):
                    v = eps.get((a, b), 0.0) * eps.get((c, d), 0.0)
                    if v != 0.0:
                        amp_4[(a, b, c, d)] = v / 2.0
    ex_4_two_modes = shear_excess(4, 2, amp_4, 0, 1)
    ex_4_with_vacant = shear_excess(4, 3, amp_4, 0, 2)
    assert abs(ex_4_two_modes) < 1e-14
    assert abs(ex_4_with_vacant - 1.0) < 1e-14

    # 15-state conserved momentum-0 subspace for the resting-pair two-photon apparatus
    basis: list[tuple[int, int, tuple[int, int]]] = []
    for u0 in (0, 1):
        for u1 in (0, 1):
            basis.append((u0, u1, (0, 0)))
    for o in [(1, 0), (0, 1)]:
        for u0, u1 in [(2, 0), (2, 1), (0, 2), (1, 2)]:
            basis.append((u0, u1, o))
    for o in [(2, 0), (1, 1), (0, 2)]:
        basis.append((2, 2, o))
    assert len(basis) == 15
    b_idx = {st: i for i, st in enumerate(basis)}

    def mode_p(m: int) -> int:
        return -1 if m == 2 else 0

    def mode_s(m: int) -> int:
        return 0 if m == 0 else 1

    def build_rest_H(M_mat: list[list[complex]]) -> CMat:
        H = zeros(15)
        for i, (u0, u1, o) in enumerate(basis):
            H[i][i] += 0.5 * (mode_p(u0) ** 2 + mode_p(u1) ** 2) + (o[0] + o[1])
        for i, (u0, u1, o) in enumerate(basis):
            for j, (v0, v1, o2) in enumerate(basis):
                if i == j or o != o2:
                    continue
                if mode_s(u0) == mode_s(v0) and mode_s(u1) == mode_s(v1):
                    q = mode_p(u1) - mode_p(v1)
                    if q != 0 and mode_p(u0) == mode_p(v0) - q:
                        H[i][j] += 1.0 / (q * q)
        for j, (v0, v1, o) in enumerate(basis):
            for slot in (0, 1):
                x = v0 if slot == 0 else v1
                if x not in (0, 1):
                    continue
                u_tup = (2, v1) if slot == 0 else (v0, 2)
                for k in (0, 1):
                    o_new = (o[0] + (1 if k == 0 else 0), o[1] + (1 if k == 1 else 0))
                    if o_new[0] + o_new[1] > 2:
                        continue
                    i = b_idx[(u_tup[0], u_tup[1], o_new)]
                    amp = math.sqrt(o_new[k]) * M_mat[k][x]
                    H[i][j] += amp
                    H[j][i] += amp.conjugate()
        return H

    def analytic_t4_frobenius(M_mat: list[list[complex]], F_mat: list[list[complex]]) -> float:
        """Exact Theorem 9 leading coefficient: (1/2) || M (F + F^T) M^T ||_F^2."""
        J = [[F_mat[x][y] + F_mat[y][x] for y in range(2)] for x in range(2)]
        A = [[0.0j, 0.0j], [0.0j, 0.0j]]
        for k in range(2):
            for j in range(2):
                acc = 0.0j
                for x in range(2):
                    for y in range(2):
                        acc += M_mat[k][x] * J[x][y] * M_mat[j][y]
                A[k][j] = acc
        frob2 = sum(abs(A[k][j]) ** 2 for k in range(2) for j in range(2))
        return 0.5 * frob2

    M_rank1 = [[1.0 + 0j, 1.0 + 0j], [1.0 + 0j, 1.0 + 0j]]
    M_full = [[1.0 + 0j, 0.0 + 0j], [0.0 + 0j, 1.0 + 0j]]
    M_complex = [[1.0 + 0.5j, -0.3 + 0.7j], [0.4 - 0.2j, 1.2 + 0.1j]]
    H_r1 = build_rest_H(M_rank1)
    H_rf = build_rest_H(M_full)
    H_rc = build_rest_H(M_complex)

    assert abs(H_r1[b_idx[(1, 2, (1, 0))]][b_idx[(2, 1, (1, 0))]] - 1.0) < 1e-15

    def make_pair_vec(F_mat: list[list[complex]]) -> CVec:
        v = [0.0j] * 15
        for a in (0, 1):
            for b in (0, 1):
                v[b_idx[(a, b, (0, 0))]] = F_mat[a][b]
        return v

    F_dark = [[0.5 + 0j, -0.5 + 0j], [-0.5 + 0j, 0.5 + 0j]]
    F_bright = [[0.5 + 0j, 0.5 + 0j], [0.5 + 0j, 0.5 + 0j]]
    F_singlet = [[0.0j, inv_s2 + 0j], [-inv_s2 + 0j, 0.0j]]
    # Normalized general asymmetric complex two-electron state for analytical Eq. (22) check
    raw_c = [[0.6 + 0.2j, -0.3 + 0.5j], [0.1 - 0.4j, 0.2 + 0.3j]]
    nrm_c = math.sqrt(sum(abs(raw_c[a][b]) ** 2 for a in (0, 1) for b in (0, 1)))
    F_gen = [[raw_c[a][b] / nrm_c for b in (0, 1)] for a in (0, 1)]

    psi_dark = make_pair_vec(F_dark)
    psi_bright = make_pair_vec(F_bright)
    psi_singlet = make_pair_vec(F_singlet)
    psi_gen = make_pair_vec(F_gen)

    def two_photon_prob(H: CMat, psi: CVec, t: float) -> tuple[float, float]:
        U = exp_minus_i_t_H(H, t)
        out = mat_vec(U, psi)
        p2 = sum(abs(out[idx]) ** 2 for idx in (12, 13, 14))
        drift = math.sqrt(sum(abs(out[i] - psi[i]) ** 2 for i in range(15)))
        return p2, drift

    t_small = 0.02
    r1_dark_s, _ = two_photon_prob(H_r1, psi_dark, t_small)
    r1_dark_1, r1_dark_drift_1 = two_photon_prob(H_r1, psi_dark, 1.0)
    r1_bright_s, _ = two_photon_prob(H_r1, psi_bright, t_small)
    r1_singlet_1, _ = two_photon_prob(H_r1, psi_singlet, 1.0)

    rf_dark_s, _ = two_photon_prob(H_rf, psi_dark, t_small)
    rf_dark_1, rf_dark_drift_1 = two_photon_prob(H_rf, psi_dark, 1.0)
    rf_bright_s, _ = two_photon_prob(H_rf, psi_bright, t_small)
    rf_singlet_1, _ = two_photon_prob(H_rf, psi_singlet, 1.0)

    # Direct analytical-vs-Hamiltonian verification at t = 0.002 including unequal complex M
    t_tiny = 0.002
    r1_br_tiny, _ = two_photon_prob(H_r1, psi_bright, t_tiny)
    rf_dk_tiny, _ = two_photon_prob(H_rf, psi_dark, t_tiny)
    rc_gen_tiny, _ = two_photon_prob(H_rc, psi_gen, t_tiny)

    exact_r1_bright = analytic_t4_frobenius(M_rank1, F_bright)
    exact_rf_dark = analytic_t4_frobenius(M_full, F_dark)
    exact_rc_gen = analytic_t4_frobenius(M_complex, F_gen)
    assert abs(exact_r1_bright - 32.0) < 1e-13
    assert abs(exact_rf_dark - 2.0) < 1e-13
    assert abs(r1_br_tiny / (t_tiny ** 4) - exact_r1_bright) < 1e-3
    assert abs(rf_dk_tiny / (t_tiny ** 4) - exact_rf_dark) < 1e-4
    assert abs(rc_gen_tiny / (t_tiny ** 4) - exact_rc_gen) < 1e-3

    r1_dark_rate = r1_dark_s / (t_small ** 4)
    assert r1_dark_s < 1e-28 and r1_dark_rate < 1e-22 and r1_dark_1 < 1e-28 and r1_dark_drift_1 < 1e-13
    assert r1_singlet_1 < 1e-28 and rf_singlet_1 < 1e-28
    assert rf_dark_1 > 0.1 and rf_dark_drift_1 > 0.5

    # Noncollision-violating 21-state complete counterexample for Theorem 9:
    # Occupied modes 0 (p=+1), 1 (p=-1), spare mode 2 (p=0), common spin, fresh channels
    # k=0 (recoil +1), k=1 (recoil -1), M = I_2, PLUS one spare-mode vertex 2 -> 0 + gamma_{k=1}
    # (violating #(v_i=z)==n_fresh). Includes the COMPLETE 4-state input space V^2 and ALL
    # intermediate 1-photon and final 2-photon pages across all total-flow sectors (+2, 0, -2).
    nc_rules = [(0, 2, 0), (1, 2, 1), (2, 0, 1)]  # (from_mode, to_mode, fresh_channel)
    nc_set: set[tuple[int, int, tuple[int, int]]] = {(a, b, (0, 0)) for a in (0, 1) for b in (0, 1)}
    for _step in range(2):
        add = set()
        for v0, v1, o in nc_set:
            if o[0] + o[1] >= 2:
                continue
            for slot in (0, 1):
                m_from = v0 if slot == 0 else v1
                for fr, to, ch in nc_rules:
                    if m_from != fr:
                        continue
                    o_new = (o[0] + (1 if ch == 0 else 0), o[1] + (1 if ch == 1 else 0))
                    u_tup = (to, v1) if slot == 0 else (v0, to)
                    add.add((u_tup[0], u_tup[1], o_new))
        nc_set |= add
    nc_basis = sorted(nc_set, key=lambda st: (st[2][0] + st[2][1], st[2], st[0], st[1]))
    assert len(nc_basis) == 21, f"Expected 21 states in closed counterexample, got {len(nc_basis)}"
    nc_idx = {st: i for i, st in enumerate(nc_basis)}
    # Explicitly verify complete input space V^2, swap closure, and emission-path closure under M=I_2
    for a in (0, 1):
        for b in (0, 1):
            assert (a, b, (0, 0)) in nc_idx
            c0 = (1, 0) if a == 0 else (0, 1)
            c1 = (1, 0) if b == 0 else (0, 1)
            assert (2, b, c0) in nc_idx and (a, 2, c1) in nc_idx
            assert (2, 2, (c0[0] + c1[0], c0[1] + c1[1])) in nc_idx
    for v0, v1, o in nc_basis:
        assert (v1, v0, o) in nc_idx

    def nc_total_flow(st: tuple[int, int, tuple[int, int]]) -> int:
        mp = {0: 1, 1: -1, 2: 0}
        return mp[st[0]] + mp[st[1]] + st[2][0] - st[2][1]

    H_nc = zeros(len(nc_basis))
    for j, (v0, v1, o) in enumerate(nc_basis):
        for slot in (0, 1):
            m_from = v0 if slot == 0 else v1
            for fr, to, ch in nc_rules:
                if m_from != fr:
                    continue
                o_new = (o[0] + (1 if ch == 0 else 0), o[1] + (1 if ch == 1 else 0))
                if o_new[0] + o_new[1] > 2:
                    continue
                u_tup = (to, v1) if slot == 0 else (v0, to)
                st_new = (u_tup[0], u_tup[1], o_new)
                assert st_new in nc_idx
                i = nc_idx[st_new]
                assert nc_total_flow(st_new) == nc_total_flow((v0, v1, o))
                amp = math.sqrt(o_new[ch])
                H_nc[i][j] += amp
                H_nc[j][i] += amp
    # Verify slot-swap invariance and exact total-flow block-diagonality on all 21 states
    P_nc = zeros(len(nc_basis))
    for j, (v0, v1, o) in enumerate(nc_basis):
        P_nc[nc_idx[(v1, v0, o)]][j] = 1.0 + 0j
    assert mat_max_diff(mat_mul(P_nc, H_nc), mat_mul(H_nc, P_nc)) < 1e-15
    for i in range(len(nc_basis)):
        for j in range(len(nc_basis)):
            if nc_total_flow(nc_basis[i]) != nc_total_flow(nc_basis[j]):
                assert abs(H_nc[i][j]) < 1e-15
    psi_nc_alt = [0.0j] * len(nc_basis)
    psi_nc_alt[nc_idx[(0, 1, (0, 0))]] = inv_s2
    psi_nc_alt[nc_idx[(1, 0, (0, 0))]] = -inv_s2
    t_nc = 0.02
    out_nc = mat_vec(exp_minus_i_t_H(H_nc, t_nc), psi_nc_alt)
    nc_p2_over_t4 = sum(abs(out_nc[nc_idx[st]]) ** 2 for st in nc_basis if st[2][0] + st[2][1] == 2) / (t_nc ** 4)
    assert abs(nc_p2_over_t4 - 0.25) < 1e-3

    return {
        "provenance": "[Calculated]",
        "vacancy_shear": {
            "n2_antisym_excess_01": round(ex_anti_01, 14),
            "n2_antisym_excess_02": round(ex_anti_02, 14),
            "n2_sym_excess_01": round(ex_sym_01, 10),
            "n2_sym_excess_02": round(ex_sym_02, 10),
            "n4_eps_eps_2modes_excess": round(ex_4_two_modes, 14),
            "n4_eps_eps_with_vacant_excess": round(ex_4_with_vacant, 10),
        },
        "rank_one_silent_pair": {
            "t_small": t_small,
            "t_tiny": t_tiny,
            "rank1_dark_P2_at_t1": r1_dark_1,
            "rank1_dark_state_drift_at_t1": r1_dark_drift_1,
            "rank1_dark_P2_over_t4": r1_dark_rate,
            "rank1_bright_P2_over_t4": round(r1_bright_s / (t_small ** 4), 6),
            "rank1_bright_exact_t4": round(exact_r1_bright, 6),
            "rank1_singlet_P2_at_t1": r1_singlet_1,
            "fullrank_dark_P2_at_t1": round(rf_dark_1, 6),
            "fullrank_dark_state_drift_at_t1": round(rf_dark_drift_1, 6),
            "fullrank_dark_P2_over_t4": round(rf_dark_s / (t_small ** 4), 6),
            "fullrank_dark_exact_t4": round(exact_rf_dark, 6),
            "fullrank_bright_P2_over_t4": round(rf_bright_s / (t_small ** 4), 6),
            "fullrank_singlet_P2_at_t1": rf_singlet_1,
            "complex_M_gen_exact_t4": round(exact_rc_gen, 8),
            "complex_M_gen_num_t4_at_tiny": round(rc_gen_tiny / (t_tiny ** 4), 8),
            "noncollision_counterexample_states": len(nc_basis),
            "noncollision_counterexample_t": t_nc,
            "noncollision_counterexample_exact_t4": 0.25,
            "noncollision_counterexample_num_t4": round(nc_p2_over_t4, 6),
        },
    }


# ---------------------------------------------------------------------------
# PART III: Finite Preparation, Motion Laws, Coupled Axial & 3D Evolution
# ---------------------------------------------------------------------------

A_UNIT = math.pi / 6.0
T_TOTAL = math.pi / 2.0
GAMMA = 1.0 / 256.0


def _ramp(x: float) -> float:
    return min(1.0, max(0.0, x))


def _taper(x: float, y: float, z: float) -> float:
    a = A_UNIT
    return _ramp(min(x / a, (4 * a - x) / a, y / a, (4 * a - y) / a, 4 * z / a, (6 * a - 4 * z) / a))


def _meter(z: float) -> float:
    a = A_UNIT
    return _ramp(min((2 * z - 5 * a) / a, (11 * a - 2 * z) / a))


def _centered_coord(idx: int, N: int) -> float:
    """Periodic site index idx in 0..12N-1 mapped to centered coordinate in [-6a, 6a)."""
    side = 12 * N
    h = A_UNIT / N
    k = idx % side
    if k >= 6 * N:
        k -= side
    return k * h


def _centered_int(idx: int, N: int) -> int:
    side = 12 * N
    k = idx % side
    return k - side if k >= 6 * N else k


def _screen_pass_int(ix: int, iy: int, iz: int, N: int) -> bool:
    """Exact integer arithmetic calibrated floor screen: c_d = floor(16 * ic / N)."""
    cx = (16 * _centered_int(ix, N)) // N
    cy = (16 * _centered_int(iy, N)) // N
    cz = (16 * _centered_int(iz, N)) // N
    return (8 <= cx <= 56) and (8 <= cy <= 56) and (2 <= cz <= 22)


def _binary_hit_int(iz: int, N: int) -> bool:
    return ((16 * _centered_int(iz, N)) // N) >= 44


def part3_aperture_and_bounds() -> dict[str, Any]:
    """Verify exact grid site counts, acceptance >= 1/432, overlap >= 1/sqrt(72) > 1/10,
    coupled norm bound 2*gamma*T = pi/256 < 1/64, hit floor > 1/144, and per-offer > 1/62208.
    """
    grid_rows = []
    for N in [1, 2, 4, 8, 12]:
        side = 12 * N
        vol = side ** 3
        slab_vol = side * side * (2 * N)
        taper_sq = 0.0
        taper_sum = 0.0
        screen_cnt = 0
        xs = [_centered_coord(i, N) for i in range(4 * N + 1)]
        for ix in range(4 * N + 1):
            x = xs[ix]
            for iy in range(4 * N + 1):
                y = xs[iy]
                for iz in range(2 * N):
                    z = xs[iz]
                    f = _taper(x, y, z)
                    if f > 0.0:
                        taper_sq += f * f
                        taper_sum += f
                    if _screen_pass_int(ix, iy, iz, N):
                        screen_cnt += 1
        taper_acc = taper_sq / vol
        taper_ov = taper_sum / math.sqrt(taper_sq * slab_vol)
        screen_acc = screen_cnt / vol
        screen_ov = math.sqrt(screen_cnt / slab_vol)
        assert taper_acc >= 1.0 / 432.0 - 1e-15
        assert screen_acc >= 1.0 / 432.0 - 1e-15
        assert taper_ov >= 1.0 / math.sqrt(72.0) - 1e-12
        assert screen_ov >= 1.0 / math.sqrt(72.0) - 1e-12
        grid_rows.append({
            "N": N,
            "sites_per_axis": side,
            "taper_accept_prob": round(taper_acc, 8),
            "taper_slab_overlap": round(taper_ov, 8),
            "screen_accept_prob": round(screen_acc, 8),
            "screen_slab_overlap": round(screen_ov, 8),
        })

    inv_sqrt72 = 1.0 / math.sqrt(72.0)
    recoil_bound = 2.0 * GAMMA * T_TOTAL
    assert recoil_bound < 1.0 / 64.0
    amp_margin = 0.1 - 1.0 / 64.0
    hit_floor_sharp = amp_margin ** 2
    assert hit_floor_sharp > 1.0 / 144.0
    per_offer_floor = (1.0 / 432.0) * (1.0 / 144.0)
    assert abs(per_offer_floor - 1.0 / 62208.0) < 1e-16

    return {
        "provenance": "[Calculated] numerical quadrature and analytic constants",
        "inputs": {"a_unit": A_UNIT, "T_total": T_TOTAL, "gamma": GAMMA},
        "grid_rows": grid_rows,
        "analytic_constants": {
            "inv_sqrt_72": round(inv_sqrt72, 10),
            "two_gamma_T_exact": round(recoil_bound, 10),
            "one_over_64": round(1.0 / 64.0, 10),
            "amp_margin_27_320": round(amp_margin, 10),
            "hit_floor_729_102400": round(hit_floor_sharp, 10),
            "one_over_144": round(1.0 / 144.0, 10),
            "one_over_62208": round(per_offer_floor, 12),
            "one_over_288_blurred": round(1.0 / 288.0, 10),
        },
    }


def _fft_1d_mixed(vec: CVec, inverse: bool = False) -> CVec:
    """Exact pure-Python mixed-radix (factors 2 and 3, fallback naive) unitary 1D DFT."""
    n = len(vec)
    sgn = 1.0 if inverse else -1.0

    def rec(v: CVec) -> CVec:
        m = len(v)
        if m == 1:
            return v
        if m % 2 == 0:
            ev = rec(v[0::2])
            od = rec(v[1::2])
            half = m // 2
            out = [0.0j] * m
            for k in range(half):
                tw = cmath.exp(1j * sgn * 2.0 * math.pi * k / m) * od[k]
                out[k] = ev[k] + tw
                out[k + half] = ev[k] - tw
            return out
        if m % 3 == 0:
            a = rec(v[0::3])
            b = rec(v[1::3])
            c = rec(v[2::3])
            third = m // 3
            w1 = cmath.exp(1j * sgn * 2.0 * math.pi / 3.0)
            w2 = w1 * w1
            out = [0.0j] * m
            for k in range(third):
                t1 = cmath.exp(1j * sgn * 2.0 * math.pi * k / m) * b[k]
                t2 = cmath.exp(1j * sgn * 4.0 * math.pi * k / m) * c[k]
                out[k] = a[k] + t1 + t2
                out[k + third] = a[k] + w1 * t1 + w2 * t2
                out[k + 2 * third] = a[k] + w2 * t1 + w1 * t2
            return out
        out = [0.0j] * m
        for k in range(m):
            acc = 0.0j
            for j in range(m):
                acc += v[j] * cmath.exp(1j * sgn * 2.0 * math.pi * k * j / m)
            out[k] = acc
        return out

    raw = rec(vec)
    inv_sn = 1.0 / math.sqrt(n)
    return [x * inv_sn for x in raw]


def part3_coupled_axial_and_3d_simulation() -> dict[str, Any]:
    """1. Exact coupled 4-mode recoil axial control (spatially constant horizontal profile,
          K=0 cap applied to all three laws, gamma=1/256, 32-state conserved sectors, N=2,4).
       2. Exact 3D free-motion (gamma=0) Pauli evolution of the tapered aperture on N=1,2.
       3. Exact 3D free-motion calibrated digital lamp evaluation on both:
          (a) strictly admissible coherent cubes 1 <= M <= N across N in {2, 3, 4}, and
          (b) the N=2 progression M in {1, 2, 4, 8}.
    """
    mode_dirs = [+1, +1, -1, -1]
    mode_pols = [0, 1, 0, 1]
    occs = [(n0, n1, n2, n3) for n0 in (0, 1) for n1 in (0, 1) for n2 in (0, 1) for n3 in (0, 1)]
    occ_to_i = {o: i for i, o in enumerate(occs)}
    SIGMA = [
        [[0.0j, 1.0 + 0j], [1.0 + 0j, 0.0j]],
        [[0.0j, -1.0j], [1.0j, 0.0j]],
        [[1.0 + 0j, 0.0j], [0.0j, -1.0 + 0j]],
    ]

    def build_coupled_sector_H(N: int, Pz: int, scale_motion: float, scale_gamma: float, active_axis: int | None) -> CMat:
        H = zeros(32)
        for oi, o in enumerate(occs):
            light_flow = sum(o[q] * mode_dirs[q] for q in range(4))
            kz = _centered_int(Pz - light_flow, N)
            n_tot = sum(o)
            for s in (0, 1):
                idx = oi * 2 + s
                H[idx][idx] += float(n_tot)
                if active_axis is None or active_axis == 2:
                    H[idx][idx] += scale_motion * kz * (1.0 if s == 0 else -1.0)
            for q in range(4):
                if o[q] != 0:
                    continue
                pol = mode_pols[q]
                if active_axis is not None and active_axis != pol:
                    continue
                o_new = list(o)
                o_new[q] = 1
                oj = occ_to_i[tuple(o_new)]
                g_eff = scale_gamma * GAMMA
                mat_s = SIGMA[pol]
                for s_from in (0, 1):
                    for s_to in (0, 1):
                        val = g_eff * mat_s[s_to][s_from]
                        if val != 0.0j:
                            i_to = oj * 2 + s_to
                            i_fr = oi * 2 + s_from
                            H[i_to][i_fr] += val
                            H[i_fr][i_to] += val.conjugate()
        return H

    # Cross-check mixed-radix FFT against naive DFT on length 24
    test_v = [complex(math.cos(0.7 * j), math.sin(1.3 * j)) for j in range(24)]
    fft_v = _fft_1d_mixed(test_v, inverse=False)
    naive_v = [
        sum(test_v[j] * cmath.exp(-2j * math.pi * k * j / 24) for j in range(24)) / math.sqrt(24.0)
        for k in range(24)
    ]
    assert max(abs(fft_v[k] - naive_v[k]) for k in range(24)) < 1e-13

    # Verify per-channel short-time emission probability coefficient gamma^2 = 1/65536
    # and four-channel total 4*gamma^2 = 1/16384 on the 32-state coupled axial sector.
    t_ch = 1e-4
    U_ch = exp_minus_i_t_H(build_coupled_sector_H(2, 0, 1.0, 1.0, None), t_ch)
    v_vac = [0.0j] * 32
    v_vac[0] = 1.0 + 0j
    out_ch = mat_vec(U_ch, v_vac)
    single_channel_rates = []
    for q in range(4):
        occ_q = tuple(1 if j == q else 0 for j in range(4))
        oi = occ_to_i[occ_q]
        pq = abs(out_ch[oi * 2]) ** 2 + abs(out_ch[oi * 2 + 1]) ** 2
        rate_q = pq / (t_ch * t_ch)
        assert abs(rate_q - GAMMA * GAMMA) < 1e-11, f"Single-channel rate mismatch: {rate_q} vs {GAMMA**2}"
        single_channel_rates.append(rate_q)
    total_4ch_rate = sum(single_channel_rates)
    assert abs(total_4ch_rate - 4.0 * GAMMA * GAMMA) < 1e-10

    coupled_rows = []
    for N in [2, 4]:
        side = 12 * N
        h = A_UNIT / N
        raw_z = [_ramp(min(4.0 * _centered_coord(iz, N) / A_UNIT, (6.0 * A_UNIT - 4.0 * _centered_coord(iz, N)) / A_UNIT)) for iz in range(side)]
        nrm = math.sqrt(sum(v * v for v in raw_z))
        u_z = [complex(v / nrm, 0.0) for v in raw_z]
        u_hat = _fft_1d_mixed(u_z, inverse=False)

        def evolve_1d_coupled(law: str) -> tuple[float, float, float]:
            out_k = [[0.0j] * side for _ in range(32)]
            for Pz in range(side):
                v0 = [0.0j] * 32
                v0[0] = u_hat[Pz]
                if abs(v0[0]) < 1e-16:
                    continue
                if law == "original":
                    U = exp_minus_i_t_H(build_coupled_sector_H(N, Pz, 1.0, 1.0, None), T_TOTAL)
                elif law == "divided":
                    U = exp_minus_i_t_H(build_coupled_sector_H(N, Pz, 1.0 / 3.0, 1.0 / 3.0, None), T_TOTAL)
                else:
                    Uz = exp_minus_i_t_H(build_coupled_sector_H(N, Pz, 1.0, 1.0, 2), h)
                    Ux = exp_minus_i_t_H(build_coupled_sector_H(N, Pz, 1.0, 1.0, 0), h)
                    Uy = exp_minus_i_t_H(build_coupled_sector_H(N, Pz, 1.0, 1.0, 1), h)
                    U1 = mat_mul(Uy, mat_mul(Ux, Uz))
                    U = eye(32)
                    for _ in range(N):
                        U = mat_mul(U1, U)
                v_out = mat_vec(U, v0)
                for oi, o in enumerate(occs):
                    lf = sum(o[q] * mode_dirs[q] for q in range(4))
                    kz_mod = (Pz - lf) % side
                    for s in (0, 1):
                        out_k[oi * 2 + s][kz_mod] += v_out[oi * 2 + s]
            tot_norm = 0.0
            p_meter = 0.0
            p_bin = 0.0
            p_light = 0.0
            for ch in range(32):
                x_ch = _fft_1d_mixed(out_k[ch], inverse=True)
                ch_mass = sum(abs(a) ** 2 for a in x_ch)
                tot_norm += ch_mass
                if ch >= 2:
                    p_light += ch_mass
                for iz in range(side):
                    z = _centered_coord(iz, N)
                    prob = abs(x_ch[iz]) ** 2
                    p_meter += _meter(z) * prob
                    if _binary_hit_int(iz, N):
                        p_bin += prob
            assert abs(tot_norm - 1.0) < 1e-11
            return p_meter, p_bin, p_light

        orig_m, orig_b, orig_l = evolve_1d_coupled("original")
        ord_m, ord_b, _ = evolve_1d_coupled("ordered")
        div_m, _, div_l = evolve_1d_coupled("divided")
        assert orig_m > 0.98 and orig_b > 0.98
        assert ord_m < 1e-12 and ord_b < 1e-12
        assert abs(div_m - ord_m) < 1e-3
        coupled_rows.append({
            "N": N,
            "K": 0,
            "gamma": GAMMA,
            "orig_meter_prob": round(orig_m, 8),
            "ord_meter_prob": round(ord_m, 12),
            "div_meter_prob": round(div_m, 8),
            "orig_binary_prob": round(orig_b, 8),
            "ord_binary_prob": round(ord_b, 12),
            "orig_emitted_light_prob": round(orig_l, 8),
            "div_emitted_light_prob": round(div_l, 8),
        })

    # Exact 3D free Pauli evolution (SU(2) closed form) using fast separable mixed-radix FFT
    def su2_axis(axis: int, theta: float) -> tuple[complex, complex, complex, complex]:
        c = math.cos(theta)
        s = math.sin(theta)
        if axis == 2:
            return (complex(c, -s), 0.0j, 0.0j, complex(c, s))
        if axis == 0:
            return (complex(c, 0.0), complex(0.0, -s), complex(0.0, -s), complex(c, 0.0))
        return (complex(c, 0.0), complex(-s, 0.0), complex(s, 0.0), complex(c, 0.0))

    def su2_vec(kx: float, ky: float, kz: float, scale: float) -> tuple[complex, complex, complex, complex]:
        r = math.sqrt(kx * kx + ky * ky + kz * kz)
        if r == 0.0:
            return (1.0 + 0j, 0.0j, 0.0j, 1.0 + 0j)
        th = scale * r
        c = math.cos(th)
        s = math.sin(th) / r
        return (
            complex(c, -s * kz),
            complex(-s * ky, -s * kx),
            complex(s * ky, -s * kx),
            complex(c, s * kz),
        )

    def su2_mul(a: tuple[complex, complex, complex, complex], b: tuple[complex, complex, complex, complex]) -> tuple[complex, complex, complex, complex]:
        return (
            a[0] * b[0] + a[1] * b[2],
            a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2],
            a[2] * b[1] + a[3] * b[3],
        )

    def su2_pow(m: tuple[complex, complex, complex, complex], p: int) -> tuple[complex, complex, complex, complex]:
        res = (1.0 + 0j, 0.0j, 0.0j, 1.0 + 0j)
        base = m
        while p > 0:
            if p & 1:
                res = su2_mul(res, base)
            base = su2_mul(base, base)
            p >>= 1
        return res

    def fft_3d(arr: list[list[list[complex]]], inverse: bool = False) -> list[list[list[complex]]]:
        L = len(arr)
        t1 = [[_fft_1d_mixed(arr[x][y], inverse=inverse) for y in range(L)] for x in range(L)]
        t2 = [[[0.0j] * L for _ in range(L)] for _ in range(L)]
        for x in range(L):
            for z in range(L):
                col = _fft_1d_mixed([t1[x][y][z] for y in range(L)], inverse=inverse)
                for y in range(L):
                    t2[x][y][z] = col[y]
        t3 = [[[0.0j] * L for _ in range(L)] for _ in range(L)]
        for y in range(L):
            for z in range(L):
                col = _fft_1d_mixed([t2[x][y][z] for x in range(L)], inverse=inverse)
                for x in range(L):
                    t3[x][y][z] = col[x]
        return t3

    def digital_lamp_eval(x: float, y: float, z: float) -> int:
        c_aim = math.pi / 1536.0
        s_tot = 0
        for val in (x, y, z):
            j = math.floor(10000.0 * val)
            v = math.floor(10000.0 * (2.0 - 2.0 * math.cos(j / 10000.0 - c_aim)))
            s_tot += v
        return 1 if s_tot <= 2090 else 0

    def sim_3d_free(N: int, init_3d: list[list[list[complex]]], reader_fn, laws: tuple[str, ...] = ("original", "ordered", "divided")) -> dict[str, float]:
        L = 12 * N
        h = A_UNIT / N
        k_hat = fft_3d(init_3d, inverse=False)
        out = {}
        for law in laws:
            k0 = [[[0.0j] * L for _ in range(L)] for _ in range(L)]
            k1 = [[[0.0j] * L for _ in range(L)] for _ in range(L)]
            for ix in range(L):
                kx = _centered_int(ix, N)
                for iy in range(L):
                    ky = _centered_int(iy, N)
                    for iz in range(L):
                        amp = k_hat[ix][iy][iz]
                        if abs(amp) < 1e-16:
                            continue
                        kz = _centered_int(iz, N)
                        if law == "original":
                            m = su2_vec(kx, ky, kz, T_TOTAL)
                        elif law == "divided":
                            m = su2_vec(kx, ky, kz, T_TOTAL / 3.0)
                        else:
                            uz = su2_axis(2, h * kz)
                            ux = su2_axis(0, h * kx)
                            uy = su2_axis(1, h * ky)
                            m = su2_pow(su2_mul(uy, su2_mul(ux, uz)), N)
                        k0[ix][iy][iz] = m[0] * amp
                        k1[ix][iy][iz] = m[2] * amp
            x0 = fft_3d(k0, inverse=True)
            x1 = fft_3d(k1, inverse=True)
            prob = 0.0
            norm = 0.0
            for ix in range(L):
                cx = _centered_coord(ix, N)
                for iy in range(L):
                    cy = _centered_coord(iy, N)
                    for iz in range(L):
                        p = abs(x0[ix][iy][iz]) ** 2 + abs(x1[ix][iy][iz]) ** 2
                        norm += p
                        if p > 1e-18:
                            prob += reader_fn(cx, cy, _centered_coord(iz, N)) * p
            assert abs(norm - 1.0) < 1e-11
            out[law] = prob
        return out

    sim3d_taper_rows = []
    for N in [1, 2]:
        L = 12 * N
        arr = [[[0.0j] * L for _ in range(L)] for _ in range(L)]
        sq = 0.0
        for ix in range(L):
            cx = _centered_coord(ix, N)
            for iy in range(L):
                cy = _centered_coord(iy, N)
                for iz in range(L):
                    f = _taper(cx, cy, _centered_coord(iz, N))
                    if f > 0.0:
                        arr[ix][iy][iz] = complex(f, 0.0)
                        sq += f * f
        inv_n = 1.0 / math.sqrt(sq)
        for ix in range(L):
            for iy in range(L):
                for iz in range(L):
                    arr[ix][iy][iz] *= inv_n
        res = sim_3d_free(N, arr, lambda x, y, z: _meter(z))
        assert res["original"] >= 1.0 / 144.0
        assert res["ordered"] < 1e-12
        sim3d_taper_rows.append({
            "N": N,
            "original_hit": round(res["original"], 8),
            "ordered_hit": round(res["ordered"], 12),
            "divided_hit": round(res["divided"], 8),
            "orig_minus_ord": round(res["original"] - res["ordered"], 8),
            "div_minus_ord": round(res["divided"] - res["ordered"], 8),
        })

    # Strictly admissible (1 <= M <= N) multi-grid free-motion digital lamp evaluation (N=2, 3, 4)
    lamp_admissible_rows = []
    for N_g, Ms in [(2, [1, 2]), (3, [1, 3]), (4, [1, 2, 4])]:
        L_g = 12 * N_g
        for M_c in Ms:
            arr = [[[0.0j] * L_g for _ in range(L_g)] for _ in range(L_g)]
            amp_val = complex(1.0 / math.sqrt(M_c ** 3), 0.0)
            for ix in range(1, M_c + 1):
                for iy in range(1, M_c + 1):
                    for iz in range(1, M_c + 1):
                        arr[ix][iy][iz] = amp_val
            res = sim_3d_free(N_g, arr, digital_lamp_eval, laws=("ordered", "divided"))
            lamp_admissible_rows.append({
                "N": N_g,
                "M": M_c,
                "ordered_lamp": round(res["ordered"], 8),
                "divided_lamp": round(res["divided"], 8),
                "abs_diff": round(abs(res["ordered"] - res["divided"]), 8),
            })

    # Free-motion N=2 cube-width progression M in {1, 2, 4, 8}
    lamp_cube_rows = []
    N_lamp = 2
    L_lamp = 12 * N_lamp
    for M_cube in [1, 2, 4, 8]:
        arr = [[[0.0j] * L_lamp for _ in range(L_lamp)] for _ in range(L_lamp)]
        amp_val = complex(1.0 / math.sqrt(M_cube ** 3), 0.0)
        for ix in range(1, M_cube + 1):
            for iy in range(1, M_cube + 1):
                for iz in range(1, M_cube + 1):
                    arr[ix][iy][iz] = amp_val
        res = sim_3d_free(N_lamp, arr, digital_lamp_eval, laws=("ordered", "divided"))
        lamp_cube_rows.append({
            "N": N_lamp,
            "M": M_cube,
            "ordered_lamp": round(res["ordered"], 8),
            "divided_lamp": round(res["divided"], 8),
            "abs_diff": round(abs(res["ordered"] - res["divided"]), 8),
        })

    # Transverse Brillouin-zone wraparound regression for Lemma 3:
    # At N = 102 (= 4*25 + 2), B = (6N-1, 9N/2, 0), l = (1, 0, 0), t = T,
    # B + l wraps across q_x = +-pi from (pi - h, 3pi/4, 0) to (-pi, 3pi/4, 0).
    N_wrap = 102
    h_wrap = A_UNIT / N_wrap
    bx_w, by_w, bz_w = 6 * N_wrap - 1, (9 * N_wrap) // 2, 0
    u_q = su2_vec(bx_w, by_w, bz_w, T_TOTAL / 3.0)
    u_qp_wrap = su2_vec(-6 * N_wrap, by_w, bz_w, T_TOTAL / 3.0)
    m_wrap_re = (u_qp_wrap[0].conjugate() * u_q[0] + u_qp_wrap[2].conjugate() * u_q[2]).real
    qx_w, qy_w = h_wrap * bx_w, h_wrap * by_w
    rq_w = math.sqrt(qx_w * qx_w + qy_w * qy_w)
    m_cont_re = math.cos(A_UNIT * (qx_w / rq_w))
    wrap_discrepancy = abs(m_cont_re - m_wrap_re)
    wrap_exact_wrapped = -(7.0 / 25.0) * math.cos(2.0 * math.pi / 15.0)
    wrap_exact_cont = math.cos(2.0 * math.pi / 15.0)
    wrap_exact_limit = (32.0 / 25.0) * math.cos(2.0 * math.pi / 15.0)
    assert wrap_discrepancy > 1.16 and abs(wrap_discrepancy - wrap_exact_limit) < 0.02
    bx_i, by_i, bz_i = 3 * N_wrap, 3 * N_wrap, 0
    u_qi = su2_vec(bx_i, by_i, bz_i, T_TOTAL / 3.0)
    u_qpi = su2_vec(bx_i + 1, by_i, bz_i, T_TOTAL / 3.0)
    m_int_re = (u_qpi[0].conjugate() * u_qi[0] + u_qpi[2].conjugate() * u_qi[2]).real
    m_int_cont_re = math.cos(A_UNIT / math.sqrt(2.0))
    interior_discrepancy = abs(m_int_cont_re - m_int_re)
    assert interior_discrepancy < 0.005

    # Interacting 3D fixed-block test of Lemma 3 Eq. (30) with nonzero transverse momentum,
    # full 4-mode recoil (gamma = 1/256), transverse shift l = (1, 1, 0), trailing legs
    # s = 0 (t = T) and s = 1 (t = T - 2h), N in {12, 24}, plus K_0=0 vs n_tot<=2 Dyson check.
    def build_3d_block_H(N_b: int, B: tuple[int, int, int], occ_list: list[tuple[int, int, int, int]],
                         scale_motion: float, scale_gamma: float, active_axis: int | None) -> CMat:
        o_map = {o: i for i, o in enumerate(occ_list)}
        dim = 2 * len(occ_list)
        H = zeros(dim)
        bx, by, bz = B
        for oi, o in enumerate(occ_list):
            lf = sum(o[q] * mode_dirs[q] for q in range(4))
            kx = _centered_int(bx, N_b)
            ky = _centered_int(by, N_b)
            kz = _centered_int(bz - lf, N_b)
            n_tot = sum(o)
            for s in (0, 1):
                H[oi * 2 + s][oi * 2 + s] += float(n_tot)
            # Motion terms p_d * sigma_d
            axes = [0, 1, 2] if active_axis is None else [active_axis]
            p_vec = (kx, ky, kz)
            for ax in axes:
                mat_s = SIGMA[ax]
                coeff = scale_motion * p_vec[ax]
                if coeff != 0.0:
                    for sf in (0, 1):
                        for st in (0, 1):
                            if mat_s[st][sf] != 0.0j:
                                H[oi * 2 + st][oi * 2 + sf] += coeff * mat_s[st][sf]
            # Transverse recoil emission/absorption (pol in {0, 1})
            for q in range(4):
                pol = mode_pols[q]
                if active_axis is not None and active_axis != pol:
                    continue
                o_new = list(o)
                o_new[q] += 1
                t_new = tuple(o_new)
                if t_new not in o_map:
                    continue
                oj = o_map[t_new]
                g_eff = scale_gamma * GAMMA * math.sqrt(float(o_new[q]))
                mat_s = SIGMA[pol]
                for sf in (0, 1):
                    for st in (0, 1):
                        val = g_eff * mat_s[st][sf]
                        if val != 0.0j:
                            H[oj * 2 + st][oi * 2 + sf] += val
                            H[oi * 2 + sf][oj * 2 + st] += val.conjugate()
        return H

    def evolve_3d_block_vec(N_b: int, B: tuple[int, int, int], occ_list: list[tuple[int, int, int, int]],
                            law: str, trailing_s: int) -> CVec:
        h_b = A_UNIT / N_b
        dim = 2 * len(occ_list)
        v = [0.0j] * dim
        v[0] = 1.0 + 0j  # |0, up>
        m_cyc = N_b if trailing_s == 0 else (N_b - 1)
        t_tot = (3 * m_cyc + trailing_s) * h_b
        if law == "divided":
            U = exp_minus_i_t_H(build_3d_block_H(N_b, B, occ_list, 1.0 / 3.0, 1.0 / 3.0, None), t_tot)
            return mat_vec(U, v)
        Uz = exp_minus_i_t_H(build_3d_block_H(N_b, B, occ_list, 1.0, 1.0, 2), h_b)
        Ux = exp_minus_i_t_H(build_3d_block_H(N_b, B, occ_list, 1.0, 1.0, 0), h_b)
        Uy = exp_minus_i_t_H(build_3d_block_H(N_b, B, occ_list, 1.0, 1.0, 1), h_b)
        C1 = mat_mul(Uy, mat_mul(Ux, Uz))
        # Binary exponentiation for C1^{m_cyc}
        P = eye(dim)
        base = C1
        rem = m_cyc
        while rem > 0:
            if rem & 1:
                P = mat_mul(base, P)
            base = mat_mul(base, base)
            rem >>= 1
        if trailing_s == 1:
            P = mat_mul(Uz, P)
        elif trailing_s == 2:
            P = mat_mul(Ux, mat_mul(Uz, P))
        return mat_vec(P, v)

    def lemma3_pred(q: tuple[float, float, float], t_val: float, ell: tuple[int, int, int], law: str) -> complex:
        qx, qy, qz = q
        if law == "divided":
            r = math.sqrt(qx * qx + qy * qy + qz * qz)
            grad = (qx / r, qy / r, qz / r)
            wp = 0.5 * (1.0 + qz / r)
            wm = 0.5 * (1.0 - qz / r)
        else:
            cx, sx = math.cos(qx), math.sin(qx)
            cy, sy = math.cos(qy), math.sin(qy)
            cz, sz = math.cos(qz), math.sin(qz)
            ca = cx * cy * cz + sx * sy * sz
            sa = math.sqrt(max(0.0, 1.0 - ca * ca))
            grad = (
                (sx * cy * cz - cx * sy * sz) / sa,
                (cx * sy * cz - sx * cy * sz) / sa,
                (cx * cy * sz - sx * sy * cz) / sa,
            )
            # D_ord = e^{-i qy sy} e^{-i qx sx} e^{-i qz sz}; G_z = -Im(D_00)
            d_ord = su2_mul(su2_axis(1, qy), su2_mul(su2_axis(0, qx), su2_axis(2, qz)))
            gz_val = -d_ord[0].imag
            wp = 0.5 * (1.0 + gz_val / sa)
            wm = 0.5 * (1.0 - gz_val / sa)
        dot = ell[0] * grad[0] + ell[1] * grad[1] + ell[2] * grad[2]
        return wp * cmath.exp(1j * (t_val / 3.0) * dot) + wm * cmath.exp(-1j * (t_val / 3.0) * dot)

    ell_3d = (1, 1, 0)
    # Fixed interior scaled momentum q = (pi/3, pi/4, 7*pi/36) exact for N in {12, 24, 48}
    lemma3_3d_rows = []
    for N_b in (12, 24, 48):
        scale_n = N_b // 12
        B0 = (24 * scale_n, 18 * scale_n, 14 * scale_n)
        B1 = (B0[0] + ell_3d[0], B0[1] + ell_3d[1], B0[2] + ell_3d[2])
        h_b = A_UNIT / N_b
        q0 = (h_b * B0[0], h_b * B0[1], h_b * B0[2])
        for s_tr in (0, 1):
            t_val = T_TOTAL if s_tr == 0 else (T_TOTAL - 2.0 * h_b)
            row_entry: dict[str, Any] = {"N": N_b, "trailing_legs": s_tr}
            for law in ("divided", "ordered"):
                v0 = evolve_3d_block_vec(N_b, B0, occs, law, s_tr)
                v1 = evolve_3d_block_vec(N_b, B1, occs, law, s_tr)
                m_act = sum(v1[k].conjugate() * v0[k] for k in range(len(v0)))
                m_pr = lemma3_pred(q0, t_val, ell_3d, law)
                err = abs(m_act - m_pr)
                ratio_over_h = err / h_b
                assert ratio_over_h < 0.85, f"Lemma 3 3D block O(h) bound exceeded: {law} N={N_b} s={s_tr} err/h={ratio_over_h}"
                row_entry[f"{law}_err"] = round(err, 6)
                row_entry[f"{law}_err_over_h"] = round(ratio_over_h, 4)
            lemma3_3d_rows.append(row_entry)

    # Occupation-cap comparison at N=12, B=(24,18,14), t=T: K_0=0 (16 states) vs n_tot<=2 (15 states, with n_q=2 ladder sqrt(2))
    occs_ntot2 = [
        (n0, n1, n2, n3)
        for n0 in range(3) for n1 in range(3) for n2 in range(3) for n3 in range(3)
        if n0 + n1 + n2 + n3 <= 2
    ]
    assert len(occs_ntot2) == 15
    dyson_cap_diff = {}
    for law in ("divided", "ordered"):
        v_k0 = evolve_3d_block_vec(12, (24, 18, 14), occs, law, 0)
        v_n2 = evolve_3d_block_vec(12, (24, 18, 14), occs_ntot2, law, 0)
        map_k0 = {o: (v_k0[2 * i], v_k0[2 * i + 1]) for i, o in enumerate(occs)}
        map_n2 = {o: (v_n2[2 * i], v_n2[2 * i + 1]) for i, o in enumerate(occs_ntot2)}
        all_o = set(map_k0) | set(map_n2)
        diff2 = 0.0
        for o in all_o:
            a0, a1 = map_k0.get(o, (0.0j, 0.0j))
            b0, b1 = map_n2.get(o, (0.0j, 0.0j))
            diff2 += abs(a0 - b0) ** 2 + abs(a1 - b1) ** 2
        d_norm = math.sqrt(diff2)
        assert d_norm < 1e-4, f"Unexpected Dyson cap discrepancy for {law}: {d_norm}"
        dyson_cap_diff[law] = d_norm

    return {
        "provenance": "[Calculated]",
        "single_channel_recoil_check": {
            "t": t_ch,
            "gamma_sq_exact": GAMMA * GAMMA,
            "single_channel_rates": [round(r, 12) for r in single_channel_rates],
            "four_channel_total_rate": round(total_4ch_rate, 12),
        },
        "transverse_wraparound_check": {
            "N": N_wrap,
            "wrapped_inner_real": round(m_wrap_re, 8),
            "continuous_formula_real": round(m_cont_re, 8),
            "asymptotic_wrapped_real": round(wrap_exact_wrapped, 6),
            "asymptotic_continuous_real": round(wrap_exact_cont, 6),
            "wrap_discrepancy": round(wrap_discrepancy, 6),
            "asymptotic_discrepancy_limit": round(wrap_exact_limit, 6),
            "interior_discrepancy": round(interior_discrepancy, 6),
        },
        "interacting_3d_lemma3_check": {
            "ell": list(ell_3d),
            "q_scaled": [round(A_UNIT * 24 / 12, 6), round(A_UNIT * 18 / 12, 6), round(A_UNIT * 14 / 12, 6)],
            "rows": lemma3_3d_rows,
            "dyson_k0_vs_ntot2_norm_diff": dyson_cap_diff,
        },
        "coupled_axial_rows": coupled_rows,
        "sim3d_taper_rows": sim3d_taper_rows,
        "lamp_admissible_rows": lamp_admissible_rows,
        "lamp_cube_rows": lamp_cube_rows,
    }


def part3_controller_tree_and_margins() -> dict[str, Any]:
    """Verify:
      1. Reversible 1539-code controlled translation into [a/128, 7a/128] using exact integer
         arithmetic (and worst-case +-1 calibration perturbation) for N in {64, 96, 128}.
      2. Exact 6300-launch binary-tree decision bounds (k=21, miss<=1/5, false<=1/2000).
      3. Exact spill algebraic identity 9|U|^2 + 72|U-V|^2 - 8|V|^2 = |9U - 8V|^2.
      4. Open momentum box |q_d - pi/4| <= 1/8 group-velocity bound (max |grad alpha_ord| < 0.68),
         normalized box volume 1/(512 pi^3) > (1/136)^2, and lamp score margins (0.130 < 0.2081 < 0.2099 < 0.264).
      5. Asymptotic decay of the weighted-overlap error bound z(N, R) with R = floor(N^{1/4}).
    """
    ctrl_rows = []
    for N in [64, 80, 96, 128]:
        side = 12 * N
        min_ic_out = 10 ** 9
        max_ic_out = -(10 ** 9)
        cal_min_ic = 10 ** 9
        cal_max_ic = -(10 ** 9)
        seen_out = set()
        for idx in range(side):
            ic = _centered_int(idx, N)
            k = (128 * ic) // N
            assert -769 <= k <= 769
            lbl = (k + 769) % 1539
            shift_cells = (4 * N - N * k) // 128
            out_idx = (idx + shift_cells) % side
            out_ic = _centered_int(out_idx, N)
            min_ic_out = min(min_ic_out, out_ic)
            max_ic_out = max(max_ic_out, out_ic)
            cal_min_ic = min(cal_min_ic, out_ic)
            cal_max_ic = max(cal_max_ic, out_ic)
            # Check exact range [a/128, 7a/128] <=> N <= 128 * out_ic <= 7*N
            assert N <= 128 * out_ic <= 7 * N
            key = (out_idx, lbl)
            assert key not in seen_out
            seen_out.add(key)
            k_rec = lbl - 769
            shift_rec = (4 * N - N * k_rec) // 128
            assert (out_idx - shift_rec) % side == idx
            # Verify all permitted calibrated codes |k_cal*a/128 - x| <= a/128 and all permitted
            # integer shifts within +-a/64 (|128*sh - (4*N - N*k_cal)| <= 2*N), checking both
            # target containment [a/128, 7a/128] and exact coordinate inversion given stored label.
            for dk in (-1, 0, 1):
                k_cal = k + dk
                if -769 <= k_cal <= 769 and abs(k_cal * N - 128 * ic) <= N:
                    sh_cal = (4 * N - N * k_cal) // 128
                    out_cal_idx = (idx + sh_cal) % side
                    out_cal = _centered_int(out_cal_idx, N)
                    assert N <= 128 * out_cal <= 7 * N
                    assert (out_cal_idx - sh_cal) % side == idx
                    cal_min_ic = min(cal_min_ic, out_cal)
                    cal_max_ic = max(cal_max_ic, out_cal)
                    # Enumerate every permitted integer shift within +-a/64 of a/32 - k_cal*a/128
                    sh_lo = ((4 * N - N * k_cal) - 2 * N + 127) // 128
                    sh_hi = ((4 * N - N * k_cal) + 2 * N) // 128
                    for sh_tol in range(sh_lo, sh_hi + 1):
                        if abs(128 * sh_tol - (4 * N - N * k_cal)) <= 2 * N:
                            o_tol_idx = (idx + sh_tol) % side
                            o_tol = _centered_int(o_tol_idx, N)
                            assert N <= 128 * o_tol <= 7 * N
                            assert (o_tol_idx - sh_tol) % side == idx
        # Also verify global bijection with retained label for perturbed deterministic policies
        for pol_name, delta_k, shift_bias in [("ceil_code_floor_shift", 1, 0), ("floor_code_max_shift", 0, 2 * N)]:
            seen_pol = set()
            for idx in range(side):
                ic = _centered_int(idx, N)
                k0 = (128 * ic) // N
                k_use = k0 + delta_k if (-769 <= k0 + delta_k <= 769 and abs((k0 + delta_k) * N - 128 * ic) <= N) else k0
                sh_use = (4 * N - N * k_use + shift_bias) // 128
                if abs(128 * sh_use - (4 * N - N * k_use)) > 2 * N:
                    sh_use = (4 * N - N * k_use) // 128
                out_p = (idx + sh_use) % side
                lbl_p = (k_use + 769) % 1539
                assert (out_p, lbl_p) not in seen_pol, f"Policy {pol_name} collision at N={N}"
                seen_pol.add((out_p, lbl_p))
                assert (out_p - sh_use) % side == idx
            assert len(seen_pol) == side
        ctrl_rows.append({
            "N": N,
            "sites_checked": side,
            "min_out_over_a": round(min_ic_out / N, 8),
            "max_out_over_a": round(max_ic_out / N, 8),
            "cal_min_out_over_a": round(cal_min_ic / N, 8),
            "cal_max_out_over_a": round(cal_max_ic / N, 8),
            "inside_0_a16": (0 < cal_min_ic and 16 * cal_max_ic <= N),
            "exact_bijection_with_label": (len(seen_out) == side),
        })

    k = 21
    m = 300 * k
    b_orig_miss = (2.0 * math.exp(-15.0 / 16.0)) ** k
    b_ord_false = (math.exp(0.25) / 2.0) ** k
    b_four_fifths = 0.8 ** k
    assert b_orig_miss < b_four_fifths < 0.01
    assert b_ord_false < b_four_fifths < 0.01

    max_id_err = 0.0
    naive_fails = 0
    for a_re in range(-5, 6):
        for a_im in range(-5, 6):
            V = complex(a_re, a_im)
            for b_re in range(-3, 4):
                U = complex(a_re + b_re, a_im)
                lhs = 9 * abs(U) ** 2 + 72 * abs(U - V) ** 2 - 8 * abs(V) ** 2
                rhs = abs(9 * U - 8 * V) ** 2
                max_id_err = max(max_id_err, abs(lhs - rhs))
                if abs(U) ** 2 < abs(V) ** 2 - abs(U - V) ** 2 - 1e-12:
                    naive_fails += 1
    assert max_id_err < 1e-11 and naive_fails > 0

    # Open momentum box |q_d - pi/4| <= 1/8 numerical verification of exact ordered Floquet velocity
    max_grad = 0.0
    min_sin_alpha = 10.0
    grid_n = 21
    for ix in range(grid_n):
        dx = -0.125 + 0.25 * ix / (grid_n - 1)
        qx = math.pi / 4.0 + dx
        for iy in range(grid_n):
            dy = -0.125 + 0.25 * iy / (grid_n - 1)
            qy = math.pi / 4.0 + dy
            for iz in range(grid_n):
                dz = -0.125 + 0.25 * iz / (grid_n - 1)
                qz = math.pi / 4.0 + dz
                ca = math.cos(qx) * math.cos(qy) * math.cos(qz) + math.sin(qx) * math.sin(qy) * math.sin(qz)
                sa = math.sqrt(max(0.0, 1.0 - ca * ca))
                min_sin_alpha = min(min_sin_alpha, sa)
                gx = (math.sin(qx) * math.cos(qy) * math.cos(qz) - math.cos(qx) * math.sin(qy) * math.sin(qz)) / sa
                gy = (math.cos(qx) * math.sin(qy) * math.cos(qz) - math.sin(qx) * math.cos(qy) * math.sin(qz)) / sa
                gz = (math.cos(qx) * math.cos(qy) * math.sin(qz) - math.sin(qx) * math.sin(qy) * math.cos(qz)) / sa
                max_grad = max(max_grad, math.sqrt(gx * gx + gy * gy + gz * gz))
    assert min_sin_alpha > 0.672
    assert max_grad < 0.68

    box_vol = 1.0 / (512.0 * (math.pi ** 3))
    lamp_ord = (1.0 / 136.0) ** 2
    lamp_div = (1.0 / 150.0) ** 2
    lamp_gap = lamp_ord - lamp_div
    assert box_vol > lamp_ord
    assert lamp_gap > 1.0 / 105000.0

    # Score margins: ordered radius <= 0.68a + sqrt(3)a/256 vs divided sphere >= a - sqrt(3)a/256
    r_ord_max = 0.68 * A_UNIT + math.sqrt(3.0) * A_UNIT / 256.0
    r_div_min = A_UNIT - math.sqrt(3.0) * A_UNIT / 256.0
    s_ord_upper = r_ord_max * r_ord_max
    s_div_lower = 2.0 - 2.0 * math.cos(r_div_min)
    assert s_ord_upper < 0.135 < 0.2081 < 0.2099 < 0.264 < s_div_lower

    z_decay = []
    for exp_p in (24, 36, 48):
        N_val = 10 ** exp_p
        R_val = 10 ** (exp_p // 4)
        h_val = A_UNIT / N_val
        D_c = 72.0 / math.sqrt(R_val)
        L_c = 4.0 * ((512.0 * R_val) ** 2)
        B_c = 2.0 * (512.0 * R_val)
        z_drift = T_TOTAL * (D_c + 2.0 * L_c * h_val) + 2.0 * h_val * (D_c + L_c * h_val + B_c)
        z_decay.append({"log10_N": exp_p, "log10_R": exp_p // 4, "z_drift": z_drift})
    assert z_decay[-1]["z_drift"] < 2e-4

    return {
        "provenance": "[Calculated] numerical checks; theorem inputs listed separately",
        "inputs": {"launches": m, "threshold_hits": k, "sampled_box_grid": grid_n},
        "controller_rows": ctrl_rows,
        "decision_6300": {
            "launches": m,
            "threshold_hits": k,
            "orig_wrong_group_bound": round(b_orig_miss, 8),
            "low_wrong_group_bound": round(b_ord_false, 8),
            "common_four_fifths_21": round(b_four_fifths, 8),
        },
        "spill_identity_max_err": max_id_err,
        "spill_naive_shortcut_failures": naive_fails,
        "lamp_bounds": {
            "open_box_sampled_max_grad_alpha_ord": round(max_grad, 8),
            "open_box_sampled_min_sin_alpha_ord": round(min_sin_alpha, 8),
            "open_box_normalized_vol": round(box_vol, 10),
            "ordered_score_upper": round(s_ord_upper, 6),
            "divided_score_lower": round(s_div_lower, 6),
            "ordered_floor_sq": round(lamp_ord, 10),
            "divided_ceil_sq": round(lamp_div, 10),
            "gap": round(lamp_gap, 10),
            "one_over_105000": round(1.0 / 105000.0, 10),
        },
        "z_drift_asymptotics": z_decay,
    }


def build_all_fixtures() -> dict[str, Any]:
    return {
        "meta": {
            "title": "Light Modes, Identical Electrons, and Finite Preparation in Charged Exchange Dynamics",
            "author": "Jonathan Washburn",
            "affiliation": "Recognition Physics Research Institute, Austin, Texas",
            "date": "2026-12-23",
            "slug": "light-electrons-and-preparation",
            "engine_stdlib_only": True,
        },
        "part1_pushforward": part1_pushforward_check(),
        "part1_free_book": part1_free_book_three_state(),
        "part1_pulse": part1_pulse_spectrum(),
        "part1_lienard_box": part1_lienard_and_box_modes(),
        "part2_box24": part2_twenty_four_page_book(),
        "part2_vacancy_rank": part2_vacancy_and_rank_one(),
        "part3_aperture": part3_aperture_and_bounds(),
        "part3_simulations": part3_coupled_axial_and_3d_simulation(),
        "part3_controller_tree": part3_controller_tree_and_margins(),
    }


def format_tests_summary(fx: dict[str, Any]) -> str:
    st = fx["part2_box24"]["short_time_ratios"]
    rk = fx["part2_vacancy_rank"]["rank_one_silent_pair"]
    lb = fx["part3_controller_tree"]["lamp_bounds"]
    lines = [
        "TESTS SUMMARY: Light Modes, Identical Electrons, and Finite Preparation",
        "========================================================================",
        f"[Calculated] Part I pushforward exact={fx['part1_pushforward']['exact_value']:.8f}, "
        f"C^2={fx['part1_pushforward']['lhs_c2_quadrature']:.8f}, cone={fx['part1_pushforward']['rhs_cone_quadrature']:.8f}",
        f"[Calculated] Part I pulse max Simpson-vs-series diff = {fx['part1_pulse']['max_quadrature_vs_series_diff']:.3e}",
        f"[Calculated] Part I Lienard max quadrature-vs-exact diff = {fx['part1_lienard_box']['max_lienard_err']:.3e}",
        f"[Calculated] Part II 24-page commutators: rho={fx['part2_box24']['commutator_rho']:.2e}, mirror={fx['part2_box24']['commutator_mirror']:.2e}",
        f"[Calculated] Part II 24-page short-time (t=1e-3, asserted before rounding, displayed to 8 decimals): "
        f"P_+/t^2={st['P_par_plus_over_t2']:.8f}, P_opp/t^2={st['P_opp_over_t2']:.8f}, "
        f"emit_+/t^2={st['P_emit_plus_over_t2']:.8f}, emit_-/t^2={st['P_emit_minus_over_t2']:.8f}",
        f"[Calculated] Part II vacancy n=4 counterexample: 2-mode excess={fx['part2_vacancy_rank']['vacancy_shear']['n4_eps_eps_2modes_excess']:.2e}, "
        f"with-vacant excess={fx['part2_vacancy_rank']['vacancy_shear']['n4_eps_eps_with_vacant_excess']:.6f}",
        f"[Calculated] Part II two-photon Frobenius check (t=0.002): rank-1 bright={rk['rank1_bright_exact_t4']:.1f}, "
        f"full-rank dark={rk['fullrank_dark_exact_t4']:.1f} (t=1: P2={rk['fullrank_dark_P2_at_t1']:.6f}, drift={rk['fullrank_dark_state_drift_at_t1']:.6f}), "
        f"complex M exact={rk['complex_M_gen_exact_t4']:.6f} vs num={rk['complex_M_gen_num_t4_at_tiny']:.6f}, "
        f"21-state closed noncollision counterexample={rk['noncollision_counterexample_num_t4']:.6f} (exact 0.25)",
        f"[Calculated] Part III single-channel recoil rate={fx['part3_simulations']['single_channel_recoil_check']['single_channel_rates'][0]:.10f} "
        f"(exact gamma^2={fx['part3_simulations']['single_channel_recoil_check']['gamma_sq_exact']:.10f}), "
        f"transverse wraparound discrepancy={fx['part3_simulations']['transverse_wraparound_check']['wrap_discrepancy']:.6f} "
        f"(interior={fx['part3_simulations']['transverse_wraparound_check']['interior_discrepancy']:.6f}), "
        f"interacting 3D Lemma 3 block (N=12..48, s=0/1, l=(1,1,0), max err/h<0.85): "
        f"N=48 s=0 div={fx['part3_simulations']['interacting_3d_lemma3_check']['rows'][4]['divided_err']:.6f}, "
        f"ord={fx['part3_simulations']['interacting_3d_lemma3_check']['rows'][4]['ordered_err']:.6f}, "
        f"N=48 s=1 div={fx['part3_simulations']['interacting_3d_lemma3_check']['rows'][5]['divided_err']:.6f}, "
        f"ord={fx['part3_simulations']['interacting_3d_lemma3_check']['rows'][5]['ordered_err']:.6f}, "
        f"Dyson K=0 vs n<=2 diff={fx['part3_simulations']['interacting_3d_lemma3_check']['dyson_k0_vs_ntot2_norm_diff']['ordered']:.2e}",
        f"[Calculated] Part III original bounds: 2*gamma*T={fx['part3_aperture']['analytic_constants']['two_gamma_T_exact']:.8f} < 1/64={fx['part3_aperture']['analytic_constants']['one_over_64']:.8f}, "
        f"hit_floor={fx['part3_aperture']['analytic_constants']['hit_floor_729_102400']:.8f} > 1/144={fx['part3_aperture']['analytic_constants']['one_over_144']:.8f}",
        f"[Calculated] Part III coupled 4-mode axial (N=4, K=0): orig={fx['part3_simulations']['coupled_axial_rows'][1]['orig_meter_prob']:.6f}, "
        f"ord={fx['part3_simulations']['coupled_axial_rows'][1]['ord_meter_prob']:.2e}, div={fx['part3_simulations']['coupled_axial_rows'][1]['div_meter_prob']:.6f}",
        f"[Calculated] Part III open-box Floquet sample (21^3 grid): max|grad alpha_ord|={lb['open_box_sampled_max_grad_alpha_ord']:.6f} < 0.68, "
        f"vol={lb['open_box_normalized_vol']:.8f} > 1/136^2={lb['ordered_floor_sq']:.8f}, "
        f"scores {lb['ordered_score_upper']:.4f} < 0.2081 < 0.2099 < {lb['divided_score_lower']:.4f}",
        f"[Calculated] Part III 6300-launch tree (k=21): orig_err<={fx['part3_controller_tree']['decision_6300']['orig_wrong_group_bound']:.6f}, "
        f"low_err<={fx['part3_controller_tree']['decision_6300']['low_wrong_group_bound']:.6f} < (4/5)^21={fx['part3_controller_tree']['decision_6300']['common_four_fifths_21']:.6f}",
        "ALL ENGINE ASSERTIONS PASSED.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    fx = build_all_fixtures()
    fx_path = out_dir / "fixtures.json"
    fx_text = json.dumps(fx, indent=2, sort_keys=True) + "\n"
    fx_path.write_text(fx_text, encoding="utf-8")
    tests_text = format_tests_summary(fx)
    (out_dir / "TESTS.txt").write_text(tests_text, encoding="utf-8")
    sha = hashlib.sha256(fx_text.encode("utf-8")).hexdigest()
    print(tests_text, end="")
    print(f"Wrote {fx_path} (sha256={sha})")


if __name__ == "__main__":
    main()
