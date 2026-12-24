"""Reference calculations for two atoms joined by a guide.

Everything uses the Python standard library. Times are the dimensionless x = J t.

Four independent pieces of physics live here.

  Line        exact amplitudes of the autonomous line, with or without a mirror
  FullHost    the whole one-excitation sector with both transitions in every mode
  Circuit     the sharp-delay network with coherent returns of both colors
  Hydrogen    relativistic one-electron energies and transverse currents

The chain integrator and the full host never call the closed forms they test.
"""

from fractions import Fraction
import math

if not __debug__:
    raise SystemExit("run without -O: the assertions are part of the calculation")

CALC = "[Calculated]"
BOUND = "[Model input / derived bound]"
ASSUMED = "[Assumed]"


def need(ok, message):
    if not ok:
        raise ValueError(message)


# ---------------------------------------------------------------- Bessel

def bessel(z, top):
    """J_0(z) ... J_top(z) by downward recurrence with the exact sum rule."""
    need(z >= 0 and top >= 0, "need z >= 0 and a nonnegative order")
    if z == 0:
        return [1.0] + [0.0] * top
    start = max(top, int(z)) + 24 + int(6 * max(z, 1.0) ** (1 / 3)) * 2
    start += start % 2
    values = [0.0] * (start + 2)
    values[start] = 1e-300
    for n in range(start, 0, -1):
        values[n - 1] = 2 * n / z * values[n] - values[n + 1]
        if abs(values[n - 1]) > 1e200:
            for i in range(n - 1, start + 1):
                values[i] *= 1e-200
    norm = values[0] + 2 * math.fsum(values[2:start + 1:2])
    return [v / norm for v in values[:top + 1]]


# ---------------------------------------------------------------- the line

class Line:
    """Exact line amplitudes at one time.

    Bessel functions come from downward recurrence started well above every order
    used, and infinite sums stop at self.reach beyond the last one needed. The tests
    compare both with an integral formula and with a longer reach.

    Atom A sits at 0, atom B at D = N + 1. A mirror of link strength kappa
    joins red cells m and m + 1 with m >= D. kappa = 1 is the open arm.
    """

    def __init__(self, x, N, kappa=1.0, m=None):
        need(x >= 0 and N >= 1 and 0 <= kappa <= 1, "need x >= 0, N >= 1, 0 <= kappa <= 1")
        self.x, self.N, self.D, self.kappa = x, N, N + 1, kappa
        self.m = self.D if m is None else m
        need(self.m >= self.D, "the mirror lies on B's outer arm")
        self.reach = int(2 * x + 12 * max(x, 1) ** (1 / 3)) + 30
        self.top = 2 * self.m + self.reach + 8
        J = bessel(2 * x, self.top + 1)
        # g_k = k J_k(2x) / x, written without the division
        self.g = [0.0] + [J[k - 1] + J[k + 1] for k in range(1, self.top + 1)]
        self.J = J

    def tail(self, k):
        """sum over j >= 0 of (-kappa^2)^j g_(k + 2j)"""
        q, total, weight = -self.kappa ** 2, 0.0, 1.0
        while k <= self.top and weight != 0.0:
            total += weight * self.g[k]
            k += 2
            weight *= q
        return total

    def amplitude(self, n):
        if n > self.m:
            return self.kappa * self.tail(n + 1)
        shift, at = (-n, 0) if n < 0 else (0, n)
        span = self.m - at
        total = math.fsum((-1) ** i * self.g[at + 1 + 2 * i + shift]
                          for i in range(span + 1) if at + 1 + 2 * i + shift <= self.top)
        total += (-1) ** (span + 1) * self.kappa ** 2 * self.tail(2 * self.m - at + 3 + shift)
        return (-1) ** shift * total

    def chance(self, n):
        return self.amplitude(n) ** 2

    def right_of(self, n):
        """probability at every position beyond n"""
        last = max(self.m, self.D) + self.reach
        return math.fsum(self.chance(j) for j in range(n + 1, last))

    def readings(self):
        D = self.D
        left = math.fsum(self.chance(-j) for j in range(1, self.reach))
        blue = math.fsum(self.chance(j) for j in range(1, D))
        return {"A3p": self.chance(0), "A2s": left, "blue": blue,
                "B3p": self.chance(D), "B2s": self.right_of(D)}


def escape_share(kappa):
    """limit of B's 2s probability with a mirror in B's arm"""
    return kappa ** 2 / (1 + kappa ** 2)


def mirror_strength(rho):
    """link strength of a mirror that returns the fraction rho of B's red light"""
    need(0 <= rho <= 1, "a returned fraction lies between 0 and 1")
    return math.sqrt((1 - rho) / (1 + rho))


def chain(x, left, right, bonds=None, step=0.02, loss=0.0, second=None, start=None):
    """Integrate u'_n = c_(n-1) u_(n-1) - c_n u_(n+1) on -left..right.

    bonds maps n to the strength of the link n to n + 1. This routine knows
    nothing about the closed forms. With loss > 0 every configuration that has
    an atom in 2s, which is n < 0 or n > second, also loses probability at the
    rate loss per unit of x. The run begins at position 0, or from the list start.
    """
    size = left + right + 1
    c = [1.0] * (size - 1)
    for n, value in (bonds or {}).items():
        c[n + left] = value

    def rate(u):
        flow = [c[i] * u[i] for i in range(size - 1)]
        back = [c[i] * u[i + 1] for i in range(size - 1)]
        out = [-back[0]]
        out += [flow[i - 1] - back[i] for i in range(1, size - 1)]
        out.append(flow[-1])
        if loss:
            out = [v - loss / 2 * u[i] if i < left or i > left + second else v
                   for i, v in enumerate(out)]
        return out

    u = [0.0] * size if start is None else list(start)
    need(len(u) == size, "the start does not fit the line")
    if start is None:
        u[left] = 1.0
    count = max(1, math.ceil(x / step))
    h = x / count
    for _ in range(count):
        # one step of the exponential series to order 8. The generator has norm at
        # most 2 without loss, so one step leaves less than 2 (2h)^9/9! for h <= 1/2
        term, total = u, list(u)
        for order in range(1, 9):
            term = [h / order * v for v in rate(term)]
            total = [a + b for a, b in zip(total, term)]
        u = total
    return u


def edge_error(x, left, right):
    """bound on the state error made by cutting both arms, open line only"""
    def one(k):
        return math.exp((k + 1) * math.log(x) - math.lgamma(k + 2)) if x > 0 else 0.0
    return one(left + 1) + one(right + 1)


# ---------------------------------------------------------------- both transitions

class FullHost:
    """Both transitions active in every mode, one excitation, finite red arms.

    Energies are in units of J with the zero placed at E, so the central energy
    of a configuration is (d_A + d_B - c)/g for a photon of color c and d/g for
    an upper atom beside a partner in lower level d. Here g = J/Delta.
    ratios[c][d] is r_cd at the band center, slope the common derivative of
    every ratio with respect to detuning in units of J. The slope spreads the
    contact over two cells. A mirror of strength kappa joins positions m and m + 1.
    It may stand in B's arm, m >= D, or in A's arm, m <= -1.
    """

    def __init__(self, N, arm, g, ratios=((1.0, 0.0), (0.0, 1.0)), slope=0.0,
                 kappa=1.0, m=None, gap_ratio=32 / 27):
        need(N >= 1 and arm >= 2 and g > 0, "need N >= 1, arm >= 2, g > 0")
        need(0 <= kappa <= 1, "a mirror has strength between 0 and 1")
        self.N, self.D, self.arm, self.g = N, N + 1, arm, g
        self.ratios, self.slope, self.kappa = ratios, slope, kappa
        self.m = self.D if m is None else m
        need(self.m >= self.D or self.m <= -1, "a mirror stands in one of the red arms")
        need(-arm <= self.m < self.D + arm, "the mirror lies beyond the retained cells")
        self.gap_ratio = gap_ratio
        self.cells = [n for n in range(-arm, self.D + arm + 1) if n not in (0, self.D)]
        self.index = {}
        for atom in "AB":
            for d in (0, 1):
                self.index[(atom, d)] = len(self.index)
        for dA in (0, 1):
            for dB in (0, 1):
                for n in self.cells:
                    self.index[(dA, dB, n)] = len(self.index)
        self.size = len(self.index)
        self.states = [None] * self.size
        for state, i in self.index.items():
            self.states[i] = state
        self.color = {n: 0 if 0 < n < self.D else 1 for n in self.cells}
        self.central = [self._central(s) for s in self.states]
        self.links = []          # field hops: (low index, high index, strength)
        self.contacts = []       # (upper state, photon state, complex strength / i)
        self._build()

    def _central(self, state):
        if state[0] in ("A", "B"):
            return state[1] / self.g
        dA, dB, n = state
        return (dA + dB - self.color[n]) / self.g

    def _hop(self, n):
        """strength of the field link n to n + 1, zero across an atom"""
        if n in (-1, 0, self.D - 1, self.D) or n not in self.color or n + 1 not in self.color:
            return 0.0
        return self.kappa if n == self.m else 1.0

    def _edge(self, atom, side):
        """cell weights of one contact, before the ratio"""
        site = 0 if atom == "A" else self.D
        n = site + side
        weight = self.kappa if min(site, n) == self.m else 1.0
        return n, side * weight

    def _build(self):
        for dA in (0, 1):
            for dB in (0, 1):
                for n in self.cells:
                    s = self._hop(n)
                    if s:
                        self.links.append((self.index[(dA, dB, n)], self.index[(dA, dB, n + 1)], s))
        for atom in "AB":
            for side in (-1, 1):
                n, sign = self._edge(atom, side)
                c = self.color[n]
                beyond = n + side
                spread = self._hop(min(n, beyond)) if self.slope else 0.0
                for d in (0, 1):
                    ratio = self.ratios[c][d]
                    for other in (0, 1):
                        upper = self.index[(atom, other)]
                        lower = (d, other) if atom == "A" else (other, d)
                        near = self.index[lower + (n,)]
                        if ratio:
                            self.contacts.append((upper, near, 1j * sign * ratio))
                        if spread:
                            # detuning acts as the hop: i up the line, -i down it
                            far = self.index[lower + (beyond,)]
                            self.contacts.append((upper, far,
                                                  1j * sign * self.slope * 1j * side * spread))

    def field(self, v):
        out = [0j] * self.size
        for a, b, s in self.links:
            out[b] += 1j * s * v[a]
            out[a] -= 1j * s * v[b]
        return out

    def contact(self, v):
        out = [0j] * self.size
        for a, b, s in self.contacts:
            out[b] += s * v[a]
            out[a] += s.conjugate() * v[b]
        return out

    def apply(self, v):
        out = [p * a for p, a in zip(self.central, v)]
        for a, b, s in self.links:
            out[b] += 1j * s * v[a]
            out[a] -= 1j * s * v[b]
        for a, b, s in self.contacts:
            out[b] += s * v[a]
            out[a] += s.conjugate() * v[b]
        return out

    def start(self, excited=True):
        need(excited, "the silent preparation lies outside this sector at energy zero")
        v = [0j] * self.size
        v[self.index[("A", 0)]] = 1 + 0j
        return v

    def advance(self, v, dx):
        """exp(-i H dx) v by the Chebyshev series"""
        if dx == 0:
            return list(v)
        low, high = min(self.central), max(self.central)
        radius = max(sum(abs(r) for row in self.ratios for r in row), 1.0) + abs(self.slope) * 4
        spread = 2.0 + 2.5 * radius
        center, half = (low + high) / 2, (high - low) / 2 + spread
        z = half * dx
        top = int(z + 10 * max(z, 1) ** (1 / 3)) + 20
        coef = bessel(z, top)

        def scaled(w):
            h = self.apply(w)
            return [(a - center * b) / half for a, b in zip(h, w)]

        t0, t1 = v, scaled(v)
        phase = -1j
        total = [coef[0] * a + 2 * coef[1] * phase * b for a, b in zip(t0, t1)]
        for k in range(2, top + 1):
            nxt = [2 * a - b for a, b in zip(scaled(t1), t0)]
            t0, t1 = t1, nxt
            phase *= -1j
            w = 2 * coef[k] * phase
            if w != 0:
                total = [a + w * b for a, b in zip(total, t1)]
        turn = complex(math.cos(center * dx), -math.sin(center * dx))
        return [turn * a for a in total]

    def readings(self, v):
        """Level probabilities, position cuts and the four energy terms (units of Delta)."""
        out = {"A3p": 0.0, "A2s": 0.0, "B3p": 0.0, "B2s": 0.0}
        place = {}
        photon = 0.0
        for state, amp in zip(self.states, v):
            p = abs(amp) ** 2
            if state[0] == "A":
                out["A3p"] += p
                out["B2s"] += p if state[1] else 0.0
                n = 0
            elif state[0] == "B":
                out["B3p"] += p
                out["A2s"] += p if state[1] else 0.0
                n = self.D
            else:
                dA, dB, n = state
                out["A2s"] += p if dA else 0.0
                out["B2s"] += p if dB else 0.0
                photon += p * (self.gap_ratio - self.color[n])
            place[n] = place.get(n, 0.0) + p
        inner = lambda w: math.fsum((a.conjugate() * b).real for a, b in zip(v, w))
        photon += self.g * inner(self.field(v))
        out["E_A"] = self.gap_ratio * out["A3p"] + out["A2s"]
        out["E_B"] = self.gap_ratio * out["B3p"] + out["B2s"]
        out["E_field"] = photon
        out["E_int"] = self.g * inner(self.contact(v))
        out["total"] = out["E_A"] + out["E_B"] + out["E_field"] + out["E_int"]
        out["norm"] = math.fsum(place.values())
        out["cuts"] = [math.fsum(p for n, p in place.items() if n > k)
                       for k in range(0, self.D + 1)]
        return out

    def near_ends(self, v, cells=8):
        """weight on the last cells of both arms"""
        return math.fsum(abs(a) ** 2 for state, a in zip(self.states, v) if state[0] not in ("A", "B")
                         and (state[2] < cells - self.arm or state[2] > self.D + self.arm - cells))

    def distance(self, v, line):
        """norm distance to the line state at the same time, restricted to the retained cells

        The part of the line state beyond the last cell is left out. The fixtures check
        near_ends() at every reading, so it is negligible there.
        """
        total = 0.0
        D = self.D
        seen = {("A", 0): line.amplitude(0), ("B", 0): line.amplitude(D)}
        for n in self.cells:
            lower = (1, 0) if n < 0 else (0, 0) if n < D else (0, 1)
            seen[lower + (n,)] = line.amplitude(n)
        for state, amp in zip(self.states, v):
            total += abs(amp - seen.get(state, 0.0)) ** 2
        return math.sqrt(total)

    def drift_of(self, v, weight):
        """d/dx of the expectation of a weight that depends on the configuration only"""
        pushed = self.apply(v)
        return 2 * math.fsum(weight(state) * (a.conjugate() * -1j * b).real
                             for state, a, b in zip(self.states, v, pushed))

    def contact_norm(self, rounds=200):
        """norm of the emission operator, from its Gram matrix on the four upper states"""
        upper = [self.index[(atom, d)] for atom in "AB" for d in (0, 1)]
        images = []
        for i in upper:
            v = [0j] * self.size
            v[i] = 1 + 0j
            images.append(self.contact(v))
        gram = [[sum(a.conjugate() * b for a, b in zip(x, y)) for y in images] for x in images]
        w = [1.0 + 0.1j, 0.7, 0.4 - 0.2j, 0.9]
        for _ in range(rounds):
            w = [sum(g * a for g, a in zip(row, w)) for row in gram]
            size = math.sqrt(sum(abs(a) ** 2 for a in w))
            w = [a / size for a in w]
        return math.sqrt(size)


def outside(y):
    """factor by which an amplitude falls per cell at energy y outside the band |y| <= 2"""
    need(abs(y) > 2, "the energy lies inside the band")
    return (y - math.copysign(math.sqrt(y * y - 4), y)) / 2


def bound_part(inverse, r01, r10):
    """the bound state just above the matched band for N = 1, both arms open, r_00 = r_11 = 1

    Energies are in units of J from E, inverse = Delta/J. Returns the energy above the
    band edge, the ratio of the two upper amplitudes, the weight on |A;0>, which equals
    the weight on |B;0>, and what the state adds to the long-time average of B's 3p
    probability, both |B;0> and |B;1> included.
    """
    L = inverse

    def matrix(w):
        a = w - outside(w) - r10 ** 2 * outside(w + L) - 2 / w - r01 ** 2 / (w - L)
        b = (w - L - outside(w - L) - r10 ** 2 * outside(w) - 1 / (w - L)
             - 2 * r01 ** 2 / (w - 2 * L))
        return a, b, -r01 / (w - L)

    def value(w):
        a, b, c = matrix(w)
        return a - c * c / b
    low, high = 2 + 1e-13, 3.0
    need(value(low) < 0 < value(high), "no sign change above the band")
    for _ in range(200):
        middle = (low + high) / 2
        low, high = (middle, high) if value(middle) < 0 else (low, middle)
    w = (low + high) / 2
    _, b, c = matrix(w)
    v = -c / b
    arm = lambda y: outside(y) ** 2 / (1 - outside(y) ** 2)      # weight of one arm
    # upper states |.;0> with amplitude 1 and |.;1> with amplitude v, each at both atoms
    size = 2 * (1 + v * v)
    size += 2 * (arm(w) + r10 ** 2 * arm(w + L) + v * v * (arm(w - L) + r10 ** 2 * arm(w)))
    size += (2 / w) ** 2 + 2 * ((r01 + v) / (w - L)) ** 2 + (2 * r01 * v / (w - 2 * L)) ** 2
    return {"above": w - 2, "ratio": v, "weight": 1 / size, "average": (1 + v * v) / size ** 2}


# ---------------------------------------------------------------- sharp delay

class Circuit:
    """Two identical three-level contacts, a delay line and one red loop per atom.

    P is the weight of one guide direction, R the red weight, Q = 1 - 2P - R.
    beta[i] is the amplitude returned by atom i's red path after loop[i] steps.
    """

    def __init__(self, theta, P, R, delay, phase=0.0, beta=(0.0, 0.0), loop=(1, 1),
                 turn=(0.0, 0.0), excited=True):
        need(P > 0 and R >= 0 and 2 * P + R <= 1 + 1e-15, "invalid port weights")
        need(all(0 <= b <= 1 for b in beta), "a returned amplitude lies between 0 and 1")
        need(all(isinstance(k, int) and k >= 1 for k in (delay, *loop)), "delays are whole steps, at least one")
        self.c, self.h = math.cos(theta), math.sin(theta)
        self.P, self.R, self.Q = P, R, max(0.0, 1 - 2 * P - R)
        self.p, self.r = math.sqrt(P), math.sqrt(R)
        self.delay, self.beta, self.loop = delay, beta, loop
        self.xi = complex(math.cos(phase), math.sin(phase))
        self.eta = [complex(math.cos(a), math.sin(a)) for a in turn]
        self.e = [1 + 0j if excited else 0j, 0j]
        self.z, self.y = ([], []), ([], [])
        self.out_blue = [0.0, 0.0]
        self.out_red = [0.0, 0.0]
        self.n = 0

    def step(self):
        n, now = self.n, []
        for i in (0, 1):
            a = self.p * self.xi * self.z[1 - i][n - self.delay] if n >= self.delay else 0j
            back = n - self.loop[i]
            b = self.beta[i] * self.eta[i] * self.y[i][back] if back >= 0 else 0j
            j = self.p * a + self.r * b
            z = self.h * self.e[i] + (self.c - 1) * j
            now.append((self.c * self.e[i] - self.h * j, z, b + self.r * z, a + self.p * z))
        for i, (e, z, y, out) in enumerate(now):
            self.e[i] = e
            self.z[i].append(z)
            self.y[i].append(y)
            self.out_blue[i] += abs(out) ** 2 + self.Q * abs(z) ** 2
            self.out_red[i] += (1 - self.beta[i] ** 2) * abs(y) ** 2
        self.n += 1

    def stored(self, i):
        """probability of the lower level 2s at atom i"""
        first = max(0, self.n - self.loop[i])
        return self.out_red[i] + self.beta[i] ** 2 * math.fsum(abs(y) ** 2 for y in self.y[i][first:])

    def upper(self, i):
        return abs(self.e[i]) ** 2

    def moving(self):
        """blue light on the guide"""
        first = max(0, self.n - self.delay)
        return self.P * math.fsum(abs(z) ** 2 for i in (0, 1) for z in self.z[i][first:])

    def weight(self):
        return (self.upper(0) + self.upper(1) + self.stored(0) + self.stored(1)
                + self.out_blue[0] + self.out_blue[1] + self.moving())

    def inside(self):
        """everything that has not escaped yet

        The escaped red weight at B only grows, and only from this amount. So for
        beta_B < 1 the limit of stored(1) differs from its present value by at most this.
        """
        kept = math.fsum(self.stored(i) - self.out_red[i] for i in (0, 1))
        return self.upper(0) + self.upper(1) + self.moving() + kept


def circuit_floor(theta, P, R, beta=(0.0, 0.0), loop=(1, 1)):
    """lower bound on B's eventual 2s probability

    The theorem needs R > 0 and sin(theta) different from zero. Otherwise nothing is stored.
    """
    need(R > 0 and 0 < P <= (1 - R) / 2 + 1e-15, "invalid port weights")
    need(all(0 <= b <= 1 for b in beta) and min(loop) >= 1, "invalid return paths")
    s, c = abs(math.sin(theta)), abs(math.cos(theta))
    need(s > 0, "without contact there is no floor")
    # log |cos| from the sine when the angle is small, so that 1 - tau_A keeps its digits
    log = math.log1p(-s * s) / 2 if s * s < .5 else math.log(c)
    tA, tB = beta[0] * math.exp(loop[0] * log), beta[1] * math.exp(loop[1] * log)
    left = (1 - beta[0]) - beta[0] * math.expm1(loop[0] * log)          # 1 - tau_A
    return ((1 - beta[1] ** 2) * R * P ** 2 * left ** 2
            / ((1 + P ** 2) ** 2 * (1 + tA) ** 2 * (1 + tB) ** 2))


# ---------------------------------------------------------------- hydrogen

class Hydrogen:
    """1s1/2, 2s1/2 and stretched 3p3/2 of a fixed Coulomb center.

    Lengths are in units of 1/(m alpha), so m = 1/alpha and energies come out
    in units of m alpha. Each radial pair is r^gamma e^(-lam r) times linear
    polynomials (G0 + G1 r, F0 + F1 r).
    """

    def __init__(self, alpha):
        need(0 < alpha <= 0.01, "the stated range is 0 < alpha <= 1/100")
        self.alpha = a = alpha
        g1, g2 = math.sqrt(1 - a * a), math.sqrt(4 - a * a)
        T, S = math.sqrt(2 + 2 * g1), math.sqrt(5 + 2 * g2)
        self.gamma1, self.gamma2, self.T, self.S = g1, g2, T, S
        # binding energies written without a difference of nearly equal numbers
        bind = lambda t, g: a / (t * (t + g + 1))
        self.bind = {"1s": a / (1 + g1), "2s": bind(T, g1), "3p": bind(S, g2)}
        self.blue = self.bind["1s"] - self.bind["3p"]
        self.red = self.bind["2s"] - self.bind["3p"]
        self.gap = self.bind["1s"] - self.bind["2s"]
        self.states = {
            "1s": (g1, 1.0, (1.0, 0.0), (-a / (1 + g1), 0.0)),
            "2s": (g1, 1 / T, ((1 + g1) * T * (T - 1), -T),
                   (-a * T * (T - 1), a * T / (T + g1 + 1))),
            "3p": (g2, 1 / S, ((2 + g2) * S * (S - 2), -(S - 1)),
                   (-a * S * (S - 2), a * (S - 1) / (S + g2 + 1))),
        }
        self.kappa = {"1s": -1, "2s": -1, "3p": -2}

    def residual(self, name, r):
        """mismatch of the two radial Dirac equations, relative to the larger term"""
        g, lam, G, F = self.states[name]
        a, k, m = self.alpha, self.kappa[name], 1 / self.alpha
        E = m - self.bind[name]
        q = lambda c: c[0] + c[1] * r
        dq = lambda c: (g / r - lam) * q(c) + c[1]
        one = dq(G) + k / r * q(G) - (E + m + a / r) * q(F)
        two = dq(F) - k / r * q(F) - (m - E - a / r) * q(G)
        size = abs(dq(G)) + abs(q(G)) / r + abs(dq(F)) + 1e-30
        return max(abs(one), abs(two)) / size

    def norm(self, name):
        g, lam, G, F = self.states[name]
        total = 0.0
        for c in (G, F):
            for i in (0, 1):
                for j in (0, 1):
                    s = 2 * g + i + j
                    total += c[i] * c[j] * math.gamma(s + 1) / (2 * lam) ** (s + 1)
        return total

    def current(self, name, k):
        """normalized axial matrix element for 3p to name at wave number k"""
        g, lam, _, F = self.states[name]
        gp, lp, G, _ = self.states["3p"]
        L, total = lam + lp, 0.0
        for i in (0, 1):
            for j in (0, 1):
                total += -F[i] * G[j] * window_moment(g + gp + i + j, L, k)
        return 2 / math.sqrt(3) * total / math.sqrt(self.norm(name) * self.norm("3p"))

    def current_by_quadrature(self, name, k, panels=4000, reach=90.0):
        """the same element by direct integration over the radius

        The radial functions, the norms and the polar integral, done by hand in window(),
        are shared with current(). Only the radial integral is evaluated in another way.
        """
        g, lam, _, F = self.states[name]
        gp, lp, G, _ = self.states["3p"]
        h, total = math.sqrt(reach) / panels, 0.0
        for i in range(1, panels + 1):
            y = i * h
            r = y * y
            f = (r ** (g + gp) * math.exp(-(lam + lp) * r)
                 * -(F[0] + F[1] * r) * (G[0] + G[1] * r) * window(k * r))
            total += (4 if i % 2 else 2 if i < panels else 1) * f * 2 * y
        return 2 / math.sqrt(3) * total * h / 3 / math.sqrt(self.norm(name) * self.norm("3p"))


def window(x):
    """(3/2) times the integral of (1-u^2) cos(xu) over 0 <= u <= 1"""
    if abs(x) < 0.05:
        return 1 - x * x / 10 + x ** 4 / 280
    return 3 * (math.sin(x) - x * math.cos(x)) / x ** 3


def window_moment(s, L, k):
    """integral of r^s e^(-L r) window(k r), as the alternating cosine series"""
    total, term_k = 0.0, 1.0
    base = math.gamma(s + 1) / L ** (s + 1)
    for j in range(12):
        # moment of u^(2j) against (3/2)(1-u^2) is 3/((2j+1)(2j+3))
        total += term_k * base * 3 / ((2 * j + 1) * (2 * j + 3))
        term_k *= -(k / L) ** 2 * (s + 2 * j + 1) * (s + 2 * j + 2) / ((2 * j + 1) * (2 * j + 2))
    return total


# leading values as alpha tends to zero, exact
DIPOLE_1S = Fraction(9, 512)            # current^2 / alpha^2
DIPOLE_2S = Fraction(147456, 9765625)
BRANCH = Fraction(2 ** 18, 5 ** 9)      # rate 3p to 2s over rate 3p to 1s


def current_floor():
    """Rational enclosure behind positivity for 0 < alpha <= 1/100, 0 < k <= 1/100.

    Returns lower bounds on the two bracketed radial integrals, divided by
    their positive leading moment and prefactor.
    """
    q = Fraction
    # intervals from 0 < alpha^2 <= 1/10000
    g1 = (q(99994, 100000), q(1))
    g2 = (q(199997, 100000), q(2))
    T = (q(199996, 100000), q(2))
    S = (q(299998, 100000), q(3))
    checks = [g1[0] ** 2 <= 1 - q(1, 10000), g2[0] ** 2 <= 4 - q(1, 10000),
              T[0] ** 2 <= 2 + 2 * g1[0], S[0] ** 2 <= 5 + 2 * g2[0]]
    need(all(checks), "interval endpoints")
    s = (g1[0] + g2[0], q(3))
    a_low = (2 + g2[0]) * S[0] * (S[0] - 2)
    b = (S[0] - 1, q(2))
    # red bracket: (c - d r)(a - b r), with c = T(T-1), d = T/(T+g1+1)
    c = (T[0] * (T[0] - 1), q(2))
    d = (T[0] / 4, 2 / (T[0] + g1[0] + 1))
    loss = lambda j, L: q(1, 10000) * (s[1] + j + 1) * (s[1] + j + 2) / (10 * L ** 2)
    # blue: L = 1 + 1/S
    Lb = (1 + 1 / S[1], 1 + 1 / S[0])
    blue = a_low * (1 - loss(0, Lb[0])) - b[1] * (s[1] + 1) / Lb[0]
    # red: L = 1/T + 1/S
    Lr = (1 / T[1] + 1 / S[1], 1 / T[0] + 1 / S[0])
    first = (s[1] + 1) / Lr[0]
    second = (s[0] + 1) * (s[0] + 2) / Lr[1] ** 2
    red = (c[0] * a_low * (1 - loss(0, Lr[0]))
           - (c[1] * b[1] + d[1] * 12) * first
           + d[0] * b[0] * second * (1 - loss(2, Lr[0])))
    return blue, red
