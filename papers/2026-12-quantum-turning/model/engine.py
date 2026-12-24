"""Exact reference model for:
Unitary Phase Turning, Spin-1/2, and the Born Rule on Reversible Complex Pairs:
Exact Constructions, Obstructions, and Additional Premises.

All computations are deterministic and self-contained. Exact rational values use
fractions.Fraction; transcendental bounds, Q_exp, the eighth derivative at zero,
the Bessel Fourier check, the Laplace integral check, and the Hankel determinant
use 50-digit mpmath arithmetic; matrix identities, spectra, and randomized checks
use IEEE-754 double precision (NumPy).

Epistemic provenance tags:
  [Proved]        Analytical theorem proved directly in the paper.
  [Calculated]    Concrete numerical, rational, or matrix evaluation.
  [Model input]   Explicit parameter or definition choice.
  [Derived bound] Derived mathematical or literature bound.
  [Assumed]       Explicit physical or operational premise.
"""

from __future__ import annotations

from fractions import Fraction
import itertools
import math
from typing import Any

import mpmath as mp
import numpy as np


MP_DPS = 50
mp.mp.dps = MP_DPS
RNG_SEED = 20261223

SIGMA_I = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=np.complex128)
SIGMA_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SIGMA_Y = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SIGMA_Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)


# ===========================================================================
# 1. Reversible Two-Sided Complex Exchanges & Reciprocal Cost J
# ===========================================================================

def J_cost(x: float | Fraction) -> float | Fraction:
    """Canonical reciprocal comparison cost J(x) = (x + 1/x)/2 - 1 for x > 0."""
    if isinstance(x, Fraction):
        if x <= 0:
            raise ValueError("x must be positive")
        return (x + Fraction(1, 1) / x) / 2 - 1
    if x <= 0:
        raise ValueError("x must be positive")
    return float(0.5 * (x + 1.0 / x) - 1.0)


def J_cost_complex(z: complex) -> complex:
    """Analytic extension J(z) = (z + z^(-1))/2 - 1 for nonzero complex z."""
    if z == 0:
        raise ValueError("z must be nonzero")
    return 0.5 * (z + 1.0 / z) - 1.0


def signed_response(x: float | Fraction) -> float | Fraction:
    """Odd signed response companion D(x) = (x - 1/x)/2 for x > 0."""
    if isinstance(x, Fraction):
        if x <= 0:
            raise ValueError("x must be positive")
        return (x - Fraction(1, 1) / x) / 2
    if x <= 0:
        raise ValueError("x must be positive")
    return float(0.5 * (x - 1.0 / x))


def phase_cost(theta: float) -> float:
    """Periodic phase cost 1 - cos(theta) = Re(1 - exp(i * theta))."""
    return float(1.0 - math.cos(theta))


def exchange_price(M: np.ndarray) -> float:
    """Average squared-norm gain less one: P(M) = (1/d) tr(M^dagger M) - 1."""
    d = M.shape[0]
    if M.shape != (d, d):
        raise ValueError("M must be a square matrix")
    sq_norm = float(np.real(np.trace(M.conj().T @ M)))
    return float(sq_norm / d - 1.0)


def price_sum_of_squares(M: np.ndarray) -> float:
    """Sum-of-squares formula for a 2x2 matrix with |det M| = 1."""
    det = complex(np.linalg.det(M))
    t1 = M[0, 0] - det * np.conj(M[1, 1])
    t2 = M[0, 1] + det * np.conj(M[1, 0])
    return float(0.5 * (abs(t1) ** 2 + abs(t2) ** 2))


def pauli_average_composition(A: np.ndarray, B: np.ndarray) -> tuple[float, float]:
    """Return (LHS, RHS) of the average over I, sigma_x, sigma_y, sigma_z."""
    terms = [
        exchange_price(A @ B),
        exchange_price(A @ SIGMA_X @ B),
        exchange_price(A @ SIGMA_Y @ B),
        exchange_price(A @ SIGMA_Z @ B),
    ]
    lhs = float(sum(terms) / 4.0 + 1.0)
    rhs = float((exchange_price(A) + 1.0) * (exchange_price(B) + 1.0))
    return lhs, rhs


def zero_price_nonunitary_control() -> dict[str, Any]:
    """Negative control diag(sqrt(3/2), sqrt(1/2)): price = 0, |det| = sqrt(3)/2 != 1, non-unitary."""
    M = np.array([[math.sqrt(1.5), 0.0], [0.0, math.sqrt(0.5)]], dtype=np.complex128)
    p_fwd = exchange_price(M)
    p_inv = exchange_price(np.linalg.inv(M))
    abs_det = float(abs(np.linalg.det(M)))
    unitary_err = float(np.max(np.abs(M.conj().T @ M - SIGMA_I)))
    return {
        "provenance": "[Calculated]",
        "price": p_fwd,
        "inv_price": p_inv,
        "abs_det": abs_det,
        "expected_abs_det": float(math.sqrt(3.0) / 2.0),
        "unitary_err": unitary_err,
        "is_unitary": bool(unitary_err < 1e-12),
        "is_reversible": bool(abs(p_fwd - p_inv) < 1e-12),
    }


def bounded_nonunitary_counterexample() -> dict[str, Any]:
    """Explicit bounded price-reversible non-unitary counterexamples (discrete and continuous)."""
    M = np.array([[0.0, -4.0], [0.25, 0.0]], dtype=np.complex128)
    M2 = M @ M
    M4 = M2 @ M2
    price_M_frac = J_cost(Fraction(16, 1))

    S = np.array([[2.0, 0.0], [0.0, 0.5]], dtype=np.complex128)
    S_inv = np.array([[0.5, 0.0], [0.0, 2.0]], dtype=np.complex128)

    def G(t: float) -> np.ndarray:
        return S @ rot_2d(t) @ S_inv

    s_val, t_val = 0.7, 1.1
    group_err = float(np.max(np.abs(G(s_val) @ G(t_val) - G(s_val + t_val))))
    price_formula_err = float(max(
        abs(exchange_price(G(t)) - float(price_M_frac) * (math.sin(t) ** 2))
        for t in [0.0, 0.4, math.pi / 4.0, math.pi / 2.0, 2.3]
    ))
    max_norm_ratio = 0.0
    min_norm_ratio = float("inf")
    for t in np.linspace(0.0, 2.0 * math.pi, 73):
        svals = np.linalg.svd(G(float(t)), compute_uv=False)
        max_norm_ratio = max(max_norm_ratio, float(svals[0]))
        min_norm_ratio = min(min_norm_ratio, float(svals[-1]))

    m4_err = float(np.max(np.abs(M4 - SIGMA_I)))
    return {
        "provenance": "[Calculated]",
        "M_det_re": float(np.real(np.linalg.det(M))),
        "M_sq_neg_I_err": float(np.max(np.abs(M2 + SIGMA_I))),
        "M_pow4_I_err": m4_err,
        "M4_eq_I": bool(m4_err < 1e-12),
        "M_price_frac": str(price_M_frac),
        "M_price_float": float(price_M_frac),
        "M_price_matrix": exchange_price(M),
        "M_inv_price_matrix": exchange_price(np.linalg.inv(M)),
        "continuous_group_err": group_err,
        "continuous_price_formula_err": price_formula_err,
        "continuous_max_singular_val": float(max_norm_ratio),
        "continuous_min_singular_val": float(min_norm_ratio),
    }


# ===========================================================================
# 2. Damped Weights Obstruction vs. Reciprocal Positive-Semidefinite Kernel
# ===========================================================================

def exp_neg_J_kernel_mp(x: mp.mpf, y: mp.mpf) -> mp.mpf:
    """Exponential reciprocal-cost kernel K_exp(x, y) = exp(-J(x / y))."""
    ratio = x / y
    j_val = (ratio + mp.mpf(1) / ratio) / 2 - 1
    return mp.exp(-j_val)


def reciprocal_J_kernel_frac(x: Fraction, y: Fraction) -> Fraction:
    """Reciprocal kernel K_J(x, y) = 1 / (1 + J(x / y)) = 2xy / (x^2 + y^2)."""
    return (2 * x * y) / (x * x + y * y)


def reciprocal_J_kernel_mp(x: mp.mpf, y: mp.mpf) -> mp.mpf:
    """Arbitrary-precision reciprocal kernel 2xy / (x^2 + y^2)."""
    return (2 * x * y) / (x * x + y * y)


def five_point_counterexample(r: Fraction = Fraction(7, 4)) -> dict[str, Any]:
    """Evaluate the 5-point geometric ladder x_k = r^k with c = (1, -4, 6, -4, 1)."""
    mp.mp.dps = MP_DPS
    c = [1, -4, 6, -4, 1]
    xs_frac = [r ** k for k in range(5)]
    js_frac = [J_cost(r ** m) for m in range(5)]
    kj_frac = [reciprocal_J_kernel_frac(r ** m, Fraction(1, 1)) for m in range(5)]

    toeplitz_coeffs = [70, -112, 56, -16, 2]
    Q_J_frac = sum(coeff * val for coeff, val in zip(toeplitz_coeffs, kj_frac))

    xs_mp = [mp.mpf(x.numerator) / mp.mpf(x.denominator) for x in xs_frac]
    js_mp = [mp.mpf(j.numerator) / mp.mpf(j.denominator) for j in js_frac]
    k_exp_mp = [mp.exp(-j) for j in js_mp]
    Q_exp_mp = sum(mp.mpf(coeff) * val for coeff, val in zip(toeplitz_coeffs, k_exp_mp))

    G_exp = np.zeros((5, 5), dtype=np.float64)
    G_J = np.zeros((5, 5), dtype=np.float64)
    for i in range(5):
        for j in range(5):
            G_exp[i, j] = float(exp_neg_J_kernel_mp(xs_mp[i], xs_mp[j]))
            G_J[i, j] = float(reciprocal_J_kernel_mp(xs_mp[i], xs_mp[j]))

    c_vec = np.array(c, dtype=np.float64)
    Q_exp_mat = float(c_vec @ G_exp @ c_vec)
    Q_J_mat = float(c_vec @ G_J @ c_vec)

    eigs_exp = np.linalg.eigvalsh(G_exp)
    eigs_J = np.linalg.eigvalsh(G_J)

    def cubic_base(x: Fraction) -> Fraction:
        q = x / 4
        return 1 - q + (q * q) / 2 - (q * q * q) / 6

    def lb_quarter4(x: Fraction) -> Fraction:
        base = cubic_base(x)
        if base < 0:
            raise ValueError("Quartering base became negative")
        return base ** 4

    def ub_poly4(x: Fraction) -> Fraction:
        denom = 1 + x + (x ** 2) / 2 + (x ** 3) / 6 + (x ** 4) / 24
        return Fraction(1, 1) / denom

    cb1 = cubic_base(js_frac[1])
    cb3 = cubic_base(js_frac[3])
    b1_lb = lb_quarter4(js_frac[1])
    b2_ub = ub_poly4(js_frac[2])
    b3_lb = lb_quarter4(js_frac[3])
    b4_ub = ub_poly4(js_frac[4])
    Q_exp_rational_ub = 70 - 112 * b1_lb + 56 * b2_ub - 16 * b3_lb + 2 * b4_ub

    def frac_to_trunc8(val: Fraction) -> str:
        scaled = (val.numerator * (10 ** 8)) // val.denominator
        whole, frac_part = divmod(scaled, 10 ** 8)
        return f"{whole}.{frac_part:08d}"

    dec_bounds = None
    if r == Fraction(7, 4):
        d1 = Fraction(85153, 100000)
        d2 = Fraction(4997, 10000)
        d3 = Fraction(1682, 10000)
        d4 = Fraction(35, 1000)
        assert b1_lb >= d1, "Decimal lower bound d1 failed"
        assert b2_ub <= d2, "Decimal upper bound d2 failed"
        assert b3_lb >= d3, "Decimal lower bound d3 failed"
        assert b4_ub <= d4, "Decimal upper bound d4 failed"
        Q_dec_ub = 70 - 112 * d1 + 56 * d2 - 16 * d3 + 2 * d4
        dec_bounds = {
            "cubic_base_u1_trunc8": frac_to_trunc8(cb1),
            "cubic_base_u3_trunc8": frac_to_trunc8(cb3),
            "cubic_base_u1_float": float(cb1),
            "cubic_base_u3_float": float(cb3),
            "b1_lb_trunc8": frac_to_trunc8(b1_lb),
            "b2_ub_trunc8": frac_to_trunc8(b2_ub),
            "b3_lb_trunc8": frac_to_trunc8(b3_lb),
            "b4_ub_trunc8": frac_to_trunc8(b4_ub),
            "k1_lb": str(d1),
            "k2_ub": str(d2),
            "k3_lb": str(d3),
            "k4_ub": str(d4),
            "Q_exp_decimal_ub_frac": str(Q_dec_ub),
            "Q_exp_decimal_ub_float": float(Q_dec_ub),
        }

    def laplace_integrand(s: mp.mpf) -> mp.mpf:
        total = mp.mpf(0)
        for ci, xi in zip(c, xs_mp):
            total += mp.mpf(ci) * xi * mp.exp(-(xi * xi) * s)
        return 2 * total * total

    Q_J_laplace = mp.quad(laplace_integrand, [0, 0.01, 0.1, 1.0, 10.0, mp.inf])

    # Even moments m_{2k} = (-1)^k f^(2k)(0) for f(h) = exp(1 - cosh(h))
    taylor_coeffs = mp.taylor(lambda h: mp.exp(1 - mp.cosh(h)), 0, 8)
    m2 = float(-taylor_coeffs[2] * mp.factorial(2))
    m4 = float(taylor_coeffs[4] * mp.factorial(4))
    m6 = float(-taylor_coeffs[6] * mp.factorial(6))
    d8_at_zero = float(taylor_coeffs[8] * mp.factorial(8))

    # Bessel Fourier transform 2 * K_{i*xi}(1) changes sign between xi=0 and xi=4.
    bessel_xi0 = float(mp.re(2 * mp.besselk(0, 1)))
    bessel_xi4 = float(mp.re(2 * mp.besselk(4j, 1)))

    # Independent 50-digit symmetric eigenvalue verification via mpmath.eigsy
    G_exp_mp = mp.matrix(5, 5)
    G_J_mp = mp.matrix(5, 5)
    for i in range(5):
        for j in range(5):
            G_exp_mp[i, j] = exp_neg_J_kernel_mp(xs_mp[i], xs_mp[j])
            G_J_mp[i, j] = reciprocal_J_kernel_mp(xs_mp[i], xs_mp[j])
    eigs_exp_mp, _ = mp.eigsy(G_exp_mp)
    eigs_J_mp, _ = mp.eigsy(G_J_mp)
    min_eig_exp_mp = float(eigs_exp_mp[0])
    min_eig_J_mp = float(eigs_J_mp[0])

    # Multi-t checks (t = 0.5, 1.0, 2.0): moments m_2=t, m_4=3t^2-t, m_6=15t^3-15t^2+t,
    # and 9-point r=7/4 Gram matrix minimum eigenvalue showing K_{exp,t} fails PSD even for t > 3/2.
    multi_t_checks = []
    for t_val in (0.5, 1.0, 2.0):
        tc_t = mp.taylor(lambda h, tv=mp.mpf(t_val): mp.exp(-tv * (mp.cosh(h) - 1)), 0, 6)
        m2_t = float(-tc_t[2] * mp.factorial(2))
        m4_t = float(tc_t[4] * mp.factorial(4))
        m6_t = float(-tc_t[6] * mp.factorial(6))
        G_t = np.zeros((9, 9), dtype=np.float64)
        for i in range(9):
            for j in range(9):
                rat_f = float(r) ** (i - j)
                jv_f = 0.5 * (rat_f + 1.0 / rat_f) - 1.0
                G_t[i, j] = math.exp(-t_val * jv_f)
        lam_t = float(np.linalg.eigvalsh(G_t)[0])
        multi_t_checks.append({
            "t": float(t_val),
            "m2": m2_t,
            "m4": m4_t,
            "m6": m6_t,
            "m4sq_minus_m2m6": float(m4_t * m4_t - m2_t * m6_t),
            "formula_m4sq_minus_m2m6": float(3.0 * (t_val ** 3) * (3.0 - 2.0 * t_val)),
            "gram_n9_r7_4_min_eig": lam_t,
            "is_gram_psd": bool(lam_t >= -1e-12),
        })

    def q_exp_at_r(rv: float) -> float:
        ks = [mp.exp(-(mp.mpf(rv) ** m + mp.mpf(rv) ** (-m) - 2) / 2) for m in range(5)]
        return float(sum(mp.mpf(coeff) * val for coeff, val in zip(toeplitz_coeffs, ks)))

    q_exp_r19 = q_exp_at_r(1.9)
    q_exp_r20 = q_exp_at_r(2.0)

    hankel_det_b1 = float(mp.sech(2) - mp.sech(1) ** 2)

    min_eig_exp = float(eigs_exp[0])
    min_eig_J = float(eigs_J[0])

    return {
        "r": str(r),
        "r_float": float(r),
        "points_frac": [str(x) for x in xs_frac],
        "weights": c,
        "J_frac": [str(j) for j in js_frac],
        "J_float": [float(j) for j in js_frac],
        "k_exp_float": [float(v) for v in k_exp_mp],
        "k_J_frac": [str(v) for v in kj_frac],
        "k_J_float": [float(v) for v in kj_frac],
        "toeplitz_coeffs": toeplitz_coeffs,
        "Q_exp_exact": float(Q_exp_mp),
        "Q_exp_exact_str": mp.nstr(Q_exp_mp, 16),
        "Q_exp_matrix": Q_exp_mat,
        "Q_exp_taylor_ub_float": float(Q_exp_rational_ub),
        "decimal_enclosure": dec_bounds,
        "Q_J_frac": str(Q_J_frac),
        "Q_J_exact": float(Q_J_frac),
        "Q_J_matrix": Q_J_mat,
        "Q_J_laplace": float(Q_J_laplace),
        "Q_J_laplace_err": float(abs(Q_J_laplace - mp.mpf(Q_J_frac.numerator) / mp.mpf(Q_J_frac.denominator))),
        "G_exp_eigs": [float(e) for e in eigs_exp],
        "G_J_eigs": [float(e) for e in eigs_J],
        "G_exp_min_eig": min_eig_exp,
        "G_J_min_eig": min_eig_J,
        "G_exp_min_eig_mp": min_eig_exp_mp,
        "G_J_min_eig_mp": min_eig_J_mp,
        "G_exp_eig_mp_np_err": float(abs(min_eig_exp - min_eig_exp_mp)),
        "G_J_eig_mp_np_err": float(abs(min_eig_J - min_eig_J_mp)),
        "G_exp_is_psd": bool(min_eig_exp >= -1e-12),
        "G_J_is_psd": bool(min_eig_J >= -1e-12),
        "moments_m2_m4_m6": [m2, m4, m6],
        "moment_cs_gap_m4sq_minus_m2m6": float(m4 * m4 - m2 * m6),
        "multi_t_checks": multi_t_checks,
        "d8_exp_neg_J_at_zero": d8_at_zero,
        "bessel_2K_xi0": bessel_xi0,
        "bessel_2K_xi4": bessel_xi4,
        "Q_exp_at_r1p9": q_exp_r19,
        "Q_exp_at_r2p0": q_exp_r20,
        "K_J_hankel_det_b1": hankel_det_b1,
        "K_J_hankel_is_psd": bool(hankel_det_b1 >= -1e-12),
    }


def kernel_spacing_sweep(r_values: list[float]) -> list[dict[str, float]]:
    """Sweep geometric ratio r and compute Q_exp(r), Q_J(r), and min eigenvalues."""
    c = np.array([1.0, -4.0, 6.0, -4.0, 1.0], dtype=np.float64)
    rows = []
    for r in r_values:
        xs = np.array([r ** k for k in range(5)], dtype=np.float64)
        G_exp = np.zeros((5, 5), dtype=np.float64)
        G_J = np.zeros((5, 5), dtype=np.float64)
        for i in range(5):
            for j in range(5):
                ratio = xs[i] / xs[j]
                jval = 0.5 * (ratio + 1.0 / ratio) - 1.0
                G_exp[i, j] = math.exp(-jval)
                G_J[i, j] = (2.0 * xs[i] * xs[j]) / (xs[i] ** 2 + xs[j] ** 2)
        rows.append({
            "r": float(r),
            "Q_exp": float(c @ G_exp @ c),
            "Q_J": float(c @ G_J @ c),
            "min_eig_exp": float(np.linalg.eigvalsh(G_exp)[0]),
            "min_eig_J": float(np.linalg.eigvalsh(G_J)[0]),
        })
    return rows


# ===========================================================================
# 3. Two-Mirror Unitary Turning Construction & Parametrizations
# ===========================================================================

def mirror_one(d: float) -> np.ndarray:
    """Hermitian unitary reflection R_1(d) across line (1, d)."""
    den = 1.0 + d * d
    return np.array(
        [[(1.0 - d * d) / den, (2.0 * d) / den], [(2.0 * d) / den, (d * d - 1.0) / den]],
        dtype=np.complex128,
    )


def mirror_two(d: float) -> np.ndarray:
    """Hermitian unitary reflection R_2(d) across swapped line (d, 1)."""
    den = 1.0 + d * d
    return np.array(
        [[(d * d - 1.0) / den, (2.0 * d) / den], [(2.0 * d) / den, (1.0 - d * d) / den]],
        dtype=np.complex128,
    )


def rot_2d(theta: float) -> np.ndarray:
    """2x2 rotation matrix in SO(2) subset SU(2)."""
    c = math.cos(theta)
    s = math.sin(theta)
    return np.array([[c, -s], [s, c]], dtype=np.complex128)


def gudermannian_half_angle(E: float) -> float:
    """Angle phi(E) = gd(E/2) = arctan(sinh(E/2)) between mirror axes (1, d) and (d, 1)."""
    return float(math.atan(math.sinh(E / 2.0)))


def gudermannian_turn_angle(E: float) -> float:
    """Full two-mirror rotation angle theta(E) = 2 * arctan(sinh(E/2))."""
    return float(2.0 * math.atan(math.sinh(E / 2.0)))


def evaluate_two_mirror(E: float) -> dict[str, Any]:
    """Compute mirrors, composition, half-angle, full Gudermannian angle, and residuals."""
    d = math.exp(-E / 2.0)
    R1 = mirror_one(d)
    R2 = mirror_two(d)
    U = R2 @ R1

    phi = gudermannian_half_angle(E)
    theta = gudermannian_turn_angle(E)
    sech_half = 1.0 / math.cosh(E / 2.0)
    tanh_half = math.tanh(E / 2.0)

    cos_phi_err = abs(math.cos(phi) - sech_half)
    sin_phi_err = abs(math.sin(phi) - tanh_half)
    cos_theta_expected = 2.0 * sech_half * sech_half - 1.0
    sin_theta_expected = 2.0 * tanh_half * sech_half

    U_expected = rot_2d(theta)
    comp_err = float(np.max(np.abs(U - U_expected)))

    return {
        "E": float(E),
        "d": float(d),
        "phi_half_angle": float(phi),
        "theta_full_angle": float(theta),
        "cos_phi_sech": float(sech_half),
        "sin_phi_tanh": float(tanh_half),
        "cos_theta": float(cos_theta_expected),
        "sin_theta": float(sin_theta_expected),
        "linear_approx": float(E),
        "cubic_approx": float(E - (E ** 3) / 24.0),
        "linear_error": float(E - theta),
        "cubic_remainder": float(theta - (E - (E ** 3) / 24.0)),
        "R1_hermitian_err": float(np.max(np.abs(R1.conj().T - R1))),
        "R1_involution_err": float(np.max(np.abs(R1 @ R1 - SIGMA_I))),
        "R2_hermitian_err": float(np.max(np.abs(R2.conj().T - R2))),
        "R2_involution_err": float(np.max(np.abs(R2 @ R2 - SIGMA_I))),
        "R1_price": float(exchange_price(R1)),
        "R2_price": float(exchange_price(R2)),
        "U_det_re": float(np.real(np.linalg.det(U))),
        "U_unitary_err": float(np.max(np.abs(U.conj().T @ U - SIGMA_I))),
        "U_price": float(exchange_price(U)),
        "U_rot_match_err": comp_err,
        "cos_phi_err": float(cos_phi_err),
        "sin_phi_err": float(sin_phi_err),
    }


def evaluate_linear_mirror_parametrization() -> dict[str, Any]:
    """Verify alternative parametrization d = tan(pi/4 - E/4) gives exact rotation angle theta = E for |E| < pi."""
    test_Es = [-2.0, -0.7, 0.0, 0.5, 1.2, 2.4]
    max_err = 0.0
    for E in test_Es:
        d = math.tan(math.pi / 4.0 - E / 4.0)
        U = mirror_two(d) @ mirror_one(d)
        err = float(np.max(np.abs(U - rot_2d(E))))
        max_err = max(max_err, err)
    return {
        "provenance": "[Calculated]",
        "test_Es": test_Es,
        "max_linear_rot_match_err": float(max_err),
    }


def trotter_convergence(E: float, steps: list[int]) -> list[dict[str, float]]:
    """Verify N fine two-mirror turns converge to exact angle E as O(E^3 / (24 N^2))."""
    rows = []
    for N in steps:
        theta_step = gudermannian_turn_angle(E / N)
        total_angle = N * theta_step
        d_step = math.exp(-E / (2.0 * N))
        U_step = mirror_two(d_step) @ mirror_one(d_step)
        U_N = np.linalg.matrix_power(U_step, N)
        U_target = rot_2d(E)
        deficit = float(E - total_angle)
        asymp = float((E ** 3) / (24.0 * N * N))
        rows.append({
            "N": int(N),
            "E": float(E),
            "total_angle": float(total_angle),
            "angle_deficit": deficit,
            "asymptotic_prediction": asymp,
            "deficit_to_asymptotic_ratio": float(deficit / asymp) if asymp > 0 else 1.0,
            "matrix_err": float(np.max(np.abs(U_N - U_target))),
        })
    return rows


# ===========================================================================
# 4. Spin-1/2, Continuous Lift Criterion, and Discontinuous Countermodel
# ===========================================================================

def herm_matrix(t: float, x: float, y: float, z: float) -> np.ndarray:
    """Canonical Hermitian 2x2 matrix H(t, x, y, z) with det H = t^2 - x^2 - y^2 - z^2."""
    return np.array(
        [[t + z, x - 1.0j * y], [x + 1.0j * y, t - z]],
        dtype=np.complex128,
    )


def hopf_coords(psi: np.ndarray) -> tuple[float, float, float, float]:
    """Hopf map from C^2 to the future 3+1 light cone."""
    p0, p1 = complex(psi[0]), complex(psi[1])
    t = 0.5 * (abs(p0) ** 2 + abs(p1) ** 2)
    prod = p0 * np.conj(p1)
    x = float(np.real(prod))
    y = float(-np.imag(prod))
    z = 0.5 * (abs(p0) ** 2 - abs(p1) ** 2)
    return float(t), float(x), float(y), float(z)


def su2_rot_z(theta: float) -> np.ndarray:
    """SU(2) rotation about the z axis by spatial angle theta."""
    return np.array(
        [[np.exp(-0.5j * theta), 0.0], [0.0, np.exp(0.5j * theta)]],
        dtype=np.complex128,
    )


def u2_no_sign_flip_z(theta: float) -> np.ndarray:
    """Zero-price U(2) counterexample diag(1, e^(i*theta)) returning to +I at 2*pi."""
    return np.array(
        [[1.0, 0.0], [0.0, np.exp(1.0j * theta)]],
        dtype=np.complex128,
    )


def u2_nonunit_det_sign_flip_z(theta: float) -> np.ndarray:
    """Zero-price U(2) family W(theta) = diag(e^(i*theta/2), e^(3i*theta/2)):
    det != 1 in general, yet W(2*pi) = -I and W(4*pi) = +I."""
    return np.array(
        [[np.exp(0.5j * theta), 0.0], [0.0, np.exp(1.5j * theta)]],
        dtype=np.complex128,
    )


def su2_discontinuous_z(theta: float) -> np.ndarray:
    """Discontinuous SU(2) countermodel U_disc(theta) = R_z(theta mod 2*pi) in [0, 2*pi):
    det = 1 and zero price everywhere, U_disc(0) = I, same SO(3) action, yet U_disc(2*pi) = +I."""
    theta_mod = float(theta % (2.0 * math.pi))
    return su2_rot_z(theta_mod)


def u2_no_4pi_return_z(theta: float) -> np.ndarray:
    """Continuous U(2) countermodel Y_z(theta) = exp(i * alpha(theta)) * R_z(theta) with
    alpha(theta) = theta * (theta - 2*pi) / (8*pi): Y_z(0) = +I and Y_z(2*pi) = -I,
    yet alpha(4*pi) = pi so Y_z(4*pi) = -I != +I."""
    alpha = theta * (theta - 2.0 * math.pi) / (8.0 * math.pi)
    return np.exp(1.0j * alpha) * su2_rot_z(theta)


def su2_rot_axis(axis: tuple[float, float, float], theta: float) -> np.ndarray:
    """SU(2) rotation about unit spatial axis n by spatial angle theta."""
    nx, ny, nz = axis
    norm = math.sqrt(nx * nx + ny * ny + nz * nz)
    nx, ny, nz = nx / norm, ny / norm, nz / norm
    n_dot_sigma = nx * SIGMA_X + ny * SIGMA_Y + nz * SIGMA_Z
    return math.cos(theta / 2.0) * SIGMA_I - 1.0j * math.sin(theta / 2.0) * n_dot_sigma


def spin_half_quarter_turns() -> list[dict[str, float]]:
    """Track R_z(k * pi/2) over k = 0..8 (0 deg to 720 deg)."""
    t0, x0, y0, z0 = 2.0, 1.0, 0.0, 0.5
    H0 = herm_matrix(t0, x0, y0, z0)
    psi0 = np.array([1.0 / math.sqrt(2.0), 1.0 / math.sqrt(2.0)], dtype=np.complex128)
    rows = []
    for k in range(9):
        theta = k * (math.pi / 2.0)
        U = su2_rot_z(theta)
        H1 = U @ H0 @ U.conj().T
        t1 = float(0.5 * np.real(np.trace(H1)))
        x1 = float(np.real(H1[0, 1]))
        y1 = float(-np.imag(H1[0, 1]))
        z1 = float(0.5 * np.real(H1[0, 0] - H1[1, 1]))
        psi1 = U @ psi0
        overlap = complex(np.vdot(psi0, psi1))
        rows.append({
            "quarter_turns": k,
            "angle_deg": float(k * 90),
            "angle_rad": float(theta),
            "spatial_x": x1,
            "spatial_y": y1,
            "spatial_z": z1,
            "time_t": t1,
            "norm_3d_sq": float(x1 * x1 + y1 * y1 + z1 * z1),
            "spinor_overlap_re": float(np.real(overlap)),
            "spinor_overlap_im": float(np.imag(overlap)),
            "dist_to_I": float(np.max(np.abs(U - SIGMA_I))),
            "dist_to_neg_I": float(np.max(np.abs(U + SIGMA_I))),
            "price": float(exchange_price(U)),
        })
    return rows


# ===========================================================================
# 5. Born Square Rule, Normalized Countermodel, C^3/C^4 Route, and CHSH
# ===========================================================================

def born_exponent_sweep(exponents: list[float]) -> list[dict[str, float]]:
    """Test w_p(r) = r^p against orthogonal additivity on unit-norm pairs."""
    rows = []
    s2 = 1.0 / math.sqrt(2.0)
    for p in exponents:
        res_diag = float((s2 ** p) + (s2 ** p) - 1.0)
        res_345 = float((0.6 ** p) + (0.8 ** p) - 1.0)
        max_res = float(max(abs(res_diag), abs(res_345)))
        rows.append({
            "p": float(p),
            "w_half_sum": float(2.0 * (s2 ** p)),
            "residual_equal": res_diag,
            "residual_345": res_345,
            "max_abs_residual": max_res,
            "satisfies_additivity": bool(max_res < 1e-12),
        })
    return rows


def born_normalized_countermodel() -> dict[str, Any]:
    """Explicit countermodel g(u) = 3u^2 - 2u^3 on normalized pairs (d=2), and failure on C^3/C^4."""
    def g_frac(u: Fraction) -> Fraction:
        return 3 * (u ** 2) - 2 * (u ** 3)

    u_a = Fraction(9, 25)
    u_b = Fraction(16, 25)
    g_a = g_frac(u_a)
    g_b = g_frac(u_b)

    unnorm_sum = 2 * g_frac(Fraction(1, 8))
    unnorm_tot = g_frac(Fraction(1, 4))

    # Failure on C^3 unit vector (1/2, 1/2, 1/sqrt(2)) => squared magnitudes (1/4, 1/4, 1/2).
    c3_sum = g_frac(Fraction(1, 4)) + g_frac(Fraction(1, 4)) + g_frac(Fraction(1, 2))
    # By contrast, Born weight g_born(u) = u satisfies normalization on C^3 and C^4 identically.
    c3_born_sum = Fraction(1, 4) + Fraction(1, 4) + Fraction(1, 2)

    max_norm_err = float(max(
        abs((3 * u * u - 2 * u * u * u) + (3 * (1 - u) ** 2 - 2 * (1 - u) ** 3) - 1.0)
        for u in np.linspace(0.0, 1.0, 101)
    ))

    return {
        "provenance": "[Calculated]",
        "g_0": str(g_frac(Fraction(0, 1))),
        "g_1": str(g_frac(Fraction(1, 1))),
        "g_9_25_frac": str(g_a),
        "g_9_25_float": float(g_a),
        "g_16_25_frac": str(g_b),
        "g_16_25_float": float(g_b),
        "sum_345_frac": str(g_a + g_b),
        "max_normalized_basis_sum_err": max_norm_err,
        "unnorm_lhs_frac": str(unnorm_sum),
        "unnorm_rhs_frac": str(unnorm_tot),
        "unnorm_gap_frac": str(unnorm_tot - unnorm_sum),
        "unnorm_gap_float": float(unnorm_tot - unnorm_sum),
        "c3_unit_vec_sum_frac": str(c3_sum),
        "c3_unit_vec_sum_float": float(c3_sum),
        "c3_born_sum_frac": str(c3_born_sum),
    }


def measure_z_channel(rho: np.ndarray) -> np.ndarray:
    """Classical Z-basis measure-and-prepare (dephasing) channel."""
    return np.array([[rho[0, 0], 0.0], [0.0, rho[1, 1]]], dtype=np.complex128)


def chsh_classical_exhaustive() -> dict[str, Any]:
    """Exhaustively enumerate all 16 local hidden-variable +-1 assignments."""
    values = []
    for a0, a1, b0, b1 in itertools.product([-1, 1], repeat=4):
        s = a0 * b0 + a0 * b1 + a1 * b0 - a1 * b1
        values.append(int(s))
    return {
        "num_assignments": len(values),
        "unique_values": sorted(set(values)),
        "max_abs_S": int(max(abs(v) for v in values)),
    }


def chsh_operators(beta: float = math.pi / 4.0) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Two-pair CHSH operators on C^2 tensor C^2 = C^4 parameterized by Bob's angle beta."""
    A0 = np.kron(SIGMA_Z, SIGMA_I)
    A1 = np.kron(SIGMA_X, SIGMA_I)
    B0 = np.kron(SIGMA_I, math.cos(beta) * SIGMA_Z + math.sin(beta) * SIGMA_X)
    B1 = np.kron(SIGMA_I, math.cos(beta) * SIGMA_Z - math.sin(beta) * SIGMA_X)
    S = A0 @ (B0 + B1) + A1 @ (B0 - B1)
    return A0, A1, B0, B1, S


def chsh_tsirelson_check(beta: float = math.pi / 4.0) -> dict[str, Any]:
    """Verify exact SOS Tsirelson identity and Bell-state expectation at angle beta."""
    A0, A1, B0, B1, S = chsh_operators(beta)
    I4 = np.eye(4, dtype=np.complex128)
    r2 = math.sqrt(2.0)
    M1 = r2 * A0 - (B0 + B1)
    M2 = r2 * A1 - (B0 - B1)
    sos_lhs = M1.conj().T @ M1 + M2.conj().T @ M2
    sos_rhs = 8.0 * I4 - 2.0 * r2 * S
    sos_err = float(np.max(np.abs(sos_lhs - sos_rhs)))

    bell = np.array([1.0 / r2, 0.0, 0.0, 1.0 / r2], dtype=np.complex128)
    prod_state = np.array([1.0, 0.0, 0.0, 0.0], dtype=np.complex128)

    S_bell = float(np.real(np.vdot(bell, S @ bell)))
    S_prod = float(np.real(np.vdot(prod_state, S @ prod_state)))
    m1_norm_sq = float(np.real(np.vdot(M1 @ bell, M1 @ bell)))
    m2_norm_sq = float(np.real(np.vdot(M2 @ bell, M2 @ bell)))

    return {
        "beta_rad": float(beta),
        "beta_deg": float(math.degrees(beta)),
        "sos_identity_err": sos_err,
        "S_bell": S_bell,
        "S_bell_formula": float(2.0 * (math.cos(beta) + math.sin(beta))),
        "S_product_00": S_prod,
        "tsirelson_bound": float(2.0 * r2),
        "classical_bound": 2.0,
        "M1_bell_norm_sq": m1_norm_sq,
        "M2_bell_norm_sq": m2_norm_sq,
        "bell_norm_sq": float(np.real(np.vdot(bell, bell))),
    }


# ===========================================================================
# 6. Randomized Matrix Checks & Negative Controls (Deterministic Seed)
# ===========================================================================

def _random_unitary_2(rng: np.random.Generator) -> np.ndarray:
    z = rng.normal(size=(2, 2)) + 1.0j * rng.normal(size=(2, 2))
    q, r = np.linalg.qr(z)
    diag = np.diag(r)
    phases = diag / np.abs(diag)
    return q * phases


def randomized_verification_suite(seed: int = RNG_SEED) -> dict[str, Any]:
    """Run deterministic-seed randomized matrix checks and negative controls."""
    rng = np.random.default_rng(seed)

    max_rev_err = 0.0
    max_sos_err = 0.0
    max_j_err = 0.0
    for _ in range(25):
        raw = rng.normal(size=(2, 2)) + 1.0j * rng.normal(size=(2, 2))
        det = np.linalg.det(raw)
        if abs(det) < 0.1:
            raw += SIGMA_I
            det = np.linalg.det(raw)
        phase = np.exp(1.0j * rng.uniform(0.0, 2.0 * math.pi))
        M = raw / np.sqrt(det) * np.sqrt(phase)
        p_fwd = exchange_price(M)
        p_inv = exchange_price(np.linalg.inv(M))
        p_sos = price_sum_of_squares(M)
        svals = np.linalg.svd(M, compute_uv=False)
        p_j = float(J_cost(float(svals[0] ** 2)))
        max_rev_err = max(max_rev_err, abs(p_fwd - p_inv))
        max_sos_err = max(max_sos_err, abs(p_fwd - p_sos))
        max_j_err = max(max_j_err, abs(p_fwd - p_j))

    min_nonrev_gap = float("inf")
    for _ in range(10):
        U = _random_unitary_2(rng)
        V = _random_unitary_2(rng)
        scale = float(rng.uniform(1.5, 3.0))
        M_bad = U @ np.diag([scale, 1.0]) @ V
        gap = abs(exchange_price(M_bad) - exchange_price(np.linalg.inv(M_bad)))
        min_nonrev_gap = min(min_nonrev_gap, gap)

    max_pauli_err = 0.0
    for _ in range(25):
        A = rng.normal(size=(2, 2)) + 1.0j * rng.normal(size=(2, 2))
        B = rng.normal(size=(2, 2)) + 1.0j * rng.normal(size=(2, 2))
        lhs, rhs = pauli_average_composition(A, B)
        max_pauli_err = max(max_pauli_err, abs(lhs - rhs))

    I4 = np.eye(4, dtype=np.complex128)
    r2 = math.sqrt(2.0)
    max_tsir_sos_err = 0.0
    max_tsir_spec_norm = 0.0
    max_tsir_excess = -10.0
    for _ in range(15):
        Ua0 = _random_unitary_2(rng)
        Ua1 = _random_unitary_2(rng)
        Ub0 = _random_unitary_2(rng)
        Ub1 = _random_unitary_2(rng)
        A0 = np.kron(Ua0 @ SIGMA_Z @ Ua0.conj().T, SIGMA_I)
        A1 = np.kron(Ua1 @ SIGMA_Z @ Ua1.conj().T, SIGMA_I)
        B0 = np.kron(SIGMA_I, Ub0 @ SIGMA_Z @ Ub0.conj().T)
        B1 = np.kron(SIGMA_I, Ub1 @ SIGMA_Z @ Ub1.conj().T)
        S = A0 @ (B0 + B1) + A1 @ (B0 - B1)
        M1 = r2 * A0 - (B0 + B1)
        M2 = r2 * A1 - (B0 - B1)
        sos_err = float(np.max(np.abs((M1.conj().T @ M1 + M2.conj().T @ M2) - (8.0 * I4 - 2.0 * r2 * S))))
        max_tsir_sos_err = max(max_tsir_sos_err, sos_err)
        spec_norm = float(np.linalg.norm(S, 2))
        max_tsir_spec_norm = max(max_tsir_spec_norm, spec_norm)
        max_tsir_excess = max(max_tsir_excess, spec_norm - 2.0 * r2)

    return {
        "provenance": "[Calculated]",
        "seed": seed,
        "num_unimodular_trials": 25,
        "max_reversibility_err": float(max_rev_err),
        "max_sos_err": float(max_sos_err),
        "max_J_sigma_err": float(max_j_err),
        "num_nonunimodular_controls": 10,
        "min_nonreversible_price_gap": float(min_nonrev_gap),
        "num_pauli_trials": 25,
        "max_pauli_avg_err": float(max_pauli_err),
        "num_tsirelson_trials": 15,
        "max_tsirelson_sos_err": float(max_tsir_sos_err),
        "max_tsirelson_spectral_norm": float(max_tsir_spec_norm),
        "max_tsirelson_excess": float(max_tsir_excess),
    }


# ===========================================================================
# Master Calculation & Fixture Builder
# ===========================================================================

def run_all_calculations() -> dict[str, Any]:
    """Run every calculation from scratch and return structured results + fixtures."""
    M_boost = np.array([[2.0, 0.0], [0.0, 0.5]], dtype=np.complex128)
    M_shear = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=np.complex128)
    M_complex = np.array([[1.0 + 1.0j, 1.0j], [1.0, 1.0]], dtype=np.complex128)
    M_nonrev = np.array([[2.0, 0.0], [0.0, 1.0]], dtype=np.complex128)
    U_sample = su2_rot_axis((1.0, 2.0, 3.0), 1.1)

    M3 = np.array([[1.0, 1.0, 0.0], [0.0, 1.0, 1.0], [0.0, 0.0, 1.0]], dtype=np.complex128)
    M3_inv = np.linalg.inv(M3)

    pauli_lhs, pauli_rhs = pauli_average_composition(M_complex, M_shear)

    phi_golden = (1.0 + math.sqrt(5.0)) / 2.0
    svals_complex = np.linalg.svd(M_complex, compute_uv=False)

    p_nonrev = exchange_price(M_nonrev)
    p_nonrev_inv = exchange_price(np.linalg.inv(M_nonrev))
    p_m3 = exchange_price(M3)
    p_m3_inv = exchange_price(M3_inv)

    pairs_data = {
        "provenance": "[Calculated]",
        "boost_det": float(np.real(np.linalg.det(M_boost))),
        "boost_price": exchange_price(M_boost),
        "boost_inv_price": exchange_price(np.linalg.inv(M_boost)),
        "boost_J4": float(J_cost(Fraction(4, 1))),
        "shear_det": float(np.real(np.linalg.det(M_shear))),
        "shear_price": exchange_price(M_shear),
        "shear_inv_price": exchange_price(np.linalg.inv(M_shear)),
        "phi_sq": float(phi_golden ** 2),
        "J_phi_sq": float(J_cost(phi_golden ** 2)),
        "complex_det": float(abs(np.linalg.det(M_complex))),
        "complex_price": exchange_price(M_complex),
        "complex_inv_price": exchange_price(np.linalg.inv(M_complex)),
        "complex_sos_price": price_sum_of_squares(M_complex),
        "complex_J_sigma_max_sq": float(J_cost(float(svals_complex[0] ** 2))),
        "nonrev_det": float(abs(np.linalg.det(M_nonrev))),
        "nonrev_price": p_nonrev,
        "nonrev_inv_price": p_nonrev_inv,
        "nonrev_is_reversible": bool(abs(p_nonrev - p_nonrev_inv) < 1e-12),
        "unitary_price": exchange_price(U_sample),
        "basis_invariance_err": float(abs(exchange_price(M_complex @ U_sample) - exchange_price(M_complex))),
        "pauli_avg_lhs": pauli_lhs,
        "pauli_avg_rhs": pauli_rhs,
        "three_component_det": float(np.real(np.linalg.det(M3))),
        "three_component_price_M": p_m3,
        "three_component_price_Minv": p_m3_inv,
        "three_component_is_reversible": bool(abs(p_m3 - p_m3_inv) < 1e-12),
    }

    zero_price_ctrl = zero_price_nonunitary_control()
    bounded_ce = bounded_nonunitary_counterexample()

    damping_samples = [
        {"gamma": g, "t": t, "exp_neg_gamma_t": float(math.exp(-g * t)),
         "norm_sq_exp_neg_2gamma_t": float(math.exp(-2.0 * g * t)),
         "scalar_damping_price": float(math.exp(-2.0 * g * t) - 1.0)}
        for g in [0.25, 0.5, 1.0]
        for t in [0.0, 2.0, 5.0, 10.0]
    ]
    five_pt = five_point_counterexample(Fraction(7, 4))
    r_grid = [round(1.05 + 0.025 * i, 4) for i in range(79)]
    if 1.75 not in r_grid:
        r_grid.append(1.75)
        r_grid.sort()
    spacing_sweep = kernel_spacing_sweep(r_grid)

    E_table = [0.0, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0]
    mirror_table = [evaluate_two_mirror(E) for E in E_table]
    mirror_neg = evaluate_two_mirror(-1.0)
    mirror_linear_alt = evaluate_linear_mirror_parametrization()
    trotter_rows = trotter_convergence(1.0, [1, 2, 4, 8, 16, 64, 256])

    faces_table = []
    for x_str, x_frac in [("1/2", Fraction(1, 2)), ("1", Fraction(1, 1)), ("7/4", Fraction(7, 4)), ("2", Fraction(2, 1)), ("4", Fraction(4, 1))]:
        jx = J_cost(x_frac)
        dx = signed_response(x_frac)
        faces_table.append({
            "x_str": x_str,
            "x_float": float(x_frac),
            "J_frac": str(jx),
            "J_float": float(jx),
            "D_frac": str(dx),
            "D_float": float(dx),
            "reconstruct_err": float(abs((1 + jx + dx) - x_frac)),
            "hyperbolic_id_err": float(abs(dx * dx - jx * (jx + 2))),
        })

    complex_face_err = float(max(
        abs(J_cost_complex(np.exp(1.0j * th)) + phase_cost(th))
        for th in [0.0, 0.5, math.pi / 2.0, 2.1, math.pi]
    ))

    turn_shrink_rows = []
    for a, omega in [(-0.5, 1.0), (0.0, 1.0), (0.25, 1.0)]:
        for t in [0.0, 1.0, 2.0, 4.0]:
            z = np.exp((a + 1.0j * omega) * t)
            turn_shrink_rows.append({
                "a": float(a),
                "omega": float(omega),
                "t": float(t),
                "abs_val": float(abs(z)),
                "exp_at": float(math.exp(a * t)),
            })

    psi_hopf = np.array([math.sqrt(0.75) * np.exp(0.3j), math.sqrt(0.25) * np.exp(-0.4j)], dtype=np.complex128)
    t_h, x_h, y_h, z_h = hopf_coords(psi_hopf)
    outer_h = np.outer(psi_hopf, psi_hopf.conj())
    H_h = herm_matrix(t_h, x_h, y_h, z_h)
    psi_phased = np.exp(1.23j) * psi_hopf
    outer_phased = np.outer(psi_phased, psi_phased.conj())

    U_off_2pi = su2_rot_axis((1.0, 1.0, 1.0), 2.0 * math.pi)
    U_off_4pi = su2_rot_axis((1.0, 1.0, 1.0), 4.0 * math.pi)
    quarter_turns = spin_half_quarter_turns()

    H_probe = herm_matrix(2.0, 1.0, -0.5, 0.3)
    Vz_test = u2_no_sign_flip_z(1.2)
    Rz_test = su2_rot_z(1.2)
    Vz_2pi = u2_no_sign_flip_z(2.0 * math.pi)
    u2_ce = {
        "provenance": "[Calculated]",
        "Vz_price": exchange_price(Vz_test),
        "Vz_same_spatial_action_err": float(np.max(np.abs(
            Vz_test @ H_probe @ Vz_test.conj().T - Rz_test @ H_probe @ Rz_test.conj().T
        ))),
        "Vz_2pi_pos_I_err": float(np.max(np.abs(Vz_2pi - SIGMA_I))),
    }

    Wz_test = u2_nonunit_det_sign_flip_z(1.2)
    Wz_2pi = u2_nonunit_det_sign_flip_z(2.0 * math.pi)
    Wz_4pi = u2_nonunit_det_sign_flip_z(4.0 * math.pi)
    Wz_pi2 = u2_nonunit_det_sign_flip_z(math.pi / 2.0)
    det_Wz_test = complex(np.linalg.det(Wz_test))
    u2_nonunit_det_ce = {
        "provenance": "[Calculated]",
        "Wz_price": exchange_price(Wz_test),
        "Wz_det_dist_from_1": float(abs(det_Wz_test - 1.0)),
        "Wz_same_spatial_action_err": float(np.max(np.abs(
            Wz_test @ H_probe @ Wz_test.conj().T - Rz_test @ H_probe @ Rz_test.conj().T
        ))),
        "Wz_2pi_neg_I_err": float(np.max(np.abs(Wz_2pi + SIGMA_I))),
        "Wz_4pi_pos_I_err": float(np.max(np.abs(Wz_4pi - SIGMA_I))),
        "Wz_fringe_at_pi_2": float(0.5 * np.real(np.trace(Wz_pi2))),
        "Rz_fringe_at_pi_2": float(math.cos(math.pi / 4.0)),
    }

    # Discontinuous SU(2) countermodel: det = 1 everywhere, U_disc(0) = I, same SO(3), yet U_disc(2*pi) = +I.
    Ud_test = su2_discontinuous_z(1.2 + 2.0 * math.pi)
    Ud_2pi = su2_discontinuous_z(2.0 * math.pi)
    Ud_0 = su2_discontinuous_z(0.0)
    su2_disc_ce = {
        "provenance": "[Calculated]",
        "Ud_price": exchange_price(Ud_test),
        "Ud_det_re": float(np.real(np.linalg.det(Ud_test))),
        "Ud_same_spatial_action_err": float(np.max(np.abs(
            Ud_test @ H_probe @ Ud_test.conj().T - Rz_test @ H_probe @ Rz_test.conj().T
        ))),
        "Ud_0_pos_I_err": float(np.max(np.abs(Ud_0 - SIGMA_I))),
        "Ud_2pi_pos_I_err": float(np.max(np.abs(Ud_2pi - SIGMA_I))),
    }

    # Continuous U(2) countermodel with alpha(2*pi) = 0 (so Y_z(2*pi) = -I) yet alpha(4*pi) = pi (so Y_z(4*pi) = -I).
    Yz_test = u2_no_4pi_return_z(1.2)
    Yz_0 = u2_no_4pi_return_z(0.0)
    Yz_2pi = u2_no_4pi_return_z(2.0 * math.pi)
    Yz_4pi = u2_no_4pi_return_z(4.0 * math.pi)
    u2_no_4pi_ce = {
        "provenance": "[Calculated]",
        "Yz_price": exchange_price(Yz_test),
        "Yz_same_spatial_action_err": float(np.max(np.abs(
            Yz_test @ H_probe @ Yz_test.conj().T - Rz_test @ H_probe @ Rz_test.conj().T
        ))),
        "Yz_0_pos_I_err": float(np.max(np.abs(Yz_0 - SIGMA_I))),
        "Yz_2pi_neg_I_err": float(np.max(np.abs(Yz_2pi + SIGMA_I))),
        "Yz_4pi_neg_I_err": float(np.max(np.abs(Yz_4pi + SIGMA_I))),
    }

    spin_data = {
        "provenance": "[Calculated]",
        "hopf_t": t_h,
        "hopf_x": x_h,
        "hopf_y": y_h,
        "hopf_z": z_h,
        "hopf_null_err": float(abs(t_h ** 2 - (x_h ** 2 + y_h ** 2 + z_h ** 2))),
        "hopf_herm_err": float(np.max(np.abs(outer_h - H_h))),
        "hopf_phase_inv_err": float(np.max(np.abs(outer_phased - outer_h))),
        "off_axis_2pi_neg_I_err": float(np.max(np.abs(U_off_2pi + SIGMA_I))),
        "off_axis_4pi_pos_I_err": float(np.max(np.abs(U_off_4pi - SIGMA_I))),
        "quarter_turns": quarter_turns,
        "u2_no_sign_flip_counterexample": u2_ce,
        "u2_nonunit_det_sign_flip_counterexample": u2_nonunit_det_ce,
        "su2_discontinuous_countermodel": su2_disc_ce,
        "u2_no_4pi_return_counterexample": u2_no_4pi_ce,
    }

    p_list = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0]
    born_rows = born_exponent_sweep(p_list)
    born_norm_ce = born_normalized_countermodel()

    plus_state = np.array([1.0 / math.sqrt(2.0), 1.0 / math.sqrt(2.0)], dtype=np.complex128)
    rho_plus = np.outer(plus_state, plus_state.conj())
    rho_plus_dephased = measure_z_channel(rho_plus)
    rho_arb = np.array([[0.7, 0.2 - 0.1j], [0.2 + 0.1j, 0.3]], dtype=np.complex128)

    incompat_data = {
        "provenance": "[Calculated]",
        "tr_rho_plus_X": float(np.real(np.trace(rho_plus @ SIGMA_X))),
        "tr_dephased_plus_X": float(np.real(np.trace(rho_plus_dephased @ SIGMA_X))),
        "tr_rho_arb_Z": float(np.real(np.trace(rho_arb @ SIGMA_Z))),
        "tr_dephased_arb_Z": float(np.real(np.trace(measure_z_channel(rho_arb) @ SIGMA_Z))),
    }

    chsh_cl = chsh_classical_exhaustive()
    beta_angles = [0.0, math.pi / 8.0, math.pi / 4.0, 3.0 * math.pi / 8.0, math.pi / 2.0, 3.0 * math.pi / 4.0, math.pi]
    chsh_sweep = [chsh_tsirelson_check(b) for b in beta_angles]
    chsh_opt = chsh_tsirelson_check(math.pi / 4.0)

    R_real_a = rot_2d(0.7)
    R_real_b = rot_2d(1.3)
    R1_real = mirror_one(0.5)
    R2_real = mirror_two(0.5)
    U_su2_x = su2_rot_axis((1.0, 0.0, 0.0), math.pi / 2.0)
    U_su2_z = su2_rot_axis((0.0, 0.0, 1.0), math.pi / 2.0)
    real_countermodel = {
        "provenance": "[Calculated]",
        "so2_commutator_norm": float(np.max(np.abs(R_real_a @ R_real_b - R_real_b @ R_real_a))),
        "o2_reflection_commutator_norm": float(np.max(np.abs(R1_real @ R2_real - R2_real @ R1_real))),
        "su2_commutator_norm": float(np.max(np.abs(U_su2_x @ U_su2_z - U_su2_z @ U_su2_x))),
    }

    rand_suite = randomized_verification_suite(RNG_SEED)

    fixtures = build_fixtures(
        pairs_data=pairs_data,
        zero_price_ctrl=zero_price_ctrl,
        bounded_ce=bounded_ce,
        five_pt=five_pt,
        mirror_table=mirror_table,
        mirror_neg=mirror_neg,
        mirror_linear_alt=mirror_linear_alt,
        trotter_rows=trotter_rows,
        faces_table=faces_table,
        spin_data=spin_data,
        born_rows=born_rows,
        born_norm_ce=born_norm_ce,
        incompat_data=incompat_data,
        chsh_cl=chsh_cl,
        chsh_sweep=chsh_sweep,
        real_countermodel=real_countermodel,
        rand_suite=rand_suite,
    )

    return {
        "meta": {
            "paper_slug": "quantum-turning",
            "title": "Unitary Phase Turning, Spin-1/2, and the Born Rule on Reversible Complex Pairs: Exact Constructions, Obstructions, and Additional Premises",
            "mpmath_dps": MP_DPS,
            "rng_seed": RNG_SEED,
            "provenance_legend": {
                "[Proved]": "Analytical theorem proved directly in the manuscript",
                "[Calculated]": "Concrete numerical, rational, or matrix check in model/engine.py",
                "[Model input]": "Explicit parameter or definition choice",
                "[Derived bound]": "Derived mathematical or literature bound",
                "[Assumed]": "Explicit physical or operational premise",
            },
        },
        "reversible_pairs": pairs_data,
        "zero_price_nonunitary_control": zero_price_ctrl,
        "bounded_nonunitary_counterexample": bounded_ce,
        "damping_samples": damping_samples,
        "five_point_counterexample": five_pt,
        "kernel_spacing_sweep": spacing_sweep,
        "two_mirror_table": mirror_table,
        "two_mirror_negative_E": mirror_neg,
        "two_mirror_linear_alt": mirror_linear_alt,
        "trotter_convergence": trotter_rows,
        "comparison_faces": faces_table,
        "complex_face_err": complex_face_err,
        "turn_vs_shrink": turn_shrink_rows,
        "spin_half": spin_data,
        "born_sweep": born_rows,
        "born_normalized_countermodel": born_norm_ce,
        "incompatibility": incompat_data,
        "chsh_classical": chsh_cl,
        "chsh_optimal": chsh_opt,
        "chsh_sweep": chsh_sweep,
        "real_countermodel": real_countermodel,
        "randomized_suite": rand_suite,
        "fixtures": fixtures,
    }


def build_fixtures(
    pairs_data: dict[str, Any],
    zero_price_ctrl: dict[str, Any],
    bounded_ce: dict[str, Any],
    five_pt: dict[str, Any],
    mirror_table: list[dict[str, Any]],
    mirror_neg: dict[str, Any],
    mirror_linear_alt: dict[str, Any],
    trotter_rows: list[dict[str, float]],
    faces_table: list[dict[str, Any]],
    spin_data: dict[str, Any],
    born_rows: list[dict[str, float]],
    born_norm_ce: dict[str, Any],
    incompat_data: dict[str, Any],
    chsh_cl: dict[str, Any],
    chsh_sweep: list[dict[str, Any]],
    real_countermodel: dict[str, Any],
    rand_suite: dict[str, Any],
) -> list[dict[str, Any]]:
    """Assemble deterministic input-to-output fixtures across all theorems and countermodels."""
    fx: list[dict[str, Any]] = []

    def add(fid: str, category: str, provenance: str, inputs: dict[str, Any], outputs: dict[str, Any]) -> None:
        fx.append({
            "id": fid,
            "category": category,
            "provenance": provenance,
            "inputs": inputs,
            "outputs": outputs,
        })

    # Reversible pairs & counterexamples
    add("pair_boost_diag_2", "reversible_pairs", "[Calculated]",
        {"M": [[2, 0], [0, 0.5]]},
        {"det": pairs_data["boost_det"], "price": pairs_data["boost_price"],
         "inv_price": pairs_data["boost_inv_price"], "J_4": pairs_data["boost_J4"]})
    add("pair_unit_shear_golden", "reversible_pairs", "[Calculated]",
        {"M": [[1, 1], [0, 1]]},
        {"det": pairs_data["shear_det"], "price": pairs_data["shear_price"],
         "phi_sq": pairs_data["phi_sq"], "J_phi_sq": pairs_data["J_phi_sq"]})
    add("pair_complex_unimodular", "reversible_pairs", "[Calculated]",
        {"M": [["1+1j", "1j"], ["1", "1"]]},
        {"abs_det": pairs_data["complex_det"], "price": pairs_data["complex_price"],
         "sos_price": pairs_data["complex_sos_price"], "J_sigma_max_sq": pairs_data["complex_J_sigma_max_sq"]})
    add("pair_nonreversible_control", "reversible_pairs", "[Calculated]",
        {"M": [[2, 0], [0, 1]]},
        {"abs_det": pairs_data["nonrev_det"], "price": pairs_data["nonrev_price"],
         "inv_price": pairs_data["nonrev_inv_price"], "reversible": pairs_data["nonrev_is_reversible"]})
    add("pair_zero_price_nonunitary_control", "countermodels", "[Calculated]",
        {"M": [["sqrt(3/2)", 0], [0, "sqrt(1/2)"]]},
        {"price": zero_price_ctrl["price"], "abs_det": zero_price_ctrl["abs_det"],
         "unitary_err": zero_price_ctrl["unitary_err"], "is_unitary": zero_price_ctrl["is_unitary"],
         "is_reversible": zero_price_ctrl["is_reversible"]})
    add("pair_pauli_average_law", "reversible_pairs", "[Calculated]",
        {"A": "complex_unimodular", "B": "unit_shear"},
        {"lhs": pairs_data["pauli_avg_lhs"], "rhs": pairs_data["pauli_avg_rhs"]})
    add("pair_three_component_control", "reversible_pairs", "[Calculated]",
        {"M3": [[1, 1, 0], [0, 1, 1], [0, 0, 1]]},
        {"det": pairs_data["three_component_det"], "price_M": pairs_data["three_component_price_M"],
         "price_Minv": pairs_data["three_component_price_Minv"], "reversible": pairs_data["three_component_is_reversible"]})
    add("pair_bounded_nonunitary_counterexample", "countermodels", "[Calculated]",
        {"M": [[0, -4], [0.25, 0]], "S": [[2, 0], [0, 0.5]]},
        {"det": bounded_ce["M_det_re"], "price_frac": bounded_ce["M_price_frac"],
         "price_float": bounded_ce["M_price_float"], "M4_eq_I": bounded_ce["M4_eq_I"],
         "continuous_max_singular_val": bounded_ce["continuous_max_singular_val"],
         "continuous_min_singular_val": bounded_ce["continuous_min_singular_val"]})

    # 5-point Gram-PSD counterexample, moments, Bessel check, reciprocal kernel, Hankel check
    for m in range(5):
        add(f"kernel_ladder_m{m}", "kernels", "[Calculated]",
            {"r": "7/4", "m": m, "ratio": five_pt["points_frac"][m]},
            {"J_frac": five_pt["J_frac"][m], "J_float": five_pt["J_float"][m],
             "K_exp": five_pt["k_exp_float"][m], "K_J_frac": five_pt["k_J_frac"][m],
             "K_J_float": five_pt["k_J_float"][m]})
    add("kernel_exp_neg_J_refutation", "kernels", "[Calculated]",
        {"r": "7/4", "weights": five_pt["weights"]},
        {"Q_exp_exact": five_pt["Q_exp_exact"], "Q_exp_decimal_ub": five_pt["decimal_enclosure"]["Q_exp_decimal_ub_float"],
         "min_eig_G_exp": five_pt["G_exp_min_eig"], "min_eig_G_exp_mp": five_pt["G_exp_min_eig_mp"],
         "d8_at_zero": five_pt["d8_exp_neg_J_at_zero"],
         "moment_cs_gap": five_pt["moment_cs_gap_m4sq_minus_m2m6"],
         "bessel_2K_xi0": five_pt["bessel_2K_xi0"], "bessel_2K_xi4": five_pt["bessel_2K_xi4"],
         "Q_exp_at_r1p9": five_pt["Q_exp_at_r1p9"], "Q_exp_at_r2p0": five_pt["Q_exp_at_r2p0"],
         "is_gram_psd": five_pt["G_exp_is_psd"]})
    add("kernel_exp_neg_tJ_multi_t", "kernels", "[Calculated]",
        {"t_values": [0.5, 1.0, 2.0], "n": 9, "r": "7/4"},
        {"checks": five_pt["multi_t_checks"]})
    add("kernel_reciprocal_J_psd", "kernels", "[Calculated]",
        {"r": "7/4", "weights": five_pt["weights"]},
        {"Q_J_frac": five_pt["Q_J_frac"], "Q_J_exact": five_pt["Q_J_exact"],
         "Q_J_laplace": five_pt["Q_J_laplace"], "min_eig_G_J": five_pt["G_J_min_eig"],
         "is_gram_psd": five_pt["G_J_is_psd"]})
    add("kernel_reciprocal_J_hankel_fail", "countermodels", "[Calculated]",
        {"u_points": [0.0, 1.0]},
        {"hankel_det": five_pt["K_J_hankel_det_b1"], "is_hankel_psd": five_pt["K_J_hankel_is_psd"]})
    add("kernel_damping_decay", "kernels", "[Calculated]",
        {"gamma": 1.0, "t": 10.0},
        {"exp_neg_gamma_t": float(math.exp(-10.0)), "norm_sq": float(math.exp(-20.0)),
         "scalar_damping_price": float(math.exp(-20.0) - 1.0)})

    # Two-mirror turning & alternative linear parametrization
    for row in mirror_table:
        tag = str(row["E"]).replace(".", "p")
        add(f"two_mirror_E_{tag}", "two_mirror", "[Calculated]",
            {"E": row["E"], "d": row["d"]},
            {"phi_half_angle": row["phi_half_angle"], "theta_full_angle": row["theta_full_angle"],
             "cos_phi_sech": row["cos_phi_sech"], "sin_phi_tanh": row["sin_phi_tanh"],
             "cos_theta": row["cos_theta"], "sin_theta": row["sin_theta"],
             "U_price": row["U_price"], "U_det_re": row["U_det_re"]})
    add("two_mirror_E_neg1p0", "two_mirror", "[Calculated]",
        {"E": mirror_neg["E"], "d": mirror_neg["d"]},
        {"phi_half_angle": mirror_neg["phi_half_angle"], "theta_full_angle": mirror_neg["theta_full_angle"],
         "U_price": mirror_neg["U_price"], "U_det_re": mirror_neg["U_det_re"]})
    add("two_mirror_linear_parametrization", "two_mirror", "[Calculated]",
        {"parametrization": "d = tan(pi/4 - E/4)", "test_Es": mirror_linear_alt["test_Es"]},
        {"max_linear_rot_match_err": mirror_linear_alt["max_linear_rot_match_err"]})
    for tr in trotter_rows[:5]:
        add(f"trotter_N_{tr['N']}", "two_mirror", "[Calculated]",
            {"E": tr["E"], "N": tr["N"]},
            {"total_angle": tr["total_angle"], "angle_deficit": tr["angle_deficit"],
             "asymptotic_prediction": tr["asymptotic_prediction"],
             "deficit_to_asymptotic_ratio": tr["deficit_to_asymptotic_ratio"]})
    for fc in faces_table:
        add(f"faces_x_{fc['x_str'].replace('/', '_')}", "comparison_faces", "[Calculated]",
            {"x": fc["x_str"]},
            {"J_frac": fc["J_frac"], "D_frac": fc["D_frac"],
             "reconstruct_err": fc["reconstruct_err"], "hyperbolic_id_err": fc["hyperbolic_id_err"]})

    # Spin-1/2 quarter-turn orbit, Hopf, and all three lift counterexamples (V_z, W_z, U_disc)
    for qt in spin_data["quarter_turns"]:
        add(f"spin_half_q{qt['quarter_turns']}", "spin_half", "[Calculated]",
            {"quarter_turns": qt["quarter_turns"], "angle_deg": qt["angle_deg"]},
            {"spatial_x": qt["spatial_x"], "spatial_y": qt["spatial_y"],
             "spinor_overlap_re": qt["spinor_overlap_re"], "price": qt["price"]})
    add("spin_half_hopf_and_offaxis", "spin_half", "[Calculated]",
        {"axis": [1, 1, 1], "angles": ["2pi", "4pi"]},
        {"hopf_null_err": spin_data["hopf_null_err"], "hopf_phase_inv_err": spin_data["hopf_phase_inv_err"],
         "off_axis_2pi_neg_I_err": spin_data["off_axis_2pi_neg_I_err"],
         "off_axis_4pi_pos_I_err": spin_data["off_axis_4pi_pos_I_err"]})
    add("u2_no_sign_flip_counterexample", "countermodels", "[Calculated]",
        {"V_z": "diag(1, exp(i*theta))", "theta_test": 1.2, "theta_return": "2pi"},
        spin_data["u2_no_sign_flip_counterexample"])
    add("u2_nonunit_det_sign_flip_counterexample", "countermodels", "[Calculated]",
        {"W_z": "diag(exp(i*theta/2), exp(3i*theta/2))", "theta_test": 1.2, "theta_flip": "2pi", "theta_return": "4pi"},
        spin_data["u2_nonunit_det_sign_flip_counterexample"])
    add("su2_discontinuous_countermodel", "countermodels", "[Calculated]",
        {"U_disc": "R_z(theta mod 2pi)", "theta_test": "1.2 + 2pi", "theta_return": "2pi"},
        spin_data["su2_discontinuous_countermodel"])
    add("u2_no_4pi_return_counterexample", "countermodels", "[Calculated]",
        {"Y_z": "exp(i * theta*(theta-2pi)/(8pi)) * R_z(theta)", "theta_test": 1.2, "angles": ["0", "2pi", "4pi"]},
        spin_data["u2_no_4pi_return_counterexample"])

    # Born sweep, normalized countermodel + C^3 check, incompatibility, CHSH, real-only, randomized
    for br in born_rows:
        tag = str(br["p"]).replace(".", "p")
        add(f"born_p_{tag}", "born_rule", "[Calculated]",
            {"p": br["p"]},
            {"w_half_sum": br["w_half_sum"], "residual_equal": br["residual_equal"],
             "residual_345": br["residual_345"], "satisfies_additivity": br["satisfies_additivity"]})
    add("born_normalized_countermodel_3u2_minus_2u3", "countermodels", "[Calculated]",
        {"g": "3u^2 - 2u^3", "amplitudes": ["3/5", "4/5"], "c3_unit_squared": ["1/4", "1/4", "1/2"]},
        {"g_9_25_frac": born_norm_ce["g_9_25_frac"], "g_9_25_float": born_norm_ce["g_9_25_float"],
         "g_16_25_frac": born_norm_ce["g_16_25_frac"], "g_16_25_float": born_norm_ce["g_16_25_float"],
         "sum_345_frac": born_norm_ce["sum_345_frac"],
         "unnorm_lhs_frac": born_norm_ce["unnorm_lhs_frac"], "unnorm_rhs_frac": born_norm_ce["unnorm_rhs_frac"],
         "c3_unit_vec_sum_frac": born_norm_ce["c3_unit_vec_sum_frac"], "c3_born_sum_frac": born_norm_ce["c3_born_sum_frac"]})
    add("incompat_Z_destroys_X", "incompatibility", "[Calculated]",
        {"state": "|+>", "channel": "measure_Z"},
        {"tr_before_X": incompat_data["tr_rho_plus_X"], "tr_after_X": incompat_data["tr_dephased_plus_X"],
         "tr_arb_Z_before": incompat_data["tr_rho_arb_Z"], "tr_arb_Z_after": incompat_data["tr_dephased_arb_Z"]})
    add("chsh_classical_bound", "chsh", "[Calculated]",
        {"assignments": 16},
        {"unique_values": chsh_cl["unique_values"], "max_abs_S": chsh_cl["max_abs_S"]})
    for cs in chsh_sweep:
        deg_tag = str(round(cs["beta_deg"], 1)).replace(".", "p")
        add(f"chsh_beta_{deg_tag}deg", "chsh", "[Calculated]",
            {"beta_deg": cs["beta_deg"], "beta_rad": cs["beta_rad"]},
            {"S_bell": cs["S_bell"], "S_product_00": cs["S_product_00"],
             "sos_identity_err": cs["sos_identity_err"],
             "violates_classical": bool(abs(cs["S_bell"]) > 2.0 + 1e-12)})
    add("real_only_countermodel", "countermodels", "[Calculated]",
        {"groups": ["SO(2)", "O(2)", "SU(2)"]},
        {"so2_commutator_norm": real_countermodel["so2_commutator_norm"],
         "o2_reflection_commutator_norm": real_countermodel["o2_reflection_commutator_norm"],
         "su2_commutator_norm": real_countermodel["su2_commutator_norm"]})
    add("randomized_matrix_suite", "randomized_checks", "[Calculated]",
        {"seed": rand_suite["seed"], "unimodular": 25, "nonunimodular": 10, "pauli": 25, "tsirelson": 15},
        {"max_reversibility_err": rand_suite["max_reversibility_err"],
         "max_sos_err": rand_suite["max_sos_err"],
         "min_nonreversible_price_gap": rand_suite["min_nonreversible_price_gap"],
         "max_pauli_avg_err": rand_suite["max_pauli_avg_err"],
         "max_tsirelson_sos_err": rand_suite["max_tsirelson_sos_err"],
         "max_tsirelson_spectral_norm": rand_suite["max_tsirelson_spectral_norm"],
         "max_tsirelson_excess": rand_suite["max_tsirelson_excess"]})

    return fx
