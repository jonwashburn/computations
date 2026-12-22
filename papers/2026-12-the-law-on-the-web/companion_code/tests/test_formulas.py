"""The displayed formulas of the paper, one after another, on random numbers.

    python3 tests/test_formulas.py

Every test names the labels of the formulas it checks. Algebraic formulas are checked in exact complex fractions, with nothing
rounded; integrals are checked by adding up. The formulas are written here as the paper prints them, without the functions of the
calculator.
"""
import cmath
import math
import os
import random
import sys
import unittest
from fractions import Fraction as Fr
from itertools import combinations, permutations, product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.dont_write_bytecode = True
from weblaw_engine import CQ  # noqa: E402

R = random.Random(20261222)
TIMES = 25
pi, I = math.pi, CQ(0, 1)


# --- numbers, pairs, matrices

def z():
    while True:
        x = CQ(Fr(R.randint(-9, 9), R.randint(1, 4)), Fr(R.randint(-9, 9), R.randint(1, 4)))
        if x != 0:
            return x


def real():
    return CQ(Fr(R.choice([-1, 1]) * R.randint(1, 12), R.randint(1, 5)))


def unit():
    """a complex fraction of size 1"""
    x = z()
    return x * x / (x * x.conjugate())


def pair():
    return (z(), z())


def ar(u, v):
    return u[0] * v[1] - u[1] * v[0]


def ten(u, v):
    return [[u[i] * v[j] for j in (0, 1)] for i in (0, 1)]


def mix(*terms):
    """sum of number x pair, or of number x matrix"""
    if isinstance(terms[0][1][0], (list, tuple)):
        return [[sum((c * M[i][j] for c, M in terms[1:]), terms[0][0] * terms[0][1][i][j]) for j in (0, 1)] for i in (0, 1)]
    return tuple(sum((c * u[i] for c, u in terms[1:]), terms[0][0] * terms[0][1][i]) for i in (0, 1))


def det(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def left(M, u):
    """M(u, .)"""
    return tuple(u[0] * M[1][j] - u[1] * M[0][j] for j in (0, 1))


def right(M, w):
    """M(., w)"""
    return tuple(w[0] * M[i][1] - w[1] * M[i][0] for i in (0, 1))


def both(M, u, w):
    """M(u, w)"""
    return sum((u[0] * M[1][j] - u[1] * M[0][j]) * (w[0] if j else -w[1]) for j in (0, 1))


def bar(u):
    return tuple(x.conjugate() for x in u)


def times(A, B):
    return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in (0, 1)] for i in (0, 1)]


def on(A, u):
    return tuple(A[i][0] * u[0] + A[i][1] * u[1] for i in (0, 1))


def dagger(A):
    return [[A[j][i].conjugate() for j in (0, 1)] for i in (0, 1)]


def split(M):
    """m and m~ with M = m (x) m~, for a matrix with determinant zero"""
    assert det(M) == 0
    i, j = next((i, j) for i in (0, 1) for j in (0, 1) if M[i][j] != 0)
    return (M[0][j], M[1][j]), tuple(x / M[i][j] for x in M[i])


def size2(x):
    return x * x.conjugate()


def matrix():
    while True:
        M = [[z(), z()], [z(), z()]]
        if det(M) != 0:
            return M


def closed(f, a, b, n=60, reach=3.4):
    """integral from a to b, with a harmless logarithm allowed at either end"""
    total, h = 0.0, 2 * reach / n
    for k in range(n + 1):
        t = -reach + h * k
        s = math.sinh(t) * pi / 2
        w = pi / 2 * math.cosh(t) / math.cosh(s) ** 2
        # distance from the nearer end, without loss of digits
        d = (b - a) / (1 + math.exp(2 * abs(s)))
        x = a + d if s < 0 else b - d
        if a < x < b and w > 0:                                  # never at an end itself
            total += w * f(x)
    return total * h * (b - a) / 2


class Section2(unittest.TestCase):
    def test_areas(self):
        """eq:area, eq:plucker"""
        for _ in range(TIMES):
            a, b, u, L = pair(), pair(), pair(), matrix()
            self.assertEqual(ar(on(L, a), on(L, b)), det(L) * ar(a, b))
            self.assertEqual(mix((ar(a, b), u)), mix((ar(u, b), a), (-ar(u, a), b)))

    def test_contractions(self):
        """eq:contract, lem:contract (a) to (e)"""
        for _ in range(TIMES):
            f, g, f2, g2, u, v, w, y, a, b, x = pair(), pair(), pair(), pair(), pair(), pair(), pair(), pair(), pair(), pair(), z()
            M = mix((1, ten(f, g)), (1, ten(f2, g2)))
            self.assertEqual(both(M, u, w), ar(u, f) * ar(w, g) + ar(u, f2) * ar(w, g2))
            self.assertEqual(left(M, u), mix((ar(u, f), g), (ar(u, f2), g2)))
            self.assertEqual(right(M, w), mix((ar(w, g), f), (ar(w, g2), f2)))
            self.assertEqual(both(M, u, w), ar(w, left(M, u)))
            self.assertEqual(both(M, u, w), ar(u, right(M, w)))
            self.assertEqual(det(M), ar(f, f2) * ar(g, g2))
            self.assertEqual(det(mix((1, M), (-x, ten(a, b)))), det(M) - x * both(M, a, b))
            self.assertEqual(ar(left(M, u), left(M, v)), det(M) * ar(u, v))
            self.assertEqual(ar(right(M, w), right(M, y)), det(M) * ar(w, y))
            self.assertEqual(right(M, left(M, u)), mix((-det(M), u)))
            self.assertEqual(left(M, right(M, w)), mix((-det(M), w)))

    def test_postings_and_exchanges(self):
        """eq:posting, eq:exchange, eq:K, def:cost, lem:costtotal"""
        for _ in range(TIMES):
            l, lt, k, kt, x = pair(), pair(), pair(), pair(), z()
            self.assertEqual(mix((1, ten(l, mix((1, lt), (-x, kt)))), (1, ten(mix((1, k), (x, l)), kt))), mix((1, ten(l, lt)), (1, ten(k, kt))))
            l1, l2, n1t, n2t, A = pair(), pair(), pair(), pair(), matrix()
            (a, b), (c, d) = A
            n1, n2, l1t, l2t = mix((a, l1), (b, l2)), mix((c, l1), (d, l2)), mix((a, n1t), (c, n2t)), mix((b, n1t), (d, n2t))
            P = mix((1, ten(l1, l1t)), (1, ten(l2, l2t)))
            self.assertEqual(P, mix((1, ten(n1, n1t)), (1, ten(n2, n2t))))
            K = mix((1, ten(n1, n1t)), (-1, ten(l1, l1t)))
            self.assertEqual(K, mix((1, ten(l2, l2t)), (-1, ten(n2, n2t))))
            self.assertEqual(det(K), b * c * ar(l1, l2) * ar(n1t, n2t))
            self.assertEqual(det(P), ar(l1, l2) * ar(l1t, l2t))
            self.assertEqual(2 * b * c / det(A), 2 * det(K) / det(P))
            m, n, p, q = z(), z(), z(), z()
            B = [[m * a * p, m * b * q], [n * c * p, n * d * q]]
            self.assertEqual(2 * B[0][1] * B[1][0] / det(B), 2 * b * c / det(A))

    def test_momentum(self):
        """eq:momentum, and the hand of a credit"""
        def parts(T):
            return (T[0][0] + T[1][1]) / 2, (-(T[0][1] + T[1][0]) / 2, (T[0][1] - T[1][0]) / (2 * I), (T[1][1] - T[0][0]) / 2)      # T = p0 - p.sigma
        for _ in range(TIMES):
            c, a, b = z(), real(), real()
            T = [[a, c], [c.conjugate(), b]]
            p0, p = parts(T)
            self.assertTrue(p0.im == 0 and all(x.im == 0 for x in p))
            self.assertEqual(det(T), p0 * p0 - sum((x * x for x in p), CQ(0)))
            l, L = pair(), matrix()
            T = ten(l, bar(l))
            p0, p = parts(T)
            self.assertEqual((p0, det(T)), ((size2(l[0]) + size2(l[1])) / 2, 0))
            spin = [[p[2], p[0] - I * p[1]], [p[0] + I * p[1], -p[2]]]
            self.assertEqual(on(spin, l), mix((-p0, l)))                                       # p.sigma l = -|p| l: left-handed
            self.assertEqual(ten(on(L, l), bar(on(L, l))), times(times(L, T), dagger(L)))

    def test_price(self):
        """eq:price: cosh r - 1, with exp(r/2) and exp(-r/2) the singular values"""
        for _ in range(TIMES):
            A = matrix()
            s = abs(complex(det(A))) ** 0.5
            t = sum(abs(complex(x)) ** 2 for row in A for x in row) / s ** 2          # sum of the squares of the singular values
            x = t / 2 + math.sqrt(max(t * t / 4 - 1, 0))                              # exp(r)
            self.assertAlmostEqual(t / 2 - 1, math.cosh(math.log(x)) - 1, delta=1e-9 * t)
            self.assertAlmostEqual(t / 2 - 1, (x + 1 / x) / 2 - 1, delta=1e-9 * t)

    def test_one_clock_and_along_the_books(self):
        """prop:clock, eq:books, eq:bookprice, eq:su11, the boost in thm:boost, eq:deflection"""
        for _ in range(TIMES):
            m, n = R.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]), unit()
            al, be, ph = CQ(Fr(m[0], m[2])) * unit(), CQ(Fr(m[1], m[2])) * unit(), n
            U = [[ph * al, ph * be], [-ph * be.conjugate(), ph * al.conjugate()]]
            self.assertEqual(sum(size2(x) for row in U for x in row) / 2 - 1, 0)
            u, v = pair(), pair()
            u2, v2 = mix((U[0][0], u), (U[0][1], v)), mix((U[1][0], u), (U[1][1], v))
            A = [[det(U) / U[1][1], U[0][1] / U[1][1]], [-U[1][0] / U[1][1], 1 / U[1][1]]]
            self.assertEqual((mix((A[0][0], u), (A[0][1], v2)), mix((A[1][0], u), (A[1][1], v2))), (u2, v))
            e2 = ph                                                                     # the phase exp(i delta)
            self.assertEqual(A, [[e2 / al.conjugate(), be / al.conjugate()], [be.conjugate() / al.conjugate(), e2.conjugate() / al.conjugate()]])
            s = size2(U[0][1])
            self.assertEqual(size2(det(A)), 1)
            price, cost = sum(size2(x) for row in A for x in row) / 2 - 1, 2 * A[0][1] * A[1][0] / det(A)
            self.assertEqual((price, cost), (2 * s / (1 - s), 2 * s / (1 - s)))
            # the frame in which u and v' are opposite: one matrix does to both what the exchange does, and it is a boost
            la, mu = z(), z()
            mu = la * unit()
            u, v2 = (la, CQ(0)), (CQ(0), mu)
            L = [[A[0][0], A[1][0] * la / mu], [A[0][1] * mu / la, A[1][1]]]
            self.assertEqual((on(L, u), on(L, v2)), (mix((A[0][0], u), (A[0][1], v2)), mix((A[1][0], u), (A[1][1], v2))))
            sq = times(dagger(L), L)
            self.assertEqual((sq[0][0] + sq[1][1], size2(det(L))), (2 * (price + 1), 1))
            turn = L[0][0] * L[1][1] / (L[0][1] * L[1][0])                              # the phases of the four entries fit
            self.assertEqual(turn, 1 / s)
            # deflection
            u, v = (la, CQ(0)), (CQ(0), la)
            u2 = mix((U[0][0], u), (U[0][1], v))
            cos2 = size2(u[0].conjugate() * u2[0] + u[1].conjugate() * u2[1]) / (size2(la) * (size2(u2[0]) + size2(u2[1])))     # cos^2 of half the angle
            self.assertEqual(cost, 2 * (1 - cos2) / cos2)

    def test_three_kinds(self):
        """thm:kinds and tab:kinds"""
        for _ in range(TIMES):
            x = Fr(R.randint(1, 9), R.randint(1, 9))
            co, si = (1 - x * x) / (1 + x * x), 2 * x / (1 + x * x)
            ch, sh = (x + 1 / x) / 2, (x - 1 / x) / 2
            for A, J, p in (([[co, si], [-si, co]], -2 * si * si, 0), ([[ch, sh], [sh, ch]], 2 * sh * sh, 2 * sh * sh), ([[sh, ch], [ch, sh]], -2 * sh * sh - 2, 2 * sh * sh)):
                self.assertEqual(abs(det(A)), 1)
                self.assertEqual(2 * A[0][1] * A[1][0] / det(A), J)
                self.assertEqual(sum(y * y for r in A for y in r) / 2 - 1, p)
            A = [[z(), z()], [z(), z()]]
            if det(A) != 0:
                self.assertEqual(2 * A[1][1] * A[0][0] / -det(A), -2 - 2 * A[0][1] * A[1][0] / det(A))
        for c in (Fr(1, 2), Fr(0), Fr(-1, 2), Fr(3, 5)):                                # c = cosine; s = 1
            t, u = -(1 - c) / 2, -(1 + c) / 2
            si2, tan2 = (1 - c) / 2, (1 - c) / (1 + c)
            self.assertEqual((2 * t, 2 * t / u, 2 / u), (-2 * si2, 2 * tan2, -2 - 2 * tan2))

    def test_what_can_stand(self):
        """lem:canstand, eq:sylvester"""
        for _ in range(TIMES):
            for j, stands in ((real(), True), (CQ(real().re, 3), False)):
                D, a, b = z(), z(), z()
                if j == -1:
                    continue
                c, d = j * D / b, (1 + j) * D / a
                self.assertEqual(a * d - b * c, D)
                t = -c.conjugate() * d / (a.conjugate() * b)
                self.assertEqual(t, -a * d * (b * c).conjugate() / size2(a * b))
                self.assertEqual(t.im == 0, stands)
                M = times(dagger([[a, b], [c, d]]), times([[t, CQ(0)], [CQ(0), CQ(1)]], [[a, b], [c, d]]))
                self.assertEqual(M[0][1], 0)
                self.assertEqual(M[1][0] == 0, stands)


class Section3(unittest.TestCase):
    def test_the_reading(self):
        """eq:whatisleft, eq:ratio, and the exchange chosen in the proof of thm:act"""
        w = lambda l, r, n: ar(l, r) * ar(r, n) / ar(l, n)
        for _ in range(TIMES):
            l, r, (a, b), (c, d) = pair(), pair(), pair(), pair()
            n, r2, D, x = mix((a, l), (b, r)), mix((c, l), (d, r)), a * d - b * c, ar(l, r)
            if D == 0 or x == 0:
                continue
            self.assertEqual((ar(l, n), ar(r, n), ar(l, r2), ar(r2, n)), (b * x, -a * x, d * x, -D * x))
            self.assertEqual((w(l, r, n), w(l, r2, n)), (-a * x / b, -d * D * x / b))
            self.assertEqual(w(l, r2, n) / w(l, r, n), d * D / a)
            self.assertEqual(2 * b * c / D, 2 * ar(l, n) * ar(r, r2) / (ar(l, r) * ar(r2, n)))
            p = z()
            self.assertEqual(w(mix((p, l)), r, n), w(l, r, n))
            self.assertEqual(w(l, r, mix((p, n))), w(l, r, n))
            self.assertEqual(w(l, mix((p, r)), n), p * p * w(l, r, n))
            size, D, b = CQ(abs(real().re)), unit(), z()                                   # q = -|q| D^2
            q, c, d = -size * D * D, -(1 + size) * D / b, -size * D
            self.assertEqual((d - b * c, 2 * (d - D) / D, d * D), (D, -2 * (1 + size), q))

    def test_rivals(self):
        """tab:ablation: the total that is seen, and other counts"""
        for _ in range(TIMES):
            l1, l2, n1t, n2t, A = pair(), pair(), pair(), pair(), matrix()
            (a, b), (c, d) = A
            n1, n2, l1t, l2t = mix((a, l1), (b, l2)), mix((c, l1), (d, l2)), mix((a, n1t), (c, n2t)), mix((b, n1t), (d, n2t))
            K = mix((1, ten(n1, n1t)), (-1, ten(l1, l1t)))
            q1, q2, m2 = ar(l1, n1) * ar(l1t, n1t), ar(l2, n2) * ar(l2t, n2t), real()
            self.assertEqual((q1, q2), (-det(K), -det(K)))
            if det(K) != m2:
                self.assertEqual(q1 / (q1 + m2) / det(K), 1 / (det(K) - m2))
            for k in (1, 2, 3):
                self.assertEqual(ar(l1, l2) ** (2 * k) / (ar(l1, n1) * ar(l2, n2)) ** k, (-1) ** k / (b * c) ** k)

    def test_the_weight_of_an_exchange(self):
        """eq:W, read on either side of the books; eq:photon; the current in eq:strength"""
        sigma_bar = ([[CQ(1), CQ(0)], [CQ(0), CQ(1)]], [[CQ(0), CQ(-1)], [CQ(-1), CQ(0)]], [[CQ(0), I], [-I, CQ(0)]], [[CQ(-1), CQ(0)], [CQ(0), CQ(1)]])
        for _ in range(TIMES):
            l1, l2, n1t, n2t, A, g1, g2 = pair(), pair(), pair(), pair(), matrix(), real(), real()
            (a, b), (c, d) = A
            n1, n2, l1t, l2t = mix((a, l1), (b, l2)), mix((c, l1), (d, l2)), mix((a, n1t), (c, n2t)), mix((b, n1t), (d, n2t))
            K, J = mix((1, ten(n1, n1t)), (-1, ten(l1, l1t))), 2 * b * c / det(A)
            W = ar(l1, l2) * ar(l2, l1) * g1 / ar(l1, n1) * g2 / ar(l2, n2)
            self.assertEqual((W, W), (g1 * g2 / (b * c), 2 * g1 * g2 / (J * det(A))))
            self.assertEqual(W, ar(n1t, n2t) * ar(n2t, n1t) * g1 * g2 / (ar(n1t, l1t) * ar(n2t, l2t)))
            self.assertEqual(W, g1 * g2 * ar(l1, l2) * ar(n1t, n2t) / det(K))
            # j1.j2 with j = n~^T sigma-bar l
            j = [[sum(nt[i] * S[i][k] * l[k] for i in (0, 1) for k in (0, 1)) for S in sigma_bar] for nt, l in ((n1t, l1), (n2t, l2))]
            self.assertEqual(j[0][0] * j[1][0] - j[0][1] * j[1][1] - j[0][2] * j[1][2] - j[0][3] * j[1][3], 2 * ar(l1, l2) * ar(n1t, n2t))

    def test_light(self):
        """eq:lightbalance, eq:hands, eq:vertex"""
        for _ in range(TIMES):
            for eps in (1, -1):
                h, rho = real(), pair()
                l, q, k, (al, be, ga) = pair(), pair(), pair(), (z(), z(), z())             # other sides are multiples of one pair: read on the holdings
                lt, qt, nt, n = mix((al, k)), mix((be, k)), mix((ga, k)), mix((al / ga, l), (eps * be / ga, q))
                self.assertEqual(ten(n, nt), mix((1, ten(l, lt)), (eps, ten(q, qt))))
                self.assertEqual(ar(l, q) * ar(q, l) * h / ar(l, n), eps * h * ar(l, q) * ar(nt, rho) / ar(rho, qt))
                lt, qt, k, (al, be, ga) = pair(), pair(), pair(), (z(), z(), z())           # holdings are multiples of one pair: read on the other sides
                l, q, n, nt = mix((al, k)), mix((be, k)), mix((ga, k)), mix((al / ga, lt), (eps * be / ga, qt))
                self.assertEqual(ten(n, nt), mix((1, ten(l, lt)), (eps, ten(q, qt))))
                self.assertEqual(ar(nt, qt) * ar(qt, nt) * h / ar(nt, lt), -eps * h * ar(l, rho) * ar(nt, qt) / ar(rho, q))

    def test_two_polarized_electrons(self):
        """eq:asym, eq:asymnofront, tab:asym"""
        for c in (Fr(0), Fr(1, 3), Fr(-3, 5), Fr(7, 9), Fr(-1, 2)):
            t, u, s, si2 = -(1 - c) / 2, -(1 + c) / 2, 1, 1 - c * c
            self.assertEqual((t ** 4 + u ** 4 - s) / (t ** 4 + u ** 4 + s), -(7 + c * c) * si2 / (3 + c * c) ** 2)
            self.assertEqual((t ** 2 + u ** 2 - s) / (t ** 2 + u ** 2 + s), -si2 / (3 + c * c))
            equal, opposite = (1 / t + 1 / u) ** 2, u * u / (t * t) + t * t / (u * u)        # both areas have the size s = 1
            self.assertEqual(equal, (1 / (t * u)) ** 2)
            self.assertEqual((opposite - equal) / (opposite + equal), (t ** 4 + u ** 4 - s) / (t ** 4 + u ** 4 + s))
            bare = 1 / (t * t) + 1 / (u * u)
            self.assertEqual((bare - equal) / (bare + equal), -si2 / (3 + c * c))

    def test_the_factor_of_four(self):
        """sec:polarized: the asymmetry (1 - 2R)/(1 + 2R) at a right angle, if one reading at the cost 1 is R times as frequent as one outcome at the cost 2"""
        asymmetry = lambda R: Fr(2 - 4 * R) / (2 + 4 * R)                                      # equal hands: two equal amplitudes, so 2 x 2 x R
        for R in (Fr(4), Fr(1), Fr(15, 4), Fr(3)):
            self.assertEqual(asymmetry(R), (1 - 2 * R) / (1 + 2 * R))
        self.assertEqual((asymmetry(Fr(4)), asymmetry(Fr(1))), (Fr(-7, 9), Fr(-1, 3)))
        size, error = Fr(7, 9) * Fr(8600, 8744), 0.0102
        R = lambda a: (1 + a) / (1 - a) / 2
        self.assertAlmostEqual(float(R(size)), 3.75, delta=0.01)
        self.assertAlmostEqual((R(float(size) + error) - R(float(size) - error)) / 2, 0.18, delta=0.01)


def permute_line(S, l, lt, kt, K, V):
    """eq:line"""
    total = CQ(0)
    for order in permutations(S):
        h, P = l, ten(l, lt)
        for i, j in enumerate(order):
            if i == len(order) - 1:
                total += both(V[j], h, kt)
            else:
                y, P = left(V[j], h), mix((1, P), (1, K[j]))
                h = mix((-1 / det(P), right(P, y)))
    return total


def printed_line(S, l, lt, kt, K, V):
    """eq:lineconv, with v from V(h, w) = w^T v h"""
    v = {j: [[V[j][1][1], -V[j][0][1]], [-V[j][1][0], V[j][0][0]]] for j in S}
    total = CQ(0)
    for order in permutations(S):
        y, P, D = on(v[order[0]], l), ten(l, lt), CQ(1)
        for before, j in zip(order, order[1:]):
            P = mix((1, P), (1, K[before]))
            y, D = on(v[j], on(P, y)), D * det(P)
        total += (kt[0] * y[0] + kt[1] * y[1]) / D
    return total


def by_histories(S, l, lt, k, kt, K, V):
    """def:history: (sum, number of histories)"""
    S = tuple(S)
    if len(S) == 1:
        return both(V[S[0]], l, kt), 1
    total, count = CQ(0), 0
    for r in range(1, len(S)):
        for F in combinations(S, r):
            rest = [j for j in S if j not in F]
            P = mix((1, ten(l, lt)), *((1, K[j]) for j in F))
            x = det(P) / both(P, l, kt)
            m, mt = split(mix((1, P), (-x, ten(l, kt))))
            a, na = by_histories(F, l, mix((1, lt), (-x, kt)), m, mt, K, V)
            b, nb = by_histories(rest, m, mt, mix((1, k), (-x, l)), kt, K, V)
            total, count = total + a * b / det(P), count + na * nb
    return total, count


def each_history(S, l, lt, k, kt, K, V):
    """def:history, one by one: (amplitude, {meeting: "first" or "last"}), where the second says which meetings were split off alone, and at which end"""
    if len(S) == 1:
        yield both(V[S[0]], l, kt), {}
        return
    for r in range(1, len(S)):
        for F in combinations(S, r):
            rest = tuple(j for j in S if j not in F)
            P = mix((1, ten(l, lt)), *((1, K[j]) for j in F))
            x = det(P) / both(P, l, kt)
            m, mt = split(mix((1, P), (-x, ten(l, kt))))
            here = dict([(F[0], "first")] * (len(F) == 1) + [(rest[0], "last")] * (len(rest) == 1))
            second = list(each_history(rest, m, mt, mix((1, k), (-x, l)), kt, K, V))
            for a, ha in each_history(F, l, mix((1, lt), (-x, kt)), m, mt, K, V):
                for b, hb in second:
                    yield a * b / det(P), {**here, **ha, **hb}


def field(eps, q0, qt, rho, side, g=1):
    """eq:vertex: what a quantum does to an account. eps = 1 if it is taken in, -1 if it is left standing"""
    return mix((eps * g / ar(rho, qt), ten(q0, rho))) if side == "holdings" else mix((-eps * g / ar(rho, q0), ten(rho, qt)))


def curve_of(l, lt, k, kt, K, V):
    """eq:curvebalance to eq:omega: (at, N, law). at(c) gives m1, the other side of m2, x, y, w and the slope of the constraint; N what the meetings weigh; law the two amplitudes of def:history"""
    P1 = mix((1, ten(l, lt)), (1, K[0]))
    P2 = mix((1, P1), (1, K[1]))
    r1, r2 = pair(), pair()
    mu, nu = mix((1 / ar(l, r1), r1)), mix((1 / ar(kt, r2), r2))
    m1t, m2 = left(P1, l), right(P2, kt)

    def at(c):
        m1 = mix((1, mu), (c, l))
        m2t = mix((1, nu), (-both(K[1], m1, nu) / both(K[1], m1, kt), kt))
        return m1, m2t, -both(P1, m1, kt), -both(P2, l, m2t), both(P1, m1, m2t), both(K[1], m1, kt)
    N = lambda m1, m2t: both(V[0], l, m1t) * both(V[1], m1, m2t) * both(V[2], m2, kt)
    law = []
    for F in ((0,), (0, 1)):
        P = mix((1, ten(l, lt)), *((1, K[j]) for j in F))
        x = det(P) / both(P, l, kt)
        m, mt = split(mix((1, P), (-x, ten(l, kt))))
        if len(F) == 1:                                                                      # then the second part is divided after meeting 2
            Q = mix((1, ten(m, mt)), (1, K[1]))
            p, pt = split(mix((1, Q), (-det(Q) / both(Q, m, kt), ten(m, kt))))
            law.append(both(V[0], l, mt) * both(V[1], m, pt) * both(V[2], p, kt) / (det(P) * det(Q)))
        else:                                                                                # the first part is divided after meeting 1
            Q = mix((1, ten(l, mix((1, lt), (-x, kt)))), (1, K[0]))
            p, pt = split(mix((1, Q), (-det(Q) / both(Q, l, mt), ten(l, mt))))
            law.append(both(V[0], l, pt) * both(V[1], p, mt) * both(V[2], m, kt) / (det(P) * det(Q)))
    return at, N, law, (P1, P2, mu, nu, m1t, m2)


def polynomial(f):
    """(f0, f1, f2) of a quadratic polynomial, from three values"""
    a, b, c = f(CQ(0)), f(CQ(1)), f(CQ(-1))
    return a, (b - c) / 2, (b + c) / 2 - a


def stretch(n):
    """an account with n meetings that pass anything at all, and fields that do anything at all"""
    l, lt, k, kt = pair(), pair(), pair(), pair()
    K = [matrix() for _ in range(n - 1)]
    K.append(mix((1, ten(k, kt)), (-1, ten(l, lt)), *((-1, M) for M in K)))
    return l, lt, k, kt, K, [matrix() for _ in range(n)]


class Section4(unittest.TestCase):
    def test_one_amount(self):
        """lem:oneamount, eq:parts, eq:cutweight"""
        for _ in range(TIMES):
            l, lt, k, kt, K, V = stretch(3)
            for F in ((0,), (1,), (0, 2), (1, 2)):
                rest = [j for j in range(3) if j not in F]
                P = mix((1, ten(l, lt)), *((1, K[j]) for j in F))
                x, y = det(P) / both(P, l, kt), z()
                self.assertEqual(det(mix((1, P), (-y, ten(l, kt)))), det(P) - y * both(P, l, kt))
                m, mt = split(mix((1, P), (-x, ten(l, kt))))
                self.assertEqual(mix((1, ten(l, mix((1, lt), (-x, kt)))), *((1, K[j]) for j in F)), ten(m, mt))
                self.assertEqual(mix((1, ten(m, mt)), *((1, K[j]) for j in rest)), ten(mix((1, k), (-x, l)), kt))

    def test_what_a_middle_can_bring(self):
        """prop:middle, eq:noscale: 1/det P has no scale; its size, 1/r and 1/r^2 each fail one condition"""
        for _ in range(TIMES):
            P, P2, l, kt, p = matrix(), matrix(), pair(), pair(), z()
            r, e, et = both(P, l, kt), right(P, kt), left(P, l)
            self.assertEqual((ar(l, e), ar(kt, et)), (r, r))
            self.assertEqual(P, mix((det(P) / r, ten(l, kt)), (1 / r, ten(e, et))))
            for c, scale_free, unit_free in ((lambda M, h: 1 / det(M), True, True), (lambda M, h: 1 / both(M, h, kt), False, False), (lambda M, h: 1 / both(M, h, kt) ** 2, True, False)):
                self.assertEqual(c(mix((p, P)), l) * c(mix((p, P2)), l) * p ** 4 == c(P, l) * c(P2, l), scale_free or p ** 2 == 1)
                self.assertEqual(c(P, mix((p, l))) == c(P, l), unit_free or p ** 2 == 1)
            # with sizes: c(pP) c(pP') p^4 = c(P) c(P') p^4 / |p|^4, which is the right side only if p^4 is a positive number
            self.assertEqual(size2(det(mix((p, P)))), size2(p) ** 2 * size2(det(P)))
        self.assertNotEqual(CQ(1, 1) ** 4, size2(CQ(1, 1)) ** 2)

    def test_the_line_and_the_histories(self):
        """thm:line, eq:line, eq:lineconv, eq:recursion, prop:count"""
        for n, again in ((1, 6), (2, 6), (3, 5), (4, 2)):
            for _ in range(again):
                l, lt, k, kt, K, V = stretch(n)
                line = permute_line(range(n), l, lt, kt, K, V)
                total, count = by_histories(range(n), l, lt, k, kt, K, V)
                self.assertEqual((total, count), (line, math.factorial(2 * n - 2) // math.factorial(n - 1)))
                self.assertEqual(printed_line(range(n), l, lt, kt, K, V), line)

    def test_a_law_for_partial_sums(self):
        """inside thm:line: the orders of numbers that add to zero"""
        for n in (2, 3, 4):
            r = [real() for _ in range(n)]
            total = CQ(0)
            for order in permutations(r):
                s, p = CQ(0), CQ(1)
                for x in order:
                    s += x
                    p *= s
                if p == 0:
                    break
                total += 1 / p
            else:
                p = CQ(1)
                for x in r:
                    p *= x
                self.assertEqual(total, 1 / p)

    def test_which_histories_weigh_nothing(self):
        """prop:zeros: exactly the histories in which a quantum is split off last (read on the holdings) or first (read on the other sides); one quantum takes one half"""
        end = {"holdings": "last", "other sides": "first"}
        for n in (2, 3, 4):
            for quanta in (1, 2) if n > 2 else (1,):
                for _ in range(4):
                    light = [(R.choice((1, -1)), R.choice(("holdings", "other sides"))) for _ in range(quanta)]
                    l, lt, k, kt = (pair() for _ in range(4))
                    qs = [(pair(), pair()) for _ in light]
                    K = [mix((eps, ten(*q))) for (eps, _), q in zip(light, qs)] + [matrix() for _ in range(n - quanta - 1)]
                    K.append(mix((1, ten(k, kt)), (-1, ten(l, lt)), *((-1, M) for M in K)))
                    V = [field(eps, *q, pair(), side) for (eps, side), q in zip(light, qs)] + [matrix() for _ in range(n - quanta)]
                    found = list(each_history(tuple(range(n)), l, lt, k, kt, K, V))
                    self.assertEqual(len(found), math.factorial(2 * n - 2) // math.factorial(n - 1))
                    for w, how in found:
                        self.assertEqual(w == 0, any(how.get(j) == end[side] for j, (_, side) in enumerate(light)))
                    for j, (_, side) in enumerate(light):
                        self.assertEqual(2 * sum(how.get(j) == end[side] for _, how in found), len(found))
                    self.assertGreaterEqual(2 * sum(w == 0 for w, _ in found), len(found))

    def test_two_quanta_can_take_every_history(self):
        """prop:zeros, an example in whole numbers: two quanta read on the holdings and nothing else"""
        l = kt = (CQ(1), CQ(0))
        lt, k, q1, q2 = (CQ(3), CQ(Fr(-1, 2))), (CQ(6), CQ(4)), ((CQ(1), CQ(1)), (CQ(2), CQ(1))), ((CQ(1), CQ(2)), (CQ(1), CQ(Fr(-1, 2))))
        K = [ten(*q1), ten(*q2)]
        self.assertEqual(mix((1, ten(l, lt)), (1, K[0]), (1, K[1])), ten(k, kt))
        self.assertEqual([(det(P), both(P, l, kt)) for P in (mix((1, ten(l, lt)), (1, M)) for M in K)], [(4, 1), (-2, -1)])
        V = [field(1, *q, pair(), "holdings") for q in (q1, q2)]
        self.assertEqual([w for w, _ in each_history((0, 1), l, lt, k, kt, K, V)], [0, 0])
        self.assertEqual(permute_line((0, 1), l, lt, kt, K, V), 0)

    def test_the_poles_of_a_stretch(self):
        """eq:poles with H = 0, eq:webrecursion: an amount posted from the first entry to the last"""
        for n, again in ((2, 5), (3, 3)):
            for _ in range(again):
                l, lt, k, kt, K, V = stretch(n)
                parts = []
                for r in range(1, n):
                    for F in combinations(range(n), r):
                        rest = [j for j in range(n) if j not in F]
                        P = mix((1, ten(l, lt)), *((1, K[j]) for j in F))
                        x = det(P) / both(P, l, kt)
                        m, mt = split(mix((1, P), (-x, ten(l, kt))))
                        parts.append((P, by_histories(F, l, mix((1, lt), (-x, kt)), m, mt, K, V)[0] * by_histories(rest, m, mt, mix((1, k), (-x, l)), kt, K, V)[0]))
                for t in (CQ(0), z(), z()):
                    whole = by_histories(range(n), l, mix((1, lt), (-t, kt)), mix((1, k), (-t, l)), kt, K, V)[0]
                    self.assertEqual(whole, sum((w / det(mix((1, P), (-t, ten(l, kt)))) for P, w in parts), CQ(0)))

    def test_one_account_that_gives_out_light(self):
        """eq:oneline: the line of an account that meets one other event, and quanta that are all read on the other sides, taken in or left standing"""
        for r in (0, 1, 2, 3):
            for _ in range(4):
                l, lt, n, nt, g, V0 = pair(), pair(), pair(), pair(), real(), matrix()
                quanta = [(R.choice((1, -1)), pair(), pair()) for _ in range(r)]
                K = [mix((eps, ten(h, o))) for eps, h, o in quanta]
                K0 = mix((1, ten(n, nt)), (-1, ten(l, lt)), *((-1, M) for M in K))
                E = ar(l, n) ** (r - 1)
                for _, h, _ in quanta:
                    E = E / (ar(l, h) * ar(h, n))
                for ref in (l, pair()):                                                      # any reference pair gives the same
                    V = [field(eps, h, o, ref, "other sides", g) for eps, h, o in quanta]
                    if r or ref is l:
                        self.assertEqual(permute_line(range(r + 1), l, lt, nt, [K0] + K, [V0] + V), -g ** r * E * both(K0, l, left(V0, l)))
        for eps in (1, -1):                                                                  # the other event is a quantum read on the holdings
            l, q0, qt, g = pair(), pair(), pair(), real()
            self.assertEqual(both(mix((eps, ten(q0, qt))), l, left(field(eps, q0, qt, pair(), "holdings", g), l)), g * ar(l, q0) ** 2)

    def test_a_photon_in_four_ways(self):
        """eq:fourways"""
        e = ((CQ(1), CQ(0)), (CQ(0), CQ(1)))
        for _ in range(TIMES):
            u, ut, v, vt = pair(), pair(), pair(), pair()
            total = sum((both(ten(e[i], e[j]), u, ut) * both(mix(((-1) ** (i + j), ten(e[1 - i], e[1 - j]))), v, vt) for i in (0, 1) for j in (0, 1)), CQ(0))
            self.assertEqual(total, ar(u, v) * ar(ut, vt))

    def test_light_of_one_hand(self):
        """eq:chains, eq:onehand, eq:eikonal"""
        def chain(g, l, hs, n):
            total = CQ(0)
            for order in permutations(hs):
                p, last = CQ(1), l
                for x in (*order, n):
                    p, last = p * g / ar(last, x), x
                total += p
            return total
        for r in (0, 1, 2, 3, 4):
            l, n, hs = pair(), pair(), [pair() for _ in range(r)]
            want = ar(l, n) ** (r - 1)
            for h in hs:
                want = want / (ar(l, h) * ar(h, n))
            self.assertEqual(chain(CQ(1), l, hs, n), want)
        for r in (0, 1, 2, 3):
            l, n, g, hs = (pair(), pair()), (pair(), pair()), (real(), real()), [pair() for _ in range(r)]
            total = CQ(0)
            for owner in product((0, 1), repeat=r):
                total += chain(g[0], l[0], [h for h, o in zip(hs, owner) if o == 0], n[0]) * chain(g[1], l[1], [h for h, o in zip(hs, owner) if o == 1], n[1])
            want = g[0] / ar(l[0], n[0]) * g[1] / ar(l[1], n[1])
            for h in hs:
                want = want * sum((g[a] * ar(l[a], n[a]) / (ar(l[a], h) * ar(h, n[a])) for a in (0, 1)), CQ(0))
            self.assertEqual(total, want)

    def test_the_curve_of_histories(self):
        """eq:curvebalance, eq:xyw, eq:omega, eq:pencil, prop:curve"""
        for _ in range(8):
            l, lt, k, kt, K, V = stretch(3)
            at, N, law, (P1, P2, mu, nu, m1t, m2) = curve_of(l, lt, k, kt, K, V)
            c = z()
            m1, m2t, x, y, w, _ = at(c)
            self.assertEqual(w, both(P2, m1, m2t))
            self.assertEqual(P1, mix((1, ten(m1, m1t)), (x, ten(l, m2t)), (w, ten(l, kt))))
            self.assertEqual(P2, mix((1, ten(m2, m2t)), (y, ten(m1, kt)), (w, ten(l, kt))))
            # the two histories of the law, and their places on the curve
            c0 = -both(P1, mu, kt) / both(P1, l, kt)                                         # x = 0
            m1, m2t, x, y, w, D = at(c0)
            self.assertEqual((x, N(m1, m2t) / (w * both(P1, l, kt) * y * D)), (0, law[0]))
            # the two places with w = 0, in decimals: a square root is needed
            C, B, A = polynomial(lambda c: at(c)[4] * at(c)[5])                              # w times the slope of the constraint
            middle = det(mix((1, P2), (1, P1))) - det(P2) - det(P1)
            self.assertEqual(B * B - 4 * A * C, middle * middle - 4 * det(P1) * det(P2))     # so w has two different zeros exactly when eq:pencil has two different roots
            A, B, C = complex(A), complex(B), complex(C)
            root = cmath.sqrt(B * B - 4 * A * C)
            total = 0j
            num = lambda M: [[complex(q) for q in row] for row in M]
            pr = lambda u: tuple(complex(q) for q in u)
            fP1, fP2, fK, fV = num(P1), num(P2), num(K[1]), [num(M) for M in V]
            fl, fkt, fmu, fnu, fm1t, fm2 = map(pr, (l, kt, mu, nu, m1t, m2))
            for c in ((-B + root) / (2 * A), (-B - root) / (2 * A)):
                m1 = mix((1, fmu), (c, fl))
                D = both(fK, m1, fkt)
                m2t = mix((1, fnu), (-both(fK, m1, fnu) / D, fkt))
                top = both(fV[0], fl, fm1t) * both(fV[1], m1, m2t) * both(fV[2], fm2, fkt)
                total += top / (-both(fP1, m1, fkt) * -both(fP2, fl, m2t) * (2 * A * c + B))  # w D = the polynomial, so w' D is its slope where w = 0
            want = complex(law[0] + law[1])
            self.assertLess(abs(total - want), 1e-7 * abs(want))

    def test_a_record_with_three_histories(self):
        """prop:curve the remark below it and the example "Equal roots" in app:worked: a record in general position for which eq:pencil has a double root. One history {x, y} is left, and its residue is the sum of the two amplitudes"""
        w = lambda *x: tuple(CQ(a) for a in x)
        l, lt, k, kt = w(1, 0), w(6, 5), w(7, 11), w(1, 0)
        K = [[w(-6, -4), w(1, 1)], [w(0, 1), w(1, 2)], [w(7, -2), w(9, -3)]]
        K = [[list(row) for row in M] for M in K]
        self.assertEqual(mix((1, ten(l, lt)), *((1, M) for M in K)), ten(k, kt))
        P = lambda *F: mix((1, ten(l, lt)), *((1, K[j - 1]) for j in F))
        self.assertEqual([(det(P(*F)), both(P(*F), l, kt)) for F in ((1,), (2,), (3,), (1, 2), (1, 3), (2, 3))], [(-1, 1), (6, 2), (-66, -3), (-4, 3), (-4, -2), (-53, -1)])
        for _ in range(TIMES):                                                               # x, y and w as printed in app:worked, with mu = nu = (0, 1)
            c = z()
            C = c / (2 * c - 1)
            m1, m2t = (c, CQ(1)), (C, CQ(1))
            self.assertEqual(both(K[1], m1, m2t), 0)
            self.assertEqual((-both(P(1), m1, kt), -both(P(1, 2), l, m2t), both(P(1), m1, m2t)), (1 - c, 2 - 3 * C, -c * c / (2 * c - 1)))
        for _ in range(6):
            V = [matrix() for _ in range(3)]
            at, N, law, (P1, P2, mu, nu, _, _) = curve_of(l, lt, k, kt, K, V)
            self.assertTrue(all(M != 0 for M in map(det, K)))
            C, B, A = polynomial(lambda c: at(c)[4] * at(c)[5])
            self.assertEqual(B * B, 4 * A * C)
            c = -B / (2 * A)                                                                 # the only place with w = 0
            _, _, x, y, w0, slope = at(c)
            self.assertEqual((w0, x, y / 2), (0, x, x))                                      # in units of the middles; x : y = 1 : 2
            self.assertTrue(x != 0 and slope != 0)
            x0, x1, _ = polynomial(lambda d: at(c + d)[2])
            y0, y1, y2 = polynomial(lambda d: at(c + d)[3] * at(c + d)[5])
            n0, n1, _ = polynomial(lambda d: N(*at(c + d)[:2]) * at(c + d)[5])
            self.assertEqual(y2, 0)
            self.assertEqual((n1 * x0 * y0 - n0 * (x1 * y0 + x0 * y1)) / (x0 * y0) ** 2 / A, law[0] + law[1])     # the residue at a double pole
            self.assertEqual(sum(a for a, _ in each_history((0, 1, 2), l, lt, k, kt, K, V)), permute_line((0, 1, 2), l, lt, kt, K, V))
        a, b, m1, m2t = (pair() for _ in range(4))
        self.assertEqual(both(ten(a, b), m1, m2t), ar(m1, a) * ar(m2t, b))                   # det K2 = 0: the constraint is a product, and the curve two lines


class Section5(unittest.TestCase):
    def test_how_entries_are_counted(self):
        """thm:middlecount, sec:counting, and the counts in app:growth: all from three elementary integrals"""
        far = 40.0
        energy = lambda f: closed(f, 0.0, far, 160)
        d4m = 2 * pi ** 2 * 2 * energy(lambda E: E * math.exp(-2 * E))                        # d^4 m = 2 pi^2 E dE dc
        self.assertAlmostEqual(d4m, pi ** 2, delta=1e-9)
        self.assertAlmostEqual(2 * pi * 4 * pi * energy(lambda E: E * E * math.exp(-2 * E) / (2 * E)), pi ** 2, delta=1e-9)   # 2 pi d^3p / 2E
        volume = 4 * pi / 3 * energy(lambda E: E ** 3 * math.exp(-2 * E))
        self.assertAlmostEqual(volume, pi / 2, delta=1e-9)
        self.assertAlmostEqual(pi ** 4 / volume, 2 * pi ** 3, delta=1e-7)
        self.assertAlmostEqual(pi ** 2 / 2 * 4 * pi, 2 * pi ** 3, delta=1e-12)

    def test_undoing(self):
        """lem:undoing (a)"""
        for _ in range(TIMES):
            n, si, ta = R.choice((2, 3)), R.choice((1, -1)), R.choice((1, -1))
            l, kt = pair(), pair()
            lt, k = mix((si, bar(l))), mix((ta, bar(kt)))
            H = lambda: (lambda a, b, c: [[a, c], [c.conjugate(), b]])(real(), real(), z())
            K = [H() for _ in range(n - 1)]
            v = [matrix() for _ in range(n)]
            y, P, D, Ps = on(v[0], l), ten(l, lt), CQ(1), []
            for j in range(1, n):
                P = mix((1, P), (1, K[j - 1]))
                Ps.append(P)
                y, D = on(v[j], on(P, y)), D * det(P)
            forward = (kt[0] * y[0] + kt[1] * y[1]) / D
            y = on(dagger(v[-1]), k)
            for j in range(n - 2, -1, -1):
                y = on(dagger(v[j]), on(Ps[j], y))
            self.assertEqual((lt[0] * y[0] + lt[1] * y[1]) / D, si * ta * forward.conjugate())
            # the field of a quantum taken in becomes that of one left standing
            q, rho = pair(), pair()
            M = mix((1 / ar(rho, bar(q)), ten(q, rho)))
            self.assertEqual(dagger(M), mix((1 / ar(bar(rho), q), ten(bar(rho), bar(q)))))
            # an exchange of each kind between standing entries
            a, b = CQ(Fr(3, 5)) * unit(), CQ(Fr(4, 5)) * unit()
            c, d = CQ(Fr(5, 4)) * unit(), CQ(Fr(3, 4)) * unit()
            for A, s in (([[a, b], [-b.conjugate(), a.conjugate()]], (1, 1)), ([[c, d], [d.conjugate(), c.conjugate()]], (1, -1)), ([[d.conjugate(), c.conjugate()], [c, d]], (1, -1))):
                l1, l2 = pair(), pair()
                l1t, l2t, D = mix((s[0], bar(l1))), mix((s[1], bar(l2))), det(A)
                n1, n2 = mix((A[0][0], l1), (A[0][1], l2)), mix((A[1][0], l1), (A[1][1], l2))
                n1t, n2t = mix((A[1][1] / D, l1t), (-A[1][0] / D, l2t)), mix((-A[0][1] / D, l1t), (A[0][0] / D, l2t))
                for x, xt in ((n1, n1t), (n2, n2t)):
                    self.assertIn(xt, (bar(x), mix((-1, bar(x)))))
                dK = det(mix((1, ten(n1, n1t)), (-1, ten(l1, l1t))))
                self.assertEqual(ar(n1, n2) * ar(l1t, l2t) / dK, (ar(l1, l2) * ar(n1t, n2t) / dK).conjugate())

    def test_an_exchange_at_its_pole(self):
        """lem:pole, and w1 w2 = -s in the proof of thm:uniqueexchange"""
        for _ in range(TIMES):
            l1, l2, n1t, n2t, a, x, d = pair(), pair(), pair(), pair(), z(), z(), z()
            want = -ar(l1, l2) * ar(n1t, n2t)
            # c = 0: account 1 reads on the holdings, account 2 on the other sides
            n1, n2, l1t, l2t = mix((a, l1), (x, l2)), mix((d, l2)), mix((a, n1t)), mix((x, n1t), (d, n2t))
            q, qt = split(mix((1, ten(n1, n1t)), (-1, ten(l1, l1t))))
            self.assertEqual(ten(q, qt), mix((1, ten(l2, l2t)), (-1, ten(n2, n2t))))
            self.assertEqual(ar(l1, q) * ar(q, l1) / ar(l1, n1) * ar(n2t, qt) * ar(qt, n2t) / ar(n2t, l2t), want)
            s = det(mix((1, ten(l1, l1t)), (1, ten(l2, l2t))))
            self.assertEqual(ar(l1, q) * ar(q, n1) / ar(l1, n1) * ar(n2t, qt) * ar(qt, l2t) / ar(n2t, l2t), -s)
            # b = 0: the other way round
            n1, n2, l1t, l2t = mix((a, l1)), mix((x, l1), (d, l2)), mix((a, n1t), (x, n2t)), mix((d, n2t))
            q, qt = split(mix((1, ten(n1, n1t)), (-1, ten(l1, l1t))))
            q, qt = mix((-1, q)), qt                                                          # account 1 gives it out
            self.assertEqual(ten(q, qt), mix((1, ten(l1, l1t)), (-1, ten(n1, n1t))))
            self.assertEqual(ar(l2, q) * ar(q, l2) / ar(l2, n2) * ar(n1t, qt) * ar(qt, n1t) / ar(n1t, l1t), want)

    @staticmethod
    def line_of_two(l, lt, k, kt, K, V, F):
        """eq:line for an account that meets the total K through the field V and one other event through the field F, in both orders"""
        P, P_ = mix((1, ten(l, lt)), (1, K)), mix((1, ten(k, kt)), (-1, K))
        after = lambda P, W: mix((-1 / det(P), right(P, left(W, l))))
        return both(F, after(P, V), kt) + both(V, after(P_, F), kt)

    def test_the_two_hands_of_a_quantum_in_between(self):
        """eq:twohands, also with other events of any kind beside it, and eq:twocomptons"""
        e = ((CQ(1), CQ(0)), (CQ(0), CQ(1)))
        for _ in range(TIMES):
            q, qt, r, r_ = pair(), pair(), pair(), pair()
            K = ten(q, qt)
            one, two = [(pair(), pair(), pair(), pair(), sign, matrix()) for sign in (1, -1)]
            L1, L2 = (lambda V, a=a: self.line_of_two(a[0], a[1], a[2], a[3], mix((a[4], K)), V, a[5]) for a in (one, two))
            # taken in by account 1 (eps = 1), left standing by account 2 (eps = -1); each with a reference pair of its own
            holds = lambda eps, p: mix((eps / ar(p, qt), ten(q, p)))
            others = lambda eps, p: mix((-eps / ar(p, q), ten(p, qt)))
            ways = sum((L1(ten(e[i], e[j])) * L2(mix(((-1) ** (i + j), ten(e[1 - i], e[1 - j])))) for i in (0, 1) for j in (0, 1)), CQ(0))
            both_hands = L1(holds(1, r)) * L2(others(-1, r_)) + L1(others(1, r)) * L2(holds(-1, r_))
            self.assertEqual(ways, -both_hands)
            self.assertNotEqual(both_hands, 0)
            self.assertEqual((L1(K), L2(K)), (0, 0))                                         # the step of the proof: the field q (x) q~ gives nothing
        for _ in range(TIMES):
            # one more quantum on each account: account 1 leaves a standing, read on the other sides; account 2 takes in b, read on the holdings
            l, lt, a, q, qt = pair(), pair(), pair(), pair(), pair()
            total, r = mix((1, ten(l, lt)), (1, ten(q, qt))), pair()
            n = mix((1, l), (z(), q))
            # n (x) n~ + a (x) a~ = l (x) l~ + q (x) q~
            nt, at = mix((1 / ar(a, n), left(total, a))), mix((1 / ar(n, a), left(total, n)))
            self.assertEqual(mix((1, ten(n, nt)), (1, ten(a, at))), total)
            V, F = mix((1 / ar(r, qt), ten(q, r))), mix((1 / ar(r, a), ten(r, at)))
            self.assertEqual(self.line_of_two(l, lt, n, nt, ten(q, qt), V, F), ar(l, q) * ar(q, l) / (ar(l, a) * ar(a, n)))
            other_hand = mix((-1 / ar(r, q), ten(r, qt)))                                    # q read on the other sides as well: the line is zero, so one of the two products of eq:twohands is left
            self.assertEqual(self.line_of_two(l, lt, n, nt, ten(q, qt), other_hand, F), 0)
            # account 2: the same with b taken in on the holdings and q left standing, read on the other sides
            b, bt = a, pair()
            total = mix((1, ten(l, lt)), (1, ten(b, bt)))
            n = mix((1, l), (z(), b))
            nt, qt = mix((1 / ar(q, n), left(total, q))), mix((1 / ar(n, q), left(total, n)))
            self.assertEqual(mix((1, ten(n, nt)), (1, ten(q, qt))), total)
            V, F = mix((1 / ar(r, q), ten(r, qt))), mix((1 / ar(r, bt), ten(b, r)))
            self.assertEqual(self.line_of_two(l, lt, n, nt, mix((-1, ten(q, qt))), V, F), ar(l, b) * ar(b, l) / (ar(l, q) * ar(q, n)))

    def test_once_per_unit(self):
        """prop:once: x^(k-1) [1/(x + i e)^k - 1/(x - i e)^k] picks out x = 0 with the same number -2 pi i for every k, while the count of quanta vanishes there for k > 1"""
        seen = lambda x: math.exp(-x * x) * (1 + x / 3 + x * x / 5)
        for k in (1, 2, 3):
            away = []
            for e in (1e-2, 1e-3, 1e-4):
                f = lambda x: seen(x) * x ** (k - 1) * 2 * (1 / complex(x, e) ** k).imag
                cuts = [-6.0, -0.5, -20 * e, 0.0, 20 * e, 0.5, 6.0]
                away.append(abs(sum(closed(f, lo, hi, 200) for lo, hi in zip(cuts, cuts[1:])) + 2 * pi * seen(0.0)))
            self.assertLess(away[2], 2e-3 * 2 * pi)
            self.assertTrue(away[1] < 0.15 * away[0] and away[2] < 0.15 * away[1], away)      # it goes to zero with e

    def test_the_constants(self):
        """thm:constants against lem:undoing and eq:between, for every choice of the open phase"""
        for _ in range(TIMES):
            ph, xi, kappa, ga, gb = unit(), -1, I, real(), real()
            chi = {(1, 1): CQ(1), (-1, -1): CQ(1), (1, -1): ph, (-1, 1): -ph.conjugate()}
            self.assertEqual(chi[1, -1] * chi[-1, 1], -1)
            for s, t in product((1, -1), repeat=2):
                self.assertEqual(chi[t, s], s * t * chi[s, t].conjugate())
                for m in (1, -1):
                    self.assertEqual(kappa * chi[s, t], I * chi[s, m] * chi[m, t] * (xi if s == t != m else 1))
            self.assertEqual(I * ga * gb, -kappa * (I * ga) * (I * gb))
        # no other numbers: three credits fix kappa; two credits with a debt between them, and lem:undoing (b), fix xi
        for _ in range(TIMES):
            kappa, xi, ph = R.choice((I, -I, CQ(1), CQ(-1), z())), R.choice((1, -1)), z()
            fits = kappa == I and kappa == I * ph * -ph.conjugate() * xi
            self.assertEqual(fits, kappa == I and xi == -1 and size2(ph) == 1)
            self.assertNotEqual(I, I * ph * -ph.conjugate())                                 # xi = 1 never fits
            ph = unit()
            self.assertEqual(I, I * ph * -ph.conjugate() * -1)
        for N, E, Q in product(range(2, 6), range(1, 9), range(5)):
            self.assertEqual(-2 * (2 * N + Q) + 4 - 4 * (E - N + 1), -2 * (2 * E + Q))         # prop:twopi

    def test_taking_back(self):
        """eq:takingback, eq:bookA, eq:bookB"""
        for _ in range(TIMES):
            l, lt, k, kt, K, a = pair(), pair(), pair(), pair(), matrix(), pair()
            Q = mix((1, ten(k, kt)), (-1, ten(l, lt)))
            bt = left(Q, a)                                                                   # a partner that brings just this total
            r = pair()
            b = mix((-1 / ar(a, r), r))
            a_, at = split(mix((1, Q), (1, ten(b, bt))))
            f = next(x / y for x, y in zip(a_, a) if y != 0)
            at = mix((f, at))
            self.assertEqual(mix((1, ten(a, at)), (-1, ten(b, bt))), Q)
            P1 = mix((1, ten(l, lt)), (-1, K))
            P2 = mix((1, P1), (1, Q))
            weigh = lambda m, mt, p, pt: ar(m, a) * ar(pt, bt) / det(Q) * ar(l, p) * ar(mt, kt) / det(K)
            x1, x2 = det(P1) / both(P1, l, kt), det(P2) / both(P2, l, kt)
            m, mt = split(mix((1, P1), (-x1, ten(l, kt))))
            P2s = mix((1, P2), (-x1, ten(l, kt)))
            p, pt = split(mix((1, P2s), (-det(P2s) / both(P2s, m, kt), ten(m, kt))))
            first = weigh(m, mt, p, pt) / (det(P1) * det(P2s))
            self.assertEqual(first, both(P1, a, kt) / (det(K) * det(Q)) * (-both(P2, l, bt) / (det(P1) * det(P2s)) + ar(kt, bt) / (ar(lt, kt) * det(P1))))
            p, pt = split(mix((1, P2), (-x2, ten(l, kt))))
            P1s = mix((1, P1), (-x2, ten(l, kt)))
            m, mt = split(mix((1, P1s), (-det(P1s) / both(P1s, l, pt), ten(l, pt))))
            second = weigh(m, mt, p, pt) / (det(P2) * det(P1s))
            self.assertEqual(second, -both(P2, l, bt) / (det(K) * det(Q)) * (both(P1, a, kt) / (det(P2) * det(P1s)) + ar(l, a) / (ar(l, k) * det(P2))))
            self.assertEqual(first + second, (-both(P1, a, kt) * both(P2, l, bt) / (det(P1) * det(P2)) + both(P1, a, kt) * ar(kt, bt) / (ar(lt, kt) * det(P1))
                                              - ar(l, a) * both(P2, l, bt) / (ar(l, k) * det(P2))) / (det(K) * det(Q)))

    def test_a_book_that_closes(self):
        """eq:closedbook"""
        for _ in range(TIMES):
            l1, l1t, n1, n1t, l2, n2t, m, mt = (pair() for _ in range(8))
            P = mix((1, ten(n1, n1t)), (-1, ten(l1, l1t)))
            M = ten(m, mt)
            total = CQ(0)
            for sign, (l, nt), (l_, nt_) in ((-1, (l1, n1t), (l2, n2t)), (1, (l2, n2t), (l1, n1t))):   # it meets account 1 first, or account 2 first
                M0 = mix((1, M), (sign, P))
                x = det(M0) / both(M0, m, mt)
                p, pt = split(mix((1, M0), (-x, M)))
                total += ar(m, l) * ar(pt, nt) / det(P) * ar(p, l_) * ar(mt, nt_) / det(P) / det(M0)
            less, more = mix((1, M), (-1, P)), mix((1, M), (1, P))
            self.assertEqual(total, (ar(m, l1) * ar(mt, n2t) * both(less, l2, n1t) / det(less) + ar(m, l2) * ar(mt, n1t) * both(more, l1, n2t) / det(more)) / det(P) ** 2)

    def test_turned_about_the_axis(self):
        """eq:turned beside a turn or a boost, eq:turnedtrade beside a trade"""
        for trade in (False, True):
            for ta, si in product((1, -1), repeat=2):
                l, n, l2, n2t = ((lambda u: tuple(complex(x) for x in u))(pair()) for _ in range(4))
                l1t, n1t = mix((ta, bar(l))), mix((-ta if trade else ta, bar(n)))
                P = mix((1, ten(n, n1t)), (-1, ten(l, l1t)))
                Q2 = abs(ar(l, n)) ** 2
                self.assertAlmostEqual(det(P) / Q2, 1 if trade else -1, places=9)
                x, y = complex(z()) / 7, complex(z()) / 5
                X, Y, mean = abs(x) ** 2, abs(y) ** 2, 0j
                for j in range(12):
                    m = mix((x, n), (y * cmath.exp(2j * pi * j / 12), l))
                    mt = mix((si, bar(m)))
                    less, more = mix((1, ten(m, mt)), (-1, P)), mix((1, ten(m, mt)), (1, P))
                    if trade:
                        self.assertAlmostEqual(det(less) / Q2, 1 + si * ta * (X + Y), delta=1e-9 * (1 + X + Y))
                        self.assertAlmostEqual(det(more) / Q2, 1 - si * ta * (X + Y), delta=1e-9 * (1 + X + Y))
                    else:
                        self.assertAlmostEqual(det(less) / Q2, si * ta * (X - Y) - 1, delta=1e-9 * (1 + X + Y))
                        self.assertAlmostEqual(det(more) / Q2, -(si * ta * (X - Y) + 1), delta=1e-9 * (1 + X + Y))
                    mean += (ar(m, l) * ar(mt, n2t) * both(less, l2, n1t) / det(less) + ar(m, l2) * ar(mt, n1t) * both(more, l, n2t) / det(more)) / det(P) ** 2 / 12
                alone = ar(l, l2) * ar(n1t, n2t) / det(P)
                want = (X * X + Y * Y - si * ta * (X - Y)) / (Q2 * (1 - (X + Y) ** 2)) if trade else (X * X + Y * Y + si * ta * (X + Y)) / (Q2 * ((X - Y) ** 2 - 1))
                self.assertLess(abs(mean / alone - want), 1e-8 * abs(want))

    @staticmethod
    def S(U):
        """eq:S"""
        return -pi ** 2 / 4 * ((U ** 3 / 3 + U) * math.log(abs((U + 1) / (U - 1))) - 2 / 3 * U * U + 4 / 3 * math.log(abs(U * U - 1)))

    def test_the_share_of_a_closed_book(self):
        """eq:S against the sum over energies, eq:Slarge, eq:growth"""
        f = lambda v: 2 * v - (v * v + 1) * math.log(abs((v + 1) / (v - 1)))
        for U in (0.3, 0.8, 1.6, 7.0):
            total = closed(f, 0, U) if U < 1 else closed(f, 0, 1) + closed(f, 1, U)
            self.assertAlmostEqual(pi ** 2 / 4 * total, self.S(U), delta=1e-7 * abs(self.S(U)) + 1e-9)
        for U in (50.0, 200.0):
            self.assertAlmostEqual(self.S(U), -pi ** 2 / 3 * math.log(U * U) - 5 * pi ** 2 / 9, delta=30 * math.log(U) / U ** 2)
        for Q in (2.0, 5.0):
            self.assertAlmostEqual(self.S(4000 / Q) - self.S(4000.0), pi ** 2 / 3 * math.log(Q * Q), delta=1e-4)

    def test_the_same_function_in_solids(self):
        """sec:related: the static transverse response of massless electrons, as printed in arXiv:1706.09201, eq. (33), is a logarithm and eq:S"""
        for _ in range(TIMES):
            q, kF, most = R.uniform(0.2, 3), R.uniform(0.2, 3), R.uniform(20, 50)
            printed = ((4 * kF ** 3 + 3 * kF * q * q) * math.log(abs(q - 2 * kF) / (q + 2 * kF)) - 2 * q ** 3 * math.log(abs(4 * kF ** 2 - q * q) / (4 * most ** 2))
                       + 4 * kF ** 2 * q) / (48 * pi ** 2 * q)
            self.assertAlmostEqual(printed, q * q / (24 * pi ** 2) * math.log(4 * most ** 2 / q ** 2) + q * q / (8 * pi ** 4) * self.S(2 * kF / q), delta=1e-10 * (1 + kF ** 3 / q))

    def test_any_smooth_reading(self):
        """thm:smooth: the logarithm is the same however the sum over entries is cut; the part of a trade that is imaginary"""
        def inner(c, V):
            """integral over v from 0 to V of v^3 / (v^2 c^2 - 1)"""
            a = V * V * c * c
            if a < 0.02:
                return -sum(a ** k * V ** 4 / (2 * k + 4) for k in range(9))
            return V * V / (2 * c * c) + math.log(abs(a - 1)) / (2 * c ** 4)

        def share(U, om):
            ends = [-1.0]
            for lo, hi in ((-1.0, 0.0), (0.0, 1.0)):                                          # where U |c| omega(c) = 1
                g, a, b = (lambda c: U * abs(c) * om(c) - 1), lo, hi
                for _ in range(200):
                    mid = (a + b) / 2
                    a, b = (mid, b) if (g(mid) > 0) == (g(a) > 0) else (a, mid)
                ends += [(a + b) / 2] if hi > 0 else [(a + b) / 2, 0.0]
            ends.append(1.0)
            return pi ** 2 / 4 * sum(closed(lambda c: (1 + c * c) * inner(c, U * om(c)), a, b, 240, 3.0) for a, b in zip(ends, ends[1:]))
        self.assertAlmostEqual(share(6.0, lambda c: 1.0), self.S(6.0), delta=1e-6)
        for om in (lambda c: 1.0, lambda c: 1 + 0.4 * c, lambda c: 1 + 0.3 * c * c - 0.2 * c):
            one, two, four = (share(U, om) for U in (40.0, 80.0, 160.0))
            logarithm = (4 * (two - one) - (four - two)) / (3 * math.log(2))
            self.assertAlmostEqual(logarithm, -2 * pi ** 2 / 3, delta=0.02)
        self.assertAlmostEqual(closed(lambda c: 1 + c * c, -1, 1), 8 / 3, delta=1e-7)
        self.assertAlmostEqual(pi * 0.5 * pi ** 2 / 2 * closed(lambda c: (1 + c * c) / 2, -1, 1), pi ** 3 / 3, delta=1e-6)

    def test_the_growth_from_the_total_chance(self):
        """eq:trade, eq:thirdpair, eq:insidepair, eq:jumps, eq:hfunction"""
        axes = [(s if i == 0 else 0, s if i == 1 else 0, s if i == 2 else 0) for i in range(3) for s in (1, -1)]
        for _ in range(TIMES):
            # k, k' orthogonal and of the same length, l and n as in the text
            t, al, be, ze = Fr(R.randint(1, 5)), CQ(Fr(3, 5)) * unit(), CQ(Fr(4, 5)) * unit(), unit()
            k, k2 = (CQ(t), CQ(0)), (CQ(0), CQ(t))
            l, n = mix((al, k), (be, k2)), mix((-ze * be.conjugate(), k), (ze * al.conjugate(), k2))
            P = mix((1, ten(l, bar(l))), (1, ten(n, bar(n))))
            self.assertEqual(P, mix((1, ten(k, bar(k))), (1, ten(k2, bar(k2)))))
            s = det(P)
            w12 = -ar(l, k2) * ar(bar(n), bar(k)) / s
            K = mix((1, ten(n, mix((-1, bar(n))))), (-1, ten(l, bar(l))))                      # account 1: from the credit l to the debt n
            self.assertEqual(w12, ar(l, k2) * ar(mix((-1, bar(n))), bar(k)) / det(K))
            self.assertEqual(w12, al * al * ze.conjugate())
            mean = CQ(0)
            for e in axes:                                                                     # exact for polynomials of degree 3 in the direction
                E = [[CQ(e[2]), CQ(e[0], -e[1])], [CQ(e[0], e[1]), CQ(-e[2])]]
                one = [[CQ(1), CQ(0)], [CQ(0), CQ(1)]]
                M, M2 = mix((t * t / 2, one), (t * t / 2, E)), mix((t * t / 2, one), (-t * t / 2, E))
                (m, mt), (m2, m2t) = split(M), split(M2)
                self.assertEqual(ar(l, m2) * ar(bar(n), mt) / s * ar(m, k2) * ar(m2t, bar(k)) / s, both(M2, l, bar(k)) * both(M, k2, bar(n)) / (s * s))
                mean += both(M2, l, bar(k)) * both(M, k2, bar(n)) / (s * s) / 6
            self.assertEqual(3 * mean, w12)                                                    # times (pi^2/2) 4 pi is (2 pi^3/3) w
            # an exchange inside the new pair
            th = R.uniform(0.3, 2.8)
            fk, fk2, fl, fn = (tuple(complex(x) for x in u) for u in (k, k2, l, n))
            turned, N = 0j, 16
            for turn in range(N):
                ph = cmath.exp(2j * pi * turn / N)
                m, m2 = mix((math.cos(th / 2), fk), (ph * math.sin(th / 2), fk2)), mix((-ph.conjugate() * math.sin(th / 2), fk), (math.cos(th / 2), fk2))
                self.assertAlmostEqual(-ar(m, fk2) * ar(bar(fk), bar(m2)) / -abs(ar(m, fk)) ** 2, (1 + math.cos(th)) / (1 - math.cos(th)), delta=1e-9 / (1 - math.cos(th)))
                before, after = mix((1, ten(fk, bar(fk))), (1, ten(fk2, bar(fk2)))), mix((1, ten(m, bar(m))), (1, ten(m2, bar(m2))))
                self.assertLess(max(abs(before[i][j] - after[i][j]) for i in (0, 1) for j in (0, 1)), 1e-9)
                turned += -ar(fl, m2) * ar(bar(fn), bar(m)) / complex(s) / N
            self.assertLess(abs(turned - math.cos(th / 2) ** 2 * complex(w12)), 1e-9)
        for mu in (0.5, 0.05, 0.001):
            b = (1 + mu) ** 2 * math.log((1 + mu) / mu) - 1.5 - mu
            total = sum(closed(lambda y: (1 - y) ** 2 / (y + mu), lo, hi) for lo, hi in ((0, mu), (mu, 10 * mu), (10 * mu, 1)) if hi <= 1) if mu < 0.1 else closed(lambda y: (1 - y) ** 2 / (y + mu), 0, 1)
            self.assertAlmostEqual(total, b, delta=1e-6)
            # over directions: (pi^2/2) 2 pi x integral over cos of the mean, y = (1 - cos)/2
            over = pi ** 2 / 2 * 2 * pi * 2 * closed(lambda y: (1 - y) * (1 - y) / (y + mu), 0, 1, 200)
            self.assertAlmostEqual(over, 2 * pi ** 3 * b, delta=1e-3 * abs(b))
        s, up = 2.7, 1e-12j
        f = lambda s: pi ** 2 / 3 * cmath.log(-s)
        self.assertLess(abs((f(s + up) - f(s + up).conjugate()) + 2 * pi ** 3 / 3 * 1j), 1e-9)


class Section6AndAppendixA(unittest.TestCase):
    def test_the_act_by_units(self):
        """eq:actm: what counts how often"""
        for _ in range(TIMES):
            l, q, n, p = pair(), pair(), pair(), z()
            for m in range(4):
                f = lambda l, q, n: ar(l, q) * ar(q, l) / ar(l, n) * (ar(l, q) * ar(q, n) / ar(l, n)) ** m
                self.assertEqual((f(mix((p, l)), q, n), f(l, mix((p, q)), n), f(l, q, mix((p, n)))), (p * f(l, q, n), p ** (2 * m + 2) * f(l, q, n), f(l, q, n) / p))
                self.assertEqual(f(l, q, n), -ar(l, q) ** (m + 2) * ar(q, n) ** m / ar(l, n) ** (m + 1))

    def test_a_heavy_quantum(self):
        """cor:noscale: 1/(K^2 - M^2) as a function of the cost"""
        for _ in range(TIMES):
            J, s, M2, bc = real(), real(), abs(real().re), z()
            dK, J0 = J * s / 2, 2 * M2 / s
            if J != J0:
                self.assertEqual(1 / bc * dK / (dK - M2), J / ((J - J0) * bc))

    def test_the_phase(self):
        """thm:phase: the three accounts, the two middles, eq:twohistories"""
        for _ in range(TIMES):
            x, p = z() / 40, 1 + z() / 60
            xc, half = x.conjugate(), CQ(Fr(1, 2))
            s, t = 2 - half * size2(x + 1), 2 - size2(x)
            S, S2 = ((CQ(1), CQ(0)), (s, CQ(0))), ((CQ(0), p), (CQ(0), t / p))
            T, T2 = ((half * (xc + 1), CQ(1)), (x + 1, CQ(2))), ((CQ(1), CQ(1)), (CQ(1), CQ(1)))
            U, U2 = ((CQ(0), CQ(1)), (CQ(0), CQ(1))), ((CQ(1), x), (CQ(1), xc))
            self.assertEqual(mix(*((1, ten(*e)) for e in (S, T, U))), mix(*((1, ten(*e)) for e in (S2, T2, U2))))
            for e in (S, S2, T, T2, U, U2):                                                    # all credits: other side = positive number x mirror, after a change of unit
                M = ten(*e)
                self.assertEqual((M, M[0][0].im, M[1][1].im), (dagger(M), 0, 0))
                self.assertGreater(M[0][0].re + M[1][1].re, 0)
            KT, KU = mix((1, ten(*T)), (-1, ten(*T2))), mix((1, ten(*U)), (-1, ten(*U2)))
            de, mu = half * size2(x + 1) - 1 - size2(x), (1 - half * size2(x + 1)) * (1 - size2(x)) - size2(x)
            self.assertEqual(det(KT), de)
            h = []
            for (first, last, K), (first2, last2, _) in (((T, T2, KT), (U, U2, KU)), ((U, U2, KU), (T, T2, KT))):
                P = mix((1, ten(*S)), (1, K))
                y = det(P) / both(P, S[0], S2[1])
                m, _ = split(mix((1, P), (-y, ten(S[0], S2[1]))))
                k = mix((1, S2[0]), (-y, S[0]))
                W = lambda a, b, a2, b2: ar(a, b) * ar(b, a) / (ar(a, a2) * ar(b, b2))
                h.append((det(P), W(S[0], first[0], m, last[0]) * W(m, first2[0], k, last2[0]) / det(P)))
            a, b = (1 - xc) / (1 - size2(x)), (s * xc + half * (xc + 1)) / mu
            self.assertEqual([d for d, _ in h], [1 - size2(x), mu])
            self.assertEqual([w for _, w in h], [t / (de * p) * (a - 1 / x), t / (de * p) * (b + 1 / x)])
            X = 8 * (1 + x * b) / (x * (a + b))                                                # with p chosen so that the two add to -8
            p8 = t / de * (a + b) / -8
            self.assertEqual((t / (de * p8) * (a - 1 / x), t / (de * p8) * (b + 1 / x)), (X - 8, -X))
        small = Fr(1, 10 ** 6)
        s, t, de = 2 - (1 + small) ** 2 / 2, 2 - small ** 2, (1 + small) ** 2 / 2 - 1 - small ** 2
        self.assertAlmostEqual(float(t / de * ((1 - small) / (1 - small ** 2) + (s * small + (1 + small) / 2) / ((1 - (1 + small) ** 2 / 2) * (1 - small ** 2) - small ** 2))), -8, delta=1e-4)


def q(*x):
    return tuple(CQ(Fr(a)) for a in x)


def mat(a, b, c, d):
    return [list(q(a, b)), list(q(c, d))]


class AppendixC(unittest.TestCase):
    """the worked records, with the entries and the numbers as they are printed"""

    def test_the_smallest_loop_by_hand(self):
        l1, l1t, k1, k1t, l2, l2t, k2, k2t = q(1, 0), q(2, 1), q(2, 1), q(1, 0), q(0, 1), q(1, 1), q(1, 1), q(0, 1)
        K = [mat(1, 1, 0, 2), mat(-1, -2, 1, -2)]
        self.assertEqual(mix((1, ten(l1, l1t)), (1, K[0]), (1, K[1])), ten(k1, k1t))
        self.assertEqual(mix((1, ten(l2, l2t)), (-1, K[0]), (-1, K[1])), ten(k2, k2t))
        P, Q = mix((1, ten(l1, l1t)), (1, K[0])), mix((1, ten(l2, l2t)), (-1, K[0]))
        self.assertEqual((P, det(P), both(P, l1, k1t)), (mat(3, 2, 0, 2), 6, 2))
        self.assertEqual((mix((1, P), (-3, ten(l1, k1t))), mix((1, k1), (-3, l1))), (ten(q(2, 2), q(0, 1)), q(-1, 1)))
        self.assertEqual((Q, det(Q), both(Q, l2, k2t)), (mat(-1, -1, 1, -1), 2, -1))
        self.assertEqual((mix((1, Q), (2, ten(l2, k2t))), mix((1, k2), (2, l2))), (ten(q(-1, 1), q(1, 1)), q(1, 3)))
        weight = CQ(1) / 6 / 2
        for (u, v), (n, m), areas, front, act in (((l1, l2), (q(2, 2), q(-1, 1)), (2, 1), -1, Fr(-1, 2)), ((q(2, 2), q(-1, 1)), (q(-1, 1), q(1, 3)), (4, -4), -16, 1)):
            self.assertEqual((ar(u, n), ar(v, m), ar(u, v) * ar(v, u), ar(u, v) * ar(v, u) / (ar(u, n) * ar(v, m))), (*areas, front, act))
            weight = weight * act
        self.assertEqual(weight, Fr(-1, 24))

        def book(l, lt, k, kt, K, order):
            """{exchange: (entry before, entry after)}, one over the determinant"""
            P = mix((1, ten(l, lt)), (1, K[order[0]]))
            x = det(P) / both(P, l, kt)
            m, _ = split(mix((1, P), (-x, ten(l, kt))))
            return {order[0]: (l, m), order[1]: (m, mix((1, k), (-x, l)))}, 1 / det(P)
        found = []
        for o1 in ((0, 1), (1, 0)):
            for o2 in ((0, 1), (1, 0)):
                (A, a), (B, b) = book(l1, l1t, k1, k1t, K, o1), book(l2, l2t, k2, k2t, [mix((-1, M)) for M in K], o2)
                w = a * b
                for e in (0, 1):
                    (u, n), (v, m) = A[e], B[e]
                    w = w * ar(u, v) * ar(v, u) / (ar(u, n) * ar(v, m))
                found.append(w)
        self.assertEqual(found, [Fr(-1, 24), 0, Fr(-1, 32), Fr(1, 6)])
        self.assertEqual(sum(found, CQ(0)), Fr(3, 32))

    def test_three_partners(self):
        """eq:curveexample and its residues"""
        l, lt, k, kt = q(0, -2), q(1, 0), q(-1, -2), q(0, 1)
        K = [mat(2, 2, 6, -2), mat(-3, -1, -4, 1), mat(1, -2, 0, -1)]
        self.assertEqual(mix((1, ten(l, lt)), *((1, M) for M in K)), ten(k, kt))
        for M, first, last in zip(K, ((q(-1, 0), q(4, -4)), (q(0, 1), q(Fr(-11, 2), Fr(1, 2))), (q(1, 2), q(Fr(1, 2), Fr(-5, 4)))),
                                  ((q(-2, -2), q(3, -1)), (q(-2, 1), q(Fr(-3, 2), Fr(-1, 2))), (q(-1, 2), q(Fr(1, 2), Fr(-3, 4))))):
            self.assertEqual(mix((1, ten(*first)), (-1, M)), ten(*last))                     # the partner gives what account 1 receives
        P1 = mix((1, ten(l, lt)), (1, K[0]))
        P2 = mix((1, P1), (1, K[1]))
        mu, nu = q(Fr(1, 2), 0), q(-1, 0)
        self.assertEqual((ar(l, mu), ar(kt, nu)), (1, 1))
        first, last = (q(-1, 0), q(0, 1), q(1, 2)), (q(3, -1), q(Fr(-3, 2), Fr(-1, 2)), q(Fr(1, 2), Fr(-3, 4)))
        V = [lambda h, w, p=p, pt=pt, M=M: ar(h, p) * ar(w, pt) / det(M) for p, pt, M in zip(first, last, K)]      # eq:W, strengths one
        for t in (Fr(-54, 7), Fr(3), Fr(-9, 2), Fr(-31, 5), Fr(40)):
            c = -(t + 10) / (4 * (t + 6))
            m1 = mix((1, mu), (CQ(c), l))
            slope = both(K[1], m1, kt)
            m2t = mix((1, nu), (-both(K[1], m1, nu) / slope, kt))
            m1t, m2 = left(P1, l), right(P2, kt)
            x, y, w = -both(P1, m1, kt), -both(P2, l, m2t), both(P1, m1, m2t)
            self.assertEqual((x, y, w), ((t + 2) / (t + 6), -2 * (t + 22) / (t - 6), -16 * (t + 8) / ((t - 6) * (t + 6))))     # units of the proof: <l,m1> = <k~,m2~> = 1
            weight = V[0](l, m1t) * V[1](m1, m2t) * V[2](m2, kt) / (x * y * w * slope) / (t + 6) ** 2                         # dc/dt = 1/(t+6)^2
            self.assertEqual(weight, (t + 6) ** 2 / (32 * (t + 2) * (t + 8) * (t + 22)))
            one = m1[0]                                                                      # units of the figure: m1 = (1, ...), <m1,m2> = 1
            m1, m1t = mix((1 / one, m1)), mix((one, m1t))
            two = ar(m1, m2)
            m2, m2t = mix((1 / two, m2)), mix((two, m2t))
            x, y = x / two, y * one
            self.assertEqual((m1, ar(m1, m2)), (q(1, (t + 10) / (t + 6)), 1))
            self.assertEqual((x, y), (-(t + 2) / (t + 10), -(t + 22) / (t - 6)))
            self.assertEqual(P1, mix((1, ten(m1, m1t)), (x, ten(l, m2t)), (w, ten(l, kt))))
            self.assertEqual(P2, mix((1, ten(m2, m2t)), (y, ten(m1, kt)), (w, ten(l, kt))))
        res = {-2: Fr(16, 32 * 6 * 20), -22: Fr(256, 32 * -20 * -14), -8: Fr(4, 32 * -6 * 14), "infinity": Fr(-1, 32)}
        self.assertEqual((list(res.values()), sum(res.values())), ([Fr(1, 240), Fr(1, 35), Fr(-1, 672), Fr(-1, 32)], 0))
        self.assertEqual(-(res[-2] + res[-22]), res[-8] + res["infinity"])
        self.assertEqual(res[-8] + res["infinity"], Fr(-11, 336))


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
