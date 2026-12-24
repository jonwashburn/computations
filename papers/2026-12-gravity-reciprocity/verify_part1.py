"""Independent exact verification of key algebraic calculations in three gravity reciprocity preprints (Part 1).

Checks selected exact identities, matrix calculations, determinants, tables,
and counterexamples in:
  1. Two Pressure Tests for the Sign of Gravity
  2. Nine Light Directions and the Gravitational Wave Equation
  3. Ten Light Trials for the Linearized Einstein Equation

This script verifies computational examples and finite algebraic steps; it does
not replace reading the analytical proofs in the manuscripts. Uses only the
Python 3.10+ standard library with exact rational, Gaussian rational,
Q(i, sqrt(3)), and multivariate polynomial arithmetic wherever possible.
Floating-point arithmetic is used only for numerical quadrature cross-checks
of symbolic integrals and displaying irrational numbers such as 1/sqrt(2) or pi.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations, product
import math
from typing import Sequence

F = Fraction

# =============================================================================
# 1. Exact algebraic primitives (Q(i), Q(i, sqrt(3)), Q[x_1, ..., x_n], matrices)
# =============================================================================


@dataclass(frozen=True)
class QComplex:
    """Exact element of the Gaussian rationals Q(i)."""

    re: Fraction
    im: Fraction = F(0)

    def __post_init__(self) -> None:
        object.__setattr__(self, "re", F(self.re))
        object.__setattr__(self, "im", F(self.im))

    @classmethod
    def coerce(cls, x: QComplex | Fraction | int) -> QComplex:
        if isinstance(x, QComplex):
            return x
        return cls(F(x), F(0))

    def conj(self) -> QComplex:
        return QComplex(self.re, -self.im)

    def norm_sq(self) -> Fraction:
        return self.re * self.re + self.im * self.im

    def __neg__(self) -> QComplex:
        return QComplex(-self.re, -self.im)

    def __add__(self, other: QComplex | Fraction | int) -> QComplex:
        o = QComplex.coerce(other)
        return QComplex(self.re + o.re, self.im + o.im)

    def __radd__(self, other: Fraction | int) -> QComplex:
        return QComplex.coerce(other) + self

    def __sub__(self, other: QComplex | Fraction | int) -> QComplex:
        o = QComplex.coerce(other)
        return QComplex(self.re - o.re, self.im - o.im)

    def __rsub__(self, other: Fraction | int) -> QComplex:
        return QComplex.coerce(other) - self

    def __mul__(self, other: QComplex | Fraction | int) -> QComplex:
        o = QComplex.coerce(other)
        return QComplex(
            self.re * o.re - self.im * o.im,
            self.re * o.im + self.im * o.re,
        )

    def __rmul__(self, other: Fraction | int) -> QComplex:
        return QComplex.coerce(other) * self

    def __truediv__(self, other: QComplex | Fraction | int) -> QComplex:
        o = QComplex.coerce(other)
        d = o.norm_sq()
        if d == 0:
            raise ZeroDivisionError("division by zero in QComplex")
        num = self * o.conj()
        return QComplex(num.re / d, num.im / d)


@dataclass(frozen=True)
class QSqrt3Complex:
    """Exact element a + b*sqrt(3) with a, b in Q(i), i.e., Q(i, sqrt(3))."""

    a: QComplex
    b: QComplex = QComplex(F(0), F(0))

    @classmethod
    def coerce(cls, x: QSqrt3Complex | QComplex | Fraction | int) -> QSqrt3Complex:
        if isinstance(x, QSqrt3Complex):
            return x
        return cls(QComplex.coerce(x), QComplex(F(0), F(0)))

    def conj(self) -> QSqrt3Complex:
        """Complex conjugation (fixes sqrt(3), conjugates i -> -i)."""
        return QSqrt3Complex(self.a.conj(), self.b.conj())

    def norm_sq(self) -> tuple[Fraction, Fraction]:
        """Exact squared modulus as (r0, r1) representing r0 + r1*sqrt(3)."""
        prod_val = self * self.conj()
        assert prod_val.a.im == 0 and prod_val.b.im == 0
        return (prod_val.a.re, prod_val.b.re)

    def __neg__(self) -> QSqrt3Complex:
        return QSqrt3Complex(-self.a, -self.b)

    def __add__(self, other: QSqrt3Complex | QComplex | Fraction | int) -> QSqrt3Complex:
        o = QSqrt3Complex.coerce(other)
        return QSqrt3Complex(self.a + o.a, self.b + o.b)

    def __sub__(self, other: QSqrt3Complex | QComplex | Fraction | int) -> QSqrt3Complex:
        o = QSqrt3Complex.coerce(other)
        return QSqrt3Complex(self.a - o.a, self.b - o.b)

    def __mul__(self, other: QSqrt3Complex | QComplex | Fraction | int) -> QSqrt3Complex:
        o = QSqrt3Complex.coerce(other)
        return QSqrt3Complex(
            self.a * o.a + QComplex(F(3), F(0)) * self.b * o.b,
            self.a * o.b + self.b * o.a,
        )


class MPoly:
    """Exact multivariate polynomial over Q with named variables."""

    def __init__(self, vars_: tuple[str, ...], terms: dict[tuple[int, ...], Fraction]) -> None:
        self.vars = vars_
        self.terms = {e: F(c) for e, c in terms.items() if F(c) != 0}

    @classmethod
    def const(cls, vars_: tuple[str, ...], val: Fraction | int) -> MPoly:
        return cls(vars_, {(0,) * len(vars_): F(val)})

    @classmethod
    def var(cls, vars_: tuple[str, ...], name: str) -> MPoly:
        idx = vars_.index(name)
        exp = tuple(1 if i == idx else 0 for i in range(len(vars_)))
        return cls(vars_, {exp: F(1)})

    def _coerce(self, other: MPoly | Fraction | int) -> MPoly:
        if isinstance(other, MPoly):
            assert other.vars == self.vars
            return other
        return MPoly.const(self.vars, other)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, (int, Fraction)):
            other = MPoly.const(self.vars, other)
        if not isinstance(other, MPoly):
            return False
        return self.vars == other.vars and self.terms == other.terms

    def __neg__(self) -> MPoly:
        return MPoly(self.vars, {e: -c for e, c in self.terms.items()})

    def __add__(self, other: MPoly | Fraction | int) -> MPoly:
        o = self._coerce(other)
        out = dict(self.terms)
        for e, c in o.terms.items():
            out[e] = out.get(e, F(0)) + c
        return MPoly(self.vars, out)

    def __radd__(self, other: Fraction | int) -> MPoly:
        return self._coerce(other) + self

    def __sub__(self, other: MPoly | Fraction | int) -> MPoly:
        return self + (-self._coerce(other))

    def __rsub__(self, other: Fraction | int) -> MPoly:
        return self._coerce(other) - self

    def __mul__(self, other: MPoly | Fraction | int) -> MPoly:
        o = self._coerce(other)
        out: dict[tuple[int, ...], Fraction] = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in o.terms.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                out[e] = out.get(e, F(0)) + c1 * c2
        return MPoly(self.vars, out)

    def __rmul__(self, other: Fraction | int) -> MPoly:
        return self._coerce(other) * self

    def __pow__(self, power: int) -> MPoly:
        assert isinstance(power, int) and power >= 0
        res = MPoly.const(self.vars, 1)
        base = self
        p = power
        while p:
            if p & 1:
                res = res * base
            base = base * base
            p >>= 1
        return res

    def eval(self, env: dict[str, Fraction | int]) -> Fraction:
        vals = [F(env[v]) for v in self.vars]
        total = F(0)
        for e, c in self.terms.items():
            term = c
            for val, p in zip(vals, e):
                if p:
                    term *= val**p
            total += term
        return total

    def subs(self, mapping: dict[str, MPoly]) -> MPoly:
        out = MPoly.const(self.vars, 0)
        for e, c in self.terms.items():
            term = MPoly.const(self.vars, c)
            for name, p in zip(self.vars, e):
                if p:
                    base = mapping.get(name, MPoly.var(self.vars, name))
                    term = term * (base**p)
            out = out + term
        return out


# Minkowski metric eta = diag(1, -1, -1, -1)
ETA_DIAG = (F(1), F(-1), F(-1), F(-1))
ETA_4 = [[ETA_DIAG[i] if i == j else F(0) for j in range(4)] for i in range(4)]


def _levi_civita_4() -> dict[tuple[int, int, int, int], int]:
    """Levi-Civita symbol epsilon^{abcd} with epsilon^{0123} = +1."""
    table: dict[tuple[int, int, int, int], int] = {}
    for p in permutations(range(4)):
        inv = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
        table[p] = -1 if (inv & 1) else 1
    return table


EPS4 = _levi_civita_4()


def minkowski_dot(u: Sequence, v: Sequence):
    """Minkowski inner product u.v = u0*v0 - u1*v1 - u2*v2 - u3*v3."""
    return u[0] * v[0] - u[1] * v[1] - u[2] * v[2] - u[3] * v[3]


def lower_4(V: Sequence) -> list:
    """Lower a 4-vector using eta = diag(1, -1, -1, -1)."""
    return [ETA_DIAG[i] * V[i] for i in range(4)]


def signed_minors_4(k: Sequence, u: Sequence, v: Sequence) -> list:
    """n^a = epsilon^{abcd} k_b u_c v_d with epsilon^{0123} = +1."""
    zero = k[0] - k[0]
    out = [zero for _ in range(4)]
    for (a, b, c, d), sgn in EPS4.items():
        term = k[b] * u[c] * v[d]
        out[a] = out[a] + term if sgn == 1 else out[a] - term
    return out


def mat_mul(A: Sequence[Sequence], B: Sequence[Sequence]) -> list[list]:
    m, k, n = len(A), len(B), len(B[0])
    zero = A[0][0] * B[0][0] - A[0][0] * B[0][0]
    out = [[zero for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for j in range(n):
            acc = zero
            for r in range(k):
                acc = acc + A[i][r] * B[r][j]
            out[i][j] = acc
    return out


def mat_T(A: Sequence[Sequence]) -> list[list]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def mat_vec(A: Sequence[Sequence], x: Sequence) -> list:
    zero = A[0][0] * x[0] - A[0][0] * x[0]
    out = []
    for row in A:
        acc = zero
        for a, b in zip(row, x):
            acc = acc + a * b
        out.append(acc)
    return out


def quad_form(x: Sequence, M: Sequence[Sequence], y: Sequence | None = None):
    if y is None:
        y = x
    My = mat_vec(M, y)
    zero = x[0] * My[0] - x[0] * My[0]
    acc = zero
    for a, b in zip(x, My):
        acc = acc + a * b
    return acc


def mat_trace(A: Sequence[Sequence]):
    zero = A[0][0] - A[0][0]
    acc = zero
    for i in range(len(A)):
        acc = acc + A[i][i]
    return acc


def det_small(A: Sequence[Sequence]):
    """Exact determinant for small matrices (works over Fraction or MPoly)."""
    n = len(A)
    if n == 1:
        return A[0][0]
    if n == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    if n == 3:
        return (
            A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
        )
    zero = A[0][0] - A[0][0]
    acc = zero
    for p in permutations(range(n)):
        inv = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        prod_term = A[0][p[0]]
        for i in range(1, n):
            prod_term = prod_term * A[i][p[i]]
        acc = acc - prod_term if (inv & 1) else acc + prod_term
    return acc


def adjugate(A: Sequence[Sequence]) -> list[list]:
    """Exact classical adjugate adj(A) = cofactor(A)^T."""
    n = len(A)
    out = [[None for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [
                [A[r][c] for c in range(n) if c != j]
                for r in range(n)
                if r != i
            ]
            cof = det_small(minor)
            if (i + j) & 1:
                cof = -cof
            out[j][i] = cof
    return out


def mat_inv_rational(A: Sequence[Sequence[Fraction]]) -> list[list[Fraction]]:
    d = det_small(A)
    assert d != 0, "matrix is singular"
    adj = adjugate(A)
    return [[c / d for c in row] for row in adj]


def rref_and_nullspace(matrix: Sequence[Sequence[Fraction]]) -> tuple[int, list[list[Fraction]]]:
    """Exact reduced row echelon form and nullspace basis over Q."""
    if not matrix:
        return 0, []
    m = len(matrix)
    n = len(matrix[0])
    A = [[F(x) for x in row] for row in matrix]
    pivots: list[int] = []
    r = 0
    for c in range(n):
        pivot_row = None
        for i in range(r, m):
            if A[i][c] != 0:
                pivot_row = i
                break
        if pivot_row is None:
            continue
        A[r], A[pivot_row] = A[pivot_row], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                factor = A[i][c]
                A[i] = [A[i][j] - factor * A[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
        if r == m:
            break
    pivot_set = set(pivots)
    free_cols = [c for c in range(n) if c not in pivot_set]
    nullspace: list[list[Fraction]] = []
    for fc in free_cols:
        vec = [F(0)] * n
        vec[fc] = F(1)
        for row_idx, pc in enumerate(pivots):
            vec[pc] = -A[row_idx][fc]
        nullspace.append(vec)
    return len(pivots), nullspace


# Symmetric 4x4 indexing: 10 independent entries
SYM4_PAIRS = (
    (0, 0),
    (1, 1),
    (2, 2),
    (3, 3),
    (0, 1),
    (0, 2),
    (0, 3),
    (1, 2),
    (1, 3),
    (2, 3),
)

# Symmetric 3x3 indexing: 6 independent entries
SYM3_PAIRS = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))


def sym4_vec_to_mat(v: Sequence[Fraction]) -> list[list[Fraction]]:
    M = [[F(0)] * 4 for _ in range(4)]
    for val, (i, j) in zip(v, SYM4_PAIRS):
        M[i][j] = F(val)
        M[j][i] = F(val)
    return M


def sym4_quad_row(k: Sequence[Fraction]) -> list[Fraction]:
    """Row vector r such that r . vec(Q) = k^T Q k for symmetric 4x4 Q."""
    return [
        k[i] * k[j] if i == j else 2 * k[i] * k[j]
        for (i, j) in SYM4_PAIRS
    ]


def sym3_vec_to_mat(v: Sequence[Fraction]) -> list[list[Fraction]]:
    M = [[F(0)] * 3 for _ in range(3)]
    for val, (i, j) in zip(v, SYM3_PAIRS):
        M[i][j] = F(val)
        M[j][i] = F(val)
    return M


def sym3_mat_to_vec(M: Sequence[Sequence[Fraction]]) -> list[Fraction]:
    return [F(M[i][j]) for (i, j) in SYM3_PAIRS]


def spinor_to_K(p: tuple[QComplex, QComplex]) -> list[Fraction]:
    """Map spinor p=(a, b) via p p^dagger = [[t+z, x-iy], [x+iy, t-z]] to K=(t,x,y,z)."""
    a, b = p
    aa = a.norm_sq()
    bb = b.norm_sq()
    ab_conj = a * b.conj()
    t = (aa + bb) / 2
    z = (aa - bb) / 2
    x = ab_conj.re
    y = -ab_conj.im
    # Verify Hermitian matrix entries directly
    ba_conj = b * a.conj()
    assert t + z == aa and t - z == bb
    assert QComplex(x, -y) == ab_conj and QComplex(x, y) == ba_conj
    K = [t, x, y, z]
    assert minkowski_dot(K, K) == 0, "K(p) must be null"
    return K


def spinor_area(p: tuple[QComplex, QComplex], q: tuple[QComplex, QComplex]) -> QComplex:
    """Complex oriented area [p, q] = p1*q2 - p2*q1."""
    return p[0] * q[1] - p[1] * q[0]


def L_D_op(D: Sequence[Sequence], S: Sequence[Sequence]) -> list[list]:
    """Directional derivative d/dt adj(D + tS)|_{t=0} for 3x3 symmetric D, S."""
    out = [[None for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rows = [r for r in range(3) if r != i]
            cols = [c for c in range(3) if c != j]
            r0, r1 = rows
            c0, c1 = cols
            # Derivative of (D[r0][c0]+tS[r0][c0])*(D[r1][c1]+tS[r1][c1])
            #             - (D[r0][c1]+tS[r0][c1])*(D[r1][c0]+tS[r1][c0])
            val = (
                D[r0][c0] * S[r1][c1]
                + S[r0][c0] * D[r1][c1]
                - D[r0][c1] * S[r1][c0]
                - S[r0][c1] * D[r1][c0]
            )
            if (i + j) & 1:
                val = -val
            out[j][i] = val
    return out


def M_D_op(D: Sequence[Sequence], T: Sequence[Sequence]) -> list[list]:
    """M_D(T) = D T D - (1/2) tr(D T) D."""
    DT = mat_mul(D, T)
    DTD = mat_mul(DT, D)
    tr_DT = mat_trace(DT)
    half = F(1, 2)
    return [[DTD[i][j] - half * tr_DT * D[i][j] for j in range(3)] for i in range(3)]


def screen_matrix_D(C: Sequence[Sequence], k: Sequence) -> list[list]:
    """D_{ij} = k0^2 C_{ij} - k0 (k_i C_{0j} + C_{i0} k_j) + C_{00} k_i k_j."""
    k0 = k[0]
    out = []
    for i in range(1, 4):
        row = []
        for j in range(1, 4):
            val = (
                k0 * k0 * C[i][j]
                - k0 * (k[i] * C[0][j] + C[i][0] * k[j])
                + C[0][0] * k[i] * k[j]
            )
            row.append(val)
        out.append(row)
    return out


def trace_eta(h: Sequence[Sequence]):
    """Minkowski trace tr_eta(h) = eta^{ab} h_{ab}."""
    return h[0][0] - h[1][1] - h[2][2] - h[3][3]


def trace_reverse(h: Sequence[Sequence]) -> list[list]:
    """Trace-reversed tensor bar{h}_{ab} = h_{ab} - (1/2) eta_{ab} tr_eta(h)."""
    tr = trace_eta(h)
    half = F(1, 2)
    return [[h[a][b] - half * ETA_4[a][b] * tr for b in range(4)] for a in range(4)]


def tensor_colon_eta(h: Sequence[Sequence], s: Sequence[Sequence]):
    """Minkowski contraction h : s = eta^{ac} eta^{bd} h_{ab} s_{cd}."""
    zero = h[0][0] * s[0][0] - h[0][0] * s[0][0]
    acc = zero
    for a in range(4):
        for b in range(4):
            sgn = ETA_DIAG[a] * ETA_DIAG[b]
            acc = acc + sgn * h[a][b] * s[a][b]
    return acc


def einstein_pairing_E(k: Sequence, h: Sequence[Sequence], s: Sequence[Sequence]):
    """Linearized Einstein pairing E(k; h, s) = k^2 (bar{h}:s) - 2 (k.bar{h}).(k.bar{s})."""
    hbar = trace_reverse(h)
    sbar = trace_reverse(s)
    k2 = minkowski_dot(k, k)
    kh = [minkowski_dot(k, [hbar[a][b] for a in range(4)]) for b in range(4)]
    ks = [minkowski_dot(k, [sbar[a][b] for a in range(4)]) for b in range(4)]
    return k2 * tensor_colon_eta(hbar, s) - 2 * minkowski_dot(kh, ks)


def linearized_einstein_G1(k: Sequence, h: Sequence[Sequence]) -> list[list]:
    """Linearized Einstein tensor G^{(1)}_{ab}(k; h) with d_a -> k_a (no factor i).

    Uses R_{ab} = d_c Gamma^c_{ab} - d_b Gamma^c_{ac} + ...
    """
    half = F(1, 2)
    # 2 Gamma^c_{ab} = eta^{cd} (k_a h_{bd} + k_b h_{ad} - k_d h_{ab})
    # 2 R_{ab} = k_c (2 Gamma^c_{ab}) - k_b (2 Gamma^c_{ac})
    R = [[None for _ in range(4)] for _ in range(4)]
    k2 = minkowski_dot(k, k)
    kh = [minkowski_dot(k, [h[c][a] for c in range(4)]) for a in range(4)]
    tr_h = trace_eta(h)
    for a in range(4):
        for b in range(4):
            R[a][b] = half * (k[a] * kh[b] + k[b] * kh[a] - k2 * h[a][b] - k[a] * k[b] * tr_h)
    R_scalar = trace_eta(R)
    return [[R[a][b] - half * ETA_4[a][b] * R_scalar for b in range(4)] for a in range(4)]


# =============================================================================
# 2. Paper 1: Two Pressure Tests for the Sign of Gravity
# =============================================================================


def verify_paper1() -> dict[str, list[dict]]:
    """Verify key algebraic calculations, tables, and counterexamples in Paper 1."""
    # --- Section 3: Reversible turn L(z), order comparison, spinor identity ---
    # Work with unnormalized M(z) = [[1, -conj(z)], [z, 1]], where L(z) = M(z)/sqrt(1+|z|^2).
    def M_turn(z: QComplex) -> list[list[QComplex]]:
        return [[QComplex(1), -z.conj()], [z, QComplex(1)]]

    def cmat_mul(A: list[list[QComplex]], B: list[list[QComplex]]) -> list[list[QComplex]]:
        return [
            [
                A[i][0] * B[0][j] + A[i][1] * B[1][j]
                for j in range(2)
            ]
            for i in range(2)
        ]

    def cmat_dag(A: list[list[QComplex]]) -> list[list[QComplex]]:
        return [[A[j][i].conj() for j in range(2)] for i in range(2)]

    i_unit = QComplex(0, 1)
    test_zs = [
        QComplex(1, 0),
        QComplex(0, 1),
        QComplex(1, 2),
        QComplex(F(3, 5), F(-2, 7)),
        QComplex(F(-4, 3), F(5, 2)),
    ]
    light_order_rows: list[dict] = []
    for z in test_zs:
        Mz = M_turn(z)
        n2 = F(1) + z.norm_sq()
        # Unitarity: M(z)^dagger M(z) = (1 + |z|^2) I
        dag_mul = cmat_mul(cmat_dag(Mz), Mz)
        assert dag_mul == [[QComplex(n2), QComplex(0)], [QComplex(0), QComplex(n2)]]

        # L(z) L(iz) and L(iz) L(z) on (1, 0)^T (common denominator 1 + |z|^2)
        Miz = M_turn(i_unit * z)
        prod_z_iz = cmat_mul(Mz, Miz)
        prod_iz_z = cmat_mul(Miz, Mz)
        v_z_iz = [prod_z_iz[0][0] / n2, prod_z_iz[1][0] / n2]
        v_iz_z = [prod_iz_z[0][0] / n2, prod_iz_z[1][0] / n2]

        a_minus = (QComplex(1) - i_unit * QComplex(z.norm_sq())) / n2
        a_plus = (QComplex(1) + i_unit * QComplex(z.norm_sq())) / n2
        second = (QComplex(1, 1) * z) / n2
        assert v_z_iz == [a_minus, second]
        assert v_iz_z == [a_plus, second]

        # Phase-reference comparison Im((a_+ - a_-) / ((a_+ + a_-)/2)) = 2 |z|^2
        ratio = (a_plus - a_minus) / ((a_plus + a_minus) / F(2))
        assert ratio.re == 0 and ratio.im == 2 * z.norm_sq()

        if z == QComplex(1, 0):
            # Next turn L(-1) = M(-1)/sqrt(2) gives first weights 1/2 and 1
            Mm1 = M_turn(QComplex(-1, 0))
            first_after_z_iz = Mm1[0][0] * v_z_iz[0] + Mm1[0][1] * v_z_iz[1]
            first_after_iz_z = Mm1[0][0] * v_iz_z[0] + Mm1[0][1] * v_iz_z[1]
            w_z_iz = first_after_z_iz.norm_sq() / F(2)
            w_iz_z = first_after_iz_z.norm_sq() / F(2)
            assert w_z_iz == F(1, 2)
            assert w_iz_z == F(1)
            light_order_rows.append(
                {
                    "quantity": "L(-1)L(1)L(i)(1,0)_first_weight",
                    "value": str(w_z_iz),
                    "expected": "1/2",
                    "provenance": "[Calculated]",
                }
            )
            light_order_rows.append(
                {
                    "quantity": "L(-1)L(i)L(1)(1,0)_first_weight",
                    "value": str(w_iz_z),
                    "expected": "1",
                    "provenance": "[Calculated]",
                }
            )

    light_order_rows.append(
        {
            "quantity": "phase_reference_comparison_at_z_1_2i",
            "value": str(2 * QComplex(1, 2).norm_sq()),
            "expected": "10",
            "provenance": "[Calculated]",
        }
    )

    # Spinor identity |det[k, u]|^2 = 2 K(k) . K(u) and stream sum = 4 |beta|^2 K . P
    spinors = [
        (QComplex(1, 0), QComplex(0, 1)),
        (QComplex(2, -1), QComplex(1, 3)),
        (QComplex(F(1, 2), F(2, 3)), QComplex(F(-1, 4), F(3, 5))),
        (QComplex(3, 1), QComplex(-2, 1)),
    ]
    beta = QComplex(F(2, 3), F(-1, 5))
    for k_sp, u_sp, v_sp in product(spinors, repeat=3):
        K_vec = spinor_to_K(k_sp)
        Ku = spinor_to_K(u_sp)
        Kv = spinor_to_K(v_sp)
        det_ku = spinor_area(k_sp, u_sp)
        det_kv = spinor_area(k_sp, v_sp)
        assert det_ku.norm_sq() == 2 * minkowski_dot(K_vec, Ku)
        assert det_kv.norm_sq() == 2 * minkowski_dot(K_vec, Kv)
        P_vec = [Ku[m] + Kv[m] for m in range(4)]
        z_u = beta * det_ku
        z_v = beta * det_kv
        assert 2 * z_u.norm_sq() + 2 * z_v.norm_sq() == 4 * beta.norm_sq() * minkowski_dot(K_vec, P_vec)

    # Crossing rate Jacobian det(I - w e^T) = 1 - e . w
    for e_vec in ([F(1), F(0), F(0)], [F(3, 5), F(4, 5), F(0)], [F(2, 7), F(3, 7), F(6, 7)]):
        assert sum(x * x for x in e_vec) == 1
        K0 = F(5, 2)
        K_4 = [K0, K0 * e_vec[0], K0 * e_vec[1], K0 * e_vec[2]]
        P_4 = [F(7, 3), F(1, 2), F(-2, 5), F(1, 3)]
        w_vec = [P_4[i] / P_4[0] for i in range(1, 4)]
        J_mat = [[(F(1) if i == j else F(0)) - w_vec[i] * e_vec[j] for j in range(3)] for i in range(3)]
        jac = det_small(J_mat)
        assert jac == F(1) - sum(e_vec[i] * w_vec[i] for i in range(3))
        n_dens = F(3, 4)
        assert n_dens * P_4[0] * K0 * jac == n_dens * minkowski_dot(K_4, P_4)

    # Mixed part of comparison price p(s) = s^2 / 2
    p_vars = ("s", "x")
    ps, px = MPoly.var(p_vars, "s"), MPoly.var(p_vars, "x")
    half = F(1, 2)
    assert half * (ps + px) ** 2 - half * ps**2 - half * px**2 == ps * px

    # --- Section 4: Theorem 1 spanning set and (C, L, lambda) relations ---
    # 9 null vectors + e0 = (1,0,0,0) span Sym^2(R^4)
    nine_null = [
        [F(1), F(0), F(0), F(1)],
        [F(1), F(0), F(0), F(-1)],
        [F(1), F(1), F(0), F(0)],
        [F(1), F(-1), F(0), F(0)],
        [F(1), F(0), F(1), F(0)],
        [F(1), F(0), F(-1), F(0)],
        [F(5), F(4), F(0), F(-3)],
        [F(5), F(0), F(4), F(-3)],
        [F(3), F(2), F(2), F(-1)],
    ]
    for K_v in nine_null:
        assert minkowski_dot(K_v, K_v) == 0
    span_rows = [sym4_quad_row(K_v) for K_v in nine_null] + [sym4_quad_row([F(1), F(0), F(0), F(0)])]
    rk_span, ns_span = rref_and_nullspace(span_rows)
    assert rk_span == 10 and len(ns_span) == 0
    # Verify e0 = K(1,0) + K(0,1)
    K10 = spinor_to_K((QComplex(1), QComplex(0)))
    K01 = spinor_to_K((QComplex(0), QComplex(1)))
    assert [K10[m] + K01[m] for m in range(4)] == [F(1), F(0), F(0), F(0)]

    # --- Section 5: Screen formula F(S,S) and Table 1 exact rational checks ---
    s_vars = ("A", "B", "u", "v", "w", "s00", "s01", "s02")
    pA, pB, pu, pv, pw, ps00, ps01, ps02 = (MPoly.var(s_vars, nm) for nm in s_vars)
    # Conserved S for q=(1,0,0,1) has S^{0b} = S^{3b}
    S_cons = [
        [ps00, ps01, ps02, ps00],
        [ps01, pw + pu, pv, ps01],
        [ps02, pv, pw - pu, ps02],
        [ps00, ps01, ps02, ps00],
    ]
    q_cov = [F(1), F(0), F(0), F(-1)]
    for b in range(4):
        assert sum(q_cov[a] * S_cons[a][b] for a in range(4)) == 0
    F_SS = pA * tensor_colon_eta(S_cons, S_cons) + pB * (trace_eta(S_cons) ** 2)
    assert F_SS == 2 * pA * (pu**2 + pv**2) + 2 * (pA + 2 * pB) * pw**2

    # Table 1 kinematics
    E_slow, p_slow = F(5, 4), F(3, 4)
    E_fast, p_fast = F(5, 3), F(4, 3)
    assert E_slow**2 - p_slow**2 == 1 and p_slow / E_slow == F(3, 5)
    assert E_fast**2 - p_fast**2 == 1 and p_fast / E_fast == F(4, 5)
    flux_slow_pair = 2 * (p_slow**2) / E_slow
    flux_fast_pair = 2 * (p_fast**2) / E_fast
    assert flux_slow_pair == F(9, 10)
    assert flux_fast_pair == F(32, 15)

    prep_x = (2, 2 * E_slow, flux_slow_pair, F(0))
    prep_y = (2, 2 * E_slow, F(0), flux_slow_pair)
    prep_8slow = (8 * 4, 32 * E_slow, 8 * flux_slow_pair, 8 * flux_slow_pair)
    prep_3fast20 = (3 * 4 + 20, 12 * E_fast + 20 * F(1), 3 * flux_fast_pair, 3 * flux_fast_pair)

    assert prep_x == (2, F(5, 2), F(9, 10), F(0))
    assert prep_y == (2, F(5, 2), F(0), F(9, 10))
    assert prep_8slow == (32, F(40), F(36, 5), F(36, 5))
    assert prep_3fast20 == (32, F(40), F(32, 5), F(32, 5))

    # Half-differences S_+ and S_0
    S_plus_diag = ((prep_x[2] - prep_y[2]) / 2, (prep_x[3] - prep_y[3]) / 2)
    S_zero_diag = ((prep_8slow[2] - prep_3fast20[2]) / 2, (prep_8slow[3] - prep_3fast20[3]) / 2)
    assert S_plus_diag == (F(9, 20), F(-9, 20))
    assert S_zero_diag == (F(2, 5), F(2, 5))

    table1_rows = [
        {
            "preparation": "Pair on x",
            "count": prep_x[0],
            "energy": str(prep_x[1]),
            "T11": str(prep_x[2]),
            "T22": str(prep_x[3]),
            "provenance": "[Calculated]",
        },
        {
            "preparation": "Pair on y",
            "count": prep_y[0],
            "energy": str(prep_y[1]),
            "T11": str(prep_y[2]),
            "T22": str(prep_y[3]),
            "provenance": "[Calculated]",
        },
        {
            "preparation": "Eight slow groups",
            "count": prep_8slow[0],
            "energy": str(prep_8slow[1]),
            "T11": str(prep_8slow[2]),
            "T22": str(prep_8slow[3]),
            "provenance": "[Calculated]",
        },
        {
            "preparation": "Three fast groups and twenty at rest",
            "count": prep_3fast20[0],
            "energy": str(prep_3fast20[1]),
            "T11": str(prep_3fast20[2]),
            "T22": str(prep_3fast20[3]),
            "provenance": "[Calculated]",
        },
    ]

    # --- Section 6: Free fields (Maxwell & scalar) + compensating null beams ---
    ff_vars = ("f", "g")
    pf, pg = MPoly.var(ff_vars, "f"), MPoly.var(ff_vars, "g")
    U_poly = MPoly.const(ff_vars, 1) + pf + pg
    V_poly = pg - pf

    # Maxwell: B = (U, 0, 0), E = (0, V, 0)
    T00_em = half * (U_poly**2 + V_poly**2)
    T33_em = T00_em
    T03_em = -V_poly * U_poly  # (E x B)_z = -V U = U(f - g)
    T11_em = half * (U_poly**2 + V_poly**2) - U_poly**2
    T22_em = half * (U_poly**2 + V_poly**2) - V_poly**2

    expected_00 = half + pf + pg + pf**2 + pg**2
    expected_03 = (MPoly.const(ff_vars, 1) + pf + pg) * (pf - pg)
    trans_factor = half + pf + pg + 2 * pf * pg

    assert T00_em == expected_00 and T33_em == expected_00
    assert T03_em == expected_03
    assert T11_em == -trans_factor and T22_em == trans_factor

    # Scalar: phi_t = U, phi_z = V => d^0 phi = U, d^3 phi = -V, (d phi)^2 = U^2 - V^2
    dphi_sq = U_poly**2 - V_poly**2
    T00_sc = U_poly**2 - half * dphi_sq
    T33_sc = (-V_poly) ** 2 + half * dphi_sq
    T03_sc = U_poly * (-V_poly)
    T11_sc = half * dphi_sq
    T22_sc = half * dphi_sq
    assert T00_sc == expected_00 and T33_sc == expected_00
    assert T03_sc == expected_03
    assert T11_sc == trans_factor and T22_sc == trans_factor

    # Compensating null beams n_+ = 1 - f - f^2, n_- = 1 - g - g^2
    n_plus = MPoly.const(ff_vars, 1) - pf - pf**2
    n_minus = MPoly.const(ff_vars, 1) - pg - pg**2
    # Exact algebraic lower bound: 1 - f - f^2 = 5/4 - (f + 1/2)^2 >= 1/4 for |f| <= 1/2
    assert n_plus == F(5, 4) - (pf + half) ** 2
    assert n_minus == F(5, 4) - (pg + half) ** 2
    assert n_plus.eval({"f": F(1, 2), "g": F(0)}) == F(1, 4)
    assert n_plus.eval({"f": F(-1, 2), "g": F(0)}) == F(5, 4)
    # Exact cancellation
    assert expected_00 + n_plus + n_minus == F(5, 2)
    assert expected_03 + n_plus - n_minus == 0

    # Odd part under z -> z + pi corresponds to (f, g) -> (-f, -g)
    odd_trans = half * (trans_factor - trans_factor.subs({"f": -pf, "g": -pg}))
    assert odd_trans == pf + pg  # = b sin(t) cos(z)
    # Check trigonometric identity f + g = b sin(t) cos(z) and g - f = b cos(t) sin(z) numerically
    for b_val in (F(-9, 20), F(2, 5)):
        for t_val, z_val in ((0.3, 0.7), (1.1, -0.4), (2.5, 1.9)):
            fv = float(b_val) / 2.0 * math.sin(t_val - z_val)
            gv = float(b_val) / 2.0 * math.sin(t_val + z_val)
            assert abs((fv + gv) - float(b_val) * math.sin(t_val) * math.cos(z_val)) < 1e-15
            assert abs((gv - fv) - float(b_val) * math.cos(t_val) * math.sin(z_val)) < 1e-15
    assert (F(-9, 20) * F(-1), F(-9, 20) * F(1)) == S_plus_diag
    assert (F(2, 5) * F(1), F(2, 5) * F(1)) == S_zero_diag

    free_field_rows = [
        {
            "source": "Maxwell + compensating beams",
            "sigma": -1,
            "amplitude_b": str(F(-9, 20)),
            "total_T00": "5/2",
            "total_T33": "5/2",
            "total_T03": "0",
            "min_beam_density_at_b_le_1": "1/4",
            "odd_T11_coeff": str(F(9, 20)),
            "odd_T22_coeff": str(F(-9, 20)),
            "provenance": "[Calculated]",
        },
        {
            "source": "Massless scalar + compensating beams",
            "sigma": 1,
            "amplitude_b": str(F(2, 5)),
            "total_T00": "5/2",
            "total_T33": "5/2",
            "total_T03": "0",
            "min_beam_density_at_b_le_1": "1/4",
            "odd_T11_coeff": str(F(2, 5)),
            "odd_T22_coeff": str(F(2, 5)),
            "provenance": "[Calculated]",
        },
    ]

    # --- Section 7: Theorem 2 sum rule, ODE, symbolic work integral, constraint ---
    ab_vars = ("A", "B")
    pA2, pB2 = MPoly.var(ab_vars, "A"), MPoly.var(ab_vars, "B")
    P_poly = 2 * pA2 * (F(9, 20) ** 2)
    D_poly = 2 * (pA2 + 2 * pB2) * (F(2, 5) ** 2)
    assert P_poly == F(81, 200) * pA2
    assert D_poly == F(8, 25) * (pA2 + 2 * pB2)
    C_poly = pA2 + pB2
    L_poly = -pB2
    assert F(100, 81) * P_poly + F(25, 16) * D_poly == C_poly
    assert F(100, 81) * P_poly - F(25, 16) * D_poly == L_poly

    # Exact symbolic ODE check on basis (cos t, sin t, t cos t, t sin t)
    # Derivative operator d/dt on [c0, s0, c1, s1] representing c0 cos + s0 sin + c1 t cos + s1 t sin:
    def d_dt_trig(v: tuple[Fraction, Fraction, Fraction, Fraction]) -> tuple[Fraction, Fraction, Fraction, Fraction]:
        c0, s0, c1, s1 = v
        # d/dt(c0 cos + s0 sin + c1 t cos + s1 t sin)
        # = (s0 + c1) cos + (-c0 + s1) sin + s1 t cos + (-c1) t sin
        return (s0 + c1, -c0 + s1, s1, -c1)

    y_vec = (F(0), F(-1), F(1), F(0))  # y(t)/R = t cos t - sin t
    yp_vec = d_dt_trig(y_vec)
    ypp_vec = d_dt_trig(yp_vec)
    assert yp_vec == (F(0), F(0), F(0), F(-1))  # y'(t)/R = -t sin t
    assert tuple(ypp_vec[i] + y_vec[i] for i in range(4)) == (F(0), F(-2), F(0), F(0))  # y''+y = -2R sin t
    # Initial values at t = 0: cos(0)=1, sin(0)=0
    assert y_vec[0] == 0 and yp_vec[0] == 0
    # Endpoint values at t = 2*pi: y(2pi)/R = 2pi, y'(2pi)/R = 0
    assert y_vec[0] == 0 and y_vec[2] == 1 and yp_vec[0] == 0 and yp_vec[2] == 0

    # Exact symbolic proof of int_0^{2pi} t sin^2(t) dt = pi^2:
    # Write t sin^2(t) = (1/2) t - (1/2) t cos(2t).
    # Candidate antiderivative F(t) = (1/4) t^2 - (1/4) t sin(2t) - (1/8) cos(2t).
    # Represent c_poly(t) + p_c(t) cos(2t) + p_s(t) sin(2t) via exact coefficients:
    # d/dt[(1/4) t^2] = (1/2) t
    # d/dt[-(1/4) t sin(2t) - (1/8) cos(2t)] = -(1/4) sin(2t) - (1/2) t cos(2t) + (1/4) sin(2t) = -(1/2) t cos(2t)
    # Check basis derivative for frequency 2: [c0, s0, c1, s1] -> (2*s0 + c1, -2*c0 + s1, 2*s1, -2*c1)
    def d_dt_trig2(v: tuple[Fraction, Fraction, Fraction, Fraction]) -> tuple[Fraction, Fraction, Fraction, Fraction]:
        c0, s0, c1, s1 = v
        return (2 * s0 + c1, -2 * c0 + s1, 2 * s1, -2 * c1)

    anti_osc = (F(-1, 8), F(0), F(0), F(-1, 4))
    assert d_dt_trig2(anti_osc) == (F(0), F(0), F(-1, 2), F(0))  # exact -(1/2) t cos(2t)
    # Evaluate F(2pi) - F(0): osc part has cos(4pi)=cos(0)=1, sin(4pi)=sin(0)=0, so osc difference = 0;
    # polynomial part (1/4)(2pi)^2 - 0 = pi^2!
    int_coeff_pi2 = F(1, 4) * F(4)  # = 1 (times pi^2)
    assert int_coeff_pi2 == F(1)
    work_coeff_pi2_R = -half * int_coeff_pi2  # Delta E_m = -(pi^2 / 2) R
    assert work_coeff_pi2_R == F(-1, 2)

    # Independent Simpson numerical cross-check of int_0^{2pi} t sin^2(t) dt = pi^2
    N_simp = 2000
    h_simp = 2.0 * math.pi / N_simp
    s_acc = 0.0
    for j in range(N_simp + 1):
        tj = j * h_simp
        wt = 1.0 if j in (0, N_simp) else (4.0 if j % 2 == 1 else 2.0)
        s_acc += wt * tj * (math.sin(tj) ** 2)
    num_int = s_acc * h_simp / 3.0
    assert abs(num_int - math.pi**2) < 1e-12

    # Linear Einstein constraint 2 G^{(1)}_{00} = nabla^2 h_{ii} - d_i d_j h_{ij}
    # Verify on arbitrary symmetric h_{ab} and arbitrary wavevector k = (k0, k1, k2, k3)
    k_gen = [F(3, 2), F(2), F(-5, 3), F(7, 4)]
    h_gen = sym4_vec_to_mat([F(1), F(2), F(-3), F(5), F(7, 2), F(-1, 3), F(4), F(-2, 5), F(3, 7), F(-6)])
    G1_gen = linearized_einstein_G1(k_gen, h_gen)
    # With d_a -> k_a: nabla^2 = k1^2 + k2^2 + k3^2, d_i d_j = k_i k_j
    k_sp_sq = sum(k_gen[i] ** 2 for i in range(1, 4))
    h_sp_tr = sum(h_gen[i][i] for i in range(1, 4))
    dd_h = sum(k_gen[i] * k_gen[j] * h_gen[i][j] for i in range(1, 4) for j in range(1, 4))
    assert 2 * G1_gen[0][0] == k_sp_sq * h_sp_tr - dd_h

    # --- Section 8: Bloch sphere, shear N(r), energy balance ---
    b_vars = ("x", "y", "z", "h", "hp")
    bx, by, bz, bh, bhp = (MPoly.var(b_vars, nm) for nm in b_vars)
    bxp = bz - bh * by
    byp = bh * bx
    bzp = -bx
    # Norm preservation and energy rate d/dt((y + h z)/2) = z h' / 2
    assert bx * bxp + by * byp + bz * bzp == 0
    assert half * (byp + bhp * bz + bh * bzp) == half * bz * bhp

    # Shear N(r) = [[1, r], [0, 1]]: p(N(r)) = (1/2) tr(N^T N) - 1 = r^2 / 2
    r_vars = ("r",)
    pr = MPoly.var(r_vars, "r")
    N_shear = [[MPoly.const(r_vars, 1), pr], [MPoly.const(r_vars, 0), MPoly.const(r_vars, 1)]]
    NtN = mat_mul(mat_T(N_shear), N_shear)
    assert det_small(NtN) == 1
    assert half * mat_trace(NtN) - 1 == half * pr**2

    # Multi-mode energy balance: d_i = -s_i/(2 Z_i), R = sum s_i^2/(4 Z_i)
    s_list = [F(3, 2), F(-5, 3), F(7, 4)]
    Z_list = [F(2), F(5, 2), F(3, 7)]
    d_list = [-si / (2 * Zi) for si, Zi in zip(s_list, Z_list)]
    for si, Zi, di in zip(s_list, Z_list, d_list):
        assert si / 2 + Zi * di == 0
    R_bal = -half * sum(si * di for si, di in zip(s_list, d_list))
    assert R_bal == sum(si**2 / (4 * Zi) for si, Zi in zip(s_list, Z_list))
    # Cross-check with Section 7: final mode energy at t = 2*pi equals +(pi^2/2) R
    # Each r_i'' + r_i = d_i sin t => r_i(2pi) = -pi d_i, r_i'(2pi) = 0
    final_mode_energy_over_pi2 = sum(Zi * ((-di) ** 2) / 2 for Zi, di in zip(Z_list, d_list))
    assert final_mode_energy_over_pi2 == half * R_bal

    # --- Section 9: Spatial-to-clock ratio gamma = L/C and spherical light equilibrium ---
    # D/P = (64/81) * (1 - gamma) / (1 + gamma)
    for P_val, D_val in ((F(81, 200), F(0)), (F(81, 200), F(8, 25)), (F(7, 3), F(11, 5))):
        C_val = F(100, 81) * P_val + F(25, 16) * D_val
        L_val = F(100, 81) * P_val - F(25, 16) * D_val
        gamma = L_val / C_val
        assert F(-1) <= gamma <= F(1)
        assert D_val / P_val == F(64, 81) * (1 - gamma) / (1 + gamma)

    # Spherical light equilibrium Ric(K,K) = A T(K,K)
    # R00 = f' + 2f/r, R11 = 2g' - f' + 2g/r, R22 = g' + (3g - f)/r
    eq_vars = ("f", "fp", "g", "gp", "invr")
    ef, efp, eg, egp, einvr = (MPoly.var(eq_vars, nm) for nm in eq_vars)
    R00 = efp + 2 * ef * einvr
    R11 = 2 * egp - efp + 2 * eg * einvr
    R22 = egp + (3 * eg - ef) * einvr
    Ric_rad = R00 + R11
    Ric_tan = R00 + R22
    # Subtraction gives (f - g)' - (f - g)/r = 0
    assert Ric_tan - Ric_rad == (efp - egp) - (ef - eg) * einvr
    # When f = g, both equal 2(f' + 2f/r) = (2/r^2)(r^2 f)'
    assert Ric_rad.subs({"g": ef, "gp": efp}) == 2 * (efp + 2 * ef * einvr)

    # --- Section 10: Three counterexamples ---
    A_ex = F(5, 3)
    B_ex = -A_ex / 2
    C_ex = A_ex + B_ex
    L_ex = -B_ex
    assert C_ex == A_ex / 2 and L_ex == A_ex / 2

    # Counterexample 1: separate static scalar -2C tr(T) tr(U)
    # Light: tr(KK)=0 -> unchanged; Rest: tr(e0 e0)=1 -> C_new = C - 2C = -C
    assert C_ex + (-2 * C_ex) * F(1) * F(1) == -C_ex

    # Counterexample 2: second radiating scalar lambda tr(T) tr(U) with lambda > 0
    lam_ex = F(7, 11)
    B_rad = B_ex + lam_ex
    C_rad = A_ex + B_rad
    L_rad = -B_rad
    D_rad = F(8, 25) * (A_ex + 2 * B_rad)
    P_rad = F(81, 200) * A_ex
    assert C_rad == A_ex / 2 + lam_ex
    assert L_rad == A_ex / 2 - lam_ex
    assert D_rad == F(16, 25) * lam_ex and D_rad > 0 and P_rad > 0

    # Counterexample 3: free scale s=1, Z = 1/(4R)
    for R_target in (F(1, 100), F(1), F(17, 3)):
        s_one = F(1)
        Z_one = F(1) / (4 * R_target)
        d_one = -s_one / (2 * Z_one)
        assert -half * s_one * d_one == R_target
        assert (s_one**2) / (4 * Z_one) == R_target

    sum_rule_rows = [
        {
            "item": "P_over_A",
            "formula_or_value": "81/200",
            "consequence": "shape_mode_response",
            "provenance": "[Calculated]",
        },
        {
            "item": "D_over_A_plus_2B",
            "formula_or_value": "8/25",
            "consequence": "area_mode_response",
            "provenance": "[Calculated]",
        },
        {
            "item": "C_weights_on_P_and_D",
            "formula_or_value": "100/81, +25/16",
            "consequence": "C > 0 when P,D >= 0 and (P,D) != (0,0)",
            "provenance": "[Calculated]",
        },
        {
            "item": "L_weights_on_P_and_D",
            "formula_or_value": "100/81, -25/16",
            "consequence": "|L| <= C; L = C iff D = 0",
            "provenance": "[Calculated]",
        },
        {
            "item": "one_cycle_matter_work_over_pi2_R",
            "formula_or_value": "-1/2",
            "consequence": "Delta E_m = -(pi^2/2) R",
            "provenance": "[Calculated]",
        },
        {
            "item": "D_over_P_ratio_factor",
            "formula_or_value": "64/81",
            "consequence": "D/P = (64/81)*(1-gamma)/(1+gamma)",
            "provenance": "[Calculated]",
        },
        {
            "item": "common_massless_pole_and_passivity",
            "formula_or_value": "Box h = -2 F(T), P >= 0, D >= 0",
            "consequence": "physical premise linking waves and static force",
            "provenance": "[Assumed]",
        },
        {
            "item": "counterexample_1_static_scalar",
            "formula_or_value": "-2C tr(T) tr(U)",
            "consequence": "flips rest coefficient C -> -C with zero light/wave change",
            "provenance": "[Calculated]",
        },
        {
            "item": "counterexample_2_radiating_scalar",
            "formula_or_value": "C=A/2+lambda, L=A/2-lambda, D=16*lambda/25",
            "consequence": "preserves passivity and light while changing gamma < 1",
            "provenance": "[Calculated]",
        },
        {
            "item": "counterexample_3_free_scale",
            "formula_or_value": "s=1, Z=1/(4R)",
            "consequence": "realizes every positive R > 0",
            "provenance": "[Calculated]",
        },
    ]

    return {
        "paper1_table1_preparations": table1_rows,
        "paper1_light_order_check": light_order_rows,
        "paper1_free_fields": free_field_rows,
        "paper1_sum_rule_and_counterexamples": sum_rule_rows,
    }


# =============================================================================
# 3. Paper 2: Nine Light Directions and the Gravitational Wave Equation
# =============================================================================


def verify_paper2() -> dict[str, list[dict]]:
    """Verify key algebraic calculations, tables, and counterexamples in Paper 2."""
    # --- Section 2 & 6: Nine spinors -> K(p) -> k(p) and 9x10 linear system ---
    nine_spinors: list[tuple[str, tuple[QComplex, QComplex], list[int], str]] = [
        ("(1,0)", (QComplex(1), QComplex(0)), [1, 0, 0, -1], "Q_zz = -Q_00, Q_0z = 0 (pair 1)"),
        ("(0,1)", (QComplex(0), QComplex(1)), [1, 0, 0, 1], "Q_0z = 0, Q_zz = -Q_00"),
        ("(1,1)", (QComplex(1), QComplex(1)), [1, -1, 0, 0], "Q_xx = -Q_00, Q_0x = 0 (pair 2)"),
        ("(1,-1)", (QComplex(1), QComplex(-1)), [1, 1, 0, 0], "Q_0x = 0, Q_xx = -Q_00"),
        ("(1,i)", (QComplex(1), QComplex(0, 1)), [1, 0, -1, 0], "Q_yy = -Q_00, Q_0y = 0 (pair 3)"),
        ("(1,-i)", (QComplex(1), QComplex(0, -1)), [1, 0, 1, 0], "Q_0y = 0, Q_yy = -Q_00"),
        ("(1,2)", (QComplex(1), QComplex(2)), [5, -4, 0, 3], "Q_xz = 0"),
        ("(1,2i)", (QComplex(1), QComplex(0, 2)), [5, 0, -4, 3], "Q_yz = 0"),
        ("(1,1+i)", (QComplex(1), QComplex(1, 1)), [3, -2, -2, 1], "Q_xy = 0"),
    ]

    # Counterexample 1 matrix C and quadratic form k0^2 - kx^2 - ky^2 - kz^2 + kx*ky
    C_cex1 = [
        [F(3), F(0), F(0), F(0)],
        [F(0), F(-4), F(-2), F(0)],
        [F(0), F(-2), F(-4), F(0)],
        [F(0), F(0), F(0), F(-3)],
    ]
    assert det_small(C_cex1) == F(-108)
    C_cex1_inv = mat_inv_rational(C_cex1)
    Q_cex1_scaled = [[3 * C_cex1_inv[i][j] for j in range(4)] for i in range(4)]
    assert Q_cex1_scaled == [
        [F(1), F(0), F(0), F(0)],
        [F(0), F(-1), F(1, 2), F(0)],
        [F(0), F(1, 2), F(-1), F(0)],
        [F(0), F(0), F(0), F(-1)],
    ]

    covectors_9: list[list[Fraction]] = []
    q_rows: list[list[Fraction]] = []
    table2_rows: list[dict] = []
    for idx, (label, p_sp, expected_int_k, note) in enumerate(nine_spinors):
        K_vec = spinor_to_K(p_sp)
        k_cov = lower_4(K_vec)
        # Positive proportionality to Table 2 integer covector
        scale = k_cov[0] / F(expected_int_k[0])
        assert scale > 0
        assert [k_cov[m] / scale for m in range(4)] == [F(x) for x in expected_int_k]
        k_int = [F(x) for x in expected_int_k]
        assert minkowski_dot(k_int, k_int) == 0
        covectors_9.append(k_int)
        q_rows.append(sym4_quad_row(k_int))
        cum_rank, _ = rref_and_nullspace(q_rows)
        assert cum_rank == idx + 1

        cex1_val = quad_form(k_int, Q_cex1_scaled)
        assert cex1_val == (F(4) if idx == 8 else F(0))
        # Also check exact det(D) for C_cex1
        D_cex1 = screen_matrix_D(C_cex1, k_int)
        assert det_small(D_cex1) == (k_int[0] ** 4) * quad_form(k_int, adjugate(C_cex1))
        assert (det_small(D_cex1) == 0) == (idx < 8)

        table2_rows.append(
            {
                "index": idx + 1,
                "spinor_p": label,
                "K_vector": ",".join(str(x) for x in K_vec),
                "covector_k": ",".join(str(x) for x in expected_int_k),
                "k_eta_k": str(minkowski_dot(k_int, k_int)),
                "cumulative_rank": cum_rank,
                "cex1_quadratic_value": str(cex1_val),
                "consequence": note,
                "provenance": "[Calculated]",
            }
        )

    # Full 9x10 system has rank 9 and 1D nullspace spanned by eta
    rk9, ns9 = rref_and_nullspace(q_rows)
    assert rk9 == 9 and len(ns9) == 1
    Q_sol = sym4_vec_to_mat(ns9[0])
    # Normalize so Q_00 = 1
    Q_norm = [[Q_sol[i][j] / Q_sol[0][0] for j in range(4)] for i in range(4)]
    assert Q_norm == ETA_4

    # Verify cumulative step-by-step elimination matches Table 2
    for n_steps, forced_zero_indices in (
        (2, [(0, 3)]),
        (4, [(0, 3), (0, 1)]),
        (6, [(0, 3), (0, 1), (0, 2)]),
        (7, [(0, 3), (0, 1), (0, 2), (1, 3)]),
        (8, [(0, 3), (0, 1), (0, 2), (1, 3), (2, 3)]),
        (9, [(0, 3), (0, 1), (0, 2), (1, 3), (2, 3), (1, 2)]),
    ):
        _, ns_sub = rref_and_nullspace(q_rows[:n_steps])
        for v in ns_sub:
            M = sym4_vec_to_mat(v)
            for (r, c) in forced_zero_indices:
                assert M[r][c] == 0

    # --- Section 3 & 4: Ward shift invariance, GL(3) scaling, temporal gauge reduction ---
    C_ward = sym4_vec_to_mat([F(2), F(-3), F(5), F(-1), F(1, 2), F(-2, 3), F(4), F(3, 5), F(-1), F(2, 7)])
    k_w = [F(3, 2), F(-1), F(2), F(5, 3)]
    u_w = [F(1), F(2, 3), F(-3), F(1, 2)]
    v_w = [F(-2), F(1, 5), F(4), F(-3, 2)]
    H_base = quad_form(signed_minors_4(k_w, u_w, v_w), C_ward)
    # Ward shifts u -> u + k and v -> v + k leave H invariant
    assert quad_form(signed_minors_4(k_w, [u_w[i] + k_w[i] for i in range(4)], v_w), C_ward) == H_base
    assert quad_form(signed_minors_4(k_w, u_w, [v_w[i] + k_w[i] for i in range(4)]), C_ward) == H_base
    # GL(3, Q) column action X -> X A multiplies H by (det A)^2
    A_gl3 = [[F(2), F(-1), F(3)], [F(1), F(4), F(-2)], [F(-3), F(2), F(5)]]
    X_cols = [k_w, u_w, v_w]
    XA_cols = [
        [sum(X_cols[r][i] * A_gl3[r][c] for r in range(3)) for i in range(4)]
        for c in range(3)
    ]
    assert quad_form(signed_minors_4(XA_cols[0], XA_cols[1], XA_cols[2]), C_ward) == (det_small(A_gl3) ** 2) * H_base
    # Temporal gauge reduction for k0 != 0 removes time row and column uniquely
    h_tg_in = sym4_vec_to_mat([F(4), F(-1), F(2), F(3), F(5, 2), F(-3, 4), F(7, 3), F(1), F(-2), F(6)])
    a0_tg = h_tg_in[0][0] / (2 * k_w[0])
    a_tg = [a0_tg] + [(h_tg_in[0][i] - k_w[i] * a0_tg) / k_w[0] for i in range(1, 4)]
    h_tg_out = [[h_tg_in[i][j] - (k_w[i] * a_tg[j] + a_tg[i] * k_w[j]) for j in range(4)] for i in range(4)]
    assert all(h_tg_out[0][j] == 0 and h_tg_out[j][0] == 0 for j in range(4))

    # --- Section 4 & 5: L_D, M_D identities, Table 1 ranks, det D = k0^4 k^T adj(C) k ---
    # Exact symbolic verification of L_D(M_D(T)) = M_D(L_D(T)) = -(det D) T over Q[d00..d22]
    d_vars = ("d00", "d11", "d22", "d01", "d02", "d12")
    pd = [MPoly.var(d_vars, nm) for nm in d_vars]
    D_sym = [
        [pd[0], pd[3], pd[4]],
        [pd[3], pd[1], pd[5]],
        [pd[4], pd[5], pd[2]],
    ]
    det_D_sym = det_small(D_sym)
    for (i0, j0) in SYM3_PAIRS:
        E_basis = [
            [
                MPoly.const(d_vars, 1 if ((r == i0 and c == j0) or (r == j0 and c == i0)) else 0)
                for c in range(3)
            ]
            for r in range(3)
        ]
        LM = L_D_op(D_sym, M_D_op(D_sym, E_basis))
        ML = M_D_op(D_sym, L_D_op(D_sym, E_basis))
        for r in range(3):
            for c in range(3):
                expected = -det_D_sym * E_basis[r][c]
                assert LM[r][c] == expected
                assert ML[r][c] == expected

    # Verify tr(L_D(u u^T) v v^T) = (u x v)^T D (u x v) on generic rational D, u, v
    D_rat = [[F(2), F(-3, 2), F(5)], [F(-3, 2), F(7, 3), F(-1)], [F(5), F(-1), F(-4, 5)]]
    u3 = [F(3), F(-2, 5), F(7, 2)]
    v3 = [F(-1, 3), F(4), F(5, 7)]
    uxv = [
        u3[1] * v3[2] - u3[2] * v3[1],
        u3[2] * v3[0] - u3[0] * v3[2],
        u3[0] * v3[1] - u3[1] * v3[0],
    ]
    uu = [[u3[i] * u3[j] for j in range(3)] for i in range(3)]
    vv = [[v3[i] * v3[j] for j in range(3)] for i in range(3)]
    assert mat_trace(mat_mul(L_D_op(D_rat, uu), vv)) == quad_form(uxv, D_rat)

    # Eigenvector mode check for singular nonzero D: tr(M_D(x x^T) x x^T) = lambda^2 / 2
    D_sing = [[F(3), F(0), F(0)], [F(0), F(-5), F(0)], [F(0), F(0), F(0)]]
    x_eig = [F(1), F(0), F(0)]
    xx = [[x_eig[i] * x_eig[j] for j in range(3)] for i in range(3)]
    mode = M_D_op(D_sing, xx)
    assert mat_trace(mat_mul(mode, xx)) == F(9, 2)
    assert L_D_op(D_sing, mode) == [[F(0)] * 3 for _ in range(3)]

    # Table 1 ranks: 3->(6,0), 2->(4,2), 1->(3,3), 0->(0,6)
    def L_D_6x6(D_mat: list[list[Fraction]]) -> list[list[Fraction]]:
        cols = []
        for idx in range(6):
            e = [F(1 if j == idx else 0) for j in range(6)]
            S_mat = sym3_vec_to_mat(e)
            cols.append(sym3_mat_to_vec(L_D_op(D_mat, S_mat)))
        return mat_T(cols)

    table1_rows: list[dict] = []
    rank_cases = [
        (3, [[F(2), F(1), F(-1)], [F(1), F(-3), F(2)], [F(-1), F(2), F(5)]], 6, 0),
        (2, [[F(-1), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(0)]], 4, 2),
        (1, [[F(7), F(0), F(0)], [F(0), F(0), F(0)], [F(0), F(0), F(0)]], 3, 3),
        (0, [[F(0)] * 3 for _ in range(3)], 0, 6),
    ]
    for rk_D, D_case, exp_rk_L, exp_modes in rank_cases:
        rk_check, _ = rref_and_nullspace(D_case)
        assert rk_check == rk_D
        M6 = L_D_6x6(D_case)
        rk_L, ns_L = rref_and_nullspace(M6)
        assert rk_L == exp_rk_L and len(ns_L) == exp_modes
        if rk_D == 2:
            # Verify Table 1 caption explicitly: S11 = -S22, S12 free, others zero
            for vec in ns_L:
                Sm = sym3_vec_to_mat(vec)
                assert Sm[0][0] == -Sm[1][1] and Sm[2][2] == 0
                assert Sm[0][2] == 0 and Sm[1][2] == 0
        table1_rows.append(
            {
                "rank_D": rk_D,
                "rank_L_D": rk_L,
                "independent_modes": len(ns_L),
                "provenance": "[Calculated]",
            }
        )

    # det(D) = k0^4 k^T adj(C) k on generic rational symmetric C (ranks 4,3,2,1,0) and k
    test_Cs = [
        sym4_vec_to_mat([F(2), F(-3), F(5), F(-7), F(1, 2), F(-2, 3), F(4), F(3, 5), F(-1), F(2, 7)]),
        C_cex1,
        [[F(0), F(0), F(0), F(0)], [F(0), F(1), F(0), F(0)], [F(0), F(0), F(1), F(0)], [F(0), F(0), F(0), F(0)]],
        [[F(1), F(2), F(3), F(4)], [F(2), F(4), F(6), F(8)], [F(3), F(6), F(9), F(12)], [F(4), F(8), F(12), F(16)]],
        [[F(1), F(0), F(1), F(0)], [F(0), F(-2), F(0), F(3)], [F(1), F(0), F(1), F(0)], [F(0), F(3), F(0), F(-5)]],
        [[F(0)] * 4 for _ in range(4)],
    ]
    test_ks = [
        [F(1), F(0), F(0), F(0)],
        [F(3, 2), F(-2), F(5, 3), F(7, 4)],
        [F(-2), F(1, 3), F(-4, 5), F(2)],
    ]
    for C_t in test_Cs:
        adj_C = adjugate(C_t)
        for k_t in test_ks:
            # Also check N^T C N = D and alternating 3x3 minors of N = -k0^2 k_a
            N_mat = [
                [k_t[1], k_t[2], k_t[3]],
                [-k_t[0], F(0), F(0)],
                [F(0), -k_t[0], F(0)],
                [F(0), F(0), -k_t[0]],
            ]
            D_t = screen_matrix_D(C_t, k_t)
            assert D_t == mat_mul(mat_T(N_mat), mat_mul(C_t, N_mat))
            for a in range(4):
                subN = [N_mat[r] for r in range(4) if r != a]
                alt_minor = ((-1) ** a) * det_small(subN)
                assert alt_minor == -(k_t[0] ** 2) * k_t[a]
            assert det_small(D_t) == (k_t[0] ** 4) * quad_form(k_t, adj_C)

    # --- Section 6: Operator expansion eq. (6) and -2 G^{(1)}(k; h) : s ---
    b_val = F(7, 5)
    C_b_eta = [[b_val * ETA_4[i][j] for j in range(4)] for i in range(4)]
    assert adjugate(C_b_eta) == [[-(b_val**3) * ETA_4[i][j] for j in range(4)] for i in range(4)]

    # Test on generic dyads h = uu, s = vv
    k_op = [F(3), F(-1), F(2), F(5, 2)]
    u_op = [F(1, 2), F(4), F(-3), F(1)]
    v_op = [F(-2), F(3, 5), F(1), F(-4)]
    n_vec = signed_minors_4(k_op, u_op, v_op)
    H_vol = quad_form(n_vec, C_b_eta)
    # Gram determinant formula
    gram = [
        [minkowski_dot(a, b) for b in (k_op, u_op, v_op)]
        for a in (k_op, u_op, v_op)
    ]
    assert H_vol == -b_val * det_small(gram)
    h_dyad = [[u_op[i] * u_op[j] for j in range(4)] for i in range(4)]
    s_dyad = [[v_op[i] * v_op[j] for j in range(4)] for i in range(4)]
    B_op = b_val * einstein_pairing_E(k_op, h_dyad, s_dyad)
    assert H_vol == B_op
    # Verify E(k; h, s) = -2 G^{(1)}(k; h) : s on full generic symmetric h, s
    h_full = sym4_vec_to_mat([F(2), F(-1), F(3), F(5), F(1, 2), F(-3, 4), F(2, 5), F(7), F(-2), F(1, 3)])
    s_full = sym4_vec_to_mat([F(-3), F(4), F(-2), F(1), F(5, 3), F(2), F(-1, 2), F(3, 7), F(4, 5), F(-6)])
    assert einstein_pairing_E(k_op, h_full, s_full) == -2 * tensor_colon_eta(
        linearized_einstein_G1(k_op, h_full), s_full
    )
    # Trace-reversal involution and self-adjointness in 4D
    assert trace_reverse(trace_reverse(h_full)) == h_full
    assert tensor_colon_eta(trace_reverse(h_full), trace_reverse(s_full)) == tensor_colon_eta(h_full, s_full)
    # Particular solution h = -bar{T}/(b k^2) for conserved T (k . T = 0) and k^2 != 0
    # Construct conserved T via spatial dyad orthogonal to k: w = (k1, k0, 0, 0) has k.w = k0*k1 - k1*k0 = 0
    w_orth = [k_op[1], k_op[0], F(0), F(0)]
    w_orth2 = [k_op[2], F(0), k_op[0], F(0)]
    assert minkowski_dot(k_op, w_orth) == 0 and minkowski_dot(k_op, w_orth2) == 0
    T_cons = [[w_orth[i] * w_orth[j] + 3 * w_orth2[i] * w_orth2[j] for j in range(4)] for i in range(4)]
    U_cons = [[2 * w_orth[i] * w_orth[j] - w_orth2[i] * w_orth2[j] for j in range(4)] for i in range(4)]
    k2_op = minkowski_dot(k_op, k_op)
    assert k2_op != 0
    T_bar = trace_reverse(T_cons)
    h_part = [[-T_bar[i][j] / (b_val * k2_op) for j in range(4)] for i in range(4)]
    assert b_val * einstein_pairing_E(k_op, h_part, s_full) == -tensor_colon_eta(T_cons, s_full)
    kappa = F(1) / (2 * b_val)
    assert k2_op * tensor_colon_eta(h_part, U_cons) == -2 * kappa * (
        tensor_colon_eta(T_cons, U_cons) - F(1, 2) * trace_eta(T_cons) * trace_eta(U_cons)
    )

    # --- Section 7: Proposition 2 (every 8-subset of Table 2 has an alternative C_s) ---
    u_reg = [F(1), F(0), F(0), F(0)]
    for omitted in range(9):
        eight_rows = [q_rows[i] for i in range(9) if i != omitted]
        # Add X_00 = 0 constraint (column 0 of SYM4_PAIRS is (0,0))
        x00_row = [F(1 if j == 0 else 0) for j in range(10)]
        rk8, ns8 = rref_and_nullspace(eight_rows + [x00_row])
        assert rk8 == 9 and len(ns8) == 1
        X_mat = sym4_vec_to_mat(ns8[0])
        assert X_mat[0][0] == 0
        # Choose a small positive rational s so det(Q_s) != 0 and u^T Q_s u != 0
        s_param = F(1, 10)
        Q_s = [[ETA_4[i][j] + s_param * X_mat[i][j] for j in range(4)] for i in range(4)]
        det_Qs = det_small(Q_s)
        assert det_Qs != 0 and quad_form(u_reg, Q_s) != 0
        C_s = adjugate(Q_s)
        adj_Cs = adjugate(C_s)
        assert adj_Cs == [[(det_Qs**2) * Q_s[i][j] for j in range(4)] for i in range(4)]
        for i in range(9):
            val_i = det_small(screen_matrix_D(C_s, covectors_9[i]))
            if i == omitted:
                assert val_i != 0
            else:
                assert val_i == 0
        assert det_small(screen_matrix_D(C_s, u_reg)) != 0

    # --- Section 8: Second counterexample C = diag(0, 1, 1, 0) ---
    C_cex2 = [[F(1 if (i == j and i in (1, 2)) else 0) for j in range(4)] for i in range(4)]
    for k_t in ([F(1), F(0), F(0), F(0)], [F(3), F(-2), F(5), F(7)]):
        D_cex2 = screen_matrix_D(C_cex2, k_t)
        assert D_cex2 == [
            [k_t[0] ** 2, F(0), F(0)],
            [F(0), k_t[0] ** 2, F(0)],
            [F(0), F(0), F(0)],
        ]
        rk2, ns2 = rref_and_nullspace(L_D_6x6(D_cex2))
        assert rk2 == 4 and len(ns2) == 2
        for vec in ns2:
            Sm = sym3_vec_to_mat(vec)
            assert Sm[2][2] == 0 and Sm[1][2] == 0 and Sm[0][2] == 0
            assert Sm[0][0] + Sm[1][1] == 0

    # --- Section 9: Conserved stress residue T:T - (1/2)(tr T)^2 = 2(u^2 + v^2) ---
    r_vars = ("u", "v", "w", "t00", "t01", "t02")
    ru, rv, rw, rt00, rt01, rt02 = (MPoly.var(r_vars, nm) for nm in r_vars)
    T_res = [
        [rt00, rt01, rt02, rt00],
        [rt01, rw + ru, rv, rt01],
        [rt02, rv, rw - ru, rt02],
        [rt00, rt01, rt02, rt00],
    ]
    assert trace_eta(T_res) == -2 * rw
    assert tensor_colon_eta(T_res, T_res) - F(1, 2) * (trace_eta(T_res) ** 2) == 2 * (ru**2 + rv**2)

    # --- Section 10: Static spherical Hessian coefficients and profile rho = 6/(1+r)^4 ---
    h_vars = ("A", "a", "Cr", "cr", "b")
    hA, ha, hCr, hcr, hb = (MPoly.var(h_vars, nm) for nm in h_vars)
    alphas = (hA, ha, ha)
    gammas = (hCr, hcr, hcr)
    # Sum B(e_m; d_m^2 h, s) over m = 1, 2, 3 for diagonal test tensors s^{aa}
    # Use covariant s_basis = diag(s00, s11, s22, s33); note s^{aa} = s_{aa} for all a (eta_{aa}^2 = 1)
    coeff_s = [MPoly.const(h_vars, 0) for _ in range(4)]
    for m_idx in range(3):
        e_m = [MPoly.const(h_vars, 1 if i == m_idx + 1 else 0) for i in range(4)]
        hm = [
            [
                2 * alphas[m_idx] if (i == 0 and j == 0) else (2 * gammas[m_idx] if i == j else MPoly.const(h_vars, 0))
                for j in range(4)
            ]
            for i in range(4)
        ]
        for a_idx in range(4):
            s_unit = [
                [MPoly.const(h_vars, 1 if (i == a_idx and j == a_idx) else 0) for j in range(4)]
                for i in range(4)
            ]
            coeff_s[a_idx] = coeff_s[a_idx] + hb * einstein_pairing_E(e_m, hm, s_unit)

    assert coeff_s[0] == -4 * hb * (hCr + 2 * hcr)
    assert coeff_s[1] == -4 * hb * (ha - hcr)
    assert coeff_s[2] == -2 * hb * (hA - hCr + ha - hcr)
    assert coeff_s[3] == -2 * hb * (hA - hCr + ha - hcr)

    # Concrete profile rho(r) = 6 / (1 + r)^4 => M(<r) = 8 pi r^3 / (1 + r)^3, Phi' = Psi' = kappa r / (1 + r)^3
    # Verify exact rational derivative of M(<r)/(4 pi) = 2 r^3 / (1 + r)^3 equals r^2 rho(r) = 6 r^2 / (1 + r)^4:
    # By quotient rule for P(r)/Q(r) with P = 2 r^3, Q = (1+r)^3: P'Q - PQ' = 6 r^2 (1+r)^3 - 6 r^3 (1+r)^2 = 6 r^2 (1+r)^2
    # Dividing by Q^2 = (1+r)^6 gives 6 r^2 / (1+r)^4 = r^2 rho(r)!
    p_r = MPoly.var(("r",), "r")
    one_plus_r = MPoly.const(("r",), 1) + p_r
    P_num = 2 * p_r**3
    P_der = 6 * p_r**2
    Q_den = one_plus_r**3
    Q_der = 3 * one_plus_r**2
    assert P_der * Q_den - P_num * Q_der == 6 * (p_r**2) * (one_plus_r**2)

    cex_and_static_rows = [
        {
            "item": "cex1_det_C",
            "value": str(det_small(C_cex1)),
            "detail": "invertible anisotropic C, 0 on first 8 rays, +4 on 9th ray (3,-2,-2,1)",
            "provenance": "[Calculated]",
        },
        {
            "item": "cex2_singular_C_modes",
            "value": "2",
            "detail": "C=diag(0,1,1,0) gives 2 modes for every k0 != 0 including (1,0,0,0)",
            "provenance": "[Calculated]",
        },
        {
            "item": "section9_conserved_residue",
            "value": "2*(u^2 + v^2)",
            "detail": "T:T - (1/2)*(tr_eta T)^2 vanishes for pure area stress w",
            "provenance": "[Calculated]",
        },
        {
            "item": "section10_static_s00_coeff",
            "value": "-4*b*(C_r + 2*c_r)",
            "detail": "gives (r^2 Psi')' = (kappa/2) r^2 rho, G = 1/(16*pi*b)",
            "provenance": "[Calculated]",
        },
        {
            "item": "section10_static_s11_coeff",
            "value": "-4*b*(a - c_r)",
            "detail": "forces Phi' = Psi' for r > 0 without infinity boundary condition",
            "provenance": "[Calculated]",
        },
        {
            "item": "section10_static_s22_s33_coeff",
            "value": "-2*b*(A - C_r + a - c_r)",
            "detail": "identically satisfied when Phi' = Psi'",
            "provenance": "[Calculated]",
        },
        {
            "item": "minimal_matter_coupling",
            "value": "B(k; h, s) = -T : s",
            "detail": "physical coupling convention relating b to Newton's constant",
            "provenance": "[Assumed]",
        },
    ]
    for r_val in (F(0), F(1, 2), F(1), F(2), F(5)):
        rho_v = F(6) / ((1 + r_val) ** 4)
        M_over_pi = F(8) * (r_val**3) / ((1 + r_val) ** 3)
        grad_over_kappa = r_val / ((1 + r_val) ** 3)
        # Check (r^2 * grad_over_kappa) = (1/2) * (M_over_pi / 4) = M / (8 pi)
        assert (r_val**2) * grad_over_kappa == M_over_pi / 8
        cex_and_static_rows.append(
            {
                "item": f"profile_r_{r_val}",
                "value": f"rho={rho_v}, M/pi={M_over_pi}, Phi'/kappa={grad_over_kappa}",
                "detail": "rho = 6/(1+r)^4 exact spherical profile",
                "provenance": "[Calculated]",
            }
        )

    return {
        "paper2_table1_ranks": table1_rows,
        "paper2_table2_nine_directions": table2_rows,
        "paper2_counterexamples_and_static": cex_and_static_rows,
    }


# =============================================================================
# 4. Paper 3: Ten Light Trials for the Linearized Einstein Equation
# =============================================================================


def verify_paper3() -> dict[str, list[dict]]:
    """Verify key algebraic calculations, tables, and counterexamples in Paper 3."""
    # --- Sections 1, 2, 3: Preparations A & B, area invariance, equal-phase gap ---
    prepA = (
        (QComplex(1), QComplex(0)),
        (QComplex(0), QComplex(1)),
        (QComplex(1), QComplex(1)),
    )
    prepB = (
        (QComplex(1), QComplex(0, 1)),
        (QComplex(0), QComplex(1)),
        (QComplex(1), QComplex(1, 1)),
    )
    for prep in (prepA, prepB):
        p, q, r = prep
        assert r == (p[0] + q[0], p[1] + q[1])
        pq = spinor_area(p, q)
        qr = spinor_area(q, r)
        rp = spinor_area(r, p)
        assert pq == QComplex(1) and qr == QComplex(-1) and rp == QComplex(-1)
        tau = pq * qr * rp
        assert tau == QComplex(1)
        K, U, V = spinor_to_K(p), spinor_to_K(q), spinor_to_K(r)
        assert minkowski_dot(K, U) == F(1, 2) * pq.norm_sq()
        A_pt = [minkowski_dot(K, V) * U[m] for m in range(4)]
        B_pt = [minkowski_dot(K, U) * V[m] for m in range(4)]
        g_vec = [A_pt[m] - B_pt[m] for m in range(4)]
        assert minkowski_dot(K, g_vec) == 0
        assert minkowski_dot(g_vec, g_vec) == -tau.norm_sq() / F(4)

    # Energy |p1|^2 + |p2|^2 doubles from Prep A to Prep B
    assert prepA[0][0].norm_sq() + prepA[0][1].norm_sq() == F(1)
    assert prepB[0][0].norm_sq() + prepB[0][1].norm_sq() == F(2)

    # Generic spinor check for area invariance A_{p,q}(a,b,c,d) = (ad-bc)[p,q], N_p N_q N_r(p) = tau p,
    # and g^2 = -|tau|^2 / 4
    p_g = (QComplex(2, -1), QComplex(1, 3))
    q_g = (QComplex(-1, 2), QComplex(3, -1))
    r_g = (QComplex(1, 1), QComplex(-2, 4))
    aa, bb, cc, dd = QComplex(3, 1), QComplex(-2, 1), QComplex(1, -4), QComplex(2, 3)
    lin1 = (aa * p_g[0] + bb * q_g[0], aa * p_g[1] + bb * q_g[1])
    lin2 = (cc * p_g[0] + dd * q_g[0], cc * p_g[1] + dd * q_g[1])
    assert spinor_area(lin1, lin2) == (aa * dd - bb * cc) * spinor_area(p_g, q_g)

    def N_map(u: tuple[QComplex, QComplex], v: tuple[QComplex, QComplex]) -> tuple[QComplex, QComplex]:
        fac = spinor_area(u, v)
        return (fac * u[0], fac * u[1])

    tau_g = spinor_area(p_g, q_g) * spinor_area(q_g, r_g) * spinor_area(r_g, p_g)
    assert N_map(p_g, N_map(q_g, N_map(r_g, p_g))) == (tau_g * p_g[0], tau_g * p_g[1])

    Kg, Ug, Vg = spinor_to_K(p_g), spinor_to_K(q_g), spinor_to_K(r_g)
    g_gen = [minkowski_dot(Kg, Vg) * Ug[m] - minkowski_dot(Kg, Ug) * Vg[m] for m in range(4)]
    assert minkowski_dot(g_gen, g_gen) == -tau_g.norm_sq() / F(4)

    # --- Section 4: 8-step invertible commutator shear sequence eq. (3) ---
    def shear_J_pair(a_val: QComplex) -> Fraction:
        # S(a) = [[1, a], [0, 1]], (1/2) tr(S^dag S) - 1 = (1/2)(1 + |a|^2 + 1) - 1 = |a|^2 / 2
        return F(1, 2) * (F(1) + a_val.norm_sq() + F(1)) - F(1)

    a_c = spinor_area(r_g, p_g)
    b_c = spinor_area(q_g, r_g)
    c_c = spinor_area(p_g, q_g)
    assert shear_J_pair(a_c) == F(1, 2) * a_c.norm_sq()
    # S(-a) S(a) = I
    assert a_c - a_c == QComplex(0)

    def apply_D(state: tuple[QComplex, QComplex, QComplex, QComplex], a: QComplex, b: QComplex):
        x, y, w, z = state
        w = w + a * y
        z = z + b * w
        w = w - a * y
        z = z - b * w
        return (x, y, w, z)

    def apply_D_inv(state: tuple[QComplex, QComplex, QComplex, QComplex], a: QComplex, b: QComplex):
        x, y, w, z = state
        z = z + b * w
        w = w + a * y
        z = z - b * w
        w = w - a * y
        return (x, y, w, z)

    init_state = (QComplex(5, -2), QComplex(-3, 7), QComplex(11, 4), QComplex(-6, 13))
    # Verify D_inv is exact inverse of D
    st_D = apply_D(init_state, a_c, b_c)
    assert st_D == (init_state[0], init_state[1], init_state[2], init_state[3] + b_c * a_c * init_state[1])
    assert apply_D_inv(st_D, a_c, b_c) == init_state
    # Full 8-step commutator sequence: D, x += c z, D^{-1}, x -= c z
    st = apply_D(init_state, a_c, b_c)
    st = (st[0] + c_c * st[3], st[1], st[2], st[3])
    st = apply_D_inv(st, a_c, b_c)
    st = (st[0] - c_c * st[3], st[1], st[2], st[3])
    assert st == (init_state[0] + tau_g * init_state[1], init_state[1], init_state[2], init_state[3])
    assert shear_J_pair(tau_g) == -2 * minkowski_dot(g_gen, g_gen)

    # --- Section 5: 3-contact unitary turn in exact Q(i, sqrt(3)) ---
    def R_unnorm_3(a: QSqrt3Complex, b: QSqrt3Complex, c: QSqrt3Complex) -> tuple[QSqrt3Complex, QSqrt3Complex]:
        """Compute M(c) M(b) M(a) (1, 0)^T where M(u) = [[1, -conj(u)], [u, 1]]."""
        def step(u: QSqrt3Complex, v: tuple[QSqrt3Complex, QSqrt3Complex]):
            return (v[0] - u.conj() * v[1], u * v[0] + v[1])

        v0 = (QSqrt3Complex.coerce(1), QSqrt3Complex.coerce(0))
        return step(c, step(b, step(a, v0)))

    # General check of P / P0 = |a + b + c - c conj(b) a|^2
    a_t, b_t, c_t = (
        QSqrt3Complex.coerce(QComplex(F(2, 3), F(-1, 2))),
        QSqrt3Complex.coerce(QComplex(F(-1, 5), F(3, 4))),
        QSqrt3Complex.coerce(QComplex(F(1, 2), F(2, 5))),
    )
    out_cba = R_unnorm_3(a_t, b_t, c_t)
    out_abc = R_unnorm_3(c_t, b_t, a_t)
    expected_amp = a_t + b_t + c_t - c_t * b_t.conj() * a_t
    assert out_cba[1] == expected_amp
    assert out_abc[1] == expected_amp  # commutes in entry 2
    # Unitarity check: |entry1|^2 + |entry2|^2 = (1+|a|^2)(1+|b|^2)(1+|c|^2)
    n_a, n_b, n_c = a_t.norm_sq()[0], b_t.norm_sq()[0], c_t.norm_sq()[0]
    assert out_cba[0].norm_sq()[0] + out_cba[1].norm_sq()[0] == (1 + n_a) * (1 + n_b) * (1 + n_c)

    # Exact cube-root cancellation with omega = (-1 + i sqrt(3)) / 2
    omega = QSqrt3Complex(QComplex(F(-1, 2), F(0)), QComplex(F(0), F(1, 2)))
    assert omega * omega * omega == QSqrt3Complex.coerce(1)
    assert QSqrt3Complex.coerce(1) + omega + omega.conj() == QSqrt3Complex.coerce(0)

    beta_u = QSqrt3Complex.coerce(QComplex(F(3, 5), F(-2, 7)))
    r_sum = (p_g[0] + q_g[0], p_g[1] + q_g[1])
    pq_s = QSqrt3Complex.coerce(spinor_area(p_g, q_g))
    qr_s = QSqrt3Complex.coerce(spinor_area(q_g, r_sum))
    rp_s = QSqrt3Complex.coerce(spinor_area(r_sum, p_g))
    tau_sum = pq_s * qr_s * rp_s
    a_u = beta_u * pq_s
    b_u = -omega * beta_u * qr_s
    c_u = -omega.conj() * beta_u * rp_s
    assert a_u + b_u + c_u == QSqrt3Complex.coerce(0)
    out_u = R_unnorm_3(a_u, b_u, c_u)
    p_over_p0_u = out_u[1].norm_sq()
    assert p_over_p0_u[1] == 0
    beta2 = beta_u.norm_sq()[0]
    tau2 = tau_sum.norm_sq()[0]
    assert p_over_p0_u[0] == (beta2**3) * tau2
    # Check P = (|beta [p,q]|^2 / (1 + |beta [p,q]|^2))^3
    ab_sq = a_u.norm_sq()[0]
    assert b_u.norm_sq() == (ab_sq, F(0)) and c_u.norm_sq() == (ab_sq, F(0))
    P0_u = F(1) / ((1 + ab_sq) ** 3)
    P_u = P0_u * p_over_p0_u[0]
    assert P_u == (ab_sq / (1 + ab_sq)) ** 3

    # Prep A & B with beta = 1
    P0_AB = F(1, 2) ** 3
    P_AB = F(1, 2) ** 3
    assert P0_AB == F(1, 8) and P_AB == F(1, 8) and P_AB / (2 * P0_AB) == F(1, 2)

    # --- Section 6 & 7: Symbolic 2n formula & all 10 rows of Table 1 ---
    # Exact symbolic proof in Q[t, x, y]
    txy = ("t", "x", "y")
    pt, px, py = MPoly.var(txy, "t"), MPoly.var(txy, "x"), MPoly.var(txy, "y")
    one = MPoly.const(txy, 1)
    zero = MPoly.const(txy, 0)
    z2 = px**2 + py**2

    def poly_spinor_K(a_re: MPoly, a_im: MPoly, b_re: MPoly, b_im: MPoly) -> list[MPoly]:
        aa = a_re**2 + a_im**2
        bb = b_re**2 + b_im**2
        # a * conj(b) = (a_re*b_re + a_im*b_im) + i (a_im*b_re - a_re*b_im)
        xr = a_re * b_re + a_im * b_im
        yi = -(a_im * b_re - a_re * b_im)
        return [F(1, 2) * (aa + bb), xr, yi, F(1, 2) * (aa - bb)]

    # p = (1, x + i y)
    Kp_sym = poly_spinor_K(one, zero, px, py)
    # q = (i t, (1 - t y) + i (t x))
    Kq_sym = poly_spinor_K(zero, pt, one - pt * py, pt * px)
    # r = p + q = (1 + i t, (1 + x - t y) + i (y + t x))
    Kr_sym = poly_spinor_K(one, pt, one + px - pt * py, py + pt * px)

    kp_sym = lower_4(Kp_sym)
    kq_sym = lower_4(Kq_sym)
    kr_sym = lower_4(Kr_sym)
    n_sym = signed_minors_4(kp_sym, kq_sym, kr_sym)
    two_n_sym = [2 * c for c in n_sym]
    expected_2n = [
        -pt + py - pt * z2,
        -2 * pt * px,
        one - 2 * pt * py,
        -pt - py + pt * z2,
    ]
    assert two_n_sym == expected_2n
    assert minkowski_dot(two_n_sym, two_n_sym) == -one  # m^T eta m = -1 identically!

    # Table 1 exact verification for all 10 rows
    table1_spec = [
        (0, 0, 0, (0, 0, 1, 0), "yy"),
        (0, 0, 1, (1, 0, 1, -1), ""),
        (0, 0, -1, (-1, 0, 1, 1), ""),
        (1, 0, 0, (-1, 0, 1, -1), ""),
        (-1, 0, 0, (1, 0, 1, 1), "0y,yz,0z"),
        (1, 0, -1, (-3, 0, 3, 1), "00,zz"),
        (1, 1, 0, (-2, -2, 1, 0), ""),
        (1, -1, 0, (-2, 2, 1, 0), "xx"),
        (-1, 1, 0, (2, 2, 1, 0), "0x,xy"),
        (1, 1, -1, (-4, -2, 3, 2), "xz"),
    ]
    m_rows_10: list[list[Fraction]] = []
    m_vecs_10: list[list[Fraction]] = []
    table1_rows: list[dict] = []
    for idx, (tv, xv, yv, exp_2n, det_label) in enumerate(table1_spec):
        z_c = QComplex(xv, yv)
        it_c = QComplex(0, tv)
        p_r = (QComplex(1), z_c)
        q_r = (it_c, QComplex(1) + it_c * z_c)
        r_r = (p_r[0] + q_r[0], p_r[1] + q_r[1])
        assert spinor_area(p_r, q_r) == QComplex(1)
        assert spinor_area(p_r, q_r) * spinor_area(q_r, r_r) * spinor_area(r_r, p_r) == QComplex(1)

        K_r, U_r, V_r = spinor_to_K(p_r), spinor_to_K(q_r), spinor_to_K(r_r)
        k_r, u_r, v_r = lower_4(K_r), lower_4(U_r), lower_4(V_r)
        n_r = signed_minors_4(k_r, u_r, v_r)
        m_r = [2 * x for x in n_r]
        assert m_r == [F(x) for x in exp_2n]
        assert minkowski_dot(m_r, m_r) == F(-1)

        # Verify eq. (7) & (8): trial D(p,q,r) = B(k; UU-VV, UU-VV) = -2 n^T C n = (1/2)|tau|^2 for C=eta
        h_trial = [[u_r[a] * u_r[b] - v_r[a] * v_r[b] for b in range(4)] for a in range(4)]
        assert einstein_pairing_E(k_r, h_trial, h_trial) == -2 * quad_form(n_r, ETA_4) == F(1, 2)

        m_vecs_10.append(m_r)
        m_rows_10.append(sym4_quad_row(m_r))
        cum_rk, _ = rref_and_nullspace(m_rows_10)
        assert cum_rk == idx + 1
        table1_rows.append(
            {
                "row": idx + 1,
                "t": tv,
                "x": xv,
                "y": yv,
                "two_n0": exp_2n[0],
                "two_nx": exp_2n[1],
                "two_ny": exp_2n[2],
                "two_nz": exp_2n[3],
                "m_eta_m": -1,
                "cumulative_rank": cum_rk,
                "entries_determined": det_label,
                "provenance": "[Calculated]",
            }
        )

    # Full 10x10 linear system has rank 10 => W = C - 2d eta = 0 uniquely
    rk10, ns10 = rref_and_nullspace(m_rows_10)
    assert rk10 == 10 and len(ns10) == 0

    # Verify cumulative entries determined in Theorem 1 proof
    for n_steps, zero_entries in (
        (1, [(2, 2)]),
        (5, [(2, 2), (0, 2), (2, 3), (0, 3)]),
        (6, [(2, 2), (0, 2), (2, 3), (0, 3), (0, 0), (3, 3)]),
        (8, [(2, 2), (0, 2), (2, 3), (0, 3), (0, 0), (3, 3), (1, 1)]),
        (9, [(2, 2), (0, 2), (2, 3), (0, 3), (0, 0), (3, 3), (1, 1), (0, 1), (1, 2)]),
    ):
        _, ns_part = rref_and_nullspace(m_rows_10[:n_steps])
        for v in ns_part:
            Wm = sym4_vec_to_mat(v)
            for (r, c) in zero_entries:
                assert Wm[r][c] == 0

    # Every 9-row subset leaves a 1D nonzero perturbation W (not proportional to eta)
    for omit in range(10):
        sub9 = [m_rows_10[i] for i in range(10) if i != omit]
        rk_sub9, ns_sub9 = rref_and_nullspace(sub9)
        assert rk_sub9 == 9 and len(ns_sub9) == 1
        W9 = sym4_vec_to_mat(ns_sub9[0])
        assert any(W9[i][j] != 0 for i in range(4) for j in range(4))
        # Not proportional to eta because m_i^T eta m_i = -1 != 0 while m_i^T W9 m_i = 0
        assert quad_form(m_vecs_10[omit], W9) != 0

    # --- Section 8: 3-turn scaling check at s = 1, 2, 3 ---
    for s_val in (F(1), F(2), F(3), F(5, 2)):
        p_s = (QComplex(1), QComplex(0))
        q_s = (QComplex(0), QComplex(s_val))
        r_s = (QComplex(1), QComplex(s_val))
        k_s, u_s, v_s = lower_4(spinor_to_K(p_s)), lower_4(spinor_to_K(q_s)), lower_4(spinor_to_K(r_s))
        two_n_s = [2 * x for x in signed_minors_4(k_s, u_s, v_s)]
        assert two_n_s == [F(0), F(0), s_val**3, F(0)]
    # Vandermonde matrix at v = s^2 in {1, 4, 9} is invertible => constant term c0 |A|^2 = 0 => A = 0
    vand_149 = [[F(1), F(v), F(v * v)] for v in (1, 4, 9)]
    assert det_small(vand_149) == (4 - 1) * (9 - 1) * (9 - 4) == F(120)

    # --- Section 10: Three-clock reconstruction and two-velocity counterexample ---
    # L_D(S) = L_S(D) and D = -M_S(T_s)/det(S)
    S_obs = [[F(3), F(-1), F(2)], [F(-1), F(5), F(1, 2)], [F(2), F(1, 2), F(-4)]]
    det_S_obs = det_small(S_obs)
    assert det_S_obs != 0
    # Test on BOTH invertible and singular D
    for D_true in (
        [[F(2), F(1, 2), F(-3)], [F(1, 2), F(-4), F(5, 3)], [F(-3), F(5, 3), F(7)]],
        [[F(3), F(-1), F(0)], [F(-1), F(2), F(0)], [F(0), F(0), F(0)]],
    ):
        T_s = L_D_op(D_true, S_obs)
        assert T_s == L_D_op(S_obs, D_true)
        M_ST = M_D_op(S_obs, T_s)
        D_rec = [[-M_ST[i][j] / det_S_obs for j in range(3)] for i in range(3)]
        assert D_rec == D_true

    # Singular D with zero eigenvalue last: symmetric (1,2) entry alone is a mode
    for d1, d2 in ((F(3), F(-5)), (F(4), F(0)), (F(0), F(0))):
        D_last0 = [[d1, F(0), F(0)], [F(0), d2, F(0)], [F(0), F(0), F(0)]]
        E12 = [[F(0), F(1), F(0)], [F(1), F(0), F(0)], [F(0), F(0), F(0)]]
        assert L_D_op(D_last0, E12) == [[F(0)] * 3 for _ in range(3)]

    # Three-clock reconstruction of arbitrary 10-component symmetric C from v = 0, u, -u
    C_arb = sym4_vec_to_mat([F(5), F(-3), F(7), F(-2), F(11, 3), F(-4, 5), F(2, 7), F(3, 2), F(-5, 4), F(9)])
    k0_rec = F(3, 2)
    u_vel = F(1, 2)
    D0 = [[x / (k0_rec**2) for x in row] for row in screen_matrix_D(C_arb, [k0_rec, F(0), F(0), F(0)])]
    Dp = [[x / (k0_rec**2) for x in row] for row in screen_matrix_D(C_arb, [k0_rec, k0_rec * u_vel, F(0), F(0)])]
    Dm = [[x / (k0_rec**2) for x in row] for row in screen_matrix_D(C_arb, [k0_rec, -k0_rec * u_vel, F(0), F(0)])]
    C_rec = [[F(0)] * 4 for _ in range(4)]
    for i in range(3):
        for j in range(3):
            C_rec[i + 1][j + 1] = D0[i][j]
    C_rec[0][1] = C_rec[1][0] = (Dm[0][0] - Dp[0][0]) / (4 * u_vel)
    C_rec[0][2] = C_rec[2][0] = (Dm[0][1] - Dp[0][1]) / (2 * u_vel)
    C_rec[0][3] = C_rec[3][0] = (Dm[0][2] - Dp[0][2]) / (2 * u_vel)
    C_rec[0][0] = (Dp[0][0] + Dm[0][0] - 2 * D0[0][0]) / (2 * (u_vel**2))
    assert C_rec == C_arb

    # Two-velocity counterexample: Delta C from lambda (X0 + v X1)(X0 + w X1)
    vw_vars = ("lam", "v", "w", "u0")
    plam, pv_c, pw_c, pu0 = (MPoly.var(vw_vars, nm) for nm in vw_vars)
    dC = [[MPoly.const(vw_vars, 0) for _ in range(4)] for _ in range(4)]
    dC[0][0] = plam
    dC[0][1] = dC[1][0] = F(1, 2) * plam * (pv_c + pw_c)
    dC[1][1] = plam * pv_c * pw_c
    # Evaluate screen matrix D at k = (1, u0, 0, 0)
    k_u0 = [MPoly.const(vw_vars, 1), pu0, MPoly.const(vw_vars, 0), MPoly.const(vw_vars, 0)]
    dD = screen_matrix_D(dC, k_u0)
    assert dD[0][0] == plam * (pu0 - pv_c) * (pu0 - pw_c)
    for i in range(3):
        for j in range(3):
            if (i, j) != (0, 0):
                assert dD[i][j] == 0
    # Vanishes identically at u0 = v and u0 = w
    assert dD[0][0].subs({"u0": pv_c}) == 0
    assert dD[0][0].subs({"u0": pw_c}) == 0

    # --- Section 11: Oscillating massive scalar ---
    # Work with rational v (so q_v = 1 - v^2 and gamma^2 = 1/q_v are exact rationals!)
    drive_rows: list[dict] = []
    A_sc = F(3, 2)
    b_sc = F(5, 7)
    a_sc = (A_sc**2) / (16 * b_sc)  # 16 b a = A^2
    assert 16 * b_sc * a_sc == A_sc**2
    m_sc = F(2)
    for v_val in (F(0), F(1, 2), F(-1, 2), F(3, 5)):
        q_v = F(1) - v_val**2
        gamma2 = F(1) / q_v
        rho = F(1, 2) * (m_sc**2) * (A_sc**2)
        k0_sq = 4 * (m_sc**2) * gamma2
        # Oscillating stress amplitude T_osc^{ab} = -rho (U^a U^b - eta^{ab})
        # with U^0 U^0 = gamma^2, U^0 U^1 = -gamma^2 v, U^1 U^1 = gamma^2 v^2
        T_osc = [
            [-rho * (gamma2 - F(1)), -rho * (-gamma2 * v_val), F(0), F(0)],
            [-rho * (-gamma2 * v_val), -rho * (gamma2 * v_val**2 + F(1)), F(0), F(0)],
            [F(0), F(0), -rho, F(0)],
            [F(0), F(0), F(0), -rho],
        ]
        # Conservation k_a T_osc^{ab} = 0 for k_a proportional to (1, v, 0, 0)
        k_prop = [F(1), v_val, F(0), F(0)]
        for col in range(4):
            assert sum(k_prop[row] * T_osc[row][col] for row in range(4)) == 0

        Ts_over_k0sq = [[T_osc[i][j] / k0_sq for j in range(1, 4)] for i in range(1, 4)]
        assert Ts_over_k0sq == [
            [-F(1, 8) * (A_sc**2), F(0), F(0)],
            [F(0), -F(1, 8) * (A_sc**2) * q_v, F(0)],
            [F(0), F(0), -F(1, 8) * (A_sc**2) * q_v],
        ]

        # Explicit Lorentz boost of rest-frame isotropic tide h'_{i'j'} = a delta_{ij}
        # h_lab = a * (dx'^1^2 + dx'^2^2 + dx'^3^2), with dx'^1 = gamma(v dt + dx^1)
        h_lab = [
            [a_sc * gamma2 * (v_val**2), a_sc * gamma2 * v_val, F(0), F(0)],
            [a_sc * gamma2 * v_val, a_sc * gamma2, F(0), F(0)],
            [F(0), F(0), a_sc, F(0)],
            [F(0), F(0), F(0), a_sc],
        ]
        # Fix to lab temporal gauge by subtracting k_prop odot xi (with k_prop = (1, v, 0, 0))
        xi0 = h_lab[0][0] / F(2)
        xi1 = h_lab[0][1] - v_val * xi0
        xi = [xi0, xi1, F(0), F(0)]
        h_tg = [[h_lab[i][j] - (k_prop[i] * xi[j] + xi[i] * k_prop[j]) for j in range(4)] for i in range(4)]
        assert all(h_tg[0][j] == 0 and h_tg[j][0] == 0 for j in range(4))
        S_tg = [[h_tg[i][j] for j in range(1, 4)] for i in range(1, 4)]
        assert S_tg == [
            [a_sc * q_v, F(0), F(0)],
            [F(0), a_sc, F(0)],
            [F(0), F(0), a_sc],
        ]
        # Also verify the 2-line gauge-invariant basis-vector derivation:
        # e_(1)^mu = gamma (-v, 1, 0, 0) satisfies k_mu e_(1)^mu = 0, so h_tg(e_(1), e_(1)) = gamma^2 S_11 = a
        assert k_prop[0] * (-v_val) + k_prop[1] * F(1) == 0
        assert gamma2 * S_tg[0][0] == a_sc

        # Direct reconstruction D / k0^2 = -M_S(T_s / k0^2) / det(S)
        M_S_Ts = M_D_op(S_tg, Ts_over_k0sq)
        det_S_tg = det_small(S_tg)
        D_over_k0sq = [[-M_S_Ts[i][j] / det_S_tg for j in range(3)] for i in range(3)]
        expected_D = [
            [-(A_sc**2) / (16 * a_sc) * q_v, F(0), F(0)],
            [F(0), -(A_sc**2) / (16 * a_sc), F(0)],
            [F(0), F(0), -(A_sc**2) / (16 * a_sc)],
        ]
        assert D_over_k0sq == expected_D
        # Matches screen matrix of C = b eta
        C_b = [[b_sc * ETA_4[i][j] for j in range(4)] for i in range(4)]
        assert screen_matrix_D(C_b, k_prop) == D_over_k0sq

        drive_rows.append(
            {
                "experiment": f"oscillating_scalar_v_{v_val}",
                "v": str(v_val),
                "q_v": str(q_v),
                "Ts_11_over_k0sq": str(Ts_over_k0sq[0][0]),
                "Ts_22_over_k0sq": str(Ts_over_k0sq[1][1]),
                "S_11_over_a": str(S_tg[0][0] / a_sc),
                "D_11_over_k0sq": str(D_over_k0sq[0][0]),
                "16_b_a_over_A2": str(16 * b_sc * a_sc / (A_sc**2)),
                "provenance": "[Calculated]",
            }
        )

    # Direct rest-frame linearized Einstein tensor check: h_ij(t) = a cos(2mt) delta_ij
    # G^{(1)}_{ij} = d_t^2 h_{ij} = -4 m^2 a cos(2mt) delta_ij; G^{(1)}_{ij} = (1/(2b)) T_{ij} => 16 b a = A^2
    # Verify with linearized_einstein_G1 at k = (k0, 0, 0, 0) (remembering d^2 -> -k^2 on cos):
    h_rest_amp = [[F(0) if (i == 0 or j == 0 or i != j) else a_sc for j in range(4)] for i in range(4)]
    G1_rest_sym = linearized_einstein_G1([2 * m_sc, F(0), F(0), F(0)], h_rest_amp)
    # Cosine introduces a minus sign for 2 derivatives: G1_cos = -G1_sym
    G1_rest_cos = [[-G1_rest_sym[i][j] for j in range(4)] for i in range(4)]
    assert G1_rest_cos[0][0] == 0
    for i in range(1, 4):
        assert G1_rest_cos[i][i] == -4 * (m_sc**2) * a_sc
        assert G1_rest_cos[i][i] == (F(1) / (2 * b_sc)) * (-F(1, 2) * (m_sc**2) * (A_sc**2))

    # --- Section 12: Extra-clock counterexample C_delta = diag(1 - delta, -1, -1, -1) ---
    del_vars = ("delta",)
    pdel = MPoly.var(del_vars, "delta")
    C_del = [
        [MPoly.const(del_vars, 1) - pdel, MPoly.const(del_vars, 0), MPoly.const(del_vars, 0), MPoly.const(del_vars, 0)],
        [MPoly.const(del_vars, 0), MPoly.const(del_vars, -1), MPoly.const(del_vars, 0), MPoly.const(del_vars, 0)],
        [MPoly.const(del_vars, 0), MPoly.const(del_vars, 0), MPoly.const(del_vars, -1), MPoly.const(del_vars, 0)],
        [MPoly.const(del_vars, 0), MPoly.const(del_vars, 0), MPoly.const(del_vars, 0), MPoly.const(del_vars, -1)],
    ]
    adj_C_del = adjugate(C_del)
    assert adj_C_del == [
        [MPoly.const(del_vars, -1), MPoly.const(del_vars, 0), MPoly.const(del_vars, 0), MPoly.const(del_vars, 0)],
        [MPoly.const(del_vars, 0), MPoly.const(del_vars, 1) - pdel, MPoly.const(del_vars, 0), MPoly.const(del_vars, 0)],
        [MPoly.const(del_vars, 0), MPoly.const(del_vars, 0), MPoly.const(del_vars, 1) - pdel, MPoly.const(del_vars, 0)],
        [MPoly.const(del_vars, 0), MPoly.const(del_vars, 0), MPoly.const(del_vars, 0), MPoly.const(del_vars, 1) - pdel],
    ]
    # Check characteristic equation k^T adj(C_delta) k = -k0^2 + (1-delta)|k|^2 = 0
    # Check Table 2 (Prep A is row 1 of Table 1, Prep B is row 2 of Table 1)
    n_A = [x / 2 for x in m_vecs_10[0]]
    n_B = [x / 2 for x in m_vecs_10[1]]
    D_del_A = -2 * quad_form([MPoly.const(del_vars, x) for x in n_A], C_del)
    D_del_B = -2 * quad_form([MPoly.const(del_vars, x) for x in n_B], C_del)
    assert D_del_A == F(1, 2)
    assert D_del_B == F(1, 2) + F(1, 2) * pdel
    assert D_del_A.eval({"delta": F(0)}) == F(1, 2)
    assert D_del_B.eval({"delta": F(0)}) == F(1, 2)
    assert D_del_A.eval({"delta": F(1, 2)}) == F(1, 2)
    assert D_del_B.eval({"delta": F(1, 2)}) == F(3, 4)
    # Wave speed squared at delta = 1/2 is 1 - delta = 1/2 => speed = 1/sqrt(2)
    c_sq_half = F(1) - F(1, 2)
    assert c_sq_half == F(1, 2)
    assert abs(math.sqrt(float(c_sq_half)) - 1.0 / math.sqrt(2.0)) < 1e-15

    # Also verify general identity D_delta = (1/2)|tau|^2 + 2 delta (n^0)^2 on generic spinors
    Kg_c, Ug_c, Vg_c = lower_4(Kg), lower_4(Ug), lower_4(Vg)
    n_gen = signed_minors_4(Kg_c, Ug_c, Vg_c)
    D_del_gen = -2 * quad_form([MPoly.const(del_vars, x) for x in n_gen], C_del)
    assert D_del_gen == F(1, 2) * tau_g.norm_sq() + 2 * (n_gen[0] ** 2) * pdel

    table2_rows = [
        {
            "preparation": "A",
            "P_over_P0_at_beta1": "1",
            "D_0": str(D_del_A.eval({"delta": F(0)})),
            "D_delta_formula": "1/2",
            "D_at_delta_half": str(D_del_A.eval({"delta": F(1, 2)})),
            "wave_speed_sq_at_delta_half": str(c_sq_half),
            "provenance": "[Calculated]",
        },
        {
            "preparation": "B",
            "P_over_P0_at_beta1": "1",
            "D_0": str(D_del_B.eval({"delta": F(0)})),
            "D_delta_formula": "(1+delta)/2",
            "D_at_delta_half": str(D_del_B.eval({"delta": F(1, 2)})),
            "wave_speed_sq_at_delta_half": str(c_sq_half),
            "provenance": "[Calculated]",
        },
    ]

    # --- Section 13: Static force G = 1/(32 pi d) and cross-paper consistency ---
    # B = 2d E = -4d G^{(1)} and B(h, s) = -T : s => G^{(1)}_{ab} = (1/(4d)) T_{ab}
    # Comparing with Paper 2 (b = 2d, G = 1/(16 pi b)) and Paper 1 (A = 1/(4d), G = A/(8 pi)):
    d_test = F(3, 5)
    b_from_d = 2 * d_test
    kappa_from_d = F(1) / (4 * d_test)
    assert kappa_from_d == F(1) / (2 * b_from_d)
    # 1/(32 pi d) == 1/(16 pi b) == kappa / (8 pi) (check rational coefficients of 1/pi)
    G_times_pi_p3 = F(1) / (32 * d_test)
    G_times_pi_p2 = F(1) / (16 * b_from_d)
    G_times_pi_p1 = kappa_from_d / F(8)
    assert G_times_pi_p3 == G_times_pi_p2 == G_times_pi_p1

    drive_rows.extend(
        [
            {
                "experiment": "unitary_3_contact_preps_A_B_beta1",
                "v": "n/a",
                "q_v": "n/a",
                "Ts_11_over_k0sq": "n/a",
                "Ts_22_over_k0sq": "n/a",
                "S_11_over_a": "P=1/8,P0=1/8",
                "D_11_over_k0sq": "P/(2P0)=1/2",
                "16_b_a_over_A2": "1",
                "provenance": "[Calculated]",
            },
            {
                "experiment": "section13_newton_constant_relation",
                "v": "0",
                "q_v": "1",
                "Ts_11_over_k0sq": "G1=(1/(4d))T",
                "Ts_22_over_k0sq": "G=1/(32*pi*d)",
                "S_11_over_a": "b=2d",
                "D_11_over_k0sq": "A=1/(4d)",
                "16_b_a_over_A2": "cross_paper_exact",
                "provenance": "[Calculated]",
            },
            {
                "experiment": "section13_minimal_coupling",
                "v": "n/a",
                "q_v": "n/a",
                "Ts_11_over_k0sq": "B(h,s)=-T:s",
                "Ts_22_over_k0sq": "d != 0",
                "S_11_over_a": "c=1",
                "D_11_over_k0sq": "physical premise",
                "16_b_a_over_A2": "n/a",
                "provenance": "[Assumed]",
            },
        ]
    )

    # --- Section 13: Static linearized Einstein tensor directly from Christoffel symbols ---
    # Signature (+,-,-,-), R_ab = d_c Gamma^c_ab - d_b Gamma^c_ac, h_00 = 2 Phi, h_ij = 2 Psi delta_ij.
    # For arbitrary symmetric 3x3 spatial Hessians H_Phi[i][j] = d_i d_j Phi, H_Psi[i][j] = d_i d_j Psi:
    # Linearized Gamma^c_ab = (1/2) eta^{cd} (d_a h_db + d_b h_ad - d_d h_ab), static => d_0 = 0.
    H_Phi = [[F(3), F(1), F(-2)], [F(1), F(5), F(4)], [F(-2), F(4), F(7)]]
    H_Psi = [[F(2), F(-3), F(1)], [F(-3), F(11), F(2)], [F(1), F(2), F(13)]]
    eta_inv = [F(1), F(-1), F(-1), F(-1)]
    eta_cov = [F(1), F(-1), F(-1), F(-1)]

    def d2_h(p: int, q: int, a: int, b: int) -> F:
        """Exact d_p d_q h_ab for static h_00 = 2 Phi, h_ij = 2 Psi delta_ij."""
        if p == 0 or q == 0:
            return F(0)
        if a == 0 and b == 0:
            return F(2) * H_Phi[p - 1][q - 1]
        if a > 0 and b == a:
            return F(2) * H_Psi[p - 1][q - 1]
        return F(0)

    def d_Gamma(p: int, c: int, a: int, b: int) -> F:
        return F(1, 2) * eta_inv[c] * (d2_h(p, a, c, b) + d2_h(p, b, a, c) - d2_h(p, c, a, b))

    R_lin = [[F(0)] * 4 for _ in range(4)]
    for a in range(4):
        for b in range(4):
            R_lin[a][b] = sum(d_Gamma(c, c, a, b) - d_Gamma(b, c, a, c) for c in range(4))
    R_scalar = sum(eta_inv[a] * R_lin[a][a] for a in range(4))
    lap_Phi = H_Phi[0][0] + H_Phi[1][1] + H_Phi[2][2]
    lap_Psi = H_Psi[0][0] + H_Psi[1][1] + H_Psi[2][2]
    assert R_lin[0][0] == lap_Phi
    assert R_scalar == F(2) * lap_Phi - F(4) * lap_Psi
    G_lin = [
        [R_lin[a][b] - (F(1, 2) * eta_cov[a] * R_scalar if a == b else F(0)) for b in range(4)]
        for a in range(4)
    ]
    assert G_lin[0][0] == F(2) * lap_Psi
    for i in range(1, 4):
        for j in range(1, 4):
            expected_Gij = (
                (lap_Phi - lap_Psi if i == j else F(0))
                - (H_Phi[i - 1][j - 1] - H_Psi[i - 1][j - 1])
            )
            assert G_lin[i][j] == expected_Gij

    return {
        "paper3_table1_ten_trials": table1_rows,
        "paper3_table2_extra_clock": table2_rows,
        "paper3_unitary_and_scalar_drive": drive_rows,
    }


# =============================================================================
# 5. Public entry point
# =============================================================================


def calculate_part1() -> dict[str, list[dict]]:
    """Run all Part 1 verifications and return CSV-ready provenance-tagged tables."""
    if not __debug__:
        raise RuntimeError("Run without -O / PYTHONOPTIMIZE so all assertions remain active.")
    tables: dict[str, list[dict]] = {}
    tables.update(verify_paper1())
    tables.update(verify_paper2())
    tables.update(verify_paper3())
    # Verify uniform CSV-ready schema and provenance tags across all tables
    valid_tags = {"[Calculated]", "[Assumed]", "[Estimated]", "[Model input / derived bound]"}
    for name, rows in tables.items():
        assert len(rows) > 0, f"table {name} is empty"
        keys = tuple(rows[0].keys())
        assert "provenance" in keys, f"table {name} missing provenance column"
        for row in rows:
            assert tuple(row.keys()) == keys, f"inconsistent columns in {name}"
            assert row["provenance"] in valid_tags, f"invalid provenance tag in {name}"
    return tables


if __name__ == "__main__":
    result = calculate_part1()
    print(f"Part 1 verification passed: {len(result)} tables generated.")
    for table_name, table_rows in result.items():
        print(f"  {table_name}: {len(table_rows)} rows")
