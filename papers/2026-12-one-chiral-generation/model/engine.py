"""Exact arithmetic reference model for:
'One Chiral Generation and the Mass Wall: Anomaly Cancellation and Mass Freedom
in Five-Switch Exchange Slots' (Jonathan Washburn, 2026).

All five-switch combinatorics, hypercharges, all five perturbative anomaly sums,
whole-multiplet and hypercube stress tests, non-parity counterexamples, exact
rational Fibonacci interval bounds, and Gaussian-integer unimodular shear
enumerations use exact integer or rational arithmetic (`fractions.Fraction`).
High-precision decimal checks use 50-digit `decimal.Decimal` arithmetic.
Concrete Yukawa/Majorana Mass Wall realizations (pure Dirac and Type-I seesaw)
and alternating shear singular values use deterministic `numpy` linear algebra.
"""

from __future__ import annotations

import json
import math
from decimal import Decimal, getcontext
from fractions import Fraction
from typing import Callable, Dict, Iterable, List, Tuple

import numpy as np

getcontext().prec = 50

# =============================================================================
# 1. Five-switch binary state space and exact rational quantum numbers
# =============================================================================

ALL_STATES: Tuple[int, ...] = tuple(range(32))


def bit5(k: int, i: int) -> int:
    """Return bit i (0..4) of 5-bit state k (0..31): c1, c2, c3, w1, w2."""
    if not (0 <= k < 32 and 0 <= i < 5):
        raise ValueError(f"Out of range: k={k}, i={i}")
    return (k >> i) & 1


def bits_tuple(k: int) -> Tuple[int, int, int, int, int]:
    """Return (c1, c2, c3, w1, w2) for state k."""
    return (bit5(k, 0), bit5(k, 1), bit5(k, 2), bit5(k, 3), bit5(k, 4))


def bits_label(k: int) -> str:
    """Human-readable bit pattern c1 c2 c3 | w1 w2."""
    c1, c2, c3, w1, w2 = bits_tuple(k)
    return f"{c1}{c2}{c3}|{w1}{w2}"


def color_count(k: int) -> int:
    """Number of active color switches n_c in {0, 1, 2, 3}."""
    return bit5(k, 0) + bit5(k, 1) + bit5(k, 2)


def weak_count(k: int) -> int:
    """Number of active weak switches n_w in {0, 1, 2}."""
    return bit5(k, 3) + bit5(k, 4)


def popcount(k: int) -> int:
    """Total number of active switches n_c + n_w in {0..5}."""
    return color_count(k) + weak_count(k)


def is_even_parity(k: int) -> bool:
    """Even-parity selection rule: n_c + n_w == 0 (mod 2)."""
    return (popcount(k) % 2) == 0


EVEN_SLOTS: Tuple[int, ...] = tuple(k for k in ALL_STATES if is_even_parity(k))
ODD_SLOTS: Tuple[int, ...] = tuple(k for k in ALL_STATES if not is_even_parity(k))


def half_sign(b: int) -> Fraction:
    """Signed weight s(b) = b - 1/2 in {-1/2, +1/2}."""
    return Fraction(1, 2) if b == 1 else Fraction(-1, 2)


def hypercharge(k: int) -> Fraction:
    """Exact Standard Model weak hypercharge Y in left-handed Weyl basis:
    Y = -(1/3)(s1 + s2 + s3) + (1/2)(s4 + s5) = (1/2) n_w - (1/3) n_c.
    """
    s = [half_sign(bit5(k, i)) for i in range(5)]
    val = Fraction(-1, 3) * (s[0] + s[1] + s[2]) + Fraction(1, 2) * (s[3] + s[4])
    expected = Fraction(3 * weak_count(k) - 2 * color_count(k), 6)
    assert val == expected
    return val


def hypercharge6(k: int) -> int:
    """Exact integer numerator 6Y = 3 n_w - 2 n_c."""
    return 3 * weak_count(k) - 2 * color_count(k)


def weak_isospin_t3(k: int) -> Fraction:
    """Weak isospin third component T_3 = (w1 - w2) / 2."""
    return Fraction(bit5(k, 3) - bit5(k, 4), 2)


def electric_charge(k: int) -> Fraction:
    """Electric charge Q = T_3 + Y."""
    return weak_isospin_t3(k) + hypercharge(k)


def b_minus_l(k: int) -> Fraction:
    """Baryon minus lepton number B - L = 1 - (2/3) n_c = -(2/3)(s1 + s2 + s3)."""
    return Fraction(3 - 2 * color_count(k), 3)


def t3_right(k: int) -> Fraction:
    """Right-handed isospin third component T_{3R} = (n_w - 1) / 2."""
    return Fraction(weak_count(k) - 1, 2)


def is_colored(k: int) -> bool:
    """Color-carrying states (3 or 3-bar): n_c in {1, 2}."""
    return color_count(k) in (1, 2)


def su3_cubic_coeff(k: int) -> int:
    """SU(3)_c^3 anomaly contribution per state: +1 for 3 (n_c=1),
    -1 for 3-bar (n_c=2), 0 for color singlets (n_c in {0, 3}).
    """
    nc = color_count(k)
    if nc == 1:
        return 1
    if nc == 2:
        return -1
    return 0


def color_rep_label(k: int) -> str:
    nc = color_count(k)
    if nc == 1:
        return "3"
    if nc == 2:
        return "3bar"
    return "1"


def weak_rep_label(k: int) -> str:
    return "2" if weak_count(k) == 1 else "1"


def is_weak_doublet(k: int) -> bool:
    """Weak SU(2)_L doublet states: n_w == 1."""
    return weak_count(k) == 1


def multiplet_name(k: int) -> str:
    """Standard Model left-handed Weyl multiplet label for an even-parity slot."""
    if not is_even_parity(k):
        raise ValueError(f"State {k} is odd-parity, not in E_16")
    nc, nw = color_count(k), weak_count(k)
    mapping = {
        (0, 0): "nu_R^c",
        (0, 2): "e_R^c",
        (1, 1): "Q_L",
        (2, 0): "u_R^c",
        (2, 2): "d_R^c",
        (3, 1): "L_L",
    }
    return mapping[(nc, nw)]


def state_record(k: int) -> Dict[str, object]:
    """Full exact dictionary describing one even-parity slot."""
    y = hypercharge(k)
    y6 = hypercharge6(k)
    t3 = weak_isospin_t3(k)
    q = electric_charge(k)
    bl = b_minus_l(k)
    t3r = t3_right(k)
    assert y == t3r + bl / 2
    assert Fraction(y6, 6) == y
    return {
        "index": k,
        "bits": bits_label(k),
        "bits_tuple": list(bits_tuple(k)),
        "n_c": color_count(k),
        "n_w": weak_count(k),
        "color_rep": color_rep_label(k),
        "weak_rep": weak_rep_label(k),
        "multiplet": multiplet_name(k),
        "colored": is_colored(k),
        "weak_doublet": is_weak_doublet(k),
        "su3_cubic_coeff": su3_cubic_coeff(k),
        "T3": str(t3),
        "6Y": y6,
        "Y": str(y),
        "Q": str(q),
        "B_minus_L": str(bl),
        "T3R": str(t3r),
        "(6Y)^3": y6 ** 3,
    }


def multiplet_counts(states: Iterable[int] = EVEN_SLOTS) -> Dict[str, int]:
    """Exact count of states per multiplet."""
    counts = {"Q_L": 0, "u_R^c": 0, "d_R^c": 0, "L_L": 0, "e_R^c": 0, "nu_R^c": 0}
    for k in states:
        counts[multiplet_name(k)] += 1
    return counts


def multiplet_summary_rows() -> List[Dict[str, object]]:
    """Canonical six-row multiplet table matching Theorem 1."""
    order = ["Q_L", "u_R^c", "d_R^c", "L_L", "e_R^c", "nu_R^c"]
    grouped: Dict[str, List[int]] = {m: [] for m in order}
    for k in EVEN_SLOTS:
        grouped[multiplet_name(k)].append(k)
    rows = []
    for m in order:
        ks = grouped[m]
        k0 = ks[0]
        qs = sorted({electric_charge(k) for k in ks}, reverse=True)
        rows.append(
            {
                "multiplet": m,
                "n_c": color_count(k0),
                "n_w": weak_count(k0),
                "color_rep": color_rep_label(k0),
                "weak_rep": weak_rep_label(k0),
                "count": len(ks),
                "6Y": hypercharge6(k0),
                "Y": str(hypercharge(k0)),
                "Q_values": [str(q) for q in qs],
                "B_minus_L": str(b_minus_l(k0)),
            }
        )
    return rows


# =============================================================================
# 2. Exact rational evaluation of all five perturbative anomalies & stress tests
# =============================================================================

def anomaly_sums(
    states: Iterable[int],
    y_fn: Callable[[int], Fraction] = hypercharge,
) -> Dict[str, Fraction]:
    """Compute all five Standard Model perturbative anomaly sums plus B-L checks:
    1. gravitational_Y: sum Y
    2. cubic_Y3:        sum Y^3
    3. mixed_color_Y:   sum_{colored} Y
    4. mixed_weak_Y:    sum_{doublet} Y
    5. cubic_SU3:       sum A_3(s) (+1 for 3, -1 for 3-bar, 0 for singlets)
    (Pure SU(2)_L^3 vanishes identically in SU(2).)
    """
    st = tuple(states)
    a_grav = sum((y_fn(k) for k in st), Fraction(0))
    a_cubic = sum((y_fn(k) ** 3 for k in st), Fraction(0))
    a_color = sum((y_fn(k) for k in st if is_colored(k)), Fraction(0))
    a_weak = sum((y_fn(k) for k in st if is_weak_doublet(k)), Fraction(0))
    a_su3 = Fraction(sum(su3_cubic_coeff(k) for k in st), 1)
    a_bl = sum((b_minus_l(k) for k in st), Fraction(0))
    a_bl3 = sum((b_minus_l(k) ** 3 for k in st), Fraction(0))
    return {
        "gravitational_Y": a_grav,
        "cubic_Y3": a_cubic,
        "mixed_color_Y": a_color,
        "mixed_weak_Y": a_weak,
        "cubic_SU3": a_su3,
        "B_minus_L": a_bl,
        "cubic_B_minus_L3": a_bl3,
    }


SM_FIVE_ANOMALY_KEYS = (
    "gravitational_Y",
    "cubic_Y3",
    "mixed_color_Y",
    "mixed_weak_Y",
    "cubic_SU3",
)


def count_linear_hypercharge(lambda_c: Fraction, lambda_w: Fraction) -> Callable[[int], Fraction]:
    """Zero-offset count-linear charge Y_{lambda_c, lambda_w}(b) = lambda_w * n_w - lambda_c * n_c."""
    def _fn(k: int) -> Fraction:
        return lambda_w * weak_count(k) - lambda_c * color_count(k)
    return _fn


def centered_cartan_hypercharge(lambda_c: Fraction, lambda_w: Fraction) -> Callable[[int], Fraction]:
    """Centered so(10) Cartan plane Y^ctr = -lambda_c*(n_c - 3/2) + lambda_w*(n_w - 1)."""
    def _fn(k: int) -> Fraction:
        return -lambda_c * (color_count(k) - Fraction(3, 2)) + lambda_w * (weak_count(k) - 1)
    return _fn


def closed_form_count_linear_anomalies(lambda_c: Fraction, lambda_w: Fraction) -> Dict[str, Fraction]:
    """Analytic closed-form polynomials for Y = lambda_w * n_w - lambda_c * n_c on E_16."""
    factor = 2 * lambda_w - 3 * lambda_c
    quad = 36 * (lambda_c ** 2) - 24 * lambda_c * lambda_w + 20 * (lambda_w ** 2)
    return {
        "gravitational_Y": 8 * factor,
        "cubic_Y3": factor * quad,
        "mixed_color_Y": 6 * factor,
        "mixed_weak_Y": 4 * factor,
        "cubic_SU3": Fraction(0),
    }


def verify_weight_ratio_sweep() -> List[Dict[str, str]]:
    """Sweep rational lambda_c/lambda_w ratios (fixed lambda_w = 1/2) and verify analytic match."""
    lambda_w = Fraction(1, 2)
    ratios = [
        Fraction(0, 1),
        Fraction(1, 6),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(7, 12),
        Fraction(2, 3),
        Fraction(3, 4),
        Fraction(5, 6),
        Fraction(1, 1),
        Fraction(4, 3),
    ]
    rows = []
    for r in ratios:
        lambda_c = r * lambda_w
        direct = anomaly_sums(EVEN_SLOTS, count_linear_hypercharge(lambda_c, lambda_w))
        analytic = closed_form_count_linear_anomalies(lambda_c, lambda_w)
        for key in SM_FIVE_ANOMALY_KEYS:
            assert direct[key] == analytic[key], f"Mismatch at r={r}, key={key}"
        all_five_zero = all(direct[key] == 0 for key in SM_FIVE_ANOMALY_KEYS)
        assert all_five_zero == (r == Fraction(2, 3))
        rows.append(
            {
                "lambda_c_over_lambda_w": str(r),
                "lambda_c": str(lambda_c),
                "lambda_w": str(lambda_w),
                "gravitational_Y": str(direct["gravitational_Y"]),
                "cubic_Y3": str(direct["cubic_Y3"]),
                "mixed_color_Y": str(direct["mixed_color_Y"]),
                "mixed_weak_Y": str(direct["mixed_weak_Y"]),
                "cubic_SU3": str(direct["cubic_SU3"]),
                "all_five_zero": str(all_five_zero),
            }
        )
    return rows


def verify_free_multiplet_three_planes() -> Dict[str, object]:
    """Verify all three anomaly-cancelling planes in free-multiplet hypercharge space:
      1. s = -t (the count-linear Cartan plane of eq. (7)),
      2. s = +t (u_R^c <-> d_R^c relabelling plane outside count-linear),
      3. q = 0 plane, e.g. (Q, u^c, d^c, L, e^c, nu^c) = (0, 1, -1, 0, 2, -2).
    """
    def _check_plane(q: Fraction, s: Fraction, t: Fraction) -> Dict[str, str]:
        charges = {
            "Q_L": q,
            "u_R^c": -q + t,
            "d_R^c": -q - t,
            "L_L": -3 * q,
            "e_R^c": 3 * q + s,
            "nu_R^c": 3 * q - s,
        }
        res = anomaly_sums(EVEN_SLOTS, lambda k: charges[multiplet_name(k)])
        assert all(res[key] == 0 for key in SM_FIVE_ANOMALY_KEYS)
        return {k: str(v) for k, v in charges.items()}

    # Verify algebraic cubic factorization sum(Y^3) == 18*q*(s^2 - t^2) on an independent grid of (q, s, t)
    for q_v in (Fraction(0), Fraction(1, 6), Fraction(-2, 3), Fraction(5, 4)):
        for s_v in (Fraction(0), Fraction(1, 2), Fraction(-3, 5)):
            for t_v in (Fraction(0), Fraction(-1, 2), Fraction(7, 11)):
                ch = {
                    "Q_L": q_v,
                    "u_R^c": -q_v + t_v,
                    "d_R^c": -q_v - t_v,
                    "L_L": -3 * q_v,
                    "e_R^c": 3 * q_v + s_v,
                    "nu_R^c": 3 * q_v - s_v,
                }
                res_g = anomaly_sums(EVEN_SLOTS, lambda k: ch[multiplet_name(k)])
                assert res_g["gravitational_Y"] == 0
                assert res_g["mixed_color_Y"] == 0
                assert res_g["mixed_weak_Y"] == 0
                assert res_g["cubic_SU3"] == 0
                assert res_g["cubic_Y3"] == 18 * q_v * (s_v ** 2 - t_v ** 2)

    p_sm = _check_plane(Fraction(1, 6), Fraction(1, 2), Fraction(-1, 2))   # s = -t (eq. 7)
    _check_plane(Fraction(2, 5), Fraction(-3, 7), Fraction(3, 7))          # second point on s = -t
    p_relabel = _check_plane(Fraction(1, 6), Fraction(1, 2), Fraction(1, 2))  # s = +t (u^c <-> d^c)
    _check_plane(Fraction(-1, 3), Fraction(4, 9), Fraction(4, 9))          # second point on s = +t
    p_q0 = _check_plane(Fraction(0), Fraction(2), Fraction(1))              # q = 0 plane
    _check_plane(Fraction(0), Fraction(-5, 3), Fraction(2, 7))             # second point on q = 0
    assert p_q0 == {"Q_L": "0", "u_R^c": "1", "d_R^c": "-1", "L_L": "0", "e_R^c": "2", "nu_R^c": "-2"}
    return {
        "plane_s_eq_minus_t_SM": p_sm,
        "plane_s_eq_plus_t_relabelled": p_relabel,
        "plane_q_eq_0_witness": p_q0,
        "all_three_planes_cancel_all_five": True,
    }


def structural_stress_tests() -> Dict[str, object]:
    """Exact stress tests:
    - Whole-multiplet deletions (gauge-representation-preserving; both Q_L and L_L are Witten-odd),
    - Single-slot deletions (hypercube arithmetic residuals),
    - All 80 single-bit parity swaps,
    - Non-parity 16-state subsets (two failing examples + two anomaly-cancelling counterexamples).
    """
    multiplet_order = ("Q_L", "u_R^c", "d_R^c", "L_L", "e_R^c", "nu_R^c")
    whole_deletions: Dict[str, Dict[str, object]] = {}
    for m_name in multiplet_order:
        subset = [k for k in EVEN_SLOTS if multiplet_name(k) != m_name]
        sums = anomaly_sums(subset)
        rem_doublet_states = sum(1 for k in subset if is_weak_doublet(k))
        assert rem_doublet_states % 2 == 0
        rem_doublets = rem_doublet_states // 2
        n_broken = sum(1 for key in SM_FIVE_ANOMALY_KEYS if sums[key] != 0)
        whole_deletions[m_name] = {
            "remaining_slots": len(subset),
            "remaining_su2_doublets": rem_doublets,
            "witten_su2_even": (rem_doublets % 2) == 0,
            "gravitational_Y": str(sums["gravitational_Y"]),
            "cubic_Y3": str(sums["cubic_Y3"]),
            "mixed_color_Y": str(sums["mixed_color_Y"]),
            "mixed_weak_Y": str(sums["mixed_weak_Y"]),
            "cubic_SU3": str(sums["cubic_SU3"]),
            "B_minus_L": str(sums["B_minus_L"]),
            "cubic_B_minus_L3": str(sums["cubic_B_minus_L3"]),
            "sm_anomalies_broken": n_broken,
        }

    # Verify BOTH Q_L (1 doublet) and L_L (3 doublets) are Witten-odd
    assert whole_deletions["Q_L"]["remaining_su2_doublets"] == 1
    assert whole_deletions["Q_L"]["witten_su2_even"] is False
    assert whole_deletions["L_L"]["remaining_su2_doublets"] == 3
    assert whole_deletions["L_L"]["witten_su2_even"] is False

    reps = {
        "Q_L": 9,       # 100|10
        "u_R^c": 3,     # 110|00
        "d_R^c": 27,    # 110|11
        "L_L": 15,      # 111|10
        "e_R^c": 24,    # 000|11
        "nu_R^c": 0,    # 000|00
    }
    single_deletions: Dict[str, Dict[str, object]] = {}
    for m_name, rep_k in reps.items():
        assert multiplet_name(rep_k) == m_name
        subset = [k for k in EVEN_SLOTS if k != rep_k]
        sums = anomaly_sums(subset)
        n_broken = sum(1 for key in SM_FIVE_ANOMALY_KEYS if sums[key] != 0)
        single_deletions[m_name] = {
            "deleted_state": rep_k,
            "deleted_bits": bits_label(rep_k),
            "remaining_slots": len(subset),
            "gravitational_Y": str(sums["gravitational_Y"]),
            "cubic_Y3": str(sums["cubic_Y3"]),
            "mixed_color_Y": str(sums["mixed_color_Y"]),
            "mixed_weak_Y": str(sums["mixed_weak_Y"]),
            "cubic_SU3": str(sums["cubic_SU3"]),
            "B_minus_L": str(sums["B_minus_L"]),
            "cubic_B_minus_L3": str(sums["cubic_B_minus_L3"]),
            "sm_anomalies_broken": n_broken,
        }

    # Verify EVERY one of the 16 x 5 = 80 single-bit parity swaps breaks sum(Y) = 0
    swap_deltas = set()
    for s in EVEN_SLOTS:
        for bit_idx in range(5):
            neighbor = s ^ (1 << bit_idx)
            assert not is_even_parity(neighbor)
            swapped = [neighbor if k == s else k for k in EVEN_SLOTS]
            sums = anomaly_sums(swapped)
            delta_y = sums["gravitational_Y"]
            assert delta_y != 0
            swap_deltas.add(delta_y)
    assert swap_deltas == {
        Fraction(-1, 3),
        Fraction(1, 3),
        Fraction(-1, 2),
        Fraction(1, 2),
    }

    nu_swap_states = [1 if k == 0 else k for k in EVEN_SLOTS]
    nu_swap_sums = anomaly_sums(nu_swap_states)

    fixed_w2_zero = [k for k in ALL_STATES if bit5(k, 4) == 0]
    assert len(fixed_w2_zero) == 16
    fixed_w2_sums = anomaly_sums(fixed_w2_zero)

    low_weight = [k for k in ALL_STATES if popcount(k) <= 2]
    assert len(low_weight) == 16
    low_weight_sums = anomaly_sums(low_weight)

    # Non-parity Counterexample A: E_16 with 000|00 replaced by 111|11
    ce_replace_sterile = [31 if k == 0 else k for k in EVEN_SLOTS]
    assert len(ce_replace_sterile) == 16 and not all(is_even_parity(k) for k in ce_replace_sterile)
    ce_sterile_sums = anomaly_sums(ce_replace_sterile)
    assert all(ce_sterile_sums[key] == 0 for key in SM_FIVE_ANOMALY_KEYS)
    assert ce_sterile_sums["B_minus_L"] == Fraction(-2)

    # Non-parity Counterexample B: closed vector-like union of 8 complementary pairs
    # (all 8 states with n_w = 0 paired with their complements n_w = 2: 1+3+3+1 pairs -> closed SU(3) x SU(2)!)
    ce_comp_pairs = list(range(8)) + [31 - k for k in range(8)]
    assert len(ce_comp_pairs) == 16 and len(set(ce_comp_pairs)) == 16
    assert any(not is_even_parity(k) for k in ce_comp_pairs)
    ce_comp_sums = anomaly_sums(ce_comp_pairs)
    assert all(ce_comp_sums[key] == 0 for key in SM_FIVE_ANOMALY_KEYS)
    assert ce_comp_sums["B_minus_L"] == Fraction(0)

    def _pack(st_list: List[int], sums: Dict[str, Fraction]) -> Dict[str, object]:
        return {
            "remaining_slots": len(st_list),
            "gravitational_Y": str(sums["gravitational_Y"]),
            "cubic_Y3": str(sums["cubic_Y3"]),
            "mixed_color_Y": str(sums["mixed_color_Y"]),
            "mixed_weak_Y": str(sums["mixed_weak_Y"]),
            "cubic_SU3": str(sums["cubic_SU3"]),
            "B_minus_L": str(sums["B_minus_L"]),
        }

    return {
        "whole_multiplet_deletions": whole_deletions,
        "single_slot_deletions": single_deletions,
        "all_80_single_bit_swaps_break_grav": True,
        "single_bit_swap_possible_deltas": sorted(str(x) for x in swap_deltas),
        "nu_R_single_bit_swap_to_10000": _pack(nu_swap_states, nu_swap_sums),
        "fixed_switch_w2_eq_0": _pack(fixed_w2_zero, fixed_w2_sums),
        "low_weight_le_2": _pack(low_weight, low_weight_sums),
        "counterexample_replace_00000_with_11111": _pack(ce_replace_sterile, ce_sterile_sums),
        "counterexample_8_complementary_pairs": _pack(ce_comp_pairs, ce_comp_sums),
    }


# =============================================================================
# 3. Gauge-invariant Mass Wall: bare bilinears, Higgs Yukawas, Dirac & Seesaw
#    neutrinos, constructive Corollary 6 witness, and 1-loop AF bounds
# =============================================================================

def verify_mass_wall_yukawa_freedom() -> Dict[str, object]:
    """Verify:
    1. Exhaustive bare-bilinear singlet test over all 136 unordered pairs in E_16 -> ONLY (nu_R^c, nu_R^c).
    2. Exact hypercharge neutrality of all 4 Higgs Yukawa operators + nu_R^c Majorana term.
    3. Concrete realizations across N_g = 1..5 covering:
       - Quarks and charged leptons (SVD with exact Weyl V_CKM = (U_uL^dag U_dL)*),
       - Pure Dirac neutrinos (M_R = 0, SVD with exact unitary U_PMNS = (U_eL^dag U_nuL)*),
       - Type-I seesaw neutrinos (M_R != 0, full 2N_g x 2N_g symmetric mass matrix via Casas-Ibarra,
         checking exact zero upper-left block, active-block near-unitarity, and full 2N_g SVD light/heavy masses),
       - Constructive Corollary 6 realizability (arbitrary target spectra & unitary V_CKM),
       - Five perturbative anomaly sums and Witten SU(2)_L doublet parity on the 16*N_g fermion representation.
    4. One-loop asymptotic freedom bounds: SU(3)_c (N_g <= 8) and SU(2)_L with 1 Higgs (N_g <= 5).
    """
    # 1. Exhaustive bare bilinear check over all 136 unordered pairs in E_16
    singlet_pairs: List[Tuple[int, int]] = []
    total_pairs = 0
    for i, k1 in enumerate(EVEN_SLOTS):
        for k2 in EVEN_SLOTS[i:]:
            total_pairs += 1
            y_ok = (hypercharge(k1) + hypercharge(k2)) == 0
            c1, c2 = color_rep_label(k1), color_rep_label(k2)
            c_ok = (c1 == "1" and c2 == "1") or ({c1, c2} == {"3", "3bar"})
            w1, w2 = weak_rep_label(k1), weak_rep_label(k2)
            w_ok = (w1 == "1" and w2 == "1") or (
                w1 == "2" and w2 == "2" and (weak_isospin_t3(k1) + weak_isospin_t3(k2)) == 0
            )
            if y_ok and c_ok and w_ok:
                singlet_pairs.append((k1, k2))
    assert total_pairs == 136
    assert singlet_pairs == [(0, 0)]

    # 2. Higgs doublet H ~ (1, 2, +1/2), H_tilde ~ (1, 2, -1/2) Yukawa neutrality
    y_H = Fraction(1, 2)
    y_Htilde = Fraction(-1, 2)
    yukawa_ops = {
        "Q_L H u_R^c": hypercharge(9) + y_H + hypercharge(3),
        "Q_L H_tilde d_R^c": hypercharge(17) + y_Htilde + hypercharge(27),
        "L_L H_tilde e_R^c": hypercharge(23) + y_Htilde + hypercharge(24),
        "L_L H nu_R^c": hypercharge(15) + y_H + hypercharge(0),
        "nu_R^c nu_R^c": hypercharge(0) + hypercharge(0),
    }
    for op_name, y_sum in yukawa_ops.items():
        assert y_sum == 0, f"Yukawa operator {op_name} not hypercharge neutral: {y_sum}"

    # 3. Concrete Yukawa / Majorana profiles across N_g = 1..5 (Dirac + Type-I seesaw)
    rng = np.random.default_rng(20261223)
    v_ew = 246.22  # GeV
    profiles: List[Dict[str, object]] = []

    for n_gen in (1, 2, 3, 4, 5):
        Yu = (rng.standard_normal((n_gen, n_gen)) + 1j * rng.standard_normal((n_gen, n_gen))) * 0.5
        Yd = (rng.standard_normal((n_gen, n_gen)) + 1j * rng.standard_normal((n_gen, n_gen))) * 0.05
        Ye = (rng.standard_normal((n_gen, n_gen)) + 1j * rng.standard_normal((n_gen, n_gen))) * 0.01
        Ynu_dirac = (rng.standard_normal((n_gen, n_gen)) + 1j * rng.standard_normal((n_gen, n_gen))) * 1e-12

        Uu, su, _ = np.linalg.svd(Yu)
        Ud, sd, _ = np.linalg.svd(Yd)
        Ue, se, _ = np.linalg.svd(Ye)
        Unu, snu_dirac, _ = np.linalg.svd(Ynu_dirac)

        # Left-handed Weyl convention (eq. 8): f_L = U_fL^* f'_L => V_CKM = (U_uL^dag U_dL)^*
        V_ckm = (Uu.conj().T @ Ud).conj()
        U_pmns_dirac = (Ue.conj().T @ Unu).conj()
        assert np.allclose(V_ckm.conj().T @ V_ckm, np.eye(n_gen), atol=1e-12)
        assert np.allclose(U_pmns_dirac.conj().T @ U_pmns_dirac, np.eye(n_gen), atol=1e-12)

        # Verify constructive Corollary 6 realizability with INDEPENDENT target spectra and unitaries:
        # draw fresh strictly distinct target masses & Haar-like unitaries from an independent RNG stream,
        # construct Y_f, run fresh SVDs, and verify direct recovery of target masses, |V_CKM|, |U_PMNS|, and J_CP.
        rng_cor6 = np.random.default_rng(20261224 + n_gen)

        def _haar_unitary(dim: int) -> np.ndarray:
            Z = rng_cor6.standard_normal((dim, dim)) + 1j * rng_cor6.standard_normal((dim, dim))
            Q, R_mat = np.linalg.qr(Z)
            phases = np.diag(R_mat) / np.abs(np.diag(R_mat))
            return Q * phases

        target_mu = np.array([1.7 * (k + 1) ** 1.4 for k in range(n_gen)][::-1], dtype=float)
        target_md = np.array([0.45 * (k + 1) ** 1.3 for k in range(n_gen)][::-1], dtype=float)
        target_me = np.array([0.12 * (k + 1) ** 1.5 for k in range(n_gen)][::-1], dtype=float)
        target_mnu_d = np.array([1.5e-11 * (k + 1) ** 1.2 for k in range(n_gen)][::-1], dtype=float)
        target_V = _haar_unitary(n_gen)
        target_U = _haar_unitary(n_gen)

        Yu_con = (math.sqrt(2.0) / v_ew) * np.diag(target_mu)
        Yd_con = (math.sqrt(2.0) / v_ew) * (target_V.conj() @ np.diag(target_md))
        Ye_con = (math.sqrt(2.0) / v_ew) * np.diag(target_me)
        Ynu_con = (math.sqrt(2.0) / v_ew) * (target_U.conj() @ np.diag(target_mnu_d))

        Uu_c, su_c, _ = np.linalg.svd(Yu_con)
        Ud_c, sd_c, _ = np.linalg.svd(Yd_con)
        Ue_c, se_c, _ = np.linalg.svd(Ye_con)
        Unu_c, snu_c, _ = np.linalg.svd(Ynu_con)

        assert np.allclose((v_ew / math.sqrt(2.0)) * su_c, target_mu, rtol=1e-12)
        assert np.allclose((v_ew / math.sqrt(2.0)) * sd_c, target_md, rtol=1e-12)
        assert np.allclose((v_ew / math.sqrt(2.0)) * se_c, target_me, rtol=1e-12)
        assert np.allclose((v_ew / math.sqrt(2.0)) * snu_c, target_mnu_d, rtol=1e-12)

        V_rec = (Uu_c.conj().T @ Ud_c).conj()
        U_rec = (Ue_c.conj().T @ Unu_c).conj()
        assert np.allclose(np.abs(V_rec), np.abs(target_V), atol=1e-12)
        assert np.allclose(np.abs(U_rec), np.abs(target_U), atol=1e-12)

        # Verify ALL rephasing-invariant phases (every quartet V_ij V_00 / (V_i0 V_0j)) for all N_g = 1..5:
        def _assert_same_up_to_diagonal_phases(M_rec: np.ndarray, M_tgt: np.ndarray, atol: float = 1e-11) -> None:
            ratio = M_rec / M_tgt
            assert np.allclose(np.abs(ratio), 1.0, atol=atol)
            for i in range(M_rec.shape[0]):
                for j in range(M_rec.shape[1]):
                    quartet = ratio[i, j] * ratio[0, 0] * np.conj(ratio[i, 0]) * np.conj(ratio[0, j])
                    assert abs(quartet - 1.0) < atol

        _assert_same_up_to_diagonal_phases(V_rec, target_V)
        _assert_same_up_to_diagonal_phases(U_rec, target_U)
        if n_gen >= 2:
            j_target_v = float(np.imag(target_V[0, 0] * target_V[1, 1] * np.conj(target_V[0, 1]) * np.conj(target_V[1, 0])))
            j_rec_v = float(np.imag(V_rec[0, 0] * V_rec[1, 1] * np.conj(V_rec[0, 1]) * np.conj(V_rec[1, 0])))
            j_target_u = float(np.imag(target_U[0, 0] * target_U[1, 1] * np.conj(target_U[0, 1]) * np.conj(target_U[1, 0])))
            j_rec_u = float(np.imag(U_rec[0, 0] * U_rec[1, 1] * np.conj(U_rec[0, 1]) * np.conj(U_rec[1, 0])))
            assert abs(j_rec_v - j_target_v) < 1e-12
            assert abs(j_rec_u - j_target_u) < 1e-12

        # Full 2N_g x 2N_g Type-I seesaw neutrino mass matrix via Casas-Ibarra parametrization
        target_m_light = np.array([1e-11 * (k + 1) for k in range(n_gen)], dtype=float)
        target_M_heavy = np.array([1e11 * (k + 1) for k in range(n_gen)], dtype=float)
        D_nu = np.diag(target_m_light)
        D_R = np.diag(target_M_heavy)
        U_R = _haar_unitary(n_gen)
        # General non-diagonal symmetric M_R = U_R^* D_R U_R^dag with real orthogonal R (R R^T = I)
        MR_gen = U_R.conj() @ D_R @ U_R.conj().T
        assert np.allclose(MR_gen, MR_gen.T, atol=1e-6)
        R_orth, _ = np.linalg.qr(rng_cor6.standard_normal((n_gen, n_gen)))
        assert np.allclose(R_orth @ R_orth.T, np.eye(n_gen), atol=1e-12)
        m_D_gen = 1j * (target_U.conj() @ np.sqrt(D_nu) @ R_orth @ np.sqrt(D_R) @ U_R.conj().T)
        m_eff_gen = -m_D_gen @ np.linalg.inv(MR_gen) @ m_D_gen.T
        assert np.allclose(m_eff_gen, target_U.conj() @ D_nu @ target_U.conj().T, rtol=1e-10, atol=1e-24)

        # Diagonal-M_R physical-scale 2N_g x 2N_g seesaw spectrum check (||m_D M_R^{-1}|| << 1):
        MR = D_R.astype(complex)
        m_D = 1j * (U_pmns_dirac.conj() @ np.sqrt(D_nu) @ np.sqrt(D_R))
        assert float(np.linalg.norm(m_D @ np.linalg.inv(MR), ord=2)) < 1e-10
        m_eff = -m_D @ np.linalg.inv(MR) @ m_D.T
        assert np.allclose(m_eff, U_pmns_dirac.conj() @ D_nu @ U_pmns_dirac.conj().T, rtol=1e-11, atol=1e-24)
        M_nu_full = np.block([[np.zeros((n_gen, n_gen), dtype=complex), m_D], [m_D.T, MR]])
        assert np.allclose(M_nu_full, M_nu_full.T, atol=1e-12)
        assert np.allclose(M_nu_full[:n_gen, :n_gen], 0.0, atol=0.0)
        # Heavy eigenvalues from SVD(M_nu_full) and light eigenvalues from SVD(M_nu_full^{-1}) avoid dynamic-range loss:
        s_heavy_full = np.sort(np.linalg.svd(M_nu_full, compute_uv=False))[n_gen:]
        s_light_full = np.sort(1.0 / np.linalg.svd(np.linalg.inv(M_nu_full), compute_uv=False)[:n_gen])
        assert np.allclose(s_heavy_full, target_M_heavy, rtol=1e-10)
        assert np.allclose(s_light_full, target_m_light, rtol=1e-10)

        # Moderate-scale direct 2N_g SVD check verifying O(max(D_nu)/min(D_R)) mass accuracy,
        # active-block non-unitarity, AND direct recovery of target U_PMNS in the active block:
        D_nu_mod = np.diag(np.array([1e-3 * (k + 1) for k in range(n_gen)], dtype=float))
        D_R_mod = np.diag(np.array([1e4 * (k + 1) for k in range(n_gen)], dtype=float))
        m_D_mod = 1j * (U_pmns_dirac.conj() @ np.sqrt(D_nu_mod) @ np.sqrt(D_R_mod))
        M_nu_mod = np.block([[np.zeros((n_gen, n_gen), dtype=complex), m_D_mod], [m_D_mod.T, D_R_mod.astype(complex)]])
        U_tak_L, s_mod, _ = np.linalg.svd(M_nu_mod)
        s_mod_asc = s_mod[::-1]
        seesaw_eps = float(np.max(np.diag(D_nu_mod)) / np.min(np.diag(D_R_mod)))
        assert np.allclose(s_mod_asc[:n_gen], np.diag(D_nu_mod), rtol=2.0 * seesaw_eps)
        assert np.allclose(s_mod_asc[n_gen:], np.diag(D_R_mod), rtol=2.0 * seesaw_eps)
        U_active = U_tak_L[:n_gen, ::-1][:, :n_gen]
        non_unitarity = float(np.linalg.norm(U_active @ U_active.conj().T - np.eye(n_gen)))
        assert non_unitarity < 2.0 * math.sqrt(n_gen) * seesaw_eps
        # Compare active mixing block U_active^* against target U_pmns_dirac (up to per-column Majorana phases):
        U_act_pmns = U_active.conj()
        col_overlaps = np.sum(U_pmns_dirac.conj() * U_act_pmns, axis=0)
        col_phases = col_overlaps / np.abs(col_overlaps)
        U_act_aligned = U_act_pmns * np.conj(col_phases)
        assert float(np.linalg.norm(U_act_aligned - U_pmns_dirac)) < 2.0 * math.sqrt(n_gen) * seesaw_eps

        # Exact-light-mass seesaw strengthening from Corollary 6: mu^2 = d*(D + d) yields exact light masses D_nu_mod:
        m_D_exact = 1j * (U_pmns_dirac.conj() @ np.sqrt(D_nu_mod @ (D_R_mod + D_nu_mod)))
        M_nu_exact = np.block([[np.zeros((n_gen, n_gen), dtype=complex), m_D_exact], [m_D_exact.T, D_R_mod.astype(complex)]])
        s_exact_asc = np.sort(np.linalg.svd(M_nu_exact, compute_uv=False))
        assert np.allclose(s_exact_asc[:n_gen], np.diag(D_nu_mod), rtol=1e-10)
        assert np.allclose(s_exact_asc[n_gen:], np.diag(D_R_mod + D_nu_mod), rtol=1e-10)

        if n_gen >= 2:
            jarlskog = float(np.imag(V_ckm[0, 0] * V_ckm[1, 1] * np.conj(V_ckm[0, 1]) * np.conj(V_ckm[1, 0])))
            if n_gen == 2:
                assert abs(jarlskog) < 1e-14
            else:
                assert abs(jarlskog) > 1e-6
        else:
            jarlskog = 0.0

        # Anomaly sums and Witten SU(2) doublet parity depend solely on the 16*N_g fermion representation
        replicated_slots = list(EVEN_SLOTS) * n_gen
        sums = anomaly_sums(replicated_slots)
        assert all(sums[key] == 0 for key in SM_FIVE_ANOMALY_KEYS)
        doublet_states = sum(1 for k in replicated_slots if is_weak_doublet(k))
        assert doublet_states % 2 == 0
        doublet_count = doublet_states // 2
        witten_even = (doublet_count % 2) == 0
        assert witten_even

        profiles.append(
            {
                "N_g": n_gen,
                "total_slots": len(replicated_slots),
                "su2_doublet_count": doublet_count,
                "witten_su2_even": witten_even,
                "all_five_anomalies_zero": True,
                "up_quark_masses_GeV": [round(float(x * v_ew / math.sqrt(2.0)), 6) for x in su],
                "charged_lepton_masses_GeV": [round(float(x * v_ew / math.sqrt(2.0)), 6) for x in se],
                "dirac_neutrino_masses_eV": [round(float(x * v_ew / math.sqrt(2.0) * 1e9), 6) for x in snu_dirac],
                "seesaw_light_masses_GeV_scaled_check": [round(float(x), 8) for x in s_mod_asc[:n_gen]],
                "seesaw_active_non_unitarity": round(non_unitarity, 10),
                "jarlskog_J": round(jarlskog, 8),
                "majorana_MR_symmetric": bool(np.allclose(MR, MR.T)),
            }
        )

    # 4. Exact 1-loop asymptotic freedom bounds: SU(3)_c (N_g <= 8) and SU(2)_L w/ 1 Higgs (N_g <= 5)
    su3_af_allowed = [n for n in range(1, 15) if Fraction(11, 1) - Fraction(4, 3) * n > 0]
    su2_af_allowed = [n for n in range(1, 15) if Fraction(43, 6) - Fraction(4, 3) * n > 0]
    assert su3_af_allowed == list(range(1, 9))
    assert su2_af_allowed == list(range(1, 6))

    return {
        "total_unordered_bare_bilinears_tested": total_pairs,
        "gauge_singlet_bare_bilinears": [bits_label(a) + "*" + bits_label(b) for a, b in singlet_pairs],
        "yukawa_hypercharge_sums": {k: str(v) for k, v in yukawa_ops.items()},
        "asymptotic_freedom_1loop": {
            "SU3_max_Ng": max(su3_af_allowed),
            "SU2_1Higgs_max_Ng": max(su2_af_allowed),
        },
        "profiles": profiles,
    }


# =============================================================================
# 4. Exact Gaussian-integer SL(2, Z[i]) shear spectrum, alternating phi^n
#    products, Eisenstein gap, and Z[sqrt(-2)] norm-8 witness
# =============================================================================

def _gaussian_ints_with_norm_le(max_sq: int) -> List[Tuple[int, int, int]]:
    bound = math.isqrt(max_sq)
    out = []
    for m in range(-bound, bound + 1):
        for n in range(-bound, bound + 1):
            sq = m * m + n * n
            if sq <= max_sq:
                out.append((m, n, sq))
    return out


def _gmul(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _gsub(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] - b[0], a[1] - b[1])


def enumerate_gaussian_unimodular_spectrum(max_frob_sq: int = 8) -> Dict[str, object]:
    """Exhaustively enumerate all 2x2 Gaussian-integer matrices with
    ||M||_F^2 <= max_frob_sq and |det M| = 1 (and det M = 1 subgroup SL(2, Z[i])),
    verify Z-only subcounts, alternating shear singular values sigma_max(A_n) = phi^n,
    the Eisenstein Z[omega] norm-8 gap, and the Z[sqrt(-2)] norm-8 witness.
    """
    by_norm: Dict[int, List[Tuple[int, int]]] = {k: [] for k in range(max_frob_sq + 1)}
    for m, n, sq in _gaussian_ints_with_norm_le(max_frob_sq):
        by_norm[sq].append((m, n))

    unit_det_counts: Dict[int, int] = {k: 0 for k in range(max_frob_sq + 1)}
    sl2_counts: Dict[int, int] = {k: 0 for k in range(max_frob_sq + 1)}
    z_only_sl2_counts: Dict[int, int] = {k: 0 for k in range(max_frob_sq + 1)}
    sl2_witnesses: Dict[int, List[List[str]]] = {}

    def _fmt_g(z: Tuple[int, int]) -> str:
        r, im = z
        if im == 0:
            return str(r)
        if r == 0:
            if im == 1:
                return "i"
            if im == -1:
                return "-i"
            return f"{im}i"
        sign = "+" if im > 0 else "-"
        im_abs = abs(im)
        im_str = "i" if im_abs == 1 else f"{im_abs}i"
        return f"{r}{sign}{im_str}"

    for n00 in range(max_frob_sq + 1):
        if not by_norm[n00]:
            continue
        for n01 in range(max_frob_sq - n00 + 1):
            if not by_norm[n01]:
                continue
            for n10 in range(max_frob_sq - n00 - n01 + 1):
                if not by_norm[n10]:
                    continue
                for n11 in range(max_frob_sq - n00 - n01 - n10 + 1):
                    if not by_norm[n11]:
                        continue
                    frob_sq = n00 + n01 + n10 + n11
                    for a in by_norm[n00]:
                        for d in by_norm[n11]:
                            ad = _gmul(a, d)
                            for b in by_norm[n01]:
                                for c in by_norm[n10]:
                                    det = _gsub(ad, _gmul(b, c))
                                    det_sq = det[0] * det[0] + det[1] * det[1]
                                    if det_sq == 1:
                                        unit_det_counts[frob_sq] += 1
                                        if det == (1, 0):
                                            sl2_counts[frob_sq] += 1
                                            if a[1] == 0 and b[1] == 0 and c[1] == 0 and d[1] == 0:
                                                z_only_sl2_counts[frob_sq] += 1
                                            if frob_sq not in sl2_witnesses:
                                                sl2_witnesses[frob_sq] = [
                                                    [_fmt_g(a), _fmt_g(b)],
                                                    [_fmt_g(c), _fmt_g(d)],
                                                ]

    assert unit_det_counts[0] == 0 and unit_det_counts[1] == 0
    assert unit_det_counts[2] == 32 and sl2_counts[2] == 8 and z_only_sl2_counts[2] == 4
    assert unit_det_counts[3] == 256 and sl2_counts[3] == 64 and z_only_sl2_counts[3] == 16
    if max_frob_sq >= 8:
        assert unit_det_counts[8] == 0 and sl2_counts[8] == 0 and z_only_sl2_counts[8] == 0

    # Verify S = [[1,1],[0,1]], S*S^H = [[2,1],[1,1]], and alternating products A_n = S S^H S ...
    S = np.array([[1.0, 1.0], [0.0, 1.0]])
    SSH = S @ S.T
    assert np.allclose(SSH, np.array([[2.0, 1.0], [1.0, 1.0]]))
    phi_f = (1.0 + math.sqrt(5.0)) / 2.0
    alternating_svs = []
    An = np.eye(2)
    for n in range(1, 9):
        An = An @ (S if (n % 2 == 1) else S.T)
        smax = float(np.linalg.svd(An, compute_uv=False)[0])
        assert abs(smax - (phi_f ** n)) < 1e-11
        alternating_svs.append({"n": n, "sigma_max": round(smax, 10), "phi_n": round(phi_f ** n, 10)})

    # Ring-dependence of P = 3 (||M||_F^2 = 8):
    # 1. Fails over Z[sqrt(-2)]: M = [[1, 2 + sqrt(-2)], [0, 1]] has det=1 and ||M||_F^2 = 1 + (4+2) + 0 + 1 = 8!
    z_sqrt_m2 = 2.0 + 1j * math.sqrt(2.0)
    M_sqrt_m2 = np.array([[1.0 + 0j, z_sqrt_m2], [0j, 1.0 + 0j]])
    assert abs(np.linalg.det(M_sqrt_m2) - 1.0) < 1e-14
    assert abs(float(np.sum(np.abs(M_sqrt_m2) ** 2)) - 8.0) < 1e-14

    # 2. Holds over Eisenstein integers Z[omega] (norms a^2 - a*b + b^2 in {0,1,3,4,7} <= 8)
    eis_by_norm: Dict[int, List[Tuple[int, int]]] = {k: [] for k in range(9)}
    for a in range(-4, 5):
        for b in range(-4, 5):
            nm = a * a - a * b + b * b
            if nm <= 8:
                eis_by_norm[nm].append((a, b))
    eis_norm8_count = 0
    # Multiply in Z[omega] where omega = exp(2*pi*i/3), omega^2 = -omega - 1, norm = a^2 - ab + b^2:
    # (a + b*w)(c + d*w) = (ac - bd) + (ad + bc - bd)*w
    def _enorm(x: Tuple[int, int]) -> int:
        return x[0] * x[0] - x[0] * x[1] + x[1] * x[1]

    def _emul(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
        prod = (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])
        return prod

    assert _enorm(_emul((2, 1), (1, 2))) == _enorm((2, 1)) * _enorm((1, 2))
    for n00 in (0, 1, 3, 4, 7):
        for n01 in (0, 1, 3, 4, 7):
            for n10 in (0, 1, 3, 4, 7):
                n11 = 8 - n00 - n01 - n10
                if n11 not in (0, 1, 3, 4, 7):
                    continue
                for a in eis_by_norm[n00]:
                    for d in eis_by_norm[n11]:
                        ad = _emul(a, d)
                        for b in eis_by_norm[n01]:
                            for c in eis_by_norm[n10]:
                                bc = _emul(b, c)
                                dt = (ad[0] - bc[0], ad[1] - bc[1])
                                if dt[0] * dt[0] - dt[0] * dt[1] + dt[1] * dt[1] == 1:
                                    eis_norm8_count += 1
    assert eis_norm8_count == 0

    spectrum = []
    for k in range(2, max_frob_sq + 1):
        price = Fraction(k - 2, 2)
        kd = Decimal(k)
        x_val = (kd + (kd * kd - Decimal(4)).sqrt()) / Decimal(2)
        sigma_val = x_val.sqrt()
        spectrum.append(
            {
                "frob_sq": k,
                "price": str(price),
                "price_float": float(price),
                "unit_det_count": unit_det_counts[k],
                "sl2_count": sl2_counts[k],
                "sl2_Z_count": z_only_sl2_counts[k],
                "x_max_sq_singular": f"{x_val:.12f}",
                "sigma_max": f"{sigma_val:.12f}",
                "witness": sl2_witnesses.get(k),
            }
        )

    phi = (Decimal(1) + Decimal(5).sqrt()) / Decimal(2)
    phi_sq = phi * phi
    j_phi_sq = (phi_sq + Decimal(1) / phi_sq) / Decimal(2) - Decimal(1)
    assert abs(j_phi_sq - Decimal("0.5")) < Decimal("1e-45")

    return {
        "max_frob_sq": max_frob_sq,
        "minimum_nonzero_price": "1/2",
        "phi": f"{phi:.15f}",
        "phi_squared": f"{phi_sq:.15f}",
        "J_of_phi_squared": f"{j_phi_sq:.15f}",
        "SS_adjoint_norm_sq": 7,
        "SS_adjoint_matrix": [[2, 1], [1, 1]],
        "alternating_shear_singular_values": alternating_svs,
        "p3_gap_ring_dependence": {
            "Z_count": z_only_sl2_counts.get(8, 0),
            "Z_i_count": sl2_counts.get(8, 0),
            "Z_omega_eisenstein_count": eis_norm8_count,
            "Z_sqrt_minus2_attained": True,
            "Z_sqrt_minus2_witness": [["1", "2+sqrt(-2)"], ["0", "1"]],
        },
        "spectrum": spectrum,
    }


# =============================================================================
# 5. PDG 2024 charged-lepton ratios vs. bare integer phi^n ladders
#    (Exact rational Fibonacci intervals + 50-digit Decimal + 1-loop QED/Yukawa)
# =============================================================================

# Provenance: [Model input / derived bound]
# S. Navas et al. (Particle Data Group), Phys. Rev. D 110, 030001 (2024).
PDG_2024_LEPTONS = {
    "citation": "S. Navas et al. (Particle Data Group), Phys. Rev. D 110, 030001 (2024)",
    "m_e_MeV": Decimal("0.51099895000"),
    "m_e_err_MeV": Decimal("0.00000000015"),
    "m_mu_MeV": Decimal("105.6583755"),
    "m_mu_err_MeV": Decimal("0.0000023"),
    "m_tau_MeV": Decimal("1776.93"),
    "m_tau_err_MeV": Decimal("0.09"),
    # Optional CODATA 2022 cross-check value (not used as primary input; primary m_mu/m_e is propagated directly from PDG 2024 masses)
    "m_mu_over_m_e_codata2022": Decimal("206.7682827"),
    "m_mu_over_m_e_codata2022_err": Decimal("0.0000046"),
    "m_tau_2022_MeV": Decimal("1776.86"),
    "m_tau_2022_err_MeV": Decimal("0.12"),
    "N_nu_Z_width": Decimal("2.9963"),
    "N_nu_Z_width_err": Decimal("0.0074"),
    "alpha_em_inv_0": Decimal("137.035999"),
    "v_higgs_GeV": Decimal("246.22"),
}

SQRT5_RAT_LO = Fraction(223606, 100000)
SQRT5_RAT_HI = Fraction(223607, 100000)
assert SQRT5_RAT_LO ** 2 < 5 < SQRT5_RAT_HI ** 2
PHI_RAT_LO = (1 + SQRT5_RAT_LO) / 2
PHI_RAT_HI = (1 + SQRT5_RAT_HI) / 2


def fibonacci_pair(n: int) -> Tuple[int, int]:
    """Return (F_n, F_{n-1}) for n >= 1 with F_0 = 0, F_1 = 1, F_2 = 1."""
    if n < 1:
        raise ValueError("n must be >= 1")
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return (b, a)


def phi_power_rational_interval(n: int) -> Tuple[Fraction, Fraction]:
    """Exact rational lower and upper bounds on phi^n = F_n * phi + F_{n-1}."""
    fn, fn1 = fibonacci_pair(n)
    return (fn * PHI_RAT_LO + fn1, fn * PHI_RAT_HI + fn1)


def phi_power_decimal(n: int) -> Decimal:
    """50-digit Decimal evaluation of phi^n = F_n * phi + F_{n-1}."""
    phi = (Decimal(1) + Decimal(5).sqrt()) / Decimal(2)
    fn, fn1 = fibonacci_pair(n)
    return Decimal(fn) * phi + Decimal(fn1)


def lepton_ladder_falsification() -> Dict[str, object]:
    """Compare PDG 2024 charged-lepton ratios against bare integer powers phi^n."""
    phi = (Decimal(1) + Decimal(5).sqrt()) / Decimal(2)
    ln_phi = phi.ln()

    me = PDG_2024_LEPTONS["m_e_MeV"]
    me_err = PDG_2024_LEPTONS["m_e_err_MeV"]
    mmu = PDG_2024_LEPTONS["m_mu_MeV"]
    mmu_err = PDG_2024_LEPTONS["m_mu_err_MeV"]
    mtau = PDG_2024_LEPTONS["m_tau_MeV"]
    mtau_err = PDG_2024_LEPTONS["m_tau_err_MeV"]

    def _ratio_with_err(num: Decimal, num_e: Decimal, den: Decimal, den_e: Decimal) -> Tuple[Decimal, Decimal]:
        r = num / den
        rel_sq = (num_e / num) ** 2 + (den_e / den) ** 2
        return r, r * rel_sq.sqrt()

    r_tau_mu, e_tau_mu = _ratio_with_err(mtau, mtau_err, mmu, mmu_err)
    r_mu_e, e_mu_e = _ratio_with_err(mmu, mmu_err, me, me_err)
    r_tau_e, e_tau_e = _ratio_with_err(mtau, mtau_err, me, me_err)

    r_tau_mu_2022, e_tau_mu_2022 = _ratio_with_err(
        PDG_2024_LEPTONS["m_tau_2022_MeV"],
        PDG_2024_LEPTONS["m_tau_2022_err_MeV"],
        mmu,
        mmu_err,
    )

    def _analyze_ratio(name: str, val: Decimal, err: Decimal) -> Dict[str, object]:
        log_phi_val = val.ln() / ln_phi
        log_phi_err = (err / val) / ln_phi
        n_low = int(math.floor(float(log_phi_val)))
        n_high = n_low + 1
        p_low = phi_power_decimal(n_low)
        p_high = phi_power_decimal(n_high)

        rat_lo_low, rat_hi_low = phi_power_rational_interval(n_low)
        rat_lo_high, rat_hi_high = phi_power_rational_interval(n_high)
        val_rat = Fraction(str(round(val, 9)))
        err_rat = Fraction(str(round(err, 9)))
        assert rat_hi_low < val_rat - 3 * err_rat
        assert val_rat + 3 * err_rat < rat_lo_high

        diff_low = val - p_low
        diff_high = p_high - val
        if diff_low <= diff_high:
            nearest_n, nearest_p = n_low, p_low
        else:
            nearest_n, nearest_p = n_high, p_high

        signed_vs_rung_pct = ((val - nearest_p) / nearest_p) * Decimal(100)
        signed_vs_meas_pct = ((nearest_p - val) / val) * Decimal(100)
        sigma_gap = abs(nearest_p - val) / err
        fn_low, fn1_low = fibonacci_pair(n_low)
        fn_high, fn1_high = fibonacci_pair(n_high)

        return {
            "name": name,
            "measured": f"{val:.7f}",
            "uncertainty": f"{err:.7f}",
            "log_phi": f"{log_phi_val:.6f}",
            "log_phi_err": f"{log_phi_err:.6f}",
            "n_low": n_low,
            "phi_low_formula": f"{fn_low}*phi + {fn1_low}",
            "phi_low": f"{p_low:.6f}",
            "phi_low_rat_interval": [f"{float(rat_lo_low):.6f}", f"{float(rat_hi_low):.6f}"],
            "n_high": n_high,
            "phi_high_formula": f"{fn_high}*phi + {fn1_high}",
            "phi_high": f"{p_high:.6f}",
            "phi_high_rat_interval": [f"{float(rat_lo_high):.6f}", f"{float(rat_hi_high):.6f}"],
            "nearest_n": nearest_n,
            "nearest_phi": f"{nearest_p:.6f}",
            "abs_gap": f"{abs(nearest_p - val):.6f}",
            "signed_gap_vs_rung_pct": f"{signed_vs_rung_pct:+.3f}",
            "signed_gap_vs_measured_pct": f"{signed_vs_meas_pct:+.3f}",
            "sigma_deviation": f"{sigma_gap:.1f}",
        }

    tau_mu = _analyze_ratio("m_tau / m_mu", r_tau_mu, e_tau_mu)
    mu_e = _analyze_ratio("m_mu / m_e", r_mu_e, e_mu_e)
    tau_e = _analyze_ratio("m_tau / m_e", r_tau_e, e_tau_e)
    tau_mu_2022 = _analyze_ratio("m_tau / m_mu (PDG 2022)", r_tau_mu_2022, e_tau_mu_2022)

    # Exact rational Taylor proof for Proposition 10: delta = 0.064
    d_rat = Fraction(64, 1000)
    exp_neg_d_rat_lb = 1 - d_rat + (d_rat ** 2) / 2 - (d_rat ** 3) / 6
    assert exp_neg_d_rat_lb == Fraction(5496119, 5859375)
    phi6_rat_lo, _ = phi_power_rational_interval(6)
    lhs_rat_lb = phi6_rat_lo * exp_neg_d_rat_lb
    mid_rat = Fraction(168315, 10000)
    rhs_16sigma_dec = r_tau_mu + Decimal(16) * e_tau_mu
    assert float(lhs_rat_lb) > float(mid_rat) > float(rhs_16sigma_dec)

    phi6 = phi_power_decimal(6)
    delta_needed = (phi6 / r_tau_mu).ln()
    phi6_shifted_exact = phi6 * Decimal("-0.064").exp()
    sigma_at_0064 = (phi6_shifted_exact - r_tau_mu) / e_tau_mu
    assert phi6_shifted_exact > Decimal("16.8315") > rhs_16sigma_dec

    # [Estimated] Leading one-loop QED & high-scale Yukawa running shifts across all ratios
    alpha_em = 1.0 / float(PDG_2024_LEPTONS["alpha_em_inv_0"])
    qed_tau_mu_pct = (3.0 * alpha_em / (2.0 * math.pi)) * math.log(float(r_tau_mu)) * 100.0
    qed_mu_e_pct = (3.0 * alpha_em / (2.0 * math.pi)) * math.log(float(r_mu_e)) * 100.0
    qed_tau_e_pct = (3.0 * alpha_em / (2.0 * math.pi)) * math.log(float(r_tau_e)) * 100.0
    qed_tau_e_shifted_val = float(r_tau_e) * (1.0 + qed_tau_e_pct / 100.0)
    phi17_f = float(phi_power_decimal(17))
    qed_tau_e_shifted_gap_pct = ((qed_tau_e_shifted_val - phi17_f) / phi17_f) * 100.0
    ratio_gap_to_qed = (float(delta_needed) * 100.0) / qed_tau_mu_pct
    y_tau = math.sqrt(2.0) * (float(mtau) / 1000.0) / float(PDG_2024_LEPTONS["v_higgs_GeV"])
    y_mu = math.sqrt(2.0) * (float(mmu) / 1000.0) / float(PDG_2024_LEPTONS["v_higgs_GeV"])
    ln_mpl_mz = math.log(1.22089e19 / 91.1876)
    yukawa_1loop_shift_pct = (3.0 / (32.0 * math.pi ** 2)) * (y_tau ** 2 - y_mu ** 2) * ln_mpl_mz * 100.0

    return {
        "provenance": "[Model input / derived bound]",
        "citation": PDG_2024_LEPTONS["citation"],
        "ratios": {
            "m_tau_over_m_mu": tau_mu,
            "m_mu_over_m_e": mu_e,
            "m_tau_over_m_e": tau_e,
            "m_tau_over_m_mu_pdg2022": tau_mu_2022,
        },
        "m_mu_over_m_e_codata2022": f"{PDG_2024_LEPTONS['m_mu_over_m_e_codata2022']:.7f} +/- {PDG_2024_LEPTONS['m_mu_over_m_e_codata2022_err']:.7f}",
        "running_obstruction": {
            "phi6": f"{phi6:.6f}",
            "delta_needed_exact": f"{delta_needed:.6f}",
            "delta_needed_pct": f"{delta_needed * 100:.3f}",
            "delta_bound_tested": "0.064",
            "exp_neg_0064_rational_lb": str(exp_neg_d_rat_lb),
            "phi6_times_exp_minus_0064_rat_lb": f"{float(lhs_rat_lb):.6f}",
            "phi6_times_exp_minus_0064": f"{phi6_shifted_exact:.6f}",
            "intermediate_bound": "16.8315",
            "pdg2024_plus_16sigma": f"{rhs_16sigma_dec:.6f}",
            "excess_over_pdg2024_sigma": f"{sigma_at_0064:.1f}",
        },
        "one_loop_running_estimates": {
            "provenance": "[Estimated]",
            "qed_tau_mu_shift_pct": f"{qed_tau_mu_pct:.3f}",
            "qed_mu_e_shift_pct": f"{qed_mu_e_pct:.3f}",
            "qed_tau_e_shift_pct": f"{qed_tau_e_pct:.3f}",
            "qed_tau_e_shifted_value": f"{qed_tau_e_shifted_val:.1f}",
            "qed_tau_e_shifted_gap_pct": f"{qed_tau_e_shifted_gap_pct:+.2f}",
            "qed_tau_mu_common_scale_gap_pct": f"{((float(r_tau_mu) * (1.0 + qed_tau_mu_pct / 100.0) - float(phi6)) / float(phi6)) * 100.0:+.2f}",
            "qed_mu_e_common_scale_gap_pct": f"{((float(r_mu_e) * (1.0 + qed_mu_e_pct / 100.0) - float(phi_power_decimal(11))) / float(phi_power_decimal(11))) * 100.0:+.2f}",
            "tau_mu_gap_over_qed_factor": f"{ratio_gap_to_qed:.2f}",
            "yukawa_1loop_MPl_to_MZ_shift_pct": f"{yukawa_1loop_shift_pct:.5f}",
        },
    }


# =============================================================================
# 6. Build complete verified summary and 60 reference fixtures
# =============================================================================

def build_full_verification_bundle() -> Dict[str, object]:
    """Compute every verified output from scratch with explicit provenance tags."""
    slots_table = [state_record(k) for k in EVEN_SLOTS]
    m_counts = multiplet_counts(EVEN_SLOTS)
    m_summary = multiplet_summary_rows()
    anoms = anomaly_sums(EVEN_SLOTS)
    assert len(EVEN_SLOTS) == 16
    assert m_counts == {"Q_L": 6, "u_R^c": 3, "d_R^c": 3, "L_L": 2, "e_R^c": 1, "nu_R^c": 1}
    for key in SM_FIVE_ANOMALY_KEYS + ("B_minus_L", "cubic_B_minus_L3"):
        assert anoms[key] == 0

    centered_checks = []
    for c_num, c_den, w_num, w_den in [(1, 3, 1, 2), (1, 1, 0, 1), (0, 1, 1, 1), (2, 5, 7, 3), (-3, 4, 5, 6)]:
        lc, lw = Fraction(c_num, c_den), Fraction(w_num, w_den)
        cs = anomaly_sums(EVEN_SLOTS, centered_cartan_hypercharge(lc, lw))
        for key in SM_FIVE_ANOMALY_KEYS:
            assert cs[key] == 0
        nu_val = centered_cartan_hypercharge(lc, lw)(0)
        assert nu_val == Fraction(3, 2) * lc - lw
        centered_checks.append(
            {
                "lambda_c": str(lc),
                "lambda_w": str(lw),
                "Y_ctr_at_00000": str(nu_val),
                "all_five_anomalies_zero": True,
            }
        )

    sweep = verify_weight_ratio_sweep()
    three_planes = verify_free_multiplet_three_planes()
    stress = structural_stress_tests()
    mass_wall = verify_mass_wall_yukawa_freedom()
    gauss_spec = enumerate_gaussian_unimodular_spectrum(max_frob_sq=8)
    leptons = lepton_ladder_falsification()

    return {
        "meta": {
            "paper": "One Chiral Generation and the Mass Wall",
            "author": "Jonathan Washburn",
            "date": "2026-12-23",
        },
        "even_slots": {
            "provenance": "[Calculated]",
            "total_5bit_states": 32,
            "even_parity_count": len(EVEN_SLOTS),
            "odd_parity_count": len(ODD_SLOTS),
            "multiplet_counts": m_counts,
            "multiplet_summary": m_summary,
            "rows": slots_table,
            "anomalies": {k: str(v) for k, v in anoms.items()},
            "integer_sum_6Y": sum(hypercharge6(k) for k in EVEN_SLOTS),
            "integer_sum_6Y_cubed": sum(hypercharge6(k) ** 3 for k in EVEN_SLOTS),
            "integer_sum_6Y_colored": sum(hypercharge6(k) for k in EVEN_SLOTS if is_colored(k)),
            "integer_sum_6Y_doublet": sum(hypercharge6(k) for k in EVEN_SLOTS if is_weak_doublet(k)),
            "integer_sum_SU3_cubic": sum(su3_cubic_coeff(k) for k in EVEN_SLOTS),
        },
        "weight_ratio_uniqueness": {
            "provenance": "[Calculated]",
            "count_linear_sweep": sweep,
            "centered_cartan_plane_checks": centered_checks,
            "free_multiplet_three_planes": three_planes,
        },
        "stress_tests": {
            "provenance": "[Calculated]",
            **stress,
        },
        "mass_wall": {
            "provenance": "[Calculated]",
            **mass_wall,
        },
        "gaussian_shear": {
            "provenance": "[Calculated]",
            **gauss_spec,
        },
        "lepton_ladder_falsification": leptons,
    }


def build_fixtures(bundle: Dict[str, object]) -> List[Dict[str, object]]:
    """Generate 60 deterministic input-to-output reference fixtures."""
    fixtures: List[Dict[str, object]] = []

    # F01..F16: 16 even-parity slots
    for idx, row in enumerate(bundle["even_slots"]["rows"], start=1):
        fixtures.append(
            {
                "id": f"F{idx:02d}",
                "category": "even_slot",
                "provenance": "[Calculated]",
                "input": {"state_index": row["index"], "bits": row["bits"]},
                "expected": {
                    "n_c": row["n_c"],
                    "n_w": row["n_w"],
                    "color_rep": row["color_rep"],
                    "weak_rep": row["weak_rep"],
                    "multiplet": row["multiplet"],
                    "6Y": row["6Y"],
                    "Y": row["Y"],
                    "T3": row["T3"],
                    "Q": row["Q"],
                    "(6Y)^3": row["(6Y)^3"],
                    "su3_cubic_coeff": row["su3_cubic_coeff"],
                },
            }
        )

    # F17..F23: multiplet counts and all 5 anomaly totals + B-L
    fixtures.append(
        {
            "id": "F17",
            "category": "generation_count",
            "provenance": "[Calculated]",
            "input": {"bit_width": 5, "parity": "even"},
            "expected": {
                "total_states": 32,
                "even_count": 16,
                "multiplet_counts": bundle["even_slots"]["multiplet_counts"],
            },
        }
    )
    for fid, key, int_key in [
        ("F18", "gravitational_Y", "integer_sum_6Y"),
        ("F19", "cubic_Y3", "integer_sum_6Y_cubed"),
        ("F20", "mixed_color_Y", "integer_sum_6Y_colored"),
        ("F21", "mixed_weak_Y", "integer_sum_6Y_doublet"),
        ("F22", "cubic_SU3", "integer_sum_SU3_cubic"),
    ]:
        fixtures.append(
            {
                "id": fid,
                "category": "anomaly_cancellation",
                "provenance": "[Calculated]",
                "input": {"subset": "E_16", "anomaly": key},
                "expected": {
                    "rational_sum": bundle["even_slots"]["anomalies"][key],
                    "integer_sum": bundle["even_slots"][int_key],
                },
            }
        )
    fixtures.append(
        {
            "id": "F23",
            "category": "anomaly_cancellation",
            "provenance": "[Calculated]",
            "input": {"subset": "E_16", "anomaly": "B_minus_L_and_cubed"},
            "expected": {
                "B_minus_L": bundle["even_slots"]["anomalies"]["B_minus_L"],
                "cubic_B_minus_L3": bundle["even_slots"]["anomalies"]["cubic_B_minus_L3"],
            },
        }
    )

    # F24..F29: 6 whole-multiplet deletions
    for offset, m_name in enumerate(("Q_L", "u_R^c", "d_R^c", "L_L", "e_R^c", "nu_R^c")):
        d = bundle["stress_tests"]["whole_multiplet_deletions"][m_name]
        fixtures.append(
            {
                "id": f"F{24 + offset:02d}",
                "category": "whole_multiplet_deletion",
                "provenance": "[Calculated]",
                "input": {"delete_whole_multiplet": m_name},
                "expected": d,
            }
        )

    # F30..F40: single-slot deletions, parity swap, non-parity subsets & counterexamples
    for offset, m_name in enumerate(("Q_L", "u_R^c", "d_R^c", "L_L", "e_R^c", "nu_R^c")):
        d = bundle["stress_tests"]["single_slot_deletions"][m_name]
        fixtures.append(
            {
                "id": f"F{30 + offset:02d}",
                "category": "single_slot_residual",
                "provenance": "[Calculated]",
                "input": {"delete_single_slot": m_name, "state_index": d["deleted_state"]},
                "expected": d,
            }
        )
    fixtures.append(
        {
            "id": "F36",
            "category": "parity_stress_test",
            "provenance": "[Calculated]",
            "input": {"mutation": "swap_nu_R_00000_to_10000"},
            "expected": bundle["stress_tests"]["nu_R_single_bit_swap_to_10000"],
        }
    )
    fixtures.append(
        {
            "id": "F37",
            "category": "non_parity_subset",
            "provenance": "[Calculated]",
            "input": {"subset": "fixed_w2_eq_0"},
            "expected": bundle["stress_tests"]["fixed_switch_w2_eq_0"],
        }
    )
    fixtures.append(
        {
            "id": "F38",
            "category": "non_parity_subset",
            "provenance": "[Calculated]",
            "input": {"subset": "low_weight_le_2"},
            "expected": bundle["stress_tests"]["low_weight_le_2"],
        }
    )
    fixtures.append(
        {
            "id": "F39",
            "category": "non_parity_counterexample",
            "provenance": "[Calculated]",
            "input": {"subset": "E16_replace_00000_with_11111"},
            "expected": bundle["stress_tests"]["counterexample_replace_00000_with_11111"],
        }
    )
    fixtures.append(
        {
            "id": "F40",
            "category": "non_parity_counterexample",
            "provenance": "[Calculated]",
            "input": {"subset": "8_complementary_pairs"},
            "expected": bundle["stress_tests"]["counterexample_8_complementary_pairs"],
        }
    )

    # F41..F46: weight-ratio sweep
    sweep_map = {r["lambda_c_over_lambda_w"]: r for r in bundle["weight_ratio_uniqueness"]["count_linear_sweep"]}
    for offset, r_str in enumerate(("0", "1/3", "1/2", "2/3", "1", "4/3")):
        row = sweep_map[r_str]
        fixtures.append(
            {
                "id": f"F{41 + offset:02d}",
                "category": "weight_ratio_sweep",
                "provenance": "[Calculated]",
                "input": {"lambda_c_over_lambda_w": r_str, "lambda_w": "1/2"},
                "expected": {
                    "gravitational_Y": row["gravitational_Y"],
                    "cubic_Y3": row["cubic_Y3"],
                    "mixed_color_Y": row["mixed_color_Y"],
                    "mixed_weak_Y": row["mixed_weak_Y"],
                    "cubic_SU3": row["cubic_SU3"],
                    "all_five_zero": row["all_five_zero"] == "True",
                },
            }
        )

    # F47..F48: Yukawa/Majorana Mass Wall + AF bounds
    fixtures.append(
        {
            "id": "F47",
            "category": "mass_wall_bare_bilinears",
            "provenance": "[Calculated]",
            "input": {"unordered_pairs_in_E16": 136},
            "expected": {
                "gauge_singlet_bare_bilinears": bundle["mass_wall"]["gauge_singlet_bare_bilinears"],
                "yukawa_hypercharge_sums": bundle["mass_wall"]["yukawa_hypercharge_sums"],
                "asymptotic_freedom_1loop": bundle["mass_wall"]["asymptotic_freedom_1loop"],
            },
        }
    )
    fixtures.append(
        {
            "id": "F48",
            "category": "mass_wall_yukawa_Ng3",
            "provenance": "[Calculated]",
            "input": {"N_g": 3, "higgs_doublet": "(1, 2, +1/2)"},
            "expected": bundle["mass_wall"]["profiles"][2],
        }
    )

    # F49..F55: Gaussian-integer spectrum, alternating shears, and ring dependence of P=3 gap
    spec_map = {s["frob_sq"]: s for s in bundle["gaussian_shear"]["spectrum"]}
    for offset, k in enumerate((2, 3, 6, 7, 8)):
        s = spec_map[k]
        fixtures.append(
            {
                "id": f"F{49 + offset:02d}",
                "category": "gaussian_shear_spectrum",
                "provenance": "[Calculated]",
                "input": {"frob_sq": k},
                "expected": {
                    "price": s["price"],
                    "unit_det_count": s["unit_det_count"],
                    "sl2_count": s["sl2_count"],
                    "sl2_Z_count": s["sl2_Z_count"],
                    "x_max_sq_singular": s["x_max_sq_singular"],
                    "sigma_max": s["sigma_max"],
                },
            }
        )
    fixtures.append(
        {
            "id": "F54",
            "category": "p3_gap_ring_dependence",
            "provenance": "[Calculated]",
            "input": {"frob_sq": 8, "rings": ["Z", "Z[i]", "Z[omega]", "Z[sqrt(-2)]"]},
            "expected": bundle["gaussian_shear"]["p3_gap_ring_dependence"],
        }
    )
    fixtures.append(
        {
            "id": "F55",
            "category": "alternating_shear_ladder",
            "provenance": "[Calculated]",
            "input": {"product": "S S^dag S ... (n=1..8)"},
            "expected": bundle["gaussian_shear"]["alternating_shear_singular_values"],
        }
    )

    # F56..F60: PDG 2024 lepton-ratio vs phi^n falsification
    lep = bundle["lepton_ladder_falsification"]
    for offset, rkey in enumerate(("m_tau_over_m_mu", "m_mu_over_m_e", "m_tau_over_m_e", "m_tau_over_m_mu_pdg2022")):
        r = lep["ratios"][rkey]
        fixtures.append(
            {
                "id": f"F{56 + offset:02d}",
                "category": "lepton_ladder_falsification",
                "provenance": "[Model input / derived bound]",
                "input": {"ratio": r["name"]},
                "expected": {
                    "measured": r["measured"],
                    "uncertainty": r["uncertainty"],
                    "n_low": r["n_low"],
                    "phi_low": r["phi_low"],
                    "n_high": r["n_high"],
                    "phi_high": r["phi_high"],
                    "nearest_n": r["nearest_n"],
                    "signed_gap_vs_rung_pct": r["signed_gap_vs_rung_pct"],
                    "signed_gap_vs_measured_pct": r["signed_gap_vs_measured_pct"],
                    "sigma_deviation": r["sigma_deviation"],
                },
            }
        )
    fixtures.append(
        {
            "id": "F60",
            "category": "running_obstruction",
            "provenance": "[Model input / derived bound]",
            "input": {"bare_uv_ratio": "phi^6", "delta_tested": "0.064"},
            "expected": lep["running_obstruction"],
        }
    )

    assert len(fixtures) == 60
    return fixtures


def run_self_tests(bundle: Dict[str, object], fixtures: List[Dict[str, object]]) -> str:
    """Run explicit assertion suite printing expected values BEFORE each assertion."""
    lines: List[str] = [
        "# Exact Verification Test Log: One Chiral Generation and the Mass Wall",
        "# Provenance tags: [Calculated], [Model input / derived bound], [Estimated]",
        "",
    ]
    passed = 0

    def check(label: str, expected_desc: str, cond: bool, observed_desc: str) -> None:
        nonlocal passed
        lines.append(f"TEST {label}")
        lines.append(f"  expected: {expected_desc}")
        lines.append(f"  observed: {observed_desc}")
        assert cond, f"FAILED {label}: expected {expected_desc}, got {observed_desc}"
        lines.append("  status:   PASS")
        passed += 1

    es = bundle["even_slots"]
    check(
        "T01 [Calculated] Even-parity slot count",
        "16 even-parity slots out of 32 total 5-bit states",
        es["total_5bit_states"] == 32 and es["even_parity_count"] == 16 and es["odd_parity_count"] == 16,
        f"total={es['total_5bit_states']}, even={es['even_parity_count']}, odd={es['odd_parity_count']}",
    )
    check(
        "T02 [Calculated] Standard Model multiplet multiplicities",
        "{Q_L: 6, u_R^c: 3, d_R^c: 3, L_L: 2, e_R^c: 1, nu_R^c: 1}",
        es["multiplet_counts"] == {"Q_L": 6, "u_R^c": 3, "d_R^c": 3, "L_L": 2, "e_R^c": 1, "nu_R^c": 1},
        str(es["multiplet_counts"]),
    )
    check(
        "T03 [Calculated] All five perturbative anomaly sums vanish on E_16",
        "grav=0, cubic_Y3=0, mixed_color=0, mixed_weak=0, cubic_SU3=0",
        all(es["anomalies"][k] == "0" for k in SM_FIVE_ANOMALY_KEYS)
        and es["integer_sum_6Y"] == 0
        and es["integer_sum_6Y_cubed"] == 0
        and es["integer_sum_6Y_colored"] == 0
        and es["integer_sum_6Y_doublet"] == 0
        and es["integer_sum_SU3_cubic"] == 0,
        str({k: es["anomalies"][k] for k in SM_FIVE_ANOMALY_KEYS}),
    )
    check(
        "T04 [Calculated] Count-linear lambda_c/lambda_w uniqueness",
        "only lambda_c/lambda_w = 2/3 cancels all five anomaly conditions across 10 rational ratios",
        [r["lambda_c_over_lambda_w"] for r in bundle["weight_ratio_uniqueness"]["count_linear_sweep"] if r["all_five_zero"] == "True"] == ["2/3"],
        str([r["lambda_c_over_lambda_w"] for r in bundle["weight_ratio_uniqueness"]["count_linear_sweep"] if r["all_five_zero"] == "True"]),
    )
    check(
        "T05 [Calculated] Three anomaly-cancelling planes in free-multiplet hypercharge space",
        "s=-t (eq. 7), s=+t (u^c <-> d^c relabelling), and q=0 all cancel all 5 conditions",
        all(c["all_five_anomalies_zero"] for c in bundle["weight_ratio_uniqueness"]["centered_cartan_plane_checks"])
        and bundle["weight_ratio_uniqueness"]["free_multiplet_three_planes"]["all_three_planes_cancel_all_five"] is True,
        str(bundle["weight_ratio_uniqueness"]["free_multiplet_three_planes"]["plane_q_eq_0_witness"]),
    )
    wd = bundle["stress_tests"]["whole_multiplet_deletions"]
    check(
        "T06 [Calculated] Whole-multiplet deletions (both Q_L and L_L are Witten-odd)",
        "Q_L: 5 broken + Witten odd (1 dbl); u_R^c/d_R^c: 4; L_L: 3 + Witten odd (3 dbl); e_R^c: 2; nu_R^c: 0 SM (B-L=-1)",
        wd["Q_L"]["sm_anomalies_broken"] == 5
        and wd["Q_L"]["witten_su2_even"] is False
        and wd["u_R^c"]["sm_anomalies_broken"] == 4
        and wd["d_R^c"]["sm_anomalies_broken"] == 4
        and wd["L_L"]["sm_anomalies_broken"] == 3
        and wd["L_L"]["witten_su2_even"] is False
        and wd["e_R^c"]["sm_anomalies_broken"] == 2
        and wd["nu_R^c"]["sm_anomalies_broken"] == 0
        and wd["nu_R^c"]["B_minus_L"] == "-1",
        str({k: (v["sm_anomalies_broken"], v["witten_su2_even"], v["B_minus_L"]) for k, v in wd.items()}),
    )
    sd = bundle["stress_tests"]["single_slot_deletions"]
    check(
        "T07 [Calculated] Single-slot hypercube residuals",
        "Q_L: 5, u_R^c/d_R^c: 4, L_L: 3, e_R^c: 2, nu_R^c: 0 SM",
        sd["Q_L"]["sm_anomalies_broken"] == 5
        and sd["u_R^c"]["sm_anomalies_broken"] == 4
        and sd["d_R^c"]["sm_anomalies_broken"] == 4
        and sd["L_L"]["sm_anomalies_broken"] == 3
        and sd["e_R^c"]["sm_anomalies_broken"] == 2
        and sd["nu_R^c"]["sm_anomalies_broken"] == 0,
        str({k: v["sm_anomalies_broken"] for k, v in sd.items()}),
    )
    check(
        "T08 [Calculated] All 80 single-bit parity swaps break sum(Y) = 0",
        "deltas == {-1/2, -1/3, 1/3, 1/2}",
        bundle["stress_tests"]["all_80_single_bit_swaps_break_grav"] is True
        and set(bundle["stress_tests"]["single_bit_swap_possible_deltas"]) == {"-1/2", "-1/3", "1/3", "1/2"},
        str(bundle["stress_tests"]["single_bit_swap_possible_deltas"]),
    )
    st = bundle["stress_tests"]
    check(
        "T09 [Calculated] Non-parity subsets: two failing examples & two anomaly-cancelling counterexamples",
        "w2=0 and wt<=2 fail; replace 000|00->111|11 and 8 comp pairs cancel all 5 SM sums",
        st["fixed_switch_w2_eq_0"]["gravitational_Y"] == "-4"
        and st["low_weight_le_2"]["cubic_Y3"] == "5/18"
        and st["low_weight_le_2"]["cubic_SU3"] == "6"
        and all(st["counterexample_replace_00000_with_11111"][k] == "0" for k in SM_FIVE_ANOMALY_KEYS)
        and st["counterexample_replace_00000_with_11111"]["B_minus_L"] == "-2"
        and all(st["counterexample_8_complementary_pairs"][k] == "0" for k in SM_FIVE_ANOMALY_KEYS),
        f"w2=0 grav={st['fixed_switch_w2_eq_0']['gravitational_Y']}, wt<=2 SU3^3={st['low_weight_le_2']['cubic_SU3']}, CE1 B-L={st['counterexample_replace_00000_with_11111']['B_minus_L']}",
    )
    mw = bundle["mass_wall"]
    check(
        "T10 [Calculated] Gauge-invariant bare bilinears, Higgs Yukawa neutrality & 1-loop AF bounds",
        "1 of 136 bare bilinears singlet; 5 Yukawa/Majorana Y=0; SU(3) N_g<=8, SU(2)+1H N_g<=5",
        mw["total_unordered_bare_bilinears_tested"] == 136
        and mw["gauge_singlet_bare_bilinears"] == ["000|00*000|00"]
        and all(v == "0" for v in mw["yukawa_hypercharge_sums"].values())
        and mw["asymptotic_freedom_1loop"] == {"SU3_max_Ng": 8, "SU2_1Higgs_max_Ng": 5},
        f"singlets={mw['gauge_singlet_bare_bilinears']}, af={mw['asymptotic_freedom_1loop']}",
    )
    check(
        "T11 [Calculated] Yukawa/Dirac/Type-I seesaw realizations across N_g = 1..5",
        "all 5 profiles satisfy 5 anomalies + Witten even + Dirac PMNS + 2N_g seesaw diagonalization; J_CP=0 at N_g=2, J_CP!=0 at N_g=3",
        len(mw["profiles"]) == 5
        and all(
            p["all_five_anomalies_zero"]
            and p["witten_su2_even"]
            and p["majorana_MR_symmetric"]
            and p["seesaw_active_non_unitarity"] < 1e-5
            for p in mw["profiles"]
        )
        and abs(mw["profiles"][1]["jarlskog_J"]) == 0.0
        and abs(mw["profiles"][2]["jarlskog_J"]) > 0.0,
        f"N_g=2 J={mw['profiles'][1]['jarlskog_J']}, N_g=3 J={mw['profiles'][2]['jarlskog_J']}, seesaw_nonu={mw['profiles'][2]['seesaw_active_non_unitarity']}",
    )
    gs = bundle["gaussian_shear"]
    spec = {s["frob_sq"]: s for s in gs["spectrum"]}
    rd = gs["p3_gap_ring_dependence"]
    check(
        "T12 [Calculated] Unimodular spectrum, alternating S S^dag S... = phi^n, and ring dependence of P=3 gap",
        "k=2:(32,8,4Z); k=3:(256,64,16Z); k=7:SS^H; k=8: 0 in Z, Z[i], Z[omega], attained in Z[sqrt(-2)]",
        spec[2]["unit_det_count"] == 32
        and spec[2]["sl2_count"] == 8
        and spec[2]["sl2_Z_count"] == 4
        and spec[3]["unit_det_count"] == 256
        and spec[3]["sl2_count"] == 64
        and spec[3]["sl2_Z_count"] == 16
        and spec[7]["sl2_count"] == 192
        and rd["Z_count"] == 0
        and rd["Z_i_count"] == 0
        and rd["Z_omega_eisenstein_count"] == 0
        and rd["Z_sqrt_minus2_attained"] is True
        and len(gs["alternating_shear_singular_values"]) == 8,
        f"k=3 Z:{spec[3]['sl2_Z_count']}/Z[i]:{spec[3]['sl2_count']}; k=8 Z:{rd['Z_count']}/Z[i]:{rd['Z_i_count']}/Z[w]:{rd['Z_omega_eisenstein_count']}/Z[sqrt(-2)]:attained",
    )
    lep = bundle["lepton_ladder_falsification"]["ratios"]
    check(
        "T13 [Model input / derived bound] PDG 2024 m_tau/m_mu exact rational Fibonacci bracket",
        "phi^5 < 16.817692 < phi^6, signed vs rung -6.278%, >1320 sigma",
        lep["m_tau_over_m_mu"]["n_low"] == 5
        and lep["m_tau_over_m_mu"]["n_high"] == 6
        and float(lep["m_tau_over_m_mu"]["signed_gap_vs_rung_pct"]) < -6.2
        and float(lep["m_tau_over_m_mu"]["sigma_deviation"]) > 1320.0,
        f"meas={lep['m_tau_over_m_mu']['measured']}, vs_rung={lep['m_tau_over_m_mu']['signed_gap_vs_rung_pct']}%, sigma={lep['m_tau_over_m_mu']['sigma_deviation']}",
    )
    check(
        "T14 [Model input / derived bound] PDG 2024 m_mu/m_e exact rational Fibonacci bracket",
        "phi^11 < 206.768283 < phi^12, signed vs rung +3.901%, >1.68e6 sigma",
        lep["m_mu_over_m_e"]["n_low"] == 11
        and lep["m_mu_over_m_e"]["n_high"] == 12
        and float(lep["m_mu_over_m_e"]["signed_gap_vs_rung_pct"]) > 3.9
        and float(lep["m_mu_over_m_e"]["sigma_deviation"]) > 1.68e6,
        f"meas={lep['m_mu_over_m_e']['measured']}, vs_rung={lep['m_mu_over_m_e']['signed_gap_vs_rung_pct']}%, sigma={lep['m_mu_over_m_e']['sigma_deviation']}",
    )
    check(
        "T15 [Model input / derived bound] PDG 2024 m_tau/m_e exact rational Fibonacci bracket",
        "phi^16 < 3477.365267 < phi^17, signed vs rung -2.622%, >530 sigma",
        lep["m_tau_over_m_e"]["n_low"] == 16
        and lep["m_tau_over_m_e"]["n_high"] == 17
        and float(lep["m_tau_over_m_e"]["signed_gap_vs_rung_pct"]) < -2.6
        and float(lep["m_tau_over_m_e"]["sigma_deviation"]) > 530.0,
        f"meas={lep['m_tau_over_m_e']['measured']}, vs_rung={lep['m_tau_over_m_e']['signed_gap_vs_rung_pct']}%, sigma={lep['m_tau_over_m_e']['sigma_deviation']}",
    )
    ro = bundle["lepton_ladder_falsification"]["running_obstruction"]
    check(
        "T16 [Model input / derived bound] Proposition 10 exact chain: phi^6 e^-0.064 > 16.8315 > PDG + 16 sigma",
        "16.83177 > 16.8315 > 16.83132 (16.6 sigma)",
        float(ro["phi6_times_exp_minus_0064_rat_lb"]) > float(ro["intermediate_bound"]) > float(ro["pdg2024_plus_16sigma"])
        and float(ro["excess_over_pdg2024_sigma"]) > 16.0,
        f"rat_lb={ro['phi6_times_exp_minus_0064_rat_lb']} > {ro['intermediate_bound']} > {ro['pdg2024_plus_16sigma']} ({ro['excess_over_pdg2024_sigma']} sigma)",
    )
    est = bundle["lepton_ladder_falsification"]["one_loop_running_estimates"]
    check(
        "T17 [Estimated] One-loop QED & Yukawa running shifts across lepton ratios",
        "QED tau/mu ~ 0.98% (factor ~6.6 below 6.48%), mu/e ~ 1.86% (wrong sign for phi^11), Yukawa < 0.01%",
        0.9 < float(est["qed_tau_mu_shift_pct"]) < 1.1
        and 6.4 < float(est["tau_mu_gap_over_qed_factor"]) < 6.8
        and 1.7 < float(est["qed_mu_e_shift_pct"]) < 2.0
        and float(est["yukawa_1loop_MPl_to_MZ_shift_pct"]) < 0.01,
        f"QED_tau_mu={est['qed_tau_mu_shift_pct']}% (factor {est['tau_mu_gap_over_qed_factor']}), QED_mu_e={est['qed_mu_e_shift_pct']}%, Yuk={est['yukawa_1loop_MPl_to_MZ_shift_pct']}%",
    )
    check(
        "T18 [Calculated] Reference fixture set generated",
        "60 deterministic input-to-output fixtures",
        len(fixtures) == 60,
        f"fixture_count={len(fixtures)}",
    )

    lines.append("")
    lines.append(f"SUMMARY: {passed}/{passed} engine self-tests PASSED, {len(fixtures)} fixtures generated.")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Refusing to run with -O / PYTHONOPTIMIZE: assertions must stay active.")
    bundle = build_full_verification_bundle()
    fixtures = build_fixtures(bundle)
    report = run_self_tests(bundle, fixtures)
    print(report)
