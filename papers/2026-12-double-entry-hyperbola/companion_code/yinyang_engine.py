"""The complex yin-yang hyperbola: one shared cost, one directed skew, and the places in physics where the pair appears.

For a ratio z, a complex number that is not zero,

    J(z) = (z + 1/z)/2 - 1        the yin half: the cost, the same from both sides, J(1/z) = J(z)
    W(z) = (z - 1/z)/2            the yang half: the skew, it changes sign with the side, W(1/z) = -W(z)

and always (1 + J)^2 - W^2 = 1. This is cosh^2 - sinh^2 = 1 for z = exp(zeta). The map z -> 1 + J is Joukowski's.

The formulas above subtract numbers that are nearly equal when z is near 1. Everything here uses the same functions written as

    J = (z - 1)^2 / (2 z),     J + 2 = (z + 1)^2 / (2 z),     W = (z - 1)(z + 1) / (2 z),

which lose nothing. The functions take fractions, complex fractions (class Q), floats, mpmath numbers and letters (class Letter)
alike: a fraction goes in, the exact fraction comes out, and with letters an identity is checked for every value at once.
"""
from __future__ import annotations

from fractions import Fraction

from mpmath import mp, mpc, mpf

from exact_algebra import Letter, Q, cosine_jet, exp_jet, sine_jet

__version__ = "1.0.0"
mp.dps = 50
KINDS = ("turn", "boost", "trade")


# --------------------------------------------------------------------------------------------- exact numbers

def is_exact(x):
    return isinstance(x, (int, Fraction, Q)) and not isinstance(x, bool)


def high(x):
    """the same number with 50 digits"""
    if isinstance(x, Q):
        return mpc(mpf(x.re.numerator) / x.re.denominator, mpf(x.im.numerator) / x.im.denominator)
    if isinstance(x, Fraction):
        return mpf(x.numerator) / x.denominator
    return mpc(x) if isinstance(x, complex) else mpf(x) if isinstance(x, (int, float, str)) else x


def conj(x):
    if isinstance(x, Q):
        return x.conj()
    return x if isinstance(x, (int, Fraction)) else mp.conj(x)


# --------------------------------------------------------------------------------------------- the pair

def cost(z):
    """J(z), the yin half"""
    if z == 0:
        raise ValueError("the ratio must not be zero")
    if isinstance(z, int):
        z = Fraction(z)
    return (z - 1) ** 2 / (2 * z)


def skew(z):
    """W(z), the yang half"""
    if z == 0:
        raise ValueError("the ratio must not be zero")
    if isinstance(z, int):
        z = Fraction(z)
    return (z - 1) * (z + 1) / (2 * z)


def ratio(u, theta):
    """z = exp(u + i theta)"""
    return mp.exp(mpc(high(u), high(theta)))


def cost_at(u, theta):
    """J at exp(u + i theta) from real functions: 2 sinh^2(u/2) cos(theta) - 2 sin^2(theta/2) + i sinh(u) sin(theta)"""
    u, theta = high(u), high(theta)
    return mpc(2 * mp.sinh(u / 2) ** 2 * mp.cos(theta) - 2 * mp.sin(theta / 2) ** 2, mp.sinh(u) * mp.sin(theta))


def skew_at(u, theta):
    """W at exp(u + i theta) from real functions: sinh(u) cos(theta) + i cosh(u) sin(theta)"""
    u, theta = high(u), high(theta)
    return mpc(mp.sinh(u) * mp.cos(theta), mp.cosh(u) * mp.sin(theta))


def kind_of_cost(J):
    """turn, boost or trade for a real cost, middle for a complex one. The end points J = 0 and J = -2 lie on two contours; they are
    counted as turns, because their price is zero."""
    im, re = (J.im, J.re) if isinstance(J, Q) else (0, J) if isinstance(J, (int, Fraction, float, mpf)) else (J.imag, J.real)
    if im != 0:
        return "middle"
    return "boost" if re > 0 else "trade" if re < -2 else "turn"


def price(J):
    """what an exchange of real cost J has to be paid with: 0 for a turn, J for a boost, -J - 2 for a trade"""
    if kind_of_cost(J) == "middle":
        raise ValueError("only an exchange of real cost has a price")
    if isinstance(J, (Q, complex, mpc)):
        J = J.re if isinstance(J, Q) else J.real
    return max(abs(1 + J) - 1, 0 * J)


# --------------------------------------------------------------------------------------------- walks in the plane of costs

def legendre_nodes(n):
    """nodes and weights of Gauss on [-1, 1], in rising order"""
    out = []
    for k in range(n, 0, -1):
        x = mp.cos(mp.pi * (k - mpf(1) / 4) / (n + mpf(1) / 2))
        for _ in range(60):
            p0, p1 = mpf(1), x
            for j in range(2, n + 1):
                p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
            slope = n * (x * p1 - p0) / (x * x - 1)
            step = p1 / slope
            x -= step
            if abs(step) < mpf(10) ** (-mp.dps + 3):
                break
        out.append((x, 2 / ((1 - x * x) * slope ** 2)))
    return out


def walk(path, speed, start_skew, laps=1, panels=48, nodes=16, marks=0):
    """Follows W = sqrt(J (J + 2)) without a jump along the path J(t), t from 0 to 2 pi times laps, and adds up dJ/W on the way.

    path(t) is the cost, speed(t) its derivative. Of the two square roots the one closer to the last value is taken, so nothing
    is known here about z. Every step is done once in one piece and once in two halves, and it is halved again until both agree.
    A path through an end of the cut, J = 0 or J = -2, is refused: W is zero there, and the two roots cannot be told apart.
    Returns (W at the end, sum of dJ/W); with marks = n also the list of (t, J, W, sum) at n equal steps."""
    gauss, limit = legendre_nodes(nodes), mpf(10) ** (8 - mp.dps)
    J0, W = path(mpf(0)), mpc(start_skew)
    if abs(W * W - J0 * (J0 + 2)) > limit * (1 + abs(W * W)):
        raise ValueError("start_skew is not a square root of J (J + 2) at the start of the path")

    def follow(t, last):
        """the root at t that continues `last`, or None when the step is too long to tell"""
        J = path(t)
        root = mp.sqrt(J * (J + 2))
        root = -root if abs(root + last) < abs(root - last) else root
        return root if 2 * abs(root - last) < abs(root) else None

    def piece(t0, t1, W):
        half, middle, total = (t1 - t0) / 2, (t1 + t0) / 2, mpc(0)
        for x, w in gauss:
            t = middle + half * x
            W = follow(t, W)
            if W is None:
                return None
            total += w * half * speed(t) / W
        W = follow(t1, W)
        return None if W is None else (total, W)

    def step(t0, t1, W, depth=0):
        whole, t = piece(t0, t1, W), (t0 + t1) / 2
        first = piece(t0, t, W)
        second = first and piece(t, t1, first[1])
        if whole and second and abs(first[0] + second[0] - whole[0]) < limit:
            return first[0] + second[0], second[1]
        if depth == 40:
            raise ValueError("the path runs through an end of the cut, or too close to it")
        a, W = step(t0, t, W, depth + 1)
        b, W = step(t, t1, W, depth + 1)
        return a + b, W
    end, n = 2 * mp.pi * laps, marks * max(1, -(-panels // marks)) if marks else panels * laps
    total, listed = mpc(0), [(mpf(0), J0, W, mpc(0))]
    for k in range(n):
        part, W = step(end * k / n, end * (k + 1) / n, W)
        total += part
        if marks and (k + 1) % (n // marks) == 0:
            listed.append((end * (k + 1) / n, path(end * (k + 1) / n), W, total))
    return (W, total, listed) if marks else (W, total)


def ellipse(R):
    """the walk of the cost when z goes once round the circle of radius R: an ellipse with the ends 0 and -2 of the cut as foci"""
    a, b = (high(R) + 1 / high(R)) / 2, (high(R) - 1 / high(R)) / 2
    return (lambda t: mpc(a * mp.cos(t) - 1, b * mp.sin(t))), (lambda t: mpc(-a * mp.sin(t), b * mp.cos(t)))


def circle(centre, radius):
    """a circle in the plane of costs, starting on its right side"""
    c, r = high(centre), high(radius)
    return (lambda t: c + r * mp.expj(t)), (lambda t: mpc(0, 1) * r * mp.expj(t))


# --------------------------------------------------------------------------------------------- two by two tables

def times(A, B):
    return tuple(tuple(A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in (0, 1)) for i in (0, 1))


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def dagger(A):
    return tuple(tuple(conj(A[j][i]) for j in (0, 1)) for i in (0, 1))


def table_cost(A):
    """J = 2 b c / det of an exchange [[a, b], [c, d]]. For an exchange of one kind this is the J of the ratio z."""
    d = det(A)
    return 2 * A[0][1] * A[1][0] / d


def exchange(kind, z=None, amount=None, phi=0):
    """The table of a pure exchange. Turn: amount is the angle theta. Boost and trade: amount is the rapidity r. phi is the own phase
    that stands between the two entries. J = cos(theta) - 1, cosh(r) - 1, -cosh(r) - 1.

    A turn is written here with the entries sin(theta/2) exp(i phi) and -sin(theta/2) exp(-i phi), as a rotation of a spinor. The paper
    writes every exchange as D' E(zeta) D, a turn with zeta = i theta and W = i sin(theta). Its phase in that form is phi - 90 degrees.
    Boosts and trades have the same phase in both."""
    x, e = high(amount) / 2, mp.expj(high(phi))
    if kind == "turn":
        c, s = mp.cos(x), mp.sin(x)
        return ((mpc(c), s * e), (-s / e, mpc(c)))
    c, s = mp.cosh(x), mp.sinh(x)
    if kind == "boost":
        return ((mpc(c), s * e), (s / e, mpc(c)))
    if kind == "trade":
        return ((mpc(s), c * e), (c / e, mpc(s)))
    raise ValueError(f"no such kind: {kind}")


def one_after_the_other(E1, E2):
    """(1 + J1)(1 + J2), the yang term, and their sum 1 + J12, for any two exchanges, the first one first.
    The yang term is 2 (a1 b1 a2 c2 + c1 d1 b2 d2) / (det1 det2)."""
    (a1, b1), (c1, d1) = E1
    (a2, b2), (c2, d2) = E2
    yin = (1 + table_cost(E1)) * (1 + table_cost(E2))
    yang = 2 * (a1 * b1 * a2 * c2 + c1 * d1 * b2 * d2) / (det(E1) * det(E2))
    return yin, yang, 1 + table_cost(times(E2, E1))


def loop_phase(E1, E2, W1, W2):
    """exp(i loop), read off the two tables, for any two exchanges in whose tables no entry is zero; the first one comes first.

    In the paper's form D' E(zeta) D it is the ratio of the two entries of D2 D1', the units that meet in the middle. W1 and W2 are the two
    skews, each one of the two square roots of J (J + 2). The other root moves the loop by half a turn, so W1 W2 cos(loop) stays the same."""
    (a1, b1), _ = E1
    (a2, _), (c2, _) = E2
    return 4 * a1 * b1 * a2 * c2 / (det(E1) * det(E2) * W1 * W2)


def two_costs(J1, W1, J2, W2, loop):
    """1 + J12 = (1 + J1)(1 + J2) + W1 W2 cos(loop), for any two exchanges: boosts, trades, turns and those with a complex cost.
    loop is the angle, in degrees, whose phase loop_phase() reads off the two tables. For two tables of exchange() with the own phases phi1
    and phi2 it is phi1 - phi2, when a turn comes second after a boost or a trade 90 degrees more, and when it comes first 90 degrees less."""
    c = {0: 1, 90: 0, 180: -1}.get(loop) if isinstance(loop, int) else None
    return (1 + J1) * (1 + J2) + W1 * W2 * (mp.cos(mp.radians(high(loop))) if c is None else c)


def there_and_back(z, broken=None):
    """J12 of an exchange z that is taken back at once by 1/z. The law gives 0. Three ways to break it:
    loop    the mean over the loop, so the yang term is dropped
    sheets  the skew is read from the cost alone, W = +sqrt(J (J + 2)) on both sides
    mirror  only one of the two entries is counted, 1 + J = z"""
    y = 1 / z
    yin, yang = (1 + cost(z)) * (1 + cost(y)), skew(z) * skew(y)
    if broken == "loop":
        yang = 0 * yang
    elif broken == "sheets":
        yang = cost(z) * (cost(z) + 2)
    elif broken == "mirror":
        yin = z * y
    elif broken is not None:
        raise ValueError(f"no such break: {broken}")
    return yin + yang - 1


# --------------------------------------------------------------------------------------------- a closed walk of three boosts

def boost_in_plane(angle, r):
    """the boost of rapidity r in the direction `angle` of the x-y plane, acting on spinors"""
    c, s, e = mp.cosh(high(r) / 2), mp.sinh(high(r) / 2), mp.expj(high(angle))
    return ((mpc(c), s / e), (s * e, mpc(c)))


def way_home(P):
    """P = B R with a pure boost B and a rotation R. Returns (B, R). B = (H + 1)/sqrt(tr H + 2) with H = P P^dagger, det P = 1."""
    H = times(P, dagger(P))
    n = mp.sqrt((H[0][0] + H[1][1]).real + 2)
    B = tuple(tuple((H[i][j] + (1 if i == j else 0)) / n for j in (0, 1)) for i in (0, 1))
    back = ((B[1][1], -B[0][1]), (-B[1][0], B[0][0]))
    return B, times(back, P)


def turn_after_two(z1, z2, loop):
    """The turn that is left when a boost with ratio z1 is followed by one with ratio z2 and their directions stand at the angle `loop`
    to each other. With J12 the cost of both together: (2 + J12) sin(turn) = sin(loop) (W1 W2 + J1 J2 cos(loop))."""
    first, second = exchange("boost", amount=mp.log(high(z1)), phi=loop), exchange("boost", amount=mp.log(high(z2)))
    return 2 * mp.arg(way_home(times(second, first))[1][1][1])


def turn_of_closed_walk(r1, r2, order="xy"):
    """Boost along x by r1 and along y by r2 (or the other way round), then the pure boost that brings the body back to rest.
    Returns (angle of the rotation that is left, rapidity of the way home, largest entry of R R^dagger - 1).
    The entries of the tables grow like exp(r1 + r2), so that many digits are added."""
    with mp.workdps(mp.dps + 5 + int(abs(high(r1)) + abs(high(r2)))):
        X, Y = boost_in_plane(0, r1), boost_in_plane(mp.pi / 2, r2)
        P = times(Y, X) if order == "xy" else times(X, Y)
        B, R = way_home(P)
        RR = times(R, dagger(R))
        miss = max(abs(RR[i][j] - (1 if i == j else 0)) for i in (0, 1) for j in (0, 1))
        out = 2 * mp.arg(R[1][1]), 2 * mp.acosh((B[0][0] + B[1][1]).real / 2), max(miss, abs(R[0][1]), abs(R[1][0]))
    return tuple(+x for x in out)


def triangle_area_by_angles(r1, r2):
    """pi minus the three angles of the right triangle with legs r1, r2 in the space of velocities (curvature -1)"""
    r1, r2 = high(r1), high(r2)
    return mp.pi / 2 - mp.atan(mp.tanh(r1) / mp.sinh(r2)) - mp.atan(mp.tanh(r2) / mp.sinh(r1))


def triangle_area_by_sum(r1, r2):
    """the same area added up piece by piece, in polar coordinates round the right angle: integral of cosh(rho(phi)) - 1"""
    a, b = mp.tanh(high(r1)), mp.tanh(high(r2))

    def edge(phi):
        t = 1 / (mp.cos(phi) / a + mp.sin(phi) / b)          # tanh of the distance to the far side
        return 1 / mp.sqrt(1 - t * t) - 1
    return mp.quad(edge, [0, mp.pi / 4, mp.pi / 2])


# --------------------------------------------------------------------------------------------- four massless particles

def spinors(half_cos, half_sin, half_phase):
    """All momenta counted as incoming. 1 comes along +z, 2 along -z; 3 and 4 leave at the angle theta to them, with
    half_cos = cos(theta/2), half_sin = sin(theta/2), half_phase = exp(i phi/2). Each bracket still has to be multiplied by 2 E.
    Returns the lists of the two spinors; the sum of the four momenta is zero."""
    c, s, e = half_cos, half_sin, half_phase
    f = conj(e)
    left = [(1, 0), (0, 1), (c * f, s * e), (-s * f, c * e)]
    right = [(1, 0), (0, 1), (-c * e, -s * f), (s * e, -c * f)]
    return left, right


def bracket(a, b):
    return a[0] * b[1] - a[1] * b[0]


def four_point(E, half_cos, half_sin, half_phase, negative=(0, 1), names=(0, 1, 2, 3)):
    """Invariants and amplitudes of four massless particles, from their spinors.

    s = (p1+p2)^2, t = (p1+p3)^2, u = (p1+p4)^2. `negative` are the two particles of negative helicity. `names` gives the particles
    other names: with (0, 3, 1, 2) the second particle is number 3 of the list of spinors, the third is number 1, the fourth number 2.
    order_t: color-ordered gauge amplitude in the order 1 2 4 3, whose neighbours are 12, 24, 43, 31: poles in s and t.
    order_u: in the order 1 2 3 4: poles in s and u. Coupling and factors i are left out.
    gravity: the four-graviton amplitude over kappa^2, by the relation of Kawai, Lewellen and Tye, s times the two orders.
    gravity_direct: the same from the closed formula of Berends, Giele and Kuijf, which does not use the gauge amplitudes."""
    L, Rt = ([side[i] for i in names] for side in spinors(half_cos, half_sin, half_phase))
    k = 2 * E
    a = lambda i, j: k * bracket(L[i], L[j])
    b = lambda i, j: k * bracket(Rt[i], Rt[j])
    total = [sum(L[i][m] * Rt[i][n] for i in range(4)) for m in (0, 1) for n in (0, 1)]
    s, t, u = a(0, 1) * b(0, 1), a(0, 2) * b(0, 2), a(0, 3) * b(0, 3)
    i, j = negative
    top = a(i, j) ** 4
    order_u = top / (a(0, 1) * a(1, 2) * a(2, 3) * a(3, 0))
    order_t = top / (a(0, 1) * a(1, 3) * a(3, 2) * a(2, 0))
    return {"sum_of_momenta": total, "s": s, "t": t, "u": u, "order_t": order_t, "order_u": order_u, "gravity": s * order_t * order_u,
            "gravity_direct": a(i, j) ** 8 * b(0, 1) / (a(0, 1) * a(0, 2) * a(0, 3) * a(1, 2) * a(1, 3) * a(2, 3) ** 2)}


def bend_of_cost(z):
    """z^2 {J, z}, the Schwarzian derivative of the cost map: {J, z} = J'''/J' - (3/2)(J''/J')^2 with the derivatives written out"""
    if isinstance(z, int):
        z = Fraction(z)
    d1, d2, d3 = (z - 1) * (z + 1) / (2 * z ** 2), 1 / z ** 3, -3 / z ** 4
    half3 = Fraction(3, 2) if is_exact(z) or isinstance(z, Letter) else mpf(3) / 2
    return z ** 2 * (d3 / d1 - half3 * (d2 / d1) ** 2)


# --------------------------------------------------------------------------------------------- the field of a body at rest

def field(z):
    """Outside a body of mass M at rest. z is the distance on the flat map over the horizon's, u = ln z. Distances are in GM/c^2.
    Returns J, W, the clock rate N and the distance R read from areas."""
    J, W = cost(z), skew(z)
    return {"J": J, "W": W, "clock": (z - 1) / (z + 1), "distance": J + 2}


def squares(law, U):
    """N^2 and B^2 of a law, without square roots, so that fractions, letters and jets can go in"""
    if law == "no_self_action":
        return 1 - 2 * U, 1 + 2 * U
    N, B = LAWS[law](U)
    return N * N, B * B


def empty_field(N2, S2):
    """The three equations of a static field with nothing in it, for the metric N^2 c^2 dt^2 - S^2 (du^2 + dOmega^2) with u = ln z.
    N2 = N^2 and S2 = S^2 are quotients in the letter z. With ' for d/du, n = N'/N and a = S'/S the left sides are
        n' + n^2 + a n,      2 a' + n' + n^2 - a n,      1 - a' - a^2 - a n.
    They are zero where space is empty. Divided by S^2 they are, up to the sign, the entries of the Ricci tensor with one index up."""
    def d(f):
        return Letter("z") * f.slope("z")
    n, a = d(N2) / (2 * N2), d(S2) / (2 * S2)
    pull = d(n) + n * n
    return pull + a * n, 2 * d(a) + pull - a * n, 1 - d(a) - a * a - a * n


def metric_at(z, law="cost_and_skew", sine=Fraction(3, 5), cosine=Fraction(4, 5)):
    """The metric of a law near the place z, as four jets (time, u = ln z, polar angle, azimuth), in units of GM/c^2. The distance on
    the flat map is z/2, the potential U = 2/z. The polar angle has the given sine and cosine."""
    x = exp_jet(z)
    N2, B2 = squares(law, 2 / x)
    S2, s = B2 * x * x / 4, sine_jet(sine, cosine)
    return [N2, -S2, -S2, -S2 * s * s]


def metric_inside(k, sine=Fraction(3, 5), cosine=Fraction(4, 5)):
    """The same metric on the turns, z = exp(i chi) with k = tan(chi/2): time and space have changed places. Coordinates (t, chi, polar
    angle, azimuth)."""
    k = Fraction(k)
    c = cosine_jet(2 * k / (1 + k * k), (1 - k * k) / (1 + k * k), 1)
    J, s = c - 1, sine_jet(sine, cosine)
    S2 = (2 + J) ** 2
    return [J / (J + 2), S2, -S2, -S2 * s * s]


def circle_orbit(J):
    """a body that runs round on a circle at cost J: (energy over rest energy)^2 and (spin over GM m/c)^2, from N^2 = J/(J + 2) and its
    slope. The energy squared is J^2/((J + 2)(J - 1))."""
    clock2, R, slope = J / (J + 2), J + 2, 2 / (J + 2) ** 2
    spin2 = R ** 3 * slope / (2 * clock2 - R * slope)
    return clock2 * (1 + spin2 / R ** 2), spin2


def aim2(J):
    """the square of the distance at which a ray of light is aimed past the body when its closest point has the cost J: R^2/N^2"""
    return (J + 2) ** 3 / J


# laws for the field at gravitational potential U = GM/(c^2 rho), rho the distance on the flat map: (clock rate N, ruler B)
LAWS = {
    "cost_and_skew": lambda U: ((1 - U / 2) / (1 + U / 2), (1 + U / 2) ** 2),
    "clock_only": lambda U: (1 - U, 1 + 0 * U),
    "scalar": lambda U: (1 - U, 1 - U),
    "no_self_action": lambda U: (mp.sqrt(1 - 2 * U), mp.sqrt(1 + 2 * U)),
    "unequal_columns": lambda U: ((1 - 3 * U / 4) / (1 + U / 4), (1 + U / 4) ** 2),
}
SUN = {"GM": "1.32712440018e20", "R": "6.957e8", "AU": "149597870700", "c": "299792458", "mars_AU": "1.5237",
       "mercury_a": "5.7909227e10", "mercury_e": "0.20563", "mercury_days": "87.9691"}


def second_of_arc():
    return mp.pi / (180 * 3600)


def redshift(law, sun=SUN, seen_from=None):
    """what light from the Sun's surface has lost when it arrives far away, or at the distance seen_from (a key of SUN)"""
    mu = mpf(sun["GM"]) / mpf(sun["c"]) ** 2
    there = LAWS[law](mu / mpf(sun[seen_from]))[0] if seen_from else 1
    return there / LAWS[law](mu / mpf(sun["R"]))[0] - 1


def bending(law, sun=SUN):
    """the angle by which light turns that touches the Sun's edge, in radians. n = B/N is the index of the field."""
    mu, r0 = mpf(sun["GM"]) / mpf(sun["c"]) ** 2, mpf(sun["R"])

    def n(r):
        N, B = LAWS[law](mu / r)
        return B / N
    n0 = n(r0)

    def f(v):                                                  # r = r0 / (1 - v^2) takes the square root out of the turning point
        x = 1 - v * v
        m = n(r0 / x) / n0
        if m <= x:
            raise ValueError("light that comes this close is caught")
        return 2 * v / mp.sqrt((m - x) * (m + x))
    return 2 * mp.quad(f, [0, 0.5, 1], method="gauss-legendre") - mp.pi


def echo_delay(law, sun=SUN):
    """by how much a radar echo from Mars behind the Sun is late, in seconds; straight path along the Sun's edge, there and back"""
    mu, b, au = mpf(sun["GM"]) / mpf(sun["c"]) ** 2, mpf(sun["R"]), mpf(sun["AU"])

    def late(x):                                               # path length = b sinh(x)
        N, B = LAWS[law](mu / (b * mp.cosh(x)))
        return (B / N - 1) * b * mp.cosh(x)
    return 2 * mp.quad(late, mp.linspace(-mp.asinh(au / b), mp.asinh(mpf(sun["mars_AU"]) * au / b), 9)) / mpf(sun["c"])


def perihelion(law, sun=SUN):
    """how far Mercury's orbit turns in a century of 36525 days, in radians. The orbit runs between a (1 - e) and a (1 + e)."""
    mu, a, e = mpf(sun["GM"]) / mpf(sun["c"]) ** 2, mpf(sun["mercury_a"]), mpf(sun["mercury_e"])
    old, mp.dps = mp.dps, 70
    try:
        u1, u2 = 1 / (a * (1 + e)), 1 / (a * (1 - e))
        rows = []
        for w in (u1, u2):
            N, B = LAWS[law](mu * w)
            rows.append((B ** 2 / N ** 2, w * w, B ** 2))
        d = rows[1][0] * rows[0][1] - rows[0][0] * rows[1][1]
        energy2 = (rows[1][2] * rows[0][1] - rows[0][2] * rows[1][1]) / d
        spin2 = (rows[0][0] * rows[1][2] - rows[1][0] * rows[0][2]) / d

        def f(x):
            w = (u1 + u2) / 2 + (u2 - u1) / 2 * mp.sin(x)
            N, B = LAWS[law](mu * w)
            inward = B ** 2 * (energy2 / N ** 2 - 1) - spin2 * w * w
            if spin2 <= 0 or inward <= 0:
                raise ValueError("no orbit runs to and fro between these two distances")
            return mp.sqrt(spin2 * (w - u1) * (u2 - w) / inward)
        lap = 2 * mp.quad(f, [-mp.pi / 2, 0, mp.pi / 2], method="gauss-legendre", maxdegree=6)
        out = (lap - 2 * mp.pi) * 36525 / mpf(sun["mercury_days"])
    finally:
        mp.dps = old
    return +out


# --------------------------------------------------------------------------------------------- a moving body, and two histories

def moving_body(p, m=1):
    """energy, momentum, speed over c and lab time per own time of a body of mass m that was set moving at price p"""
    if p < 0:
        raise ValueError("a price is never negative")
    P2 = p * (p + 2)
    if is_exact(p):
        n, d = Fraction(P2).numerator, Fraction(P2).denominator
        rn, rd = int_root(n), int_root(d)
        P = Fraction(rn, rd) if rn is not None and rd is not None else mp.sqrt(high(P2))
    else:
        P = mp.sqrt(P2)
    return {"energy": m * (1 + p), "momentum": m * P, "speed": P / (1 + p), "lab_time": 1 + p}


def int_root(n):
    """the square root of a square number, otherwise None"""
    from math import isqrt
    r = isqrt(n)
    return r if r * r == n else None


def side_by_side(P, Q_):
    """the pairs (p, q) of two histories, after a look at whether they are histories at all"""
    if len(P) != len(Q_):
        raise ValueError("the two histories have different lengths")
    if any(p < 0 for p in P) or any(q <= 0 for q in Q_):
        raise ValueError("a share p must not be negative, a share q must be larger than zero")
    if abs(sum(P) - sum(Q_)) > 1e-12:
        raise ValueError("the shares of the two histories do not add up to the same")
    return list(zip(P, Q_))


def mean_cost(P, Q_):
    """the mean of J(p/q) under P: the sum of p J(p/q) = (p - q)^2 / (2 q). An entry p = 0 gives q/2."""
    return sum((p - q) ** 2 / (2 * q) for p, q in side_by_side(P, Q_))


def chi_square(P, Q_):
    """Pearson's distance, the sum of (p - q)^2 / q"""
    return sum((p - q) ** 2 / q for p, q in side_by_side(P, Q_))


def excess_limit(e):
    """how far D over the mean cost can be from 1 when no ratio p/q is further than e < 1 from one: e/(3 (1 - e)^2).
    D minus the mean cost is the sum of q g(p/q - 1) with g(x) = (1 + x) ln(1 + x) - x - x^2/2. Its third derivative is -1/(1 + x)^2, so
    |g(x)| <= e x^2/(6 (1 - e)^2), and the sum of q x^2 is twice the mean cost."""
    return e / (3 * (1 - e) ** 2)


def excess(P, Q_):
    """the relative entropy D(P||Q), the sum of p ln(p/q), with 50 digits"""
    return mp.fsum(high(p) * mp.log(high(p) / high(q)) for p, q in side_by_side(P, Q_) if p != 0)
