#!/usr/bin/env python3
"""
Computational verification engine for:
  Coherent Motion, Fundamental Clocks, and Storage-Ring Bounds

Pure Python standard library only. Deterministic, zero external dependencies.
Explicitly refuses optimized (-O / PYTHONOPTIMIZE) execution at runtime so
every invariant check stays active.
Every output block carries an explicit epistemic provenance tag:
  - [Calculated]: exact rational arithmetic, closed-form identities, or
    convergence-checked numerical Taylor integration of stated equations.
  - [Model input / derived bound]: published experimental inputs combined with
    stated conservative sensitivity allowances and theorem bounds.
  - [Assumed]: physical identifications listed explicitly in Section 9.
"""
from __future__ import annotations

import cmath
import hashlib
import json
import math
import os
import random
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Refusing to run under -O / PYTHONOPTIMIZE; invariant checks must remain active.")

# Exact SI speed of light (BIPM, 9th ed., 2019)
C_SI_M_S = 299_792_458

# Pauli matrices as 2x2 tuples of complex numbers
I2 = ((1 + 0j, 0j), (0j, 1 + 0j))
SX = ((0j, 1 + 0j), (1 + 0j, 0j))
SY = ((0j, -1j), (1j, 0j))
SZ = ((1 + 0j, 0j), (0j, -1 + 0j))
PAULIS = (SX, SY, SZ)


def mat2_mul(a: tuple, b: tuple) -> tuple:
    return (
        (a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]),
        (a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]),
    )


def mat2_dag(a: tuple) -> tuple:
    return (
        (a[0][0].conjugate(), a[1][0].conjugate()),
        (a[0][1].conjugate(), a[1][1].conjugate()),
    )


def mat2_add(a: tuple, b: tuple) -> tuple:
    return (
        (a[0][0] + b[0][0], a[0][1] + b[0][1]),
        (a[1][0] + b[1][0], a[1][1] + b[1][1]),
    )


def mat2_scale(c: complex, a: tuple) -> tuple:
    return (
        (c * a[0][0], c * a[0][1]),
        (c * a[1][0], c * a[1][1]),
    )


def mat2_vec(a: tuple, v: tuple[complex, complex]) -> tuple[complex, complex]:
    return (a[0][0] * v[0] + a[0][1] * v[1], a[1][0] * v[0] + a[1][1] * v[1])


def exp_minus_i_pauli(axis_idx: int, theta: float) -> tuple:
    """Exact exp(-i * theta * sigma_j) = cos(theta) I - i sin(theta) sigma_j."""
    c = math.cos(theta)
    s = -1j * math.sin(theta)
    return mat2_add(mat2_scale(c, I2), mat2_scale(s, PAULIS[axis_idx]))


def centered_rep(p_mod: int, grid_len: int) -> int:
    """Centered periodic momentum representative in [-L/2, L/2 - 1]."""
    p = p_mod % grid_len
    return p - grid_len if p >= grid_len // 2 else p


# ---------------------------------------------------------------------------
# 1. Two-observer radar minimax bound & dark-fringe contrast
# ---------------------------------------------------------------------------
def radar_boost(r: float, t: float, z: float) -> tuple[float, float]:
    """Calibrated radar boost: (t+z, t-z) -> (r(t+z), (t-z)/r)."""
    if r <= 0.0:
        raise ValueError("Boost ratio r must be strictly positive.")
    tp = ((t + z) * r + (t - z) / r) / 2.0
    zp = ((t + z) * r - (t - z) / r) / 2.0
    return tp, zp


def radar_minimax_cap(r: float) -> float:
    """Sharp two-observer minimax lower bound (r-1)/(r+1) for r >= 1."""
    if r < 1.0:
        raise ValueError("Boost ratio r must satisfy r >= 1.")
    return (r - 1.0) / (r + 1.0)


def dark_fringe_five_settings() -> dict[str, Any]:
    """
    Exact five-setting dark-fringe comparison at r = 2 (v = 3/5), a = 1/3.
    Verifies rational ray maps, Cauchy-Schwarz contrast bound (11/4 <= 3,
    dark share >= 4/33 > 1/9), counterexample showing 1/9 is specific to a = 1/3
    (at a = 9/10, ratio is (57/230)^2 < 1/9), and carried-frame invariance.
    """
    r = Fraction(2, 1)
    a = Fraction(1, 3)

    def boost_frac(t: Fraction, z: Fraction) -> tuple[Fraction, Fraction]:
        return ((t + z) * r + (t - z) / r) / 2, ((t + z) * r - (t - z) / r) / 2

    raw_settings = [
        ("Center", (Fraction(0), Fraction(0), Fraction(0), Fraction(0))),
        ("Moving zero", (Fraction(1), Fraction(0), Fraction(0), a)),
        ("Across x", (Fraction(0), Fraction(1), Fraction(0), Fraction(0))),
        ("Across y", (Fraction(0), Fraction(0), Fraction(1), Fraction(0))),
        ("Reference", (Fraction(0), Fraction(0), Fraction(0), Fraction(1))),
    ]
    rows = []
    for name, (t, x, y, z) in raw_settings:
        tp, zp = boost_frac(t, z)
        rows.append(
            {
                "setting": name,
                "obs1": [str(t), str(x), str(y), str(z)],
                "obs2": [str(tp), str(x), str(y), str(zp)],
                "obs1_lead_a13": float((z - a * t) ** 2 / 2),
            }
        )
    assert rows[1]["obs2"] == ["3/2", "0", "0", "7/6"]
    assert rows[4]["obs2"] == ["3/4", "0", "0", "5/4"]

    # Exact linear identity coefficients for up and down spinors under bare equation at a = 1/3
    up_sq_sum = Fraction(3, 2) ** 2 + Fraction(1, 2) ** 2 + Fraction(-1, 2) ** 2
    dn_sq_sum = Fraction(9, 10) ** 2 + Fraction(1, 5) ** 2 + Fraction(1, 5) ** 2
    assert up_sq_sum == Fraction(11, 4) <= 3
    assert dn_sq_sum == Fraction(89, 100) <= 3
    avg_dark_share_from_sum = Fraction(1, 3) / up_sq_sum
    assert avg_dark_share_from_sum == Fraction(4, 33) > Fraction(1, 9)

    # Sharp sum bound (11/4) equality witness: dt0 = -8/3, dz0 = 6, dx1 = 1, dy1 = i
    ws_dt0, ws_dz0, ws_dx1, ws_dy1 = -8.0 / 3.0 + 0j, 6.0 + 0j, 1.0 + 0j, 1j
    assert abs(ws_dt0 + (1.0 / 3.0) * (ws_dz0 + ws_dx1 - 1j * ws_dy1)) < 1e-15
    ws_m0 = 1.5 * ws_dt0 + (7.0 / 6.0) * ws_dz0
    ws_b0 = 0.75 * ws_dt0 + 1.25 * ws_dz0
    assert abs(abs(ws_m0) ** 2 - 9.0) < 1e-15
    assert abs(abs(ws_b0) ** 2 - 121.0 / 4.0) < 1e-15
    assert abs((abs(ws_b0) ** 2) / (abs(ws_m0) ** 2 + abs(ws_dx1) ** 2 + abs(ws_dy1) ** 2) - float(up_sq_sum)) < 1e-15

    # Sharp optimal individual-setting dark share: ||B|| <= (3/2)||M|| + (1/2)||X|| + (1/2)||Y|| <= (5/2) D
    # => max(S_mov, S_x, S_y) >= (4/25) S_ref, attained sharply by dt0=-5/3, dz0=3, dx1=1, dy1=i
    sharp_max_setting_share = Fraction(4, 25)
    w_dt0, w_dz0, w_dx1, w_dy1 = -5.0 / 3.0 + 0j, 3.0 + 0j, 1.0 + 0j, 1j
    assert abs(w_dt0 + (1.0 / 3.0) * (w_dz0 + w_dx1 - 1j * w_dy1)) < 1e-15
    w_m0 = 1.5 * w_dt0 + (7.0 / 6.0) * w_dz0
    w_b0 = 0.75 * w_dt0 + 1.25 * w_dz0
    assert abs(abs(w_m0) ** 2 - 1.0) < 1e-15
    assert abs(abs(w_dx1) ** 2 - 1.0) < 1e-15
    assert abs(abs(w_dy1) ** 2 - 1.0) < 1e-15
    assert abs(abs(w_b0) ** 2 - 6.25) < 1e-15
    assert abs(max(abs(w_m0) ** 2, abs(w_dx1) ** 2, abs(w_dy1) ** 2) / (abs(w_b0) ** 2) - float(sharp_max_setting_share)) < 1e-15

    # General-a check at a = 9/10 (confirming 1/9 margin is specific to a = 1/3)
    a90 = Fraction(9, 10)
    m90 = Fraction(3, 4) * (1 - a90 ** 2)
    b90 = (5 - 3 * a90) / 4
    ratio_a90 = (m90 / b90) ** 2
    assert ratio_a90 == Fraction(57, 230) ** 2 < Fraction(1, 9)

    # Deterministic random-jet verification of both sum bound (11/4) and sharp max-setting bound (4/25)
    rng = random.Random(20261223)
    max_ratio = 0.0
    min_max_dark_share = 1.0
    for _ in range(300):
        dx0 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        dy0 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        dz0 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        dx1 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        dy1 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        dz1 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        dt0 = -(1.0 / 3.0) * (dz0 + dx1 - 1j * dy1)
        dt1 = -(1.0 / 3.0) * (-dz1 + dx0 + 1j * dy0)

        def sig(t: float, x: float, y: float, z: float) -> float:
            v0 = t * dt0 + x * dx0 + y * dy0 + z * dz0
            v1 = t * dt1 + x * dx1 + y * dy1 + z * dz1
            return abs(v0) ** 2 + abs(v1) ** 2

        s_ref = sig(0.75, 0.0, 0.0, 1.25)
        s_mov = sig(1.5, 0.0, 0.0, 7.0 / 6.0)
        s_x = sig(0.0, 1.0, 0.0, 0.0)
        s_y = sig(0.0, 0.0, 1.0, 0.0)
        s_dark_sum = s_mov + s_x + s_y
        ratio = s_ref / s_dark_sum
        assert ratio <= float(up_sq_sum) + 1e-12
        if ratio > max_ratio:
            max_ratio = ratio
        share = max(s_mov, s_x, s_y) / s_ref
        assert share >= float(sharp_max_setting_share) - 1e-12
        if share < min_max_dark_share:
            min_max_dark_share = share

    # Carried material-frame invariance at r = 2, U = 1.7, V = 0.6
    u_m, v_m = 1.7, 0.6
    t0, z0 = 1.0, 1.0 / 3.0
    tp, zp = radar_boost(2.0, t0, z0)
    lhs_rest = ((t0 + z0) * v_m - (t0 - z0) * u_m) / ((t0 + z0) * v_m + (t0 - z0) * u_m)
    lhs_boost = ((tp + zp) * (v_m / 2.0) - (tp - zp) * (u_m * 2.0)) / (
        (tp + zp) * (v_m / 2.0) + (tp - zp) * (u_m * 2.0)
    )
    assert abs(lhs_rest - lhs_boost) < 1e-15

    minimax_curve = [
        {"r": round(rv, 4), "v_rel": round((rv * rv - 1.0) / (rv * rv + 1.0), 6), "min_a": round(radar_minimax_cap(rv), 6)}
        for rv in [1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 7.0, 9.0, 12.0]
    ]
    assert abs(radar_minimax_cap(2.0) - 1.0 / 3.0) < 1e-15
    assert abs(radar_minimax_cap(4.0) - 0.6) < 1e-15
    assert abs(radar_minimax_cap(9.0) - 0.8) < 1e-15

    return {
        "provenance": "[Calculated]",
        "boost_r": 2,
        "boost_speed": "3/5",
        "settings": rows,
        "up_coeff_sq_sum": str(up_sq_sum),
        "down_coeff_sq_sum": str(dn_sq_sum),
        "contrast_factor_conservative": 3,
        "contrast_factor_sharp_sum": str(up_sq_sum),
        "sharp_sum_witness_ratio": 2.75,
        "min_dark_share_conservative": "1/9",
        "min_dark_share_sum_avg": str(avg_dark_share_from_sum),
        "min_dark_share_sharp_max_setting": str(sharp_max_setting_share),
        "sharp_max_setting_witness_ratio": 0.16,
        "a90_ratio_exact": str(ratio_a90),
        "max_random_ratio_300_trials": round(max_ratio, 6),
        "min_random_max_dark_share_300_trials": round(min_max_dark_share, 6),
        "varying_tolerance_denom": 800,
        "carried_frame_invariance_err": abs(lhs_rest - lhs_boost),
        "minimax_curve": minimax_curve,
        "stride_10leg_cap": 0.7,
        "stride_10leg_tol_cap": 0.75,
        "stride_r9_min_a": 0.8,
    }


# ---------------------------------------------------------------------------
# 2. Periodic finite-grid coupled Hamiltonian & clock-free discriminators
# ---------------------------------------------------------------------------
def build_axial_sector(
    total_pz: int,
    k_max: int,
    a: float,
    b: float,
    grid_n: int = 0,
    offset: float = 0.0,
    positive_free_only: bool = False,
) -> tuple[list[tuple[int, tuple[int, int, int, int], int]], list[list[tuple[int, complex]]]]:
    """
    Build sparse Hermitian Hamiltonian on the conserved axial total-momentum sector
    on a periodic cubic lattice of side L_n = 12*(grid_n + 1), with centered
    periodic charge momentum p_z in [-L_n/2, L_n/2 - 1] satisfying:
      (p_z + n_{x,+} - n_{x,-} + n_{y,+} - n_{y,-}) mod L_n == total_pz mod L_n.
    Exact Fock matrix element for emitting into mode q (n_q -> n_q + 1, p_z -> p_z - k_q mod L_n):
      (b / 256) * sqrt(n_q + 1) * (sigma_{pol(q)})_{s', s},
    and absorption is its Hermitian conjugate.
    """
    grid_len = 12 * (grid_n + 1)
    occ_range = range(k_max + 2)
    states: list[tuple[int, tuple[int, int, int, int], int]] = []
    idx_map: dict[tuple[int, tuple[int, int, int, int], int], int] = {}

    for nxp in occ_range:
        for nxm in occ_range:
            for nyp in occ_range:
                for nym in occ_range:
                    pz = centered_rep(total_pz - (nxp - nxm + nyp - nym), grid_len)
                    occ = (nxp, nxm, nyp, nym)
                    for spin in (0, 1):
                        if positive_free_only:
                            kin_eff = (pz + offset) * (1.0 if spin == 0 else -1.0)
                            if kin_eff <= 0.0:
                                continue
                        st = (pz, occ, spin)
                        idx_map[st] = len(states)
                        states.append(st)

    modes = (
        (0, +1, 1.0 + 0j, 1.0 + 0j),   # (x, +)
        (1, -1, 1.0 + 0j, 1.0 + 0j),   # (x, -)
        (2, +1, -1j, 1j),              # (y, +)
        (3, -1, -1j, 1j),              # (y, -)
    )
    g = b / 256.0
    rows: list[list[tuple[int, complex]]] = [[] for _ in states]

    for i, (pz, occ, spin) in enumerate(states):
        diag = a * (pz + offset) * (1.0 if spin == 0 else -1.0) + float(sum(occ))
        row_dict: dict[int, complex] = {i: complex(diag, 0.0)}
        other_spin = 1 - spin
        for m_idx, rec, sx01, sx10 in modes:
            mat_elem = sx01 if (spin == 0 and other_spin == 1) else sx10
            # Emission from j -> i (occ[m_idx] = j_occ[m_idx] + 1, j_pz = (pz + rec) mod L_n)
            if occ[m_idx] > 0:
                j_occ = list(occ)
                j_occ[m_idx] -= 1
                j_pz = centered_rep(pz + rec, grid_len)
                j = idx_map.get((j_pz, tuple(j_occ), other_spin))
                if j is not None:
                    val = math.sqrt(occ[m_idx]) * g * mat_elem
                    row_dict[j] = row_dict.get(j, 0j) + val
            # Absorption from j -> i (j_occ[m_idx] = occ[m_idx] + 1, j_pz = (pz - rec) mod L_n)
            if occ[m_idx] < k_max + 1:
                j_occ = list(occ)
                j_occ[m_idx] += 1
                j_pz = centered_rep(pz - rec, grid_len)
                j = idx_map.get((j_pz, tuple(j_occ), other_spin))
                if j is not None:
                    val = math.sqrt(occ[m_idx] + 1) * g * mat_elem
                    row_dict[j] = row_dict.get(j, 0j) + val
        rows[i] = sorted(row_dict.items())

    for i, row in enumerate(rows):
        for j, val in row:
            back = dict(rows[j]).get(i, 0j)
            assert abs(val - back.conjugate()) < 1e-14, f"Non-Hermitian at ({i},{j})"
    return states, rows


def evolve_sparse(
    rows: list[list[tuple[int, complex]]],
    psi0: list[complex],
    t: float,
    step_mult: int = 1,
) -> list[complex]:
    """Numerical truncated Taylor integration of exp(-i t H) psi0 with sub-stepping."""
    if t == 0.0:
        return list(psi0)
    norm_inf = max(sum(abs(v) for _, v in row) for row in rows)
    steps = max(1, int(math.ceil(abs(t) * norm_inf / 1.5))) * step_mult
    dt = t / steps
    psi = list(psi0)
    n = len(psi)
    for _ in range(steps):
        term = list(psi)
        acc = list(psi)
        for k in range(1, 32):
            nxt = [0j] * n
            fac = (-1j * dt) / k
            for i, row in enumerate(rows):
                s = 0j
                for j, val in row:
                    s += val * term[j]
                nxt[i] = fac * s
            max_term = 0.0
            for i in range(n):
                acc[i] += nxt[i]
                av = abs(nxt[i])
                if av > max_term:
                    max_term = av
            term = nxt
            if max_term < 1e-15:
                break
        psi = acc
    n0 = sum(abs(x) ** 2 for x in psi0)
    n1 = sum(abs(x) ** 2 for x in psi)
    assert abs(n1 - n0) < 1e-11, f"Unitarity drift: {n0} -> {n1}"
    return psi


def clock_free_discriminators() -> dict[str, Any]:
    """
    Verify all three clock-free finite-apparatus discriminators via exact rational
    margin checks plus convergence-checked numerical Taylor integration on the
    periodic coupled axial sector (L_0 = 12 for grid_n = 0, K = 1, b = 1.0,
    cross-checked against grid_n = 1, L_1 = 24 and 2x finer step size):
      1. Three-arm conserved-momentum coherent sign test S (Theorem 5).
      2. Single-contact phase-insensitive recoil bit (Theorem 6a).
      3. Strictly positive (-1/16 offset) four-count discriminator (Theorem 6b).
    """
    # Exact intermediate rational margin checks (Theorem 5 proof)
    s1_coeff = Fraction(1, 64) - (Fraction(5, 12) - Fraction(1, 32)) / 13
    s13_coeff = (Fraction(5, 36) - Fraction(1, 64)) - (Fraction(4, 3) + Fraction(1, 32)) / 13
    assert s1_coeff == Fraction(-35, 2496) < Fraction(-1, 80)
    assert s13_coeff == Fraction(137, 7488) > Fraction(1, 80)

    # --- 1. Three-arm sign test (P_tot = 2, periodic grid_n = 0 -> L = 12, K = 1, b = 1.0) ---
    arm_x = (2, (0, 0, 0, 0), 0)
    arm_y = (1, (1, 0, 0, 0), 0)
    arm_z = (2, (1, 1, 0, 0), 0)
    three_arm_rows = []
    max_step_conv_3arm = 0.0
    max_step_conv_recoil = 0.0
    max_step_conv_4cnt = 0.0
    max_grid_diff = 0.0
    for t in [0.2, 0.5, 1.0, math.pi / 2.0]:
        entry: dict[str, Any] = {"t": round(t, 6), "bound_t_over_80": round(t / 80.0, 6)}
        for label, a_val in [("a1", 1.0), ("a13", 1.0 / 3.0)]:
            states, rows = build_axial_sector(2, k_max=1, a=a_val, b=1.0, grid_n=0)
            imap = {st: i for i, st in enumerate(states)}
            psi0 = [0j] * len(states)
            psi0[imap[arm_x]] = 1.0 + 0j
            psi0[imap[arm_y]] = 1.0 + 0j
            psi0[imap[arm_z]] = 1.0 + 0j
            psi = evolve_sparse(rows, psi0, t, step_mult=1)
            fx, fy, fz = psi[imap[arm_x]], psi[imap[arm_y]], psi[imap[arm_z]]
            p_prob = abs(fx + 1j * fy) ** 2 / 6.0
            q_prob = abs(fx + 1j * fz) ** 2 / 6.0
            r_prob = abs(fx - fz) ** 2 / 6.0
            s_val = (p_prob - 1.0 / 3.0) - (q_prob - 1.0 / 3.0 + r_prob) / 13.0
            # Step-doubling + L_0=12 vs L_1=24 grid invariance at t = 1.0
            if t == 1.0:
                psi_fine = evolve_sparse(rows, psi0, t, step_mult=2)
                err_vec = math.sqrt(sum(abs(u - v) ** 2 for u, v in zip(psi, psi_fine)))
                assert err_vec < 1e-12
                max_step_conv_3arm = max(max_step_conv_3arm, err_vec)
                st24, r24 = build_axial_sector(2, k_max=1, a=a_val, b=1.0, grid_n=1)
                m24 = {st: i for i, st in enumerate(st24)}
                p24 = [0j] * len(st24)
                p24[m24[arm_x]] = 1.0 + 0j
                p24[m24[arm_y]] = 1.0 + 0j
                p24[m24[arm_z]] = 1.0 + 0j
                out24 = evolve_sparse(r24, p24, t)
                fx24, fy24, fz24 = out24[m24[arm_x]], out24[m24[arm_y]], out24[m24[arm_z]]
                s24 = (abs(fx24 + 1j * fy24) ** 2 / 6.0 - 1.0 / 3.0) - (
                    abs(fx24 + 1j * fz24) ** 2 / 6.0 - 1.0 / 3.0 + abs(fx24 - fz24) ** 2 / 6.0
                ) / 13.0
                gdiff = abs(s24 - s_val)
                assert gdiff < 1e-12
                max_grid_diff = max(max_grid_diff, gdiff)
            if label == "a1":
                assert s_val <= -t / 80.0 + 1e-12
            else:
                assert s_val >= t / 80.0 - 1e-12
            entry[f"S_{label}"] = round(s_val, 8)
            entry[f"P_{label}"] = round(p_prob, 8)
            entry[f"Q_{label}"] = round(q_prob, 8)
            entry[f"R_{label}"] = round(r_prob, 8)
        three_arm_rows.append(entry)

    # --- 2. Phase-insensitive single-contact recoil bit (P_tot = 1, L = 12, K = 1, b = 1.0) ---
    init_st = (1, (0, 0, 0, 0), 0)
    fwd_st = (0, (1, 0, 0, 0), 1)
    bwd_st = (2, (0, 1, 0, 0), 1)
    g = 1.0 / 256.0
    recoil_rows = []
    for t in [0.5, 1.0, math.pi / 2.0]:
        floor_uv = (g * g) * (t ** 4) / 1200.0
        rec: dict[str, Any] = {"t": round(t, 6), "theorem_floor": floor_uv}
        for label, a_val in [("a1", 1.0), ("a13", 1.0 / 3.0)]:
            states, rows = build_axial_sector(1, k_max=1, a=a_val, b=1.0, grid_n=0)
            imap = {st: i for i, st in enumerate(states)}
            psi0 = [0j] * len(states)
            psi0[imap[init_st]] = 1.0 + 0j
            psi = evolve_sparse(rows, psi0, t, step_mult=1)
            u_prob = abs(psi[imap[fwd_st]]) ** 2
            v_prob = abs(psi[imap[bwd_st]]) ** 2
            # Step-doubling + L_1=24 grid invariance at t = 1.0
            if t == 1.0:
                psi_fine = evolve_sparse(rows, psi0, t, step_mult=2)
                err_vec = math.sqrt(sum(abs(u - v) ** 2 for u, v in zip(psi, psi_fine)))
                assert err_vec < 1e-12
                max_step_conv_recoil = max(max_step_conv_recoil, err_vec)
                st24, r24 = build_axial_sector(1, k_max=1, a=a_val, b=1.0, grid_n=1)
                m24 = {st: i for i, st in enumerate(st24)}
                p24 = [0j] * len(st24)
                p24[m24[init_st]] = 1.0 + 0j
                out24 = evolve_sparse(r24, p24, t)
                gdiff = abs((abs(out24[m24[fwd_st]]) ** 2 - abs(out24[m24[bwd_st]]) ** 2) - (u_prob - v_prob))
                assert gdiff < 1e-12
                max_grid_diff = max(max_grid_diff, gdiff)
            bit_bias = (15.0 / 34.0) * (u_prob - v_prob)
            if label == "a1":
                assert u_prob - v_prob >= floor_uv
            else:
                assert v_prob - u_prob >= floor_uv
            rec[f"U_{label}"] = u_prob
            rec[f"V_{label}"] = v_prob
            rec[f"U_minus_V_{label}"] = u_prob - v_prob
            rec[f"pr_yes_minus_half_{label}"] = bit_bias
        recoil_rows.append(rec)

    # --- 3. Strictly positive (-1/16 offset) four-count discriminator (L = 12, K = 1, b = 1.0) ---
    strict_rows_out = []
    min_gershgorin = 1e9
    for total_p in (1, 0):
        states, rows = build_axial_sector(
            total_p, k_max=1, a=1.0 / 3.0, b=1.0, grid_n=0, offset=-1.0 / 16.0, positive_free_only=True
        )
        for i, row in enumerate(rows):
            diag = 0.0
            off = 0.0
            for j, val in row:
                if i == j:
                    diag = val.real
                else:
                    off += abs(val)
            min_gershgorin = min(min_gershgorin, diag - off)
    assert min_gershgorin >= 1.0 / 192.0 - 1e-12

    for t in [0.4, 0.6, math.pi / 4.0]:
        floor_f4 = (g * g) * (t ** 4) / 68.0
        rec4: dict[str, Any] = {"t": round(t, 6), "two_t": round(2.0 * t, 6), "theorem_floor": floor_f4}
        for label, a_val in [("a1", 1.0), ("a13", 1.0 / 3.0)]:
            st_p, rows_p = build_axial_sector(
                1, k_max=1, a=a_val, b=1.0, grid_n=0, offset=-1.0 / 16.0, positive_free_only=True
            )
            mp = {st: i for i, st in enumerate(st_p)}
            psi_p0 = [0j] * len(st_p)
            psi_p0[mp[(1, (0, 0, 0, 0), 0)]] = 1.0 + 0j
            vp_t = evolve_sparse(rows_p, psi_p0, t, step_mult=1)
            vp_2t = evolve_sparse(rows_p, psi_p0, 2.0 * t, step_mult=1)
            p_t = abs(vp_t[mp[(0, (1, 0, 0, 0), 1)]]) ** 2
            p_2t = abs(vp_2t[mp[(0, (1, 0, 0, 0), 1)]]) ** 2

            st_q, rows_q = build_axial_sector(
                0, k_max=1, a=a_val, b=1.0, grid_n=0, offset=-1.0 / 16.0, positive_free_only=True
            )
            mq = {st: i for i, st in enumerate(st_q)}
            psi_q0 = [0j] * len(st_q)
            psi_q0[mq[(0, (0, 0, 0, 0), 1)]] = 1.0 + 0j
            vq_t = evolve_sparse(rows_q, psi_q0, t, step_mult=1)
            vq_2t = evolve_sparse(rows_q, psi_q0, 2.0 * t, step_mult=1)
            q_t = abs(vq_t[mq[(1, (0, 1, 0, 0), 0)]]) ** 2
            q_2t = abs(vq_2t[mq[(1, (0, 1, 0, 0), 0)]]) ** 2

            f4 = (15.0 / 34.0) * ((4.0 * p_t - p_2t) - 0.1 * (4.0 * q_t - q_2t))
            # Step-doubling (both t and 2t) + L_1=24 grid invariance at t = pi/4
            if abs(t - math.pi / 4.0) < 1e-12:
                vp_t_fine = evolve_sparse(rows_p, psi_p0, t, step_mult=2)
                vq_t_fine = evolve_sparse(rows_q, psi_q0, t, step_mult=2)
                vp_2t_fine = evolve_sparse(rows_p, psi_p0, 2.0 * t, step_mult=2)
                vq_2t_fine = evolve_sparse(rows_q, psi_q0, 2.0 * t, step_mult=2)
                ept = math.sqrt(sum(abs(u - v) ** 2 for u, v in zip(vp_t, vp_t_fine)))
                eqt = math.sqrt(sum(abs(u - v) ** 2 for u, v in zip(vq_t, vq_t_fine)))
                ep = math.sqrt(sum(abs(u - v) ** 2 for u, v in zip(vp_2t, vp_2t_fine)))
                eq = math.sqrt(sum(abs(u - v) ** 2 for u, v in zip(vq_2t, vq_2t_fine)))
                assert max(ept, eqt, ep, eq) < 1e-12
                max_step_conv_4cnt = max(max_step_conv_4cnt, ept, eqt, ep, eq)
                st_p24, r_p24 = build_axial_sector(1, k_max=1, a=a_val, b=1.0, grid_n=1, offset=-1.0 / 16.0, positive_free_only=True)
                mp24 = {st: i for i, st in enumerate(st_p24)}
                pp24 = [0j] * len(st_p24); pp24[mp24[(1, (0, 0, 0, 0), 0)]] = 1.0 + 0j
                p24_t = abs(evolve_sparse(r_p24, pp24, t)[mp24[(0, (1, 0, 0, 0), 1)]]) ** 2
                p24_2t = abs(evolve_sparse(r_p24, pp24, 2.0 * t)[mp24[(0, (1, 0, 0, 0), 1)]]) ** 2
                st_q24, r_q24 = build_axial_sector(0, k_max=1, a=a_val, b=1.0, grid_n=1, offset=-1.0 / 16.0, positive_free_only=True)
                mq24 = {st: i for i, st in enumerate(st_q24)}
                pq24 = [0j] * len(st_q24); pq24[mq24[(0, (0, 0, 0, 0), 1)]] = 1.0 + 0j
                q24_t = abs(evolve_sparse(r_q24, pq24, t)[mq24[(1, (0, 1, 0, 0), 0)]]) ** 2
                q24_2t = abs(evolve_sparse(r_q24, pq24, 2.0 * t)[mq24[(1, (0, 1, 0, 0), 0)]]) ** 2
                f4_24 = (15.0 / 34.0) * ((4.0 * p24_t - p24_2t) - 0.1 * (4.0 * q24_t - q24_2t))
                gdiff = abs(f4_24 - f4)
                assert gdiff < 1e-12
                max_grid_diff = max(max_grid_diff, gdiff)
            if label == "a1":
                assert f4 <= -floor_f4
            else:
                assert f4 >= floor_f4
            rec4[f"F4_{label}"] = f4
            rec4[f"DP_{label}"] = 4.0 * p_t - p_2t
            rec4[f"DQ_{label}"] = 4.0 * q_t - q_2t
        strict_rows_out.append(rec4)

    max_step_conv_err = max(max_step_conv_3arm, max_step_conv_recoil, max_step_conv_4cnt)
    return {
        "provenance": "[Calculated]",
        "grid_sides_tested": [12, 24],
        "cutoff_K_tested": 1,
        "coupling_g_at_b1": "1/256",
        "step_doubling_max_vec_err_three_arm": max_step_conv_3arm,
        "step_doubling_max_vec_err_recoil_bit": max_step_conv_recoil,
        "step_doubling_max_vec_err_four_count": max_step_conv_4cnt,
        "step_doubling_max_vec_err_all_three": max_step_conv_err,
        "grid_12_vs_24_max_score_diff": max_grid_diff,
        "three_arm": {
            "denominator_weight": 13,
            "s1_exact_coeff": str(s1_coeff),
            "s13_exact_coeff": str(s13_coeff),
            "margin_coeff": "1/80",
            "prob_error_tol_coeff": "1/100",
            "samples": three_arm_rows,
        },
        "recoil_bit": {
            "bit_scale": "15/34",
            "margin_denom": 1200,
            "samples": recoil_rows,
        },
        "strict_positive_four_count": {
            "momentum_offset": "-1/16",
            "energy_floor_theorem": "1/192",
            "energy_floor_gershgorin_k1": round(min_gershgorin, 8),
            "score_margin_denom": 68,
            "freq_tol_denom": 374,
            "samples": strict_rows_out,
        },
    }


# ---------------------------------------------------------------------------
# 3. Scalar-flight network 1/3 bound & 8-diagonal 1/sqrt(3) counterexample
# ---------------------------------------------------------------------------
def scalar_flight_network() -> dict[str, Any]:
    """
    Verifies finite separation at h = 0.1, a = 1 (> 1/76800), 3-stage unitary
    attainment for |a| <= 1/3, and 8-diagonal counterexample at a = 1/sqrt(3)
    with local merger cross-momentum excess 2 sin(h/sqrt(3)).
    """
    h = 0.1
    lhs = 6.0 * (1.0 - h) * math.sin(h)
    rhs_at_delta = 2.0 * h + 15.0 * h * h + 30.0 * (1.0 / 160.0)
    assert lhs > rhs_at_delta
    assert Fraction(1, 160) ** 2 / 3 == Fraction(1, 76800)

    # 3-stage attainment at a = 1/3, h = 0.1
    a_stage = 1.0 / 3.0
    max_stage_err = 0.0
    for axis in (0, 1, 2):
        p_plus = mat2_scale(0.5, mat2_add(I2, PAULIS[axis]))
        p_minus = mat2_scale(0.5, mat2_add(I2, mat2_scale(-1.0, PAULIS[axis])))
        u_stage = mat2_add(
            mat2_scale(cmath.exp(-1j * h * (1.0 / 3.0) * (3.0 * a_stage)), p_plus),
            mat2_scale(cmath.exp(+1j * h * (1.0 / 3.0) * (3.0 * a_stage)), p_minus),
        )
        u_target = exp_minus_i_pauli(axis, a_stage * h)
        u_undone = mat2_mul(mat2_dag(u_target), u_stage)
        e0 = abs(u_undone[1][0]) ** 2
        e1 = abs(u_undone[0][1]) ** 2
        e2 = abs((u_undone[0][0] + u_undone[0][1] - u_undone[1][0] - u_undone[1][1]) / 2.0) ** 2
        max_stage_err = max(max_stage_err, e0, e1, e2)
    assert max_stage_err < 1e-30

    # 8-diagonal cube-corner counterexample at a = 1/sqrt(3)
    inv_sqrt3 = 1.0 / math.sqrt(3.0)
    projs = [
        (
            mat2_scale(0.5, mat2_add(I2, PAULIS[j])),
            mat2_scale(0.5, mat2_add(I2, mat2_scale(-1.0, PAULIS[j]))),
        )
        for j in range(3)
    ]
    corners = []
    for sx in (+1, -1):
        for sy in (+1, -1):
            for sz in (+1, -1):
                op = mat2_mul(
                    projs[0][0 if sx == 1 else 1],
                    mat2_mul(projs[1][0 if sy == 1 else 1], projs[2][0 if sz == 1 else 1]),
                )
                corners.append(((sx, sy, sz), op))

    launch_sum = ((0j, 0j), (0j, 0j))
    for _, op in corners:
        launch_sum = mat2_add(launch_sum, mat2_mul(mat2_dag(op), op))
    for r in range(2):
        for c in range(2):
            assert abs(launch_sum[r][c] - I2[r][c]) < 1e-14

    def eight_output(kvec: tuple[float, float, float]) -> tuple:
        tot = ((0j, 0j), (0j, 0j))
        for (sx, sy, sz), op in corners:
            ph = cmath.exp(-1j * inv_sqrt3 * (kvec[0] * sx + kvec[1] * sy + kvec[2] * sz))
            tot = mat2_add(tot, mat2_scale(ph, op))
        return tot

    u_arb = eight_output((0.37, -0.51, 0.29))
    prod_arb = mat2_mul(mat2_dag(u_arb), u_arb)
    for r in range(2):
        for c in range(2):
            assert abs(prod_arb[r][c] - I2[r][c]) < 1e-14

    max_eight_err = 0.0
    for axis in (0, 1, 2):
        kv = [0.0, 0.0, 0.0]
        kv[axis] = h
        u_out = eight_output((kv[0], kv[1], kv[2]))
        u_ref = exp_minus_i_pauli(axis, inv_sqrt3 * h)
        u_undone = mat2_mul(mat2_dag(u_ref), u_out)
        e0 = abs(u_undone[1][0]) ** 2
        e1 = abs(u_undone[0][1]) ** 2
        e2 = abs((u_undone[0][0] + u_undone[0][1] - u_undone[1][0] - u_undone[1][1]) / 2.0) ** 2
        max_eight_err = max(max_eight_err, e0, e1, e2)
    assert max_eight_err < 1e-30

    defect_samples = []
    for hv in [0.1, 0.3, 0.5, 1.0]:
        in_norm = 0.0
        out_vec = (0j, 0j)
        for (sx, sy, sz), op in corners:
            v0 = mat2_vec(op, (1.0 + 0j, 0j))
            vx = mat2_vec(op, (0j, 1.0 + 0j))
            # Verify z-input annihilation on every corner
            assert (abs(v0[0]) + abs(v0[1]) < 1e-14) or (abs(vx[0]) + abs(vx[1]) < 1e-14)
            ph = cmath.exp(-1j * inv_sqrt3 * hv * sx)
            comb = (v0[0] + 1j * ph * vx[0], v0[1] + 1j * ph * vx[1])
            in_norm += abs(comb[0]) ** 2 + abs(comb[1]) ** 2
            out_vec = (out_vec[0] + comb[0], out_vec[1] + comb[1])
        out_norm = abs(out_vec[0]) ** 2 + abs(out_vec[1]) ** 2
        defect = out_norm - in_norm
        exact_defect = 2.0 * math.sin(hv * inv_sqrt3)
        assert abs(defect - exact_defect) < 1e-13
        defect_samples.append({"h": hv, "defect": round(defect, 8), "exact_2sin": round(exact_defect, 8)})

    # Noncommuting trace identity regression check (Theorem 7b):
    # Right-multiplication A_hat_j = F_j exp(+i x sigma_j) satisfies
    # tr(sigma_j F_0^dag A_hat_j) = cos(x) tr(sigma_j F_0^dag F_j) + i sin(x) tr(F_0^dag F_j)
    # even when F_0 = F_1 = sigma_z does NOT commute with sigma_x!
    x_reg = 0.27
    rot_p = exp_minus_i_pauli(0, -x_reg)  # exp(+i x sigma_x)
    f0_nc, f1_nc = SZ, SZ
    a_hat_1 = mat2_mul(f1_nc, rot_p)
    a_left_1 = mat2_mul(rot_p, f1_nc)
    prod_hat = mat2_mul(SX, mat2_mul(mat2_dag(f0_nc), a_hat_1))
    prod_left = mat2_mul(SX, mat2_mul(mat2_dag(f0_nc), a_left_1))
    tr_hat = prod_hat[0][0] + prod_hat[1][1]
    tr_left = prod_left[0][0] + prod_left[1][1]
    tr_want = math.cos(x_reg) * 0j + 1j * math.sin(x_reg) * 2.0
    assert abs(tr_hat - tr_want) < 1e-15
    assert abs(tr_left - (-tr_want)) < 1e-15

    staged_err_at_h01 = math.sin((1.0 - 1.0 / 3.0) * 0.1) ** 2

    return {
        "provenance": "[Calculated]",
        "ceiling_a": "1/3",
        "h_test": 0.1,
        "lhs_at_h01": round(lhs, 8),
        "rhs_at_delta_1_160": round(rhs_at_delta, 8),
        "floor_wrong_prob_exact": "1/76800",
        "floor_wrong_prob_float": 1.0 / 76800.0,
        "staged_device_actual_err_h01": round(staged_err_at_h01, 8),
        "three_stage_max_err": max_stage_err,
        "noncommuting_trace_identity_err": abs(tr_hat - tr_want),
        "eight_diagonal": {
            "speed_a": round(inv_sqrt3, 8),
            "max_probe_err": max_eight_err,
            "merger_defect_samples": defect_samples,
        },
    }


# ---------------------------------------------------------------------------
# 4. Storage-ring confrontation I: Brookhaven E821 & Bertozzi 1964
# ---------------------------------------------------------------------------
def e821_ring_bounds() -> dict[str, Any]:
    """
    Frame-independent complete-turn ring inequality vs Brookhaven E821
    (Bennett et al., Phys. Rev. D 73, 072003, 2006) and Bertozzi (1964).
    """
    r_nom_m = 7.112
    aperture_w_m = 0.090
    period_nom_ns = 149.0
    t_nom_lm = period_nom_ns * C_SI_M_S / 1e9
    circ_nom_m = 2.0 * math.pi * r_nom_m
    d_nom_m = 4.0 * r_nom_m * math.sqrt(2.0)

    r_min_m = 7.0
    eps_m = 0.1
    period_allow_ns = 153.0
    t_allow_lm_exact = period_allow_ns * C_SI_M_S / 1e9
    t_allow_lm = 46.0
    assert t_allow_lm_exact <= t_allow_lm
    assert r_nom_m - aperture_w_m / 2.0 >= r_min_m
    assert aperture_w_m <= eps_m

    chord_min_m = 49.0 / 5.0
    assert chord_min_m ** 2 < 2.0 * r_min_m ** 2
    d_min_m = 4.0 * chord_min_m  # 39.2 m exact

    a_test = Fraction(17, 20)
    lhs_085 = a_test * Fraction(196, 5)
    rhs_085 = a_test ** 2 * Fraction(46, 1) + (1 - a_test ** 2) * Fraction(1, 10)
    assert lhs_085 > rhs_085  # 33.32 > 33.26275

    def solve_ring_min_a(d_val: float, t_val: float, eps_val: float) -> float:
        qa = t_val - eps_val
        qb = -d_val
        qc = eps_val
        disc = qb * qb - 4.0 * qa * qc
        assert disc > 0.0
        return (-qb + math.sqrt(disc)) / (2.0 * qa)

    a_min_conservative = solve_ring_min_a(d_min_m, t_allow_lm, eps_m)
    a_min_nominal = solve_ring_min_a(d_nom_m, t_nom_lm, aperture_w_m)
    assert a_min_conservative > 0.85

    h_max = Fraction(4, 5)
    d_stride_cap = Fraction(3, 5) * 46 + Fraction(16, 15) * Fraction(1, 10) + Fraction(16, 5) * (4 * h_max)
    assert float(d_stride_cap) < d_min_m  # 2846/75 = 37.9467 < 39.2

    d_curve = []
    for av in [1.0 / 3.0, 0.4, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 1.0]:
        d_max = av * t_allow_lm + ((1.0 - av * av) / av) * eps_m
        d_curve.append({"a": round(av, 6), "D_max_m": round(d_max, 4), "passes_39p2": d_max >= d_min_m})

    bert_33_lm = 33.0 * C_SI_M_S / 1e9
    assert (bert_33_lm + 2.0 * 1.0) ** 2 <= 12.0 ** 2 < 3.0 * (8.0 ** 2)

    return {
        "provenance": "[Model input / derived bound]",
        "e821_inputs": {
            "radius_m": r_nom_m,
            "aperture_m": aperture_w_m,
            "period_ns": period_nom_ns,
            "light_travel_m": round(t_nom_lm, 4),
            "circumference_m": round(circ_nom_m, 4),
            "nominal_chord_sum_m": round(d_nom_m, 4),
        },
        "allowances": {
            "r_min_m": r_min_m,
            "eps_m": eps_m,
            "period_allow_ns": period_allow_ns,
            "t_allow_lm_exact": round(t_allow_lm_exact, 4),
            "t_allow_lm": t_allow_lm,
            "chord_min_m": chord_min_m,
            "d_min_m": d_min_m,
        },
        "a085_lhs_m": float(lhs_085),
        "a085_rhs_m": float(rhs_085),
        "excluded_cap_exact": "17/20",
        "a_min_conservative": round(a_min_conservative, 6),
        "a_min_nominal": round(a_min_nominal, 6),
        "stride_h_max_m": 0.8,
        "stride_d_cap_exact": str(d_stride_cap),
        "stride_d_cap_m": round(float(d_stride_cap), 4),
        "d_curve": d_curve,
        "bertozzi_1964": {
            "distance_m": 8.4,
            "t_0p5_MeV_ns": 32.3,
            "t_1p5_MeV_ns": 29.2,
            "allow_time_ns": 33.0,
            "allow_light_m": round(bert_33_lm, 4),
            "allow_dist_m": 8.0,
            "stride_1m_rhs": round((bert_33_lm + 2.0) ** 2, 4),
            "required_3d2": 192.0,
        },
    }


# ---------------------------------------------------------------------------
# 5. Storage-ring confrontation II: Berlin MLS & 23/450 coherent floor
# ---------------------------------------------------------------------------
def encode_six_port(r0: complex, r1: complex) -> tuple[complex, ...]:
    """Equal-split three-axis Pauli spinor embedding into six directional ports."""
    inv_rt2 = 1.0 / math.sqrt(2.0)
    return (
        (r0 + r1) * inv_rt2,
        (r0 - r1) * inv_rt2,
        (r0 - 1j * r1) * inv_rt2,
        (r0 + 1j * r1) * inv_rt2,
        r0,
        r1,
    )


def six_port_stats(f6: tuple[complex, ...]) -> tuple[float, float]:
    """Return (density N(f), spatial current magnitude |J(f)|) for six directional ports."""
    nf = sum(abs(z) ** 2 for z in f6)
    jf = math.sqrt(
        (abs(f6[0]) ** 2 - abs(f6[1]) ** 2) ** 2
        + (abs(f6[2]) ** 2 - abs(f6[3]) ** 2) ** 2
        + (abs(f6[4]) ** 2 - abs(f6[5]) ** 2) ** 2
    )
    return nf, jf


def mls_meter_and_leak_bounds() -> dict[str, Any]:
    """
    Open-interval current-meter inequality vs Berlin MLS (Petenev et al., IBIC 2022 MOP31;
    Klein et al., PRSTAB 2008; Budz et al., EPAC 2006 THPLS013), plus incoherent 1/3
    fast-sector floor and exact 23/450 six-port squared-distance floor.
    """
    d_box_m = 50.0
    alpha_l_m = 40.0
    t_window_lm = 30_000.0
    f_q_max_pa = 550.0
    f_min_hz = 6_000_000.0
    v_max = 300_000_000.0

    prefactor = v_max * f_q_max_pa / f_min_hz
    assert abs(prefactor - 27_500.0) < 1e-12

    def max_current_pa(a_val: float, alpha_l: float = alpha_l_m, d_box: float = d_box_m, t_lm: float = t_window_lm) -> float:
        r_ratio = (1.0 + (a_val * a_val * t_lm + (1.0 - a_val * a_val) * 2.0 * d_box) / (a_val * alpha_l)) / t_lm
        return prefactor * r_ratio

    i_cap_theorem_a13 = Fraction(27500, 1) * Fraction(7, 800)  # 1925/8 = 240.625 < 241
    assert i_cap_theorem_a13 == Fraction(1925, 8)
    i_cap_exact_a13 = max_current_pa(1.0 / 3.0)
    assert i_cap_exact_a13 < float(i_cap_theorem_a13) < 241.0

    i_cap_a070 = max_current_pa(0.70)
    assert i_cap_a070 < 500.0

    lo, hi = 0.5, 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if max_current_pa(mid) < 500.0:
            lo = mid
        else:
            hi = mid
    a_crit_500 = 0.5 * (lo + hi)
    assert a_crit_500 > 0.70

    # Infinite-window (D/T -> 0), full 48 m circumference nominal reference ratio
    a_nom_527_inf_window = (527.0 / 541.0) * (48.0 * 6.25e6 / C_SI_M_S)

    current_curve = [
        {"a": round(av, 6), "I_max_pA": round(max_current_pa(av), 3)}
        for av in [0.1, 0.2, 1.0 / 3.0, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 0.9, 1.0]
    ]

    # --- Incoherent two-part floor > 1/3 with explicit endpoint convexity check ---
    def rhs_convex(q: Fraction) -> Fraction:
        return Fraction(1, 9) * (1 - q) ** 2 + Fraction(8, 9) * (Fraction(1, 300) + q) ** 2

    q_edge = Fraction(1, 3)
    lhs_inc = (Fraction(29, 40) - q_edge) ** 2
    rhs_inc_0 = rhs_convex(Fraction(0))
    rhs_inc_13 = rhs_convex(q_edge)
    assert rhs_inc_0 < rhs_inc_13 < lhs_inc

    # --- Boosted frame-independent mean speed floor > 14/25 ---
    boost_curve = []
    min_ratio_m_u = 1.0
    s_b, f_b, d_b = 1.0, 29.0 / 40.0, 1.0 / 300.0
    for beta in [0.0, 0.1, 0.25, 0.4, 0.5, 0.58, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99]:
        gam = 1.0 / math.sqrt(1.0 - beta * beta)
        rap = beta * gam
        u_min = gam * (s_b - d_b)
        r1 = 1.0 - (gam + rap) * (s_b - f_b) / u_min
        r2 = (gam - s_b / u_min) / rap if rap > 1e-12 else 0.0
        r_lb = max(r1, r2)
        assert r_lb > 14.0 / 25.0
        min_ratio_m_u = min(min_ratio_m_u, r_lb)
        boost_curve.append({"beta": beta, "gamma": round(gam, 4), "min_mean_speed": round(r_lb, 6)})

    # --- Coherent six-port inequality 7|J(f)| <= 3 N(f) + 18 N(f - g) ---
    floor_23_450 = (7 * Fraction(14, 25) - 3) / 18
    assert floor_23_450 == Fraction(23, 450)

    # Exact admissible saturation witness: g = encode_six_port(1/sqrt(2), 1/sqrt(2)),
    # scale +x port by 9/7 and remaining 5 ports by 6/7 -> N(f) = 153/49, |J| = 81/49, N(f-g) = 6/49
    inv_rt2 = 1.0 / math.sqrt(2.0)
    g_sat = encode_six_port(inv_rt2, inv_rt2)
    f_sat = tuple((9.0 / 7.0 if idx == 0 else 6.0 / 7.0) * g_sat[idx] for idx in range(6))
    nf_sat, jf_sat = six_port_stats(f_sat)
    ndiff_sat = sum(abs(f_sat[k] - g_sat[k]) ** 2 for k in range(6))
    assert abs(nf_sat - 153.0 / 49.0) < 1e-13
    assert abs(jf_sat - 81.0 / 49.0) < 1e-13
    assert abs(ndiff_sat - 6.0 / 49.0) < 1e-13
    assert abs(7.0 * jf_sat - (3.0 * nf_sat + 18.0 * ndiff_sat)) < 1e-13

    rng = random.Random(20261224)
    min_slack_6route = 1e9
    for _ in range(500):
        r0 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        r1 = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        g6 = encode_six_port(r0, r1)
        ng, jg = six_port_stats(g6)
        assert abs(jg - ng / 3.0) < 1e-12

        f6 = tuple(complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(6))
        nf, jf = six_port_stats(f6)
        ndiff = sum(abs(f6[k] - g6[k]) ** 2 for k in range(6))
        slack = (3.0 * nf + 18.0 * ndiff - 7.0 * jf) / max(nf, 1e-12)
        assert slack >= -1e-12
        if slack < min_slack_6route:
            min_slack_6route = slack

    leak_curve = []
    for eta in [0.0, 0.01, 0.02, 0.03, 0.04, 23.0 / 450.0, 0.06, 0.08, 0.10, 0.15, 0.222222]:
        v_ub = min(1.0, (3.0 + 18.0 * eta) / 7.0)
        leak_curve.append({"eta": round(eta, 6), "upper_bound_speed": round(v_ub, 6), "clears_14_25": v_ub > 14.0 / 25.0})

    return {
        "provenance": "[Model input / derived bound]",
        "mls_inputs": {
            "circumference_m": 48.0,
            "bend_radius_m": 1.528,
            "rev_freq_MHz": 6.25,
            "counted_inventory_scale_fQ_pA": 541,
            "optical_transfer_readings_pA": [539, 536, 527],
            "lowest_optical_reading_pA": 527,
        },
        "allowances": {
            "D_box_m": d_box_m,
            "alpha_L_min_m": alpha_l_m,
            "T_window_lm": t_window_lm,
            "fQ_max_pA": f_q_max_pa,
            "f_min_MHz": 6.0,
            "v_max_m_s": v_max,
            "I_floor_pA": 500,
        },
        "a13_theorem_cap_exact_pA": float(i_cap_theorem_a13),
        "a13_ceiling_int_pA": 241,
        "a13_exact_formula_pA": round(i_cap_exact_a13, 3),
        "a13_pct_of_527": round(100.0 * 241.0 / 527.0, 2),
        "excluded_cap_at_500pA": "7/10",
        "a_crit_500pA": round(a_crit_500, 6),
        "a_nominal_527pA_inf_window": round(a_nom_527_inf_window, 6),
        "current_curve": current_curve,
        "incoherent_fast_floor": "1/3",
        "incoherent_lhs_at_1_3": round(float(lhs_inc), 8),
        "incoherent_rhs_at_0": round(float(rhs_inc_0), 8),
        "incoherent_rhs_at_1_3": round(float(rhs_inc_13), 8),
        "boosted_mean_speed_floor": "14/25",
        "boosted_min_speed_verified": round(min_ratio_m_u, 6),
        "boost_curve": boost_curve,
        "coherent_six_route_floor_exact": "23/450",
        "coherent_six_route_floor_pct": round(100.0 * 23.0 / 450.0, 4),
        "six_route_saturation_witness": {
            "N_f": "153/49",
            "J_f": "81/49",
            "N_diff": "6/49",
            "slack_at_coeff_18": 0.0,
        },
        "six_route_min_slack_500_trials": round(min_slack_6route, 6),
        "leak_curve": leak_curve,
    }


# ---------------------------------------------------------------------------
# 6. Tilted-box representation, 5-row tag-sorted imitation rival, & twin test
# ---------------------------------------------------------------------------
def five_row_imitation_and_twins() -> dict[str, Any]:
    """
    Verifies:
      - Locally open slower counterexample S = {e^{ikz} e^{-iak sigma_z t} b}
        satisfying unit-speed representation with Hermitian V = (a - 1) k sigma_z.
      - Five-row linear isometry C_a(r) reproducing density rho, current a r^dagger sigma r,
        tag-sorted down share 0, direct down share (1-a)/2, and twin ratio (1-a^2)/2.
    """
    # Verify single-mode locally open slower family (a = 1/3, k = 2.0):
    # i(dt + sigma_z dz) psi = (a - 1) k sigma_z psi -> Hermitian V = (-4/3) sigma_z
    k_mode, a_mode = 2.0, 1.0 / 3.0
    v_diag_0 = (a_mode - 1.0) * k_mode * (+1.0)
    v_diag_1 = (a_mode - 1.0) * k_mode * (-1.0)
    # Check i(-i a k sigma_z + i k sigma_z) = (a - 1) k sigma_z
    assert abs(1j * (-1j * a_mode * k_mode + 1j * k_mode) - v_diag_0) < 1e-15
    assert abs(1j * (+1j * a_mode * k_mode - 1j * k_mode) - v_diag_1) < 1e-15

    def five_rows(a_val: float, r0: complex, r1: complex) -> list[tuple[complex, complex]]:
        sa = math.sqrt(a_val)
        c = math.sqrt((1.0 - a_val) / 2.0)
        return [
            (sa * r0, sa * r1),
            (c * r0, 0j),
            (0j, c * r0),
            (c * r1, 0j),
            (0j, c * r1),
        ]

    def row_four_current(rows: list[tuple[complex, complex]]) -> tuple[float, float, float, float]:
        rho = sum(abs(u) ** 2 + abs(v) ** 2 for u, v in rows)
        jx = sum(2.0 * (u.conjugate() * v).real for u, v in rows)
        jy = sum(2.0 * (u.conjugate() * v).imag for u, v in rows)
        jz = sum(abs(u) ** 2 - abs(v) ** 2 for u, v in rows)
        return rho, jx, jy, jz

    samples = []
    for a_val in [0.0, 1.0 / 3.0, 0.5, 0.75, 1.0]:
        r0, r1 = 0.8 + 0.1j, 0.3 - 0.5j
        rows = five_rows(a_val, r0, r1)
        rho, jx, jy, jz = row_four_current(rows)
        rho_r, jx_r, jy_r, jz_r = row_four_current([(r0, r1)])
        assert abs(rho - rho_r) < 1e-14
        assert abs(jx - a_val * jx_r) < 1e-14
        assert abs(jy - a_val * jy_r) < 1e-14
        assert abs(jz - a_val * jz_r) < 1e-14

        z_pt, t_pt = 0.25, 0.1
        amp_up = 0.5 * (1.0 + 1j) * (cmath.exp(2j * (z_pt - a_val * t_pt)) - cmath.exp(1j * (z_pt - a_val * t_pt)))
        rows_up = five_rows(a_val, amp_up, 0j)
        tot_pow = sum(abs(u) ** 2 + abs(v) ** 2 for u, v in rows_up)
        direct_down = sum(abs(v) ** 2 for _, v in rows_up) / tot_pow
        tag_sorted_down = (
            abs(rows_up[0][1]) ** 2
            + abs(rows_up[3][0]) ** 2 + abs(rows_up[3][1]) ** 2
            + abs(rows_up[4][0]) ** 2 + abs(rows_up[4][1]) ** 2
        ) / tot_pow
        ru, jxu, jyu, jzu = row_four_current(rows_up)
        twin_ratio = (ru * ru - (jxu * jxu + jyu * jyu + jzu * jzu)) / (2.0 * ru * ru)

        assert abs(direct_down - (1.0 - a_val) / 2.0) < 1e-14
        assert abs(tag_sorted_down - 0.0) < 1e-14
        assert abs(twin_ratio - (1.0 - a_val * a_val) / 2.0) < 1e-14

        samples.append(
            {
                "a": round(a_val, 6),
                "direct_down_share": round(direct_down, 6),
                "tag_sorted_down_share": round(tag_sorted_down, 6),
                "twin_ratio": round(twin_ratio, 6),
            }
        )

    assert Fraction(1 - Fraction(1, 3) ** 2, 2) == Fraction(4, 9)
    return {
        "provenance": "[Calculated]",
        "tilted_normals": [[1, 0, 0, 0], ["5/4", "3/4", 0, 0], ["5/4", 0, "3/4", 0], ["5/4", 0, 0, "3/4"]],
        "open_slower_counterexample_V_at_a13_k2": [round(v_diag_0, 6), round(v_diag_1, 6)],
        "a13_direct_down_exact": "1/3",
        "a13_tag_sorted_down_exact": "0",
        "a13_twin_ratio_exact": "4/9",
        "a1_twin_ratio_exact": "0",
        "samples": samples,
    }


# ---------------------------------------------------------------------------
# 7. Recoil ladder, screen bypass, moving dark plane, first-partner, donor
# ---------------------------------------------------------------------------
def recoil_passing_partners_transfer() -> dict[str, Any]:
    """
    Verifies:
      - Three-momentum curvature D(r) - (D(0)+D(2r))/2 = (1-a^2)(rg)^2.
      - Cumulative recoil deficit E(0) - P(0) = (1-a)mg with starting-point causality.
      - Explicit equal-matrix (B^dagger B = A^dagger A) screen-bypass construction with
        independent positive directional scales f_A = 6, f_B = 5 -> 17/15 lab odds ratio.
      - Moving dark plane unseen response under total premise Delta E = a Delta P.
      - Velocity-independent first-partner recovery a = 1 + 2(H-L-U)/(U+V) and
        speed 3/5 polarity behavior (a=1 stays positive at 1/2 Delta_lab; a=1/3 flips to -Delta_lab).
      - Single-donor transfer thresholds.
    """
    a13 = Fraction(1, 3)
    curv_a13 = 1 - a13 ** 2
    assert curv_a13 == Fraction(8, 9)

    ladder_m = []
    for m in [1, 3, 6, 10, 20]:
        e0_a13 = a13 * 1 + (1 - a13) * (m + 1)
        p0 = Fraction(1, 1)
        deficit = e0_a13 - p0
        assert deficit == (1 - a13) * m
        assert e0_a13 + p0 >= 0
        ladder_m.append(
            {
                "m": m,
                "E0_a13": round(float(e0_a13), 6),
                "E0_minus_P0_a13": round(float(deficit), 6),
                "E0_minus_P0_a1": 0.0,
            }
        )

    o_min = Fraction(3, 2)
    p_low_min = o_min / (1 + o_min)
    assert p_low_min == Fraction(3, 5)

    # Explicit equal-matrix visible arrays A = B = [sqrt(2/3) e_0; sqrt(1/3) e_1]
    # Verify A^dagger A = B^dagger B = diag(2/3, 1/3), E_array = 1, P_z,array = 1/3
    vis_rows = [(math.sqrt(2.0 / 3.0) + 0j, 0j), (0j, math.sqrt(1.0 / 3.0) + 0j)]
    e_arr = sum(abs(u) ** 2 + abs(v) ** 2 for u, v in vis_rows)
    p_arr = sum(abs(u) ** 2 - abs(v) ** 2 for u, v in vis_rows)
    assert abs(e_arr - 1.0) < 1e-15 and abs(p_arr - 1.0 / 3.0) < 1e-15
    # Independent positive directional gains f_A = 6, f_B = 5
    e_vis_hi, p_vis_hi, u_hi, r_hi = Fraction(6), Fraction(2), Fraction(0), Fraction(0)
    e_vis_lo, p_vis_lo, v_lo, s_lo = Fraction(5), Fraction(5, 3), Fraction(2, 3), Fraction(-2, 3)
    assert (e_vis_hi + u_hi) - (e_vis_lo + v_lo) == a13
    assert (p_vis_hi + r_hi) - (p_vis_lo + s_lo) == 1
    assert (1 - a13) * u_hi + (1 + a13) * v_lo == (1 - a13 ** 2)
    odds_ratio_lo = (e_vis_lo + v_lo) / e_vis_lo
    assert odds_ratio_lo == Fraction(17, 15)

    # Moving dark plane under explicit total premise Delta E = a Delta P:
    # Delta P - a Delta E = (1 - a^2) Delta P = (8/9) Delta P at a = 1/3
    unseen_sum_a13 = 1 - a13 ** 2
    assert unseen_sum_a13 == Fraction(8, 9)

    # First-partner velocity-independent recovery & speed 3/5 polarity behavior
    partner_checks = []
    for beta in [-0.8, -0.6, 0.0, 0.3, 0.6, 0.85]:
        gam = 1.0 / math.sqrt(1.0 - beta * beta)
        hz = beta * gam
        g_val = 1.0
        u_odds = 2.0 * g_val * (gam - hz)
        v_odds = 2.0 * g_val * (gam + hz)
        for a_val in [1.0, 1.0 / 3.0]:
            h_minus_l = 2.0 * g_val * (a_val * gam - hz)
            rec_a = 1.0 + 2.0 * (h_minus_l - u_odds) / (u_odds + v_odds)
            assert abs(rec_a - a_val) < 1e-14
            c_gain, d_bg = 1.37, 0.42
            s5 = 6.0 * (c_gain * h_minus_l) - 5.0 * (c_gain * u_odds + d_bg) + (c_gain * v_odds + d_bg) + 4.0 * d_bg
            s5_exact = c_gain * (3.0 * a_val - 2.0) * (u_odds + v_odds)
            assert abs(s5 - s5_exact) < 1e-13
        if abs(beta - 0.6) < 1e-12:
            dlab_a1 = 2.0 * 1.0
            dmov_a1 = 2.0 * (1.0 * gam - hz)
            dlab_a13 = 2.0 * (1.0 / 3.0)
            dmov_a13 = 2.0 * ((1.0 / 3.0) * gam - hz)
            # At a = 1: decreases by half (2g -> g), staying positive!
            assert abs(dmov_a1 - 0.5 * dlab_a1) < 1e-14 and 0.0 < dmov_a1 < dlab_a1
            # At a = 1/3: flips sign (+2g/3 -> -2g/3)!
            assert abs(dmov_a13 - (-dlab_a13)) < 1e-14 and dmov_a13 < 0.0 < dlab_a13
        partner_checks.append(
            {
                "beta": beta,
                "H_minus_L_a1": round(2.0 * (1.0 * gam - hz), 6),
                "H_minus_L_a13": round(2.0 * ((1.0 / 3.0) * gam - hz), 6),
                "U": round(u_odds, 6),
                "V": round(v_odds, 6),
            }
        )

    p_donor_a13 = (1 + a13) / 2
    res_donor_a13 = 1 - p_donor_a13
    assert p_donor_a13 == Fraction(2, 3) and res_donor_a13 == Fraction(1, 3)

    # Explicit unitary contact realization of both single-donor branches (Theorem 16d):
    # U = 1/sqrt(2) [[1, 1], [-1, 1]] (unitary, active U_01 = 1/sqrt(2) != 0)
    u00 = u01 = u11 = 1.0 / math.sqrt(2.0)
    u10 = -u00

    def pair_weight(a_r: tuple[complex, complex], b_r: tuple[complex, complex]) -> float:
        return abs(a_r[0] * b_r[1] - a_r[1] * b_r[0]) ** 2

    def row_epz(r: tuple[complex, complex]) -> tuple[float, float]:
        # Row energy E = rho/2, axial momentum P_z = J_z/2
        return 0.5 * (abs(r[0]) ** 2 + abs(r[1]) ** 2), 0.5 * (abs(r[0]) ** 2 - abs(r[1]) ** 2)

    # Branch 1 (a = 1/3, g = 1, p = 2/3 -> backward residual 1/3 in 1 contact):
    x1 = (math.sqrt(2.0 * (2.0 / 3.0)) + 0j, 0j)
    z1 = (0j, math.sqrt(2.0 * (1.0 / 3.0)) + 0j)
    y1 = ((z1[0] - u00 * x1[0]) / u01, (z1[1] - u00 * x1[1]) / u01)
    assert pair_weight(x1, y1) > 0.1
    x1_out = (u00 * x1[0] + u01 * y1[0], u00 * x1[1] + u01 * y1[1])
    y1_out = (u10 * x1[0] + u11 * y1[0], u10 * x1[1] + u11 * y1[1])
    assert abs(x1_out[0] - z1[0]) + abs(x1_out[1] - z1[1]) < 1e-14
    de1 = row_epz(y1_out)[0] - row_epz(y1)[0]
    dp1 = row_epz(y1_out)[1] - row_epz(y1)[1]
    assert abs(de1 - 1.0 / 3.0) < 1e-14 and abs(dp1 - 1.0) < 1e-14

    # Branch 2 (a = 1, g = 1, p = 5/3 -> forward residual 2/3 in 2 contacts via independent w):
    x2 = (math.sqrt(2.0 * (5.0 / 3.0)) + 0j, 0j)
    w_mid = (0j, 1.0 + 0j)  # linearly independent of x2
    z2 = (math.sqrt(2.0 * (2.0 / 3.0)) + 0j, 0j)
    y2a = ((w_mid[0] - u00 * x2[0]) / u01, (w_mid[1] - u00 * x2[1]) / u01)
    assert pair_weight(x2, y2a) > 0.1
    x2_mid = (u00 * x2[0] + u01 * y2a[0], u00 * x2[1] + u01 * y2a[1])
    y2a_out = (u10 * x2[0] + u11 * y2a[0], u10 * x2[1] + u11 * y2a[1])
    y2b = ((z2[0] - u00 * x2_mid[0]) / u01, (z2[1] - u00 * x2_mid[1]) / u01)
    assert pair_weight(x2_mid, y2b) > 0.1
    x2_fin = (u00 * x2_mid[0] + u01 * y2b[0], u00 * x2_mid[1] + u01 * y2b[1])
    y2b_out = (u10 * x2_mid[0] + u11 * y2b[0], u10 * x2_mid[1] + u11 * y2b[1])
    assert abs(x2_fin[0] - z2[0]) + abs(x2_fin[1] - z2[1]) < 1e-14
    de2 = (row_epz(y2a_out)[0] + row_epz(y2b_out)[0]) - (row_epz(y2a)[0] + row_epz(y2b)[0])
    dp2 = (row_epz(y2a_out)[1] + row_epz(y2b_out)[1]) - (row_epz(y2a)[1] + row_epz(y2b)[1])
    assert abs(de2 - 1.0) < 1e-14 and abs(dp2 - 1.0) < 1e-14

    assert Fraction(1, 2) / Fraction(5, 4) == Fraction(2, 5)
    assert (2 * Fraction(5, 4)) / (1 + 2 * Fraction(5, 4)) == Fraction(5, 7)

    return {
        "provenance": "[Calculated]",
        "three_momentum_curv_a13": str(curv_a13),
        "six_step_low_prob_min": str(p_low_min),
        "ladder_deficit_samples": ladder_m,
        "screen_bypass_a13": {
            "visible_array_norm_E": 1.0,
            "visible_array_norm_Pz": round(p_arr, 6),
            "f_A": 6,
            "f_B": 5,
            "upper": {"E_vis": 6, "P_vis": 2, "u": 0, "r": 0, "E_tot": 6, "P_tot": 2},
            "lower": {"E_vis": 5, "P_vis": "5/3", "v": "2/3", "s": "-2/3", "E_tot": "17/3", "P_tot": 1},
            "lab_odds_ratio": str(odds_ratio_lo),
            "lab_odds_ratio_float": round(float(odds_ratio_lo), 6),
        },
        "moving_dark_plane": {
            "requires_total_premise": "Delta E = a Delta P",
            "unseen_sum_a13": str(unseen_sum_a13),
            "min_single_change_a13": "4/9",
        },
        "first_partner": {
            "polarity_reversal_beta": "3/5",
            "a1_at_beta_3_5_behavior": "positive_half_of_lab",
            "a13_at_beta_3_5_behavior": "negative_reversal_of_lab",
            "score_error_coeff": 22,
            "reference_mean_m1_rest": "1/2",
            "reference_mean_m1_gamma54": "2/5",
            "crossing_prob_rest": "2/3",
            "crossing_prob_gamma54": "5/7",
            "beta_sweep": partner_checks,
        },
        "single_donor": {
            "a1_min_contacts": 2,
            "a1_condition": "p > g (forward residual p - g, existential over prepared partners)",
            "a1_two_contact_verified_de_dp": [round(de2, 6), round(dp2, 6)],
            "a13_exact_p_over_g": str(p_donor_a13),
            "a13_residual_over_g": str(res_donor_a13),
            "a13_min_contacts": 1,
            "a13_one_contact_verified_de_dp": [round(de1, 6), round(dp1, 6)],
            "p_eq_g_possible": False,
        },
    }


def physical_identifications() -> dict[str, Any]:
    """Explicit [Assumed] physical identifications separated from mathematical theorems."""
    return {
        "provenance": "[Assumed]",
        "items": [
            "E821 beam-monitor 149 ns recurrence peaks represent physical bunch transport across four orthogonal radial half-planes.",
            "Berlin MLS optical photodiode transfer preserves proportionality to through-current between 0.1-10 mA transformer calibration and 527-539 pA low-current operation.",
            "Berlin MLS counted-electron inventory Q bounds stored charge at the start of a no-injection metering window of duration >= 30,000 light-metres (~0.1 ms).",
            "Displaced Fourier phase readouts correspond to local spacetime measurements; no accompanying material frame is present when invoking Theorem 3 to exclude bare local a = 1/3.",
            "Equating the averaged sequential photon coupling b with the kinetic coefficient a = 1/3 is a model input rather than a consequence of sequential stepping alone.",
            "Realizing the diagonal binary measurement rule Pr(yes) = (16/17)U + (1/17)V + (1/2)(1 - U - V) = 1/2 + (15/34)(U - V) in Theorem 6 is an explicit measurement assumption.",
            "Six-port squared amplitude distance outside the equal-split Pauli subspace (via orthogonal projection g = (1/3) C C^dagger f) is a mathematical Hilbert-space bound; identifying it with a separate fast physical sector requires an additional dynamical model.",
            "Applying direct contact grouping without hidden-tag sorting in Theorem 14(c) is an operational readout premise rather than a consequence of single-row mixing invariance.",
            "Extending the visible dispersion step to total energy-momentum via Delta E = a Delta P in Theorem 16(b) is an explicit assumption.",
            "Operational realization of identically initialized (or reset/nondestructively read) unit-rest-mass two-row reference odds and common multiplicative gain c with independent background reading Z in Theorem 16(c) is a measurement premise.",
        ],
    }


def compute_all_fixtures() -> dict[str, Any]:
    """Compute the complete single-source-of-truth fixtures dictionary."""
    return {
        "schema_version": "1.3",
        "paper_slug": "coherent-motion-and-ring-bounds",
        "title": "Coherent Motion, Fundamental Clocks, and Storage-Ring Bounds",
        "si_c_m_s": C_SI_M_S,
        "radar_and_dark_fringe": dark_fringe_five_settings(),
        "clock_free": clock_free_discriminators(),
        "scalar_flight": scalar_flight_network(),
        "e821_ring": e821_ring_bounds(),
        "mls_meter_and_leak": mls_meter_and_leak_bounds(),
        "imitation_and_twins": five_row_imitation_and_twins(),
        "recoil_passing_partners": recoil_passing_partners_transfer(),
        "physical_identifications": physical_identifications(),
    }


def main() -> None:
    out_path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent / "fixtures.json"
    data = compute_all_fixtures()
    text = json.dumps(data, indent=2, sort_keys=False) + "\n"
    out_path.write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"Wrote {out_path} ({len(text)} bytes, sha256={digest})")


if __name__ == "__main__":
    main()
