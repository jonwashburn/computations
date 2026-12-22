"""Exact arithmetic for the identities and for the field equations. Standard library only.

Q          a + b i with fractions a and b.
Letter     quotients of polynomials in letters, with fractions as coefficients. Two of them are equal when the cross products are the
           same polynomial. So an identity checked here holds for every value of the letters, not only at tested points.
curvature  the Ricci tensor and the squared Riemann tensor of a metric at one point, in exact fractions.
"""
from __future__ import annotations

from fractions import Fraction


# --------------------------------------------------------------------------------------------- complex fractions

class Q:
    """a + b i with fractions a and b"""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re, self.im = Fraction(re), Fraction(im)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q) else Q(x)

    def __add__(self, o):
        o = Q.of(o)
        return Q(self.re + o.re, self.im + o.im)
    __radd__ = __add__

    def __neg__(self):
        return Q(-self.re, -self.im)

    def __sub__(self, o):
        return self + (-Q.of(o))

    def __rsub__(self, o):
        return Q.of(o) - self

    def __mul__(self, o):
        o = Q.of(o)
        return Q(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)
    __rmul__ = __mul__

    def conj(self):
        return Q(self.re, -self.im)

    def size2(self):
        """the square of the absolute value, a fraction"""
        return self.re * self.re + self.im * self.im

    def __truediv__(self, o):
        o = Q.of(o)
        n = o.size2()
        if n == 0:
            raise ZeroDivisionError("division by zero")
        a = self * o.conj()
        return Q(a.re / n, a.im / n)

    def __rtruediv__(self, o):
        return Q.of(o) / self

    def __pow__(self, n):
        if n < 0:
            return Q(1) / self ** (-n)
        r = Q(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        if not isinstance(o, (int, Fraction, Q)):
            return NotImplemented
        o = Q.of(o)
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash((self.re, self.im))

    def __repr__(self):
        return f"Q({self.re}, {self.im})"

    def __complex__(self):
        return complex(float(self.re), float(self.im))


# --------------------------------------------------------------------------------------------- letters

def _times(a, b):
    out = {}
    for m, x in a.items():
        for n, y in b.items():
            powers = dict(m)
            for name, k in n:
                powers[name] = powers.get(name, 0) + k
            key = tuple(sorted(powers.items()))
            v = out.get(key, 0) + x * y
            if v:
                out[key] = v
            else:
                out.pop(key, None)
    return out


def _plus(a, b, sign=1):
    out = dict(a)
    for m, y in b.items():
        v = out.get(m, 0) + sign * y
        if v:
            out[m] = v
        else:
            out.pop(m, None)
    return out


class Letter:
    """a quotient of two polynomials; Letter("z") is the letter z itself"""
    __slots__ = ("top", "bottom")

    def __init__(self, name=None, top=None, bottom=None):
        self.top = {((name, 1),): Fraction(1)} if name else top
        self.bottom = {(): Fraction(1)} if bottom is None else bottom

    @staticmethod
    def of(x):
        return x if isinstance(x, Letter) else Letter(top={(): Fraction(x)} if x else {})

    def __add__(self, o):
        o = Letter.of(o)
        return Letter(top=_plus(_times(self.top, o.bottom), _times(o.top, self.bottom)), bottom=_times(self.bottom, o.bottom))
    __radd__ = __add__

    def __neg__(self):
        return Letter(top={m: -x for m, x in self.top.items()}, bottom=self.bottom)

    def __sub__(self, o):
        return self + (-Letter.of(o))

    def __rsub__(self, o):
        return Letter.of(o) - self

    def __mul__(self, o):
        o = Letter.of(o)
        return Letter(top=_times(self.top, o.top), bottom=_times(self.bottom, o.bottom))
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = Letter.of(o)
        if not o.top:
            raise ZeroDivisionError("division by zero")
        return Letter(top=_times(self.top, o.bottom), bottom=_times(self.bottom, o.top))

    def __rtruediv__(self, o):
        return Letter.of(o) / self

    def __pow__(self, n):
        if n < 0:
            return Letter.of(1) / self ** (-n)
        r = Letter.of(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        if not isinstance(o, (int, Fraction, Letter)):
            return NotImplemented
        o = Letter.of(o)
        return not _plus(_times(self.top, o.bottom), _times(o.top, self.bottom), -1)

    __hash__ = None

    def at(self, **values):
        """the value when every letter gets a number"""
        def p(poly):
            total = Fraction(0)
            for m, x in poly.items():
                for name, k in m:
                    x = x * values[name] ** k
                total = total + x
            return total
        return p(self.top) / p(self.bottom)

    def slope(self, name):
        """the derivative in one letter"""
        def d(p):
            out = {}
            for m, x in p.items():
                powers = dict(m)
                k = powers.get(name, 0)
                if k:
                    powers[name] = k - 1
                    if k == 1:
                        del powers[name]
                    key = tuple(sorted(powers.items()))
                    out[key] = out.get(key, 0) + k * x
            return out
        return Letter(top=_plus(_times(d(self.top), self.bottom), _times(self.top, d(self.bottom)), -1), bottom=_times(self.bottom, self.bottom))


# --------------------------------------------------------------------------------------------- curvature at a point

class Jet:
    """a function near a point, known up to second order in the small steps a (first coordinate that matters) and b (the second):
    coefficients of 1, a, b, a^2, a b, b^2"""
    __slots__ = ("c",)

    def __init__(self, *c):
        self.c = tuple(Fraction(x) for x in c) + (Fraction(0),) * (6 - len(c))

    @staticmethod
    def of(x):
        return x if isinstance(x, Jet) else Jet(x)

    def __add__(self, o):
        o = Jet.of(o)
        return Jet(*(x + y for x, y in zip(self.c, o.c)))
    __radd__ = __add__

    def __neg__(self):
        return Jet(*(-x for x in self.c))

    def __sub__(self, o):
        return self + (-Jet.of(o))

    def __rsub__(self, o):
        return Jet.of(o) - self

    def __mul__(self, o):
        p, q = self.c, Jet.of(o).c
        return Jet(p[0] * q[0], p[0] * q[1] + p[1] * q[0], p[0] * q[2] + p[2] * q[0], p[0] * q[3] + p[1] * q[1] + p[3] * q[0],
                   p[0] * q[4] + p[1] * q[2] + p[2] * q[1] + p[4] * q[0], p[0] * q[5] + p[2] * q[2] + p[5] * q[0])
    __rmul__ = __mul__

    def __truediv__(self, o):
        q = Jet.of(o).c
        if q[0] == 0:
            raise ZeroDivisionError("division by zero")
        h = Jet(0, *q[1:]) * Fraction(-1, 1) * (1 / q[0])
        return self * (1 / q[0]) * (1 + h + h * h)

    def __rtruediv__(self, o):
        return Jet.of(o) / self

    def __pow__(self, n):
        r = Jet(1)
        for _ in range(abs(n)):
            r = r * self
        return r if n >= 0 else 1 / r

    def step(self, k):
        """the derivative in the first (k = 1) or second (k = 2) coordinate, up to first order"""
        c = self.c
        return Jet(c[1], 2 * c[3], c[4]) if k == 1 else Jet(c[2], c[4], 2 * c[5])


def curvature(g):
    """Ricci tensor (4 by 4) and squared Riemann tensor at the point, for a diagonal metric g of four jets. The coordinates are
    (t, x1, x2, x3); the metric depends on x1 and x2 only. Everything is worked out from the Christoffel symbols."""
    n, zero = range(4), Jet(0)
    slope = lambda f, k: f.step(k) if k in (1, 2) else zero
    G = [[[zero] * 4 for _ in n] for _ in n]                    # G[a][b][c], upper index first
    for a in n:
        for b in n:
            for c in n:
                s = (slope(g[a], c) if a == b else zero) + (slope(g[a], b) if a == c else zero) - (slope(g[b], a) if b == c else zero)
                G[a][b][c] = s / (2 * g[a])

    def riemann(a, b, c, d):                                    # R^a_bcd
        s = slope(G[a][b][d], c) - slope(G[a][b][c], d)
        for e in n:
            s = s + G[a][c][e] * G[e][b][d] - G[a][d][e] * G[e][b][c]
        return s.c[0]
    R = [[[[riemann(a, b, c, d) for d in n] for c in n] for b in n] for a in n]
    ricci = [[sum(R[a][b][a][d] for a in n) for d in n] for b in n]
    v = [x.c[0] for x in g]
    square = sum(R[a][b][c][d] ** 2 * v[a] / (v[b] * v[c] * v[d]) for a in n for b in n for c in n for d in n)
    return ricci, square


def exp_jet(x0):
    """exp of the first coordinate at a point where it has the rational value x0"""
    x0 = Fraction(x0)
    return Jet(x0, x0, 0, x0 / 2)


def sine_jet(sine, cosine, coordinate=2):
    """the sine of a coordinate at a point where sine and cosine are the given fractions"""
    s, c = Fraction(sine), Fraction(cosine)
    return Jet(s, 0, c, 0, 0, -s / 2) if coordinate == 2 else Jet(s, c, 0, -s / 2)


def cosine_jet(sine, cosine, coordinate=2):
    s, c = Fraction(sine), Fraction(cosine)
    return Jet(c, 0, -s, 0, 0, -c / 2) if coordinate == 2 else Jet(c, -s, 0, -c / 2)
