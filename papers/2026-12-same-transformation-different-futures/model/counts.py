"""Pulse counts as certified integers and long tests as exact plans.

Supplies, intensities and spending plans are exact fractions. The response
L(d) at a fixed deficit d is an interval of decimals with outward rounding. By
Eq. 40 the loss of a pulse lies between two such values. A count is returned
only when both ends of its interval give the same integer. Otherwise the
precision is raised, and an ArithmeticError follows if the last precision does
not decide it.

Two responses are available, and they are chosen by a number, not a function:
the smooth response of Eq. 9 by default, or min(log 4, kappa d^2) when a
positive fraction kappa is given. The log contrast H is log 2 by default, or
any positive fraction.
"""
from decimal import Decimal, ROUND_CEILING, ROUND_HALF_EVEN, localcontext
from fractions import Fraction as Fr

from . import engine as E
from .curve import I

PRECISIONS = (50, 100, 200, 400, 800)


class Undecided(ArithmeticError):
    pass


def certified(work, *args):
    for digits in PRECISIONS:
        with localcontext() as ctx:
            ctx.prec, ctx.rounding = digits, ROUND_HALF_EVEN
            ctx.Emax, ctx.Emin = 10 ** 15, -10 ** 15
            try:
                return work(*args)
            except Undecided:
                pass
    raise ArithmeticError("not decided at %d digits" % PRECISIONS[-1])


def interval(x):
    q = Decimal(x.numerator) / Decimal(x.denominator)
    return I.out(q, q)


def goal(H):
    if H is None:
        return I(2).ln()
    if Fr(H) <= 0:
        raise ValueError("the log contrast must be positive")
    return interval(Fr(H))


def exact(D, u, kappa):
    D, u, kappa = Fr(D), Fr(u), None if kappa is None else Fr(kappa)
    if D <= 0 or u <= 0 or (kappa is not None and kappa <= 0):
        raise ValueError("D, u and kappa must be positive")
    return D, u, kappa


def lost(d, kappa=None):
    """Enclosure of the response L(d) at the fixed deficit d."""
    d, kappa = Fr(d), exact(1, 1, kappa)[2]
    if d <= 0:
        return I(0)
    top = I(4).ln()
    if kappa is None:
        t = 2 * d
        if t >= 1:
            return top
        z = 1 / t - 1 / (1 - t)
        if z > 10 ** 6:                              # L(d) is below 10^-400000
            return I(0, Decimal("1e-400000"))
        return top / (1 + interval(z).exp())
    v = interval(kappa * d * d)
    return I(min(v.lo, top.lo), min(v.hi, top.hi))


def least_integer(x):
    a, b = (v.to_integral_value(rounding=ROUND_CEILING) for v in (x.lo, x.hi))
    if a != b:
        raise Undecided
    return int(a)


def terms():
    from decimal import getcontext
    return 2 * getcontext().prec


def remainder(D, kappa, n):
    """Bound on the sum of L(D/4^j) over j >= n, which dominates when u >= D.

    For x <= 1/4 the flat response satisfies L(x) <= 2 log(4) e^2 x < 21 x.
    The quadratic one satisfies kappa x^2 <= kappa x.
    """
    x = D * Fr(1, 4 ** n)
    if x > Fr(1, 4):
        raise Undecided
    return interval((21 if kappa is None else kappa) * x * Fr(4, 3))


def ceiling(D, u, kappa=None):
    """Enclosure of the infinite sum of the bounds in Eq. 42, for u >= D.

    The sum is an upper bound on the total loss, whatever the number of pulses.
    It is not the largest loss a test can reach. At D = 1/8, u = 1/4 the sum is
    0.09007, and the bound on the last pulse alone shows that no test loses
    more than half of that.
    """
    D, u, kappa = exact(D, u, kappa)
    if u < D:
        return None

    def work():
        total = I(0)
        for j in range(terms()):
            total = total + lost(D - u * (1 - Fr(1, 4 ** j)), kappa)
        return I(total.lo, (total + remainder(D, kappa, terms())).hi)
    return certified(work)


def pulse_floor(D, u, H=None, kappa=None, last=False):
    """Least N that Eq. 42 leaves open, or None if it excludes every N.

    This is a lower bound on the number of right pulses. It is not claimed to
    be attained. With last=True the final pulse is bounded more tightly. Its
    input is at least u/4, so during its first half the deficit is at most
    D - u/2. This can exclude a few more values of N.
    """
    D, u, kappa = exact(D, u, kappa)

    def work():
        need, n = goal(H), terms()
        total = (lost(D - u / 2, kappa) - lost(D, kappa)) / 2 if last else I(0)
        for j in range(n):
            total = total + lost(D - u * (1 - Fr(1, 4 ** j)), kappa)
            if total.lo >= need.hi:
                return j + 1
            if total.hi >= need.lo:
                raise Undecided
        if u >= D:
            if (total + remainder(D, kappa, n)).hi < need.lo:
                return None
            raise Undecided
        # Each later term lies between these two losses.
        low, high = lost(D - u, kappa), lost(D - u + u * Fr(1, 4 ** n), kappa)
        return n + least_integer((need - total) / I(low.lo, high.hi))
    return certified(work)


def long_test(V, D, u, H=None, kappa=None):
    """The word of Appendix E.3 as a list of (letters, repeats).

    The reserve t is L(D - u) rounded up to an exact fraction. The proof there
    gives the log contrast H at every supply up to V - D, and ideal final
    intensities of at least u, when d = D - u satisfies d > 3t and d + t < 3/4,
    when u <= 1, and when the whole bill fits V. Other inputs are refused. The
    plan is exact, and the bill is recomputed from the letters.
    Returns (stages, right pulses, dim intensity, repeats of the dim visit).
    """
    V, (D, u, kappa) = Fr(V), exact(D, u, kappa)
    d = D - u
    if d <= 0 or u > 1:
        raise ValueError("this construction needs u < D and u <= 1")

    def work():
        need, l = goal(H), lost(d, kappa)
        t = Fr(l.hi)
        target = V - u - Fr(3, 4) - t
        if d - 3 * t <= 0 or d + t >= Fr(3, 4) or target <= 0:
            raise ValueError("the supplies are too far apart or too small for this construction")
        J = least_integer(need / lost(d - 3 * t, kappa))
        dim = interval(t) * l / (3 * (2 * need + 1))
        h = 0
        while interval(Fr(1, 4 ** h)).lo > dim.hi:
            h += 1
        y = Fr(1, 4 ** h)
        if interval(y).hi > dim.lo:
            raise Undecided
        stages, spent, x, pulses = [], Fr(0), Fr(1), 0
        for _ in range(h):
            reps = (target - spent) // (Fr(3, 4) * x)
            stages += [("prqr", reps), ("p", 1)]
            spent += reps * Fr(3, 4) * x
            pulses += reps
            x /= 4
        lift = 0
        while y * 4 ** lift < u:
            lift += 1
        stages += [("rprqr", 1), ("qrpr", J), ("q", lift)]
        return stages, pulses + 1 + J + lift, y, J

    out = certified(work)
    if bill(out[0]) > V:
        raise ValueError("the word would cost more than V")
    return out


def bill(stages, sig=E.SEED):
    """Exact right withdrawal of a compressed word, from its letters."""
    total = Fr(0)
    for word, reps in stages:
        while reps:
            new, _, right = sig, Fr(0), Fr(0)
            for letter in word:
                new, _, right = E.step(new, Fr(0), right, letter)
            times = reps if new == sig else 1
            total, reps, sig = total - times * right, reps - times, new
    return total
