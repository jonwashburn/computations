"""Certified evaluation of the optimal contrast curve.

Interval endpoints are neighboring decimals. A root is accepted only with
strict signs at both ends, and a printed digit only if both ends round to it.
"""
from decimal import Decimal as D, ROUND_HALF_EVEN, localcontext
from functools import lru_cache

PRECISION = 40


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = D(lo)
        self.hi = D(lo) if hi is None else D(hi)
        if not self.lo <= self.hi:
            raise ValueError("reversed interval")

    @staticmethod
    def of(x):
        if isinstance(x, float):
            raise TypeError("exact decimal inputs only")
        return x if isinstance(x, I) else I(x)

    @staticmethod
    def out(lo, hi):
        return I(lo.next_minus(), hi.next_plus())

    def __neg__(self):
        return I(self.hi.copy_negate(), self.lo.copy_negate())

    def __add__(self, o):
        o = I.of(o)
        return I.out(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __sub__(self, o):
        return self + (-I.of(o))

    def __rsub__(self, o):
        return I.of(o) + (-self)

    def __mul__(self, o):
        o = I.of(o)
        v = [x * y for x in (self.lo, self.hi) for y in (o.lo, o.hi)]
        return I.out(min(v), max(v))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = I.of(o)
        if o.lo <= 0 <= o.hi:
            raise ZeroDivisionError("divisor contains zero")
        return self * I.out(1 / o.hi, 1 / o.lo)

    def exp(self):
        return I.out(self.lo.exp(), self.hi.exp())

    def ln(self):
        if self.lo <= 0:
            raise ValueError("logarithm outside its domain")
        return I.out(self.lo.ln(), self.hi.ln())

    def sign(self):
        if self.lo > 0:
            return 1
        if self.hi < 0:
            return -1
        raise ArithmeticError("sign not certified at this precision")

    def show(self, places):
        a, b = (format(v, ".%df" % places) for v in (self.lo, self.hi))
        if a != b:
            raise ArithmeticError("interval straddles a rounding boundary")
        return a


def bracket(f, left, right, tol):
    s = f(left).sign()
    if f(right).sign() != -s:
        raise ArithmeticError("root not bracketed")
    while right - left > tol:
        mid = (left + right) / 2
        if f(mid).sign() == s:
            left = mid
        else:
            right = mid
    return I(left, right)


def parts(a, k):
    a, k = I.of(a), I.of(k)
    z = (-k).exp()
    return a, k, z, k * z / a


def turning(a, k):
    a, k, z, u = parts(a, k)
    return (k - 1) * (1 + z / a) - 1 - a * (-u).exp()


def contrast(a, k):
    a, k, z, u = parts(a, k)
    return ((a + u.exp()) / (a + z)).ln()


@lru_cache(maxsize=None)
def peak(a):
    a = D(a)
    k = bracket(lambda x: turning(a, x), D(1), 2 + a, D("1e-20"))
    return k, k / a, contrast(a, k)


def table():
    rows = []
    for a in ("0.25", "0.50", "0.75", "1.00", "1.25", "1.50", "2.00"):
        k, t, x = peak(a)
        rows.append([a, k.show(6), t.show(6), x.show(6), (-x).exp().show(6)])
    return rows


def critical():
    ln2 = I(2).ln()
    a = bracket(lambda v: peak(v)[2] - ln2, D("0.5"), D(2), D("1e-12"))
    return a.show(9), (a * 2 / 3).show(9)


def figure_points():
    """The solid line at a=1, t = 1.5 to 7.0, and the best value at each t."""
    k, _, best = peak("1")
    solid, flat = [], []
    for j in range(15, 71):
        t = D(j) / 10
        raw = contrast(1, t)
        solid.append([str(t.normalize()) if t != t.to_integral() else str(int(t)),
                      (-raw).exp().show(7)])
        flat.append((-(best if k.hi < t else raw)).exp().show(7))
    return solid, flat


def evaluate():
    with localcontext() as ctx:
        ctx.prec, ctx.rounding = PRECISION, ROUND_HALF_EVEN
        a, y = critical()
        solid, flat = figure_points()
        return {"table": table(), "a_half": a, "y_half": y,
                "figure": solid, "figure_best": flat}
