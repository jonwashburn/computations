"""Exact reference model for Dynamical Curvature from Reversible Pair Exchanges.

Pure Python standard library. Integer and rational input gives rational output wherever the paper states an identity.
Transcendental functions appear only in functions whose names end in _float.

Conventions, as in the paper: signature (+,-,-,-), R(X,Y)Z = [D_X, D_Y]Z on coordinate fields,
Ric(Y,Z) = trace of X -> R(X,Y)Z, units in which Einstein's equation reads G = T.
"""
from fractions import Fraction as Q
from itertools import permutations, product
import math
import sys

if not __debug__ or sys.flags.optimize:
    raise SystemExit("Run Python without -O or PYTHONOPTIMIZE.")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


# ---------------------------------------------------------------- complex rationals and pairs

class C:
    """A complex number with rational real and imaginary parts."""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re, self.im = Q(re), Q(im)

    @staticmethod
    def of(x):
        return x if isinstance(x, C) else C(x)

    def __add__(self, o):
        o = C.of(o)
        return C(self.re + o.re, self.im + o.im)
    __radd__ = __add__

    def __neg__(self):
        return C(-self.re, -self.im)

    def __sub__(self, o):
        return self + (-C.of(o))

    def __rsub__(self, o):
        return C.of(o) - self

    def __mul__(self, o):
        o = C.of(o)
        return C(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)
    __rmul__ = __mul__

    def __eq__(self, o):
        o = C.of(o)
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash((self.re, self.im)) if self.im else hash(self.re)

    def conj(self):
        return C(self.re, -self.im)

    def size(self):
        return self.re * self.re + self.im * self.im

    def __repr__(self):
        return f"({self.re}{'+' if self.im >= 0 else ''}{self.im}i)"


def mat(*rows):
    return tuple(tuple(C.of(x) for x in r) for r in rows)


ONE = mat((1, 0), (0, 1))


def mul(A, B):
    return tuple(tuple(sum((A[i][k] * B[k][j] for k in range(2)), C()) for j in range(2)) for i in range(2))


def add(A, B, s=1):
    return tuple(tuple(A[i][j] + C.of(s) * B[i][j] for j in range(2)) for i in range(2))


def scale(s, A):
    return tuple(tuple(C.of(s) * x for x in r) for r in A)


def dagger(A):
    return tuple(tuple(A[j][i].conj() for j in range(2)) for i in range(2))


def adj(A):
    return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def price(A):
    """Half the squared entries, less one."""
    return sum(x.size() for r in A for x in r) / 2 - 1


def inverse2(A):
    d = det(A)
    require(d.size() != 0, "the change must be invertible")
    return scale(C(d.re / d.size(), -d.im / d.size()), adj(A))


def shear(z):
    return mat((1, z), (0, 1))


def act(A, v):
    return tuple(A[i][0] * v[0] + A[i][1] * v[1] for i in range(2))


def gain(A, v):
    w = act(A, v)
    return w[0].size() + w[1].size() - v[0].size() - v[1].size()


# ---------------------------------------------------------------- four meetings

MEET = {"a": ("p", "r", 1, 0), "A": ("p", "r", -1, 0), "b": ("r", "q", 1, 1), "B": ("r", "q", -1, 1)}
"""Lower case adds, upper case undoes. a: p <- p + z r. b: r <- r + conj(z) q."""

SCHEDULES = {"forward": "abAB", "backward": "baBA", "adjacent": "aAbB"}


def run(word, state, z):
    z = C.of(z)
    s = {k: C.of(state[k]) for k in "qpr"}
    for e in word:
        out, arg, sign, bar = MEET[e]
        s[out] = s[out] + sign * (z.conj() if bar else z) * s[arg]
    return s


def slope_sign(word):
    """The integer sigma in p -> p + sigma |z|^2 q, from the order alone."""
    require(sorted(word) == sorted(MEET), "each meeting must occur exactly once")
    level, seen = 0, {}
    for e in word:
        if e == "b":
            level += 1
        elif e == "B":
            level -= 1
        else:
            seen[e] = level
    return seen["a"] - seen["A"]


def seen_by(word, account):
    return "".join(e for e in word if account in MEET[e][:2])


def all_orders():
    return ["".join(w) for w in permutations("abAB")]


# ---------------------------------------------------------------- two transverse directions, one unchanging sequence

def turn(c, s, v):
    return (c * v[0] - s * v[1], s * v[0] + c * v[1])


def kick_drift(h, K, q, p):
    """One interleaving for each direction, then a drift with the new slope. K = (a, b, c)."""
    a, b, c = K
    p2 = (p[0] - h * (a * q[0] + b * q[1]), p[1] - h * (b * q[0] + c * q[1]))
    return (q[0] + h * p2[0], q[1] + h * p2[1]), p2


def reading(q, p):
    return (q[0] * p[0] + q[1] * p[1]) * Q(1, 2)


def device_step(h, strength, c, s, q, p):
    """The unchanging laboratory sequence. The turn is by the angle whose cosine and sine are c and -s."""
    q, p = kick_drift(h, (strength, 0, -strength), q, p)
    return turn(c, -s, q), turn(c, -s, p)


def device_by_encounters(z, h, c, s, q, p):
    """The same step built from every encounter: four meetings on each axis, free flight U(h) on each (q, p), one turn.

    The first axis runs the forward order and the second the backward order. Requires strength = z^2 / h.
    """
    out = []
    for word, x, y in ((SCHEDULES["forward"], q[0], p[0]), (SCHEDULES["backward"], q[1], p[1])):
        end = run(word, {"q": x, "p": y, "r": 0}, z)
        require(end["q"] == C(x) and end["r"] == C(0), "the first and third accounts must return")
        moved = act(shear(h), (end["q"], end["p"]))
        out.append(tuple(w.re for w in moved))
    q2, p2 = zip(*out)
    return turn(c, -s, q2), turn(c, -s, p2)


def tide(strength, c2, s2):
    return (strength * c2, strength * s2, -strength * c2)


def compare_trains(h, strength, c, s, q0, p0, steps):
    """Exact check that the device, viewed in the freely turned frame, runs the rotating tide."""
    dq, dp = tuple(map(Q, q0)), tuple(map(Q, p0))
    fq, fp = dq, dp
    cn, sn = Q(1), Q(0)
    out = []
    for n in range(steps + 1):
        same = turn(cn, sn, dq) == fq and turn(cn, sn, dp) == fp
        out.append((n, same, fq, fp))
        c2, s2 = cn * cn - sn * sn, 2 * cn * sn
        fq, fp = kick_drift(h, tide(strength, c2, s2), fq, fp)
        dq, dp = device_step(h, strength, c, s, dq, dp)
        cn, sn = cn * c - sn * s, cn * s + sn * c
    return out


def ray_train_float(strength, omega, h, steps, q0, p0):
    q, p = tuple(map(float, q0)), tuple(map(float, p0))
    path = [(q, p)]
    for n in range(steps):
        t = 2 * omega * n * h
        q, p = kick_drift(h, tide(strength, math.cos(t), math.sin(t)), q, p)
        path.append((q, p))
    return path


def _expm4_float(A, t):
    n = max(0, int(math.ceil(math.log2(max(1e-300, abs(t) * max(sum(abs(x) for x in r) for r in A)) + 1e-300))) + 6)
    B = [[x * t / 2 ** n for x in r] for r in A]
    R = [[float(i == j) for j in range(4)] for i in range(4)]
    T = [r[:] for r in R]
    for k in range(1, 19):
        T = [[sum(T[i][m] * B[m][j] for m in range(4)) / k for j in range(4)] for i in range(4)]
        R = [[R[i][j] + T[i][j] for j in range(4)] for i in range(4)]
    for _ in range(n):
        R = [[sum(R[i][m] * R[m][j] for m in range(4)) for j in range(4)] for i in range(4)]
    return R


def wave_exact_float(strength, omega, u, q0, p0):
    """Solution of q'' = -K(u) q through the frame that turns with the tide, where the system is constant."""
    s, w = float(strength), float(omega)
    A = [[0, 0, 1, 0], [0, 0, 0, 1], [w * w - s, 0, 0, 2 * w], [0, w * w + s, -2 * w, 0]]
    y0 = [float(q0[0]), float(q0[1]), p0[0] + w * q0[1], p0[1] - w * q0[0]]
    E = _expm4_float(A, u) if u else [[float(i == j) for j in range(4)] for i in range(4)]
    y = [sum(E[i][j] * y0[j] for j in range(4)) for i in range(4)]
    c, sn = math.cos(w * u), math.sin(w * u)
    q = turn(c, sn, (y[0], y[1]))
    p = turn(c, sn, (y[2] - w * y[1], y[3] + w * y[0]))
    return q, p


def rest_ray_float(strength, omega, u, start):
    """Closed form of a ray released from rest at start = (x, y), for strength > 0.

    From (1,0) the ray stays in the fast mode at every turning rate. From (0,1) it is in the slow mode,
    which is trigonometric for omega^2 > strength, linear at equality and hyperbolic for omega^2 < strength.
    """
    S, w, (x, y) = float(strength), float(omega), start
    nu, gap = math.sqrt(w * w + S), w * w - S
    b = math.sqrt(abs(gap))
    # ratio is sin(b u)/b, its hyperbolic form, or u at the threshold
    ratio, co = (u, 1.0) if gap == 0 else ((math.sin(b * u) / b, math.cos(b * u)) if gap > 0 else (math.sinh(b * u) / b, math.cosh(b * u)))
    xi = (x * math.cos(nu * u) + y * w * ratio, -x * w / nu * math.sin(nu * u) + y * co)
    eta = (-x * S / nu * math.sin(nu * u), y * S * ratio)
    c, s = math.cos(w * u), math.sin(w * u)
    return turn(c, s, xi), turn(c, s, eta)


def frequencies_squared(strength, omega_squared):
    """Both squared frequencies are positive exactly when the turning beats the pull."""
    return omega_squared + strength, omega_squared - strength


# ---------------------------------------------------------------- curvature from metric components alone

class Jet:
    """Second-order Taylor data in four coordinates with exact rational entries."""
    __slots__ = ("v", "d", "h")

    def __init__(self, v, d=None, h=None):
        self.v = Q(v)
        self.d = tuple(map(Q, d)) if d else (Q(0),) * 4
        self.h = tuple(tuple(map(Q, r)) for r in h) if h else ((Q(0),) * 4,) * 4

    @staticmethod
    def var(i, value):
        return Jet(value, tuple(Q(int(i == j)) for j in range(4)))

    @staticmethod
    def of(x):
        return x if isinstance(x, Jet) else Jet(x)

    def __add__(self, o):
        o = Jet.of(o)
        return Jet(self.v + o.v, tuple(a + b for a, b in zip(self.d, o.d)),
                   tuple(tuple(a + b for a, b in zip(r, s)) for r, s in zip(self.h, o.h)))
    __radd__ = __add__

    def __mul__(self, o):
        o = Jet.of(o)
        return Jet(self.v * o.v, tuple(self.v * b + a * o.v for a, b in zip(self.d, o.d)),
                   tuple(tuple(self.v * o.h[i][j] + self.h[i][j] * o.v + self.d[i] * o.d[j] + self.d[j] * o.d[i]
                               for j in range(4)) for i in range(4)))
    __rmul__ = __mul__

    def __neg__(self):
        return self * -1

    def __sub__(self, o):
        return self + (-Jet.of(o))

    def __rsub__(self, o):
        return Jet.of(o) - self

    def compose(self, f, f1, f2):
        """The jet of a function whose value and two derivatives at this point are f, f1, f2."""
        return Jet(f, tuple(f1 * a for a in self.d),
                   tuple(tuple(f1 * self.h[i][j] + f2 * self.d[i] * self.d[j] for j in range(4)) for i in range(4)))


def inverse(M):
    n = len(M)
    A = [list(map(Q, r)) + [Q(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for i in range(n):
        k = next((r for r in range(i, n) if A[r][i] != 0), None)
        require(k is not None, "degenerate metric")
        A[i], A[k] = A[k], A[i]
        piv = A[i][i]
        A[i] = [x / piv for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0:
                f = A[r][i]
                A[r] = [x - f * y for x, y in zip(A[r], A[i])]
    return [r[n:] for r in A]


def geometry(g):
    """Connection, full curvature, Ricci, scalar and Einstein tensors from sixteen metric jets."""
    I = range(4)
    g = [[Jet.of(g[i][j]) for j in I] for i in I]
    require(all(g[i][j].v == g[j][i].v for i in I for j in I), "metric must be symmetric")
    G0 = [[g[i][j].v for j in I] for i in I]
    inv = inverse(G0)
    dinv = [[[-sum(inv[i][a] * g[a][b].d[c] * inv[b][j] for a in I for b in I) for c in I] for j in I] for i in I]
    low = [[[(g[k][i].d[j] + g[k][j].d[i] - g[i][j].d[k]) / 2 for j in I] for i in I] for k in I]
    dlow = [[[[(g[k][i].h[j][c] + g[k][j].h[i][c] - g[i][j].h[k][c]) / 2 for c in I] for j in I] for i in I] for k in I]
    Gam = [[[sum(inv[k][m] * low[m][i][j] for m in I) for j in I] for i in I] for k in I]
    dGam = [[[[sum(dinv[k][m][c] * low[m][i][j] + inv[k][m] * dlow[m][i][j][c] for m in I) for c in I]
              for j in I] for i in I] for k in I]
    # R[l][i][j][k]: component l of R(e_i, e_j) e_k
    R = [[[[dGam[l][j][k][i] - dGam[l][i][k][j]
            + sum(Gam[l][i][m] * Gam[m][j][k] - Gam[l][j][m] * Gam[m][i][k] for m in I)
            for k in I] for j in I] for i in I] for l in I]
    Ric = [[sum(R[i][i][j][k] for i in I) for k in I] for j in I]
    S = sum(inv[j][k] * Ric[j][k] for j in I for k in I)
    E = [[Ric[j][k] - S * G0[j][k] / 2 for k in I] for j in I]
    return {"g": G0, "inv": inv, "Gamma": Gam, "R": R, "Ric": Ric, "scalar": S, "G": E}


def wave_metric(K, K1, K2, point):
    """2 du dv + q.K(u)q du^2 - dx^2 - dy^2 with K and its two u-derivatives given at the point."""
    u, v, x, y = (Jet.var(i, point[i]) for i in range(4))
    a, b, c = (u.compose(k, k1, k2) for k, k1, k2 in zip(K, K1, K2))
    H = a * x * x + 2 * b * x * y + c * y * y
    return [[H, 1, 0, 0], [1, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]


def rotating_wave(strength, omega, c2, s2, point):
    """Metric jets at the event whose label u satisfies cos(2 omega u) = c2 and sin(2 omega u) = s2.

    At u = 0 these are 1 and 0. Another rational pair selects an event with u != 0, where the metric data are rational although u need not be. The first entry of
    point is not used, because the metric depends on u only through that pair and its derivatives.
    """
    require(c2 * c2 + s2 * s2 == 1, "the pair must be a cosine and a sine")
    K = tide(strength, c2, s2)
    w = 2 * Q(omega)
    K1 = (-w * strength * s2, w * strength * c2, w * strength * s2)
    K2 = tuple(-w * w * k for k in K)
    return wave_metric(K, K1, K2, point)


# ---------------------------------------------------------------- an occupied pair that sets the unit of length

def pair_state(a, d, t):
    a, d, t = C.of(a), C.of(d), Q(t)
    z = a + t * d
    return {"z": z, "m": z.size(), "ell": z.re * d.re + z.im * d.im, "E": d.size(),
            "J": a.re * d.im - a.im * d.re}


def two_sided_power(z, b, c, h):
    """Mean gain of opposite intervals h and -h on identical copies, over h squared."""
    v = (C.of(z), C.of(b))
    return (gain(shear(C.of(c) * h), v) + gain(shear(C.of(c) * -h), v)) / (2 * Q(h) ** 2)


def expanding_metric(a, d, t):
    s0 = pair_state(a, d, 0)
    T = Jet.var(0, t)
    m = s0["m"] + 2 * s0["ell"] * T + s0["E"] * T * T
    require(m.v > 0, "the metric needs a positive scale")
    return [[m if i == j == 0 else (-m if i == j else 0) for j in range(4)] for i in range(4)]


def six_streams(m, E, C0=1):
    """Stress of one opposite pair of null streams per axis, computed stream by stream.

    Each stream along N = d_t + n has affine tangent k = N/m, lowered with the metric m (1,-1,-1,-1), and stress
    C0 E/(2m) k k. The paper takes C0 = 1. That normalization is an input.
    """
    T = [[Q(0)] * 4 for _ in range(4)]
    for axis, sign in product((1, 2, 3), (1, -1)):
        N = [Q(1), Q(0), Q(0), Q(0)]
        N[axis] = Q(sign)
        k = [(m if i == 0 else -m) * (N[i] / m) for i in range(4)]
        for i, j in product(range(4), repeat=2):
            T[i][j] += Q(C0) * E / (2 * m) * k[i] * k[j]
    return T


def null_ricci(state):
    """Ric(N,N) for N = (1, unit vector), from the closed form in the paper."""
    return (4 * state["ell"] ** 2 - 2 * state["J"] ** 2) / state["m"] ** 2


# ---------------------------------------------------------------- one loop for every direction

def lor(X, Y):
    return X[0] * Y[1] + X[1] * Y[0] - X[2] * Y[2] - X[3] * Y[3]


def hermitian(X):
    return mat((X[0], C(X[2], -Q(X[3]))), (C(X[2], X[3]), 2 * Q(X[1])))


def omega_map(P, X, Y):
    a, b = lor(X, Y), lor(P, Y)
    return tuple(a * p - b * x for p, x in zip(P, X))


def loop_curvature(P, X, Y, Z):
    a = omega_map(P, X, omega_map(P, Y, Z))
    b = omega_map(P, Y, omega_map(P, X, Z))
    return tuple(i - j for i, j in zip(a, b))


def unit4(i):
    return tuple(Q(int(i == j)) for j in range(4))


def loop_ricci(P, Y, Z):
    return sum(loop_curvature(P, unit4(i), Y, Z)[i] for i in range(4))


def generator(P, X):
    return scale(Q(1, 4), add(mul(hermitian(P), adj(hermitian(X))), mul(hermitian(X), adj(hermitian(P))), -1))


def on_hermitian(X, V):
    return add(mul(X, V), mul(V, dagger(X)))


def three_steps(X, t):
    a, b, c = X[0][0], X[0][1], X[1][0]
    parts = [mat((a, a), (-a, -a)), mat((0, b - a), (0, 0)), mat((0, 0), (c + a, 0))]
    steps = [add(ONE, N, t) for N in parts]
    out = ONE
    for s in steps:
        out = mul(out, s)
    return steps, out


def square_loop(X, Y, t):
    F, G = three_steps(X, t)[1], three_steps(Y, t)[1]
    return mul(mul(F, G), mul(adj(F), adj(G)))


def loop_coefficients(X, Y, degree=12):
    """Exact coefficients of t^0, t^1, ... in the square loop, which is a polynomial of degree at most 12."""
    nodes = [Q(k - degree // 2, 7) for k in range(degree + 1)]
    inv = inverse([[t ** j for j in range(degree + 1)] for t in nodes])
    loops = [square_loop(X, Y, t) for t in nodes]
    out = []
    for j in range(degree + 1):
        M = scale(0, ONE)
        for w, L in zip(inv[j], loops):
            M = add(M, L, w)
        out.append(M)
    return out


def ray(a):
    a0, a1 = C.of(a[0]), C.of(a[1])
    m = a0.conj() * a1
    return (a0.size(), a1.size() / 2, m.re, m.im)


def overlap(a, b):
    return (C.of(a[0]) * b[1] - C.of(a[1]) * b[0]).size()


# ---------------------------------------------------------------- area with a memory

def area_history(h, power):
    """A fresh pair (0, z_i) arrives at each tick and every pair takes the same shear.

    D is the sum over pairs of half the gain on the latest tick. It is a reading of the present tick
    and is not added to the previous reading. V is h times the total arrived power |z_i|^2.
    """
    h = Q(h)
    U = shear(h)
    pairs, D, V, rows = [], Q(0), Q(0), [(Q(0), Q(0))]
    for z in power:
        pairs.append((C(0), C.of(z)))
        D = sum((gain(U, v) / 2 for v in pairs), Q(0))
        V += h * C.of(z).size()
        pairs = [act(U, v) for v in pairs]
        rows.append((D, V))
    return rows


def area_recurrence(h, E):
    h, D, V, rows = Q(h), Q(0), Q(0), [(Q(0), Q(0))]
    for e in E:
        D, V = D + h * V + h * h * e / 2, V + h * e
        rows.append((D, V))
    return rows


def crossing_metric(rootA, Au, Av, phi, psi):
    """2 A^(-1/2) du dv - A (dx^2 + dy^2) with A = rootA^2, A_uu = -phi, A_vv = -psi, A_uv = 0."""
    r = Q(rootA)
    A = r * r
    J = Jet(A, (Q(Au), Q(Av), Q(0), Q(0)),
            ((-Q(phi), Q(0), Q(0), Q(0)), (Q(0), -Q(psi), Q(0), Q(0)), (Q(0),) * 4, (Q(0),) * 4))
    L = J.compose(1 / r, -1 / (2 * r ** 3), 3 / (4 * r ** 5))
    return [[0, L, 0, 0], [L, 0, 0, 0], [0, 0, -J, 0], [0, 0, 0, -J]]


def general_factor_metric(rootA, Au, Av, phi, psi, slope):
    """2 L(A) du dv - A (dx^2 + dy^2) with A as above, where L = 1, L'(A) = slope and L''(A) = 0 at this event."""
    minus_A = crossing_metric(rootA, Au, Av, phi, psi)[2][2]
    L = (Jet.of(0) - minus_A).compose(Q(1), Q(slope), Q(0))
    return [[0, L, 0, 0], [L, 0, 0, 0], [0, 0, minus_A, 0], [0, 0, 0, minus_A]]


def taper(t):
    return max(Q(1) - Q(t), Q(0))


def taper_spent(t):
    t = Q(t)
    return t * t / 2 - t ** 3 / 6 if t <= 1 else t / 2 - Q(1, 6)
