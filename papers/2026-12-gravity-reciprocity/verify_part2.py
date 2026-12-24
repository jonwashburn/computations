"""Independent exact verification for Papers 4, 5, and 6.

Covers:
  - Paper 4: Five Exchange Responses and Four Tests for Gravity
  - Paper 5: The Sign of Gravity from Cyclic Work
  - Paper 6: The Wave After the Source Stops

Uses only the Python 3.10+ standard library with exact rational (Fraction),
Gaussian rational Q(i), and exact polynomial arithmetic wherever possible.
"""

from __future__ import annotations

import cmath
import math
from fractions import Fraction
from itertools import permutations

F = Fraction


# ---------------------------------------------------------------------------
# Exact Gaussian rational arithmetic Q(i) and exact linear algebra / polys
# ---------------------------------------------------------------------------


class QI:
    """Exact Gaussian rational re + i * im with Fraction components."""

    __slots__ = ("re", "im")

    def __init__(self, re: F | int = 0, im: F | int = 0) -> None:
        self.re = F(re)
        self.im = F(im)

    @classmethod
    def coerce(cls, x: QI | F | int) -> QI:
        if isinstance(x, QI):
            return x
        return cls(x, 0)

    def __repr__(self) -> str:
        if self.im == 0:
            return str(self.re)
        if self.re == 0:
            return f"{self.im}i"
        sign = "+" if self.im > 0 else "-"
        return f"({self.re}{sign}{abs(self.im)}i)"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, (int, F)):
            return self.re == F(other) and self.im == 0
        if isinstance(other, QI):
            return self.re == other.re and self.im == other.im
        return NotImplemented

    def __neg__(self) -> QI:
        return QI(-self.re, -self.im)

    def __add__(self, other: QI | F | int) -> QI:
        o = QI.coerce(other)
        return QI(self.re + o.re, self.im + o.im)

    def __radd__(self, other: F | int) -> QI:
        return QI.coerce(other) + self

    def __sub__(self, other: QI | F | int) -> QI:
        o = QI.coerce(other)
        return QI(self.re - o.re, self.im - o.im)

    def __rsub__(self, other: F | int) -> QI:
        return QI.coerce(other) - self

    def __mul__(self, other: QI | F | int) -> QI:
        o = QI.coerce(other)
        return QI(
            self.re * o.re - self.im * o.im,
            self.re * o.im + self.im * o.re,
        )

    def __rmul__(self, other: F | int) -> QI:
        return QI.coerce(other) * self

    def __truediv__(self, other: QI | F | int) -> QI:
        o = QI.coerce(other)
        denom = o.norm_sq()
        if denom == 0:
            raise ZeroDivisionError("division by zero in Q(i)")
        return QI(
            (self.re * o.re + self.im * o.im) / denom,
            (self.im * o.re - self.re * o.im) / denom,
        )

    def __rtruediv__(self, other: F | int) -> QI:
        return QI.coerce(other) / self

    def conj(self) -> QI:
        return QI(self.re, -self.im)

    def norm_sq(self) -> F:
        return self.re * self.re + self.im * self.im

    def to_complex(self) -> complex:
        return complex(float(self.re), float(self.im))


def mat_mul_qi(A: list[list[QI]], B: list[list[QI]]) -> list[list[QI]]:
    m, k, n = len(A), len(A[0]), len(B[0])
    assert len(B) == k
    return [
        [sum((A[i][r] * B[r][j] for r in range(k)), QI(0)) for j in range(n)]
        for i in range(m)
    ]


def mat_dagger_qi(A: list[list[QI]]) -> list[list[QI]]:
    m, n = len(A), len(A[0])
    return [[A[i][j].conj() for i in range(m)] for j in range(n)]


def mat_inv_2x2_qi(A: list[list[QI]]) -> list[list[QI]]:
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    assert det != 0
    return [
        [A[1][1] / det, -A[0][1] / det],
        [-A[1][0] / det, A[0][0] / det],
    ]


def frob_norm_sq_qi(A: list[list[QI]]) -> F:
    return sum((entry.norm_sq() for row in A for entry in row), F(0))


def det_exact(M: list[list[F]]) -> F:
    """Exact determinant of a small square Fraction matrix via permutations."""
    n = len(M)
    total = F(0)
    for perm in permutations(range(n)):
        inv = sum(
            1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j]
        )
        prod_val = F(1)
        for i, j in enumerate(perm):
            prod_val *= M[i][j]
        total += (-prod_val) if (inv % 2) else prod_val
    return total


def solve_linear_exact(A: list[list[F]], b: list[F]) -> list[F]:
    """Exact Gaussian elimination over Q for a nonsingular square system."""
    n = len(A)
    aug = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for col in range(n):
        pivot = None
        for row in range(col, n):
            if aug[row][col] != 0:
                pivot = row
                break
        assert pivot is not None, "Singular matrix in solve_linear_exact"
        aug[col], aug[pivot] = aug[pivot], aug[col]
        piv_val = aug[col][col]
        aug[col] = [v / piv_val for v in aug[col]]
        for row in range(n):
            if row != col and aug[row][col] != 0:
                factor = aug[row][col]
                aug[row] = [
                    aug[row][k] - factor * aug[col][k] for k in range(n + 1)
                ]
    return [aug[i][n] for i in range(n)]


def rref_nullspace_exact(A: list[list[F]]) -> list[list[F]]:
    """Return an exact basis for the right nullspace of a Fraction matrix."""
    m = len(A)
    n = len(A[0])
    M = [[F(A[i][j]) for j in range(n)] for i in range(m)]
    pivots: list[int] = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
    free_cols = [c for c in range(n) if c not in pivots]
    basis: list[list[F]] = []
    for fc in free_cols:
        vec = [F(0)] * n
        vec[fc] = F(1)
        for row_idx, pc in enumerate(pivots):
            vec[pc] = -M[row_idx][fc]
        basis.append(vec)
    return basis


# Polynomial helpers: coeffs[k] is coefficient of x^k


def poly_trim(p: list[F]) -> list[F]:
    out = [F(c) for c in p]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out if out else [F(0)]


def poly_mul(a: list[F], b: list[F]) -> list[F]:
    res = [F(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            res[i + j] += ca * cb
    return poly_trim(res)


def poly_eval(p: list[F], x: F) -> F:
    acc = F(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_divmod(num: list[F], den: list[F]) -> tuple[list[F], list[F]]:
    num = poly_trim(num)
    den = poly_trim(den)
    assert den[-1] != 0
    if len(num) < len(den):
        return [F(0)], num
    rem = list(num)
    quot = [F(0)] * (len(num) - len(den) + 1)
    d_lead = den[-1]
    d_deg = len(den) - 1
    for i in range(len(quot) - 1, -1, -1):
        c = rem[i + d_deg] / d_lead
        quot[i] = c
        for j in range(len(den)):
            rem[i + j] -= c * den[j]
    return poly_trim(quot), poly_trim(rem)


# ---------------------------------------------------------------------------
# PAPER 4: Five Exchange Responses and Four Tests for Gravity
# ---------------------------------------------------------------------------


def minkowski_dot(x: tuple[F, F, F, F], y: tuple[F, F, F, F]) -> F:
    return x[0] * y[0] - x[1] * y[1] - x[2] * y[2] - x[3] * y[3]


def vec_add(x: tuple[F, F, F, F], y: tuple[F, F, F, F]) -> tuple[F, F, F, F]:
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])


def spinor_to_light_vec(p: tuple[QI, QI]) -> tuple[F, F, F, F]:
    """Map complex 2-spinor p = (p1, p2) to future null 4-vector L(p).

    Matches p p^dagger = [[X0+X3, X1-i X2], [X1+i X2, X0-X3]].
    """
    p1, p2 = p
    n1 = p1.norm_sq()
    n2 = p2.norm_sq()
    cross = p1 * p2.conj()  # X1 - i X2
    x0 = (n1 + n2) / 2
    x3 = (n1 - n2) / 2
    x1 = cross.re
    x2 = -cross.im
    # Verify exact matrix reconstruction p p^dagger
    assert QI(x0 + x3, 0) == p1 * p1.conj()
    assert QI(x0 - x3, 0) == p2 * p2.conj()
    assert QI(x1, -x2) == p1 * p2.conj()
    assert QI(x1, x2) == p2 * p1.conj()
    return (x0, x1, x2, x3)


def spinor_bracket(p: tuple[QI, QI], q: tuple[QI, QI]) -> QI:
    return p[0] * q[1] - p[1] * q[0]


def squared_area(p: tuple[QI, QI], q: tuple[QI, QI]) -> F:
    return spinor_bracket(p, q).norm_sq()


def five_basis(
    k: tuple[F, F, F, F], u: tuple[F, F, F, F], v: tuple[F, F, F, F]
) -> tuple[F, F, F, F, F]:
    """Return (I, A, C, D, W) from Paper 4 eq. (basis)."""
    kk = minkowski_dot(k, k)
    uu = minkowski_dot(u, u)
    vv = minkowski_dot(v, v)
    ku = minkowski_dot(k, u)
    kv = minkowski_dot(k, v)
    uv = minkowski_dot(u, v)
    I_val = kk * uu * vv
    A_val = kk * uv * uv
    C_val = uu * kv * kv
    D_val = vv * ku * ku
    W_val = ku * kv * uv
    return (I_val, A_val, C_val, D_val, W_val)


def gram_det(
    k: tuple[F, F, F, F], u: tuple[F, F, F, F], v: tuple[F, F, F, F]
) -> F:
    vecs = (k, u, v)
    G = [[minkowski_dot(vecs[i], vecs[j]) for j in range(3)] for i in range(3)]
    return det_exact(G)


def einstein_invariant(
    k: tuple[F, F, F, F], u: tuple[F, F, F, F], v: tuple[F, F, F, F]
) -> F:
    I_v, A_v, C_v, D_v, W_v = five_basis(k, u, v)
    E_v = A_v + C_v + D_v - I_v - 2 * W_v
    assert E_v == -gram_det(k, u, v)
    return E_v


def outside_clock_d2(
    k: tuple[F, F, F, F], u: tuple[F, F, F, F], v: tuple[F, F, F, F]
) -> F:
    """Spatial triple product squared d^2 = (k_vec . (u_vec x v_vec))^2."""
    d = det_exact([[k[1], k[2], k[3]], [u[1], u[2], u[3]], [v[1], v[2], v[3]]])
    return d * d


def apply_gl2_to_rows(
    rows: list[tuple[QI, QI]], g: list[list[QI]]
) -> list[tuple[QI, QI]]:
    """Right multiplication P -> P g on rows of P."""
    return [
        (r[0] * g[0][0] + r[1] * g[1][0], r[0] * g[0][1] + r[1] * g[1][1])
        for r in rows
    ]


def verify_paper4() -> dict[str, list[dict]]:
    """Verify key algebraic calculations, tables, and identities in Paper 4."""
    # 1. Spinor-area identity, Cauchy-Binet R = det(P^dagger P), group totals
    rows = [
        (QI(1, 0), QI(0, 1)),
        (QI(2, -1), QI(1, 2)),
        (QI(0, 3), QI(-1, 1)),
        (QI(1, 1), QI(2, -3)),
        (QI(-2, 1), QI(3, 0)),
        (QI(1, -2), QI(1, 1)),
    ]
    light_vecs = [spinor_to_light_vec(p) for p in rows]
    for lv in light_vecs:
        assert minkowski_dot(lv, lv) == 0

    m = len(rows)
    a_mat = [[squared_area(rows[i], rows[j]) for j in range(m)] for i in range(m)]
    for i in range(m):
        for j in range(m):
            assert a_mat[i][j] == 2 * minkowski_dot(light_vecs[i], light_vecs[j])

    R = sum(a_mat[i][j] for i in range(m) for j in range(i + 1, m))
    P_mat = [[r[0], r[1]] for r in rows]
    PdagP = mat_mul_qi(mat_dagger_qi(P_mat), P_mat)
    det_PdagP = PdagP[0][0] * PdagP[1][1] - PdagP[0][1] * PdagP[1][0]
    assert det_PdagP.im == 0 and det_PdagP.re == R and R > 0

    # Verify group total inner product eq. (fourpairs), including X = Y
    k_vec = vec_add(light_vecs[0], light_vecs[1])
    u_vec = vec_add(light_vecs[2], light_vecs[3])
    v_vec = vec_add(light_vecs[4], light_vecs[5])
    groups = [(0, 1), (2, 3), (4, 5)]
    totals = [k_vec, u_vec, v_vec]
    for gi, grp_x in enumerate(groups):
        for gj, grp_y in enumerate(groups):
            pair_sum = sum(a_mat[i][j] for i in grp_x for j in grp_y)
            assert minkowski_dot(totals[gi], totals[gj]) == pair_sum / 2

    # 2. Writing matrices D_+^dagger D_+ + D_-^dagger D_- = 2I and Z mark probs
    # Construct exact det=1 non-unitary matrices in SL(2, Q(i)) via [[a,b],[c,(1+bc)/a]]
    sl2_exact = [
        [
            [QI(2, 1), QI(1, -3)],
            [QI(1, 2), (QI(1) + QI(1, -3) * QI(1, 2)) / QI(2, 1)],
        ],
        [
            [QI(3, -1), QI(2, 5)],
            [QI(-1, 1), (QI(1) + QI(2, 5) * QI(-1, 1)) / QI(3, -1)],
        ],
        [
            [QI(1, 0), QI(4, -3)],
            [QI(0, 0), QI(1, 0)],
        ],
    ]
    Z_init = [
        [QI(1, 2), QI(-3, 1), QI(0, 4)],
        [QI(2, -1), QI(1, 1), QI(5, 0)],
        [QI(-1, 0), QI(2, 3), QI(1, -2)],
        [QI(3, 1), QI(0, -1), QI(2, 2)],
        [QI(1, -3), QI(4, 0), QI(-2, 1)],
        [QI(0, 2), QI(-1, -1), QI(3, -1)],
    ]
    Z_norm_sq = frob_norm_sq_qi(Z_init)
    for A_ell in sl2_exact:
        det_A = A_ell[0][0] * A_ell[1][1] - A_ell[0][1] * A_ell[1][0]
        assert det_A == QI(1)
        AdagA = mat_mul_qi(mat_dagger_qi(A_ell), A_ell)
        tr_AdagA = AdagA[0][0] + AdagA[1][1]
        assert tr_AdagA.im == 0 and tr_AdagA.re >= 2
        c_sq = tr_AdagA.re / 2
        # D_+^dagger D_+ = AdagA / c_sq, D_-^dagger D_- = (AdagA)^(-1) / c_sq
        AdagA_inv = mat_inv_2x2_qi(AdagA)
        A_dag_inv = mat_inv_2x2_qi(mat_dagger_qi(A_ell))
        # Verify (A^dagger)^(-1)^dagger (A^dagger)^(-1) == (A^dagger A)^(-1)
        Dm_raw_sq = mat_mul_qi(mat_dagger_qi(A_dag_inv), A_dag_inv)
        for r_i in range(2):
            for c_i in range(2):
                assert Dm_raw_sq[r_i][c_i] == AdagA_inv[r_i][c_i]
                lhs = (AdagA[r_i][c_i] + Dm_raw_sq[r_i][c_i]) / QI(c_sq)
                expected = QI(2) if r_i == c_i else QI(0)
                assert lhs == expected
        # Verify mark probabilities sum to 1 for Z with untouched rows
        # Note ||D_+ Z_sub||_F^2 = ||A_ell Z_sub||_F^2 / c_sq
        Z_sub = [Z_init[1], Z_init[4]]
        Z_rest_sq = Z_norm_sq - frob_norm_sq_qi(Z_sub)
        Zp_sq = frob_norm_sq_qi(mat_mul_qi(A_ell, Z_sub)) / c_sq + Z_rest_sq
        Zm_sq = frob_norm_sq_qi(mat_mul_qi(A_dag_inv, Z_sub)) / c_sq + Z_rest_sq
        p_plus = Zp_sq / (2 * Z_norm_sq)
        p_minus = Zm_sq / (2 * Z_norm_sq)
        assert p_plus > 0 and p_minus > 0 and p_plus + p_minus == 1

    # 3. Verify unitary two-row update U_ell preserves P^dagger P and R
    # Exact rational unitary in U(2, Q(i)): (1/5)*[[3, 4i], [4i, 3]]
    U_exact = [[QI(F(3, 5), 0), QI(0, F(4, 5))], [QI(0, F(4, 5)), QI(F(3, 5), 0)]]
    UdagU = mat_mul_qi(mat_dagger_qi(U_exact), U_exact)
    assert UdagU == [[QI(1), QI(0)], [QI(0), QI(1)]]
    P_updated = [list(r) for r in P_mat]
    sub_updated = mat_mul_qi(U_exact, [P_mat[0], P_mat[3]])
    P_updated[0], P_updated[3] = sub_updated[0], sub_updated[1]
    assert mat_mul_qi(mat_dagger_qi(P_updated), P_updated) == PdagP

    # 4. GL(2, C) action P -> P g, weight delta^3 for I, A, C, D, W, Plucker id
    g_mats = [
        [[QI(2, 1), QI(-1, 3)], [QI(1, -2), QI(4, 1)]],  # det = 2+i, delta = 5
        [[QI(1, 0), QI(2, -1)], [QI(0, 1), QI(2, 3)]],   # det = 1+i, delta = 2
        [[QI(1, 0), QI(2, -1)], [QI(0, 0), QI(1, 0)]],   # det = 1, delta = 1
    ]
    base_vals = five_basis(k_vec, u_vec, v_vec)
    for g in g_mats:
        det_g = g[0][0] * g[1][1] - g[0][1] * g[1][0]
        delta = det_g.norm_sq()
        assert delta > 0
        rows_g = apply_gl2_to_rows(rows, g)
        lv_g = [spinor_to_light_vec(p) for p in rows_g]
        k_g = vec_add(lv_g[0], lv_g[1])
        u_g = vec_add(lv_g[2], lv_g[3])
        v_g = vec_add(lv_g[4], lv_g[5])
        totals_g = [k_g, u_g, v_g]
        for gi in range(3):
            for gj in range(3):
                assert (
                    minkowski_dot(totals_g[gi], totals_g[gj])
                    == delta * minkowski_dot(totals[gi], totals[gj])
                )
        g_vals = five_basis(k_g, u_g, v_g)
        for bv, gv in zip(base_vals, g_vals):
            assert gv == (delta**3) * bv

    # Plucker identity [q,r]p - [p,r]q = -[p,q]r
    p_s, q_s, r_s = rows[0], rows[1], rows[2]
    b_qr = spinor_bracket(q_s, r_s)
    b_pr = spinor_bracket(p_s, r_s)
    b_pq = spinor_bracket(p_s, q_s)
    for idx in range(2):
        assert b_qr * p_s[idx] - b_pr * q_s[idx] == -b_pq * r_s[idx]

    # 5. Canonical null vectors N, M, J and T = N + M
    s_N = (QI(1), QI(0))
    s_M = (QI(0), QI(1))
    s_J = (QI(1), QI(1))
    s_0 = (QI(0), QI(0))
    N = spinor_to_light_vec(s_N)
    M = spinor_to_light_vec(s_M)
    J = spinor_to_light_vec(s_J)
    T = vec_add(N, M)
    assert N == (F(1, 2), F(0), F(0), F(1, 2))
    assert M == (F(1, 2), F(0), F(0), F(-1, 2))
    assert J == (F(1), F(1), F(0), F(0))
    assert T == (F(1), F(0), F(0), F(0))
    assert minkowski_dot(N, M) == F(1, 2)
    assert minkowski_dot(N, J) == F(1, 2)
    assert minkowski_dot(M, J) == F(1, 2)

    # Verify Section 3 reconstruction formula on generic H = c_I I + ... + c_W W
    test_coeffs = (F(3), F(-5), F(7), F(11), F(-13))

    def eval_H(k, u, v, coeffs=test_coeffs):
        return sum(c * val for c, val in zip(coeffs, five_basis(k, u, v)))

    c_W_rec = 8 * eval_H(N, M, J)
    assert c_W_rec == test_coeffs[4]

    def eval_F(k, u, v):
        return eval_H(k, u, v) - c_W_rec * five_basis(k, u, v)[4]

    c_A_rec = 4 * eval_F(T, N, M)
    c_C_rec = 4 * eval_F(M, T, N)
    c_D_rec = 4 * eval_F(N, M, T)
    assert (c_A_rec, c_C_rec, c_D_rec) == test_coeffs[1:4]
    c_I_rec = (
        eval_F(T, T, T)
        - c_A_rec * five_basis(T, T, T)[1]
        - c_C_rec * five_basis(T, T, T)[2]
        - c_D_rec * five_basis(T, T, T)[3]
    )
    assert c_I_rec == test_coeffs[0]

    # 6. Section 4.1 5x5 evaluation table, all areas in {0, 1}, invertibility
    table_specs = [
        ("T,T,T", (T, T, T), [s_N, s_M, s_N, s_M, s_N, s_M]),
        ("T,T,N", (T, T, N), [s_N, s_M, s_N, s_M, s_N, s_0]),
        ("T,N,T", (T, N, T), [s_N, s_M, s_N, s_0, s_N, s_M]),
        ("N,T,T", (N, T, T), [s_N, s_0, s_N, s_M, s_N, s_M]),
        ("N,M,J", (N, M, J), [s_N, s_0, s_M, s_0, s_J, s_0]),
    ]
    expected_table = [
        (F(1), F(1), F(1), F(1), F(1)),
        (F(0), F(1, 4), F(1, 4), F(0), F(1, 4)),
        (F(0), F(1, 4), F(0), F(1, 4), F(1, 4)),
        (F(0), F(0), F(1, 4), F(1, 4), F(1, 4)),
        (F(0), F(0), F(0), F(0), F(1, 8)),
    ]
    expected_Rs = [F(9), F(6), F(6), F(6), F(3)]

    M_5x5: list[list[F]] = []
    eval_table_rows: list[dict] = []
    for (label, (kv, uv, vv), prep_rows), exp_row, exp_R in zip(
        table_specs, expected_table, expected_Rs
    ):
        # Verify group totals match (kv, uv, vv)
        lvs = [spinor_to_light_vec(r) for r in prep_rows]
        assert vec_add(lvs[0], lvs[1]) == kv
        assert vec_add(lvs[2], lvs[3]) == uv
        assert vec_add(lvs[4], lvs[5]) == vv
        # Verify every squared area is 0 or 1 and R matches
        R_prep = F(0)
        for i in range(6):
            for j in range(i + 1, 6):
                aij = squared_area(prep_rows[i], prep_rows[j])
                assert aij in (F(0), F(1))
                R_prep += aij
        assert R_prep == exp_R and R_prep > 0
        vals = five_basis(kv, uv, vv)
        assert vals == exp_row
        M_5x5.append(list(vals))
        E_val = einstein_invariant(kv, uv, vv)
        d2_val = outside_clock_d2(kv, uv, vv)
        assert d2_val == 0
        eval_table_rows.append(
            {
                "triple": label,
                "R": str(R_prep),
                "I": str(vals[0]),
                "A": str(vals[1]),
                "C": str(vals[2]),
                "D": str(vals[3]),
                "W": str(vals[4]),
                "E_einstein": str(E_val),
                "outside_clock_d2": str(d2_val),
                "provenance": "[Calculated]",
            }
        )

    # Verify exact table-collision rescaling (a = 2^4 = 16 vs b = 3^4 = 81):
    # amplitudes scale by 2 vs 3 -> all live areas become 16 vs 81, normalized
    # pair table a_ij/(2R) is identical, while every H scales by 16^3 vs 81^3.
    for _, _, prep_rows in table_specs:
        scaled_a = [(r[0] * 2, r[1] * 2) for r in prep_rows]
        scaled_b = [(r[0] * 3, r[1] * 3) for r in prep_rows]
        Ra = sum(squared_area(scaled_a[i], scaled_a[j]) for i in range(6) for j in range(i + 1, 6))
        Rb = sum(squared_area(scaled_b[i], scaled_b[j]) for i in range(6) for j in range(i + 1, 6))
        for i in range(6):
            for j in range(i + 1, 6):
                aa = squared_area(scaled_a[i], scaled_a[j])
                ab = squared_area(scaled_b[i], scaled_b[j])
                assert aa in (F(0), F(16)) and ab in (F(0), F(81))
                assert aa / (2 * Ra) == ab / (2 * Rb)
        lva = [spinor_to_light_vec(r) for r in scaled_a]
        lvb = [spinor_to_light_vec(r) for r in scaled_b]
        ba = five_basis(vec_add(lva[0], lva[1]), vec_add(lva[2], lva[3]), vec_add(lva[4], lva[5]))
        bb = five_basis(vec_add(lvb[0], lvb[1]), vec_add(lvb[2], lvb[3]), vec_add(lvb[4], lvb[5]))
        for va, vb in zip(ba, bb):
            assert va * (81**3) == vb * (16**3)

    det_5x5 = det_exact(M_5x5)
    assert det_5x5 == F(-1, 256) and det_5x5 != 0

    # Unique kernel of the 4 zero conditions = span(-1, 1, 1, 1, -2)
    ns_four = rref_nullspace_exact(M_5x5[:4])
    assert len(ns_four) == 1
    ker = ns_four[0]
    # Normalize so A-coefficient is 1
    scale = F(1) / ker[1]
    ker_norm = [v * scale for v in ker]
    assert ker_norm == [F(-1), F(1), F(1), F(1), F(-2)]

    # Verify E(N, M, J) = -1/4 and b = -4 H(N, M, J)
    E_NMJ = sum(c * v for c, v in zip(ker_norm, M_5x5[4]))
    assert E_NMJ == F(-1, 4)
    # Solve M_5x5 * coeffs = [0, 0, 0, 0, H_NMJ] for arbitrary H_NMJ
    H_NMJ = F(7, 13)
    sol = solve_linear_exact(M_5x5, [F(0), F(0), F(0), F(0), H_NMJ])
    b_val = -4 * H_NMJ
    assert sol == [b_val * c for c in ker_norm]

    # Outside-clock counterexample d^2 on 3 orthogonal spatial directions
    e1 = (F(1), F(1), F(0), F(0))
    e2 = (F(1), F(0), F(1), F(0))
    e3 = (F(1), F(0), F(0), F(1))
    assert outside_clock_d2(e1, e2, e3) == F(1)
    assert (
        outside_clock_d2(
            (F(0), F(1), F(0), F(0)),
            (F(0), F(0), F(1), F(0)),
            (F(0), F(0), F(0), F(1)),
        )
        == F(1)
    )

    # 7. Section 5: 24-row 3-contact matching ratios P_pi / P_*
    # Two disjoint lists of (k, u, v) (12 rows) + two disjoint lists of (T,T,T)
    # (12 rows) + 2 extra unused spectator rows (26 rows total) to prove R cancels.
    rows_list1 = [rows[0], rows[1], rows[2], rows[3], rows[4], rows[5]]
    rows_list2 = [rows[0], rows[1], rows[2], rows[3], rows[4], rows[5]]
    rows_ref1 = [s_N, s_M, s_N, s_M, s_N, s_M]
    rows_ref2 = [s_N, s_M, s_N, s_M, s_N, s_M]
    unused_rows = [(QI(3, 1), QI(-2, 5)), (QI(1, -4), QI(2, 1))]
    full_26 = rows_list1 + rows_list2 + rows_ref1 + rows_ref2 + unused_rows
    # Group index ranges in full_26:
    # list1 groups 0,1,2 -> [0:2], [2:4], [4:6]
    # list2 groups 0,1,2 -> [6:8], [8:10], [10:12]
    # ref1  groups 0,1,2 -> [12:14], [14:16], [16:18]
    # ref2  groups 0,1,2 -> [18:20], [20:22], [22:24]

    def total_R_of_rows(row_list: list[tuple[QI, QI]]) -> F:
        P_m = [[r[0], r[1]] for r in row_list]
        gram = mat_mul_qi(mat_dagger_qi(P_m), P_m)
        det = gram[0][0] * gram[1][1] - gram[0][1] * gram[1][0]
        assert det.im == 0
        return det.re

    R_26 = total_R_of_rows(full_26)
    assert R_26 > 0

    def three_step_event_prob(
        init_rows: list[tuple[QI, QI]],
        src_groups: list[tuple[int, int]],
        dst_groups: list[tuple[int, int]],
        perm: tuple[int, int, int],
    ) -> F:
        """Exact 3-step sequential probability with unitary updates on pairs."""
        # Branch over all (i1, j1) -> apply U_exact -> (i2, j2) -> apply U_exact -> (i3, j3)
        # Because groups are disjoint, every branch keeps R invariant and leaves
        # untouched rows fixed; we verify this explicitly by updating rows!
        total_p = F(0)
        g1_src, g1_dst = src_groups[0], dst_groups[perm[0]]
        g2_src, g2_dst = src_groups[1], dst_groups[perm[1]]
        g3_src, g3_dst = src_groups[2], dst_groups[perm[2]]
        R0 = total_R_of_rows(init_rows)
        for i1 in g1_src:
            for j1 in g1_dst:
                p1 = squared_area(init_rows[i1], init_rows[j1]) / (2 * R0)
                if p1 == 0:
                    continue
                # Apply unitary U_exact to rows (i1, j1)
                state1 = list(init_rows)
                upd1 = mat_mul_qi(
                    U_exact,
                    [
                        [state1[i1][0], state1[i1][1]],
                        [state1[j1][0], state1[j1][1]],
                    ],
                )
                state1[i1] = (upd1[0][0], upd1[0][1])
                state1[j1] = (upd1[1][0], upd1[1][1])
                R1 = total_R_of_rows(state1)
                assert R1 == R0
                for i2 in g2_src:
                    for j2 in g2_dst:
                        p2 = squared_area(state1[i2], state1[j2]) / (2 * R1)
                        if p2 == 0:
                            continue
                        state2 = list(state1)
                        upd2 = mat_mul_qi(
                            U_exact,
                            [
                                [state2[i2][0], state2[i2][1]],
                                [state2[j2][0], state2[j2][1]],
                            ],
                        )
                        state2[i2] = (upd2[0][0], upd2[0][1])
                        state2[j2] = (upd2[1][0], upd2[1][1])
                        R2 = total_R_of_rows(state2)
                        assert R2 == R0
                        for i3 in g3_src:
                            for j3 in g3_dst:
                                p3 = squared_area(state2[i3], state2[j3]) / (
                                    2 * R2
                                )
                                total_p += p1 * p2 * p3
        return total_p

    src_X = [(0, 1), (2, 3), (4, 5)]
    dst_X = [(6, 7), (8, 9), (10, 11)]
    src_T = [(12, 13), (14, 15), (16, 17)]
    dst_T = [(18, 19), (20, 21), (22, 23)]
    P_star = three_step_event_prob(full_26, src_T, dst_T, (0, 1, 2))
    assert P_star == F(1) / (R_26**3)

    perm_specs = [
        ("id", (0, 1, 2), "I", base_vals[0]),
        ("(23)", (0, 2, 1), "A", base_vals[1]),
        ("(13)", (2, 1, 0), "C", base_vals[2]),
        ("(12)", (1, 0, 2), "D", base_vals[3]),
        ("(123)", (1, 2, 0), "W", base_vals[4]),
        ("(132)", (2, 0, 1), "W", base_vals[4]),
    ]
    matching_rows: list[dict] = []
    ratios_by_name: dict[str, F] = {}
    for pname, ptuple, sym, exp_val in perm_specs:
        P_pi = three_step_event_prob(full_26, src_X, dst_X, ptuple)
        ratio = P_pi / P_star
        assert ratio == exp_val
        ratios_by_name[pname] = ratio
        matching_rows.append(
            {
                "permutation": pname,
                "symbol": sym,
                "P_pi_over_P_star": str(ratio),
                "formula_value": str(exp_val),
                "matches": "true",
                "provenance": "[Calculated]",
            }
        )
    # Check signed Einstein combination from matching ratios
    E_from_ratios = (
        ratios_by_name["(23)"]
        + ratios_by_name["(13)"]
        + ratios_by_name["(12)"]
        - ratios_by_name["id"]
        - ratios_by_name["(123)"]
        - ratios_by_name["(132)"]
    )
    assert E_from_ratios == einstein_invariant(k_vec, u_vec, v_vec)

    # 8. Section 6.1: shift test H(T, T+N, N) - H(T, N, N)
    TpN = vec_add(T, N)
    vals_shift = five_basis(T, TpN, N)
    vals_base = five_basis(T, N, N)
    diff_shift = tuple(a - b for a, b in zip(vals_shift, vals_base))
    assert vals_base == (F(0), F(0), F(0), F(0), F(0))
    assert vals_shift == (F(0), F(1, 4), F(1, 2), F(0), F(3, 8))
    assert diff_shift == (F(0), F(1, 4), F(1, 2), F(0), F(3, 8))
    # Combine first 3 zeros + shift test
    shift_system = M_5x5[:3] + [list(diff_shift)]
    ns_shift = rref_nullspace_exact(shift_system)
    assert len(ns_shift) == 1
    ker_s = ns_shift[0]
    ker_s_norm = [v / ker_s[1] for v in ker_s]
    assert ker_s_norm == [F(-1), F(1), F(1), F(1), F(-2)]

    shift_rows = [
        {
            "triple": "T,T+N,N",
            "I": str(vals_shift[0]),
            "A": str(vals_shift[1]),
            "C": str(vals_shift[2]),
            "D": str(vals_shift[3]),
            "W": str(vals_shift[4]),
            "provenance": "[Calculated]",
        },
        {
            "triple": "T,N,N",
            "I": str(vals_base[0]),
            "A": str(vals_base[1]),
            "C": str(vals_base[2]),
            "D": str(vals_base[3]),
            "W": str(vals_base[4]),
            "provenance": "[Calculated]",
        },
        {
            "triple": "difference",
            "I": str(diff_shift[0]),
            "A": str(diff_shift[1]),
            "C": str(diff_shift[2]),
            "D": str(diff_shift[3]),
            "W": str(diff_shift[4]),
            "provenance": "[Calculated]",
        },
    ]

    # 9. Section 6.2: orthogonal decomposition det G = ((u.v)^2 - u^2 v^2)(-k_perp^2) >= 0
    for k_test in [
        (F(3), F(1), F(-2), F(5)),
        (F(1), F(0), F(0), F(0)),
        (F(0), F(2), F(3), F(-1)),
        k_vec,
    ]:
        # Project k_test onto span(u_vec, v_vec) via 2x2 Gram matrix
        G_uv = [
            [minkowski_dot(u_vec, u_vec), minkowski_dot(u_vec, v_vec)],
            [minkowski_dot(v_vec, u_vec), minkowski_dot(v_vec, v_vec)],
        ]
        det_uv = det_exact(G_uv)
        assert det_uv < 0  # timelike 2-plane
        rhs_uv = [minkowski_dot(u_vec, k_test), minkowski_dot(v_vec, k_test)]
        c_u, c_v = solve_linear_exact(G_uv, rhs_uv)
        k_perp = tuple(
            k_test[mu] - c_u * u_vec[mu] - c_v * v_vec[mu] for mu in range(4)
        )
        assert minkowski_dot(k_perp, u_vec) == 0
        assert minkowski_dot(k_perp, v_vec) == 0
        kp_sq = minkowski_dot(k_perp, k_perp)
        assert kp_sq <= 0
        assert gram_det(k_test, u_vec, v_vec) == (-det_uv) * (-kp_sq)
        assert gram_det(k_test, u_vec, v_vec) >= 0

    # 10. Section 7: exact linearized Einstein tensor identity
    eta = [F(1), F(-1), F(-1), F(-1)]

    def neg_two_G1(
        k: tuple[F, F, F, F], h: list[list[F]]
    ) -> list[list[F]]:
        """Compute -2 G^(1)_{ab}(k; h) with covariant indices a, b."""
        # k_a = eta_{ab} k^b
        k_lo = [eta[a] * k[a] for a in range(4)]
        k2 = minkowski_dot(k, k)
        tr_h = sum(eta[a] * h[a][a] for a in range(4))
        # (hk)_b = h_{bc} k^c
        hk = [sum(h[b][c] * k[c] for c in range(4)) for b in range(4)]
        # h(k, k) = h_{ab} k^a k^b
        hkk = sum(h[a][b] * k[a] * k[b] for a in range(4) for b in range(4))
        out = [[F(0)] * 4 for _ in range(4)]
        for a in range(4):
            for b in range(4):
                eta_ab = eta[a] if a == b else F(0)
                out[a][b] = (
                    k2 * h[a][b]
                    - k_lo[a] * hk[b]
                    - k_lo[b] * hk[a]
                    + k_lo[a] * k_lo[b] * tr_h
                    + eta_ab * (hkk - k2 * tr_h)
                )
        return out

    # Test on multiple generic (k, u, v), including spacelike and null
    einstein_triples = [
        (k_vec, u_vec, v_vec),
        ((F(3), F(1), F(-2), F(4)), (F(2), F(5), F(1), F(-1)), (F(-1), F(3), F(2), F(7))),
        (N, M, J),
        (T, T, N),
    ]
    for kt, ut, vt in einstein_triples:
        u_lo = [eta[a] * ut[a] for a in range(4)]
        h_uu = [[u_lo[a] * u_lo[b] for b in range(4)] for a in range(4)]
        M_G = neg_two_G1(kt, h_uu)
        contraction = sum(
            M_G[a][b] * vt[a] * vt[b] for a in range(4) for b in range(4)
        )
        assert contraction == einstein_invariant(kt, ut, vt)
        assert contraction == -gram_det(kt, ut, vt)
        # Verify linearized Bianchi identity k^a (-2 G^(1)_{ab}) = 0
        for b in range(4):
            assert sum(kt[a] * M_G[a][b] for a in range(4)) == 0
        # Verify diffeomorphism invariance (-2 G^(1))(k; k xi + xi k) = 0
        k_lo = [eta[a] * kt[a] for a in range(4)]
        xi_lo = [eta[a] * vt[a] for a in range(4)]
        h_diff = [
            [k_lo[a] * xi_lo[b] + k_lo[b] * xi_lo[a] for b in range(4)]
            for a in range(4)
        ]
        M_diff = neg_two_G1(kt, h_diff)
        for a in range(4):
            for b in range(4):
                assert M_diff[a][b] == 0

    identities_summary = [
        {
            "identity": "spinor_area_and_cauchy_binet",
            "value": f"R={R}",
            "status": "verified",
            "provenance": "[Calculated]",
        },
        {
            "identity": "writing_mark_completeness_D+dagD+_plus_D-dagD-",
            "value": "2*I_2",
            "status": "verified",
            "provenance": "[Calculated]",
        },
        {
            "identity": "gl2_scaling_weight",
            "value": "delta^3",
            "status": "verified",
            "provenance": "[Calculated]",
        },
        {
            "identity": "table_5x5_determinant",
            "value": str(det_5x5),
            "status": "verified",
            "provenance": "[Calculated]",
        },
        {
            "identity": "four_zero_kernel_basis_I_A_C_D_W",
            "value": ",".join(str(v) for v in ker_norm),
            "status": "verified",
            "provenance": "[Calculated]",
        },
        {
            "identity": "E_at_N_M_J_and_scale_b",
            "value": "E(N,M,J)=-1/4; b=-4*H(N,M,J)",
            "status": "verified",
            "provenance": "[Calculated]",
        },
        {
            "identity": "outside_clock_d2_orthogonal_spatial",
            "value": "0 on table; 1 on orthogonal spatial",
            "status": "verified",
            "provenance": "[Calculated]",
        },
        {
            "identity": "neg_2_G1_uu_vv_equals_neg_det_G",
            "value": "A+C+D-I-2W=-det(G)",
            "status": "verified",
            "provenance": "[Calculated]",
        },
        {
            "identity": "linearized_field_coupling_G1_eq_Tm_over_2b",
            "value": "G_N = 1/(16*pi*b)",
            "status": "premise",
            "provenance": "[Assumed]",
        },
    ]

    # Check Section 6.1 exact h_00 contribution H(k, T, T) = (i+a) k^2 + (c+d+w) k_0^2
    # First zero H(T,T,T) = i+a+c+d+w = 0 kills k_0^2; given that, fourth zero
    # H(N,T,T) = (c+d+w)/4 = 0 kills |k|^2 so h_00 drops out of G^(1)_00 completely.
    T_vec = (F(1), F(0), F(0), F(0))
    for i_c, a_c, c_c, d_c, w_c in [
        (F(2), F(3), F(-5), F(7), F(11)),
        (F(1), F(-1), F(0), F(0), F(0)),
        (F(-1), F(1), F(1), F(1), F(-2)),
    ]:
        for k_vec in [(F(5), F(1), F(2), F(3)), (F(0), F(2), F(-1), F(4)), (F(3), F(0), F(0), F(0))]:
            k_sq = minkowski_dot(k_vec, k_vec)
            k0_sq = k_vec[0] * k_vec[0]
            I_v, A_v, C_v, D_v, W_v = five_basis(k_vec, T_vec, T_vec)
            h_val = i_c * I_v + a_c * A_v + c_c * C_v + d_c * D_v + w_c * W_v
            assert h_val == (i_c + a_c) * k_sq + (c_c + d_c + w_c) * k0_sq

    return {
        "paper4_evaluation_table": eval_table_rows,
        "paper4_three_contact_matchings": matching_rows,
        "paper4_shift_test": shift_rows,
        "paper4_identities_summary": identities_summary,
    }


# ---------------------------------------------------------------------------
# PAPER 5: The Sign of Gravity from Cyclic Work
# ---------------------------------------------------------------------------


def eval_drive_functional(
    rates: list[F], coeffs: list[F], fn
) -> F:
    return sum((a * fn(s) for s, a in zip(rates, coeffs)), F(0))


def K_r(s: F, r: F = F(1)) -> F:
    return F(1) / (s * s + r)


def work_bilinear(
    rates_A: list[F],
    coeffs_A: list[F],
    rates_B: list[F],
    coeffs_B: list[F],
    m_fn,
) -> F:
    """Paper 5 eq. (bilin): W_m(A, B) = -sum_{i,j} a_i b_j s_i m(t_j)/(s_i + t_j)."""
    total = F(0)
    for s, a in zip(rates_A, coeffs_A):
        for t, b in zip(rates_B, coeffs_B):
            total -= a * b * s * m_fn(t) / (s + t)
    return total


def work_quad(rates: list[F], coeffs: list[F], m_fn) -> F:
    return work_bilinear(rates, coeffs, rates, coeffs, m_fn)


def harmonic_Z(rates: list[F], coeffs: list[F]) -> QI:
    """Z_A = A[K_1] + i A[s K_1]."""
    re = eval_drive_functional(rates, coeffs, lambda s: K_r(s, F(1)))
    im = eval_drive_functional(rates, coeffs, lambda s: s * K_r(s, F(1)))
    return QI(re, im)


def residue_coeffs_1_over_D(rates: list[F]) -> list[F]:
    """a_i = 1 / prod_{j != i} (s_j - s_i) for R_A(z) = 1 / prod (z + s_j)."""
    out = []
    for i, si in enumerate(rates):
        denom = F(1)
        for j, sj in enumerate(rates):
            if j != i:
                denom *= sj - si
        out.append(F(1) / denom)
    return out


def residue_coeffs_1pz2_over_D(rates: list[F]) -> list[F]:
    """a_i = (1 + s_i^2) / D'(-s_i) for R_A(z) = (1 + z^2) / prod (z + s_j)."""
    base = residue_coeffs_1_over_D(rates)
    return [(1 + si * si) * bi for si, bi in zip(rates, base)]


def lagrange_weights(nodes: list[F], x: F) -> list[F]:
    weights = []
    for i, ui in enumerate(nodes):
        w = F(1)
        for j, uj in enumerate(nodes):
            if j != i:
                w *= (x - uj) / (ui - uj)
        weights.append(w)
    return weights


def lagrange_interp(nodes: list[F], vals: list[F], x: F) -> F:
    ws = lagrange_weights(nodes, x)
    return sum((w * v for w, v in zip(ws, vals)), F(0))


def verify_paper5() -> dict[str, list[dict]]:
    """Verify key algebraic calculations, tables, and counterexamples in Paper 5."""
    # 1. Section 1 toy example f(t) = e^t - e^{2t}
    # Peak at e^t = 1/2 (t = -ln 2): f = 1/2 - 1/4 = 1/4, f' = 1/2 - 2*(1/4) = 0,
    # f'' = 1/2 - 4*(1/4) = -1/2 < 0
    et_peak = F(1, 2)
    f_peak = et_peak - et_peak * et_peak
    fp_peak = et_peak - 2 * et_peak * et_peak
    fpp_peak = et_peak - 4 * et_peak * et_peak
    assert f_peak == F(1, 4) and fp_peak == 0 and fpp_peak == F(-1, 2)
    assert abs(math.exp(-math.log(2)) - float(et_peak)) < 1e-15

    # Forced response y(t) = -(1/b)(e^t/2 - e^{2t}/5) obeys b(y'' + y) = -f
    b_sample = F(7, 3)
    c_sample = F(1) / b_sample
    toy_rates = [F(1), F(2)]
    toy_coeffs = [F(1), F(-1)]
    y_coeffs = [-c_sample / 2, c_sample / 5]
    for s, fc, yc in zip(toy_rates, toy_coeffs, y_coeffs):
        assert b_sample * (s * s + 1) * yc == -fc
    # Exact integrals -int f y' dt = int f' y dt = 1/(20 b)
    int_f_yp = sum(
        fc * (yc * t) / (s + t)
        for s, fc in zip(toy_rates, toy_coeffs)
        for t, yc in zip(toy_rates, y_coeffs)
    )
    int_fp_y = sum(
        (fc * s) * yc / (s + t)
        for s, fc in zip(toy_rates, toy_coeffs)
        for t, yc in zip(toy_rates, y_coeffs)
    )
    assert -int_f_yp == F(1) / (20 * b_sample)
    assert int_fp_y == F(1) / (20 * b_sample)
    # Terminal free oscillator energy (b/2)(y(0)^2 + y'(0)^2)
    y0 = sum(y_coeffs)
    yp0 = sum(s * yc for s, yc in zip(toy_rates, y_coeffs))
    assert (b_sample / 2) * (y0 * y0 + yp0 * yp0) == F(1) / (20 * b_sample)

    # 2. Section 4.1 & 5: Pick kernel, recurrence, polynomial annihilation, n+1 sign cycles
    # Verify symmetric Pick kernel identity against raw work_quad
    test_rates = [F(1, 2), F(1), F(2), F(5, 2)]
    test_coeffs = [F(1), F(-3), F(3), F(-1)]  # A[1] = 0
    assert eval_drive_functional(test_rates, test_coeffs, lambda s: F(1)) == 0
    m_arb = lambda s: F(3) - F(2) * s * s + F(5) / (s * s + F(7, 4)) + F(1) / (s + 3)
    w_raw = work_quad(test_rates, test_coeffs, m_arb)
    w_pick = F(0)
    for si, ai in zip(test_rates, test_coeffs):
        for sj, aj in zip(test_rates, test_coeffs):
            w_pick += ai * aj * (si * m_arb(si) + sj * m_arb(sj)) / (si + sj)
    assert 2 * w_raw == w_pick

    # Elementary identity eq. (squares) for K_r
    for r_val in [F(1), F(1, 4), F(4), F(7, 3)]:
        for s in [F(1, 2), F(3), F(5, 2)]:
            for t in [F(1), F(2), F(7, 4)]:
                lhs = -(s * K_r(t, r_val) + t * K_r(s, r_val)) / (s + t)
                rhs = (
                    (r_val + s * t) * K_r(s, r_val) * K_r(t, r_val)
                    - K_r(s, r_val)
                    - K_r(t, r_val)
                )
                assert lhs == rhs
        lhs_W = 2 * work_quad(test_rates, test_coeffs, lambda s, rv=r_val: K_r(s, rv))
        a_Kr = eval_drive_functional(
            test_rates, test_coeffs, lambda s, rv=r_val: K_r(s, rv)
        )
        a_sKr = eval_drive_functional(
            test_rates, test_coeffs, lambda s, rv=r_val: s * K_r(s, rv)
        )
        assert lhs_W == r_val * a_Kr * a_Kr + a_sKr * a_sKr

    # Recurrence W_{s^2 m}(A) = -A[s] A[s m] - W_m(s A) for arbitrary A (even A[s] != 0)
    sA_coeffs = [s * a for s, a in zip(test_rates, test_coeffs)]
    lhs_rec = work_quad(test_rates, test_coeffs, lambda s: s * s * m_arb(s))
    rhs_rec = (
        -eval_drive_functional(test_rates, test_coeffs, lambda s: s)
        * eval_drive_functional(test_rates, test_coeffs, lambda s: s * m_arb(s))
        - work_quad(test_rates, sA_coeffs, m_arb)
    )
    assert lhs_rec == rhs_rec

    # Explicit n+1 sign cycles for n = 1, 2, 3 (and polynomial annihilation for deg P < n)
    sign_cycle_cases = [
        (1, [F(1), F(2)]),
        (1, [F(1, 2), F(3, 2)]),
        (2, [F(1), F(2), F(3)]),
        (2, [F(1, 2), F(3, 2), F(5, 2)]),
        (3, [F(1), F(2), F(3), F(4)]),
    ]
    sign_cycle_rows: list[dict] = []
    for n, rates in sign_cycle_cases:
        assert len(rates) == n + 1
        coeffs = residue_coeffs_1_over_D(rates)
        # Verify moments A[s^k] = 0 for k < n and (-1)^n for k = n
        for k in range(n):
            assert eval_drive_functional(rates, coeffs, lambda s, kk=k: s**kk) == 0
        assert (
            eval_drive_functional(rates, coeffs, lambda s, nn=n: s**nn) == (-1) ** n
        )
        # Verify R_A(i) = -i Z_A and partial fractions
        Z_A = harmonic_Z(rates, coeffs)
        R_i = sum((QI(a) / QI(s, 1) for s, a in zip(rates, coeffs)), QI(0))
        D_i = QI(1)
        for s in rates:
            D_i = D_i * QI(s, 1)
        assert R_i == QI(1) / D_i
        assert R_i == QI(0, -1) * Z_A
        # Verify polynomial annihilation for every even degree 2d with d < n
        for d in range(n):
            assert work_quad(rates, coeffs, lambda s, dd=d: s ** (2 * dd)) == 0
        # Verify W_{m_*}(A) = c / (2 prod (1 + s_j^2)) with arbitrary poly P
        c_test = F(5, 7)
        m_star = lambda s, nn=n, cc=c_test: (
            sum((F(d + 2) * (s ** (2 * d)) for d in range(nn)), F(0))
            + cc / (1 + s * s)
        )
        w_val = work_quad(rates, coeffs, m_star)
        prod_1ps2 = F(1)
        for s in rates:
            prod_1ps2 *= 1 + s * s
        expected_w = c_test / (2 * prod_1ps2)
        assert w_val == expected_w
        assert 2 * w_val == c_test * Z_A.norm_sq()
        if n == 1 and rates == [F(1), F(2)]:
            assert coeffs == [F(1), F(-1)]
            assert w_val / c_test == F(1, 20)
        sign_cycle_rows.append(
            {
                "n": n,
                "rates": ",".join(str(s) for s in rates),
                "coefficients": ",".join(str(a) for a in coeffs),
                "Z_A_re": str(Z_A.re),
                "Z_A_im": str(Z_A.im),
                "W_over_c": str(w_val / c_test),
                "formula_1_over_2_prod": str(F(1) / (2 * prod_1ps2)),
                "provenance": "[Calculated]",
            }
        )

    # 3. Section 6: null-wave cycle on n+3 rates & cross-work determination
    for n, rates_n3 in [
        (1, [F(1), F(2), F(3), F(4)]),
        (2, [F(1, 2), F(1), F(2), F(3), F(4)]),
        (3, [F(1), F(2), F(3), F(4), F(5), F(6)]),
    ]:
        assert len(rates_n3) == n + 3
        a_null = residue_coeffs_1pz2_over_D(rates_n3)
        for k in range(n):
            assert eval_drive_functional(rates_n3, a_null, lambda s, kk=k: s**kk) == 0
        assert (
            eval_drive_functional(rates_n3, a_null, lambda s, nn=n: s**nn)
            == (-1) ** n
        )
        Z_null = harmonic_Z(rates_n3, a_null)
        assert Z_null == QI(0)
        c_val = F(3, 5)
        m_star = lambda s, nn=n, cc=c_val: (
            sum((F((-1) ** d * (d + 1)) * (s ** (2 * d)) for d in range(nn)), F(0))
            + cc / (1 + s * s)
        )
        assert work_quad(rates_n3, a_null, m_star) == 0

        # Verify R_A(z) = (1 + z^2) / D(z) and cross-work determination at new rate
        s_new = F(7, 2)
        rates_B = [s_new] + rates_n3[:n]
        coeffs_B = residue_coeffs_1_over_D(rates_B)
        b_s = coeffs_B[0]
        assert b_s != 0

        def R_A(z: F) -> F:
            return sum((a / (s + z) for s, a in zip(rates_n3, a_null)), F(0))

        D_new = F(1)
        for s in rates_n3:
            D_new *= s_new + s
        assert R_A(s_new) == (1 + s_new * s_new) / D_new
        # Verify W_m(A, B) = sum_j b_j t_j R_A(t_j) m(t_j)
        w_AB = work_bilinear(rates_n3, a_null, rates_B, coeffs_B, m_star)
        w_AB_formula = sum(
            (b * t * R_A(t) * m_star(t) for t, b in zip(rates_B, coeffs_B)), F(0)
        )
        assert w_AB == w_AB_formula
        # Cross-work zero condition determines m(s_new) uniquely
        w_BA = work_bilinear(rates_B, coeffs_B, rates_n3, a_null, m_star)
        assert w_AB + w_BA == 0
        # Solve for unknown m(s_new) from W_m(A, B) + W_m(B, A) = 0
        known_part = w_BA + sum(
            (b * t * R_A(t) * m_star(t) for t, b in zip(rates_B[1:], coeffs_B[1:])),
            F(0),
        )
        m_recovered = -known_part / (b_s * s_new * R_A(s_new))
        assert m_recovered == m_star(s_new)

    # Also verify c = 0 remark: n+1 rates suffice when c = 0
    for n, rates_n1 in [(1, [F(1), F(2)]), (2, [F(1), F(2), F(3)])]:
        a_c0 = residue_coeffs_1_over_D(rates_n1)
        m_poly = lambda s, nn=n: sum(
            (F(2 * d + 1) * (s ** (2 * d)) for d in range(nn)), F(0)
        )
        assert work_quad(rates_n1, a_c0, m_poly) == 0
        s_new = F(5, 2)
        rates_B = [s_new] + rates_n1[:n]
        coeffs_B = residue_coeffs_1_over_D(rates_B)
        R_c0 = lambda z: sum((a / (s + z) for s, a in zip(rates_n1, a_c0)), F(0))
        w_BA = work_bilinear(rates_B, coeffs_B, rates_n1, a_c0, m_poly)
        known_part = w_BA + sum(
            (b * t * R_c0(t) * m_poly(t) for t, b in zip(rates_B[1:], coeffs_B[1:])),
            F(0),
        )
        assert -known_part / (coeffs_B[0] * s_new * R_c0(s_new)) == m_poly(s_new)

    # 4. Section 7: divided-difference identity (divdiff), Theorem 2 enclosure,
    #    error bar (errorbar), and endpoint perturbations m_low, m_high
    error_enclosure_rows: list[dict] = []
    for n, known_rates in [
        (1, [F(1), F(2), F(3), F(4)]),
        (2, [F(1, 2), F(1), F(2), F(3), F(4)]),
    ]:
        u_nodes = [s * s for s in known_rates]
        # True passive multi-pole model = m_star + small passive perturbation
        # m_star = poly(deg < n) + 1/(1+s^2)
        # passive perturbation = 1/50 * K_{1/4} + 1/30 * K_9 + 1/100 * (1/s^2) + 1/1000 * (-s^2)^n
        m_star_fn = lambda s, nn=n: (
            sum((F(d + 1) * (s ** (2 * d)) for d in range(nn)), F(0))
            + F(1) / (1 + s * s)
        )
        m_true_fn = lambda s, nn=n, ms=m_star_fn: (
            ms(s)
            + F(1, 50) / (s * s + F(1, 4))
            + F(1, 30) / (s * s + F(9))
            + F(1, 100) / (s * s)
            + F(1, 1000) * ((-s * s) ** nn)
        )
        # Verify endpoint perturbation cycle costs for m_low and m_high
        a_n1 = residue_coeffs_1_over_D(known_rates[: n + 1])
        w_low = work_quad(known_rates[: n + 1], a_n1, lambda s: F(1) / (s * s))
        a_inv_s = eval_drive_functional(
            known_rates[: n + 1], a_n1, lambda s: F(1) / s
        )
        assert w_low == (a_inv_s * a_inv_s) / 2
        w_high = work_quad(
            known_rates[: n + 1], a_n1, lambda s, nn=n: (-s * s) ** nn
        )
        a_sn = eval_drive_functional(
            known_rates[: n + 1], a_n1, lambda s, nn=n: s**nn
        )
        assert w_high == (a_sn * a_sn) / 2

        # Compute exact node errors eps_i = |m_true(s_i) - m_star(s_i)|
        eps_nodes = [abs(m_true_fn(s) - m_star_fn(s)) for s in known_rates]
        Q_vals = [(1 + u) ** 2 * m_true_fn(s) for s, u in zip(known_rates, u_nodes)]
        XQ_vals = [u * q for u, q in zip(u_nodes, Q_vals)]
        Qd_vals = [
            (1 + u) ** 2 * (m_true_fn(s) - m_star_fn(s))
            for s, u in zip(known_rates, u_nodes)
        ]
        XQd_vals = [u * q for u, q in zip(u_nodes, Qd_vals)]

        # Test across EVERY interval relative to u_nodes
        test_s_list = [F(1, 3), F(3, 2), F(5, 2), F(7, 2), F(5)]
        if n == 2:
            test_s_list = [F(1, 4), F(3, 4), F(3, 2), F(5, 2), F(7, 2), F(5)]
        for s_t in test_s_list:
            x_t = s_t * s_t
            all_s = known_rates + [s_t]
            all_x = [sv * sv for sv in all_s]
            # Verify divided-difference identity (divdiff) for multiple (alpha, beta)
            for alpha, beta in [(F(1), F(0)), (F(0), F(1)), (F(2), F(3))]:
                a_res = []
                for j, sj in enumerate(all_s):
                    dp = F(1)
                    for k_i, sk in enumerate(all_s):
                        if k_i != j:
                            dp *= sk - sj
                    a_res.append((1 + sj * sj) * (alpha - beta * sj) / dp)
                # Confirm order n
                for k_m in range(n):
                    assert (
                        eval_drive_functional(all_s, a_res, lambda s, kk=k_m: s**kk)
                        == 0
                    )
                w_direct = work_quad(all_s, a_res, m_true_fn)
                w_divdiff = F(0)
                for j, xj in enumerate(all_x):
                    denom_x = F(1)
                    for k_i, xk in enumerate(all_x):
                        if k_i != j:
                            denom_x *= xk - xj
                    Qj = (1 + xj) ** 2 * m_true_fn(all_s[j])
                    w_divdiff += (alpha * alpha - beta * beta * xj) * Qj / denom_x
                w_divdiff /= 2
                assert w_direct == w_divdiff
                assert w_direct >= 0  # passive!

            # Verify Lagrange divided-difference identity explicitly
            prod_ux = F(1)
            for ui in u_nodes:
                prod_ux *= ui - x_t
            Q_t = (1 + x_t) ** 2 * m_true_fn(s_t)
            IQ_t = lagrange_interp(u_nodes, Q_vals, x_t)
            IXQ_over_x = lagrange_interp(u_nodes, XQ_vals, x_t) / x_t
            dd_Q = sum(
                (
                    (1 + xj) ** 2
                    * m_true_fn(all_s[j])
                    / math.prod(xk - xj for k_i, xk in enumerate(all_x) if k_i != j)
                )
                for j, xj in enumerate(all_x)
            )
            dd_XQ = sum(
                (
                    xj
                    * (1 + xj) ** 2
                    * m_true_fn(all_s[j])
                    / math.prod(xk - xj for k_i, xk in enumerate(all_x) if k_i != j)
                )
                for j, xj in enumerate(all_x)
            )
            assert dd_Q == (Q_t - IQ_t) / prod_ux
            assert dd_XQ == (x_t * Q_t - x_t * IXQ_over_x) / prod_ux
            # Oriented passivity inequalities (stronger than unordered enclosure)
            assert (Q_t - IQ_t) / prod_ux >= 0
            assert (IXQ_over_x - Q_t) / prod_ux >= 0
            lo_Q, hi_Q = min(IQ_t, IXQ_over_x), max(IQ_t, IXQ_over_x)
            assert lo_Q <= Q_t <= hi_Q

            # Also check difference Q_diff = (1+x)^2 (m - m_*)
            Qd_t = (1 + x_t) ** 2 * (m_true_fn(s_t) - m_star_fn(s_t))
            IQd_t = lagrange_interp(u_nodes, Qd_vals, x_t)
            IXQd_over_x = lagrange_interp(u_nodes, XQd_vals, x_t) / x_t
            assert (Qd_t - IQd_t) / prod_ux >= 0
            assert (IXQd_over_x - Qd_t) / prod_ux >= 0
            assert min(IQd_t, IXQd_over_x) <= Qd_t <= max(IQd_t, IXQd_over_x)

            # Verify error bar eq. (errorbar)
            ls = lagrange_weights(u_nodes, x_t)
            vs = [
                abs(li) * ((1 + ui) ** 2) * ei
                for li, ui, ei in zip(ls, u_nodes, eps_nodes)
            ]
            err_bar = max(
                sum(vs, F(0)),
                sum((ui * vi for ui, vi in zip(u_nodes, vs)), F(0)) / x_t,
            ) / ((1 + x_t) ** 2)
            actual_diff = abs(m_true_fn(s_t) - m_star_fn(s_t))
            assert actual_diff <= err_bar

            if n == 1:
                error_enclosure_rows.append(
                    {
                        "n": n,
                        "x": str(x_t),
                        "Q_true": str(Q_t),
                        "I_Q": str(IQ_t),
                        "I_XQ_over_x": str(IXQ_over_x),
                        "enclosed": "true",
                        "m_diff_abs": f"{float(actual_diff):.12g}",
                        "error_bar": f"{float(err_bar):.12g}",
                        "provenance": "[Calculated]",
                    }
                )

    # Adversarial checks:
    # (a) Anti-passive model (-K_{1/4}) violates BOTH oriented work inequalities
    bad_rates = [F(1), F(2), F(3), F(4)]
    bad_nodes = [s * s for s in bad_rates]
    x_probe = F(1, 9)  # s = 1/3
    prod_bad = math.prod(u - x_probe for u in bad_nodes)
    assert prod_bad > 0
    m_neg = lambda s: -K_r(s, F(1, 4))
    Q_neg_nodes = [(1 + u) ** 2 * m_neg(s) for s, u in zip(bad_rates, bad_nodes)]
    XQ_neg_nodes = [u * q for u, q in zip(bad_nodes, Q_neg_nodes)]
    Q_neg_p = (1 + x_probe) ** 2 * m_neg(F(1, 3))
    IQ_neg = lagrange_interp(bad_nodes, Q_neg_nodes, x_probe)
    IXQ_neg = lagrange_interp(bad_nodes, XQ_neg_nodes, x_probe) / x_probe
    assert (Q_neg_p - IQ_neg) / prod_bad < 0
    assert (IXQ_neg - Q_neg_p) / prod_bad < 0

    # (b) Indefinite mixed-sign model violates unordered enclosure [min, max]
    t1_dd = (F(3, 4) ** 2) / (math.prod(u + F(1, 4) for u in bad_nodes) * (x_probe + F(1, 4)))
    t2_dd = (F(3) ** 2) / (math.prod(u + 4 for u in bad_nodes) * (x_probe + 4))
    m_indef = lambda s: K_r(s, F(1, 4)) / t1_dd - K_r(s, F(4)) / (2 * t2_dd)
    Q_ind_nodes = [(1 + u) ** 2 * m_indef(s) for s, u in zip(bad_rates, bad_nodes)]
    XQ_ind_nodes = [u * q for u, q in zip(bad_nodes, Q_ind_nodes)]
    Q_ind_p = (1 + x_probe) ** 2 * m_indef(F(1, 3))
    IQ_ind = lagrange_interp(bad_nodes, Q_ind_nodes, x_probe)
    IXQ_ind = lagrange_interp(bad_nodes, XQ_ind_nodes, x_probe) / x_probe
    assert not (min(IQ_ind, IXQ_ind) <= Q_ind_p <= max(IQ_ind, IXQ_ind))

    # 5. Section 8: sharpness counterexamples at n rates and n+2 rates
    sharpness_rows: list[dict] = []
    for n in [1, 2, 3]:
        # 8.1: n rates -> pure polynomial P_0 / Z(-1) matches -1/(1+x) with 0 work
        s_n = [F(i + 1) for i in range(n)]
        u_n = [s * s for s in s_n]
        Z_poly = [F(1)]
        for ui in u_n:
            Z_poly = poly_mul(Z_poly, [ui, F(-1)])  # (u_i - x)
        P0, rem0 = poly_divmod(Z_poly, [F(1), F(1)])  # divide by (1 + x)
        Z_m1 = poly_eval(Z_poly, F(-1))
        assert len(rem0) == 1 and rem0[0] == Z_m1 and Z_m1 > 0
        assert len(P0) - 1 == n - 1
        m_wrong_sign = lambda s, p0=P0, zm=Z_m1: poly_eval(p0, s * s) / zm
        for s in s_n:
            assert m_wrong_sign(s) == -F(1) / (1 + s * s)
        # Zero work on an arbitrary order-n cycle (using n+1 rates)
        test_cycle_rates = [F(i + 1) for i in range(n + 1)]
        test_cycle_coeffs = residue_coeffs_1_over_D(test_cycle_rates)
        w_zero = work_quad(test_cycle_rates, test_cycle_coeffs, m_wrong_sign)
        assert w_zero == 0
        off_s = F(n + 2)
        off_diff = m_wrong_sign(off_s) - (-F(1) / (1 + off_s * off_s))
        assert off_diff != 0
        sharpness_rows.append(
            {
                "case": "n_rates_wrong_sign_poly",
                "n": n,
                "num_nodes": n,
                "node_max_error": "0",
                "off_node_x": str(off_s * off_s),
                "off_node_diff": str(off_diff),
                "cycle_work": str(w_zero),
                "provenance": "[Calculated]",
            }
        )

        # 8.2: n+2 rates -> 2-line passive model at poles 1/4 and 4
        s_n2 = [F(i + 1) for i in range(n + 2)]
        u_n2 = [s * s for s in s_n2]
        Z2 = [F(1)]
        for ui in u_n2:
            Z2 = poly_mul(Z2, [ui, F(-1)])
        denom3 = poly_mul(
            poly_mul([F(1, 4), F(1)], [F(1), F(1)]), [F(4), F(1)]
        )
        P1, _ = poly_divmod(Z2, denom3)
        assert len(P1) - 1 == n - 1
        A_res = poly_eval(Z2, F(-1, 4)) / ((F(-1, 4) + 1) * (F(-1, 4) + 4))
        B_res = -poly_eval(Z2, F(-1)) / ((F(-1) + F(1, 4)) * (F(-1) + 4))
        C_res = poly_eval(Z2, F(-4)) / ((F(-4) + F(1, 4)) * (F(-4) + 1))
        assert A_res > 0 and B_res > 0 and C_res > 0
        # Verify exact partial-fraction identity eq. (wrong) at generic x
        for x_chk in [F(0), F(1, 2), F(7), F(13, 3)]:
            lhs_pf = poly_eval(Z2, x_chk) / poly_eval(denom3, x_chk)
            rhs_pf = (
                poly_eval(P1, x_chk)
                + A_res / (x_chk + F(1, 4))
                - B_res / (x_chk + 1)
                + C_res / (x_chk + 4)
            )
            assert lhs_pf == rhs_pf
        m_twoline = lambda s, p1=P1, a=A_res, b=B_res, c=C_res: (
            poly_eval(p1, s * s) + a / (s * s + F(1, 4)) + c / (s * s + 4)
        ) / b
        for s in s_n2:
            assert m_twoline(s) == F(1) / (1 + s * s)
        off_s2 = F(n + 3)
        off_diff2 = m_twoline(off_s2) - F(1) / (1 + off_s2 * off_s2)
        assert off_diff2 != 0
        # Strictly positive work on order-n active cycle
        w_pos = work_quad(test_cycle_rates, test_cycle_coeffs, m_twoline)
        assert w_pos > 0
        sharpness_rows.append(
            {
                "case": "n_plus_2_rates_two_line_passive",
                "n": n,
                "num_nodes": n + 2,
                "node_max_error": "0",
                "off_node_x": str(off_s2 * off_s2),
                "off_node_diff": str(off_diff2),
                "cycle_work": str(w_pos),
                "provenance": "[Calculated]",
            }
        )

    # 6. Section 9: piecewise-linear non-additive counterexample, controller,
    #    asymmetric work, support reversal; Section 10: shear price J(lambda)
    def phi_h(x: F, h: F) -> F:
        assert 0 < h < F(1, 4) and F(-1) < x < F(1)
        if x <= -1 + 2 * h:
            return -1 + F(3, 2) * (x + 1)
        if x <= 1 - 2 * h:
            return x + h
        return 1 + F(1, 2) * (x - 1)

    def phi_h_inv(y: F, h: F) -> F:
        assert 0 < h < F(1, 4) and F(-1) < y < F(1)
        if y <= -1 + 3 * h:
            return -1 + F(2, 3) * (y + 1)
        if y <= 1 - h:
            return y - h
        return 1 + 2 * (y - 1)

    F_en = lambda x: 1 - x * x
    h_pw = F(1, 16)
    for x_int in [F(-3, 4), F(-1, 2), F(0), F(1, 3), F(3, 4)]:
        assert phi_h_inv(phi_h(x_int, h_pw), h_pw) == x_int
        assert phi_h(phi_h_inv(x_int, h_pw), h_pw) == x_int
        assert F_en(x_int) > 0
        # For x in (-1+3h, 1-2h), exact translations x+h, x-h give -2 h^2
        if -1 + 3 * h_pw <= x_int <= 1 - 2 * h_pw:
            assert phi_h(x_int, h_pw) == x_int + h_pw
            assert phi_h_inv(x_int, h_pw) == x_int - h_pw
            delta2_F = (
                F_en(phi_h(x_int, h_pw))
                + F_en(phi_h_inv(x_int, h_pw))
                - 2 * F_en(x_int)
            )
            assert delta2_F == -2 * h_pw * h_pw

    # Controller identity J_tot(2, 1) = 4 V(1, 1) + k + 2(e - d) & sharpness witness
    for a_c, d_c, e_c, k_c in [
        (F(3), F(-2), F(5), F(7)),
        (F(1, 2), F(-3, 4), F(1, 5), F(9, 2)),
    ]:
        V_fn = lambda u, v, a=a_c, d=d_c: u * (a * u + d * v)
        H_fn = lambda u, v, e=e_c, k=k_c: v * (e * u + k * v)
        J_fn = lambda u, v, V=V_fn, H=H_fn: V(u, v) + H(u, v)
        assert J_fn(F(2), F(1)) == 4 * V_fn(F(1), F(1)) + k_c + 2 * (e_c - d_c)
        assert (V_fn(F(1), F(1)) + V_fn(F(1), F(-1))) / 2 == J_fn(F(1), F(0))

    # Sharpness witness: a = k/4, d = -k/2 - delta, e = -k/2 + delta
    k_w, delta_w = F(8), F(3, 2)
    a_w, d_w, e_w = k_w / 4, -k_w / 2 - delta_w, -k_w / 2 + delta_w
    for u_t, v_t in [(F(1), F(1)), (F(2), F(1)), (F(-3), F(5))]:
        J_w = u_t * (a_w * u_t + d_w * v_t) + v_t * (e_w * u_t + k_w * v_t)
        assert J_w == k_w * (u_t / 2 - v_t) ** 2 and J_w >= 0
    V_w_11 = a_w + d_w
    assert V_w_11 == -(k_w / 4 + delta_w) and abs(d_w - e_w) == 2 * delta_w

    # Asymmetric-work example: f1 = e^t - e^{2t}, f2 = e^t - e^{3t}, gain 60 z
    z_asym = F(7, 11)
    r_f1, c_f1 = [F(1), F(2)], [F(1), F(-1)]
    r_f2, c_f2 = [F(1), F(3)], [F(1), F(-1)]
    # Reading y_1 = +60 z f_2 corresponds to m_{12} = -60 z in eq. (bilin)
    W_act1 = work_bilinear(r_f1, c_f1, r_f2, c_f2, lambda s: -60 * z_asym)
    W_act2 = work_bilinear(r_f2, c_f2, r_f1, c_f1, lambda s: -60 * z_asym)
    assert W_act1 == -z_asym
    assert W_act2 == z_asym
    assert W_act1 + W_act2 == 0

    # Section 10: shear U(z) = [[1, z], [0, 1]], J(lambda) = |z|^2/2, centered diff
    z_sh = QI(F(3, 5), F(-4, 7))
    w_sh = QI(F(-2, 3), F(5, 4))
    U_z = [[QI(1), z_sh], [QI(0), QI(1)]]
    U_w = [[QI(1), w_sh], [QI(0), QI(1)]]
    U_zw = [[QI(1), z_sh + w_sh], [QI(0), QI(1)]]
    assert mat_mul_qi(U_w, U_z) == U_zw
    UdagU_z = mat_mul_qi(mat_dagger_qi(U_z), U_z)
    det_UdagU = UdagU_z[0][0] * UdagU_z[1][1] - UdagU_z[0][1] * UdagU_z[1][0]
    tr_UdagU = UdagU_z[0][0] + UdagU_z[1][1]
    assert det_UdagU == QI(1)
    assert tr_UdagU.im == 0 and tr_UdagU.re == 2 + z_sh.norm_sq()
    J_lam = tr_UdagU.re / 2 - 1
    assert J_lam == z_sh.norm_sq() / 2

    # Centered difference F(z + h L Z_A) + F(z - h L Z_A) - 2 F(z) = h^2 |L|^2 |Z_A|^2
    h_sh = F(3, 17)
    L_gain = QI(F(2), F(-3))
    ZA_sh = harmonic_Z(toy_rates, toy_coeffs)
    F_sh = lambda zz: zz.norm_sq() / 2
    cd_sh = (
        F_sh(z_sh + h_sh * L_gain * ZA_sh)
        + F_sh(z_sh - h_sh * L_gain * ZA_sh)
        - 2 * F_sh(z_sh)
    )
    assert cd_sh == (h_sh * h_sh) * L_gain.norm_sq() * ZA_sh.norm_sq()

    energy_controller_rows = [
        {
            "item": "toy_drive_peak_at_minus_ln2",
            "value": str(f_peak),
            "provenance": "[Calculated]",
        },
        {
            "item": "toy_drive_work_times_b",
            "value": str(int_fp_y * b_sample),
            "provenance": "[Calculated]",
        },
        {
            "item": "piecewise_linear_centered_change_over_h2",
            "value": "-2",
            "provenance": "[Calculated]",
        },
        {
            "item": "controller_sharpness_V11_for_k8_delta3_2",
            "value": str(V_w_11),
            "provenance": "[Calculated]",
        },
        {
            "item": "asymmetric_work_60z_actuator1_over_z",
            "value": str(W_act1 / z_asym),
            "provenance": "[Calculated]",
        },
        {
            "item": "asymmetric_work_60z_actuator2_over_z",
            "value": str(W_act2 / z_asym),
            "provenance": "[Calculated]",
        },
        {
            "item": "shear_J_price_over_abs_z_sq",
            "value": str(J_lam / z_sh.norm_sq()),
            "provenance": "[Calculated]",
        },
        {
            "item": "shear_centered_diff_over_h2_L2_ZA2",
            "value": "1",
            "provenance": "[Calculated]",
        },
    ]

    # Check Section 7.1 exact c-inversion and |delta c| tolerance on n+1 nodes
    for n_ord, test_rates, poly_coeffs, c_true in [
        (1, [F(1), F(2)], [F(3)], F(5, 7)),
        (2, [F(1), F(2), F(3)], [F(-2), F(4, 3)], F(9, 4)),
        (3, [F(1), F(2), F(3), F(5)], [F(1), F(-3, 2), F(7, 5)], F(-3, 8)),
    ]:
        xs = [r * r for r in test_rates]
        prod_1px = F(1)
        for xk in xs:
            prod_1px *= 1 + xk
        c_rec = F(0)
        tol_coeff_sum = F(0)
        for j, xj in enumerate(xs):
            mj = sum(pc * (xj**deg) for deg, pc in enumerate(poly_coeffs)) + c_true / (1 + xj)
            denom = F(1)
            for k, xk in enumerate(xs):
                if k != j:
                    denom *= xk - xj
            c_rec += mj / denom
            tol_coeff_sum += abs(F(1) / denom)
        c_rec *= prod_1px
        assert c_rec == c_true
        # Worst-case signed perturbation eps_j of magnitude 1/100 attains exact tolerance bound
        eps = F(1, 100)
        tol = prod_1px * tol_coeff_sum * eps
        delta_c_max = F(0)
        for j, xj in enumerate(xs):
            denom = F(1)
            for k, xk in enumerate(xs):
                if k != j:
                    denom *= xk - xj
            sign_j = F(1) if denom > 0 else F(-1)
            delta_c_max += (sign_j * eps) / denom
        assert abs(prod_1px * delta_c_max) == tol

    return {
        "paper5_sign_cycles": sign_cycle_rows,
        "paper5_error_enclosure": error_enclosure_rows,
        "paper5_sharpness_counterexamples": sharpness_rows,
        "paper5_energy_and_controller": energy_controller_rows,
    }


# ---------------------------------------------------------------------------
# PAPER 6: The Wave After the Source Stops
# ---------------------------------------------------------------------------


def H_s_eval(
    rates_A: list[F], coeffs_A: list[F], s: F, Q_fn
) -> F:
    """Paper 6 eq. (initial): H_s(Q) = -A_r[(r Q(s) + s Q(r)) / (r + s)]."""
    return -sum(
        (a * (r * Q_fn(s) + s * Q_fn(r)) / (r + s) for r, a in zip(rates_A, coeffs_A)),
        F(0),
    )


def exp_sum_add(a: dict[F, F], b: dict[F, F]) -> dict[F, F]:
    out = dict(a)
    for r, c in b.items():
        val = out.get(r, F(0)) + c
        if val == 0:
            out.pop(r, None)
        else:
            out[r] = val
    return out


def exp_sum_scale(a: dict[F, F], k: F) -> dict[F, F]:
    if k == 0:
        return {}
    return {r: c * k for r, c in a.items()}


def exp_sum_mul_exp(a: dict[F, F], shift: F) -> dict[F, F]:
    """Multiply sum_r c_r e^{r u} by e^{shift * u}."""
    return {r + shift: c for r, c in a.items()}


def exp_sum_deriv(a: dict[F, F], order: int = 1) -> dict[F, F]:
    out = dict(a)
    for _ in range(order):
        out = {r: c * r for r, c in out.items() if c * r != 0}
    return out


def exp_sum_eval_zero(a: dict[F, F], deriv_order: int = 0) -> F:
    return sum((c * (r**deriv_order) for r, c in a.items()), F(0))


def exp_sum_eval_at_expT(
    a: dict[F, F], exp_T: F, deriv_order: int = 0
) -> F:
    """Evaluate exact rational value of D^m f(T) when rates are integers and e^T in Q."""
    total = F(0)
    for r, c in a.items():
        assert r.denominator == 1 and r > 0
        total += c * (r**deriv_order) * (exp_T ** int(r))
    return total


def build_compact_probe(
    n: int,
    base_rates: list[F],
    z: QI,
    exp_T: F,
) -> tuple[dict[F, F], dict[F, F], dict[F, F], dict[F, F]]:
    """Construct exact (Q, U, V, B) from Paper 6 Section 7.1-7.2.

    Returns exponential-sum dicts {rate: coeff} for Q, U, V, B = (1 + D_u^2) V.
    """
    assert len(base_rates) == n + 2
    assert exp_T > 1
    # Step 1: L with residues of 1 / prod_{j=1}^{n+2} (w + s_j) (order n+1)
    L_coeffs = residue_coeffs_1_over_D(base_rates)
    Lp_coeffs = [s * c for s, c in zip(base_rates, L_coeffs)]
    for k in range(n + 1):
        assert eval_drive_functional(base_rates, L_coeffs, lambda s, kk=k: s**kk) == 0
    for k in range(n):
        assert eval_drive_functional(base_rates, Lp_coeffs, lambda s, kk=k: s**kk) == 0
    Z_L = harmonic_Z(base_rates, L_coeffs)
    Z_Lp = harmonic_Z(base_rates, Lp_coeffs)
    assert Z_L != QI(0)
    assert Z_Lp == QI(0, -1) * Z_L

    # Solve alpha Z_L + beta (-i Z_L) = z  <=>  alpha - i beta = z / Z_L
    ratio = z / Z_L
    alpha = ratio.re
    beta = -ratio.im
    C_coeffs = [alpha * lc + beta * lpc for lc, lpc in zip(L_coeffs, Lp_coeffs)]
    assert harmonic_Z(base_rates, C_coeffs) == z
    for k in range(n):
        assert eval_drive_functional(base_rates, C_coeffs, lambda s, kk=k: s**kk) == 0

    # Step 2: Q(u) = sum c_j / (1 + s_j^2) e^{s_j u}
    Q_exp: dict[F, F] = {
        s: c / (1 + s * s) for s, c in zip(base_rates, C_coeffs) if c != 0
    }
    assert QI(exp_sum_eval_zero(Q_exp, 0), exp_sum_eval_zero(Q_exp, 1)) == z

    # Step 3: Split via (L_s + R_s)^{2n+3} Q
    # L_s(u) = (e^u - 1) / (e^T - 1), R_s(u) = (e^T - e^u) / (e^T - 1)
    # Represent polynomial in y = e^u as dict {power m: coeff}
    denom = exp_T - 1
    L_poly = [F(-1) / denom, F(1) / denom]  # (-1 + y) / (e^T - 1)
    R_poly = [exp_T / denom, F(-1) / denom]  # (e^T - y) / (e^T - 1)

    def poly_pow(p: list[F], exp_k: int) -> list[F]:
        res = [F(1)]
        for _ in range(exp_k):
            res = poly_mul(res, p)
        return res

    deg_total = 2 * n + 3
    U_poly = [F(0)]
    V_poly = [F(0)]
    for k in range(deg_total + 1):
        binom = F(math.comb(deg_total, k))
        term = poly_mul(poly_pow(L_poly, k), poly_pow(R_poly, deg_total - k))
        term = [binom * c for c in term]
        if k >= n + 2:
            # Pad and add to U_poly
            L_len = max(len(U_poly), len(term))
            U_poly = [
                (U_poly[i] if i < len(U_poly) else F(0))
                + (term[i] if i < len(term) else F(0))
                for i in range(L_len)
            ]
        else:
            L_len = max(len(V_poly), len(term))
            V_poly = [
                (V_poly[i] if i < len(V_poly) else F(0))
                + (term[i] if i < len(term) else F(0))
                for i in range(L_len)
            ]
    U_poly = poly_trim(U_poly)
    V_poly = poly_trim(V_poly)
    # Check U_poly + V_poly == 1 identically
    sum_UV = poly_trim(
        [
            (U_poly[i] if i < len(U_poly) else F(0))
            + (V_poly[i] if i < len(V_poly) else F(0))
            for i in range(max(len(U_poly), len(V_poly)))
        ]
    )
    assert sum_UV == [F(1)]

    def mul_poly_y_exp(p_y: list[F], esum: dict[F, F]) -> dict[F, F]:
        acc: dict[F, F] = {}
        for m_pow, pm in enumerate(p_y):
            if pm != 0:
                acc = exp_sum_add(
                    acc, exp_sum_scale(exp_sum_mul_exp(esum, F(m_pow)), pm)
                )
        return acc

    U_exp = mul_poly_y_exp(U_poly, Q_exp)
    V_exp = mul_poly_y_exp(V_poly, Q_exp)
    assert exp_sum_add(U_exp, V_exp) == Q_exp
    B_exp = exp_sum_add(V_exp, exp_sum_deriv(V_exp, 2))
    return Q_exp, U_exp, V_exp, B_exp


def verify_paper6() -> dict[str, list[dict]]:
    """Verify key algebraic calculations, tables, and counterexamples in Paper 6."""
    # 1. Section 1 & 3: leading drives f(x) = e^x - e^{2x} and
    #    g(x) = 2 e^x - 15 e^{2x} + 30 e^{3x} - 17 e^{4x}
    rates_A = [F(1), F(2)]
    coeffs_A = [F(1), F(-1)]
    rates_B = [F(1), F(2), F(3), F(4)]
    res_B = residue_coeffs_1pz2_over_D(rates_B)
    coeffs_B = [6 * r for r in res_B]
    assert coeffs_B == [F(2), F(-15), F(30), F(-17)]

    g_0 = eval_drive_functional(rates_B, coeffs_B, lambda s: F(1))
    gp_0 = eval_drive_functional(rates_B, coeffs_B, lambda s: s)
    assert g_0 == 0
    assert gp_0 == F(-6)

    Z_A = harmonic_Z(rates_A, coeffs_A)
    Z_B = harmonic_Z(rates_B, coeffs_B)
    assert Z_A == QI(F(3, 10), F(1, 10))
    assert Z_B == QI(0, 0)

    a_inst, c_coup = F(11, 5), F(7, 3)
    m_fn = lambda s, aa=a_inst, cc=c_coup: aa + cc * K_r(s, F(1))
    W_A = work_quad(rates_A, coeffs_A, m_fn)
    W_B = work_quad(rates_B, coeffs_B, m_fn)
    assert W_A == c_coup / 20
    assert W_B == 0

    # Verify Section 2 remark: adjusted reading divided by s is c s / (1 + s^2)
    for s in rates_B:
        assert (a_inst + c_coup - m_fn(s)) / s == c_coup * s / (1 + s * s)

    # 2. Section 4: ODE system (evol) symbolically in (cos t, sin t) basis
    # X(t) + i Y(t) = c e^{-it} Z_A = c (cos t - i sin t)(Z_re + i Z_im)
    # X(t) = c (Z_re cos t + Z_im sin t), Y(t) = c (Z_im cos t - Z_re sin t)
    X_cos, X_sin = c_coup * Z_A.re, c_coup * Z_A.im
    Y_cos, Y_sin = c_coup * Z_A.im, -c_coup * Z_A.re
    # Check X' = Y, Y' = -X (deriv of (a cos + b sin) is (b cos - a sin))
    assert (X_sin, -X_cos) == (Y_cos, Y_sin)
    assert (Y_sin, -Y_cos) == (-X_cos, -X_sin)

    # y(t) = -X(t) = -(c/10)(3 cos t + sin t)
    assert (-X_cos / c_coup, -X_sin / c_coup) == (F(-3, 10), F(-1, 10))
    y_at_0 = -X_cos  # -3c/10
    y_at_pi2 = -X_sin  # -c/10
    y_at_pi = X_cos  # +3c/10
    assert y_at_0 == F(-3, 10) * c_coup
    assert y_at_pi2 == F(-1, 10) * c_coup
    assert y_at_pi == F(3, 10) * c_coup

    # Check R_s^*(t) = (X(t) + s Y(t)) F(s) - X(t) satisfies (evol) for every s
    B_R_cos, B_R_sin = F(0), F(0)
    for s, b_j in zip(rates_B, coeffs_B):
        Fs = K_r(s, F(1))
        Rs_cos = (X_cos + s * Y_cos) * Fs - X_cos
        Rs_sin = (X_sin + s * Y_sin) * Fs - X_sin
        # Initial value R_s^*(0) == H_s
        Hs = H_s_eval(rates_A, coeffs_A, s, m_fn)
        assert Rs_cos == Hs
        # ODE: (R_s^*)' + s R_s^* == -s X(t) == s y(t)
        dRs_cos, dRs_sin = Rs_sin, -Rs_cos
        assert dRs_cos + s * Rs_cos == -s * X_cos
        assert dRs_sin + s * Rs_sin == -s * X_sin
        # Accumulate B[R_s^*(t)]
        B_R_cos += b_j * Rs_cos
        B_R_sin += b_j * Rs_sin
    assert B_R_cos == 0 and B_R_sin == 0

    # Verify explicit 4x4 uniqueness ODE matrix M: E' = M E with delta = B[s E]/B[s]
    M_uniq = [
        [
            rates_B[i] * (coeffs_B[j] * rates_B[j] / gp_0 - (1 if i == j else 0))
            for j in range(4)
        ]
        for i in range(4)
    ]
    # Verify constraint vector b^T is a left zero eigenvector of M_uniq (preserves B[E]=0)
    for j in range(4):
        assert sum(coeffs_B[i] * M_uniq[i][j] for i in range(4)) == 0

    # 3. Section 5: Higher-order (n=2, 3) probe construction, division identity,
    #    and Proposition 3 edge-threshold obstruction for n < 2D
    # Verify division identity H_s(r^2 Q) = s^2 H_s(Q) + s^2 A[Q] - s A[r Q]
    Q_arb = lambda r: F(3) * r + F(5) / (r * r + F(2))
    for s_test in [F(1, 2), F(3), F(7, 3)]:
        lhs_div = H_s_eval(rates_A, coeffs_A, s_test, lambda r: r * r * Q_arb(r))
        rhs_div = (
            s_test * s_test * H_s_eval(rates_A, coeffs_A, s_test, Q_arb)
            + s_test * s_test * eval_drive_functional(rates_A, coeffs_A, Q_arb)
            - s_test
            * eval_drive_functional(rates_A, coeffs_A, lambda r: r * Q_arb(r))
        )
        assert lhs_div == rhs_div

    # Higher-order Theorem 2 verification for n = 2 (D = 1) and n = 3 (D = 1)
    for n_hi, D_hi, rates_hi in [
        (2, 1, [F(1), F(2), F(3), F(4), F(5)]),
        (3, 1, [F(1), F(2), F(3), F(4), F(5), F(6)]),
    ]:
        assert len(rates_hi) == n_hi + 3 and 2 * D_hi <= n_hi
        b_hi = residue_coeffs_1pz2_over_D(rates_hi)
        for k in range(n_hi):
            assert eval_drive_functional(rates_hi, b_hi, lambda s, kk=k: s**kk) == 0
        assert (
            eval_drive_functional(rates_hi, b_hi, lambda s, nn=n_hi: s**nn)
            == (-1) ** n_hi
        )
        assert harmonic_Z(rates_hi, b_hi) == QI(0)
        # Order-n drive A on first n+1 rates
        rA_hi = rates_hi[: n_hi + 1]
        cA_hi = residue_coeffs_1_over_D(rA_hi)
        P_hi = lambda s, dd=D_hi: sum(
            (F(k + 2) * (s ** (2 * k)) for k in range(dd + 1)), F(0)
        )
        m_hi = lambda s, p=P_hi, cc=c_coup: p(s) + cc * K_r(s, F(1))
        assert work_quad(rates_hi, b_hi, m_hi) == 0
        # Verify H_s(P) = 0 and R_s^*(0) = H_s(m), B[R_s^*] = 0
        ZA_hi = harmonic_Z(rA_hi, cA_hi)
        Xh_cos, Xh_sin = c_coup * ZA_hi.re, c_coup * ZA_hi.im
        Yh_cos, Yh_sin = c_coup * ZA_hi.im, -c_coup * ZA_hi.re
        sum_cos, sum_sin = F(0), F(0)
        for s, bj in zip(rates_hi, b_hi):
            assert H_s_eval(rA_hi, cA_hi, s, P_hi) == 0
            Fs = K_r(s, F(1))
            Rc = (Xh_cos + s * Yh_cos) * Fs - Xh_cos
            Rs = (Xh_sin + s * Yh_sin) * Fs - Xh_sin
            assert Rc == H_s_eval(rA_hi, cA_hi, s, m_hi)
            sum_cos += bj * Rc
            sum_sin += bj * Rs
        assert sum_cos == 0 and sum_sin == 0

    # Proposition 3: edge-threshold obstruction for n < 2D
    edge_obstruction_rows: list[dict] = []
    for D_ob, n_ob in [(1, 1), (2, 3)]:
        assert n_ob < 2 * D_ob
        rates_ob = [F(j + 1) for j in range(2 * D_ob + 3)]
        b_ob = residue_coeffs_1pz2_over_D(rates_ob)  # order 2D
        a_ob = [s * bj for s, bj in zip(rates_ob, b_ob)]  # A[v] = B[sv], order 2D-1 >= n
        for k in range(2 * D_ob):
            assert eval_drive_functional(rates_ob, b_ob, lambda s, kk=k: s**kk) == 0
        b_mom = eval_drive_functional(
            rates_ob, b_ob, lambda s, d2=2 * D_ob: s**d2
        )
        assert b_mom == (-1) ** (2 * D_ob) == F(1)
        for k in range(2 * D_ob - 1):
            assert eval_drive_functional(rates_ob, a_ob, lambda s, kk=k: s**kk) == 0
        assert harmonic_Z(rates_ob, b_ob) == QI(0)
        assert harmonic_Z(rates_ob, a_ob) == QI(0)

        p_D = F(5, 3)
        m_ob = lambda s, dd=D_ob, pd=p_D, cc=c_coup: (
            F(7)
            + sum((F(k + 1) * (s ** (2 * k)) for k in range(1, dd)), F(0))
            + pd * (s ** (2 * dd))
            + cc * K_r(s, F(1))
        )
        wB_ob = work_quad(rates_ob, b_ob, m_ob)
        wA_ob = work_quad(rates_ob, a_ob, m_ob)
        assert wB_ob == 0
        # Verify R_s(0) = H_s = -s p_D b
        R0_vals = [H_s_eval(rates_ob, a_ob, s, m_ob) for s in rates_ob]
        for s, r0 in zip(rates_ob, R0_vals):
            assert r0 == -s * p_D * b_mom
        # Limit as t -> 0+ of B[s^{2D-1} R_s(t)] = B[s^{2D-1} R_s(0)] = -p_D b^2 != 0
        lim_val = sum(
            bj * (s ** (2 * D_ob - 1)) * r0
            for s, bj, r0 in zip(rates_ob, b_ob, R0_vals)
        )
        assert lim_val == -p_D * b_mom * b_mom and lim_val != 0
        if D_ob == 1:
            assert wA_ob == -p_D * b_mom * b_mom / 2
        edge_obstruction_rows.append(
            {
                "D": D_ob,
                "n": n_ob,
                "num_rates": len(rates_ob),
                "b_moment": str(b_mom),
                "W_B": str(wB_ob),
                "W_A_over_pD": str(wA_ob / p_D),
                "limit_B_s2Dm1_Rs_over_pD": str(lim_val / p_D),
                "provenance": "[Calculated]",
            }
        )

    # 4. Section 6: common price Z(A_t) = e^{it} Z_A, W(A_0 + r B_t) and
    #    frozen-state countermodel (2 c |Z_A|^2 vs 0 at t = pi, r = 1, B = A)
    for s in [F(1), F(2), F(3, 2), F(7, 4)]:
        assert QI(0, 1) / QI(s, 1) == QI(1, s) * QI(K_r(s, F(1)), 0)

    # Verify B[R_s^*(t)] = X(t) Re Z_B + Y(t) Im Z_B for generic order-1 B2
    rates_B2 = [F(1), F(3)]
    coeffs_B2 = [F(1), F(-1)]
    Z_B2 = harmonic_Z(rates_B2, coeffs_B2)
    B2_R_cos, B2_R_sin = F(0), F(0)
    for s, bj in zip(rates_B2, coeffs_B2):
        Fs = K_r(s, F(1))
        B2_R_cos += bj * ((X_cos + s * Y_cos) * Fs - X_cos)
        B2_R_sin += bj * ((X_sin + s * Y_sin) * Fs - X_sin)
    assert B2_R_cos == X_cos * Z_B2.re + Y_cos * Z_B2.im
    assert B2_R_sin == X_sin * Z_B2.re + Y_sin * Z_B2.im

    # Frozen-state countermodel vs causal price at t = pi, r = 1, B = A
    # e^{-i pi} = -1
    causal_pi = (c_coup / 2) * (QI(-1) * Z_A + Z_A).norm_sq()
    frozen_pi = (c_coup / 2) * (Z_A + Z_A).norm_sq()
    assert causal_pi == 0
    assert frozen_pi == 2 * c_coup * Z_A.norm_sq()
    assert frozen_pi / c_coup == F(1, 5)  # 2 * (10/100) = 1/5

    # 5. Section 7: compact-support future probe p_z on (a, a+T)
    compact_probe_rows: list[dict] = []
    probe_specs = [
        (1, [F(1), F(2), F(3)], QI(1, 0), F(2)),
        (1, [F(1), F(2), F(3)], QI(0, 1), F(2)),
        (1, [F(1), F(2), F(3)], QI(F(3, 5), F(-4, 5)), F(2)),
        (1, [F(1), F(2), F(3)], QI(1, 0), F(3, 2)),
        (2, [F(1), F(2), F(3), F(4)], QI(1, 0), F(2)),
        (2, [F(1), F(2), F(3), F(4)], QI(0, 1), F(2)),
    ]
    for n_p, b_rates, z_target, exp_T in probe_specs:
        Q_e, U_e, V_e, B_e = build_compact_probe(n_p, b_rates, z_target, exp_T)
        # All rates strictly positive
        assert all(r > 0 for r in U_e)
        assert all(r > 0 for r in V_e)
        assert all(r > 0 for r in B_e)
        # U vanishes to order n+2 at 0; V vanishes to order n+2 at T
        for m_d in range(n_p + 2):
            assert exp_sum_eval_zero(U_e, m_d) == 0
            assert exp_sum_eval_at_expT(V_e, exp_T, m_d) == 0
        # B vanishes to order n at BOTH 0 and T
        max_zero_err = F(0)
        max_T_err = F(0)
        for m_d in range(n_p):
            e0 = abs(exp_sum_eval_zero(B_e, m_d))
            eT = abs(exp_sum_eval_at_expT(B_e, exp_T, m_d))
            assert e0 == 0 and eT == 0
            max_zero_err = max(max_zero_err, e0)
            max_T_err = max(max_T_err, eT)
        # Z_B == z_target exactly
        B_rates_list = list(B_e.keys())
        B_coeffs_list = list(B_e.values())
        Z_B_exact = harmonic_Z(B_rates_list, B_coeffs_list)
        assert Z_B_exact == z_target
        assert QI(exp_sum_eval_zero(V_e, 0), exp_sum_eval_zero(V_e, 1)) == z_target
        # Silent cut at T: V(T) + i V'(T) == 0 and shifted Z_{B_tilde} == 0
        vT = exp_sum_eval_at_expT(V_e, exp_T, 0)
        vpT = exp_sum_eval_at_expT(V_e, exp_T, 1)
        assert vT == 0 and vpT == 0
        B_tilde_coeffs = [c * (exp_T ** int(r)) for r, c in B_e.items()]
        assert harmonic_Z(B_rates_list, B_tilde_coeffs) == QI(0)

        # Exact analytic Fourier integral Z(p_z) = i e^{ia} int_0^T e^{iu} B(u) du:
        # int_0^T e^{iu} B(u) du = e^{iT} A_T - A_0 where A_T, A_0 in Q(i) are exact!
        A_T = sum(
            (QI(c * (exp_T ** int(r))) / QI(r, 1) for r, c in B_e.items()),
            QI(0),
        )
        A_0 = sum((QI(c) / QI(r, 1) for r, c in B_e.items()), QI(0))
        assert A_T == QI(0)
        assert QI(0, 1) * (-A_0) == -z_target

        # Cross-check float64 evaluation of the analytic integral (accounting for
        # cancellation scale max_term in high-degree (L+R)^{2n+3} sums)
        T_float = math.log(float(exp_T))
        a_delay = 0.7
        exp_ia = cmath.exp(1j * a_delay)
        exp_iT = cmath.exp(1j * T_float)
        Z_integral = 0j
        max_term = 1.0
        for r, c in B_e.items():
            rf = float(r)
            cf = float(c)
            e_rT = float(exp_T ** int(r))
            max_term = max(max_term, abs(cf * e_rT))
            Z_integral += cf * (e_rT * exp_iT - 1.0) / complex(rf, 1.0)
        Z_p_analytic = 1j * exp_ia * Z_integral
        Z_p_expected = -exp_ia * z_target.to_complex()
        analytic_err = abs(Z_p_analytic - Z_p_expected)
        assert analytic_err < max_term * 1e-13

        # Short-pulse peak bound sup |p| >= |Re z| / T^2 using exact rational
        # evaluation at y_k = e^{u_k} = 1 + (e^T - 1) * k / 40 (zero cancellation)
        peak_exact = F(0)
        for idx in range(41):
            yk = F(1) + (exp_T - 1) * F(idx, 40)
            val_u = sum((c * (yk ** int(r)) for r, c in B_e.items()), F(0))
            if abs(val_u) > peak_exact:
                peak_exact = abs(val_u)
        peak_sample = float(peak_exact)
        bound_val = abs(float(z_target.re)) / (T_float * T_float)
        assert peak_sample >= bound_val

        compact_probe_rows.append(
            {
                "n": n_p,
                "exp_T": str(exp_T),
                "z": repr(z_target),
                "num_terms": len(B_e),
                "max_zero_deriv_err": str(max_zero_err),
                "max_T_deriv_err": str(max_T_err),
                "Z_B_match": "true",
                "silent_T_err": "0",
                "exact_A_T": repr(A_T),
                "exact_i_neg_A_0": repr(QI(0, 1) * (-A_0)),
                "peak_B": f"{peak_sample:.6f}",
                "bound_Re_z_over_T2": f"{bound_val:.6f}",
                "bound_holds": "true",
                "provenance": "[Calculated]",
            }
        )

    # Verify work readout formula from D, D_1, D_i (exact rational for rational e^{-ia} Z_A)
    w_exact = QI(F(3, 10), F(-7, 10))
    D_ex = (c_coup / 2) * w_exact.norm_sq()
    D1_ex = (c_coup / 2) * (w_exact - QI(1, 0)).norm_sq()
    Di_ex = (c_coup / 2) * (w_exact - QI(0, 1)).norm_sq()
    w_rec = QI(
        (D_ex + c_coup / 2 - D1_ex) / c_coup,
        (D_ex + c_coup / 2 - Di_ex) / c_coup,
    )
    assert w_rec == w_exact
    # Energy return at z = e^{-ia} Z_A gives zero total work
    assert (c_coup / 2) * (w_exact - w_exact).norm_sq() == 0

    # Also test readout using exact QI Fourier coefficients of p_1 and p_i at delay a = 0.7
    _, _, _, B_p1 = build_compact_probe(1, [F(1), F(2), F(3)], QI(1, 0), F(2))
    _, _, _, B_pi = build_compact_probe(1, [F(1), F(2), F(3)], QI(0, 1), F(2))
    a_d = 0.7
    Tf = math.log(2.0)

    def Z_pulse_exact_split(B_dict: dict[F, F], a_val: float) -> complex:
        A_T_loc = sum((QI(c * (F(2) ** int(r))) / QI(r, 1) for r, c in B_dict.items()), QI(0))
        A_0_loc = sum((QI(c) / QI(r, 1) for r, c in B_dict.items()), QI(0))
        return 1j * cmath.exp(1j * a_val) * (
            cmath.exp(1j * Tf) * A_T_loc.to_complex() - A_0_loc.to_complex()
        )

    ZA_c = Z_A.to_complex()
    cf = float(c_coup)
    D_num = 0.5 * cf * abs(ZA_c) ** 2
    D1_num = 0.5 * cf * abs(ZA_c + Z_pulse_exact_split(B_p1, a_d)) ** 2
    Di_num = 0.5 * cf * abs(ZA_c + Z_pulse_exact_split(B_pi, a_d)) ** 2
    rec_num = complex((D_num + 0.5 * cf - D1_num) / cf, (D_num + 0.5 * cf - Di_num) / cf)
    exp_num = cmath.exp(-1j * a_d) * ZA_c
    assert abs(rec_num - exp_num) < 1e-14

    leading_example_rows = [
        {"quantity": "g_coefficients_6x_residues", "value": "2,-15,30,-17", "provenance": "[Calculated]"},
        {"quantity": "g_at_0_minus", "value": str(g_0), "provenance": "[Calculated]"},
        {"quantity": "g_prime_at_0_minus", "value": str(gp_0), "provenance": "[Calculated]"},
        {"quantity": "Z_A", "value": repr(Z_A), "provenance": "[Calculated]"},
        {"quantity": "W_A_over_c", "value": str(W_A / c_coup), "provenance": "[Calculated]"},
        {"quantity": "Z_B", "value": repr(Z_B), "provenance": "[Calculated]"},
        {"quantity": "W_B_over_c", "value": str(W_B / c_coup), "provenance": "[Calculated]"},
        {"quantity": "y_0_plus_over_c", "value": str(y_at_0 / c_coup), "provenance": "[Calculated]"},
        {"quantity": "y_pi_over_2_over_c", "value": str(y_at_pi2 / c_coup), "provenance": "[Calculated]"},
        {"quantity": "y_pi_over_c", "value": str(y_at_pi / c_coup), "provenance": "[Calculated]"},
        {"quantity": "causal_work_A0_plus_Api_over_c", "value": str(causal_pi / c_coup), "provenance": "[Calculated]"},
        {"quantity": "frozen_countermodel_A0_plus_Api_over_c", "value": str(frozen_pi / c_coup), "provenance": "[Calculated]"},
        {"quantity": "causal_work_and_preparation_law", "value": "W = int f' y >= 0 on superpositions", "provenance": "[Assumed]"},
    ]

    return {
        "paper6_leading_example": leading_example_rows,
        "paper6_edge_obstruction": edge_obstruction_rows,
        "paper6_compact_probes": compact_probe_rows,
    }


def calculate_part2() -> dict[str, list[dict]]:
    """Run all Part 2 verifications and return CSV-ready provenance-tagged tables."""
    if not __debug__:
        raise RuntimeError(
            "verify_part2 requires assertions enabled (do not run with -O)"
        )
    tables: dict[str, list[dict]] = {}
    tables.update(verify_paper4())
    tables.update(verify_paper5())
    tables.update(verify_paper6())
    return tables


if __name__ == "__main__":
    results = calculate_part2()
    total_rows = sum(len(rows) for rows in results.values())
    print(f"All Part 2 assertions passed ({len(results)} tables, {total_rows} rows):")
    for name, rows in results.items():
        print(f"  - {name}: {len(rows)} rows")
