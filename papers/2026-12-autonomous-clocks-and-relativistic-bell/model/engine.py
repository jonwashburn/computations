"""Mathematical verification engine for:
  "Autonomous Clocks, Charged Trajectories, and Relativistic Bell Violation in Exchange Physics"

Pure Python 3.10+ standard library only. Deterministic, single-source-of-truth engine shared by
the manuscript lockstep checker and numerical tests.
"""
from __future__ import annotations

import cmath
import math
from typing import Any


# ---------------------------------------------------------------------------
# 1. Autonomous Finite Fourier Clocks, Rotor & Coupled Unitary Evolution
# ---------------------------------------------------------------------------

def clock_launch_energy_per_hand(n: int, T: float) -> float:
    """Exact bare initial energy above ground for an n-level Fourier clock on [0, T]: pi*(n-1)/(2*T)."""
    if n < 1 or T <= 0.0:
        raise ValueError("Require n >= 1 and T > 0.")
    return math.pi * (n - 1) / (2.0 * T)


def clock_exact_mse(n: int, T: float, t: float) -> float:
    """Exact continuous free-clock pointer MSE for n >= 2: (2/n) * sin^2(n*pi*t/(2*T))."""
    if n < 1 or T <= 0.0:
        raise ValueError("Require n >= 1 and T > 0.")
    if n == 1:
        return (1.0 - math.cos(math.pi * t / T)) ** 2
    s = math.sin(0.5 * n * math.pi * t / T)
    return (2.0 / n) * s * s


def clock_exact_max_mse(n: int) -> float:
    """Exact continuous supremum of free-clock pointer MSE over t in [0, T]: 2/n for n >= 2."""
    if n < 1:
        raise ValueError("Require n >= 1.")
    return 4.0 if n == 1 else 2.0 / n


def clock_pointer_distribution(n: int, T: float, t: float) -> list[dict[str, float]]:
    """Exact pointer probability distribution on Z_n at time t starting from localized pointer d=0.

    Momentum levels are omega_k = pi * k / T for k = 0, ..., n-1.
    Amplitude at pointer site d is (1/n) * sum_{k=0}^{n-1} exp(i * (2*pi*d/n - pi*t/T) * k).
    """
    if n < 1 or T <= 0.0:
        raise ValueError("Require n >= 1 and T > 0.")
    rows: list[dict[str, float]] = []
    for d in range(n):
        angle = 2.0 * math.pi * d / n
        phase = angle - math.pi * t / T
        amp = sum(cmath.exp(1j * phase * k) for k in range(n)) / n
        prob = (amp.real * amp.real) + (amp.imag * amp.imag)
        rows.append({
            "d": d,
            "angle": angle,
            "x": math.cos(angle),
            "prob": prob,
        })
    return rows


def clock_pointer_moments(n: int, T: float, t: float) -> dict[str, float]:
    """Exact expectation, variance, and MSE of Re(e^{2*pi*i*d/n}) against cos(pi*t/T)."""
    dist = clock_pointer_distribution(n, T, t)
    target = math.cos(math.pi * t / T)
    norm_sum = sum(r["prob"] for r in dist)
    mean_x = sum(r["prob"] * r["x"] for r in dist)
    mse = sum(r["prob"] * (r["x"] - target) ** 2 for r in dist)
    var_x = sum(r["prob"] * (r["x"] - mean_x) ** 2 for r in dist)
    return {
        "n": n,
        "T": T,
        "t": t,
        "target_cos": target,
        "norm_sum": norm_sum,
        "mean_x": mean_x,
        "variance": var_x,
        "mse": mse,
        "exact_closed_form_mse": clock_exact_mse(n, T, t),
        "exact_max_mse": clock_exact_max_mse(n),
        "bound_4_over_n": 4.0 / n,
    }


def clock_rotor_velocity(x: float) -> float:
    """Algebraic local velocity coupling v_y(x) = 2 * min(x, 0) * sqrt(1 - x^2) * (2*x^2 - 1)."""
    if x < -1.0 - 1e-12 or x > 1.0 + 1e-12:
        raise ValueError("Pointer reading x must lie in [-1, 1].")
    xc = max(-1.0, min(1.0, x))
    return 2.0 * min(xc, 0.0) * math.sqrt(max(0.0, 1.0 - xc * xc)) * (2.0 * xc * xc - 1.0)


def ideal_returning_pulse(t: float, r: float = 2.0 * math.pi) -> float:
    """Central returning velocity pulse: 0 on [0, r], (1/2)*sin(2*pi*(t-r)/r) on [r, 2*r]."""
    if r <= 0.0:
        raise ValueError("Require r > 0.")
    if t <= r or t >= 2.0 * r:
        return 0.0
    return 0.5 * math.sin(2.0 * math.pi * (t - r) / r)


def _mat_mul(A: list[list[complex]], B: list[list[complex]]) -> list[list[complex]]:
    n = len(A)
    m = len(B[0])
    k_len = len(B)
    return [[sum(A[i][k] * B[k][j] for k in range(k_len)) for j in range(m)] for i in range(n)]


def _mat_vec(M: list[list[complex]], v: list[complex]) -> list[complex]:
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def _expm_hermitian_step(H: list[list[complex]], dt: float, order: int = 16) -> list[list[complex]]:
    """Compute exp(-i * dt * H) via scaling and Taylor series for small Hermitian matrices."""
    n = len(H)
    norm_inf = max(sum(abs(H[i][j]) for j in range(n)) for i in range(n))
    scale = abs(dt) * norm_inf
    s_pow = 0
    while scale > 0.25:
        scale *= 0.5
        s_pow += 1
    h_step = dt / (2 ** s_pow)
    A = [[-1j * h_step * H[i][j] for j in range(n)] for i in range(n)]
    res = [[1.0 + 0j if i == j else 0j for j in range(n)] for i in range(n)]
    term = [[1.0 + 0j if i == j else 0j for j in range(n)] for i in range(n)]
    for k in range(1, order + 1):
        term = _mat_mul(term, A)
        inv_k = 1.0 / k
        for i in range(n):
            for j in range(n):
                term[i][j] *= inv_k
                res[i][j] += term[i][j]
    for _ in range(s_pow):
        res = _mat_mul(res, res)
    return res


def coupled_autonomous_clock_convergence(
    T: float = 4.0 * math.pi,
    p_val: float = 0.5,
    dial_sizes: tuple[int, ...] = (12, 24, 48),
) -> list[dict[str, float]]:
    """Direct unitary matrix-exponential verification of Theorem 3(c) on a coupled clock-charge block.

    On a fixed momentum eigenvalue p_val, the time-independent Hamiltonian on pointer space C^n is
    H_auto = H_clk + p_val * diag(v_y(cos(2*pi*d/n))).
    For r = T / 2, the returning pulse v_y(t) = (1/2)sin(2*pi*(t-r)/r) on [r, 2r] integrates over
    [r, 3r/2] (i.e. t_mid = 3*T/4) to X(t_mid) = r / (2*pi) = T / (4*pi), giving target phase
    exp(-i * p_val * T / (4*pi)). We compare the coupled unitary output against the product state
    |psi_free(t_mid)> * exp(-i * p_val * X(t_mid)) directly.
    """
    if T <= 0.0:
        raise ValueError("Require T > 0.")
    t_mid = 0.75 * T
    target_disp = T / (4.0 * math.pi)
    target_phase_mid = cmath.exp(-1j * p_val * target_disp)
    rows: list[dict[str, float]] = []
    for n in dial_sizes:
        # Build H_clk in pointer basis: H_clk[d, d'] = (1/n) sum_{k=0}^{n-1} (pi*k/T) e^{2*pi*i*k*(d - d')/n}
        H = [[0j] * n for _ in range(n)]
        for d1 in range(n):
            for d2 in range(n):
                val = 0j
                for k in range(n):
                    omega_k = math.pi * k / T
                    val += omega_k * cmath.exp(2j * math.pi * k * (d1 - d2) / n)
                H[d1][d2] = val / n
            H[d1][d1] += p_val * clock_rotor_velocity(math.cos(2.0 * math.pi * d1 / n))
        U_mid = _expm_hermitian_step(H, t_mid)
        e0 = [1.0 + 0j if d == 0 else 0j for d in range(n)]
        psi_coupled = _mat_vec(U_mid, e0)
        # Target product state: free clock amplitude at t_mid multiplied by exp(-i * p_val * X(t_mid))
        psi_target = []
        for d in range(n):
            phase = 2.0 * math.pi * d / n - math.pi * t_mid / T
            free_amp = sum(cmath.exp(1j * phase * k) for k in range(n)) / n
            psi_target.append(free_amp * target_phase_mid)
        err_l2 = math.sqrt(sum(abs(a - b) ** 2 for a, b in zip(psi_coupled, psi_target)))
        norm_c = math.sqrt(sum(abs(a) ** 2 for a in psi_coupled))
        rows.append({
            "n": n,
            "t_probe": t_mid,
            "coupled_norm": norm_c,
            "l2_error_vs_ideal": err_l2,
        })
    return rows


# ---------------------------------------------------------------------------
# 2. Simultaneous Charged Radiation, Corrected Phase Calibration & Commutator
# ---------------------------------------------------------------------------

def finite_page_probe_check(L_prog: int = 64, x_pos: float = 0.5, q_probe: float = math.pi) -> dict[str, float]:
    """Direct complex-valued check of Theorem 2(c)'s forward-shift Fourier probe (T_q psi)(p) = psi(p+q).

    At q_probe * x_pos = pi/2, the target phase is exp(-i * pi/2) = -i, distinguishing it cleanly
    from the opposite sign +i.
    """
    if L_prog < 2:
        raise ValueError("Require L_prog >= 2.")
    # Uniform progression f(p) = 1/L_prog on p = 0, 1, ..., L_prog - 1 (scaled by q_probe)
    # Central character Psi(p) = exp(-i * (p * q_probe) * x_pos)
    psi_box = [math.sqrt(1.0 / L_prog) * cmath.exp(-1j * (p * q_probe) * x_pos) for p in range(L_prog)]
    # Forward shift (T_q psi)(p) = psi(p + 1) if p + 1 < L_prog else 0
    t_psi = [psi_box[p + 1] if p + 1 < L_prog else 0j for p in range(L_prog)]
    overlap = sum(a.conjugate() * b for a, b in zip(psi_box, t_psi))
    target = cmath.exp(-1j * q_probe * x_pos)
    expected_mag = (L_prog - 1) / float(L_prog)
    return {
        "L_prog": L_prog,
        "q_dot_X": q_probe * x_pos,
        "overlap_re": overlap.real,
        "overlap_im": overlap.imag,
        "target_re": target.real,
        "target_im": target.imag,
        "error_vs_target": abs(overlap - target),
        "error_vs_exact_box": abs(overlap - expected_mag * target),
        "error_vs_wrong_sign": abs(overlap - target.conjugate()),
    }


def resonant_dynamical_phase_rk4_check(G: float = 1.31148, q: float = 1.0 / 512.0, z_L: float = 0.25, z_R: float = -0.35, n_steps: int = 2000) -> dict[str, float]:
    """Independent RK4 integration of i alpha' = alpha + D(tau), Phi' = Re(alpha conj(D)) on [0, 2*pi]."""
    if G < 0.0:
        raise ValueError("Require G >= 0.")
    S_plus = cmath.exp(-1j * z_L) + cmath.exp(-1j * z_R)
    S_sq = abs(S_plus) ** 2
    coeff = math.sqrt(G / 2.0) * q * 0.5 * S_plus
    dt = (2.0 * math.pi) / n_steps
    alpha = 0j
    phi_single_sign = 0.0

    def rhs(tau: float, a: complex) -> tuple[complex, float]:
        d_val = coeff * math.sin(tau)
        da = -1j * (a + d_val)
        dphi = (a * d_val.conjugate()).real
        return da, dphi

    for i in range(n_steps):
        t0 = i * dt
        k1a, k1p = rhs(t0, alpha)
        k2a, k2p = rhs(t0 + 0.5 * dt, alpha + 0.5 * dt * k1a)
        k3a, k3p = rhs(t0 + 0.5 * dt, alpha + 0.5 * dt * k2a)
        k4a, k4p = rhs(t0 + dt, alpha + dt * k3a)
        alpha += (dt / 6.0) * (k1a + 2.0 * k2a + 2.0 * k3a + k4a)
        phi_single_sign += (dt / 6.0) * (k1p + 2.0 * k2p + 2.0 * k3p + k4p)

    # Both propagation signs sigma = +/-1 have identical |S|^2
    phi_both_rk4 = 2.0 * phi_single_sign
    phi_both_exact = -(3.0 * math.pi / 16.0) * G * (q * q) * S_sq
    return {
        "phi_rk4": phi_both_rk4,
        "phi_closed_form": phi_both_exact,
        "abs_error": abs(phi_both_rk4 - phi_both_exact),
        "rel_error": abs(phi_both_rk4 - phi_both_exact) / max(abs(phi_both_exact), 1e-30),
    }


def exact_visibility(alpha_diff_sq: float) -> float:
    """Exact unread coherent light overlap modulus exp(-||alpha - beta||^2 / 2)."""
    if alpha_diff_sq < 0.0:
        raise ValueError("Squared norm must be nonnegative.")
    return math.exp(-0.5 * alpha_diff_sq)


def radiation_resource_bounds(Q: float, t: float, eps: float) -> dict[str, float]:
    """Exact upper bounds on photon count, light energy, longitudinal push, and coherence loss."""
    if Q < 0.0 or t < 0.0 or eps <= 0.0:
        raise ValueError("Require Q >= 0, t >= 0, eps > 0.")
    n_ph_max = 8.0 * (Q * t) ** 2 / (math.pi * eps * eps)
    e_light_max = 16.0 * (Q * t) ** 2 / (math.pi * eps ** 3)
    long_push_max = (Q * Q) / (math.pi * eps)
    # Including dynamical radiation phase: <= 2 Q^2 (t/(pi eps) + 6 t^2/(pi eps^2)) <= 2 Q^2 (t/(pi eps) + 8 t^2/(pi eps^2))
    coherence_err_max = 2.0 * (Q * Q) * (t / (math.pi * eps) + 8.0 * t * t / (math.pi * eps * eps))
    return {
        "Q": Q,
        "t": t,
        "eps": eps,
        "expected_number_bound": n_ph_max,
        "expected_energy_bound": e_light_max,
        "longitudinal_push_bound": long_push_max,
        "coherence_deviation_bound": coherence_err_max,
        "visibility_lower_bound": 1.0 - coherence_err_max,
    }


def _bump_nodes_and_weights(n_nodes: int) -> tuple[list[float], list[float]]:
    """Normalized C_c^infinity probability density proportional to exp(-1/(1 - (2z)^2)) on (-1/2, 1/2)."""
    dz = 1.0 / n_nodes
    zs = [-0.5 + (i + 0.5) * dz for i in range(n_nodes)]
    raw = [math.exp(-1.0 / (1.0 - (2.0 * z) ** 2)) for z in zs]
    total = sum(raw)
    ws = [v / total for v in raw]
    return zs, ws


def _normal_line_full_overlap(G: float, q: float, n_nodes: int) -> float:
    """Phase-corrected unread overlap K(G) for the C_c^infinity symmetric bump on [-1/2, 1/2] (G >= 0).

    Includes BOTH the coherent-state modulus exp(-(G/2)(q*pi/2)^2 |S_+ - S_-|^2) AND the exact
    dynamical radiation phase factor cos((3*pi/16) * G * q^2 * (|S_+|^2 - |S_-|^2)),
    where S_+ = e^{-i z_{L+}} + e^{-i z_{R+}} and S_- = -(e^{-i z_{L-}} + e^{-i z_{R-}}).
    """
    if G < 0.0:
        raise ValueError("Normal-line intensity coupling G must be nonnegative (G >= 0).")
    zs, ws = _bump_nodes_and_weights(n_nodes)
    pairs: list[tuple[complex, float, float]] = []
    for z1, w1 in zip(zs, ws):
        e1 = cmath.exp(-1j * z1)
        for z2, w2 in zip(zs, ws):
            s_pair = e1 + cmath.exp(-1j * z2)
            s_sq = s_pair.real * s_pair.real + s_pair.imag * s_pair.imag
            pairs.append((s_pair, s_sq, w1 * w2))
    c_mod = -0.5 * G * ((q * math.pi / 2.0) ** 2)
    c_phase = (3.0 * math.pi / 16.0) * G * (q * q)
    total = 0.0
    for s1, sq1, w1 in pairs:
        for s2, sq2, w2 in pairs:
            s_tot = s1 + s2
            norm2 = s_tot.real * s_tot.real + s_tot.imag * s_tot.imag
            d_phi = c_phase * (sq1 - sq2)
            total += w1 * w2 * math.exp(c_mod * norm2) * math.cos(d_phi)
    return total


def normal_line_bounds(q: float = 1.0 / 512.0, T: float = 4.0 * math.pi, G_hi: float = 2.0) -> dict[str, float]:
    """Continuum visibility lower endpoint vs. G=2 normal-line upper bound on |z| <= 1/2 (T = 4*pi, G >= 0).

    Evaluates the phase-corrected C_c^infinity bump packet overlap at 16 and 24 midpoint nodes
    per coordinate to verify numerical quadrature convergence (< 1e-9 in K(2)).
    """
    if abs(T - 4.0 * math.pi) > 1e-12:
        raise ValueError("Resonant normal-line overlap formula requires benchmark duration T = 4*pi.")
    if q <= 0.0 or G_hi <= 0.0:
        raise ValueError("Require q > 0 and G_hi > 0.")
    v_cont_lower = math.exp(-8.0 * math.pi * q * q)
    cos_half = math.cos(0.5)
    k_g2_upper = math.exp(-((7.0 * math.pi * q / 4.0) ** 2))

    k0_24 = _normal_line_full_overlap(0.0, q, 24)
    k2_16 = _normal_line_full_overlap(G_hi, q, 16)
    k2_24 = _normal_line_full_overlap(G_hi, q, 24)
    quad_diff_k2 = abs(k2_24 - k2_16)
    if not (k0_24 >= v_cont_lower >= k2_24):
        raise ValueError(f"Target visibility {v_cont_lower} is not bracketed on [0, {G_hi}].")

    def solve_G(n_nodes: int) -> float:
        lo, hi = 0.0, G_hi
        for _ in range(56):
            mid = 0.5 * (lo + hi)
            if _normal_line_full_overlap(mid, q, n_nodes) > v_cont_lower:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    G_star_16 = solve_G(16)
    G_star_24 = solve_G(24)
    # Parameter-dependent derivative upper bound |K'(G)| <= q^2 * (2*pi^2 + 3*pi/4) valid for all q > 0, G >= 0
    deriv_bound = (q * q) * (2.0 * math.pi * math.pi + 0.75 * math.pi)
    return {
        "q": q,
        "T": T,
        "G_hi": G_hi,
        "cos_half": cos_half,
        "continuum_visibility_lower": v_cont_lower,
        "normal_line_G2_upper_bound": k_g2_upper,
        "packet_K_at_G0": k0_24,
        "packet_K_at_G_hi": k2_24,
        "quad_diff_K_hi_16_vs_24": quad_diff_k2,
        "calibrated_G_star_for_cont_lower": G_star_24,
        "quad_diff_G_star_16_vs_24": abs(G_star_24 - G_star_16),
        "calibrated_K_at_G_star": _normal_line_full_overlap(G_star_24, q, 24),
        "derivative_bound": deriv_bound,
        "lipschitz_bound_9_over_200_valid": deriv_bound < 9.0 / 200.0,
    }


def shared_mode_commutator_im(
    G: float,
    s: float,
    t: float,
    z_A: float,
    z_B: float,
    q: float = 1.0 / 512.0,
    r: float = 2.0 * math.pi,
) -> float:
    """Exact vacuum imaginary commutator Im <0|[V_A~(s), V_B~(t)]|0> = 4 a(s) a(t) cos(z_A - z_B) sin(t - s) (G >= 0)."""
    if G < 0.0:
        raise ValueError("Normal-line intensity coupling G must be nonnegative (G >= 0).")
    a_s = math.sqrt(G / 2.0) * q * ideal_returning_pulse(s, r)
    a_t = math.sqrt(G / 2.0) * q * ideal_returning_pulse(t, r)
    return 4.0 * a_s * a_t * math.cos(z_A - z_B) * math.sin(t - s)


# ---------------------------------------------------------------------------
# 3. Massive Transition Current & All-Time Positive Energy Budget
# ---------------------------------------------------------------------------

def mass_shell_energy(m: float, p: tuple[float, float, float]) -> float:
    if m <= 0.0:
        raise ValueError("Require m > 0.")
    return math.sqrt(m * m + p[0] * p[0] + p[1] * p[1] + p[2] * p[2])


def massive_transition_current(
    m: float,
    p: tuple[float, float, float],
    q: tuple[float, float, float],
) -> tuple[float, float, float]:
    """Unique conserved in-span transition current J_m(p, q) = (p + q) / (E_m(p) + E_m(q))."""
    denom = mass_shell_energy(m, p) + mass_shell_energy(m, q)
    return ((p[0] + q[0]) / denom, (p[1] + q[1]) / denom, (p[2] + q[2]) / denom)


def massive_offset_limit_check(
    m: float,
    v: tuple[float, float, float],
    p: tuple[float, float, float],
    q: tuple[float, float, float],
) -> dict[str, float]:
    """Verify convergence of E_m(p+B)-E_m(B) -> p.v and J_m(p+B, q+B) -> v as beta = 1/m -> 0."""
    v2 = v[0] * v[0] + v[1] * v[1] + v[2] * v[2]
    if v2 > 1.0 + 1e-12 or m <= 0.0:
        raise ValueError("Require ||v|| <= 1 and m > 0.")
    beta = 1.0 / m
    h = math.sqrt(max(0.0, 1.0 - v2)) + beta
    scale = 1.0 / (beta * h)
    B = (v[0] * scale, v[1] * scale, v[2] * scale)
    pB = (p[0] + B[0], p[1] + B[1], p[2] + B[2])
    qB = (q[0] + B[0], q[1] + B[1], q[2] + B[2])
    j_p0 = massive_transition_current(m, pB, B)
    delta_E = p[0] * j_p0[0] + p[1] * j_p0[1] + p[2] * j_p0[2]
    p_dot_v = p[0] * v[0] + p[1] * v[1] + p[2] * v[2]
    j_pq = massive_transition_current(m, pB, qB)
    ward_lhs = (p[0] - q[0]) * j_pq[0] + (p[1] - q[1]) * j_pq[1] + (p[2] - q[2]) * j_pq[2]
    ward_rhs = mass_shell_energy(m, pB) - mass_shell_energy(m, qB)
    j_err = math.sqrt((j_pq[0] - v[0]) ** 2 + (j_pq[1] - v[1]) ** 2 + (j_pq[2] - v[2]) ** 2)
    j_norm = math.sqrt(j_pq[0] ** 2 + j_pq[1] ** 2 + j_pq[2] ** 2)
    return {
        "m": m,
        "beta": beta,
        "delta_E": delta_E,
        "p_dot_v": p_dot_v,
        "energy_error": abs(delta_E - p_dot_v),
        "current_error": j_err,
        "current_norm": j_norm,
        "ward_residual": abs(ward_lhs - ward_rhs),
    }


def energy_budget_bill(K: float, m: float, n: int, Q: float = 1.0 / 128.0, eps: float = 1.0) -> dict[str, float]:
    """Spectral lower form bound -(P_* + C) and all-time positive-observable upper budget (T=4*pi)."""
    if K < 0.0 or m <= 0.0 or n < 1 or eps <= 0.0:
        raise ValueError("Invalid parameters.")
    scalar_fee = m / 3.0
    hands_launch = (n - 1) / 2.0
    vertex_C = 4.0 * Q * Q / (math.pi * eps)
    pair_start = vertex_C / 4.0
    em_const = vertex_C + pair_start  # 5 * Q^2 / (pi * eps) = 5 / (16384 * pi)
    spectral_lower_bound = -(scalar_fee + vertex_C)
    total_upper_budget = K + scalar_fee + hands_launch + em_const
    return {
        "K": K,
        "m": m,
        "n": n,
        "scalar_fee_m_over_3": scalar_fee,
        "hands_launch_4_hands": hands_launch,
        "vertex_C": vertex_C,
        "pair_start_C_over_4": pair_start,
        "em_budget_5_over_16384_pi": em_const,
        "spectral_lower_bound": spectral_lower_bound,
        "total_upper_budget": total_upper_budget,
    }


# ---------------------------------------------------------------------------
# 4. Five-Turn Source Circuit, Relative-Coordinate Carrier & Bell Statistics
# ---------------------------------------------------------------------------

def _state_idx(f: int, x: int, y: int) -> int:
    return (f << 2) | (x << 1) | y


def verify_five_turn_bell_source() -> dict[str, Any]:
    """Explicit 8-state zero-total-momentum sector (f, x, y) five-turn preparation and XOR relay."""
    a = 1.0 / math.sqrt(2.0)

    def u_d_turn(d_of_x) -> list[list[complex]]:
        M = [[0j] * 8 for _ in range(8)]
        for x in (0, 1):
            D = a if d_of_x(x) == 0 else -a
            for y in (0, 1):
                i0, i1 = _state_idx(0, x, y), _state_idx(1, x, y)
                M[i0][i0] = D
                M[i0][i1] = -a
                M[i1][i0] = -a
                M[i1][i1] = -D
        return M

    def cnot_f_to_x() -> list[list[complex]]:
        M = [[0j] * 8 for _ in range(8)]
        for f in (0, 1):
            for x in (0, 1):
                for y in (0, 1):
                    M[_state_idx(f, x ^ f, y)][_state_idx(f, x, y)] = 1.0 + 0j
        return M

    def cnot_f_to_y() -> list[list[complex]]:
        M = [[0j] * 8 for _ in range(8)]
        for f in (0, 1):
            for x in (0, 1):
                for y in (0, 1):
                    M[_state_idx(f, x, y ^ f)][_state_idx(f, x, y)] = 1.0 + 0j
        return M

    # Five preparation turns: U_{d=0}, CNOT(f->x), CNOT(f->y), U_{d=1}, U_{d(x)=1-x}
    psi = [0j] * 8
    psi[_state_idx(0, 0, 0)] = 1.0 + 0j
    for U in (
        u_d_turn(lambda x: 0),
        cnot_f_to_x(),
        cnot_f_to_y(),
        u_d_turn(lambda x: 1),
        u_d_turn(lambda x: 1 - x),
    ):
        psi = _mat_vec(U, psi)

    target = [0j] * 8
    target[_state_idx(0, 0, 0)] = a
    target[_state_idx(0, 1, 1)] = a
    prep_err = math.sqrt(sum(abs(psi[i] - target[i]) ** 2 for i in range(8)))

    # Five-turn XOR relay: U_{d(x)=x}, U_{d=0}, CNOT(f->y), U_{d=0}, U_{d(x)=x}
    # For x=0: U_0 U_0 = I leaves f=0 unchanged.
    # For x=1: U_0 U_1 = [[0, -1], [1, 0]] maps |0> -> +|1>, CNOT flips y, and U_1 U_0 maps |1> -> +|0>.
    relay_seq = (
        u_d_turn(lambda x: x),
        u_d_turn(lambda x: 0),
        cnot_f_to_y(),
        u_d_turn(lambda x: 0),
        u_d_turn(lambda x: x),
    )
    relay_max_err = 0.0
    for x in (0, 1):
        for y in (0, 1):
            v = [0j] * 8
            v[_state_idx(0, x, y)] = 1.0 + 0j
            for U in relay_seq:
                v = _mat_vec(U, v)
            exp_v = [0j] * 8
            exp_v[_state_idx(0, x, x ^ y)] = 1.0 + 0j
            err = math.sqrt(sum(abs(v[i] - exp_v[i]) ** 2 for i in range(8)))
            relay_max_err = max(relay_max_err, err)

    return {
        "sector_dim": 8,
        "preparation_turns": 5,
        "preparation_l2_error": prep_err,
        "amp_000": psi[_state_idx(0, 0, 0)].real,
        "amp_011": psi[_state_idx(0, 1, 1)].real,
        "nonzero_momentum_weight": sum(abs(psi[_state_idx(1, x, y)]) ** 2 for x in (0, 1) for y in (0, 1)),
        "relay_turns": 5,
        "relay_max_l2_error": relay_max_err,
    }


def bell_chsh_ideal(t_bob: float, V: float) -> float:
    """Ideal CHSH score S(t, V) = 2 * (1 - t^2 + 2*t*V) / (1 + t^2)."""
    return 2.0 * (1.0 - t_bob * t_bob + 2.0 * t_bob * V) / (1.0 + t_bob * t_bob)


def bell_chsh_optimal(V: float) -> tuple[float, float]:
    """Optimal Bob ratio t* and maximum CHSH 2*sqrt(1 + V^2)."""
    t_opt = V / (1.0 + math.sqrt(1.0 + V * V))
    return t_opt, 2.0 * math.sqrt(1.0 + V * V)


def bell_chsh_noisy_all_trials(t_bob: float, V: float, eta: float, delta: float) -> dict[str, float]:
    """Exact all-trials noisy CHSH score (misses mapped to +1) and detection threshold (for S > 0)."""
    s_ideal = bell_chsh_ideal(t_bob, V)
    t_opt, s_opt = bell_chsh_optimal(V)
    s_obs = 2.0 * (1.0 - eta) ** 2 + (eta ** 2) * ((1.0 - 2.0 * delta) ** 2) * s_ideal
    denom = 2.0 + ((1.0 - 2.0 * delta) ** 2) * s_ideal
    eta_crit = 4.0 / denom if denom > 0.0 else float("inf")
    return {
        "t_bob": t_bob,
        "V": V,
        "eta": eta,
        "delta": delta,
        "S_ideal": s_ideal,
        "t_opt": t_opt,
        "S_optimal_ideal": s_opt,
        "S_observed": s_obs,
        "eta_critical": eta_crit,
        "violates_local_bound": s_obs > 2.0,
    }


def bell_joint_table(t_bob: float, V: float, eta: float, delta: float) -> list[dict[str, Any]]:
    """All 16 all-trials noisy joint probabilities P(s, x, t, y) summing to 1."""
    alice_axes = [(1.0, 0.0), (0.0, 1.0)]
    bob_axes = [
        ((1.0 - t_bob * t_bob) / (1.0 + t_bob * t_bob), 2.0 * t_bob / (1.0 + t_bob * t_bob)),
        ((1.0 - t_bob * t_bob) / (1.0 + t_bob * t_bob), -2.0 * t_bob / (1.0 + t_bob * t_bob)),
    ]
    rows: list[dict[str, Any]] = []
    for s_idx, (Za, Xa) in enumerate(alice_axes):
        for t_idx, (Zb, Xb) in enumerate(bob_axes):
            corr_ideal = Za * Zb + V * Xa * Xb
            p_raw = {
                (0, 0): 0.25 * (1.0 + corr_ideal),
                (1, 1): 0.25 * (1.0 + corr_ideal),
                (0, 1): 0.25 * (1.0 - corr_ideal),
                (1, 0): 0.25 * (1.0 - corr_ideal),
            }
            tr = {
                (0, 0): 1.0 - eta * delta,
                (0, 1): eta * delta,
                (1, 0): 1.0 - eta * (1.0 - delta),
                (1, 1): eta * (1.0 - delta),
            }
            for x_rep in (0, 1):
                for y_rep in (0, 1):
                    prob_cond = 0.0
                    for x_raw in (0, 1):
                        for y_raw in (0, 1):
                            prob_cond += p_raw[(x_raw, y_raw)] * tr[(x_raw, x_rep)] * tr[(y_raw, y_rep)]
                    rows.append({
                        "s": s_idx,
                        "t": t_idx,
                        "x": x_rep,
                        "y": y_rep,
                        "prob": 0.25 * prob_cond,
                    })
    return rows


def bell_voyage_boost_schedule(v: float, cells: int = 16, d: float = math.pi / 2.0) -> dict[str, Any]:
    """Lorentz-transformed station windows for Left (X=-16d) and Right (X=+16d) over lab t in [16d, 20d]."""
    if abs(v) >= 1.0:
        raise ValueError("Require |v| < 1.")
    gamma = 1.0 / math.sqrt(1.0 - v * v)
    x_L, x_R = -cells * d, cells * d
    t0, t1 = cells * d, (cells + 4) * d
    s_L0, s_L1 = gamma * (t0 - v * x_L), gamma * (t1 - v * x_L)
    s_R0, s_R1 = gamma * (t0 - v * x_R), gamma * (t1 - v * x_R)
    if s_R1 < s_L0:
        order = "right_before_left"
        gap_turns = (s_L0 - s_R1) / d
    elif s_L1 < s_R0:
        order = "left_before_right"
        gap_turns = (s_R0 - s_L1) / d
    else:
        order = "overlapping"
        gap_turns = 0.0
    max_spacelike_s2 = ((t1 - t0) ** 2 - (x_R - x_L) ** 2) / (d * d)
    return {
        "v": v,
        "gamma": gamma,
        "left_turns": [s_L0 / d, s_L1 / d],
        "right_turns": [s_R0 / d, s_R1 / d],
        "order": order,
        "strict_gap_turns": gap_turns,
        "max_interval_sq_in_d2": max_spacelike_s2,
    }


def carrier_dirichlet_prob(n: int, cell: int, t_over_d: float, direction: int = 1) -> float:
    """Exact relative-coordinate carrier probability P_n(cell, t) = (1/n^2) |sum_{k=0}^{n-1} z^k|^2."""
    if n < 1:
        raise ValueError("Require n >= 1.")
    z = cmath.exp(2j * math.pi * (cell - direction * t_over_d) / n)
    s = sum(z ** k for k in range(n))
    return (s.real * s.real + s.imag * s.imag) / (n * n)


def carrier_launch_and_marginal_check(n: int = 64, d: float = math.pi / 2.0, t_probe: float = 1.37) -> dict[str, float]:
    """Verify Householder launch on relative sector AND explicitly compute Tr_R |Omega(t)><Omega(t)|."""
    inv_sqrt_n = 1.0 / math.sqrt(n)
    denom = 1.0 + inv_sqrt_n
    w = [inv_sqrt_n] * n
    w[0] += 1.0
    dot_we0 = w[0]
    dot_wu = sum(wi * inv_sqrt_n for wi in w)
    u_e0 = [w[i] * dot_we0 / denom - (1.0 if i == 0 else 0.0) for i in range(n)]
    u_u = [w[i] * dot_wu / denom - inv_sqrt_n for i in range(n)]
    err_e0_to_u = math.sqrt(sum((u_e0[i] - inv_sqrt_n) ** 2 for i in range(n)))
    err_u_to_e0 = math.sqrt(sum((u_u[i] - (1.0 if i == 0 else 0.0)) ** 2 for i in range(n)))
    energies_pos = [2.0 * math.pi * (n + k) / (n * d) for k in range(n)]
    energies_neg = [2.0 * math.pi * (n - k) / (n * d) for k in range(n)]

    # Explicitly construct bipartite state |Omega(t)> = n^{-1/2} sum_k e^{-i E_k t} |k>_C |(-k mod n)>_R
    # as an n x n amplitude matrix Omega[c][r] and trace out R: rho_C[c][c'] = sum_r Omega[c][r] conj(Omega[c'][r]).
    omega_mat = [[0j] * n for _ in range(n)]
    for k in range(n):
        r_idx = (-k) % n
        omega_mat[k][r_idx] = inv_sqrt_n * cmath.exp(-1j * energies_pos[k] * t_probe)
    rho_c = [[0j] * n for _ in range(n)]
    for c1 in range(n):
        for c2 in range(n):
            rho_c[c1][c2] = sum(omega_mat[c1][r] * omega_mat[c2][r].conjugate() for r in range(n))
    max_rho_err = max(
        abs(rho_c[c1][c2] - ((1.0 / n) if c1 == c2 else 0.0))
        for c1 in range(n)
        for c2 in range(n)
    )
    # Transform rho_C into the Fourier-dual site basis |l> = n^{-1/2} sum_k e^{-2*pi*i*k*l/n} |k>
    site_probs = []
    for ell in range(n):
        bra = [inv_sqrt_n * cmath.exp(2j * math.pi * k * ell / n) for k in range(n)]
        # <ell| rho_C |ell>
        val = 0j
        for c1 in range(n):
            row_dot = sum(rho_c[c1][c2] * bra[c2].conjugate() for c2 in range(n))
            val += bra[c1] * row_dot
        site_probs.append(val.real)
    max_site_dev = max(abs(p - 1.0 / n) for p in site_probs)

    return {
        "n": n,
        "err_e0_to_u": err_e0_to_u,
        "err_u_to_e0": err_u_to_e0,
        "min_energy": min(min(energies_pos), min(energies_neg)),
        "max_energy": max(max(energies_pos), max(energies_neg)),
        "ceiling_4pi_over_d": 4.0 * math.pi / d,
        "partial_trace_max_err_from_I_over_n": max_rho_err,
        "carrier_only_site_prob_min": min(site_probs),
        "carrier_only_site_prob_max": max(site_probs),
        "carrier_only_site_prob_max_dev": max_site_dev,
    }


# ---------------------------------------------------------------------------
# 5. Optical Ring Discrepancy Floor, Single-Mode 64/81 & Chebyshev Polynomial
# ---------------------------------------------------------------------------

def chebyshev_T_int(n: int, x: int) -> int:
    """Exact arbitrary-precision integer Chebyshev polynomial T_n(x) via recurrence."""
    if n < 0:
        raise ValueError("Require n >= 0.")
    if n == 0:
        return 1
    if n == 1:
        return x
    t0, t1 = 1, x
    for _ in range(2, n + 1):
        t0, t1 = t1, 2 * x * t1 - t0
    return t1


def chebyshev_T(n: int, x: float) -> float:
    """Floating-point Chebyshev polynomial T_n(x) via recurrence (x >= 1)."""
    if n == 0:
        return 1.0
    if n == 1:
        return x
    t0, t1 = 1.0, x
    for _ in range(2, n + 1):
        t0, t1 = t1, 2.0 * x * t1 - t0
    return t1


def ring_discrepancy_floor(T: float, E: float, eta: float) -> dict[str, Any]:
    """Mode-count-independent optical-ring polynomial discrepancy floor (D/2)^2 with log10 storage."""
    if not (0.0 < T < 1.0) or E < 0.0 or not (0.0 < eta <= 1.0):
        raise ValueError("Invalid parameters.")
    a = math.tan(0.5 * T * math.pi)
    one_minus_rho = (eta * eta) / (4.0 * (1.0 + E))
    rho = 1.0 - one_minus_rho
    one_plus_rho = 2.0 - one_minus_rho
    # Compute theta = 2 * atan(a * (1 - rho) / (1 + rho)) directly without cancellation in 1 - rho
    theta = 2.0 * math.atan2(a * one_minus_rho, one_plus_rho)
    log_D = -math.pi * math.log(4.0 / eta) / theta
    log_prob = 2.0 * (log_D - math.log(2.0))
    log10_prob_floor = log_prob / math.log(10.0)
    log10_grid_radius = log10_prob_floor - math.log10(2.0 * (E + 1.0))
    suppressed = log_prob < -700.0
    prob_floor = 0.0 if suppressed else math.exp(log_prob)
    return {
        "T": T,
        "E": E,
        "eta": eta,
        "a": a,
        "rho": rho,
        "one_minus_rho": one_minus_rho,
        "theta": theta,
        "log_D": log_D,
        "log10_prob_floor": log10_prob_floor,
        "log10_preset_grid_radius": log10_grid_radius,
        "prob_floor_D_over_2_sq": prob_floor,
        "suppressed_below_exp_minus_700": suppressed,
    }


def ring_passband_floor(T: float, E: float) -> float:
    """Unit-calibration (|P(1)|=1) reversal-arc floor F = exp(-pi*(E-1)/tan(T*pi/2))."""
    if not (0.0 < T < 1.0) or E < 1.0:
        raise ValueError("Require 0 < T < 1 and E >= 1.")
    return math.exp(-math.pi * (E - 1.0) / math.tan(0.5 * T * math.pi))


def ring_unit_calibrated_polynomial_check(
    x_amps: tuple[complex, ...],
    phi: float = 0.0,
    T: float = 0.25,
) -> dict[str, float]:
    """Verify Theorem 9(b) directly: |P(1)|=1 forces Q(z) = e^{-i*phi} z^{-1} P(z) = sum |X_j|^2 z^j.

    Checks Q(1) = 1, Q'(1) = E_em - 1, |Q(z)| = |P(z)| on |z|=1, and sup_{|u|<=T*pi} |P(-e^{-iu})| >= F(T, E_em)
    for arbitrary (even, odd, or mixed-parity) mode supports.
    """
    norm_sq = sum(abs(c) ** 2 for c in x_amps)
    if abs(norm_sq - 1.0) > 1e-11:
        raise ValueError("x_amps must be unit-normalized.")
    # Unit calibration P(1) = e^{i*phi} forces conj(Y_j) X_j = e^{i*phi} (-1)^{j+1} |X_j|^2
    phase_fac = cmath.exp(1j * phi)
    y_amps = [
        (phase_fac.conjugate() * ((-1) ** (j + 1)) * x) if abs(x) > 0.0 else 0j
        for j, x in enumerate(x_amps)
    ]
    e_em = sum((j + 1) * (abs(x) ** 2) for j, x in enumerate(x_amps))

    def P_eval(z: complex) -> complex:
        return sum(y_amps[j].conjugate() * x_amps[j] * ((-z) ** (j + 1)) for j in range(len(x_amps)))

    def Q_eval(z: complex) -> complex:
        return sum((abs(x_amps[j]) ** 2) * (z ** j) for j in range(len(x_amps)))

    p_at_1 = P_eval(1.0 + 0j)
    q_at_1 = Q_eval(1.0 + 0j)
    q_prime_1 = sum(j * (abs(x_amps[j]) ** 2) for j in range(len(x_amps)))
    # Check identity e^{-i*phi} z^{-1} P(z) == Q(z) across unit circle and interior
    max_id_err = 0.0
    max_arc_gain = 0.0
    for idx in range(201):
        u = -T * math.pi + (2.0 * T * math.pi) * idx / 200.0
        z = -cmath.exp(-1j * u)
        pz = P_eval(z)
        qz = Q_eval(z)
        max_id_err = max(max_id_err, abs(phase_fac.conjugate() * pz / z - qz))
        max_arc_gain = max(max_arc_gain, abs(pz))
    f_bound = ring_passband_floor(T, max(1.0, e_em))
    return {
        "E_em": e_em,
        "abs_P1": abs(p_at_1),
        "Q_at_1_err": abs(q_at_1 - 1.0),
        "Q_prime_1_err": abs(q_prime_1 - (e_em - 1.0)),
        "max_Q_identity_err": max_id_err,
        "max_reversal_arc_gain": max_arc_gain,
        "passband_floor_F": f_bound,
        "obeys_floor": max_arc_gain >= f_bound - 1e-12,
    }


def ring_single_mode_64_81(survival: float = 0.80, hit: float = 0.90, dark: float = 0.01) -> dict[str, Any]:
    """Full 3-state (|h_L>, |m>, |h_R>) single-mode optical-ring sequential unitaries + Kraus dephasing."""
    s = math.pi / 3.0
    g0 = math.sqrt(2.0)
    # Basis order: 0 = |h_L>, 1 = |m> (omega=1), 2 = |h_R>
    H_send = [
        [0j, g0 + 0j, 0j],
        [g0 + 0j, 1.0 + 0j, 0j],
        [0j, 0j, 0j],
    ]
    H_recv = [
        [0j, 0j, 0j],
        [0j, 1.0 + 0j, g0 + 0j],
        [0j, g0 + 0j, 0j],
    ]
    U_send = _expm_hermitian_step(H_send, s)
    U_recv = _expm_hermitian_step(H_recv, s)
    init = [1.0 + 0j, 0j, 0j]  # |h_L>

    # Intermediate state after sender pulse
    psi_after_send = _mat_vec(U_send, init)
    p_remain = abs(psi_after_send[0]) ** 2
    p_sent = abs(psi_after_send[1]) ** 2

    # -S ordering (sender then receiver at zero lag)
    psi_minus = _mat_vec(U_recv, psi_after_send)
    p_click_minus = abs(psi_minus[2]) ** 2

    # +S ordering (receiver then sender at zero lag)
    psi_plus = _mat_vec(U_send, _mat_vec(U_recv, init))
    p_click_plus = abs(psi_plus[2]) ** 2

    # Explicit intermediate energy-basis Kraus dephasing: K_0 = diag(1, 0, 1), K_1 = diag(0, 1, 0)
    def dephased_click(first_U, second_U) -> float:
        mid = _mat_vec(first_U, init)
        b0 = [mid[0], 0j, mid[2]]
        b1 = [0j, mid[1], 0j]
        out0 = _mat_vec(second_U, b0)
        out1 = _mat_vec(second_U, b1)
        return abs(out0[2]) ** 2 + abs(out1[2]) ** 2

    p_click_minus_dephased = dephased_click(U_send, U_recv)
    p_click_plus_dephased = dephased_click(U_recv, U_send)
    noisy_gap = (hit - dark) * survival * (p_click_minus - p_click_plus)

    return {
        "s_duration": s,
        "coupling_g0": g0,
        "eigenvalues": [2.0, -1.0],
        "p_remain": p_remain,
        "p_sent_and_free_energy": p_sent,
        "transferred_amp_magnitude": abs(psi_after_send[1]),
        "p_click_minus_chart": p_click_minus,
        "p_click_plus_chart": p_click_plus,
        "p_click_minus_dephased": p_click_minus_dephased,
        "p_click_plus_dephased": p_click_plus_dephased,
        "dephasing_invariance_err": abs(p_click_minus_dephased - p_click_minus) + abs(p_click_plus_dephased - p_click_plus),
        "noisy_gap": noisy_gap,
        "exceeds_half": noisy_gap > 0.5,
    }


def ring_chebyshev_quotients(n: int = 30, S: float = 1.0 / 3.0, G: float = 4000.0, C: float = 30.0) -> dict[str, Any]:
    """Chebyshev ripple R_n = 1/T_n(csc(S*pi/2)) and conditional device-bound quotients.

    Uses exact integer recurrence when csc(S*pi/2) is an integer (such as S = 1/3 -> x = 2).
    """
    x_raw = 1.0 / math.sin(0.5 * S * math.pi)
    x_round = round(x_raw)
    if abs(x_raw - x_round) < 1e-12:
        x_exact = float(x_round)
        tn_int = chebyshev_T_int(n, int(x_round))
        tn = float(tn_int)
    else:
        x_exact = x_raw
        tn_int = None
        tn = chebyshev_T(n, x_raw)
    ripple = 1.0 / tn
    exact_quotient = 4.0 * ((G * C) ** 2) * ripple
    elem_tn_lower = float(2 * (3 ** (n - 1))) if x_round == 2 and abs(x_raw - 2.0) < 1e-12 else tn
    elem_quotient = 4.0 * ((G * C) ** 2) / elem_tn_lower
    single_pair_quotient = 4.0 * ((0.5 * math.pi) ** 2) * ripple
    return {
        "n_degree": n,
        "mode_count": n + 1,
        "S": S,
        "G": G,
        "C": C,
        "csc_arg": x_exact,
        "T_n_int": tn_int,
        "T_n": tn,
        "ripple": ripple,
        "exact_meeting_quotient": exact_quotient,
        "elementary_quotient": elem_quotient,
        "single_pair_quotient": single_pair_quotient,
        "below_1_over_2000": elem_quotient < 1.0 / 2000.0,
    }


# ---------------------------------------------------------------------------
# 6. Analyticity Obstructions, Early-Information Hiding & Exponential Tails
# ---------------------------------------------------------------------------

def horizon_single_input_floor(W: float, eta: float, c: float, t: float, d: float) -> dict[str, Any]:
    """Dimension-independent early-count lower bound B^2 with logarithmic storage."""
    if W < 0.0 or eta <= 0.0 or d <= 0.0:
        raise ValueError("Require W >= 0, eta > 0, d > 0.")
    y = ((0.5 * eta) ** 2) / (1.0 + W)
    m = y / ((1.0 + y) ** 2 + (c - t) ** 2)
    a = min(1.0, 0.5 * m * d * d)
    log_B = -4.0 / (eta * m * a)
    log10_B_sq = (2.0 * log_B) / math.log(10.0)
    suppressed = (2.0 * log_B) < -700.0
    b_sq = 0.0 if suppressed else math.exp(2.0 * log_B)
    return {
        "W": W,
        "eta": eta,
        "c": c,
        "t": t,
        "d": d,
        "y": y,
        "m": m,
        "a": a,
        "log_B": log_B,
        "log10_B_sq": log10_B_sq,
        "B_sq": b_sq,
        "suppressed_below_exp_minus_700": suppressed,
    }


def smooth_bump_early_hiding(
    R: float = 0.5,
    t_arrive: float = 2.0,
    early_end: float = 1.0,
    freq_cutoffs: tuple[int, ...] = (6, 12, 24, 48),
) -> dict[str, Any]:
    """C_c^infinity exponential bump f(x) proportional to exp(-1/(1 - (x/R)^2)) supported on [-R, R].

    Computes spectral truncations (m = 6, 12, 24, 48) with BOTH sampled early-interval maxima
    on 20,001 points AND continuous-time Lipschitz interpolation upper bounds M_m * h/2 (float64)
    for each discrete m-mode spectrum.
    """
    nx = 400
    dx = (2.0 * R) / nx
    xs = [-R + (i + 0.5) * dx for i in range(nx)]
    raw_f = [math.exp(-1.0 / (1.0 - (x / R) ** 2)) for x in xs]
    norm = math.sqrt(sum(v * v for v in raw_f) * dx)
    f_vals = [v / norm for v in raw_f]

    dk = 0.05 / R
    k_max_idx = 200
    ks = [(j + 0.5) * dk for j in range(k_max_idx)]
    weights: list[float] = []
    energies: list[float] = []
    for k in ks:
        f_hat = sum(fv * math.cos(2.0 * math.pi * k * x) for fv, x in zip(f_vals, xs)) * dx
        weights.append(2.0 * f_hat * f_hat * dk)
        energies.append(2.0 * math.pi * k)
    w_tot = sum(weights)
    weights = [w / w_tot for w in weights]

    M_mean = sum(w * E for w, E in zip(weights, energies))
    M2_mean = sum(w * E * E for w, E in zip(weights, energies))

    def C_eval(u: float, n_modes: int) -> complex:
        sub_w = weights[:n_modes]
        sub_E = energies[:n_modes]
        sw = sum(sub_w)
        return sum((w / sw) * cmath.exp(1j * E * u) for w, E in zip(sub_w, sub_E))

    n_grid = 20000
    step_s = early_end / n_grid
    sample_s = [step_s * i for i in range(n_grid + 1)]
    sample_s_full = [early_end * i / 400.0 for i in range(401)]
    full_early_re_max = max(abs(C_eval(t_arrive - s, k_max_idx).real) for s in sample_s_full)
    full_early_im_max = max(abs(C_eval(t_arrive - s, k_max_idx).imag) for s in sample_s_full)
    c_mid = C_eval(t_arrive - 0.5 * early_end, k_max_idx)
    p_early_mid = 0.25 * (1.0 + abs(c_mid) ** 2)

    truncations: list[dict[str, float]] = []
    alpha = 0.5
    for m_cut in freq_cutoffs:
        sub_w = weights[:m_cut]
        sub_E = energies[:m_cut]
        sw = sum(sub_w)
        norm_w = [w / sw for w in sub_w]
        mean_E_cut = sum(w * E for w, E in zip(norm_w, sub_E))
        mean_E2_cut = sum(w * E * E for w, E in zip(norm_w, sub_E))
        sampled_max_diff = max(abs(C_eval(t_arrive - s, m_cut).real) for s in sample_s)
        # Float64 continuous-time Lipschitz upper bound on [0, early_end] for the discrete m-mode spectrum:
        # Any point in [0, early_end] is within step_s / 2 of a grid node, and |d/ds Re C(t-s)| <= mean_E_cut.
        lipschitz_upper_bound = sampled_max_diff + 0.5 * step_s * mean_E_cut
        exp_tail_sq = 0.5 * 1.0 + 0.5 * sum(w * math.exp(2.0 * alpha * E) for w, E in zip(norm_w, sub_E))
        truncations.append({
            "n_modes": m_cut,
            "max_energy": sub_E[-1],
            "mean_energy_state": 0.5 * mean_E_cut,
            "second_moment_state": 0.5 * mean_E2_cut,
            "sampled_max_early_diff": sampled_max_diff,
            "lipschitz_upper_bound_f64": lipschitz_upper_bound,
            "exp_tail_norm_alpha_0_5": math.sqrt(exp_tail_sq),
        })

    noisy_worst_contrast = (0.90 - 0.01) * (1.0 - 2.0 * 0.01) * (1.0 - 0.1)

    return {
        "R": R,
        "t_arrive": t_arrive,
        "early_end": early_end,
        "grid_points": n_grid + 1,
        "pulse_mean_energy_M_200mode": M_mean,
        "state_mean_energy_M_over_2_200mode": 0.5 * M_mean,
        "pulse_second_moment_200mode": M2_mean,
        "full_early_re_max": full_early_re_max,
        "full_early_im_max": full_early_im_max,
        "p_early_mid": p_early_mid,
        "noisy_window_lower_bound": noisy_worst_contrast,
        "truncations": truncations,
    }


def bandwidth_finite_difference_bound(eta: float = 0.5, R_tail: float = 2.0) -> dict[str, Any]:
    """Exact finite-difference propagation bound |f(t)| <= 9^n * d + (25/32)^n * C."""
    if eta <= 0.0 or R_tail <= 0.0:
        raise ValueError("Require eta > 0 and R_tail > 0.")
    C = 2.0 * R_tail * R_tail
    n = 1
    while ((25.0 / 32.0) ** n) * C >= 0.5 * eta:
        n += 1
    d_threshold = eta / (2.0 * (9.0 ** n))
    remainder = ((25.0 / 32.0) ** n) * C
    return {
        "eta": eta,
        "R_tail": R_tail,
        "C": C,
        "n_steps": n,
        "tail_remainder": remainder,
        "early_threshold_d": d_threshold,
        "grid_points_per_step": n,
        "reconstructed_upper_bound": (9.0 ** n) * d_threshold + remainder,
    }
