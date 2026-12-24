"""Reference model for "Contact Entropy and Gravity When Light Changes Direction".

Python standard library only. Units: speed of light one. A packet is a list of
complex pairs (a, b). Each pair is a light ray with energy (|a|^2+|b|^2)/2.
The main closed forms have a second, slower calculation here that does not use
them. The tests compare the two on examples.
"""
import cmath
import math
from decimal import Decimal, localcontext
from fractions import Fraction

# ---------------------------------------------------------------- rays

def momentum(row):
    a, b = complex(row[0]), complex(row[1])
    z = a * b.conjugate()
    return ((abs(a) ** 2 + abs(b) ** 2) / 2, z.real, -z.imag, (abs(a) ** 2 - abs(b) ** 2) / 2)


def dot(p, q):
    return p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3]


def total(momenta):
    return tuple(math.fsum(p[i] for p in momenta) for i in range(4))


def mix(p, rows, phase=0.0):
    """Reversible turn of two rays. The fraction p of the first new pair comes from the second."""
    x, y = math.sqrt(1 - p), math.sqrt(p) * cmath.exp(1j * phase)
    r, s = rows
    return [tuple(x * r[i] + y * s[i] for i in (0, 1)),
            tuple(-y.conjugate() * r[i] + x * s[i] for i in (0, 1))]


def apply_matrix(matrix, rows):
    return [tuple(sum(m[j] * rows[j][i] for j in range(len(rows))) for i in (0, 1)) for m in matrix]


def boost(p, axis, speed):
    n = math.sqrt(sum(x * x for x in axis))
    u = [x / n for x in axis]
    g = 1 / math.sqrt((1 - speed) * (1 + speed))
    along = sum(u[i] * p[i + 1] for i in range(3))
    shift = (g - 1) * along - g * speed * p[0]
    return (g * (p[0] - speed * along),) + tuple(p[i + 1] + shift * u[i] for i in range(3))


# ---------------------------------------------------------------- contact entropy

def shannon(values):
    return -math.fsum(x * math.log(x) for x in values if x > 0)


def binary_entropy(p):
    q = min(p, 1 - p)
    return -q * math.log(q) - (1 - q) * math.log1p(-q) if q > 0 else 0.0


def contact_table(A, B, mass2):
    return [[max(dot(p, q), 0.0) / mass2 for q in B] for p in A]


def contact_entropy(A, B, mass2):
    return shannon(x for row in contact_table(A, B, mass2) for x in row)


def exact_crossing(r, s):
    """k.k' from the two pairs, |ab'-ba'|^2/2, as an exact fraction of the given binary numbers."""
    (a, b), (c, d) = [[(Fraction(complex(x).real), Fraction(complex(x).imag)) for x in row] for row in (r, s)]
    re = a[0] * d[0] - a[1] * d[1] - b[0] * c[0] + b[1] * c[1]
    im = a[0] * d[1] + a[1] * d[0] - b[0] * c[1] - b[1] * c[0]
    return (re * re + im * im) / 2


def crossing(r, s):
    return float(exact_crossing(r, s))


def exact_momentum(row):
    """The four-momentum of a pair as exact fractions."""
    a, b = [(Fraction(complex(x).real), Fraction(complex(x).imag)) for x in row]
    aa, bb = a[0] ** 2 + a[1] ** 2, b[0] ** 2 + b[1] ** 2
    return (aa + bb) / 2, a[0] * b[0] + a[1] * b[1], a[0] * b[1] - a[1] * b[0], (aa - bb) / 2


def exact_dot(p, q):
    u, v = [[Fraction(x) for x in k] for k in (p, q)]
    return u[0] * v[0] - u[1] * v[1] - u[2] * v[2] - u[3] * v[3]


def decimal(x):
    return Decimal(x.numerator) / x.denominator


def entropy_difference(aa, ab, bb):
    """2 m^2 [2 S(A,B) - S(A,A) - S(B,B)] from tables of exact products.

    The three entropies can agree in many leading digits. The sum is therefore repeated with more
    digits until rounding can change it by no more than one part in 10^18.
    """
    m2 = sum(x for row in aa for x in row)
    terms = [(sign, x) for sign, table in ((2, aa), (-4, ab), (2, bb)) for row in table for x in row if x]
    digits = 50
    while digits <= 3200:
        with localcontext() as ctx:
            ctx.prec = digits
            parts = [sign * decimal(x) * decimal(x / m2).ln() for sign, x in terms]
            value, largest = sum(parts), max(abs(y) for y in parts)
            if abs(value) > largest * len(parts) * Decimal(10) ** (18 - digits):
                return value
        digits *= 2
    raise ValueError("the three entropies agree to more than 3000 digits")


def frame_terms(A, B, m2):
    """Sky average minus entropy formula for packets with unequal totals, as a list of terms.

    With d the difference of the totals, the proof of Theorem 4 leaves exactly
    d_E^2 + |d_p|^2/3 - 4 sum_i (+-) (k_i.d) log(E_i/m) - 2 log2 d.d. Every term vanishes for equal totals.
    """
    d = [sum(q[i] for q in B) - sum(p[i] for p in A) for i in range(4)]
    if not any(d):
        return [Decimal(0)]
    out = [decimal(d[0] ** 2), decimal(sum(x * x for x in d[1:]) / 3), -2 * Decimal(2).ln() * decimal(exact_dot(d, d))]
    return out + [-2 * sign * decimal(exact_dot(k, d)) * decimal(k[0] ** 2 / m2).ln() for sign, X in ((-1, A), (1, B)) for k in X if k[0]]


def answer(value, doubt):
    """The result as a float, or no result. It must be positive and exceed the doubt by a factor of a million."""
    if value <= 0 or doubt > value / 10 ** 6:
        raise ValueError(f"the totals do not agree well enough for this change: result {value:.3g}, possible error {doubt:.1g}")
    out = float(value)
    if not 0 < out < math.inf or abs(Decimal(out) - value) > value / 10 ** 12:
        raise ValueError("the result is outside the range of double precision")
    return out


def gamma_three_entropies(A, B):
    """The entropy formula exactly as printed in the paper, term by term, in ordinary double precision."""
    P = total(A)
    m2 = dot(P, P)
    return 2 * m2 * (2 * contact_entropy(A, B, m2) - contact_entropy(A, A, m2) - contact_entropy(B, B, m2))


def gamma_from_pairs(rows_a, rows_b):
    """The entropy formula from the complex pairs, for small changes.

    The pairs are read as exact binary numbers and every Lorentz product is an exact fraction. If the
    totals differ, the function computes how far the formula then is from the sky average, and
    refuses when the terms of that difference add up to more than a millionth of the result.
    """
    aa, ab, bb = [[[exact_crossing(r, s) for s in Y] for r in X] for X, Y in ((rows_a, rows_a), (rows_a, rows_b), (rows_b, rows_b))]
    m2 = sum(map(sum, aa))
    if not m2:
        raise ValueError("the common total must be timelike")
    if same_sky_pairs(rows_a, rows_b):
        return 0.0
    terms = frame_terms([exact_momentum(x) for x in rows_a], [exact_momentum(x) for x in rows_b], m2)
    return answer(entropy_difference(aa, ab, bb), sum(map(abs, terms)))


def balance_defect(A, B):
    P, Q = total(A), total(B)
    return max(abs(x - y) for x, y in zip(P, Q))


def gamma_entropy(A, B):
    """The entropy formula from four-momenta, for changes that are not tiny.

    Four-momenta are rounded already. Each product can be off by about 2^-50 E E', and so can the
    totals. The function adds the effect of this to the terms for unequal totals and refuses when the
    sum exceeds a millionth of the result. It also refuses totals that are nearly light-like.
    """
    A, B = [[tuple(map(Fraction, p)) for p in X if p[0]] for X in (A, B)]
    tables = [[[Fraction(0) if X is Y and i == j else max(exact_dot(p, q), Fraction(0)) for j, q in enumerate(Y)] for i, p in enumerate(X)]
              for X, Y in ((A, A), (A, B), (B, B))]
    m2, energy = sum(map(sum, tables[0])), sum(p[0] for p in A)
    if m2 <= energy ** 2 / 10 ** 9:
        raise ValueError("the common total must be timelike, and not nearly light-like")
    if same_sky(A, B):
        return 0.0
    products = sum(decimal(p[0] * q[0]) * (1 + abs(decimal(x / m2).ln()) if x else 1)
                   for (X, Y), table in zip(((A, A), (A, B), (B, B)), tables) for p, row in zip(X, table) for q, x in zip(Y, row))
    totals = sum(decimal(energy * p[0]) * (1 + abs(decimal(p[0] ** 2 / m2).ln())) for p in A + B)
    return answer(entropy_difference(*tables), sum(map(abs, frame_terms(A, B, m2))) + (products + totals) / 2 ** 48)


# ---------------------------------------------------------------- the sky

def sky_kernel(c):
    """Average over all viewing directions of the product of two unit-energy rays."""
    c = max(-1.0, min(1.0, c))
    return 1 + c / 3 + (2 * (1 - c) * math.log((1 - c) / 2) if c < 1 else 0.0)


def signed(A, B):
    return [(-1, p) for p in A if p[0] > 0] + [(1, q) for q in B if q[0] > 0]


def cosine(p, q):
    return max(-1.0, min(1.0, 1 - dot(p, q) / (p[0] * q[0])))


def gamma_pairs(A, B):
    """Sky average as a double sum of the kernel. Valid also when the totals differ.

    This is the second calculation, in ordinary double precision. Its absolute error is about 1e-15
    times the square of the energy, and it refuses to report a change that small.
    """
    s = signed(A, B)
    value = math.fsum(x * y * p[0] * q[0] * sky_kernel(cosine(p, q)) for x, p in s for y, q in s)
    if abs(value) < 1e-13 * math.fsum(p[0] for _, p in s) ** 2:
        if same_sky(A, B):
            return 0.0
        raise ValueError("the change is too small for this calculation. Use gamma_from_pairs")
    return value


def legendre_nodes(n):
    xs, ws = [], []
    for i in range(n):
        x = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        for _ in range(60):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            d = n * (x * p1 - p0) / (x * x - 1)
            step = p1 / d
            x -= step
            if abs(step) < 1e-15:
                break
        xs.append(x)
        ws.append(2 / ((1 - x * x) * d * d))
    return xs, ws


def ray_signal(n, b, e, a):
    """Two-component reading of a unit-energy ray along a, seen from direction n."""
    if tuple(n) == tuple(a):
        return 0j
    x = n[0] * a[0] + n[1] * a[1] + n[2] * a[2]
    w = complex(b[0] * a[0] + b[1] * a[1] + b[2] * a[2], e[0] * a[0] + e[1] * a[1] + e[2] * a[2])
    size = w.real ** 2 + w.imag ** 2
    # w^2/(1-x) written without a small denominator, since |w|^2 = 1 - x^2.
    return (1 + x) * w * w / size if size else 0j


def frame(z, f):
    s = math.sqrt(1 - z * z)
    cf, sf = math.cos(f), math.sin(f)
    return (s * cf, s * sf, z), (z * cf, z * sf, -s), (-sf, cf, 0.0)


def gamma_sky(A, B, heights=120, turns=240):
    """Direct quadrature of |signal change|^2 over viewing directions."""
    s = [(x * p[0], tuple(v / p[0] for v in p[1:])) for x, p in signed(A, B)]
    xs, ws = legendre_nodes(heights)
    parts = []
    for z, w in zip(xs, ws):
        ring = 0.0
        for j in range(turns):
            n, b, e = frame(z, 2 * math.pi * (j + 0.5) / turns)
            ring += abs(sum(x * ray_signal(n, b, e, a) for x, a in s)) ** 2
        parts.append(w / 2 * ring / turns)
    return math.fsum(parts)


def kernel_by_rings(c, steps=4000):
    """The kernel from ring averages of the raw signal formula, without its closed form."""
    out = []
    xs, ws = legendre_nodes(48)
    for lo, hi in ((-1.0, c), (c, 1.0)):
        if hi - lo < 1e-15:
            continue
        for x, w in zip(xs, ws):
            z = (lo + hi) / 2 + (hi - lo) / 2 * x
            r = math.sqrt(max(0.0, (1 - z * z) * (1 - c * c)))
            # trapezoid on a periodic integrand. More points close to the coincident ring.
            k = max(64, min(steps, int(40 * r / max(abs(z - c), 1e-9)) + 64))
            m = 0.0
            for j in range(k):
                y = z * c + r * math.cos(2 * math.pi * (j + 0.5) / k)
                m += 2 * (c - z * y) ** 2 / ((1 - z * z) * (1 - y)) - (1 + y)
            out.append(w * (hi - lo) / 2 * (1 + z) / 2 * m / k)
    return math.fsum(out)


# ---------------------------------------------------------------- powers of the direction

def moment_distance(A, B, n):
    """Squared length of the change of sum_i E_i v_i^(tensor n), v=(1,a)/sqrt 2."""
    s = signed(A, B)
    return math.fsum(x * y * p[0] * q[0] * ((1 + cosine(p, q)) / 2) ** n for x, p in s for y, q in s)


def moment_array_distance(A, B, n):
    """The same length by writing out all 4^n entries."""
    def reading(X):
        out = [0.0] * 4 ** n
        for p in X:
            if p[0] <= 0:
                continue
            v = [x / (p[0] * math.sqrt(2)) for x in p]
            for idx in range(4 ** n):
                t, k = p[0], idx
                for _ in range(n):
                    t *= v[k % 4]
                    k //= 4
                out[idx] += t
        return out
    return math.fsum((x - y) ** 2 for x, y in zip(reading(A), reading(B)))


def gamma_moments(A, B, top):
    """Partial sum in double precision, for comparison with changes that are not tiny."""
    return 4 * math.fsum(moment_distance(A, B, n) / (n * (n - 1)) for n in range(2, top + 1))


def same_direction(p, q):
    """Exact test on the given binary numbers: the cross product is zero and the directions are not opposite."""
    u, v = [[Fraction(x) for x in k[1:]] for k in (p, q)]
    return all(u[i] * v[j] == u[j] * v[i] for i, j in ((0, 1), (1, 2), (2, 0))) and sum(x * y for x, y in zip(u, v)) > 0


def net_directions(A, B):
    """Distinct directions with their exact net energy. Directions are merged only when they agree exactly."""
    groups = []
    for x, p in signed(A, B):
        for g in groups:
            if same_direction(p, g[0]):
                g[1] += x * Fraction(p[0])
                break
        else:
            groups.append([p, x * Fraction(p[0])])
    return groups


def same_ray(r, s):
    """Exact test on two complex pairs: the determinant is zero, so the directions agree."""
    return exact_crossing(r, s) == 0


def pair_energy(r):
    return sum(Fraction(y) ** 2 for x in r for y in (complex(x).real, complex(x).imag)) / 2


def same_sky(A, B):
    """True when the two packets send exactly the same energy in every direction."""
    return all(d == 0 for _, d in net_directions(A, B))


def same_sky_pairs(rows_a, rows_b):
    """The same question for complex pairs."""
    left = [(-pair_energy(r), r) for r in rows_a if any(r)] + [(pair_energy(r), r) for r in rows_b if any(r)]
    return all(sum(x for x, s in left if same_ray(r, s)) == 0 for _, r in left)


def direction_energy_square(A, B):
    """Sum over distinct directions of the squared net energy. It fixes the tail of the series."""
    return float(sum(d * d for _, d in net_directions(A, B)))


def tail_error_bound(A, B, top):
    """Largest possible error of 4 Sigma/top as the sum of all terms beyond degree top, up to rounding.

    Any two directions that differ at all count as different, so close pairs make the bound large, not zero.
    """
    g = [(p, float(x)) for p, x in net_directions(A, B)]
    return 4 / top * math.fsum(abs(x * y) * (1 - dot(p, q) / (2 * p[0] * q[0])) ** (top + 1)
                               for i, (p, x) in enumerate(g) for j, (q, y) in enumerate(g) if i != j)


# ---------------------------------------------------------------- which comparisons ignore motion

SHAPES = {
    "t log t": lambda t: t * math.log(t) if t > 0 else 0.0,
    "t^2": lambda t: t * t,
    "sqrt t": lambda t: math.sqrt(max(t, 0.0)),
    "t log^2 t": lambda t: t * math.log(t) ** 2 if t > 0 else 0.0,
}


def comparison(F, A, B):
    s = signed(A, B)
    return math.fsum(x * y * p[0] * q[0] * F((1 - cosine(p, q)) / 2) for x, p in s for y, q in s)


# ---------------------------------------------------------------- waiting before the reversal

EXAMPLE_CONSTANT = 25 / 12 - math.log(2) / 3


def pulse(u):
    """Rate of the example change: a tent on [0,1] with unit area."""
    return max(0.0, 2 - abs(4 * u - 2)) if 0 <= u <= 1 else 0.0


def overlap(s):
    """Integral of pulse(u) pulse(u-s). A cubic spline that vanishes for |s|>=1."""
    x = abs(2 * s)
    if x >= 2:
        return 0.0
    return 2 * (2 / 3 - x * x + x ** 3 / 2 if x < 1 else (2 - x) ** 3 / 6)


def overlap_by_time(s):
    """The same integral from pulse() itself. Gauss points between the corners, where the product is quadratic."""
    corners = sorted({0.0, 0.5, 1.0, s, s + 0.5, s + 1.0})
    xs, ws = legendre_nodes(4)
    return math.fsum(w * (b - a) / 2 * pulse((a + b) / 2 + (b - a) / 2 * x) * pulse((a + b) / 2 + (b - a) / 2 * x - s)
                     for a, b in zip(corners, corners[1:]) for x, w in zip(xs, ws))


def pulse_spectrum(w):
    """Squared modulus of the Fourier transform of pulse(), by integration over time."""
    xs, ws = legendre_nodes(24)
    z = sum(q / 4 * pulse(a + (1 + x) / 4) * cmath.exp(1j * w * (a + (1 + x) / 4)) for a in (0.0, 0.5) for x, q in zip(xs, ws))
    return abs(z) ** 2


def _delay(s):
    """A delay is zero or lies between 1e-150 and 1e300. Its square must fit in double precision."""
    if not (s == 0 or 1e-150 <= s <= 1e300):
        raise ValueError("the delay must be zero or lie between 1e-150 and 1e300 pulse lengths")
    return s


def work(s):
    """Exported work of a change and its reversal after s, in units G Gamma / T.

    This is 2 [overlap(0) - overlap(s)] with the difference taken by hand, so a short delay loses no digits.
    """
    s = _delay(s)
    if s >= 1:
        return 8 / 3
    return 16 * s * s * (1 - s) if s <= 0.5 else 8 / 3 - 16 / 3 * (1 - s) ** 3


def _g4(x):
    return 0.0 if x == 0 else x ** 4 / 24 * (math.log(abs(x)) - 25 / 12)


def overlap_moment(k):
    """Integral of v^(2k) overlap(v), exactly. The transform of the overlap is (sinh(t/4)/(t/4))^4."""
    return Fraction(32) * (1 - Fraction(4, 2 ** (2 * k + 4))) / ((2 * k + 1) * (2 * k + 2) * (2 * k + 3) * (2 * k + 4))


def log_potential(s):
    """Integral of overlap(v) log|s-v| dv.

    Up to s=2 the spline is summed as it stands. It loses digits as s grows, so beyond s=2 the
    logarithm is expanded in powers of v/s. The 30 terms leave less than 1e-20 out. The tests compare
    distance with distance_reference to see the rounding as well.
    """
    s = abs(s)
    if s > 2:
        return math.log(s) - math.fsum(float(overlap_moment(k)) / (2 * k) * s ** (-2 * k) for k in range(1, 31))
    x = 2 * s
    return math.fsum((1, -4, 6, -4, 1)[j] * _g4(x + 2 - j) for j in range(5)) - math.log(2)


def distance(s):
    """Mean number of quanta separating the completed trial from no trial, units G Gamma / hbar.

    This is 2/pi times log_potential(s) - log_potential(0). For s up to 1/4 the two nearly agree, so
    their difference is expanded in x = 2s. The terms left out are below 1e-20 of the result.
    """
    s = _delay(s)
    if s == 0:
        return 0.0
    if s > 0.25:
        return 2 / math.pi * (log_potential(s) - (4 / 3 * math.log(2) - 25 / 12 - math.log(2)))
    y = 4 * s * s
    rest = math.fsum((8 - 2.0 ** (5 - 2 * k)) * y ** (k - 1) / math.prod(range(2 * k - 4, 2 * k + 1)) for k in range(3, 31))
    return 2 / math.pi * y * (2 * math.log(2) + y * (math.log(2 * s) / 4 - 25 / 48 + math.log(2) / 12) + rest)


def distance_reference(s, digits=90):
    """The same number from the spline formula with 90 digits, enough to absorb the loss up to s=1e9."""
    with localcontext() as ctx:
        ctx.prec = digits

        def potential(s):
            x, out = 2 * abs(Decimal(s)), Decimal(0)
            for j, c in enumerate((1, -4, 6, -4, 1)):
                y = abs(x + 2 - j)
                out += c * y ** 4 / 24 * (y.ln() - Decimal(25) / 12) if y else 0
            return out - Decimal(2).ln()
        pi = Decimal("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798")
        return float(2 / pi * (potential(s) - potential(0)))


def _by_frequency(f, s, top, per_unit):
    """Gauss quadrature on [0, top] with at least per_unit panels per unit and 1.5 radians of phase per panel."""
    xs, ws = legendre_nodes(12)
    n = math.ceil(top * max(per_unit, abs(s) / 1.5))
    h = top / n
    return math.fsum(w * h / 2 * f(h * (i + (1 + x) / 2)) for i in range(n) for x, w in zip(xs, ws))


def distance_by_frequency(s, top=400.0, per_unit=4):
    """The number from its frequency integral, with (sin x / x)^4 at x = w/4. The part above top is below 82/top^4."""
    return 2 / math.pi * _by_frequency(lambda w: 2 * math.sin(w * s / 2) ** 2 / w * (math.sin(w / 4) / (w / 4)) ** 4, s, top, per_unit)


def work_by_frequency(s, top=400.0, per_unit=4):
    """The exported work from the same spectrum with one more power of the frequency."""
    return 2 / math.pi * _by_frequency(lambda w: 2 * math.sin(w * s / 2) ** 2 * (math.sin(w / 4) / (w / 4)) ** 4, s, top, per_unit)


# ---------------------------------------------------------------- a source that turns light around

def legendre_list(x, top):
    p = [1.0, x]
    for k in range(2, top + 1):
        p.append(((2 * k - 1) * x * p[-1] - (k - 1) * p[-2]) / k)
    return p


def cone_coefficient(cosine_edge, top):
    """Legendre coefficients of directions spread evenly over a cone around one axis."""
    P = legendre_list(cosine_edge, top + 1)
    return [1.0] + [(P[l - 1] - P[l + 1]) / ((2 * l + 1) * (1 - cosine_edge)) for l in range(1, top + 1)]


def _half_angle(alpha_degrees):
    if not (alpha_degrees == 0 or 1e-150 <= alpha_degrees <= 90):
        raise ValueError("an axis has no sign, so the half-angle of its cone is zero or lies between 1e-150 and 90 degrees")
    # the sine of the angle that is left keeps its digits near 90 degrees
    return math.cos(math.radians(alpha_degrees)) if alpha_degrees < 45 else math.sin(math.radians(90 - alpha_degrees))


def turning_price(alpha_degrees):
    """Sky price of light sent out and pulled back by tension, units M^2/D, axis spread evenly over a cone."""
    c = _half_angle(alpha_degrees)
    if alpha_degrees == 0:
        return math.inf
    if alpha_degrees < 60:
        # log((1+c)/(1-c)) = 2 log cot(alpha/2)
        return -2 * (1 + c) ** 2 * math.log(math.tan(math.radians(alpha_degrees) / 2)) - 2 * c
    # The price vanishes like 4 c^2. Write L = atanh c. Then it is 2 [(2c + c^2) L + (L - c)], with L - c from its series.
    return 2 * ((2 * c + c * c) * math.atanh(c) + math.fsum(c ** (2 * k + 1) / (2 * k + 1) for k in range(1, 31)))


def turning_price_multipoles(alpha_degrees, top=None):
    """The same price from its series in even multipoles. For half-angles from 0.1 degree, and zero."""
    c = _half_angle(alpha_degrees)
    if alpha_degrees == 0:
        return math.inf
    if alpha_degrees < 0.1:
        raise ValueError("the series is meant for half-angles of 0.1 degree and more")
    top = top or max(400, int(12000 / alpha_degrees))
    r = cone_coefficient(c, top)
    return 8 * math.fsum((2 * l + 1) / ((l - 1) * (l + 2)) * r[l] ** 2 for l in range(2, top + 1, 2))


def beam_price(resolution):
    """One axis only, leaving out viewing directions within 1-|z| < resolution of the beam."""
    e = resolution
    return 4 * (math.log((2 - e) / e) + 2 * (1 - e) / (2 - e))


def beam_partial(top):
    """The single-axis multipole sum through degree top. It grows without bound."""
    return 8 * math.fsum((2 * l + 1) / ((l - 1) * (l + 2)) for l in range(2, top + 1, 2))


def turning_signal(u, z):
    """Aligned reading of the single-axis history, M=D=1, view cosine z."""
    z = abs(z)
    return 1 - 4 * min(u, 1 - u, (1 - z) / 2) / ((1 - z) * (1 + z))


def turning_signal_from_source(u, z, strip=True):
    """The same reading assembled from the two light tips and the tension along the light cut."""
    z = abs(z)
    right = u / (1 - z) if u <= (1 - z) / 2 else (1 - u) / (1 + z)
    left = u / (1 + z) if u <= (1 + z) / 2 else (1 - u) / (1 - z)
    r_out, l_out = u <= (1 - z) / 2, u <= (1 + z) / 2
    tips = (0.5 - right) / (1 - z if r_out else 1 + z) + (0.5 - left) / (1 + z if l_out else 1 - z)
    return (1 - z) * (1 + z) * (tips - (right + left if strip else 0.0))


def tension_balance(psi, slope_t, slope_x, b, strip=True, n=40):
    """Conservation of the tension history, M=D=1, for a test function psi(t,x) and a constant covector b=(b0,bp).

    Returns the integral over the source and the boundary value psi(1,0) b0 - psi(0,0) b0.
    """
    xs, ws = legendre_nodes(n)
    out = []
    for lo in (0.0, 0.5):
        for x, w in zip(xs, ws):
            t = lo + (1 + x) / 4
            r, v = min(t, 1 - t), 1 if t < 0.5 else -1
            for side in (1, -1):
                out.append(w / 4 * (0.5 - r) * (slope_t(t, side * r) + side * v * slope_x(t, side * r)) * (b[0] + side * v * b[1]))
            if strip:
                out += [w / 4 * q * r * (slope_t(t, r * y) * b[0] - slope_x(t, r * y) * b[1]) for y, q in zip(xs, ws)]
    return math.fsum(out), (psi(1, 0) - psi(0, 0)) * b[0]


def turning_price_direct(alpha_degrees, nz=60, nx=1500):
    """Quadrature over view direction and delay. The bearing integral is elementary. No multipoles. From 1 degree."""
    if not 1 <= alpha_degrees <= 90:
        raise ValueError("this quadrature is meant for half-angles from 1 to 90 degrees")
    edge = _half_angle(alpha_degrees)
    xs, ws = legendre_nodes(nz)

    def ring(z, s, x):
        # integral of cos(2 bearing) over the part of the ring at height x inside the cone
        r = math.sqrt(1 - x * x)
        k = (edge - z * x) / (s * r)
        return 2 * k * math.sqrt(1 - k * k) / (1 - x * x) if -1 < k < 1 else 0.0

    out = []
    # split the range of viewing angles at the edge of the cone
    angle = math.radians(alpha_degrees)
    for lo, hi in ((0.0, angle), (angle, math.pi / 2)):
        for q, w in zip(xs, ws):
            t = (lo + hi) / 2 + (hi - lo) / 2 * q
            z, s = math.cos(t), math.sin(t)
            run = acc = 0.0
            for j in range(nx):
                x = (j + 0.5) / nx
                step = (ring(z, s, x) + ring(z, s, -x)) / nx
                acc += (run + step / 2) ** 2 / nx
                run += step
            out.append(w * (hi - lo) / 2 * s * acc)
    return 16 * math.fsum(out) / (2 * math.pi * (1 - edge)) ** 2


# ---------------------------------------------------------------- what may be left after one return

def largest_survivor(total_energy, beam_energies):
    """The subtraction in Corollary 14. The theorem behind it is proved in the paper and is not tested here."""
    beams = [float(b) for b in beam_energies]
    if not 0 <= total_energy < math.inf or not all(0 <= b < math.inf for b in beams):
        raise ValueError("energies are finite and not negative")
    if math.fsum(beams) > total_energy * (1 + 1e-12):
        raise ValueError("beam energy exceeds the launch")
    return max(0.0, math.fsum([total_energy, *(-b for b in beams)]))


# ---------------------------------------------------------------- comparison with laboratory units

NEWTON = 6.67430e-11
HBAR = 1.054571817e-34
LIGHT = 299792458.0


def planck_energy():
    return math.sqrt(HBAR * LIGHT ** 5 / NEWTON)


def quanta_per_efold(energy_joule, p):
    """2 G Gamma/(pi hbar) with G=G_N/c^5 and Gamma=4 E^2 h(p)."""
    return 8 / math.pi * binary_entropy(p) * (energy_joule / planck_energy()) ** 2
