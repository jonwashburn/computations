"""Pure-Python-stdlib physics, statistics, and countermodel engine for:
Real-Data Tests of Exchange Physics Clocks and Path Information.

Zero third-party dependencies and zero network calls. Computes:
  - SL(2,C) quadrature boost collisions, threshold removal, and swap countermodels
  - Dual-rail cavity first-access ratios, Chou et al. (Zenodo 11099521) count analysis,
    ordered-pair Chernoff tail bounds (with exact rational block certificates), and
    99% simultaneous Hoeffding bounds
  - Collective-mode certificate floor, 1 u physical cavity scales, and the explicit
    three-row large-background Kraus counterexample
  - Brandl et al. Fig. 18 axis-calibration coordinate recovery, two-disk phase-contrast
    inequalities, calcium-40 mass-equivalent budgets, and uniform delay-window bounds
  - Schug et al. Fig. 10 3x3 ordinary least-squares harmonic fits and deterministic L1
    pseudoinverse sensitivity radii from the 49 digitized coordinates per scheme
"""
from __future__ import annotations

import cmath
import csv
import hashlib
import io
import json
import math
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
from typing import Any

getcontext().prec = 60

# ---------------------------------------------------------------------------
# Exact SI / CODATA 2022 constants and published physical reference values
# ---------------------------------------------------------------------------
C_LIGHT = Fraction(299_792_458)                     # m / s (exact SI)
H_PLANCK = Fraction("6.62607015e-34")               # J * s (exact SI)
ATOMIC_MASS_UNIT_KG = Fraction("1.66053906892e-27") # kg (2022 CODATA)
MASS_U_HZ = ATOMIC_MASS_UNIT_KG * (C_LIGHT ** 2) / H_PLANCK

# Cavity frequencies from Chou et al., arXiv:2307.03169 Table I (Hz)
ALICE_FREQ_HZ = 7_160_000_000
BOB_FREQ_HZ = 6_760_000_000

# Calcium-40 clock transition and neutral isotope mass references
CA40_BIPM_FREQ_HZ = 411_042_129_776_400.0           # BIPM 2025 (~411 THz)
CA40_CONSERVATIVE_FREQ_HZ = 400_000_000_000_000.0   # 400 THz conservative floor
CA40_NEUTRAL_MASS_U = 39.96259086                   # NIST neutral 40Ca isotope mass (u)
CA40_UPPER_MASS_U = 41.0                            # conservative upper bound (u)
CA40_CONSERVATIVE_F_MAX_HZ = 1.0e25                 # > 41 u * c^2 / h
CA40_GAP_CONSERVATIVE = Fraction(4, 10 ** 11)       # 4e-11

# Exact dual-rail small-background parameters
SMALL_EPS_MAX = Fraction(1, 1000)
COST_C = Fraction(1, 1)
COST_D = Fraction(167, 500)
SMALL_BG_CEILING = Fraction(1, 1) / ((1 + COST_C) * (1 - COST_D))  # 250 / 333
CHERNOFF_TILT = Fraction(11, 10)
CHERNOFF_SLOPE = Fraction(21, 200)

# Expected Zenodo 11099521 CC BY 4.0 checksums (K. S. Chou et al., 2024)
CHOU_DATA_HASHES = {
    "README.md": {
        "md5": "6ecf54814987411f8fda581ce683ba40",
        "sha256": "4fc99c789f56a7e5fc2d2181185c807d218c1757e1c6c53b466253bd192bea14",
    },
    "ExtendedDataFig3_ramsey_short_time.csv": {
        "md5": "c7f6c09db77afa3bf1a21d8fcdf47361",
        "sha256": "4aedef2c48d25d3294d583a47fc617f9745a8799d281f923ab5eb11996ed1c72",
    },
    "ExtendedDataFig3_ramsey_short_time_phases.csv": {
        "md5": "6057cb63615225319c26eb171efb8ccb",
        "sha256": "174fcc1a249d165b98ce2fd9b8a218952f47a218df820f1a88292965d7e5f38f",
    },
}


def frac_to_decimal(x: Fraction) -> Decimal:
    return Decimal(x.numerator) / Decimal(x.denominator)


# ---------------------------------------------------------------------------
# 1. Two-by-two matrix algebra, Lorentz quadrature boost & spacelike transfer
# ---------------------------------------------------------------------------
Mat2 = tuple[tuple[complex, complex], tuple[complex, complex]]


def mat2_det(M: Mat2) -> complex:
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def mat2_mul(A: Mat2, B: Mat2) -> Mat2:
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def mat2_dagger(A: Mat2) -> Mat2:
    return (
        (A[0][0].conjugate(), A[1][0].conjugate()),
        (A[0][1].conjugate(), A[1][1].conjugate()),
    )


def mat2_inv(A: Mat2) -> Mat2:
    d = mat2_det(A)
    if abs(d) == 0:
        raise ValueError("Singular 2x2 matrix")
    return (
        (A[1][1] / d, -A[0][1] / d),
        (-A[1][0] / d, A[0][0] / d),
    )


def mat2_unitary_error(L: Mat2) -> float:
    prod = mat2_mul(mat2_dagger(L), L)
    return max(
        abs(prod[0][0] - 1.0),
        abs(prod[1][1] - 1.0),
        abs(prod[0][1]),
        abs(prod[1][0]),
    )


def row_energy(row: tuple[complex, complex]) -> float:
    return 0.5 * (abs(row[0]) ** 2 + abs(row[1]) ** 2)


def row_credit(row: tuple[complex, complex]) -> Mat2:
    u0, u1 = row
    return (
        (u0.conjugate() * u0, u0.conjugate() * u1),
        (u1.conjugate() * u0, u1.conjugate() * u1),
    )


def mat2_sub(A: Mat2, B: Mat2) -> Mat2:
    return (
        (A[0][0] - B[0][0], A[0][1] - B[0][1]),
        (A[1][0] - B[1][0], A[1][1] - B[1][1]),
    )


def quadrature_boost_collision(
    B: Mat2,
    L: Mat2,
    a: float,
    b: float,
) -> dict[str, Any]:
    """Construct g in SL(2,C) sending invertible incoming two-row matrix B to F
    with incoming energies (a, b) and quadrature-aligned first outgoing energy
    c = |alpha|^2 a + |beta|^2 b strictly between a and b, for unitary L.
    """
    if mat2_unitary_error(L) > 1e-12:
        raise ValueError(f"Row turn L is not unitary (error {mat2_unitary_error(L)})")
    D = mat2_det(B)
    if abs(D) == 0:
        raise ValueError("Incoming collision matrix B must be invertible")
    d_thresh = (abs(D) ** 2) / 4.0
    if not (0 < a < b):
        raise ValueError("Require 0 < a < b")
    if a * b < d_thresh * (1.0 - 1e-13):
        raise ValueError(f"Below threshold: a*b={a*b} < |det B|^2/4={d_thresh}")

    alpha, beta = L[0][0], L[0][1]
    if abs(alpha) == 0 or abs(beta) == 0:
        raise ValueError("Deflection requires alpha != 0 and beta != 0")

    r = math.sqrt(2.0 * a)
    w = D / r
    z_rem = max(0.0, 2.0 * b - abs(w) ** 2)
    t_quad = math.sqrt((abs(beta) ** 2) * z_rem / (abs(alpha) ** 2))
    y = (alpha * (t_quad * 1j)) / beta
    F: Mat2 = ((complex(r, 0.0), 0j), (y, w))
    g = mat2_mul(mat2_inv(B), F)
    LF = mat2_mul(L, F)

    e_in_0 = row_energy(F[0])
    e_in_1 = row_energy(F[1])
    e_out_0 = row_energy(LF[0])
    e_out_1 = row_energy(LF[1])
    c_expected = (abs(alpha) ** 2) * a + (abs(beta) ** 2) * b
    contraction_factor = abs(abs(alpha) ** 2 - abs(beta) ** 2)

    delta_q = mat2_sub(row_credit(LF[0]), row_credit(F[0]))
    det_delta_q = mat2_det(delta_q).real
    det_delta_q_exact = -(abs(beta) ** 2) * (abs(D) ** 2)

    return {
        "det_B_abs_sq": abs(D) ** 2,
        "threshold_d": d_thresh,
        "det_g_real": mat2_det(g).real,
        "det_g_imag": mat2_det(g).imag,
        "a": a,
        "b": b,
        "e_in_0": e_in_0,
        "e_in_1": e_in_1,
        "e_out_0": e_out_0,
        "e_out_1": e_out_1,
        "c_expected": c_expected,
        "contraction_factor": contraction_factor,
        "energy_conserved_err": abs((e_out_0 + e_out_1) - (e_in_0 + e_in_1)),
        "det_delta_q": det_delta_q,
        "det_delta_q_exact": det_delta_q_exact,
        "spacelike_err": abs(det_delta_q - det_delta_q_exact),
    }


def boost_threshold_removal_demo(a: float, b: float, d_thresh: float, kappa: float = math.pi / 2, t: float = 1.0) -> dict[str, Any]:
    """Numerical consistency check of the four-pair midpoint lift for ab < d."""
    assert 0 < a < b and d_thresh > 0
    m = 0.5 * (a + b)
    s = 0.5 * (b - a)
    h = max(d_thresh / a, 1.0)
    pairs = {
        "a_and_h_plus_s": a * (h + s),
        "m_and_h": m * h,
        "b_and_h": b * h,
        "m_and_h_plus_s": m * (h + s),
    }
    assert all(prod >= d_thresh - 1e-15 for prod in pairs.values())
    chi = lambda E: cmath.exp(1j * kappa * t * E)
    lhs = chi(a) * chi(b)
    rhs = chi(m) * chi(m)
    return {
        "a": a,
        "b": b,
        "m": m,
        "s": s,
        "h": h,
        "d_thresh": d_thresh,
        "ab_below_threshold": (a * b) < d_thresh,
        "pair_products": pairs,
        "linear_midpoint_err": abs(lhs - rhs),
    }


def swap_vs_deflect_phase_comparison(kappa: float = math.pi / 2.0, t: float = 1.0) -> dict[str, Any]:
    """Compare linear phase exp(i kappa t E) against quadratic phase exp(i kappa t E^2)."""
    chi_lin = lambda E: cmath.exp(1j * kappa * t * E)
    chi_quad = lambda E: cmath.exp(1j * kappa * t * (E ** 2))
    a, b, c = 1.0, 2.0, 1.5
    lin_mismatch = abs(chi_lin(a) * chi_lin(b) - chi_lin(c) * chi_lin(a + b - c))
    quad_mismatch = abs(chi_quad(a) * chi_quad(b) - chi_quad(c) * chi_quad(a + b - c))
    cal_diff_e1 = abs(chi_lin(1.0) - chi_quad(1.0))
    diff_e2 = abs(chi_lin(2.0) - chi_quad(2.0))
    return {
        "kappa": kappa,
        "t": t,
        "chi_lin_E1": [chi_lin(1.0).real, chi_lin(1.0).imag],
        "chi_quad_E1": [chi_quad(1.0).real, chi_quad(1.0).imag],
        "cal_diff_E1": cal_diff_e1,
        "chi_lin_E2": [chi_lin(2.0).real, chi_lin(2.0).imag],
        "chi_quad_E2": [chi_quad(2.0).real, chi_quad(2.0).imag],
        "diff_E2": diff_e2,
        "deflection_a": a,
        "deflection_b": b,
        "deflection_c": c,
        "linear_deflection_err": lin_mismatch,
        "quadratic_deflection_err": quad_mismatch,
    }


# ---------------------------------------------------------------------------
# 2. Dual-rail microwave cavity bound, Chou et al. dataset, and Chernoff tail
# ---------------------------------------------------------------------------
def first_access_ratio_bound(eps: Fraction = SMALL_EPS_MAX, bg_quanta: Fraction = Fraction(1, 2)) -> Fraction:
    x = bg_quanta * eps
    y = x + eps
    return (2 * x) / (2 * y - y * y)


def certificate_floor(B: float) -> float:
    if B < 0:
        raise ValueError("Background B must be nonnegative")
    return 1.0 - 1.0 / ((2.0 * B + 1.0) ** 2)


def crossing_background_quanta(half_range: Fraction) -> Decimal:
    h = frac_to_decimal(half_range)
    if not (Decimal(0) < h < Decimal(1)):
        raise ValueError("half_range must lie in (0, 1)")
    return (Decimal(1) / (Decimal(1) - h).sqrt() - Decimal(1)) / Decimal(2)


def chernoff_ordered_pair_tail(
    U: Fraction,
    observed_B: int = 17_922,
    n_shots: int = 5000,
    n_settings: int = 15,
    tilt: Fraction = CHERNOFF_TILT,
) -> dict[str, Any]:
    """Exact ordered-pair Chernoff tail upper bound under mutual independence
    of all 2*n scores within each two-setting comparison.
    """
    slope = (tilt * tilt - 1) / 2
    assert slope == CHERNOFF_SLOPE
    assert tilt ** 0 <= 1 + slope * 0
    assert tilt ** 1 <= 1 + slope * 1
    assert tilt ** 2 <= 1 + slope * 2

    n_pairs = n_settings * (n_settings - 1)
    grow = Fraction(1, 1) + slope * (Fraction(1, 1) + U)
    grow_d = frac_to_decimal(grow)
    tilt_d = frac_to_decimal(tilt)
    bound_d = Decimal(n_pairs) * (grow_d ** (2 * n_shots)) / (tilt_d ** observed_B)

    # Exact rational block certificates computed dynamically from (n_shots, observed_B, n_pairs):
    # Requires 80 | (2*n_shots) so block size k = (2*n_shots)//80 is an integer, and q = observed_B // 80.
    exact_block_78 = False
    exact_block_88 = False
    if (2 * n_shots) % 80 == 0 and observed_B >= 80:
        k_blk = (2 * n_shots) // 80
        q_blk = observed_B // 80
        lhs_blk = grow ** k_blk
        rhs_blk = tilt ** q_blk
        exact_block_78 = bool(
            (lhs_blk <= Fraction(78, 100) * rhs_blk)
            and (n_pairs * (Fraction(78, 100) ** 80) < Fraction(1, 10 ** 6))
        )
        exact_block_88 = bool(
            (lhs_blk <= Fraction(88, 100) * rhs_blk)
            and (n_pairs * (Fraction(88, 100) ** 80) < Fraction(1, 100))
        )

    return {
        "U": float(U),
        "U_exact": f"{U.numerator}/{U.denominator}",
        "observed_B": observed_B,
        "n_shots": n_shots,
        "n_pairs": n_pairs,
        "tilt": f"{tilt.numerator}/{tilt.denominator}",
        "grow": float(grow),
        "tail_bound": float(bound_d),
        "tail_bound_str": f"{bound_d:.6e}",
        "exact_rational_block_below_1e_6": exact_block_78,
        "exact_rational_block_below_1e_2": exact_block_88,
        "below_1e_6": bool(bound_d < Decimal("1e-6")),
        "below_1e_2": bool(bound_d < Decimal("1e-2")),
    }


def load_chou_dataset(data_dir: Path) -> dict[str, Any]:
    """Read and SHA-256/MD5 verify the CC BY 4.0 Chou et al. (Zenodo 11099521) CSVs offline."""
    blobs: dict[str, bytes] = {}
    for name, hashes in CHOU_DATA_HASHES.items():
        p = data_dir / name
        if not p.is_file():
            raise FileNotFoundError(f"Missing required CC BY 4.0 data file: {p}")
        b = p.read_bytes()
        assert hashlib.md5(b).hexdigest() == hashes["md5"], f"MD5 mismatch for {name}"
        assert hashlib.sha256(b).hexdigest() == hashes["sha256"], f"SHA-256 mismatch for {name}"
        blobs[name] = b

    assert "units of microseconds" in blobs["README.md"].decode("utf-8")
    phis = [
        float(row["phis"])
        for row in csv.DictReader(io.StringIO(blobs["ExtendedDataFig3_ramsey_short_time_phases.csv"].decode("utf-8")))
    ]
    m = len(phis)
    assert m == 15

    rows = list(csv.DictReader(io.StringIO(blobs["ExtendedDataFig3_ramsey_short_time.csv"].decode("utf-8"))))
    delays_us = [Fraction(r["xs"]) for r in rows]
    assert len(set(delays_us)) == len(rows)
    longest_row = max(rows, key=lambda r: Fraction(r["xs"]))
    longest_us = int(Fraction(longest_row["xs"]))
    assert longest_us == 20 and len(rows) == 11

    def parse_vec(key: str) -> list[int]:
        vals = [int(x) for x in longest_row[key].strip("[]").split()]
        assert len(vals) == m and min(vals) >= 0
        return vals

    cols = ["00_counts", "01_counts", "10_counts", "11_counts", "A_counts", "FSP_counts", "total_counts"]
    n_attempts = int(longest_row["all_shots"])
    assert n_attempts == 5000

    settings = []
    for j, (c00, c01, c10, c11, cA, cFSP, cInit) in enumerate(zip(*(parse_vec(k) for k in cols), strict=True)):
        assert c00 + c01 + c10 + c11 + cA == cInit
        assert cInit + cFSP == n_attempts and cInit > 0
        s_init = Fraction(c01 - c10, cInit)
        s_att = Fraction(c01 - c10, n_attempts)
        settings.append({
            "index": j,
            "phi_rad": phis[j],
            "c00": c00,
            "c01": c01,
            "c10": c10,
            "c11": c11,
            "cA": cA,
            "cFSP": cFSP,
            "initialized": cInit,
            "attempted": n_attempts,
            "signed_diff": c01 - c10,
            "signed_init": float(s_init),
            "signed_attempt": float(s_att),
            "signed_init_frac": f"{s_init.numerator}/{s_init.denominator}",
            "signed_attempt_frac": f"{s_att.numerator}/{s_att.denominator}",
        })

    total_init = sum(s["initialized"] for s in settings)
    total_fsp = sum(s["cFSP"] for s in settings)
    total_attempts = m * n_attempts
    assert total_init == 72_766 and total_fsp == 2_234 and total_attempts == 75_000

    att_fracs = [Fraction(s["c01"] - s["c10"], n_attempts) for s in settings]
    init_fracs = [Fraction(s["c01"] - s["c10"], s["initialized"]) for s in settings]
    hi_att = max(range(m), key=lambda j: att_fracs[j])
    lo_att = min(range(m), key=lambda j: att_fracs[j])
    assert hi_att == 12 and lo_att == 7

    hr_att = (att_fracs[hi_att] - att_fracs[lo_att]) / 2
    hr_init = (max(init_fracs) - min(init_fracs)) / 2
    assert hr_att == Fraction(3961, 5000)
    assert hr_init == Fraction(19_238_431, 23_590_445)

    s12, s7 = settings[12], settings[7]
    other12 = n_attempts - s12["c01"] - s12["c10"]
    other7 = n_attempts - s7["c01"] - s7["c10"]
    observed_B = (2 * s12["c01"] + other12) + (2 * s7["c10"] + other7)
    assert observed_B == 17_922

    hoeffding = {}
    for label, fracs, sizes in (
        ("attempted", att_fracs, [n_attempts] * m),
        ("initialized", init_fracs, [s["initialized"] for s in settings]),
    ):
        errs = [math.sqrt(2.0 * math.log(4.0 * m / 0.01) / sz) for sz in sizes]
        hi = max(range(m), key=lambda j: float(fracs[j]) - errs[j])
        lo = min(range(m), key=lambda j: float(fracs[j]) + errs[j])
        wit = (fracs[hi] - fracs[lo]) / 2
        L99 = float(wit) - 0.5 * (errs[hi] + errs[lo])
        hoeffding[label] = {
            "hi_index": hi,
            "lo_index": lo,
            "half_range_exact": f"{wit.numerator}/{wit.denominator}",
            "half_range": float(wit),
            "err_hi": errs[hi],
            "err_lo": errs[lo],
            "L99": L99,
        }

    # Exact rational mixture thresholds from U(eta, delta) = 250/333 + (83/333)*eta + delta
    eta_0762 = (Fraction(762, 1000) - SMALL_BG_CEILING) / Fraction(83, 333)
    delta_0762 = Fraction(762, 1000) - SMALL_BG_CEILING
    eta_obs = (hr_att - SMALL_BG_CEILING) / Fraction(83, 333)
    delta_obs = hr_att - SMALL_BG_CEILING

    return {
        "n_delays": len(rows),
        "longest_delay_us": longest_us,
        "n_settings": m,
        "attempts_per_setting": n_attempts,
        "total_attempts": total_attempts,
        "total_initialized": total_init,
        "total_fsp": total_fsp,
        "settings": settings,
        "extreme_hi_index": hi_att,
        "extreme_lo_index": lo_att,
        "extreme_hi_signed_count": s12["signed_diff"],
        "extreme_lo_signed_count": s7["signed_diff"],
        "extreme_signed_difference": s12["signed_diff"] - s7["signed_diff"],
        "observed_B": observed_B,
        "half_range_attempted_exact": f"{hr_att.numerator}/{hr_att.denominator}",
        "half_range_attempted": float(hr_att),
        "half_range_initialized_exact": f"{hr_init.numerator}/{hr_init.denominator}",
        "half_range_initialized": float(hr_init),
        "hoeffding_99": hoeffding,
        "mixture_sensitivity": {
            "eta_for_0762_exact": f"{eta_0762.numerator}/{eta_0762.denominator}",
            "eta_for_0762": float(eta_0762),
            "delta_for_0762_exact": f"{delta_0762.numerator}/{delta_0762.denominator}",
            "delta_for_0762": float(delta_0762),
            "eta_for_observed_exact": f"{eta_obs.numerator}/{eta_obs.denominator}",
            "eta_for_observed": float(eta_obs),
            "delta_for_observed_exact": f"{delta_obs.numerator}/{delta_obs.denominator}",
            "delta_for_observed": float(delta_obs),
        },
    }


# ---------------------------------------------------------------------------
# 3. Material scale & explicit 3-row large-background counterexample
# ---------------------------------------------------------------------------
def material_cavity_scales(observed_half_range: Fraction = Fraction(3961, 5000)) -> dict[str, Any]:
    b_cross = crossing_background_quanta(observed_half_range)
    cavities = []
    for name, freq_hz in (("Alice", ALICE_FREQ_HZ), ("Bob", BOB_FREQ_HZ)):
        B_u = MASS_U_HZ / freq_hz
        deficit = Fraction(1, 1) / ((2 * B_u + 1) ** 2)
        assert B_u >= 25 * (10 ** 12)
        assert deficit < Fraction(4, 10 ** 28)
        cavities.append({
            "mode": name,
            "freq_ghz": freq_hz / 1e9,
            "freq_hz": freq_hz,
            "quanta_per_u": float(frac_to_decimal(B_u)),
            "max_deficit_below_unity": float(frac_to_decimal(deficit)),
            "max_deficit_str": f"{frac_to_decimal(deficit):.4e}",
            "below_4e_28": bool(deficit < Fraction(4, 10 ** 28)),
        })
    return {
        "mass_u_hz": float(frac_to_decimal(MASS_U_HZ)),
        "b_cross_quanta": float(b_cross),
        "small_bg_ceiling_exact": f"{SMALL_BG_CEILING.numerator}/{SMALL_BG_CEILING.denominator}",
        "small_bg_ceiling": float(SMALL_BG_CEILING),
        "cavities": cavities,
    }


def large_background_counterexample(eps: float = 1e-3, phi_values: list[float] | None = None) -> dict[str, Any]:
    """Direct matrix verification of the 3-row large-background counterexample."""
    assert 0.0 < eps < 0.25
    if phi_values is None:
        phi_values = [0.0, math.pi / 4.0, math.pi / 2.0, math.pi]

    def build_H(theta: float) -> list[tuple[complex, complex]]:
        c, s = math.cos(theta), math.sin(theta)
        r = math.sqrt(1.0 - 4.0 * eps)
        return [
            (complex(c, 0.0), complex(-s * r, 0.0)),
            (complex(s, 0.0), complex(c * r, 0.0)),
            (0j, complex(2.0 * math.sqrt(eps), 0.0)),
        ]

    H0, H1 = build_H(math.pi / 3.0), build_H(math.pi / 6.0)

    def total_Q(H: list[tuple[complex, complex]]) -> Mat2:
        return (
            (sum(r[0].conjugate() * r[0] for r in H), sum(r[0].conjugate() * r[1] for r in H)),
            (sum(r[1].conjugate() * r[0] for r in H), sum(r[1].conjugate() * r[1] for r in H)),
        )

    Q0, Q1 = total_Q(H0), total_Q(H1)
    q_err = max(
        abs(Q0[0][0] - 1.0), abs(Q0[1][1] - 1.0), abs(Q0[0][1]), abs(Q0[1][0]),
        abs(Q1[0][0] - 1.0), abs(Q1[1][1] - 1.0), abs(Q1[0][1]), abs(Q1[1][0]),
    )
    assert q_err < 1e-13

    e0 = [row_energy(r) for r in H0]
    e1 = [row_energy(r) for r in H1]
    x_exact = (1.0 - 3.0 * eps) / 2.0
    y_exact = (1.0 - eps) / 2.0
    assert abs(e0[0] - x_exact) < 1e-14 and abs(e0[1] - y_exact) < 1e-14
    assert abs(e1[0] - y_exact) < 1e-14 and abs(e1[1] - x_exact) < 1e-14

    pairs = [(a, b) for a in range(3) for b in range(3) if a != b]
    p_table = {
        (a, b): (abs(mat2_det((H0[a], H0[b]))) ** 2 / 2.0, abs(mat2_det((H1[a], H1[b]))) ** 2 / 2.0)
        for a, b in pairs
    }
    assert abs(sum(v[0] for v in p_table.values()) - 1.0) < 1e-14
    assert abs(sum(v[1] for v in p_table.values()) - 1.0) < 1e-14
    mutual_prob_0 = p_table[(0, 1)][0] + p_table[(1, 0)][0]
    mutual_prob_1 = p_table[(0, 1)][1] + p_table[(1, 0)][1]
    assert abs(mutual_prob_0 - (1.0 - 4.0 * eps)) < 1e-14
    assert abs(mutual_prob_1 - (1.0 - 4.0 * eps)) < 1e-14

    rot_m30: Mat2 = (
        (complex(math.cos(-math.pi / 6.0), 0.0), complex(-math.sin(-math.pi / 6.0), 0.0)),
        (complex(math.sin(-math.pi / 6.0), 0.0), complex(math.cos(-math.pi / 6.0), 0.0)),
    )
    transformed_01 = mat2_mul(rot_m30, (H0[0], H0[1]))
    support_err = max(
        abs(transformed_01[0][0] - H1[0][0]), abs(transformed_01[0][1] - H1[0][1]),
        abs(transformed_01[1][0] - H1[1][0]), abs(transformed_01[1][1] - H1[1][1]),
        abs(H0[2][0] - H1[2][0]), abs(H0[2][1] - H1[2][1]),
    )
    assert support_err < 1e-14

    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    Hadamard: Mat2 = ((inv_sqrt2, inv_sqrt2), (inv_sqrt2, -inv_sqrt2))
    Identity: Mat2 = ((1.0, 0.0), (0.0, 1.0))

    readings = []
    max_formula_err = 0.0
    for phi in phi_values:
        psi = (inv_sqrt2, inv_sqrt2 * cmath.exp(1j * phi))
        score_sum = 0.0
        for (a, b), (p0, p1) in p_table.items():
            U = Hadamard if {a, b} == {0, 1} else Identity
            v0 = U[0][0] * math.sqrt(p0) * psi[0] + U[0][1] * math.sqrt(p1) * psi[1]
            v1 = U[1][0] * math.sqrt(p0) * psi[0] + U[1][1] * math.sqrt(p1) * psi[1]
            score_sum += (abs(v0) ** 2 - abs(v1) ** 2)
        expected = (1.0 - 4.0 * eps) * math.cos(phi)
        err = abs(score_sum - expected)
        max_formula_err = max(max_formula_err, err)
        readings.append({"phi": phi, "score": score_sum, "expected": expected, "err": err})

    assert max_formula_err < 1e-14
    return {
        "eps": eps,
        "x_low": x_exact,
        "y_high": y_exact,
        "background_quanta": x_exact / eps,
        "mutual_contact_prob": mutual_prob_0,
        "visibility": 1.0 - 4.0 * eps,
        "total_Q_err": q_err,
        "support_rule_err": support_err,
        "max_formula_err": max_formula_err,
        "readings": readings,
    }


# ---------------------------------------------------------------------------
# 4. Brandl Fig. 18 calibration, calcium optical budget, two-disk & Schug OLS
# ---------------------------------------------------------------------------
def compute_brandl_fig18(digitized_path: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    """Convert Brandl et al. Fig. 18 diamond box geometry into unrounded (ms, contrast)
    coordinates using the supplied PDF axis-calibration parameters.

    Returns (calculated_coords, imported_inputs) so copied experimental metadata stays
    separated under [Model input / derived bound].
    """
    raw = json.loads(digitized_path.read_text(encoding="utf-8"))
    cal = raw["axis_calibration_pdf_pt"]
    box = raw["diamond_rect_pdf_pt"]
    margin = float(raw["glyph_margin_pt"])

    t_of_x = lambda x: (x - cal["x_origin_pt"]) / cal["x_pt_per_ms"]
    v_of_y = lambda y: 0.1 + (cal["y_at_v010_pt"] - y) / cal["y_pt_per_unit_contrast"]

    center_ms = t_of_x(0.5 * (box["left"] + box["right"]))
    center_v = v_of_y(0.5 * (box["top"] + box["bottom"]))
    lower_ms = t_of_x(box["left"] - margin)
    lower_v = v_of_y(box["bottom"] + margin)
    assert lower_ms >= raw["conservative_inputs"]["delay_ms"]
    assert lower_v >= raw["conservative_inputs"]["contrast"]

    calculated = {
        "glyph_center_ms": center_ms,
        "glyph_center_contrast": center_v,
        "lower_edge_ms": lower_ms,
        "lower_edge_contrast": lower_v,
    }
    imported = {
        "source": raw["source"],
        "pdf_sha256": raw["pdf_sha256"],
        "digitized_file": "data/brandl2016_fig18_digitized.json",
        "conservative_delay_ms": raw["conservative_inputs"]["delay_ms"],
        "conservative_contrast": raw["conservative_inputs"]["contrast"],
        "reported_gaussian_decay_ms": raw["reported_gaussian_decay_ms"],
        "reported_gaussian_decay_err_ms": raw["reported_gaussian_decay_err_ms"],
        "max_tick_residual_pt": cal.get("max_tick_residual_pt"),
    }
    return calculated, imported


def calcium_mass_budget(
    t_sec: float,
    contrast: float,
    freq_hz: float = CA40_CONSERVATIVE_FREQ_HZ,
    f_max_hz: float = CA40_CONSERVATIVE_F_MAX_HZ,
) -> dict[str, Any]:
    assert t_sec > 0 and 0.0 < contrast < 1.0 and freq_hz > 0 and f_max_hz > 0
    f_d = Decimal(str(freq_hz))
    t_d = Decimal(str(t_sec))
    v_d = Decimal(str(contrast))
    f_min_hz = (Decimal(2) * f_d * f_d * t_d) / (-v_d.ln())
    mass_u_hz_d = frac_to_decimal(MASS_U_HZ)
    min_mass_u = f_min_hz / mass_u_hz_d
    max_fraction = Decimal(str(f_max_hz)) / f_min_hz
    exponent = float(-2.0 * (freq_hz ** 2) * t_sec / f_max_hz)
    log10_ceiling = exponent / math.log(10.0)
    return {
        "delay_ms": t_sec * 1e3,
        "contrast": contrast,
        "freq_thz": freq_hz / 1e12,
        "f_min_hz": float(f_min_hz),
        "f_min_hz_str": f"{f_min_hz:.5e}",
        "min_mass_u": float(min_mass_u),
        "max_resolved_fraction_at_1e25_hz": float(max_fraction),
        "full_turn_exponent": exponent,
        "full_turn_log10_ceiling": log10_ceiling,
    }


def uniform_delay_window_bound(
    T_sec: float = 0.010,
    freq_hz: float = CA40_CONSERVATIVE_FREQ_HZ,
    delta: float = float(CA40_GAP_CONSERVATIVE),
) -> dict[str, Any]:
    assert T_sec > 0 and freq_hz > 0 and 0 < delta <= 1
    omega = 2.0 * math.pi * freq_hz
    bound = 6.0 / (delta * omega * T_sec)
    return {
        "window_ms": T_sec * 1e3,
        "freq_thz": freq_hz / 1e12,
        "delta": delta,
        "omega_rad_s": omega,
        "bound": bound,
        "conservative_fraction_ceiling": 1.0 / 160.0,
        "passes_1_over_160": bool(bound <= 1.0 / 160.0),
    }


def verify_two_disk_inequalities(x: float, y: float, b: float, theta: float, rho_frac: float = 1.0) -> dict[str, Any]:
    """Evaluate the two-disk inequalities (Theorem 5) for a point z satisfying
    0 <= b <= sqrt((1 - x^2)(1 - y^2)) and |z - b| = rho_frac * (x * y) <= x * y,
    using convention arg(0) = 0 when z = 0.
    """
    assert 0.0 < x <= y <= 1.0
    b_max = math.sqrt((1.0 - x * x) * (1.0 - y * y))
    assert 0.0 <= b <= b_max + 1e-15 and 0.0 <= rho_frac <= 1.0
    z = complex(b, 0.0) + (rho_frac * x * y) * cmath.exp(1j * theta)
    norm_z = abs(z)
    arg_z = 0.0 if norm_z == 0.0 else abs(cmath.phase(z))
    disk_slack = x * y * (1.0 - norm_z ** 2) - (y ** 2 - x ** 2) * abs(z.imag)
    angle_slack = y * math.pi * (1.0 - norm_z) - (y - x) * arg_z
    chord_slack = 3.0 * y * (1.0 - norm_z) - (y - x) * abs(1.0 - z)
    assert disk_slack >= -1e-14 and angle_slack >= -1e-14 and chord_slack >= -1e-14
    return {
        "x": x,
        "y": y,
        "b": b,
        "z_re": z.real,
        "z_im": z.imag,
        "norm_z": norm_z,
        "abs_arg_z": arg_z,
        "disk_slack": disk_slack,
        "angle_slack": angle_slack,
        "chord_slack": chord_slack,
    }


def _inv3x3(M: list[list[float]]) -> list[list[float]]:
    det = (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )
    if abs(det) < 1e-15:
        raise ValueError("Singular 3x3 design matrix")
    return [
        [
            (M[1][1] * M[2][2] - M[1][2] * M[2][1]) / det,
            -(M[0][1] * M[2][2] - M[0][2] * M[2][1]) / det,
            (M[0][1] * M[1][2] - M[0][2] * M[1][1]) / det,
        ],
        [
            -(M[1][0] * M[2][2] - M[1][2] * M[2][0]) / det,
            (M[0][0] * M[2][2] - M[0][2] * M[2][0]) / det,
            -(M[0][0] * M[1][2] - M[0][2] * M[1][0]) / det,
        ],
        [
            (M[1][0] * M[2][1] - M[1][1] * M[2][0]) / det,
            -(M[0][0] * M[2][1] - M[0][1] * M[2][0]) / det,
            (M[0][0] * M[1][1] - M[0][1] * M[1][0]) / det,
        ],
    ]


def compute_schug_fig10_ols(digitized_path: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    """Perform exact 3x3 ordinary least-squares harmonic fits and deterministic
    worst-case L1 pseudoinverse sensitivity bounds from all 49 digitized points
    per scheme in data/schug2014_fig10_digitized.json.
    Returns (calculated_fits, imported_metadata).
    """
    raw = json.loads(digitized_path.read_text(encoding="utf-8"))
    margin = float(raw["digitization_margin_pp"])
    results: dict[str, Any] = {
        "n_settings": len(raw["Lambda"]),
    }
    imported: dict[str, Any] = {
        "source": raw["source"],
        "pdf_sha256": raw["pdf_sha256"],
        "digitized_file": "data/schug2014_fig10_digitized.json",
        "digitization_margin_pp": margin,
        "n_settings": len(raw["Lambda"]),
    }
    assert len(raw["Lambda"]) == 49 and len(raw["V"]) == 49

    # Verify both schemes share matching plotted phases within 0.001 pi
    for a, b in zip(raw["Lambda"], raw["V"]):
        assert abs(a[0] - b[0]) < 0.001

    for key, prefix in (("Lambda", "lambda"), ("V", "v")):
        pts = raw[key]
        n = len(pts)
        X = [[1.0, math.cos(math.pi * ph), math.sin(math.pi * ph)] for ph, _, _ in pts]
        Y = [y for _, y, _ in pts]
        B = [bar + margin for _, _, bar in pts]
        XtX = [[sum(X[k][i] * X[k][j] for k in range(n)) for j in range(3)] for i in range(3)]
        XtX_inv = _inv3x3(XtX)
        pinv = [[sum(XtX_inv[i][m] * X[k][m] for m in range(3)) for k in range(n)] for i in range(3)]
        beta = [sum(pinv[i][k] * Y[k] for k in range(n)) for i in range(3)]
        amp = math.hypot(beta[1], beta[2])
        dc = sum(abs(pinv[1][k]) * B[k] for k in range(n))
        ds = sum(abs(pinv[2][k]) * B[k] for k in range(n))
        radius = math.hypot(dc, ds)
        lo = max(0.0, amp - radius)
        hi = amp + radius
        results[f"{prefix}_constant_pp"] = beta[0]
        results[f"{prefix}_cosine_pp"] = beta[1]
        results[f"{prefix}_sine_pp"] = beta[2]
        results[f"{prefix}_amplitude_pp"] = amp
        results[f"{prefix}_radius_pp"] = radius
        results[f"{prefix}_range_pp"] = [lo, hi]

    results["separated"] = bool(results["lambda_range_pp"][0] > results["v_range_pp"][1])
    assert results["separated"]
    return results, imported


def run_all(data_root: Path) -> dict[str, Any]:
    """Compute the complete structured result bundle with explicit epistemic tags."""
    chou_dir = data_root / "chou2024" if (data_root / "chou2024").is_dir() else data_root
    brandl_path = data_root / "brandl2016_fig18_digitized.json"
    schug_path = data_root / "schug2014_fig10_digitized.json"

    # 1. Boost-phase witnesses & swap-only countermodel
    inv_s2 = 1.0 / math.sqrt(2.0)
    L45: Mat2 = ((inv_s2, inv_s2), (-inv_s2, inv_s2))
    B_ref: Mat2 = ((math.sqrt(2.0), 0j), (0j, math.sqrt(4.0)))
    boost_above = quadrature_boost_collision(B_ref, L45, a=1.0, b=3.0)
    boost_asym_L: Mat2 = ((math.sqrt(0.8), math.sqrt(0.2)), (-math.sqrt(0.2), math.sqrt(0.8)))
    boost_asym = quadrature_boost_collision(B_ref, boost_asym_L, a=1.0, b=3.0)
    threshold_removal = boost_threshold_removal_demo(a=0.4, b=1.2, d_thresh=2.0)
    swap_cmp = swap_vs_deflect_phase_comparison()

    # 2. Chou et al. dataset & first-access / Chernoff statistics
    chou = load_chou_dataset(chou_dir)
    ratio_max = first_access_ratio_bound()
    assert ratio_max < COST_D
    chernoff_bound = chernoff_ordered_pair_tail(SMALL_BG_CEILING, observed_B=chou["observed_B"])
    chernoff_sens = chernoff_ordered_pair_tail(Fraction(762, 1000), observed_B=chou["observed_B"])

    # 3. Material scales & large-background counterexample
    mat = material_cavity_scales(Fraction(3961, 5000))
    counter_eps_1e3 = large_background_counterexample(eps=1e-3)
    counter_eps_1e2 = large_background_counterexample(eps=1e-2)

    # 4. Brandl Fig. 18 coordinate conversion (unrounded propagation), calcium optical budget, window & Schug OLS
    brandl_calc, brandl_meta = compute_brandl_fig18(brandl_path)
    ca_cons = calcium_mass_budget(brandl_meta["conservative_delay_ms"] / 1000.0, brandl_meta["conservative_contrast"], CA40_CONSERVATIVE_FREQ_HZ)
    ca_center = calcium_mass_budget(brandl_calc["glyph_center_ms"] / 1000.0, brandl_calc["glyph_center_contrast"], CA40_CONSERVATIVE_FREQ_HZ)
    ca_edge = calcium_mass_budget(brandl_calc["lower_edge_ms"] / 1000.0, brandl_calc["lower_edge_contrast"], CA40_CONSERVATIVE_FREQ_HZ)
    ca_5ms = calcium_mass_budget(0.005, 0.50, CA40_CONSERVATIVE_FREQ_HZ)
    ca_chwalla_1ms = calcium_mass_budget(0.001, 0.86, CA40_CONSERVATIVE_FREQ_HZ)
    ca_41u_hz = float(frac_to_decimal(Fraction(41, 1) * MASS_U_HZ))
    ca_40_hz = float(frac_to_decimal(Fraction(str(CA40_NEUTRAL_MASS_U)) * MASS_U_HZ))
    assert ca_41u_hz < CA40_CONSERVATIVE_F_MAX_HZ
    window_10ms = uniform_delay_window_bound(0.010, CA40_CONSERVATIVE_FREQ_HZ, float(CA40_GAP_CONSERVATIVE))
    schug_calc, schug_meta = compute_schug_fig10_ols(schug_path)

    bg_curve = [
        {"B": round(b_val, 5), "floor": certificate_floor(round(b_val, 5))}
        for b_val in (
            [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5,
             0.55, 0.59685, 0.65, 0.7, 0.8, 0.9, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0]
        )
    ]
    ca_delay_curve = [
        {
            "delay_ms": d_ms,
            "mass_u_at_v050": calcium_mass_budget(d_ms / 1000.0, 0.50, CA40_CONSERVATIVE_FREQ_HZ)["min_mass_u"],
            "mass_u_at_v086": calcium_mass_budget(d_ms / 1000.0, 0.86, CA40_CONSERVATIVE_FREQ_HZ)["min_mass_u"],
        }
        for d_ms in [0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 12.0, 15.0, 18.0, 20.0]
    ]

    return {
        "[Calculated]": {
            "boost_phase": {
                "quadrature_45deg": boost_above,
                "quadrature_asym_80_20": boost_asym,
                "threshold_removal": threshold_removal,
                "swap_vs_deflect": swap_cmp,
            },
            "cavity_first_access": {
                "ratio_exact_max": f"{ratio_max.numerator}/{ratio_max.denominator}",
                "ratio_exact_max_float": float(ratio_max),
                "cost_c": f"{COST_C.numerator}/{COST_C.denominator}",
                "cost_d": f"{COST_D.numerator}/{COST_D.denominator}",
                "ceiling_exact": f"{SMALL_BG_CEILING.numerator}/{SMALL_BG_CEILING.denominator}",
                "ceiling_float": float(SMALL_BG_CEILING),
            },
            "chou_2024": chou,
            "chernoff_at_ceiling": chernoff_bound,
            "chernoff_at_0762": chernoff_sens,
            "material": mat,
            "large_bg_counterexample": {
                "eps_1e_3": counter_eps_1e3,
                "eps_1e_2": counter_eps_1e2,
            },
            "brandl_2016_converted_coords": brandl_calc,
            "calcium_optical": {
                "ca40_neutral_mass_hz": ca_40_hz,
                "ca41_upper_bound_hz": ca_41u_hz,
                "conservative_9ms_v050": ca_cons,
                "glyph_center_10ms_v052357": ca_center,
                "lower_edge_96876ms_v050289": ca_edge,
                "ceiling_5ms_full_turn": ca_5ms,
                "chwalla_1ms_v086": ca_chwalla_1ms,
                "uniform_window_10ms": window_10ms,
            },
            "schug_2014_ols": schug_calc,
            "curves": {
                "background_floor": bg_curve,
                "calcium_mass_vs_delay": ca_delay_curve,
            },
        },
        "[Model input / derived bound]": {
            "codata_2022_constants": {
                "c_m_s": int(C_LIGHT),
                "h_J_s": str(H_PLANCK),
                "m_u_kg": str(ATOMIC_MASS_UNIT_KG),
            },
            "chou_2024_frequencies_hz": {
                "alice": ALICE_FREQ_HZ,
                "bob": BOB_FREQ_HZ,
                "source": "Chou et al., arXiv:2307.03169 Table I",
            },
            "chou_2024_zenodo": {
                "doi": "10.5281/zenodo.11099521",
                "license": "CC BY 4.0",
                "files": CHOU_DATA_HASHES,
            },
            "brandl_2016_inputs": brandl_meta,
            "schug_2014_inputs": schug_meta,
            "chwalla_2009_1ms": {
                "arxiv_id": "0806.1414",
                "min_contrast_1ms": 0.86,
                "fluorescence_discrimination": ">0.99",
            },
            "bipm_2025_ca40_freq_hz": CA40_BIPM_FREQ_HZ,
            "nist_ca40_neutral_isotope_mass_u": CA40_NEUTRAL_MASS_U,
        },
        "[Assumed]": [
            "Theorem 1 (phase law) assumes universal continuous energy-only row phases with zero-energy normalization chi_t(0) = 1, time-shift composition (with chi_0(E) = 1), complete time calibration chi_t(1) = exp(i kappa t) for all real t, and resolved-map covariance of one deflecting active contact across all SL(2,C) right frames.",
            "Theorem 2 (250/333 cavity ceiling) assumes fixed row groups with low-state background x <= eps/2 and gap eps <= 1e-3 in total rest-frame energy units, exclusive classical contact histories, common qualifying preparation across settings, phase-only input variation (or microscopically covariant second pulse), and a diagonal final score.",
            "Theorem 3 (Chernoff tail bound) assumes mutual independence of all 2n = 10,000 shot scores within every two-setting comparison (pairwise independence of individual scores is strictly weaker and insufficient) and the per-trial expectation ceiling (supplied by Theorem 2 only under common qualifying preparation and covariant readout); the published Zenodo archive supplies aggregate counts without shot order or timestamps, so the statistical comparison is exploratory.",
            "Theorem 5 (18,447.2 u calcium mass floor) assumes stationary ion levels with sharp internal mass shares, the invariant mass-gap identification (y_j - x_j)F = f y_j, scalar updates per exclusive contact label, zero net relative phase from exterior contacts in the chosen reference frame, one multiplicative coherence history, full optical turn resolution in the ensemble step-overlap principal angles arg(z_j), and a history-blind fixed balanced Ramsey analyzer matching the reported graphical contrast.",
            "No observation in this study distinguishes Exchange Physics as a whole from standard quantum mechanics; the physical law selecting clock degrees of freedom, relative phase accumulation, and distinguishable outgoing records remains open.",
        ],
    }
