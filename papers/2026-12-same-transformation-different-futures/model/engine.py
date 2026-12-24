"""Four signals, two energy stores, four letters.

Reference model for "Different Futures After the Same Signal Transformation".
Python standard library only. Rational quantities use exact fractions.

Letters act on the intensities (a, b, c, d) at the ports A, B, C, D:
    p   a*4, b/4   the left store pays the net increase
    q   c*4, d/4   the right store pays the net increase
    r   swaps b and c (passive)
    s   swaps a and d (passive)
Words are written in time order.
"""
from fractions import Fraction as Fr
from math import cos, exp, expm1, log, pi, sin

SEED = (Fr(0), Fr(1), Fr(1), Fr(0))
X, Y = "prq", "qrp"
DOWN, UP = "prp", "qrq"
K = log(4.0)


# ---------------------------------------------------------------- exact runs
def step(sig, left, right, letter):
    a, b, c, d = sig
    if letter == "p":
        return (4 * a, b * Fr(1, 4), c, d), left - 3 * a + b * Fr(3, 4), right
    if letter == "q":
        return (a, b, 4 * c, d * Fr(1, 4)), left, right - 3 * c + d * Fr(3, 4)
    if letter == "r":
        return (a, c, b, d), left, right
    if letter == "s":
        return (d, b, c, a), left, right
    raise ValueError("unknown letter %r" % letter)


def letters(word, allowed):
    """Refuse any letter outside the alphabet of the calculation."""
    for x in word:
        if x not in allowed:
            raise ValueError("letter %r is not one of %s" % (x, ", ".join(allowed)))
    return word


def intensities(sig):
    sig = tuple(Fr(z) for z in sig)
    if len(sig) != 4 or min(sig) < 0:
        raise ValueError("expected four intensities, none negative")
    return sig


def run(word, sig=SEED, left=Fr(5), right=Fr(21), strict=False):
    """Carry out a word at full gain while both stores can pay for it.

    The balance during a pulse is a concave function of the log gain, so the
    two ends of each pulse decide whether the whole pulse is funded. Strict
    completion also needs both balances positive at the start. All inputs are
    converted to exact fractions first.
    Returns (completed, signals, left, right, letters completed).
    """
    letters(word, "pqrs")
    sig, left, right = intensities(sig), Fr(left), Fr(right)
    if (left <= 0 or right <= 0) if strict else (left < 0 or right < 0):
        return False, sig, left, right, 0
    for n, letter in enumerate(word):
        new, l2, r2 = step(sig, left, right, letter)
        if (l2 <= 0 or r2 <= 0) if strict else (l2 < 0 or r2 < 0):
            return False, sig, left, right, n
        sig, left, right = new, l2, r2
    return True, sig, left, right, len(word)


def cost(word, sig=SEED):
    """Right store withdrawal of the ideal word."""
    sig, right = intensities(sig), Fr(0)
    for letter in word:
        sig, _, right = step(sig, Fr(0), right, letter)
    return -right


def ideal_map(word):
    """Ideal map on amplitudes: for each input port, (output port, log2 gain)."""
    where, gain = [0, 1, 2, 3], [0, 0, 0, 0]
    for letter in letters(word, "pqrs"):
        for i in range(4):
            j = where[i]
            if letter == "p":
                gain[i] += (j == 0) - (j == 1)
            elif letter == "q":
                gain[i] += (j == 2) - (j == 3)
            elif letter == "r":
                where[i] = {1: 2, 2: 1}.get(j, j)
            else:
                where[i] = {0: 3, 3: 0}.get(j, j)
    return tuple(zip(where, gain))


IDENTITY = ((0, 0), (1, 0), (2, 0), (3, 0))


# ---------------------------------------------------------------- histories
def digits(m, n):
    out = []
    for _ in range(n):
        out.append(m % 4)
        m //= 4
    return tuple(reversed(out))


def history(ds):
    """H for a base four digit string, leading digit first."""
    if not ds:
        return X * 3 + Y * 2
    j = ds[0]
    return Y * j + X * (4 - j) + DOWN + history(ds[1:]) + UP


def H(m, n):
    return history(digits(m, n))


def W(m, n):
    """The same histories arranged so that the ideal map is the identity."""
    return (H(m, n) + "s") * 2


def history_cost(m, n):
    M = 4 ** n
    return 6 + Fr(9, M) * (m + Fr(1, 4))


def sum_cost(m, k, n):
    M = 4 ** n
    return 21 + Fr(9, M) * (m - k - Fr(1, 2))


LOWER = {"A": "p", "D": "sps"}
RAISE = {"A": "rsqsr", "D": "rqr"}
OTHER = {"A": "D", "D": "A"}


def loops(port):
    return LOWER[port] + RAISE[port], RAISE[port] + LOWER[port]


def alternating(ds, port="A"):
    """Identity histories that share the outer gain between the two ports."""
    x_i, y_h = loops(port)[0], loops(OTHER[port])[1]
    if not ds:
        return x_i * 3 + y_h * 2
    j = ds[0]
    return y_h * j + x_i * (5 - j) + LOWER[port] + alternating(ds[1:], OTHER[port]) + RAISE[port]


def T(m, n):
    return alternating(digits(m, n))


def routed(ds, a):
    """Histories with a net outer gain 16**a at A."""
    xd, yd = loops("D")
    out = ""
    for place, j in enumerate(ds):
        port = "A" if place < a else "D"
        out += yd * j + xd * (4 - j) + LOWER[port] + RAISE["D"] + LOWER[port]
    return out + xd * 3 + yd * 2


def routed_test(ds):
    return RAISE["D"] * len(ds) + routed(ds, 0) + RAISE["D"] * len(ds)


# ---------------------------------------------------------------- stray light
def exposures(word, a=(1, 0), d=(0, 1)):
    """Balances of both stores after each letter as affine functions.

    The outer inputs are combinations of two intensities x and y, by default
    x at A and y at D. The inner inputs are one unit each. Each record holds
    (left constant, left x, left y, right constant, right x, right y).
    Returns (records, outer output at A, outer output at D).
    """
    b = c = Fr(1)
    (ax, ay), (dx, dy) = (tuple(Fr(z) for z in port) for port in (a, d))
    L = [Fr(0)] * 3
    R = [Fr(0)] * 3
    out = []
    for letter in letters(word, "pqrs"):
        if letter == "p":
            L = [L[0] + 3 * b / 4, L[1] - 3 * ax, L[2] - 3 * ay]
            ax, ay, b = 4 * ax, 4 * ay, b / 4
        elif letter == "q":
            R = [R[0] - 3 * c, R[1] + 3 * dx / 4, R[2] + 3 * dy / 4]
            dx, dy, c = dx / 4, dy / 4, 4 * c
        elif letter == "r":
            b, c = c, b
        else:
            ax, ay, dx, dy = dx, dy, ax, ay
        out.append(tuple(L) + tuple(R))
    return out, (ax, ay), (dx, dy)


def lowest(lines):
    """The lines (constant, slope) that are least somewhere on z >= 0."""
    best = {}
    for c, m in lines:
        if m not in best or c < best[m]:
            best[m] = c
    hull = []
    for m in sorted(best, reverse=True):
        c = best[m]
        while hull:
            c1, m1 = hull[-1]
            if c <= c1:                                  # below from z = 0 on
                hull.pop()
                continue
            if len(hull) > 1:
                c0, m0 = hull[-2]
                if (c - c1) * (m0 - m1) <= (c1 - c0) * (m1 - m):
                    hull.pop()
                    continue
            break
        hull.append((c, m))
    return hull


def stray_limits(family, n, left0=Fr(5), right0=Fr(21), pairs=None):
    """Largest common bound on the two outer inputs before an answer changes.

    `family` is a function (m, n) -> word, or a list of 4**n words, all with
    the same ideal map and with both inner outputs one. Both outer inputs are
    set to z. Every pair (m, k) is examined unless `pairs` limits them.
    Returns (yes, no). Up to `yes` every pair m <= k still completes. Below
    `no` no pair m > k completes, because the ideal bill of some prefix is more
    than the right store holds. The left store can stop such a run earlier.
    """
    M, left0, right0 = 4 ** n, Fr(left0), Fr(right0)
    words = [family(m, n) for m in range(M)] if callable(family) else list(family)
    if len(words) != M or len({ideal_map(w) for w in words}) != 1:
        raise ValueError("expected 4**n words with one ideal map")
    first, ends = [], set()
    for w in words:
        rows, a, d = exposures(w)
        first.append(rows)
        ends.add((a, d))
    (a, d), = ends
    second = [exposures(w, a, d)[0] for w in words]
    left = lambda rows: lowest([(z[0], z[1] + z[2]) for z in rows])
    right = lambda rows: lowest([(z[3], z[4] + z[5]) for z in rows])
    first_left, second_left, second_right = map(left, first), list(map(left, second)), list(map(right, second))
    total = [(z[-1][0], z[-1][1] + z[-1][2], z[-1][3], z[-1][4] + z[-1][5]) for z in first]
    yes = min((left0 + c) / -m for lines in first_left for c, m in lines if m < 0)
    if any(right0 + z[3] < 0 for rows in first for z in rows):
        raise ValueError("a history is not funded at zero stray light")
    no = None
    for m, k in pairs or ((m, k) for m in range(M) for k in range(M)):
        lc, lm, rc, rm = total[m]
        if m <= k:
            for c, g in second_left[M - 1 - k]:
                if lm + g < 0:
                    yes = min(yes, (left0 + lc + c) / -(lm + g))
            if any(right0 + rc + c < 0 for c, g in second_right[M - 1 - k]):
                raise ValueError("a comparison that should complete is not funded")
        else:
            # The answer stays "no" while some prefix is still overdrawn.
            z = max(-(right0 + rc + c) / (rm + g) for c, g in second_right[M - 1 - k] if right0 + rc + c < 0)
            no = z if no is None else min(no, z)
    return yes, no


# ---------------------------------------------------------------- smooth drive
def bump(t):
    return exp(-1.0 / t) if t > 0 else 0.0


def smooth_step(t):
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    z = 1.0 / t - 1.0 / (1.0 - t)
    if z > 700:
        return 0.0
    return 1.0 / (1.0 + exp(z))


def loss(d):
    """Log gain lost per pulse at a fixed deficit d. Half a unit ends the drive."""
    return K * smooth_step(2.0 * d)


class quadratic:
    """The response kappa d^2, capped at K where the drive stops.

    It is continuously differentiable near zero, which is where the paper uses
    it. The cap has a corner.
    """
    def __init__(self, kappa):
        self.kappa, self.rate = Fr(kappa), float(kappa)
        if self.kappa <= 0:
            raise ValueError("kappa must be positive")

    def __call__(self, d):
        return min(K, self.rate * d * d) if d > 0 else 0.0


def pulse(v, u, law=loss, steps=64):
    """One right pulse on incident intensity u from usable supply v.

    Returns (log gain, new supply) in double precision. That cannot show a loss
    much below 1e-16, so a request just short of its bill returns the full gain
    here, to rounding. run() decides in exact fractions whether a request is
    funded.
    """
    if u < 0:
        raise ValueError("negative intensity")
    if 3.0 * u <= v:
        return K, v - 3.0 * u
    f = pulse_part(v, u, 1.0, law, steps)
    return f, v - u * expm1(f)


def pulse_part(v, u, t, law=loss, steps=64):
    """Log gain after a fraction t of the pulse.

    Fourth order Runge-Kutta on the scalar equation with steps of at most
    1/steps. The rate never rises with the gain. A step is halved until the
    rate at its farthest trial point is at least 0.8 of the rate at its start,
    so no trial point reaches the cutoff, where the rate is zero.
    """
    f, left = 0.0, float(t)

    def rate(f):
        return K - law(u * expm1(f) - v)

    while left > 0:
        k1 = rate(f)
        if k1 <= 0:
            break
        h = min(left, 1.0 / steps)
        while rate(f + h * k1) < 0.8 * k1:
            h /= 2
        k2 = rate(f + h * k1 / 2)
        k3 = rate(f + h * k2 / 2)
        k4 = rate(f + h * k3)
        f += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        left = left - h if left - h > 1e-15 else 0.0
    return f


def pulse_bracket(v, u, law=loss, cut=0.5, cells=20000):
    """Two sided sums for the log gain of one pulse, for testing the solver.

    The time to reach gain f is the integral of 1/rate, and 1/rate does not
    fall as f grows. Sums over the near and far ends of each cell lie on
    either side of it. They are evaluated in double precision, without
    directed rounding, so this is a numerical comparison and not a proof.
    `cut` is the deficit at which the law stops the drive.
    """
    top = min(K, log((v + cut) / u + 1.0)) if v > -cut else 0.0
    h = top / cells
    fast = slow = 0.0
    low = high = None
    near = K - law(-v)
    if near <= 0:
        return 0.0, 0.0
    for i in range(cells):
        far = K - law(u * expm1((i + 1) * h) - v)
        slow = slow + h / far if far > 0 else float("inf")
        if low is None and slow > 1.0 + 1e-12:
            low = i * h
        fast += h / near
        if fast >= 1.0 or far <= 0:
            high = (i + 1) * h
            break
        near = far
    return (top if low is None else low), (top if high is None else high)


def drive(word, v, law=loss, steps=64, b=1.0, c=1.0):
    """Run p, q, r with dark outer ports from right supply v."""
    for letter in letters(word, "pqr"):
        if letter == "p":
            b /= 4.0
        elif letter == "r":
            b, c = c, b
        else:
            f, v = pulse(v, c, law, steps)
            c *= exp(f)
    return b, c, v


# ---------------------------------------------------------------- long tests
def drive_stages(stages, v, law=loss, steps=16):
    b = c = 1.0
    for word, reps in stages:
        for _ in range(reps):
            b, c, v = drive(word, v, law, steps, b, c)
    return b, c, v


# ---------------------------------------------------------------- phase
def rotate(z, y, t):
    return z * cos(t) + y * sin(t), y * cos(t) - z * sin(t)


def pair_pulse(z, y, theta, grow):
    """A funded contact in the frame of a store at angle theta."""
    z, y = rotate(z, y, -theta)
    g = 2.0 if grow else 0.5
    return rotate(z * g, y / g, theta)


def quadratures(word, left=0.0, right=0.0, start=((1.0, 0.0), (1.0, 0.0))):
    """Returned (position, conjugate) at B and C for dark outer ports."""
    b, c = start
    for letter in letters(word, "pqrs"):
        if letter == "p":
            b = pair_pulse(b[0], b[1], left, False)
        elif letter == "q":
            c = pair_pulse(c[0], c[1], right, True)
        elif letter == "r":
            b, c = c, b                                  # s moves only A and D
    return b, c


def slopes(word, h=1e-5):
    """Central differences of the returned conjugates in the right angle."""
    hi, lo = quadratures(word, right=h), quadratures(word, right=-h)
    return tuple((hi[i][1] - lo[i][1]) / (2 * h) for i in (0, 1))


def meter(theta):
    """Energy of one unit after a funded pulse at relative phase theta."""
    return 17.0 / 8.0 + 15.0 / 8.0 * cos(2.0 * theta)


def error_ceiling(slope_cap, gap, rho=0.0, b=0.0):
    q = min(slope_cap * gap, pi / 2)
    w = max(0.0, (1.0 - 2.0 * rho) * q - 2.0 * b)
    return 15.0 / 8.0 * sin(w)


def read_digits(m, n, v0, d, xi, psi, err):
    """Read 2n binary digits with the stated error signs."""
    r = 0
    for j in range(2 * n):
        t = pi / (2.0 * d * 2 ** j)
        a = -t * (v0 - r * d)
        value = meter(a + t * (v0 - m * d + xi) + psi) + err
        if value < 17.0 / 8.0:
            r += 2 ** j
    return r


# ---------------------------------------------------------------- counts
def strict_count(supply, tick):
    """Number of successful repetitions a = 0, 1, 2, ... under strict completion."""
    supply, tick = Fr(supply), Fr(tick)
    if tick <= 0:
        raise ValueError("each repetition must cost something")
    if supply <= 0:
        return 0
    q = supply / tick
    return -(-q.numerator // q.denominator)


# ---------------------------------------------------------------- the walk
def walk(a, t, step_size):
    """Extreme loss sequence of the finite upper bound with unit step E0."""
    E0 = step_size
    m = a * E0
    J = int(round(t / E0))
    x = saved = 0.0
    for i in range(J):
        w = exp(-m * (J - i + saved))
        saved += 1.0 - exp(-x)
        x += E0 * w
    return x


def contrast(a, t):
    return log((a + exp(t * exp(-a * t))) / (a + exp(-a * t)))
