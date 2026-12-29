"""Rational computations for Sections 7 and 9."""
from fractions import Fraction as Q
from itertools import product
from math import prod

from finite import require


def cost(x):
    require(type(x) in (int, Q) and x > 0, "require a positive rational")
    return (Q(x) + Q(1, x))/2 - 1


def reading(r, x):
    require(type(r) in (int, Q) and r > 1, "gain must be rational and exceed one")
    value = cost(r*x) - cost(x)
    require(value == Q(r-1, 2)*(x-Q(1, r*x)), "signed gain")
    return value


def list_recovery():
    # Four counts from the opening example's range at the allowed endpoint.
    N, m = 6, 4
    t = Q(1, N+1)
    values = []
    for digits in product(range(N+1), repeat=m):
        u = sum(a*t**i/i for i, a in enumerate(digits, 1))
        values.append(u)
        for i, a in enumerate(digits, 1):
            scaled = u*i/t**i
            require(0 <= scaled-a <= Q(i, i+1) < 1 and scaled//1 == a, "digit recovery")
            u -= a*t**i/i
    values.sort()
    bound = t**m / (m*(m+1))
    require(min(b-a for a, b in zip(values, values[1:])) >= bound, "list gap")
    return len(values), bound


def cost_table():
    require([sum(f(i) % 5 == 0 for i in range(5))
             for f in (lambda i: i, lambda i: i*i+1)] == [1, 2], "split points")

    # Series for s^e + s^(-e) - 2 by exact inversion of s^e, where s = 1 - t.
    def coefficients(poly, length):
        inverse = [1]
        for i in range(1, length):
            inverse.append(-sum(poly[j]*inverse[i-j]
                                for j in range(1, min(i+1, len(poly)))))
        return [x+(poly[i] if i < len(poly) else 0)-2*(i == 0)
                for i, x in enumerate(inverse)]

    one = coefficients((1, -1), 4)
    pair = coefficients((1, -2, 1), 6)
    slots = max((a+n)//(n+1) for n, a in enumerate(pair))
    require(sum((1, 2, 1)) == pair[2] and slots == 2, "capacity")
    rows = []
    for name, scale, exponent in [("2J(x)", Q(2), 1), ("J(x)", Q(1), 1),
                                  ("J(x^2)/4", Q(1, 4), 2)]:
        def F(x):
            return scale * cost(Q(x)**exponent)

        # Quadratic term in scale * (cosh(exponent*t) - 1).
        kappa = scale * exponent**2
        beta = (F(4)+F(1)-4*F(2))/F(2)**2
        for x, y in [(Q(2), Q(3)), (Q(1, 3), Q(2, 5))]:
            require(F(x*y)+F(x/y) == 2*(F(x)+F(y))+beta*F(x)*F(y), "product law")
        rows.append((name, kappa, beta))
    return rows, one, pair, slots


def eta_product(degree):
    """Truncate q times the two products. Descending updates use each factor once."""
    c = [0, 1] + [0]*(degree-1)
    for stride in (6, 18):
        for d in range(stride, degree, stride):
            for i in range(degree, d, -1):
                c[i] -= c[i-d]
    return c


def nearest(y, values):
    require(type(y) in (int, Q), "exact rational reading required")
    ranked = sorted((abs(x-y), i) for i, x in enumerate(values))
    require(len(ranked) >= 2 and ranked[0][0] < ranked[1][0], "ambiguous reading")
    return ranked[0][1]


def cubic_table():
    # A separable cubic with two roots in the field would split completely.
    require(-27*(-2)**2 == -108 == 36*(-3), "cubic discriminant")
    primes = (31, 5, 7)
    coeff = eta_product(max(primes)**2)
    rows, values = [], []
    for p in primes:
        roots = [i for i in range(p) if i**3 % p == 2]
        cycles = {0: (3,), 1: (1, 2), 3: (1, 1, 1)}[len(roots)]
        trace = len(roots)-1
        sign = (-1)**(3-len(cycles))
        require((sign-pow(-3, (p-1)//2, p)) % p == 0, "quadratic character")
        require(coeff[p] == trace and coeff[p*p] == trace**2-sign, "eta coefficients")
        require(sum(d for d in cycles if 2 % d == 0)-1 == trace**2-2*sign, "power trace")
        D = prod(1-Q(1, 3)**d for d in cycles)
        y = reading(2, D)
        require((D-y)**2 == y*y+Q(1, 2) and D-y > 0, "positive inverse")
        require(reading(1/D**2, D) == 0, "uncalibrated ambiguity")
        require(D == Q(2, 3)*(1-Q(trace, 3)+Q(sign, 9)), "plane factor")
        factor = {(2, 1): "(1-T)^2", (0, -1): "1-T^2", (-1, 1): "1+T+T^2"}[trace, sign]
        rows.append((p, ",".join(map(str, roots)) or r"\varnothing",
                     "+".join(map(str, cycles)), D, y, f"({trace},{sign})", factor))
        values.append(y)
    gaps = [b-a for a, b in zip(values, values[1:])]
    for i, gap in enumerate(gaps):
        a, b = rows[i][3], rows[i+1][3]
        require(gap == (b-a)/2 * (1+1/(2*a*b)) > 0, "adjacent gap")
    radius = min(gaps)/2
    require(Q(1, 8) < radius < Q(1, 4), "binary precision")
    for i, y in enumerate(values):
        require(nearest(y-Q(1, 8), values) == nearest(y+Q(1, 8), values) == i,
                "three fractional bits")
    return rows, coeff[1:32:6], gaps, radius
