"""The formulas and theorems of the paper on random numbers, and every calculated number of fixtures.json a second time.

    python3 tests/test_formulas.py

Nothing here uses yinyang_engine.py. The formulas are written as the paper prints them, and what they say is worked out by a second
route: matrices, momenta, curvature, square roots followed along a path, sums. Algebra is done in complex fractions, with nothing
rounded. Every test names the labels it checks, and one test asks that no formula and no theorem of the paper is left out.
"""
import cmath
import json
import math
import os
import random
import re
import sys
import unittest
from fractions import Fraction as Fr

from mpmath import mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import check_paper as cp  # noqa: E402
from exact_algebra import Q  # noqa: E402

D = random.Random(20261222)
TIMES, pi = 25, math.pi


# --------------------------------------------------------------------------------------------- numbers and small tools

def J(z):
    """eq:def"""
    return (z + 1 / z) / 2 - 1


def W(z):
    """eq:def"""
    return (z - 1 / z) / 2


def fraction(low=-9, high=9, parts=5):
    while True:
        x = Fr(D.randint(low, high), D.randint(1, parts))
        if x != 0:
            return x


def ratio():
    """a complex fraction, not 0"""
    return Q(fraction(), fraction())


def phase():
    """a complex fraction of size 1"""
    x = ratio()
    return x * x / x.size2()


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1, abs(b))


def slopes(f, z, r=0.1):
    """f', f'' and f''' at z, from the values of f on a circle round z (Cauchy's integral)"""
    ring = [cmath.exp(2j * pi * k / 32) for k in range(32)]
    values = [f(z + r * w) for w in ring]
    return [math.factorial(m) / r ** m * sum(v / w ** m for v, w in zip(values, ring)) / 32 for m in (1, 2, 3)]


def schwarzian(f, z, r=0.1):
    """eq:schdef"""
    a, b, c = slopes(f, z, r)
    return c / a - 1.5 * (b / a) ** 2


def total(f, a, b, n=400):
    """the integral of f from a to b by Simpson's rule"""
    h = (b - a) / n
    return h / 3 * sum((1 if k in (0, n) else 4 if k % 2 else 2) * f(a + k * h) for k in range(n + 1))


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def diag(a, b):
    return [[a, 0], [0, b]]


def table():
    while True:
        A = [[ratio(), ratio()], [ratio(), ratio()]]
        if det(A) != 0:
            return A


def cost_of(A):
    """J(A) = 2 b c / det A, lem:table"""
    return 2 * A[0][1] * A[1][0] / det(A)


# --- momenta: (energy, x, y, z) in units with c = 1

def dot(p, q):
    return p[0] * q[0] - sum(a * b for a, b in zip(p[1:], q[1:]))


def direction():
    """a random direction in fractions"""
    a, b = fraction(), fraction()
    n = 1 + a * a + b * b
    return (2 * a / n, 2 * b / n, (1 - a * a - b * b) / n)


def boosted(p, k):
    """seen by an observer who moves along x and for whom light from ahead is raised by the factor k"""
    c, s = (k + 1 / Fr(k)) / 2, (k - 1 / Fr(k)) / 2
    return (c * p[0] - s * p[1], c * p[1] - s * p[0], p[2], p[3])


def collision(E=1, e=None, n=None, k=1, names=(0, 1, 2, 3)):
    """Four massless momenta, all counted as incoming, which add up to zero: 1 and 2 meet along e, 3 and 4 leave along n. Then the names are
    exchanged. Returns the momenta and the cosine of the angle between e and n."""
    e, n = e or direction(), n or direction()
    p = [(E, *(E * x for x in e)), (E, *(-E * x for x in e)), (-E, *(-E * x for x in n)), (-E, *(E * x for x in n))]
    return [boosted(p[i], k) for i in names], sum(a * b for a, b in zip(e, n))


def invariants(p):
    """eq:stu"""
    square = lambda i, j: dot(*[tuple(a + b for a, b in zip(p[i], p[j]))] * 2)
    return square(0, 1), square(0, 2), square(0, 3)


CHANNELS = {"s": (0, 1, 2, 3), "u": (0, 3, 2, 1), "t": (0, 3, 1, 2)}          # which invariant is the energy


# --- motions in the plane, as they act on (time, x, y)

def push(angle, r):
    """the boost of rapidity r in the direction `angle`"""
    c, s, x, y = math.cosh(r), math.sinh(r), math.cos(angle), math.sin(angle)
    return [[c, s * x, s * y], [s * x, 1 + (c - 1) * x * x, (c - 1) * x * y], [s * y, (c - 1) * x * y, 1 + (c - 1) * y * y]]


def after_two(a, b, angle):
    """a boost by a along x, then one by b at `angle` to it: (energy per mass, the turn that is left when a pure boost is taken off)"""
    L = mul(push(angle, b), push(0, a))
    g, x, y = (row[0] for row in L)
    size = math.hypot(x, y)
    back = push(math.atan2(y, x), -math.asinh(size))
    R = mul(back, L)
    return g, math.atan2(R[2][1], R[1][1]), R


class Section2(unittest.TestCase):
    def test_the_pair(self):
        """eq:def, eq:hyp, eq:zeta, eq:factors, def:pair, prop:hyperbola"""
        for _ in range(TIMES):
            z = ratio()
            self.assertEqual((1 + J(z)) ** 2 - W(z) ** 2, 1)
            self.assertEqual((J(z), J(z) + 2, W(z)), ((z - 1) ** 2 / (2 * z), (z + 1) ** 2 / (2 * z), (z - 1) * (z + 1) / (2 * z)))
            self.assertEqual(W(z) ** 2, J(z) * (J(z) + 2))
            self.assertEqual((1 + J(z) + W(z), 1 + J(z) - W(z)), (z, 1 / z))
            self.assertEqual((J(1 / z), W(1 / z), J(-z), W(-z)), (J(z), -W(z), -2 - J(z), -W(z)))
            m = ratio()                                                      # any point of the curve comes from one ratio
            j, w = (1 + m * m) / (1 - m * m) - 1, 2 * m / (1 - m * m)
            self.assertEqual((1 + j) ** 2 - w ** 2, 1)
            self.assertEqual((J(1 + j + w), W(1 + j + w)), (j, w))
            x = complex(z)
            zeta = cmath.log(x)
            self.assertTrue(near(1 + J(x), cmath.cosh(zeta)) and near(W(x), cmath.sinh(zeta)))
            self.assertTrue(near(zeta.real, math.log(abs(x))))
            self.assertTrue(near(slopes(J, x, abs(x) / 5)[0] / W(x), 1 / x))          # dJ/W = dz/z

    def test_what_both_sides_share(self):
        """eq:split, prop:shared"""
        for _ in range(TIMES):
            top, bottom = [ratio() for _ in range(4)], [ratio() for _ in range(3)]
            F = lambda z: sum((c * z ** k for k, c in enumerate(top)), Q(0)) / sum((c * z ** k for k, c in enumerate(bottom)), Q(0))
            A = lambda z: (F(z) + F(1 / z)) / 2
            B = lambda z: (F(z) - F(1 / z)) / 2 / W(z)
            z = ratio()
            self.assertEqual(F(z), A(z) + W(z) * B(z))
            self.assertEqual((A(z), B(z)), (A(1 / z), B(1 / z)))              # functions of J: z and 1/z are the only two places with this J
            s = [Q(2), 2 * (1 + J(z))]                                       # z^n + z^-n is a polynomial in J
            for n in range(1, 6):
                s.append((z + 1 / z) * s[n] - s[n - 1])
            self.assertEqual(s, [z ** n + z ** -n for n in range(7)])

    def test_sizes_and_price(self):
        """eq:sizes, eq:price, prop:size"""
        for _ in range(TIMES):
            u, th = D.uniform(-2, 2), D.uniform(-4, 4)
            z = cmath.exp(complex(u, th))
            a, b = abs(J(z)), abs(J(z) + 2)
            self.assertTrue(near(a, math.cosh(u) - math.cos(th)) and near(b, math.cosh(u) + math.cos(th)) and near(abs(W(z)) ** 2, a * b))
            self.assertTrue(near(J(abs(z)), math.cosh(u) - 1) and near(J(abs(z)), (a + b) / 2 - 1))
            self.assertTrue(near(b - a, 2 * math.cos(th)))                    # equal phase: a hyperbola with the foci 0 and -2


class Section3(unittest.TestCase):
    def test_three_lines(self):
        """eq:parts, thm:lines"""
        for _ in range(TIMES):
            u, th = D.uniform(-2, 2), D.uniform(-4, 4)
            z = cmath.exp(complex(u, th))
            self.assertTrue(near(J(z), complex(math.cosh(u) * math.cos(th) - 1, math.sinh(u) * math.sin(th))))
            self.assertTrue(near(W(z), complex(math.sinh(u) * math.cos(th), math.cosh(u) * math.sin(th))))
        for a in range(-8, 9):                                               # exactly: J is real when |z| = 1 or z is real, and nowhere else
            for b in range(-8, 9):
                z = Q(Fr(a, 5), Fr(b, 5))
                if z != 0:
                    self.assertEqual(J(z).im == 0, z.size2() == 1 or z.im == 0)
        kind = lambda j: "boost" if j > 0 else "trade" if j < -2 else "turn"
        for _ in range(TIMES):
            for z, k in ((phase(), "turn"), (Q(abs(fraction())), "boost"), (Q(-abs(fraction())), "trade")):
                j, w = J(z), W(z)
                if j not in (0, -2):
                    self.assertEqual((j.im, kind(j.re), kind(J(1 / z).re)), (0, k, k))
                    self.assertEqual(kind(J(-z).re), {"turn": "turn", "boost": "trade", "trade": "boost"}[k])
                    self.assertEqual((w.re == 0, w.im == 0), (k == "turn", k != "turn"))
            r = D.uniform(0.1, 3)                                            # the formulas of the table of kinds
            self.assertTrue(near(J(math.exp(r)), math.cosh(r) - 1) and near(J(-math.exp(r)), -math.cosh(r) - 1) and near(W(-math.exp(r)), -math.sinh(r)))
            self.assertTrue(near(J(abs(-math.exp(r))), -J(-math.exp(r)) - 2))          # the price of a trade is -J - 2

    def test_three_channels(self):
        """eq:stu, eq:Jt, eq:gudermann, prop:channels"""
        for _ in range(TIMES):
            E, k, e, n = abs(fraction()), abs(fraction()), direction(), direction()
            if abs(sum(a * b for a, b in zip(e, n))) == 1:
                continue
            for energy, names in CHANNELS.items():
                p, c = collision(E, e, n, k, names)
                self.assertEqual([dot(q, q) for q in p] + [sum(x) for x in zip(*p)], [0] * 8)
                s, t, u = invariants(p)
                self.assertEqual(s + t + u, 0)
                j, ju = 2 * t / s, 2 * u / s
                self.assertEqual((ju, j * (j + 2), -j * ju), (-j - 2, -4 * t * u / s ** 2, -4 * t * u / s ** 2))
                self.assertEqual([x > 0 for x in (s, t, u)], [energy == x for x in "stu"])
                self.assertEqual({"s": -2 < j < 0, "u": j > 0, "t": j < -2}[energy], True)
                if energy == "s":
                    self.assertEqual((j, j * (j + 2)), (c - 1, c * c - 1))          # cos(theta) - 1, and W = i sin(theta)
                if energy == "u":
                    self.assertEqual(j, 2 * (1 - c) / (1 + c))                # 2 tan^2(theta/2)
                    self.assertTrue(near(math.sinh(math.acosh(1 + j) / 2), math.tan(math.acos(c) / 2)))
                s2, t2, u2 = invariants([p[i] for i in (0, 1, 3, 2)])          # 3 and 4 exchanged: z becomes -z
                self.assertEqual((s2, t2, u2, 2 * t2 / s2), (s, u, t, -2 - j))


def follow(points, w, parts=60):
    """Walks along the polygon of costs, takes at every step the root of J (J + 2) that is nearer to the last one, and adds up dJ/W.
    Returns the root at the end and the sum."""
    nodes = ((-math.sqrt(0.6), 5 / 18), (0.0, 8 / 18), (math.sqrt(0.6), 5 / 18))
    s = 0j

    def root(j, last):
        r = cmath.sqrt(j * (j + 2))
        return -r if abs(r + last) < abs(r - last) else r
    for a, b in zip(points, points[1:]):
        for k in range(parts):
            h = (b - a) / parts
            for x, weight in nodes:
                w = root(a + h * (k + (1 + x) / 2), w)
                s += weight * h / w
            w = root(a + h * (k + 1), w)
    return w, s


def ring(centre, radius, start, turns, n=60):
    """a circle as a polygon that starts at the angle `start`"""
    return [centre + radius * cmath.exp(1j * (start + 2 * pi * turns * k / n)) for k in range(n + 1)]


def times_round(points, centre):
    return round(sum(cmath.phase((b - centre) / (a - centre)) for a, b in zip(points, points[1:])) / (2 * pi))


class Section4(unittest.TestCase):
    def test_loops(self):
        """eq:loop, thm:loops, and the rule for a chain of laps after it"""
        for word in ["0", "2", "02", "20", "00", "o", "0o", "2o", "02O", "0202", "02oO"] + ["".join(D.choice("0o2O") for _ in range(D.randint(1, 5))) for _ in range(12)]:
            # 0 and o go round J = 0, 2 and O round J = -2; 0 and 2 anticlockwise, the letters clockwise
            zeta = complex(D.uniform(0.3, 1.2), D.uniform(0.4, 2.6))          # in the half strip over the upper half plane
            for start in (zeta, -zeta, zeta.conjugate(), -zeta.conjugate()):  # and from the other side, |z| < 1, and from the lower half plane
                here = cmath.cosh(start) - 1
                above = 1 if start in (zeta, -zeta) else -1
                self.assertGreater(here.imag * above, 0)
                path, end = [here], start
                for c in word:
                    path += ring(0 if c in "0o" else -2, 0.4, above * pi / 2, 1 if c in "02" else -1) + [here]
                turn = 2j * pi if above * start.real > 0 else -2j * pi
                for c in reversed(word):                                     # the end of the lift: each lap is one of two reflections, the first lap outermost
                    end = -end if c in "0o" else turn - end
                w, s = follow(path, W(cmath.exp(start)))
                n0, n2 = times_round(path, 0), times_round(path, -2)
                self.assertEqual((n0, n2), (word.count("0") - word.count("o"), word.count("2") - word.count("O")))
                even = (n0 + n2) % 2 == 0
                self.assertTrue(near(w, W(cmath.exp(start)) * (1 if even else -1), 1e-6), word)
                k = (s if even else s + 2 * start) / (2j * pi)
                self.assertTrue(near(k, round(k.real), 1e-6), (word, k))      # a whole number of laps
                self.assertEqual(round(k.real) % 2, n2 % 2, word)             # odd exactly when the number of times round -2 is
                self.assertTrue(near(s, end - start, 1e-6), (word, start))
                if word in ("02", "20", "02oO") and above == 1:               # the same winding numbers, and the order decides
                    expected = {"02": (1, 1, -1), "20": (1, 1, 1), "02oO": (0, 0, -2)}[word]
                    self.assertEqual((n0, n2, round(k.real)), expected if start == zeta else (*expected[:2], -expected[2]), word)

    def test_an_ellipse(self):
        """thm:loops, part (c)"""
        for _ in range(5):
            u = D.uniform(0.2, 1.5)
            path = [J(cmath.exp(complex(u, 2 * pi * k / 240))) for k in range(241)]
            self.assertTrue(all(near(abs(j) + abs(j + 2), 2 * math.cosh(u)) for j in path))          # the foci are 0 and -2
            w, s = follow(path, W(math.exp(u)), 4)
            self.assertEqual((times_round(path, 0), times_round(path, -2)), (1, 1))
            self.assertTrue(near(w, W(math.exp(u)), 1e-6) and near(s, 2j * pi, 1e-6))


def half_angles(w):
    """E(zeta) of eq:E with w = exp(zeta/2)"""
    c, s = (w + 1 / w) / 2, (w - 1 / w) / 2
    return [[c, s], [s, c]]


class Section5(unittest.TestCase):
    def test_the_cost_of_a_table(self):
        """eq:table, eq:E, lem:table"""
        for _ in range(TIMES):
            A = table()
            (a, b), (c, d) = A
            self.assertEqual(cost_of(mul(mul(diag(ratio(), ratio()), A), diag(ratio(), ratio()))), cost_of(A))
            self.assertEqual(1 + cost_of(A), (a * d + b * c) / (a * d - b * c))
            inverse = [[d / det(A), -b / det(A)], [-c / det(A), a / det(A)]]
            P = mul(mul(diag(1, -1), A), mul(diag(1, -1), inverse))
            self.assertEqual(1 + cost_of(A), (P[0][0] + P[1][1]) / 2)
            a, b, c, d = (complex(x) for x in (a, b, c, d))                   # A = D' E(zeta) D
            zeta = cmath.acosh(1 + complex(cost_of(A)))
            C, S = cmath.cosh(zeta / 2), cmath.sinh(zeta / 2)
            E = mul(mul(diag(C / a, S / c), [[a, b], [c, d]]), diag(1, S * a / (C * b)))
            self.assertTrue(all(near(E[i][j], [[C, S], [S, C]][i][j], 1e-7) for i in (0, 1) for j in (0, 1)))
            w = ratio()                                                      # x1 + x2 grows by exp(zeta/2), x1 - x2 shrinks by it
            E = half_angles(w)
            self.assertEqual((cost_of(E), E[0][0] + E[0][1], E[0][0] - E[0][1]), (J(w * w), w, 1 / w))
            f, g, h = phase(), phase(), phase()                              # a beam splitter and an amplifier
            x = fraction()
            c, s = (1 - x * x) / (1 + x * x), 2 * x / (1 + x * x)
            U = [[c * f, s * g], [-s * h / g, c * h / f]]
            self.assertEqual((mul(U, [[U[j][i].conj() for j in (0, 1)] for i in (0, 1)]), cost_of(U)), ([[1, 0], [0, 1]], -2 * s * s))
            c, s = (x + 1 / x) / 2, (x - 1 / x) / 2
            V = [[c * f, s * g], [s / g, c / f]]
            y = [ratio(), ratio()]
            v = [V[i][0] * y[0] + V[i][1] * y[1] for i in (0, 1)]
            self.assertEqual((v[0].size2() - v[1].size2(), cost_of(V)), (y[0].size2() - y[1].size2(), 2 * s * s))

    def test_two_in_a_row(self):
        """eq:general, eq:compose, thm:two, after eq:compose"""
        for _ in range(TIMES):
            A1, A2 = table(), table()
            (a1, b1), (c1, d1) = A1
            (a2, b2), (c2, d2) = A2
            P = mul(A2, A1)
            self.assertEqual(P[0][0] * P[1][1], a1 * b1 * a2 * c2 + a1 * d1 * a2 * d2 + b1 * c1 * b2 * c2 + c1 * d1 * b2 * d2)
            self.assertEqual(P[0][1] * P[1][0], a1 * b1 * a2 * c2 + b1 * c1 * a2 * d2 + a1 * d1 * b2 * c2 + c1 * d1 * b2 * d2)
            self.assertEqual(1 + cost_of(mul(A2, A1)), (1 + cost_of(A1)) * (1 + cost_of(A2)) + 2 * (a1 * b1 * a2 * c2 + c1 * d1 * b2 * d2) / (det(A1) * det(A2)))
            w1, w2, half, m, x, y = ratio(), ratio(), phase(), ratio(), ratio(), ratio()          # half = exp(i phi/2)
            D1, D2 = diag(x, y), diag(m * half / x, m / half / y)             # D2 D1' = m diag(exp(i phi/2), exp(-i phi/2))
            A1, A2 = mul(mul(D1, half_angles(w1)), diag(ratio(), ratio())), mul(mul(diag(ratio(), ratio()), half_angles(w2)), D2)
            z1, z2, cosine = w1 * w1, w2 * w2, (half ** 2 + half ** -2) / 2
            J12 = cost_of(mul(A2, A1))
            self.assertEqual(1 + J12, (1 + J(z1)) * (1 + J(z2)) + W(z1) * W(z2) * cosine)
            self.assertNotEqual(1 + J12, (1 + J(z1)) * (1 + J(z2)) - W(z1) * W(z2) * cosine)          # the other sign is wrong

    def test_two_beam_splitters(self):
        """eq:machzehnder"""
        for _ in range(TIMES):
            a, b, phi = D.uniform(0, pi), D.uniform(0, pi), D.uniform(0, 2 * pi)
            splitter = lambda x: [[math.cos(x / 2), 1j * math.sin(x / 2)], [1j * math.sin(x / 2), math.cos(x / 2)]]
            P1, P2 = abs(splitter(a)[0][1]) ** 2, abs(splitter(b)[0][1]) ** 2
            both = mul(mul(splitter(b), diag(cmath.exp(0.5j * phi), cmath.exp(-0.5j * phi))), splitter(a))
            self.assertTrue(near(1 - 2 * abs(both[0][1]) ** 2, (1 - 2 * P1) * (1 - 2 * P2) - 4 * math.sqrt(P1 * (1 - P1) * P2 * (1 - P2)) * math.cos(phi)))

    def test_two_ways_to_lose_the_skew(self):
        """eq:dalembert, cor:lose"""
        for _ in range(TIMES):
            x, y = ratio(), ratio()
            self.assertEqual(J(x * y) + J(x / y), 2 * J(x) * J(y) + 2 * J(x) + 2 * J(y))
            w1, w2, half = ratio(), ratio(), phase()
            J12 = lambda h: cost_of(mul(mul(half_angles(w2), diag(h, 1 / h)), half_angles(w1)))
            j1, j2 = J(w1 * w1), J(w2 * w2)
            self.assertEqual(J12(half) + J12(half * Q(0, 1)), 2 * j1 * j2 + 2 * j1 + 2 * j2)          # half a turn: exp(i pi/2) = i
            octagon = [half, half * Q(0, 1), half * Q(-1), half * Q(0, -1)]
            self.assertEqual(sum((1 + J12(h) for h in octagon), Q(0)) / 4, (1 + j1) * (1 + j2))

    def test_two_boosts_leave_a_turn(self):
        """eq:boosts, eq:split2, eq:turn, eq:coeff, thm:turn, after eq:coeff"""
        def spinor(angle, r):
            """exp of the matrix r n sigma/2, term by term"""
            X = [[0, r / 2 * cmath.exp(-1j * angle)], [r / 2 * cmath.exp(1j * angle), 0]]
            out, term = [[1, 0], [0, 1]], [[1, 0], [0, 1]]
            for n in range(1, 40):
                term = [[v / n for v in row] for row in mul(term, X)]
                out = [[p + q for p, q in zip(*rows)] for rows in zip(out, term)]
            return out
        same = lambda A, B: all(near(p, q, 1e-9) for r1, r2 in zip(A, B) for p, q in zip(r1, r2))
        for _ in range(TIMES):
            a, b, phi, first = D.uniform(0.1, 2.5), D.uniform(0.1, 2.5), D.uniform(-pi, pi), D.uniform(-pi, pi)
            Ca, Sa, Cb, Sb = math.cosh(a / 2), math.sinh(a / 2), math.cosh(b / 2), math.sinh(b / 2)
            self.assertTrue(same(spinor(first, a), [[Ca, Sa * cmath.exp(-1j * first)], [Sa * cmath.exp(1j * first), Ca]]))
            j1, w1, j2, w2 = J(math.exp(a)), W(math.exp(a)), J(math.exp(b)), W(math.exp(b))
            J12 = (1 + j1) * (1 + j2) + w1 * w2 * math.cos(phi) - 1
            gamma, turn, R = after_two(a, b, phi)                            # by the motions of (time, x, y), which know nothing of spinors
            self.assertTrue(near(gamma, 1 + J12))
            self.assertTrue(same(R, [[1, 0, 0], [0, math.cos(turn), -math.sin(turn)], [0, math.sin(turn), math.cos(turn)]]))
            self.assertTrue(near((2 + J12) * math.sin(turn), math.sin(phi) * (w1 * w2 + j1 * j2 * math.cos(phi)), 1e-8))
            self.assertTrue(near(math.tan(turn / 2), math.sin(phi) / (Ca / Sa * Cb / Sb + math.cos(phi)), 1e-8))
            c = math.acosh(1 + J12)
            self.assertTrue(near(math.cosh(c / 2) * math.cos(turn / 2), Ca * Cb + Sa * Sb * math.cos(phi)) and near(math.cosh(c / 2) * math.sin(turn / 2), Sa * Sb * math.sin(phi)))
            four = 2 * math.cosh(c / 2) ** 2 * math.sin(turn)                  # four times the product of the last two
            self.assertTrue(near(four, 4 * Sa * Sb * math.sin(phi) * (Ca * Cb + Sa * Sb * math.cos(phi))) and near(four, math.sin(phi) * (math.sinh(a) * math.sinh(b) + 4 * Sa ** 2 * Sb ** 2 * math.cos(phi))))
            M, x = mul(spinor(first + phi, b), spinor(first, a)), cmath.exp(-0.5j * turn)          # and by spinors: M = B_m(c) R(omega)
            B = mul(M, diag(1 / x, x))
            m = cmath.phase(B[1][0])
            self.assertTrue(same(B, spinor(m, c)))

    def test_a_right_angle(self):
        """eq:rightangle, eq:wigner, cor:walk, app:area, after app:area, 1, after app:area, 2"""
        times = lambda p, q: p[0] * q[0] - p[1] * q[1] - p[2] * q[2]

        def corner(p, q, r):
            """the angle at p between the ways to q and to r; velocities are the points (cosh, sinh n) with p.p = 1"""
            to = [[x - times(p, s) * y for x, y in zip(s, p)] for s in (q, r)]
            return math.acos(-times(*to) / math.sqrt(times(to[0], to[0]) * times(to[1], to[1])))
        for _ in range(TIMES):
            a, b = D.uniform(0.1, 2.5), D.uniform(0.1, 2.5)
            gamma, turn, R = after_two(a, b, pi / 2)
            j1, w1, j2, w2 = J(math.exp(a)), W(math.exp(a)), J(math.exp(b)), W(math.exp(b))
            self.assertTrue(near(gamma - 1, j1 * j2 + j1 + j2) and near(math.sin(turn), w1 * w2 / (2 + gamma - 1)) and near(math.tan(turn), w1 * w2 / (2 + j1 + j2), 1e-7))
            self.assertTrue(near(turn, 2 * math.atan(math.tanh(a / 2) * math.tanh(b / 2))))
            self.assertTrue(all(near(R[i][0], (1, 0, 0)[i], 1e-8) for i in range(3)))          # the body is at rest again
            _, equal, _ = after_two(a, a, pi / 2)
            self.assertTrue(near(equal, 2 * math.atan(math.tanh(a / 2) ** 2)) and equal < pi / 2)
            t1, t2 = math.tanh(a) / math.sinh(b), math.tanh(b) / math.sinh(a)
            self.assertTrue(near(pi / 2 - math.atan(t1) - math.atan(t2), turn) and near(t1 * t2, 1 / (math.cosh(a) * math.cosh(b))))
            rest, one, two = (1, 0, 0), (math.cosh(a), math.sinh(a), 0), (math.cosh(b), 0, math.sinh(b))
            self.assertTrue(near(corner(rest, one, two), pi / 2) and near(math.tan(corner(two, rest, one)), t1, 1e-7) and near(math.tan(corner(one, rest, two)), t2, 1e-7))
            L = mul(push(0, a), push(pi / 2, b))                             # the walk: the second push is made in the rest frame of the body, so it stands on the right
            one, two = tuple(row[0] for row in push(0, a)), tuple(row[0] for row in L)
            self.assertTrue(near(times(rest, one), math.cosh(a)) and near(times(one, two), math.cosh(b)) and near(times(rest, two), gamma) and near(corner(one, rest, two), pi / 2, 1e-7))
            self.assertTrue(near(pi / 2 - corner(rest, one, two) - corner(two, rest, one), turn, 1e-7))          # the area of the triangle that it goes round
            home = mul(push(math.atan2(two[2], two[1]), -math.acosh(two[0])), L)
            self.assertTrue(one[1] > 0 and two[2] > 0)                       # round anticlockwise, and the body is turned clockwise
            self.assertTrue(all(near(p, q, 1e-8) for r1, r2 in zip(home, [[1, 0, 0], [0, math.cos(turn), math.sin(turn)], [0, -math.sin(turn), math.cos(turn)]]) for p, q in zip(r1, r2)))
            ca, sa, cb, sb = math.cosh(a), math.sinh(a), math.cosh(b), math.sinh(b)
            for tangent in ((1 - t1 * t2) / (t1 + t2), (ca * cb - 1) * sa * sb / (sa ** 2 * cb + sb ** 2 * ca), sa * sb / (ca + cb)):
                self.assertTrue(near(tangent, math.tan(turn), 1e-7))
            edge = lambda f: 1 / math.sqrt(1 - 1 / (math.cos(f) / math.tanh(a) + math.sin(f) / math.tanh(b)) ** 2) - 1
            self.assertTrue(near(total(edge, 0, pi / 2, 3000), turn, 1e-6))          # the area of the triangle, added up in polar coordinates
            _, small, _ = after_two(a / 1000, b / 1000, pi / 2)
            self.assertTrue(near(small / (a * b / 2e6), 1, 1e-4))             # Thomas's one half
            gamma, _, _ = after_two(a, b, 0.7)                               # the addition of velocities
            self.assertTrue(near(gamma, math.cosh(a) * math.cosh(b) * (1 + math.tanh(a) * math.tanh(b) * math.cos(0.7))))


class Section6(unittest.TestCase):
    def test_gluons_and_gravitons(self):
        """eq:PT, eq:KLT, eq:gluon, eq:graviton, thm:sizes"""
        def spinor(p):
            p = p if p[0] > 0 else [-x for x in p]
            r = math.sqrt(p[0] + p[3])
            return r, complex(p[1], p[2]) / r
        done = 0
        while done < TIMES:
            energy = D.choice("stu")
            p, _ = collision(abs(fraction()), k=abs(fraction()), names=CHANNELS[energy])
            s, t, u = (float(x) for x in invariants(p))
            p = [[float(x) for x in q] for q in p]
            if s * t * u == 0 or min(abs(q[0] + q[3]) for q in p) < 1e-3:
                continue
            done += 1
            L = [spinor(q) for q in p]
            a = lambda i, j: L[i - 1][0] * L[j - 1][1] - L[i - 1][1] * L[j - 1][0]
            self.assertTrue(all(near(abs(a(i, j)) ** 2, abs(2 * dot(p[i - 1], p[j - 1])), 1e-7) for i in range(1, 5) for j in range(1, i)))
            order = lambda i, j, *r: abs(a(i, j) ** 4 / (a(r[0], r[1]) * a(r[1], r[2]) * a(r[2], r[3]) * a(r[3], r[0])))
            A1234, A1243, j = order(1, 2, 1, 2, 3, 4), order(1, 2, 1, 2, 4, 3), 2 * t / s
            self.assertTrue(near(A1243 * abs(j) / 2, 1, 1e-7) and near(A1234 * abs(j + 2) / 2, 1, 1e-7))
            M, w2 = abs(s) * A1234 * A1243, abs(j * (j + 2))
            self.assertTrue(near(M * w2 / (4 * abs(s)), 1, 1e-7) and near(M * abs(t * u) / abs(s) ** 3, 1, 1e-7))
            signed = [a(1, 2) ** 4 / (a(1, i) * a(i, k) * a(k, n) * a(n, 1)) for i, k, n in ((2, 3, 4), (2, 4, 3), (3, 2, 4))]          # the three color orders
            self.assertTrue(abs(sum(signed)) < 1e-7 * max(abs(x) for x in signed) and near(abs(signed[2]) * w2 / 4, 1, 1e-7))
            self.assertTrue(near(abs(s / t + s / u) * w2 / 4, 1, 1e-7))       # two electrons of equal handedness, over 2 e^2
            for other, x in ((3, j / 2), (4, (j + 2) / 2)):                   # the other two helicity patterns
                one, two = order(1, other, 1, 2, 3, 4), order(1, other, 1, 2, 4, 3)
                self.assertTrue(near(one / A1234, x ** 2, 1e-6) and near(two / A1243, x ** 2, 1e-6) and near(one * two / (A1234 * A1243), x ** 4, 1e-6))
        s, t = 4.0, -4e-7                                                    # nearly straight on: M goes to kappa^2 s^2/|t|
        self.assertTrue(near(s ** 3 / (abs(t) * abs(-s - t)) / (s ** 2 / abs(t)), 1, 1e-6))

    def test_the_schwarzian_derivative(self):
        """eq:schdef, eq:chain, eq:schJ, eq:bend, prop:schwarzian, cor:schwarzian, sec:jt"""
        done = 0
        while done < TIMES:
            z = complex(D.uniform(-3, 3), D.uniform(-3, 3))
            if min(abs(z), abs(z - 1), abs(z + 1)) < 0.6:
                continue
            done += 1
            bend, zeta = schwarzian(J, z), cmath.log(z)
            self.assertTrue(near(bend, -6 / (z * z - 1) ** 2, 1e-7) and near(z * z * bend, -3 / (2 * W(z) ** 2), 1e-7))
            self.assertTrue(near(schwarzian(lambda x: cmath.cosh(x) - 1, zeta), -0.5 - 3 / (2 * W(z) ** 2), 1e-7))
            a, b, c, d = (complex(ratio()) for _ in range(4))
            if abs(a * d - b * c) > 0.5 and abs(c * J(z) + d) > 1.5 * abs(c):
                self.assertTrue(near(schwarzian(lambda x: (a * J(x) + b) / (c * J(x) + d), z, 0.05), bend, 1e-5))          # a Moebius map changes nothing
            f, w = (lambda x: cmath.exp(x) + x ** 3), (lambda x: x + x * x / 9)
            dw = slopes(w, z)[0]
            self.assertTrue(near(schwarzian(lambda x: f(w(x)), z), schwarzian(f, w(z)) * dw ** 2 + schwarzian(w, z), 1e-6))
            s = D.uniform(-5, 5)
            self.assertTrue(near(8 / 3 * abs(s) * abs(z * z * bend), 4 * abs(s) / abs(W(z)) ** 2, 1e-7))
            beta = D.uniform(3, 9)
            self.assertTrue(near(schwarzian(lambda x: cmath.exp(2j * pi * x / beta), 0.3), 2 * pi ** 2 / beta ** 2, 1e-7))

    def test_poles_decide(self):
        """thm:unique"""
        # a (z - 1)^-2 + b (z - 1)^-1 + c (z + 1)^-2 + d (z + 1)^-1 falls like z^-4 far away: its terms in z^-1, z^-2, z^-3 vanish.
        rows = [[0, 1, 0, 1], [1, 1, 1, -1], [2, 1, -2, 1]]
        form = [Fr(1, 4), Fr(-1, 4), Fr(1, 4), Fr(1, 4)]                      # what 1/(z^2 - 1)^2 is made of
        self.assertEqual([sum(x * y for x, y in zip(r, form)) for r in rows], [0, 0, 0])
        minor = lambda cols: (lambda m: m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))([[r[c] for c in cols] for r in rows])
        self.assertNotEqual(minor((1, 2, 3)), 0)                             # three independent conditions on four numbers: one constant is left
        for _ in range(TIMES):
            z = ratio()
            if z * z != 1:
                a, b, c, d = form
                self.assertEqual(a / (z - 1) ** 2 + b / (z - 1) + c / (z + 1) ** 2 + d / (z + 1), 1 / (z * z - 1) ** 2)
                self.assertEqual(4 / W(z) ** 2 / z ** 2 * (z * z - 1) ** 2, 16)          # the graviton's factor as such a form
        for n in (2, 3, 4):                                                  # a fold of order n
            self.assertTrue(near(schwarzian(lambda x: x ** n, 1.0) * 1.0, (1 - n * n) / 2, 1e-7))
        self.assertTrue(near(1e-4 * schwarzian(J, 1.01, 0.002), -1.5, 0.05))          # near z = 1: C/4 = -3/2
        for _ in range(TIMES):                                               # the six ways to name the three invariants
            s, t = fraction(), fraction()
            u = -s - t
            if u != 0:
                j = 2 * t / s
                self.assertEqual([2 * t / s, 2 * u / s, 2 * s / t, 2 * s / u, 2 * u / t, 2 * t / u], [j, -j - 2, 4 / j, -4 / (j + 2), -2 * (j + 2) / j, -2 * j / (j + 2)])


class Section7(unittest.TestCase):
    def test_the_geometry(self):
        """eq:schwarzschild, eq:zrho, eq:metric, eq:clock, thm:metric, after eq:clock"""
        for _ in range(TIMES):
            mu, z = abs(fraction()), 1 + abs(fraction())
            place = lambda rho: rho * (1 + mu / (2 * rho)) ** 2               # the area radius R from the isotropic distance
            rho_H = mu / 2
            rho, j, w = z * rho_H, J(z), W(z)
            R = place(rho)
            self.assertEqual((place(rho_H), R), (2 * mu, mu * (2 + j)))
            self.assertEqual((1 - 2 * mu / R, (j / w) ** 2), (j / (j + 2), j / (j + 2)))
            slope = 1 - mu ** 2 / (4 * rho ** 2)                             # dR/drho of rho + mu + mu^2/(4 rho)
            self.assertEqual(slope ** 2 / (1 - 2 * mu / R), (mu * (2 + j) / rho) ** 2)          # dR^2/(1 - 2 mu/R) = mu^2 (2 + J)^2 du^2
            self.assertEqual((slope ** 2 / (1 - 2 * mu / R) * rho ** 2, mu ** 2 * (2 + j) ** 2), (mu ** 2 * w ** 2 * (j + 2) / j,) * 2)
            self.assertTrue(near(float(j / w), math.tanh(math.log(z) / 2)))
            other = rho_H ** 2 / rho                                         # the other side of the throat
            self.assertEqual((other / rho_H, place(other), J(1 / z) / W(1 / z)), (1 / z, R, -j / w))

    def test_newton(self):
        """eq:newton, cor:newton"""
        for _ in range(TIMES):
            mu, u = D.uniform(0.5, 3), D.uniform(0.2, 3)
            R, N, length = (lambda x: mu * (1 + cmath.cosh(x))), (lambda x: cmath.tanh(x / 2)), (lambda x: mu * (x + cmath.sinh(x)))          # dl = mu (2 + J) du
            dl = slopes(length, u)[0]
            self.assertTrue(near(dl, R(u), 1e-8) and near(slopes(R, u)[0] / dl, N(u), 1e-8) and near(slopes(N, u)[0] / dl, mu / R(u) ** 2, 1e-8))

    def test_circles(self):
        """eq:orbits, prop:orbits, app:orbits, after app:orbits"""
        for _ in range(TIMES):
            x, E, l = 2 + abs(fraction()), fraction(), fraction()             # a body anywhere outside: its own time is the length of its path
            slot, spin = E / (1 - 2 / x), l / x ** 2                          # dt/dtau and mu dphi/(c dtau)
            speed2 = E ** 2 - (1 - 2 / x) * (1 + l ** 2 / x ** 2)             # (dR/(c dtau))^2
            self.assertEqual((1 - 2 / x) * slot ** 2 - speed2 / (1 - 2 / x) - x ** 2 * spin ** 2, 1)
        for _ in range(TIMES):
            j = 1 + abs(fraction())
            x = j + 2                                                        # R/mu
            E2, l2 = j ** 2 / ((j + 2) * (j - 1)), (j + 2) ** 2 / (j - 1)
            V = (1 - 2 / x) * (1 + l2 / x ** 2)
            dV = 2 / x ** 2 - 2 * l2 / x ** 3 + 6 * l2 / x ** 4
            ddV = -4 / x ** 3 + 6 * l2 / x ** 4 - 24 * l2 / x ** 5
            self.assertEqual((E2, dV, ddV), (V, 0, 2 * (x - 6) / (x ** 3 * (x - 3))))
            self.assertEqual((E2 < 1, ddV > 0), (j > 2, j > 4))
        light = lambda x: (1 - 2 / x) / x ** 2
        self.assertEqual(light(Fr(3)), Fr(1, 27))
        self.assertTrue(all(light(Fr(k, 10)) < Fr(1, 27) for k in range(11, 200) if k != 30))
        self.assertTrue(near(1 / math.sqrt(light(3.0)), 3 * math.sqrt(3)))

    def test_inside(self):
        """eq:inside, eq:life"""
        for _ in range(TIMES):
            th = D.uniform(0.05, 3.0)
            j = J(cmath.exp(1j * th))
            self.assertTrue(near(j, math.cos(th) - 1) and near(j / (j + 2), -math.tan(th / 2) ** 2, 1e-7) and near((2 + j) ** 2, (1 + math.cos(th)) ** 2))
            x = abs(fraction())                                              # J < -2: the field of the mass -M at the distance |R|
            self.assertEqual((-2 - x) / (-x), 1 - 2 * -1 / x)
        self.assertTrue(near(total(lambda t: 1 + math.cos(t), 0, pi), pi))

    def test_the_clock_law(self):
        """eq:static, eq:NA, prop:odd, after eq:NA"""
        for _ in range(TIMES):
            mu, A = abs(fraction()), fraction()
            r = mu / 2 * (1 + abs(fraction()))
            p, dp, ddp = 1 + mu / (2 * r), -mu / (2 * r ** 2), mu / r ** 3     # psi; the space is psi^4 times the flat one
            f, df = 2 * dp / p, 2 * ddp / p - 2 * dp ** 2 / p ** 2             # first and second slope of 2 ln(psi)
            ricci = (-2 * df - 2 * f / r, -df - 3 * f / r - f ** 2)            # along the radius and across it
            self.assertEqual(ricci[0] + 2 * ricci[1], 0)                      # the first equation
            z = 2 * r / mu
            self.assertEqual((2 * r - mu) / (2 * r + mu), J(z) / W(z))
            C = 2 * A - 1                                                     # psi N = 1 + C mu/(2 rho)
            self.assertEqual(((1 + C * mu / (2 * r)) / p, (z + C) / (z + 1), (1 + C) / 2 + (1 - C) / 2 * (z - 1) / (z + 1)), (A + (1 - A) * J(z) / W(z),) * 3)
            for a in (A, 0):
                N = a + (1 - a) * (2 * r - mu) / (2 * r + mu)
                dN, ddN = (1 - a) * 4 * mu / (2 * r + mu) ** 2, -(1 - a) * 16 * mu / (2 * r + mu) ** 3
                second = (ddN - f * dN, dN / r + f * dN)                      # the second covariant slopes of N
                self.assertEqual(second[0] + 2 * second[1], 0)                # the second equation, for every A
                self.assertEqual([N * x - y for x, y in zip(ricci, second)], [a * x for x in ricci])          # the third, for A = 0 only
                self.assertNotEqual(ricci[0], 0)
            far, a = 10.0 ** 7, D.uniform(-0.5, 0.5)                          # far away: gamma = 1/(1 - A)
            N, ruler = a + (1 - a) * (2 * far - 1) / (2 * far + 1), (1 + 1 / (2 * far)) ** 2
            self.assertTrue(near((ruler - 1) / (1 - N), 1 / (1 - a), 1e-6))


# clock N(U) and ruler B(U) of the laws, as the table in app:solar gives them, U = mu/rho; the last one is in fixtures.json only
RULES = {"cost_and_skew": (lambda U: (1 - U / 2) / (1 + U / 2), lambda U: (1 + U / 2) ** 2), "clock_only": (lambda U: 1 - U, lambda U: 1), "scalar": (lambda U: 1 - U, lambda U: 1 - U),
         "no_self_action": (lambda U: cmath.sqrt(1 - 2 * U), lambda U: cmath.sqrt(1 + 2 * U)),
         "unequal_columns": (lambda U: (1 - 3 * U / 4) / (1 + U / 4), lambda U: (1 + U / 4) ** 2)}


def middle_sum(f, a, b, n=4000):
    """the integral of f from a to b, never evaluated at the ends"""
    h = (b - a) / n
    return h * math.fsum(f(a + (k + 0.5) * h) for k in range(n))


class SolarTests(unittest.TestCase):
    def test_the_four_laws(self):
        """after app:solar: N and B of each law, against its slowing of clocks (beta) and curving of space (gamma)"""
        for name, (N, B) in RULES.items():
            beta, gamma = LAWS[name]
            first, second, _ = slopes(lambda U: N(U) ** 2, 0, 0.05)           # N^2 = 1 - 2U + 2 beta U^2, B^2 = 1 + 2 gamma U
            self.assertTrue(near(first, -2) and near(second, 4 * beta, 1e-7) and near(slopes(lambda U: B(U) ** 2, 0, 0.05)[0], 2 * gamma), name)
        for _ in range(TIMES):                                               # the first row is the geometry of thm:metric
            z = 1 + abs(fraction())
            U = 2 / z                                                        # mu/rho with rho = mu z/2
            N, B = (f(U) for f in RULES["cost_and_skew"])
            self.assertEqual((N, B / U), (J(z) / W(z), 2 + J(z)))

    def test_the_four_integrals_in_a_strong_field(self):
        """after app:solar, 2: the same effects worked out with the area radius x = R/mu in place of the isotropic distance"""
        N, B = RULES["cost_and_skew"]
        area = lambda rho: rho * B(1 / rho)
        for rho0 in (6.0, 15.0, 60.0):
            x0 = area(rho0)
            self.assertTrue(near(1 / N(1 / rho0) - 1, 1 / math.sqrt(1 - 2 / x0) - 1, 1e-12))
            n = lambda rho: B(1 / rho) / N(1 / rho)
            # bending: both radii run from the closest point outward as start/cos^2(s)
            here = middle_sum(lambda s: 2 * math.tan(s) / math.sqrt((n(rho0 / math.cos(s) ** 2) / (n(rho0) * math.cos(s) ** 2)) ** 2 - 1), 0, pi / 2)
            aim = (1 - 2 / x0) / x0 ** 2
            there = middle_sum(lambda s: 2 * math.tan(s) * math.cos(s) ** 2 / x0 / math.sqrt(aim - (1 - 2 * math.cos(s) ** 2 / x0) * math.cos(s) ** 4 / x0 ** 2), 0, pi / 2)
            self.assertTrue(near(2 * here - pi, 2 * there - pi, 1e-5), rho0)
        # Mercury's angle, for an orbit far down: from w1 to w2 and back
        for r1, r2 in ((20.0, 30.0), (40.0, 90.0)):
            w1, w2 = 1 / r2, 1 / r1
            (p, q), (s, t) = [((B(w) / N(w)) ** 2, B(w) ** 2) for w in (w1, w2)]
            down = p * t - q * s
            X, Y = (t * w1 ** 2 - q * w2 ** 2) / down, (s * w1 ** 2 - p * w2 ** 2) / down          # E^2/l^2 and 1/l^2 from the two turning points
            here = middle_sum(lambda a: (lambda w: (w2 - w1) / 2 * math.cos(a) / math.sqrt(B(w) ** 2 * (X / N(w) ** 2 - Y) - w * w))((w1 + w2) / 2 + (w2 - w1) / 2 * math.sin(a)), -pi / 2, pi / 2)
            v1, v2 = 1 / area(r2), 1 / area(r1)
            there = middle_sum(lambda a: 1 / math.sqrt(2 * (0.5 - v1 - v2 - ((v1 + v2) / 2 + (v2 - v1) / 2 * math.sin(a)))), -pi / 2, pi / 2)
            self.assertTrue(near(2 * here - 2 * pi, 2 * there - 2 * pi, 1e-6) and 2 * here > 2 * pi, r1)
        # the echo: n - 1 along a straight line at the distance b, against 2 mu (asinh(x1/b) + asinh(x2/b)) for a weak field
        for law, (_, gamma) in LAWS.items():
            if law in RULES:
                N, B = RULES[law]
                b, x1, x2 = 1e6, 3e7, 5e7
                there = (1 + gamma) * (math.asinh(x1 / b) + math.asinh(x2 / b))
                here = middle_sum(lambda s: b * math.cosh(s) * (B(1 / (b * math.cosh(s))) / N(1 / (b * math.cosh(s))) - 1).real, -math.asinh(x1 / b), math.asinh(x2 / b))
                self.assertTrue(abs(here - there) < 1e-4, law)


class Section8(unittest.TestCase):
    def test_a_moving_body(self):
        """eq:energy, thm:energy"""
        for _ in range(TIMES):
            z = abs(fraction())
            v = (z * z - 1) / (z * z + 1)                                    # from z^2 = (1 + v)/(1 - v)
            self.assertEqual((1 + v) / (1 - v), z * z)
            E, p = 1 + J(z), W(z)
            self.assertEqual((E ** 2 * (1 - v * v), p, p ** 2, E ** 2 - p ** 2, p / E), (1, E * v, J(z) * (J(z) + 2), 1, v))          # E = 1/sqrt(1 - v^2)
            self.assertEqual((1 + J(1 / z), W(1 / z)), (E, -p))
            m = D.uniform(0.5, 4)
            self.assertTrue(near(m * math.cosh(math.log(z)), m * float(E)))
        for x in (0.01, 0.3, 82 / 137.036):                                  # a bound electron: energy cos(theta), tail sin(theta)
            th = math.asin(x)
            self.assertTrue(near(1 + J(cmath.exp(1j * th)), math.sqrt(1 - x * x)) and near(W(cmath.exp(1j * th)), 1j * x))


def shares(n):
    """n positive fractions with the sum 1"""
    x = [D.randint(1, 40) for _ in range(n)]
    return [Fr(a, sum(x)) for a in x]


def entropy(P, Q_):
    """eq:D"""
    return math.fsum(float(p) * math.log(p / q) for p, q in zip(P, Q_) if p)


# --- states of a quantum system: Hermitian matrices with positive eigenvalues and the trace 1

def trace(*factors):
    M = factors[0]
    for X in factors[1:]:
        M = mul(M, X)
    return sum(M[i][i] for i in range(len(M)))


def mix(a, A, b, B):
    return [[a * x + b * y for x, y in zip(*rows)] for rows in zip(A, B)]


def inverse(M):
    """by elimination"""
    n = len(M)
    A = [list(row) + [float(i == j) for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        A[c] = [v / A[c][c] for v in A[c]]
        for r in range(n):
            if r != c:
                A[r] = [v - A[r][c] * w for v, w in zip(A[r], A[c])]
    return [row[n:] for row in A]


def spectrum(M):
    """eigenvalues, and the unitary matrix with the eigenvectors in its columns"""
    E, V = mp.eighe(mp.matrix(M))
    return [float(e) for e in E], [[complex(V[i, j]) for j in range(len(M))] for i in range(len(M))]


def dagger(M):
    return [[complex(M[j][i]).conjugate() for j in range(len(M))] for i in range(len(M))]


def turned(values, V):
    """the matrix with these eigenvalues and the eigenvectors V"""
    return mul([[v * values[j] for j, v in enumerate(row)] for row in V], dagger(V))


def state(n):
    A = [[complex(D.gauss(0, 1), D.gauss(0, 1)) for _ in range(n + 1)] for _ in range(n)]
    M = [[sum(x * y.conjugate() for x, y in zip(r1, r2)) for r2 in A] for r1 in A]
    size = trace(M).real
    return [[v / size for v in row] for row in M]


def logarithm(M):
    values, V = spectrum(M)
    return turned([math.log(v) for v in values], V)


def spread(H, S, other=None):
    """twice eq:quantum, the integral over x of the trace of H (S + x)^-1 H (S + x)^-1, as it is printed; the second H may be another matrix.
    With x = y/(1 - y) and y = v^3 it runs from 0 to 1."""
    one = [[float(i == j) for j in range(len(S))] for i in range(len(S))]

    def f(v):
        between = inverse(mix(1 - v ** 3, S, v ** 3, one))
        return 3 * v * v * trace(H, between, other or H, between).real
    return total(f, 0, 1, 300)


def trace_of_exp(M):
    return math.fsum(math.exp(v) for v in spectrum(M)[0])


def spread_by_eigenvalues(H, S):
    """the same integral, done by hand in the directions of the eigenvectors of S"""
    values, V = spectrum(S)
    K = mul(mul(dagger(V), H), V)
    return sum(abs(K[i][j]) ** 2 * (1 / a if abs(a - b) < 1e-9 * a else math.log(a / b) / (a - b)) for i, a in enumerate(values) for j, b in enumerate(values))


class Section9(unittest.TestCase):
    def test_histories(self):
        """eq:D, eq:pJ, eq:sandwich, thm:dissipation"""
        for _ in range(200):
            n = D.randint(2, 6)
            P, Q_ = shares(n), shares(n)
            for p, q in zip(P, Q_):
                self.assertEqual((p * J(p / q), p * W(p / q)), ((p - q) ** 2 / (2 * q), (p * p - q * q) / (2 * q)))
                self.assertTrue(W(p / q) - J(p / q) <= math.log(p / q) + 1e-12 and math.log(p / q) <= W(p / q) + J(p / q) + 1e-12)
            mean = lambda S, f: sum(s * f(p / q) for s, p, q in zip(S, P, Q_))
            cost = mean(P, J)
            self.assertEqual((cost, cost, mean(Q_, W)), (mean(P, W), sum((p - q) ** 2 / q for p, q in zip(P, Q_)) / 2, -mean(Q_, J)))
            S = entropy(P, Q_)
            self.assertTrue(-1e-12 <= S <= math.log(1 + 2 * cost) + 1e-12 and math.log(1 + 2 * cost) <= 2 * cost)
            z = [abs(fraction()) for _ in range(n)]                          # any positive quantity: mean cost less mean skew
            m = lambda f: sum(s * f(x) for s, x in zip(P, z))
            self.assertEqual(m(J) - m(W), m(lambda x: 1 / x) - 1)
            A, B = shares(3), shares(3)                                      # two independent processes
            chi = lambda X, Y: sum((x - y) ** 2 / y for x, y in zip(X, Y))
            self.assertEqual(1 + chi([p * a for p in P for a in A], [q * b for q in Q_ for b in B]), (1 + chi(P, Q_)) * (1 + chi(A, B)))
        q = 1e-4                                                             # the factor 2 cannot be lowered
        P, Q_ = (1 - q * q, q * q), (1 - q, q)
        cost = sum((a - b) ** 2 / b for a, b in zip(P, Q_)) / 2
        self.assertTrue(near(cost, q * (1 - q) / 2) and near(entropy(P, Q_), (1 - q * q) * math.log1p(q) + q * q * math.log(q), 1e-12) and 1.99 < entropy(P, Q_) / cost < 2)

    def test_near_equilibrium(self):
        """eq:near, eq:horizon, thm:dissipation, part (e), after eq:near"""
        g = lambda x: (1 + x) * cmath.log(1 + x) - x - x * x / 2
        self.assertTrue(all(abs(v) < 1e-9 for v in (g(0), *slopes(g, 0)[:2])))
        for _ in range(TIMES):
            x = D.uniform(-0.5, 0.9)
            self.assertTrue(near(slopes(g, x)[2], -1 / (1 + x) ** 2, 1e-7))
        tight = 0
        for _ in range(400):
            Q_ = shares(D.randint(2, 5))
            step = [Fr(D.randint(-20, 20), D.choice((40, 200, 1000))) for _ in Q_]
            P = [q * (1 + x) for q, x in zip(Q_, step)]
            P = [p / sum(P) for p in P]
            e = float(max(abs(p / q - 1) for p, q in zip(P, Q_)))
            if not 1e-4 < e < 1:
                continue
            cost = float(sum((p - q) ** 2 / q for p, q in zip(P, Q_)) / 2)
            self.assertTrue(near(entropy(P, Q_) - cost, sum(float(q) * g(float(p / q - 1)).real for p, q in zip(P, Q_)), 1e-12))
            miss = abs(entropy(P, Q_) / cost - 1)
            self.assertLessEqual(miss, e / (3 * (1 - e) ** 2) + 1e-9)
            tight = max(tight, miss / (e / (3 * (1 - e) ** 2)))
        self.assertGreater(tight, 0.5)                                       # so half the bound would be wrong

    def test_states_that_do_not_commute(self):
        """eq:quantum, eq:quantumbound, after eq:quantumbound, after eq:quantumbound, 2, prop:quantum"""
        relative_entropy = lambda rho, sigma: trace(rho, mix(1, logarithm(rho), -1, logarithm(sigma))).real
        largest = lambda M: max(abs(v) for row in M for v in row)
        for turn in range(90):
            n = 2 + turn % 3
            rho, sigma = state(n), state(n)
            H = mix(1, rho, -1, sigma)
            self.assertGreater(largest(mix(1, mul(rho, sigma), -1, mul(sigma, rho))), 1e-4)          # they do not commute
            S, twice = relative_entropy(rho, sigma), spread_by_eigenvalues(H, sigma)
            self.assertTrue(0 < S <= math.log(1 + twice) < twice)
            between = trace_of_exp(mix(2, logarithm(rho), -1, logarithm(sigma)))          # the two steps of the proof: Gibbs, then Lieb
            self.assertTrue(S <= math.log(between) + 1e-9 and between <= (1 + twice) * (1 + 1e-9))
            if turn < 9:                                                     # the integrals, for states without a very small eigenvalue
                even = [[(i == j) / n for j in range(n)] for i in range(n)]
                rho, sigma = mix(0.8, rho, 0.2, even), mix(0.8, sigma, 0.2, even)
                H = mix(1, rho, -1, sigma)
                S, twice = relative_entropy(rho, sigma), spread_by_eigenvalues(H, sigma)
                self.assertTrue(near(spread(H, sigma) / twice, 1, 1e-6) and near(spread(rho, sigma), 1 + twice, 1e-6))
                X, Y, Z = (mix(D.uniform(0.2, 3), mix(0.8, state(n), 0.2, even), 0, even) for _ in range(3))          # Lieb's inequality, for any three positive matrices
                self.assertLessEqual(trace_of_exp(mix(1, mix(1, logarithm(X), -1, logarithm(Y)), 1, logarithm(Z))), spread(X, Y, Z) * (1 + 1e-9))
                g = lambda t: spread_by_eigenvalues(H, mix(1 - t, sigma, t, rho))
                self.assertTrue(near(total(lambda t: (1 - t) * g(t), 0, 1, 60) / S, 1, 1e-4))
                self.assertTrue(all(g(t) <= twice / (1 - t) for t in (0.1, 0.5, 0.9)))
                self.assertLess(abs(2 * relative_entropy(mix(1, sigma, 1e-3, H), sigma) / (1e-6 * twice) - 1), 0.02)          # near sigma the entropy is one times the mean cost
            P, Q_ = shares(n), shares(n)                                     # states that commute: the same eigenvectors
            _, V = spectrum(rho)
            rho, sigma = turned([float(p) for p in P], V), turned([float(q) for q in Q_], V)
            cost = float(sum(p * J(p / q) for p, q in zip(P, Q_)))
            self.assertTrue(near(spread_by_eigenvalues(mix(1, rho, -1, sigma), sigma) / 2, cost, 1e-9) and near(relative_entropy(rho, sigma), entropy(P, Q_), 1e-9))
            self.assertTrue(near(trace_of_exp(mix(2, logarithm(rho), -1, logarithm(sigma))), 1 + 2 * cost, 1e-9))          # here Lieb's inequality is an equation
        sigma, tilt = diag(0.7, 0.3), [[math.cos(0.01), -math.sin(0.01)], [math.sin(0.01), math.cos(0.01)]]
        rho = turned([1 - 1e-9, 1e-9], tilt)                                 # nearly one record, a little out of line with sigma: no smaller bound will do
        S, twice = relative_entropy(rho, sigma), spread_by_eigenvalues(mix(1, rho, -1, sigma), sigma)
        self.assertTrue(0.99 < S / math.log(1 + twice) <= 1 and S / twice < 0.9)
        sigma, H, e = diag(0.9, 0.1), [[0, 1], [1, 0]], 1e-3                 # one inverse matrix in place of the integral would be wrong by a factor of two
        S = relative_entropy(mix(1, sigma, e, H), sigma)
        self.assertTrue(near(2 * S / (e * e * spread(H, sigma)), 1, 1e-4) and 2 * S / (e * e * trace(H, inverse(sigma), H)) < 0.5)


# --------------------------------------------------------------------------------------------- every number a second time

FILE = next(p for p in ("out/fixtures.json", "published/fixtures.json") if os.path.isfile(os.path.join(ROOT, p)))
with open(os.path.join(ROOT, FILE), encoding="utf-8") as _f:
    NUMBERS = json.load(_f)
with open(os.path.join(ROOT, "paper_map.json"), encoding="utf-8") as _f:
    PLAN = json.load(_f)
MANUSCRIPT = cp.find_manuscript(ROOT)

NAMED = {"half": Fr(1, 2), "one": Fr(1), "two": Fr(2), "three": Fr(3), "four": Fr(4), "five": Fr(5), "six": Fr(6), "minus_one": Fr(-1), "minus_two": Fr(-2), "i": Q(0, 1), "two_i": Q(0, 2),
         "unit_3_4": Q(Fr(3, 5), Fr(4, 5)), "one_plus_i": Q(1, 1), "two_plus_i": Q(2, 1)}
CONSTANTS = {"GM": 1.32712440018e20, "R": 6.957e8, "c": 299792458, "AU": 149597870700, "mars_AU": 1.5237, "mercury_a": 5.7909227e10, "mercury_e": 0.20563, "mercury_days": 87.9691}
MEASURED = {"redshift_m_per_s": 638, "redshift_error": 6, "bending_gamma": 0.99992, "bending_gamma_error": 0.00012, "echo_gamma": 1, "echo_gamma_error": 0.002, "delay_gamma_minus_1": 2.1e-5,
            "delay_gamma_minus_1_error": 2.3e-5, "mercury_arcsec": 42.9799, "mercury_error": 0.0009}          # typed again from the papers named in fixtures.json
# slowing of clocks to second order (beta) and curving of space (gamma) for the laws, in the usual notation
LAWS = {"cost_and_skew": (1, 1), "clock_only": (0.5, 0), "scalar": (0.5, -1), "no_self_action": (0, 1), "unequal_columns": (0.75, 0.5)}
SETTINGS = r"checks\.\w+\.limit|.*\.(bound|tested|points_tested|places_tested|points)"          # how often something was tried, and limits: chosen, not computed


def number_in(name):
    """z_3_2 is 3/2, q_1_10 is 1/10, E_12_5 is 12.5"""
    return Fr(*(int(x) for x in name.split("_")[1:]))


def on(radius, degrees):
    return radius * cmath.exp(1j * math.radians(degrees))


def price(j):
    """how far a real cost lies outside the stretch from -2 to 0, where the turns are"""
    return max(j, -2 - j, 0)


def written(kind, amount, degrees=0):
    """the table of a boost by the rapidity `amount` or of a turn by the angle `amount`, with the entries that the text of fixtures.json names"""
    boost = kind == "boost"
    c, s = (math.cosh(amount / 2), math.sinh(amount / 2)) if boost else (math.cos(amount / 2), math.sin(amount / 2))
    return [[c, on(s, degrees)], [on(s if boost else -s, -degrees), c]]


def largest_ricci(law, r):
    """N^2 dt^2 - B^2 dx^2 at the distance r on the flat map, in units of GM/c^2: the largest entry of the Ricci tensor with one index up, from
    the slopes of N and of ln B along r"""
    N, B = (lambda x, f=f: f(1 / x) + 0j for f in RULES[law])
    near_it = min(0.1, 0.3 * abs(r), 0.3 * abs(r + 0.5))                      # the circle for the slopes stays away from the center and from z = -1
    n, (n1, n2, _), (b1, b2, _) = N(r), slopes(N, r, near_it), slopes(lambda x: cmath.log(B(x) / B(r)), r, near_it)
    along, across = n2 - b1 * n1, n1 / r + b1 * n1                           # the second slopes of N in the curved space
    space = (-2 * b2 - 2 * b1 / r, -b2 - 3 * b1 / r - b1 ** 2)                # what the curvature of space alone gives
    return max(abs(x) for x in ((along + 2 * across) / n, space[0] - along / n, space[1] - across / n)) / abs(B(r)) ** 2


def counted(name):
    """how many cases of a kind the file holds, or says it tried at random"""
    f, size = NUMBERS, lambda group, mark: sum(isinstance(x, dict) and mark in x for x in group.values())
    return {"surface": f["surface"]["random_ratios"]["tested"]["value"], "sides": f["surface"]["random_ratios"]["tested"]["value"], "three_lines": f["contours"]["sweep"]["points"]["value"], "laps": size(f["winding"], "end_W"),
            "triangle": size(f["triangle"]["cases"], "phi"), "two_exchanges": f["two_exchanges"]["random_pairs"]["tested"]["value"], "gluons": size(f["four_point"]["points"], "s"), "gravitons": size(f["four_point"]["points"], "s"),
            "empty_space": len(f["schwarzschild"]["empty_space"]["places"]["rows"]) + size(f["schwarzschild"]["inside"]["cases"], "J"), "sun": 4 * size(f["solar_tests"]["laws"], "mercury_arcsec"), "motion": size(f["mass_shell"]["cases"], "price") + 1,
            "mismatch": f["dissipation"]["random_pairs"]["tested"]["value"]}[name]


def the_walk(name):
    """J at the start, and what following the root along the walk gives: W at the start, W at the end, the total"""
    ellipse = lambda laps: [complex(1.25 * math.cos(2 * pi * laps * k / (120 * abs(laps))) - 1, 0.75 * math.sin(2 * pi * laps * k / (120 * abs(laps)))) for k in range(120 * abs(laps) + 1)]
    path, w = {"both_ends": (ellipse(1), 0.75), "both_ends_three_laps": (ellipse(3), 0.75), "both_ends_backwards": (ellipse(-1), 0.75), "one_end": (ring(0, 0.25, 0, 1, 120), 0.75),
               "one_end_twice": (ring(0, 0.25, 0, 2, 240), 0.75), "neither_end": (ring(3, 1, 0, 1, 120), math.sqrt(24))}[name]
    end, s = follow(path, w, 6)
    return {"start_J": path[0], "end_J": path[-1], "start_W": w, "end_W": end, "total": s}


def outside(R):
    """a clock at the area radius R (in GM/c^2), from 1 - 2/R and R = rho (1 + 1/(2 rho))^2"""
    rho = (R - 1 + math.sqrt(R * (R - 2))) / 2
    return {"z": 2 * rho, "J": R - 2, "W": math.sqrt(R * (R - 2)), "clock": math.sqrt(1 - 2 / R), "clock_squared": 1 - 2 / R, "distance": R, "orbit_energy": (1 - 2 / R) / math.sqrt(1 - 3 / R) if R > 3 else None,
            "closest_aim": R / math.sqrt(1 - 2 / R) if R > 2 else None}


def near_the_sun(law, what):
    """the textbook's formulas for weak fields, with the two numbers of the law"""
    beta, gamma = LAWS[law]
    S = CONSTANTS
    mu = S["GM"] / S["c"] ** 2
    second = 180 * 3600 / pi
    if what == "redshift":
        return mu / S["R"]
    if what == "bending_arcsec":
        return 2 * (1 + gamma) * mu / S["R"] * second
    if what == "echo_us":
        return 2e6 * (1 + gamma) * mu / S["c"] * (math.asinh(S["AU"] / S["R"]) + math.asinh(S["mars_AU"] * S["AU"] / S["R"]))
    lap = 6 * pi * mu / (S["mercury_a"] * (1 - S["mercury_e"] ** 2)) * (2 + 2 * gamma - beta) / 3
    return lap * 36525 / S["mercury_days"] * second


def again(key):
    """the number with this key, worked out here; None for a key that has no rule"""
    part = None
    if key.endswith((".re", ".im")):
        key, part = key[:-3], key[-2:]
    x = _again(key)
    if x is None or part is None:
        return x
    if isinstance(x, (Fr, int)):
        x = Q(x)
    return (x.re if part == "re" else x.im) if isinstance(x, Q) else (complex(x).real if part == "re" else complex(x).imag)


def _again(key):
    p = key.split(".")
    if p[-1] in ("failed", "exceptions", "places_failed"):                   # how many random cases broke a rule
        return 0
    if p[0] == "checks" and p[-1] == "cases":
        return counted(p[1])
    if key.startswith("surface.points."):
        z = NAMED[p[2]]
        return {"z": z, "J": J(z), "W": W(z), "one_plus_J": 1 + J(z), "price": price(J(z).re if isinstance(z, Q) else J(z))}.get(p[3])
    if key == "surface.subtracting_form_misses_by":
        return abs(J(1 + 1e-9) / 5e-19 - 1)
    if p[0] == "contours" and p[1] in ("turns", "boosts", "trades"):
        if p[1] == "turns":
            z = on(1, int(p[2][4:]))
            return {"theta_deg": int(p[2][4:]), "J": J(z).real, "W_over_i": (W(z) / 1j).real, "price": price(J(z).real)}.get(p[3])
        z = number_in(p[2]) * (1 if p[1] == "boosts" else -1)
        return {"z": z, "rapidity": math.log(abs(z)), "J": J(z), "W": W(z), "price": price(J(z))}.get(p[3])
    if key.startswith("contours.middles."):
        z = {"near": 1 + 1j, "far": 2 + 1j, "u07_t09": cmath.exp(0.7 + 0.9j)}[p[2]]
        return {"z": z, "u": math.log(abs(z)), "theta": cmath.phase(z), "theta_deg": math.degrees(cmath.phase(z)), "J": J(z), "W": W(z), "im_J": J(z).imag}.get(p[3])
    if key.startswith("contours.end_points."):
        z = {"J_0": Fr(1), "J_minus_2": Fr(-1)}[p[2]]
        return {"z": z, "J": J(z), "W": W(z)}.get(p[3])
    if key.startswith("swap.examples."):
        z = NAMED[p[2]]
        return {"z": z, "J": J(z), "W": W(z), "other_side_J": J(1 / z), "other_side_W": W(1 / z), "other_sign_J": J(-z), "other_sign_W": W(-z)}.get(p[3])
    if key.startswith("four_point.channels."):
        q, _ = collision(1, (0, 0, 1), (Fr(24, 25), 0, Fr(7, 25)), 1, CHANNELS[{"turn": "s", "boost": "u", "trade": "t"}[p[2]]])
        s, t, u = invariants(q)
        j = 2 * t / s
        w = {"turn": Q(0, Fr(24, 25)), "boost": Fr(15, 8), "trade": Fr(-15, 8)}[p[2]]          # the root of J (J + 2) for |z| >= 1
        assert w * w == j * (j + 2)
        return {"s": s, "t": t, "u": u, "J": j, "W": w, "z": 1 + j + w, "gauge_t": abs(s / t), "gravity_over_kappa2": abs(s ** 3 / (t * u))}.get(p[3])
    if key.startswith("winding.two_walks."):                                 # two walks of z on the circle of size 1
        circle = [cmath.exp(2j * pi * k / 36) for k in range(37)]
        return {"first_laps": times_round(circle, 0), "second_laps": times_round([circle[min(k, 36 - k)] for k in range(37)], 0)}.get(p[2])
    if p[0] == "winding" and p[2].startswith("ellipse"):
        loop = [J(on(2, 10 * k)) for k in range(36)]
        left, right, low, high = min(j.real for j in loop), max(j.real for j in loop), min(j.imag for j in loop), max(j.imag for j in loop)
        return {"ellipse_half_width": (right - left) / 2, "ellipse_half_height": (high - low) / 2, "ellipse_centre": (left + right) / 2}[p[2]]
    if p[0] == "winding":
        walk = the_walk(p[1])
        return dict(walk, total_over_2_pi_i=walk["total"] / (2j * pi)).get(p[2])
    if key.startswith("two_exchanges.examples."):
        x, y = {"two_three": (2, 3), "two_two": (2, 2), "four_four": (4, 4)}[p[2]]
        a, b = math.log(x), math.log(y)
        mean = sum(after_two(a, b, 2 * pi * k / 24)[0] for k in range(24)) / 24          # over all loops
        if p[3] == "loops":
            g, turn, _ = after_two(a, b, math.radians(int(p[4][4:])))
            return {"J12": g - 1, "loop_deg": int(p[4][4:]), "cos": on(1, int(p[4][4:])).real, "yang_term": g - mean, "sin_turn": math.sin(turn), "turn_deg": math.degrees(turn)}.get(p[5])
        return {"x": x, "y": y, "J1": J(Fr(x)), "J2": J(Fr(y)), "W1": W(Fr(x)), "W2": W(Fr(y)), "yin": mean, "yang": W(Fr(x)) * W(Fr(y)), "yin_alone": mean - 1, "J_product": J(Fr(x * y)), "J_quotient": J(Fr(x, y)),
                "sum": J(Fr(x * y)) + J(Fr(x, y))}.get(p[3])
    if key.startswith("two_exchanges.two_turns."):                           # the angles with the cosines 3/5 and 5/13
        a, b = math.acos(3 / 5), math.acos(5 / 13)
        if p[2] == "loops":
            deg = int(p[3][4:])
            return {"loop_deg": deg, "J12": cost_of(mul(written("turn", b), written("turn", a, deg))).real}.get(p[4])
        return {"theta1_deg": math.degrees(a), "theta2_deg": math.degrees(b), "cos1": Fr(3, 5), "cos2": Fr(5, 13), "yin": Fr(3, 5) * Fr(5, 13), "yang": (Q(0, Fr(4, 5)) * Q(0, Fr(12, 13))).re}.get(p[2])
    if key.startswith("two_exchanges.boost_then_turn."):                     # the ratio 2, then the angle with the cosine 3/5
        if p[2] == "loops":
            deg = int(p[3][4:])
            return {"loop_deg": deg, "J12": cost_of(mul(written("turn", math.acos(3 / 5)), written("boost", math.log(2), deg)))}.get(p[4])
        z = Q(Fr(3, 5), Fr(4, 5))
        return {"x": Fr(2), "cos2": Fr(3, 5), "J1": J(Fr(2)), "W1": W(Fr(2)), "J2": J(z), "W2": W(z), "yin": (1 + J(Fr(2))) * (1 + J(z))}.get(p[2])
    if p[0] == "triangle" and p[1] == "cases":
        r = math.log(int(p[2][4:])) if p[2].startswith("r_ln") else {"r_02": 0.2, "r_05": 0.5, "r_08": 0.8}.get(p[2]) or float(p[2][2:])
        g, turn, _ = after_two(r, r, pi / 2)
        return {"r": r, "speed_of_leg": math.tanh(r), "cost_of_leg": push(0, r)[0][0] - 1, "home_cost": g - 1, "phi": turn, "phi_deg": math.degrees(turn), "tan_half_phi": math.tan(turn / 2), "exp_i_phi": cmath.exp(1j * turn),
                "home_rapidity": math.acosh(g), "far_angle_deg": (90 - math.degrees(turn)) / 2, "J_of_turn": J(cmath.exp(0.5j * turn)).real}.get(p[3])          # two equal angles, a right one and phi make 180 degrees
    if key == "triangle.limit_deg":
        return math.degrees(2 * math.atan(math.tanh(30) ** 2))
    if key.startswith("four_point.points."):
        m = re.fullmatch(r"E_([\d_]+)_deg_(\d+)", p[2])
        E, th = float(m[1].replace("_", ".")), math.radians(int(m[2]))
        q, _ = collision(E, (0.0, 0.0, 1.0), (math.sin(th), 0.0, math.cos(th)))
        s, t, u = invariants(q)
        z = cmath.exp(1j * th)
        one, other, gravity, size2 = abs(s / t), abs(s / u), abs(s ** 3 / (t * u)), 4 * t * u / s ** 2
        return {"E": E, "theta_deg": int(m[2]), "s": s, "J_t": 2 * t / s, "J_u": 2 * u / s, "abs_W": math.sqrt(size2), "W_squared_abs": size2, "gauge_t": one, "gauge_u": other, "gravity_over_kappa2": gravity, "bend": (z * z * schwarzian(J, z, 0.15)).real,
                "gauge_t_from_spinors": one, "gauge_u_from_spinors": other, "gravity_from_spinors": gravity, "gravity_from_closed_formula": gravity, "gravity_from_bend": gravity}.get(p[3])
    if key.startswith("four_point.at_angle."):
        c = {"deg_60": Fr(1, 2), "deg_90": Fr(0), "deg_120": Fr(-1, 2)}[p[2]]
        t, u = (c - 1) / 2, (-c - 1) / 2                                     # over s
        return {"theta_deg": int(p[2][4:]), "J_t": 2 * t, "J_u": 2 * u, "W_squared_abs": 4 * t * u, "gauge_t": -1 / t, "gauge_u": -1 / u, "gravity_over_kappa2_s": 1 / (t * u)}.get(p[3])
    if key.startswith("four_point.exact_points."):
        c = {"half_3_4": Fr(4, 5), "half_5_12": Fr(12, 13), "half_8_15": Fr(15, 17), "half_12_5": Fr(5, 13)}[p[2]]
        t, u = c * c - 1, -c * c                                             # over s
        return {"cos_half": c, "sin_half": {"half_3_4": Fr(3, 5), "half_5_12": Fr(5, 13), "half_8_15": Fr(8, 17), "half_12_5": Fr(12, 13)}[p[2]], "J_t": 2 * t, "J_u": 2 * u, "minus_W2": 4 * t * u, "gauge_t": -1 / t, "gauge_u": -1 / u,
                "gravity_over_kappa2_s": 1 / (t * u)}.get(p[3])
    if key.startswith("four_point.wrong_rules."):
        t, u = Fr(-1, 4), Fr(-3, 4)                                          # over s, at 60 degrees
        return abs({"square_of_one_order": 1 / t ** 2, "one_order_alone": -1 / t}[p[2]] * t * u - 1)
    if key.startswith("schwarzschild.places."):
        R = {"light_ring": 3.0, "last_bound_circle": 4.0, "last_stable_circle": 6.0}.get(p[2]) or float(number_in(p[2]) / 2 * (1 + 1 / number_in(p[2])) ** 2)
        return dict(outside(R), u=math.acosh(R - 1), distance_over_horizon=R / 2, riemann_squared=48 / R ** 6).get(p[3])
    if key == "schwarzschild.pull_at_horizon":                               # half the slope of the squared clock rate 1 - 2/R at R = 2
        return slopes(lambda R: 1 - 2 / R, 2)[0].real / 2
    if key.startswith("schwarzschild.empty_space.other_laws_at_z_8."):
        return largest_ricci(p[3], 4.0)
    if key == "schwarzschild.inside.whole_time":
        return total(lambda t: 1 + math.cos(t), 0, pi)
    if key.startswith("schwarzschild.inside.cases."):
        c = {"cos_3_5": 3 / 5, "cos_0": 0.0, "cos_minus_3_5": -3 / 5}[p[3]]
        chi = math.acos(c)
        return {"chi_deg": math.degrees(chi), "J": c - 1, "distance": 1 + c, "clock_squared": 1 - 2 / (1 + c), "time": total(lambda t: 1 + math.cos(t), 0, chi), "riemann_squared": 48 / (1 + c) ** 6}.get(p[4])
    if key.startswith("schwarzschild.on_the_trades.example."):
        R = 2 + J(Fr(-2))
        return {"z": -2, "J": R - 2, "distance": R, "clock_squared": 1 - 2 / R}.get(p[3])
    if key.startswith("solar_tests.at_the_surface."):
        mu = CONSTANTS["GM"] / CONSTANTS["c"] ** 2 / CONSTANTS["R"]
        return dict(outside(1 / mu), potential=mu).get(p[2])
    if key.startswith("solar_tests.laws."):
        return near_the_sun(p[2], p[3])
    if key.startswith("solar_tests.inputs."):
        return CONSTANTS[p[2]]
    if key.startswith("solar_tests.measured."):
        lost = lambda r: CONSTANTS["GM"] / CONSTANTS["c"] / r                 # in m/s, for light that starts at r and arrives far away
        in_gamma = {"bending_error": ("bending_arcsec", "bending_gamma_error"), "echo_error": ("echo_us", "echo_gamma_error")}.get(p[2])
        if in_gamma:                                                         # both effects grow with (1 + gamma)/2
            return near_the_sun("cost_and_skew", in_gamma[0]) * MEASURED[in_gamma[1]] / 2
        return dict(MEASURED, law_redshift_m_per_s=lost(CONSTANTS["R"]), law_redshift_at_earth_m_per_s=lost(CONSTANTS["R"]) - lost(CONSTANTS["AU"]),
                    bending_arcsec=(1 + MEASURED["bending_gamma"]) / 2 * near_the_sun("cost_and_skew", "bending_arcsec"), echo_us=near_the_sun("cost_and_skew", "echo_us")).get(p[2])
    if key.startswith("mass_shell.cases."):
        z = number_in(p[2])
        v = (z * z - 1) / (z * z + 1)
        g = 1 / math.sqrt(1 - v * v)
        return {"z": z, "speed": v, "energy": g, "price": g - 1, "momentum": g * v, "lab_time": g}.get(p[3])
    if key.startswith("dissipation.terms."):
        a, b = {"a": (Fr(1, 2), Fr(1, 4)), "b": (Fr(1, 2), Fr(3, 4)), "c": (Fr(3, 5), Fr(2, 5)), "d": (Fr(2), Fr(1))}[p[2]]
        return {"p": a, "q": b, "p_J": (a - b) ** 2 / (2 * b)}.get(p[3])
    if key.startswith("dissipation.logarithm.cases."):
        z = number_in(p[3])
        return {"z": z, "skew_minus_cost": 1 - 1 / z, "log": math.log(z), "skew_plus_cost": z - 1}.get(p[4])
    if p[0] == "dissipation" and p[1] in ("examples", "approach", "the_two_is_sharp"):
        extra = {}
        if p[1] == "examples":
            P, Q_ = {"coin": ((Fr(1, 2), Fr(1, 2)), (Fr(1, 4), Fr(3, 4))), "three": ((Fr(1, 2), Fr(1, 3), Fr(1, 6)), (Fr(1, 3), Fr(1, 3), Fr(1, 3))), "same": ((Fr(1, 4), Fr(3, 4)), (Fr(1, 4), Fr(3, 4)))}[p[2]]
            extra = {"reversed_mean_cost": sum(b * J(a / b) for a, b in zip(P, Q_)), "reversed_mean_skew": sum(b * W(a / b) for a, b in zip(P, Q_))}
        elif p[1] == "approach":
            d = number_in(p[2])
            P, Q_ = (Fr(3, 4) * (1 - d), Fr(1, 4) * (1 + 3 * d)), (Fr(3, 4), Fr(1, 4))
            e = max(abs(a / b - 1) for a, b in zip(P, Q_))
            extra = {"e": d, "largest_mismatch": e, "miss_limit": e / (3 * (1 - e) ** 2)}
        else:
            q = number_in(p[2])
            P, Q_ = (1, 0), (1 - q, q)
            extra = {"q": q}
        chi2, S = sum(Fr(a - b) ** 2 / b for a, b in zip(P, Q_)), entropy(P, Q_)
        extra["mean_skew"] = sum(a * W(a / b) for a, b in zip(P, Q_) if a)
        if chi2:
            extra.update(excess_over_mean_cost=2 * S / float(chi2), miss=abs(2 * S / float(chi2) - 1))
        return dict({"mean_cost": chi2 / 2, "chi_square": chi2, "excess": S, "upper_limit": chi2}, **extra).get(p[3])
    if key.startswith("breaks.at."):                                         # z, then 1/z: what is left of 1 + J12 = (1 + J1)(1 + J2) + W1 W2
        z = number_in(p[2])
        there, back = (1 + J(z), W(z)), (1 + J(1 / z), W(1 / z))
        return {"z": z, "law": there[0] * back[0] + there[1] * back[1] - 1, "loop": there[0] * back[0] - 1, "sheets": there[0] * back[0] + abs(there[1]) * abs(back[1]) - 1, "mirror": z * (1 / z) + there[1] * back[1] - 1}.get(p[3])
    return 137.035999177 if key == "open.inverse_fine_structure" else None      # CODATA 2022


# the tables of the file: a row, worked out from the entry it starts with (a table with two of them says so)

def an_angle(a):
    q, _ = collision(1.0, (0.0, 0.0, 1.0), (math.sin(math.radians(a)), 0.0, math.cos(math.radians(a))))
    s, t, u = invariants(q)
    return a, 2 * t / s, 2 * u / s, 2 * math.sqrt(t * u) / s, abs(s / t), abs(s / u), s * s / (t * u), (on(1, 2 * a) * schwarzian(J, on(1, a), 0.15)).real


def kept_by(rule):
    """what is left of the law under a rule that breaks it, read at z = 2 and 3: the angle between two exchanges matters, giving differs from getting,
    both sides see one cost"""
    two, three = Fr(2), Fr(3)
    cost, skew = (lambda z: z - 1) if rule == "mirror" else J, (lambda z: abs(W(z))) if rule == "sheets" else W
    joined = [(1 + cost(two)) * (1 + cost(three)) + (0 if rule == "loop" else sign * skew(two) * skew(three)) for sign in (1, -1)]
    return rule, int(joined[0] != joined[1]), int(skew(two) != skew(1 / two)), int(cost(two) == cost(1 / two))


def on_one_end(a):
    j = on(0.25, a)
    w = on(0.5, a / 2) * cmath.sqrt(j + 2)                                    # the root of J (J + 2), without a jump
    return a, j, w, cmath.log((1 + j + w) / 2)


ROWS = {
    "surface.decimal_stops": lambda z: (z, 1 / z, J(z), W(z)),
    "surface.next_to_one": lambda h: (Fr(repr(h)), J(1 + Fr(repr(h))), W(1 + Fr(repr(h)))),
    "surface.grid": lambda u, a: (u, a, J(on(math.exp(u), a)), W(on(math.exp(u), a))),
    "winding.both_ends.steps": lambda a: (a, J(on(2, a)), W(on(2, a)), 1j * math.radians(a)),
    "winding.one_end.steps": on_one_end,
    "winding.two_walks.steps": lambda s: (lambda a, b: (s, a, b, J(cmath.exp(1j * b)), (W(cmath.exp(1j * a)) / 1j), (W(cmath.exp(1j * b)) / 1j), 1j * a, 1j * b))(2 * pi * s, 2 * pi * min(s, 1 - s)),
    "schwarzschild.empty_space.places": lambda z: (z, J(z), round(largest_ricci("cost_and_skew", z / 2), 9), 48 / (2 + J(z)) ** 6),          # the first is zero up to rounding
    "curves.cost_line": lambda j: (j, price(j), (1 + j) ** 2 - 1, "boost" if j > 0 else "trade" if j < -2 else "turn"),
    "curves.rapidity": lambda r: (r, push(0, r)[0][0] - 1, push(0, r)[0][1], after_two(r, r, pi / 2)[1], math.sqrt((push(0, r)[0][0] - 1) / (push(0, r)[0][0] + 1))),
    "curves.angle": lambda a: (a, J(on(1, a)), W(on(1, a)) / 1j),
    "curves.four_point": an_angle,
    "curves.loops": lambda a: (a, *(after_two(math.log(x), math.log(y), math.radians(a))[0] - 1 for x, y in ((2, 3), (2, 2), (4, 4)))),
    "curves.field": lambda u: (u, math.exp(u), J(math.exp(u)), W(math.exp(u)), (math.exp(u) - 1) / (math.exp(u) + 1), 2 + J(math.exp(u))),
    "curves.motion": lambda p: (p, 1 + p, math.sqrt((1 + p) ** 2 - 1), math.sqrt(1 - 1 / (1 + p) ** 2)),
    "curves.mismatch": lambda x: (x, x * J(x), x * math.log(x) - x + 1, (x - 1) ** 2),
    "curves.ellipses": lambda R, a: (R, a, J(on(R, a)), W(on(R, a))),
    "curves.ratios": lambda z: (z, J(z), W(z), z * z * schwarzian(J, z, abs(z) / 5)),
    "curves.inside": lambda a: (a, math.cos(math.radians(a)) - 1, 1 + math.cos(math.radians(a)), 1 - 2 / (1 + math.cos(math.radians(a))), total(lambda t: 1 + math.cos(t), 0, math.radians(a))),
    "breaks.lamps": kept_by,
}
TWO_ENTRIES = {"surface.grid", "curves.ellipses"}


def agree(mine, theirs, loose):
    """the number from here and the one in the file: fractions to the last digit, others relative to their size, and a zero within loose/100000"""
    if isinstance(mine, str) or isinstance(theirs, str):
        return mine == theirs
    theirs = complex(*theirs) if isinstance(theirs, list) else theirs
    if isinstance(mine, (int, Fr)):
        return abs(float(mine) - theirs) <= 1e-14 * abs(theirs)
    return abs((complex(mine) if isinstance(mine, (Q, complex)) else mine) - theirs) <= loose * (abs(theirs) or 1e-5)


def everything(x, path=()):
    """(key, leaf) for every single number of the file, and for every table"""
    if isinstance(x, dict):
        if "value" in x or "rows" in x:
            yield ".".join(path), x
        else:
            for name, part in x.items():
                yield from everything(part, path + (name,))


def moved(x):
    """another number, one part in a thousand away; 0 becomes 1/1000"""
    if isinstance(x, list):
        return [moved(x[0]), x[1]] if abs(x[0]) >= abs(x[1]) else [x[0], moved(x[1])]
    return x * 1.001 if x else 0.001


class EveryNumber(unittest.TestCase):
    """everything in fixtures.json that is marked [Calculated], whether the paper prints it or not"""

    def test_every_calculated_number_a_second_time(self):
        """counts are not worked out: those of cases have to fit the rest of the file, and no random case may have failed"""
        done, counts, rounding, wrong = 0, 0, 0, []
        for key, leaf in everything(NUMBERS):
            if "rows" in leaf or leaf["tag"] != "[Calculated]":
                continue
            if key.endswith(".worst_miss"):                                  # what rounding leaves: under the limit beside it
                rounding += 1
                if not 0 <= leaf["value"] < cp.look_up(NUMBERS, key[:-len("worst_miss")] + "bound")["value"]:
                    wrong.append(key)
                continue
            count = re.fullmatch(r"checks\.\w+\.cases|.*\.(failed|exceptions|places_failed)", key) is not None
            mine, loose = again(key), 2e-5 if key.startswith("solar_tests.") else 1e-7          # the textbook's formulas for the Sun are first order; the rest is done here with 16 digits
            done, counts = done + (not count), counts + count
            if mine is None or not agree(mine, leaf["value"], loose):
                wrong.append(f"{key}: {mine} here, {leaf['value']} in the file")
            elif agree(mine, moved(leaf["value"]), loose):
                wrong.append(f"{key}: a number that is one part in a thousand away would pass as well")
            elif "exact" in leaf and isinstance(mine, (int, Fr, Q)):
                x = Q.of(mine)
                if [str(x.re), str(x.im)] != (leaf["exact"] if isinstance(leaf["exact"], list) else [leaf["exact"], "0"]):
                    wrong.append(f"{key}: {mine} here, {leaf['exact']} in the file")
        self.assertEqual(wrong, [])
        self.assertGreater(done, 1000)
        self.assertLess(counts + rounding, 40)

    def test_every_row_of_every_table(self):
        done, wrong = 0, []
        for key, leaf in everything(NUMBERS):
            if "rows" not in leaf:
                continue
            for row in leaf["rows"]:
                start = [complex(*x) if isinstance(x, list) else x for x in row[:2 if key in TWO_ENTRIES else 1]]
                mine = ROWS[key](*start)
                done += 1
                if len(mine) != len(row) or not all(agree(x, y, 1e-7) for x, y in zip(mine, row)):
                    wrong.append(f"{key}: {mine} here, {row} in the file")
                elif any(agree(x, moved(y), 1e-7) for x, y in zip(mine, row) if not isinstance(y, str)):
                    wrong.append(f"{key}: {row}, a number that is one part in a thousand away would pass as well")
        self.assertEqual(wrong, [])
        self.assertGreater(done, 900)


class PrintedNumbers(unittest.TestCase):
    """all numbers with a key, from the manuscript if it lies beside the tests, otherwise from the tables in paper_map.json"""

    @classmethod
    def setUpClass(cls):
        cls.shown = {}
        if MANUSCRIPT:
            tex = cp.read_source(MANUSCRIPT)
            for key, text, *_ in cp.values_in(tex, cp.body_start(tex)):
                cls.shown.setdefault(key, set()).add(text)
        for rows in PLAN["tables"].values():
            for key in re.findall(r"<([\w.]+)>", " ".join(c for row in rows for c in row)):
                cls.shown.setdefault(key, set())

    def test_every_printed_number_a_second_time(self):
        done, settings, wrong = 0, 0, []
        for key, texts in sorted(self.shown.items()):
            if re.fullmatch(SETTINGS, key):
                settings += 1
                continue
            mine = again(key)
            if mine is None:
                wrong.append(f"{key}: no second route")
                continue
            done += 1
            leaf = cp.look_up(NUMBERS, key)
            theirs = complex(*leaf["value"]) if isinstance(leaf["value"], list) else leaf["value"]
            loose = 2e-5 if key.startswith("solar_tests.") else 1e-6          # the textbook's formulas for the Sun are first order
            if abs((complex(mine) if isinstance(mine, (Q, complex)) else float(mine)) - theirs) > loose * max(abs(theirs), 1e-9 if theirs else 1):
                wrong.append(f"{key}: {mine} here, {theirs} in the file")
            for text in texts:                                               # what the reader sees, against the number from here
                if not isinstance(mine, (Q, complex)):
                    said = cp.compare("x", text, {"x": {"value": float(mine), **({"exact": str(Fr(mine))} if isinstance(mine, (Fr, int)) else {})}})
                    if said and not near(cp.read_number(text).value if cp.read_number(text) else 0, float(mine), 1e-9):
                        wrong.append(f"{key}: {said}")
        self.assertEqual(wrong, [])
        self.assertGreater(done, 200)
        self.assertLess(settings, 30)

    def test_no_formula_and_no_theorem_is_left_out(self):
        here = [t.__doc__ or "" for c in (Section2, Section3, Section4, Section5, Section6, Section7, SolarTests, Section8, Section9) for n, t in vars(c).items() if n.startswith("test")]
        named = {n for doc in here for part in re.split(r", (?!\d)|: ", doc) for n in [part.replace(", 1", "")] if re.fullmatch(r"(?:after )?(?:eq|def|prop|thm|lem|cor|app|sec):\w+(?:, \d)?", n)}
        wanted = set(PLAN["formulas"]) | set(PLAN["statements"])
        self.assertEqual(wanted - named, set())
        self.assertGreater(len(wanted), 50)


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
