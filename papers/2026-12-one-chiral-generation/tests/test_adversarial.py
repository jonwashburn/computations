#!/usr/bin/env python3
"""Adversarial test suite for 'One Chiral Generation and the Mass Wall'.

Verifies that:
  1. `check_paper.py` genuinely REJECTS injected defects across every table,
     polynomial, and displayed inequality in `main.tex`:
     - Theorem 1 multiplet table corruption,
     - Table 2 sign flip, row swap, and bottom sum-row corruption,
     - Table 3 SU(3)^3 corruption and false nu_R^c gravitational anomaly,
     - Theorem 3(a) polynomial coefficient corruption in eq:lw_polys,
     - Table 4 SL(2, Z[i]) count mutation and invalid witness matrix (det != 1),
     - Table 5 signed percentage-gap flip and drifted uncertainty,
     - Theorem 9 flipped bracket inequality direction,
     - Proposition 10 FALSE intermediate constant (16.8315 -> 16.831) and
       flipped inequality direction.
  2. The reference model (`model/engine.py`) genuinely flags every physical
     and mathematical violation:
     - perturbing lambda_c/lambda_w away from 2/3 breaks all four hypercharge sums,
     - all 80 single-bit parity flips break gravitational anomaly cancellation;
       only nu_R^c deletion preserves all 5 SM sums,
     - direct numerical matrix check over unimodular Gaussian-integer matrices
       M in M_2(Z[i]) (|det M| = 1, ||M||_F^2 <= 5): every non-unitary matrix
       satisfies P(M) >= 1/2 and SVD sigma_max(M) >= phi directly from entries,
       while non-unit-determinant matrices violate P(M) = P(M^-1).
"""

from __future__ import annotations

import math
import os
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

import numpy as np

COMPANION_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COMPANION_ROOT))

from check_paper import verify_paper  # noqa: E402
from model.engine import (  # noqa: E402
    EVEN_SLOTS,
    SM_FIVE_ANOMALY_KEYS,
    anomaly_sums,
    count_linear_hypercharge,
    is_even_parity,
    multiplet_name,
)


def _assert_rejected(mutated_tex: str, description: str) -> None:
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "main.tex"
        p.write_text(mutated_tex, encoding="utf-8")
        try:
            verify_paper(p)
        except AssertionError:
            print(f"  PASS [rejected]: {description}")
            return
    raise AssertionError(f"ADVERSARIAL FAILURE: check_paper.py FAILED to reject: {description}")


def run_adversarial_suite(paper_path: Path) -> int:
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit("ERROR: Refusing to run under -O or PYTHONOPTIMIZE.")

    orig_tex = paper_path.read_text(encoding="utf-8")
    passed = 0

    print("1. Baseline sanity: unmutated main.tex must pass check_paper.py")
    counts = verify_paper(paper_path)
    assert counts["total_checks"] >= 450
    print(f"  PASS [baseline]: {counts['total_checks']} checks verified")
    passed += 1

    print("2. Manuscript mutation attacks against check_paper.py")

    # Attack 1: Corrupt Theorem 1 multiplet count (Q_L count 6 -> 5)
    mut1 = orig_tex.replace(
        r"$Q_L$ & $(1,1)$ & $(\mathbf{3},\mathbf{2})$ & $6$",
        r"$Q_L$ & $(1,1)$ & $(\mathbf{3},\mathbf{2})$ & $5$",
        1,
    )
    assert mut1 != orig_tex
    _assert_rejected(mut1, "Theorem 1 multiplet count corruption (Q_L: 6 -> 5)")
    passed += 1

    # Attack 2: Sign flip in Table 2 (6Y = -4 -> +4 for u_R^c k=3)
    mut2 = orig_tex.replace(
        r"$3$ & \texttt{110|00} & $(2,0)$ & $\bar{\mathbf{3}},\,\mathbf{1}$ & $u_R^c$ & $0$ & $-4$",
        r"$3$ & \texttt{110|00} & $(2,0)$ & $\bar{\mathbf{3}},\,\mathbf{1}$ & $u_R^c$ & $0$ & $+4$",
        1,
    )
    assert mut2 != orig_tex
    _assert_rejected(mut2, "Table 2 sign flip on 6Y for u_R^c (k=3)")
    passed += 1

    # Attack 3: Swap two rows in Table 2 (k=0 and k=3)
    line_k0 = r"$0$ & \texttt{000|00} & $(0,0)$ & $\mathbf{1},\,\mathbf{1}$ & $\nu_R^c$ & $0$ & $0$ & $0$ & $0$ & $+1$ & $0$ \\"
    line_k3 = r"$3$ & \texttt{110|00} & $(2,0)$ & $\bar{\mathbf{3}},\,\mathbf{1}$ & $u_R^c$ & $0$ & $-4$ & $-2/3$ & $-2/3$ & $-1/3$ & $-64$ \\"
    assert line_k0 in orig_tex and line_k3 in orig_tex
    mut3 = orig_tex.replace(line_k0, "__TMP__", 1).replace(line_k3, line_k0, 1).replace("__TMP__", line_k3, 1)
    _assert_rejected(mut3, "Table 2 swapped rows (k=0 and k=3)")
    passed += 1

    # Attack 4: Corrupt Table 2 bottom sum row
    mut4 = orig_tex.replace(
        r"\multicolumn{4}{@{}l}{\textbf{Sum over all 16 slots}} & $16$ states & $0$ & $0$",
        r"\multicolumn{4}{@{}l}{\textbf{Sum over all 16 slots}} & $16$ states & $0$ & $1$",
        1,
    )
    assert mut4 != orig_tex
    _assert_rejected(mut4, "Table 2 corrupted bottom sum row (0 -> 1)")
    passed += 1

    # Attack 5: Corrupt Theorem 3(a) cubic polynomial coefficient (20 -> 21) in eq:lw_polys
    mut5 = orig_tex.replace(
        r"36\lambda_c^2 - 24\lambda_c\lambda_w + 20\lambda_w^2",
        r"36\lambda_c^2 - 24\lambda_c\lambda_w + 21\lambda_w^2",
        1,
    )
    assert mut5 != orig_tex
    _assert_rejected(mut5, "Theorem 3(a) cubic polynomial coefficient mutation (20 -> 21)")
    passed += 1

    # Attack 6: Corrupt Table 3 SU(3)^3 anomaly for full Q_L deletion (-6 -> 0)
    mut6 = orig_tex.replace(
        r"Delete full $Q_L$ ($6$ slots; Witten odd) & $10$ & $-1$ & $-1/36$ & $-1$ & $-1$ & $-6$ & $-2$",
        r"Delete full $Q_L$ ($6$ slots; Witten odd) & $10$ & $-1$ & $-1/36$ & $-1$ & $-1$ & $0$ & $-2$",
        1,
    )
    assert mut6 != orig_tex
    _assert_rejected(mut6, "Table 3 mutated SU(3)^3 anomaly on full Q_L deletion (-6 -> 0)")
    passed += 1

    # Attack 7: Falsely claim deleting nu_R^c breaks gravitational anomaly cancellation
    mut7 = orig_tex.replace(
        r"Delete $\nu_R^c$ ($1$ slot) & $15$ & $0$ & $0$ & $0$ & $0$ & $0$ & $-1$",
        r"Delete $\nu_R^c$ ($1$ slot) & $15$ & $-1$ & $0$ & $0$ & $0$ & $0$ & $-1$",
        1,
    )
    assert mut7 != orig_tex
    _assert_rejected(mut7, "Table 3 false gravitational anomaly on nu_R^c deletion")
    passed += 1

    # Attack 8: Alter SL(2, Z[i]) shear count at P=1/2 (64 -> 65)
    mut8 = orig_tex.replace(r"$3$ & $1/2$ & $256$ & $64$", r"$3$ & $1/2$ & $256$ & $65$", 1)
    assert mut8 != orig_tex
    _assert_rejected(mut8, "Table 4 altered SL(2, Z[i]) count at P=1/2 (64 -> 65)")
    passed += 1

    # Attack 9: Corrupt Table 4 witness matrix so det != 1 ([[2,1],[1,1]] -> [[2,1],[1,2]])
    mut9 = orig_tex.replace(r"\begin{smallmatrix}2&1\\1&1\end{smallmatrix}", r"\begin{smallmatrix}2&1\\1&2\end{smallmatrix}", 1)
    assert mut9 != orig_tex
    _assert_rejected(mut9, "Table 4 invalid witness matrix (det = 3 != 1)")
    passed += 1

    # Attack 10: Flip sign of percentage gap in Table 5 (-6.28% -> +6.28%)
    mut10 = orig_tex.replace(r"$-6.28\%$ & $+6.70\%$", r"$+6.28\%$ & $+6.70\%$", 1)
    assert mut10 != orig_tex
    _assert_rejected(mut10, "Table 5 flipped sign on percentage gap (-6.28% -> +6.28%)")
    passed += 1

    # Attack 11: Drift uncertainty in Table 5 (0.0009 -> 0.0090)
    mut11 = orig_tex.replace(r"$16.8177 \pm 0.0009$", r"$16.8177 \pm 0.0090$", 1)
    assert mut11 != orig_tex
    _assert_rejected(mut11, "Table 5 drifted PDG uncertainty (0.0009 -> 0.0090)")
    passed += 1

    # Attack 11b: Small 1e-5 drift in m_mu/m_e in eq:brackets (must fail tightened 1e-7 precision check)
    mut11b = orig_tex.replace(
        r"\frac{m_\mu}{m_e} = 206.7682830 \pm 0.0000045",
        r"\frac{m_\mu}{m_e} = 206.7682930 \pm 0.0000045",
        1,
    )
    assert mut11b != orig_tex
    _assert_rejected(mut11b, "eq:brackets tight-tolerance drift on m_mu/m_e (+1e-5)")
    passed += 1

    # Attack 12: Flip strict inequality direction (< -> >) in Theorem 9 (eq:brackets)
    mut12 = orig_tex.replace(
        r"16.8177 \pm 0.0009 < 17.9442719\ldots = \varphi^{6}",
        r"16.8177 \pm 0.0009 > 17.9442719\ldots = \varphi^{6}",
        1,
    )
    assert mut12 != orig_tex
    _assert_rejected(mut12, "Theorem 9 flipped bracket inequality direction")
    passed += 1

    # Attack 13: Inject FALSE intermediate bound (16.8315 -> 16.831 < 16.83132) in Proposition 10
    mut13 = orig_tex.replace(
        r"\varphi^6 e^{-\delta} > 16.8315 >",
        r"\varphi^6 e^{-\delta} > 16.831 >",
        1,
    )
    assert mut13 != orig_tex
    _assert_rejected(mut13, "Proposition 10 false intermediate bound (16.831 < PDG + 16 sigma)")
    passed += 1

    # Attack 14: Flip inequality direction in Proposition 10
    mut14 = orig_tex.replace(
        r"\varphi^6 e^{-\delta} > 16.8315 >",
        r"\varphi^6 e^{-\delta} < 16.8315 <",
        1,
    )
    assert mut14 != orig_tex
    _assert_rejected(mut14, "Proposition 10 flipped inequality direction")
    passed += 1

    print("3. Direct physical/mathematical obstruction checks on engine.py and matrices")

    # Attack 15: Rational weight-ratio perturbations break all 4 hypercharge anomaly conditions
    lw = Fraction(1, 2)
    for eps in (Fraction(-1, 1000), Fraction(1, 1000), Fraction(-1, 100), Fraction(1, 100)):
        lc = Fraction(1, 3) + eps
        s = anomaly_sums(EVEN_SLOTS, count_linear_hypercharge(lc, lw))
        for k in ("gravitational_Y", "cubic_Y3", "mixed_color_Y", "mixed_weak_Y"):
            assert s[k] != 0
    print("  PASS [engine]: +/- 1e-3 and +/- 1e-2 lambda_c/lambda_w perturbations break all 4 hypercharge sums")
    passed += 1

    # Attack 16: All 80 single-bit parity swaps break sum(Y) = 0, and only nu_R^c deletion preserves all 5 SM sums
    swap_count = 0
    for slot in EVEN_SLOTS:
        for b in range(5):
            nb = slot ^ (1 << b)
            assert not is_even_parity(nb)
            swapped = [nb if k == slot else k for k in EVEN_SLOTS]
            assert anomaly_sums(swapped)["gravitational_Y"] != 0
            swap_count += 1
    assert swap_count == 80

    sm_preserving = []
    for slot in EVEN_SLOTS:
        subset = [k for k in EVEN_SLOTS if k != slot]
        s = anomaly_sums(subset)
        if all(s[name] == 0 for name in SM_FIVE_ANOMALY_KEYS):
            sm_preserving.append(slot)
    assert sm_preserving == [0] and multiplet_name(0) == "nu_R^c"
    print("  PASS [engine]: all 80 single-bit flips break sum(Y); only nu_R^c deletion preserves all 5 SM sums")
    passed += 1

    # Attack 17: Real matrix-level test of P(M) >= 1/2 and SVD sigma_max >= phi over M_2(Z[i]) with |det M| = 1
    # Exhaustively construct all Gaussian matrices with entry norms <= 2 and ||M||_F^2 <= 5, compute SVD directly!
    g_small = [complex(r, im) for r in range(-2, 3) for im in range(-2, 3) if r * r + im * im <= 2]
    phi_f = (1.0 + math.sqrt(5.0)) / 2.0
    n_unitary = 0
    n_nonunitary = 0
    min_nonunitary_price = float("inf")
    min_nonunitary_sigma = float("inf")
    for a in g_small:
        na = int(round(abs(a) ** 2))
        for b in g_small:
            nb = int(round(abs(b) ** 2))
            if na + nb > 5:
                continue
            for c in g_small:
                nc = int(round(abs(c) ** 2))
                if na + nb + nc > 5:
                    continue
                for d in g_small:
                    nd = int(round(abs(d) ** 2))
                    if na + nb + nc + nd > 5:
                        continue
                    det = a * d - b * c
                    if abs(abs(det) - 1.0) > 1e-12:
                        continue
                    M = np.array([[a, b], [c, d]], dtype=complex)
                    price = 0.5 * float(np.sum(np.abs(M) ** 2)) - 1.0
                    smax = float(np.linalg.svd(M, compute_uv=False)[0])
                    if np.allclose(M.conj().T @ M, np.eye(2), atol=1e-12):
                        assert abs(price) < 1e-12 and abs(smax - 1.0) < 1e-12
                        n_unitary += 1
                    else:
                        assert price >= 0.5 - 1e-12, f"Non-unitary matrix below P=1/2: {M}"
                        assert smax >= phi_f - 1e-12, f"Non-unitary matrix below sigma_max=phi: {M}"
                        min_nonunitary_price = min(min_nonunitary_price, price)
                        min_nonunitary_sigma = min(min_nonunitary_sigma, smax)
                        n_nonunitary += 1
    assert n_unitary == 32 and n_nonunitary == 256 + 256 + 512
    assert abs(min_nonunitary_price - 0.5) < 1e-12 and abs(min_nonunitary_sigma - phi_f) < 1e-12

    # Non-unit-determinant exchanges violate P(M) = P(M^-1)
    for det_val in (Fraction(2, 1), Fraction(1, 2), Fraction(3, 1)):
        p_fwd = (det_val ** 2 + 1) / 2 - 1
        p_inv = (det_val ** (-2) + 1) / 2 - 1
        assert p_fwd != p_inv
    print(f"  PASS [matrices]: direct SVD over {n_unitary} unitary + {n_nonunitary} non-unitary Z[i] matrices confirms P>=1/2, sigma_max>=phi")
    passed += 1

    print(f"ADVERSARIAL SUITE PASSED: {passed}/{passed} adversarial checks succeeded.")
    return passed


if __name__ == "__main__":
    paper = COMPANION_ROOT / "paper" / "main.tex"
    if not paper.is_file():
        paper = COMPANION_ROOT.parent / "paper" / "main.tex"
    run_adversarial_suite(paper)
