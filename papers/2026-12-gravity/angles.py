"""Four angular samples. Python standard library only. No numerical quadrature."""
from fractions import Fraction as F
from math import comb

SAMPLES = (1, 2, 3, 4)
SPINS = ("0", "1/2", "1", "3/2")
COLUMNS = ((0, 0, 0, 1), (0, 0, 1, -2), (0, 1, -4, 2), (1, -6, 9, -2))
MAXIMAL = tuple(comb(8, k) for k in (4, 3, 2, 1))


def require(test, message):
    if not test:
        raise ValueError(message)


def ratio(r):
    require(type(r) is int and 1 <= r <= 4, "sample outside certified four-point grid")
    return F(r, 1 + r)


def text(x, places):
    """Round the rational exactly, with ties to an even last digit."""
    require(type(places) is int and 1 <= places <= 100, "precision")
    x = F(x)
    scale = 10**places
    q, rem = divmod(abs(x.numerator)*scale, x.denominator)
    if 2*rem > x.denominator or (2*rem == x.denominator and q%2):
        q += 1
    sign = "-" if x < 0 and q else ""
    return f"{sign}{q//scale}.{q%scale:0{places}d}"


def poly(n):
    require(len(n) == 4, "four weights required")
    return tuple(sum(a * b for a, b in zip(n, col)) for col in zip(*COLUMNS))


def evalp(coeff, p):
    return sum(c * p**k for k, c in enumerate(coeff))


def paths(n, a, b):
    return n[0] * (a*b)**4 + sum(n[i] * ((a**(4-i)) * b**(4+i)
                                     + (b**(4-i)) * a**(4+i)) for i in (1, 2, 3))


def spin_identity():
    require(poly(MAXIMAL) == (8, -20, 16, -2), "binomial coefficients")
    # Each equality after dehomogenization has degree <= 8. Nine samples suffice.
    for n in [MAXIMAL] + list(zip(*identity(4))):
        for a in range(-4, 5):
            b = 1 - a
            require(paths(n, a, b) == a*b*evalp(poly(n), a*b), "wrong spin polynomial")
            require(a**8+b**8+paths(MAXIMAL, a, b) == 1, "state sum")


def moments(r):
    """(center, absolute error) for integrals of t**i/(r+t), i=0,...,6."""
    ratio(r)
    h = F(1, 2*r+1)
    # log((r+1)/r) = 2 atanh(h). Bound omitted terms by a geometric series.
    terms = 90
    partial = 2 * sum(h**(2*i+1) / (2*i+1) for i in range(terms))
    tail = 2 * h**(2*terms+1) / ((2*terms+1)*(1-h*h))
    out = [(partial + tail/2, tail/2)]
    for k in range(1, 7):
        c, e = out[-1]
        out.append((F(1, k) - r*c, r*e))
    return out


def column(r, coeff):
    ms = moments(r)
    y = ratio(r)
    constant = 2*(1-y)**2
    terms = [(k+j, a * comb(k, j) * (-1)**j) for k, a in enumerate(coeff)
             for j in range(k+1)]
    return (constant * sum(a * ms[i][0] for i, a in terms),
            constant * sum(abs(a) * ms[i][1] for i, a in terms))


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    require(n == 4 and all(len(row) == n for row in a), "expected 4 by 4")
    data = [list(map(F, row)) + unit for row, unit in zip(a, identity(n))]
    for i in range(n):
        k = max(range(i, n), key=lambda j: abs(data[j][i]))
        require(data[k][i] != 0, "singular matrix")
        data[i], data[k] = data[k], data[i]
        data[i] = [v / data[i][i] for v in data[i]]
        for j in range(n):
            if i != j:
                data[j] = [u - data[j][i]*v for u, v in zip(data[j], data[i])]
    require([row[:n] for row in data] == identity(n), "elimination error")
    return [row[n:] for row in data]


def infinity(a):
    return max(sum(map(abs, row)) for row in a)


def multiply(a, v):
    return [sum(b*c for b, c in zip(row, v, strict=True)) for row in a]


def grid(samples=SAMPLES):
    require(tuple(samples) == SAMPLES, "samples must be 1, 2, 3, 4 in order")
    values = [[column(r, col) for col in COLUMNS] for r in samples]
    a = [[v[0] for v in row] for row in values]
    err = infinity([[v[1] for v in row] for row in values])
    inv = inverse(a)
    gain = infinity(inv)
    alpha = gain*err
    require(alpha < 1, "inverse error bound failed")
    # Neumann series for the upper bound. The reverse bound follows by
    # applying the triangle inequality to B = A^-1 + B (A-A0) A^-1, B=A0^-1.
    lower = (infinity(a)-err)*gain/(1+alpha)
    upper = (infinity(a)+err)*gain/(1-alpha)
    cond = lower.numerator // lower.denominator
    require(cond < lower <= upper < cond+1, "ambiguous condition interval")
    require(err < F(1, 10**70), "moment bound too loose")
    require(321314930856 < gain < 321314930857, "inverse norm")
    pure = multiply(a, [-n for n in MAXIMAL])
    table = []
    for r, value in zip(samples, pure):
        y = ratio(r)
        digits = 9
        e = err*max(MAXIMAL)
        require(text(value-e, digits) == text(value+e, digits), "uncertain rounding")
        table.append([r, str(y), r*(r+1), text(value, digits)])
    require(multiply(inv, pure) == [-F(n) for n in MAXIMAL], "inverse round trip")
    for row in a:
        for val in row:
            require(text(val-err,35)==text(val+err,35),"matrix rounding")
    return table, cond, [[text(val, 35) for val in row] for row in a]


if __name__ == "__main__":
    spin_identity()
    rows, condition, _ = grid()
    print("[Calculated]", rows, condition, MAXIMAL)
