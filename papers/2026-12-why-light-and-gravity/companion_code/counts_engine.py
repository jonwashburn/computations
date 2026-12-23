"""Exact arithmetic for one question: which quanta can be felt at any distance?

Words used here
  count      twice the helicity of a quantum. Light counts 2, the quantum of gravity counts 4.
  end        a light-like particle that takes part in a process, as two pairs of complex numbers (l, t).
             Its energy and momentum are the 2 by 2 table P = l t^T, which has determinant zero.
             All ends are listed as coming in. An end that goes out is listed with -t.
  area       <a,b> = a0 b1 - a1 b0 for two pairs l, and [a,b] for the same with two pairs t.
  strength   the number in front of the act in which an account takes in a quantum.
  account    whatever takes a quantum in.

A quantum of count n that leaves the count of its account as it was enters with K = n/2 areas. When the quantum is
very faint, the weight of the whole process stays free of any arbitrary choice exactly when

    sum over the ends of  strength * (y.P.b)^(n/2 - 1) = 0      for all pairs y and b.                   (*)

So it reads the energy and momentum n/2 - 1 times: not at all for light, once for gravity.

Everything is computed with fractions of whole numbers, real and imaginary part apart. Floating point numbers appear only where a
square root or an angle is printed. Standard library only.
"""
from __future__ import annotations

import itertools
import math
from fractions import Fraction as Fr

__version__ = "1.0.0"


# ----------------------------------------------------------------------------------------------- complex fractions

class Q:
    """a complex number whose two parts are fractions"""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        if isinstance(re, float) or isinstance(im, float):
            raise TypeError("a floating point number is not exact; give a fraction")
        self.re, self.im = Fr(re), Fr(im)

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
        """the square of the absolute value"""
        return self.re * self.re + self.im * self.im

    def inverse(self):
        n = self.size2()
        if n == 0:
            raise ZeroDivisionError("division by zero")
        return Q(self.re / n, -self.im / n)

    def __truediv__(self, o):
        return self * Q.of(o).inverse()

    def __rtruediv__(self, o):
        return Q.of(o) * self.inverse()

    def __pow__(self, k):
        if k < 0:
            return self.inverse() ** (-k)
        out = Q(1)
        for _ in range(k):
            out = out * self
        return out

    def __eq__(self, o):
        if not isinstance(o, (Q, int, Fr)):
            return NotImplemented
        o = Q.of(o)
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash(self.re) if self.im == 0 else hash((self.re, self.im))

    def __bool__(self):
        return self.re != 0 or self.im != 0

    def __complex__(self):
        return complex(float(self.re), float(self.im))

    def __abs__(self):
        return math.sqrt(self.size2())

    def __repr__(self):
        return f"({self.re}{'+' if self.im >= 0 else '-'}{abs(self.im)}i)"


def pair(a, b):
    return (Q.of(a), Q.of(b))


def area(a, b):
    return a[0] * b[1] - a[1] * b[0]


def scaled(s, a):
    return (s * a[0], s * a[1])


def added(a, b):
    return (a[0] + b[0], a[1] + b[1])


def conjugate(a):
    return (a[0].conj(), a[1].conj())


# ----------------------------------------------------------------------------------------------- lines of equations

def reduced(rows):
    """(rows in echelon form, columns with a leading one)"""
    a = [[Q.of(x) for x in r] for r in rows]
    columns, r, lead = (len(a[0]) if a else 0), 0, []
    for c in range(columns):
        p = next((k for k in range(r, len(a)) if a[k][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        f = a[r][c].inverse()
        a[r] = [x * f for x in a[r]]
        for k in range(len(a)):
            if k != r and a[k][c]:
                f = a[k][c]
                a[k] = [x - f * y for x, y in zip(a[k], a[r])]
        lead.append(c)
        r += 1
        if r == len(a):
            break
    return a, lead


def rank(rows):
    return len(reduced(rows)[1]) if rows else 0


def null_space(rows, columns):
    """a basis of all lists x with rows . x = 0"""
    if not rows:
        return [[Q(1 if i == j else 0) for j in range(columns)] for i in range(columns)]
    a, lead = reduced(rows)
    out = []
    for free in (c for c in range(columns) if c not in lead):
        v = [Q(0)] * columns
        v[free] = Q(1)
        for k, c in enumerate(lead):
            v[c] = -a[k][free]
        out.append(v)
    return out


# ----------------------------------------------------------------------------------------------- ends and processes

def total(ends):
    """the energy and momentum of all ends together, as a 2 by 2 table"""
    return [[sum((l[i] * t[j] for l, t in ends), Q(0)) for j in (0, 1)] for i in (0, 1)]


def closes(ends):
    return all(x == 0 for row in total(ends) for x in row)


def determinant(P):
    return P[0][0] * P[1][1] - P[0][1] * P[1][0]


def with_last_two(first):
    """Completes a list of ends by two more, (1,0) and (0,1), so that energy and momentum add up to zero. Whole numbers stay whole."""
    a = tuple(-sum((l[0] * t[j] for l, t in first), Q(0)) for j in (0, 1))
    b = tuple(-sum((l[1] * t[j] for l, t in first), Q(0)) for j in (0, 1))
    return list(first) + [(pair(1, 0), a), (pair(0, 1), b)]


def in_general_position(ends):
    """no two ends are parallel, on either side"""
    return all(area(a[0], b[0]) and area(a[1], b[1]) for a, b in itertools.combinations(ends, 2))


def direction(z, energy=1):
    """A real light-like particle that comes in with this energy. z = tan(polar angle / 2) times the phase of the azimuth."""
    z = Q.of(z)
    l = (Q(1), z)
    w = Fr(2) * Fr(energy) / (1 + z.size2())
    return (l, (Q(w), w * z.conj()))


def opposite(z, energy=1):
    """the same energy in the opposite direction"""
    z = Q.of(z)
    w = Fr(2) * Fr(energy) / (1 + z.size2())
    return ((-z.conj(), Q(1)), (-w * z, Q(w)))


def going_out(end):
    l, t = end
    return (l, (-t[0], -t[1]))


def four_vector(end):
    """(energy, x, y, z) of a real end that comes in"""
    l, t = end
    P = [[l[i] * t[j] for j in (0, 1)] for i in (0, 1)]
    return ((P[0][0] + P[1][1]) / 2, (P[0][1] + P[1][0]) / 2, (P[1][0] - P[0][1]) / Q(0, 2), (P[0][0] - P[1][1]) / 2)


def head_on(z):
    """Two particles of energy 1 meet head on along the axis and leave back to back in the direction z. Order: in, in, out, out."""
    return [direction(0), opposite(0), going_out(direction(z)), going_out(opposite(z))]


# ----------------------------------------------------------------------------------------------- what a faint quantum reads

def reading(end, p, r):
    """all products of p numbers from l and r numbers from t"""
    l, t = end
    return [l[0] ** (p - i) * l[1] ** i * t[0] ** (r - j) * t[1] ** j for i in range(p + 1) for j in range(r + 1)]


def ways(processes, p, r):
    """The lists of strengths, one strength per end, for which the reading of p numbers l and r numbers t adds up to zero in every one
    of these processes. The processes have the same ends in the same order. Returns a basis."""
    n = len(processes[0])
    rows = []
    for ends in processes:
        rows += [list(x) for x in zip(*[reading(e, p, r) for e in ends])]
    return null_space(rows, n)


def powers_read(count):
    """how many times a quantum reads the energy and momentum when it leaves the count of its account as it was"""
    return Fr(count, 2) - 1


def free_strengths(processes, count):
    """how many strengths stay free when a quantum of this count, which leaves its accounts' counts as they were, is taken in by the ends"""
    if count % 2:
        raise ValueError("a quantum of odd count cannot leave the count of its account as it was")
    n = len(processes[0])
    m = count // 2 - 1
    return n if m < 0 else len(ways(processes, m, m))


def mirror_sign(count):
    """an account that goes out is read like its mirror image coming in: with this sign"""
    if count % 2:
        raise ValueError("there is no mirror sign for an odd count")
    return (-1) ** (count // 2)


def faint_sum(ends, strengths, q, reference, count):
    """Positive-helicity (+count) soft factor with dotted reference spinor `reference` (poles at [q,a] = 0).
    Under little-group scaling (l_q, t_q) -> (t l_q, t^-1 t_q) this scales as t^(+count); under t_q -> eps t_q it
    scales as eps^(-count/2 - 1); under physical soft scaling (l_q, t_q) -> sqrt(E_q)(l_q, t_q) it scales as 1/E_q.
    Reference independence holds if and only if (*) vanishes. Strengths are listed all incoming."""
    if count < 2 or count % 2:
        raise ValueError("count must be a positive even integer")
    if len(strengths) != len(ends):
        raise ValueError("strengths and ends must have the same length")
    s = count // 2
    l, t = q
    out = Q(0)
    for g, (a, b) in zip(strengths, ends):
        along = area(l, a) * area(b, reference) / area(t, reference)
        out = out + Q.of(g) * along ** s / (area(l, a) * area(t, b))
    return out


def faint_sum_negative(ends, strengths, q, reference, count):
    """Negative-helicity (-count) soft factor with undotted reference spinor `reference` (poles at <q,a> = 0).
    Under little-group scaling (l_q, t_q) -> (t l_q, t^-1 t_q) this scales as t^(-count); under l_q -> eps l_q it
    scales as eps^(-count/2 - 1); under physical soft scaling (l_q, t_q) -> sqrt(E_q)(l_q, t_q) it scales as 1/E_q.
    Reference independence holds if and only if (*) vanishes. Strengths are listed all incoming."""
    if count < 2 or count % 2:
        raise ValueError("count must be a positive even integer")
    if len(strengths) != len(ends):
        raise ValueError("strengths and ends must have the same length")
    s = count // 2
    l, t = q
    out = Q(0)
    for g, (a, b) in zip(strengths, ends):
        along = area(t, b) * area(a, reference) / area(l, reference)
        out = out + Q.of(g) * along ** s / (area(l, a) * area(t, b))
    return out


def not_conserved(ends, strengths, y, b, count):
    """the left side of (*) for one choice of y and b"""
    if count < 2 or count % 2:
        raise ValueError("count must be a positive even integer")
    if len(strengths) != len(ends):
        raise ValueError("strengths and ends must have the same length")
    m = count // 2 - 1
    return sum((Q.of(g) * (area(y, l) * area(b, t)) ** m for g, (l, t) in zip(strengths, ends)), Q(0))


def veronese_ends(weights):
    """Constructs r ends with l_i = (1, i) and t_i = v_i (1, i). When sum v_i i^j = 0 for j = 0, 1, 2,
    these close and have no parallel spinors, yet drop monomial rank because l_i and t_i are collinear."""
    return [(pair(1, i), pair(v, v * i)) for i, v in enumerate(weights)]


# ----------------------------------------------------------------------------------------------- how far it misses, in real space

def missing_square(cosine, count, strengths=(1, 1, 1, 1)):
    """Two particles of energy 1 meet head on and leave at an angle. Each brings the product of n/2 - 1 of its four-vectors (1, direction),
    times its strength. This is the square of the length of (what comes in) - (what goes out)."""
    m, c = count // 2 - 1, cosine
    one = c * 0 + 1
    same, back, near, far = (2 * one) ** m, (0 * one) ** m if m else one, (1 + c) ** m, (1 - c) ** m
    g, s = strengths, (1, 1, -1, -1)
    product = [[same, back, near, far], [back, same, far, near], [near, far, same, back], [far, near, back, same]]
    return sum(s[i] * s[j] * g[i] * g[j] * product[i][j] for i in range(4) for j in range(4))


def arriving_square(cosine, count):
    """the square of the length of what comes in, with equal strengths 1"""
    m, one = count // 2 - 1, cosine * 0 + 1
    return 2 * (2 * one) ** m + 2 * ((0 * one) ** m if m else one)


def miss(degrees, count):
    """length of (in - out) over length of (in), for equal strengths. Zero for counts 2 and 4 at every angle. Only the square of the cosine
    enters: (1 + c)^m + (1 - c)^m = 2 sum over even j of binomial(m, j) c^j."""
    m, c2 = count // 2 - 1, cosine_square(degrees)
    near_and_far = 2 * sum(math.comb(m, 2 * i) * c2 ** i for i in range(m // 2 + 1))
    back = 0 if m else 1
    return math.sqrt((4 * (2 ** m + back - near_and_far)) / Fr(2 * 2 ** m + 2 * back))


def cosine_square(degrees):
    """exact where it is a simple fraction"""
    known = {0: Fr(1), 30: Fr(3, 4), 45: Fr(1, 2), 60: Fr(1, 4), 90: Fr(0), 120: Fr(1, 4), 135: Fr(1, 2), 150: Fr(3, 4), 180: Fr(1)}
    return known[degrees] if degrees in known else math.cos(math.radians(degrees)) ** 2


def cosine_of(degrees):
    """exact where the cosine is a simple fraction"""
    known = {0: Fr(1), 60: Fr(1, 2), 90: Fr(0), 120: Fr(-1, 2), 180: Fr(-1)}
    return known[degrees] if degrees in known else math.cos(math.radians(degrees))


def eigenvalues_of_the_miss(cosine, count):
    """The square of the miss is a quadratic form in the four strengths. Its four eigenvalues; the first belongs to equal strengths."""
    m, c = count // 2 - 1, cosine
    one = c * 0 + 1
    same, back, near, far = (2 * one) ** m, (0 * one) ** m if m else one, (1 + c) ** m, (1 - c) ** m
    return [same + back - near - far, same + back + near + far, same - back - near + far, same - back + near - far]


def tipped(degrees, delta):
    """count 4: one of the two particles has the strength 1 + delta, before and after. The miss, in units of its energy times the strength 1."""
    return 2 * abs(delta) * math.sin(math.radians(degrees) / 2)


# ----------------------------------------------------------------------------------------------- acts of three ends

def act(strength, counts, pairs):
    """The weight of three ends whose other sides are parallel. Units and frames fix it up to the strength."""
    a, b, c = counts
    if (a + b + c) % 2:
        return Q(0)
    return Q.of(strength) * area(pairs[0], pairs[1]) ** ((a + b - c) // 2) * area(pairs[1], pairs[2]) ** ((b + c - a) // 2) * area(pairs[2], pairs[0]) ** ((c + a - b) // 2)


def act_other_side(strength, counts, pairs):
    """the same when the pairs l are parallel; `pairs` are then the pairs t"""
    return act(strength, tuple(-x for x in counts), pairs)


def takes_in(strength, count, account, e, q, out):
    """An account of count `account` comes in as e, takes in a quantum q of count `count` and goes out as `out`, with the same count.
    Areas <,> of the pairs l. Returns 0 when `count` is odd (matching `act` on odd-sum preserving triples (account, count, -account))."""
    if count % 2:
        return Q(0)
    a = lambda x, y: area(x[0], y[0])
    X, Y = a(e, q) * a(q, out) / a(e, out), a(e, q) / a(out, q)
    return -Q.of(strength) * X ** (count // 2) * Y ** account


def takes_in_mirror(strength, count, account, e, q, out):
    """the same account takes in the mirror image of that quantum, of count -count. Areas [,] of the pairs t.
    Returns 0 when `count` is odd (matching `act_other_side` on odd-sum preserving triples)."""
    if count % 2:
        return Q(0)
    b = lambda x, y: area(x[1], y[1])
    X, Y = b(e, q) * b(q, out) / b(e, out), b(e, q) / b(out, q)
    return -Q.of(strength) * X ** (count // 2) * Y ** (-account)


def areas_of(counts):
    """number of areas in an act: half the sum of its counts"""
    return Fr(sum(counts), 2)


def reading_acts(limit):
    """All acts whose three counts lie between -limit and limit and have a positive even sum, sorted by what becomes of them.
    An act with K areas and the largest count n reads something exactly if K <= n - 1. Rules, each a statement of the paper:
      frame   no end counts more than 2 K
      room    no end counts more than K + 2
      passes  the acts with K = n - 2 need a quantum of count 2 K between two accounts, and it has no room
      chain   the acts with K = n - 1 need the same, or else as much has to go down from every account as comes from above, and the
              highest account has nothing above it"""
    found = {"reads nothing": [], "frame": [], "room": [], "passes": [], "chain": [], "left": []}
    for t in itertools.combinations_with_replacement(range(limit, -limit - 1, -1), 3):
        if sum(t) <= 0 or sum(t) % 2:
            continue
        n, k = max(t), sum(t) // 2
        between_has_room = 2 * k <= k + 2                      # the quantum that passes counts 2 K and has K areas
        if k >= n:
            found["reads nothing"].append(t)
        elif n > 2 * k:
            found["frame"].append(t)
        elif n > k + 2:
            found["room"].append(t)
        elif not between_has_room:
            found["passes" if k == n - 2 else "chain"].append(t)
        else:
            found["left"].append(t)
    return found


def room(count):
    """The weight of (quantum + account -> quantum + account), times its three determinants, is a polynomial of at most this degree."""
    return count // 2 + 2 - count


def strongest(count, acts=None):
    """As a quantum gets faint, the weight of an act with K areas goes like its energy to the power K - 1 - n/2. This is the lowest power among all
    acts that are left for this count. The power -1 is felt at any distance."""
    if count == 0:
        return Fr(-1)                                                 # three ends of count 0 have an act without areas, K = 0
    acts = acts or reading_acts(8)
    return min(Fr(sum(t) // 2 - 1) - Fr(count, 2) for t in acts["left"] + acts["reads nothing"] if count in t)


# ----------------------------------------------------------------------------------------------- four ends: a quantum meets an account

def chart(al, be, ga, de):
    """An account f and a quantum p come in, the account n and the quantum q go out, all listed as coming in. Frames and units bring every
    process in general position to this form."""
    al, be, ga, de = (Q.of(x) for x in (al, be, ga, de))
    return {"f": (pair(1, 0), (-al, -ga)), "p": (pair(0, 1), (-be, -de)), "n": ((al, be), pair(1, 0)), "q": ((ga, de), pair(0, 1))}


def meeting(count, account, ends, strength=1, without=None):
    """The stripped weight of (account + quantum -> account + quantum) at lowest order, for counts 2 and 4 and an
    account of count 0 .. count.
    Count 2: pure abelian light sector (|e|^2; has no fn pole).
    Count 4: stripped gravity expression F_grav (matching `takes_in * takes_in_mirror`); the full all-incoming
    graded-sewn amplitude is `sewing_sign(account) * meeting(4, account, ends, strength)` (+F_grav for c = 0, 1;
    -F_grav for c = 2, 3).
    `without` names a present pole pair ('fq', 'fp', or 'fn' for count 4): returns det(pair) * weight."""
    if count not in (2, 4):
        raise ValueError("only counts 2 and 4 have such a weight")
    if without not in (None, "fq", "fp", "fn"):
        raise ValueError("without must be None, 'fq', 'fp', or 'fn'")
    if count == 2 and without == "fn":
        raise ValueError("count 2 has no fn pole; cannot compute a cleared fn residue")
    f, p, n, q = (ends[k] for k in "fpnq")
    a, b = (lambda x, y: area(x[0], y[0])), (lambda x, y: area(x[1], y[1]))
    sgn = -1 if account % 2 else 1
    top = (a(p, f) * b(f, q)) ** (count - account) * (a(p, f) * b(n, q)) ** account * Q.of(strength).size2() * sgn
    for name, (x, y) in {"fq": (f, q), "fp": (f, p), "fn": (f, n)}.items():
        if name != without and (name != "fn" or count == 4):
            top = top / (a(x, y) * b(x, y))
    return top if count == 2 else -top


def shifted(ends, z):
    """Forward shift along the account's line: l_n -> l_n + z l_f and t_f -> t_f - z t_n. Balance is preserved."""
    z = Q.of(z)
    out = dict(ends)
    out["n"] = (added(ends["n"][0], scaled(z, ends["f"][0])), ends["n"][1])
    out["f"] = (ends["f"][0], added(ends["f"][1], scaled(-z, ends["n"][1])))
    return out


def shifted_other(ends, z):
    """Conjugate shift along the account's line: l_f -> l_f + z l_n and t_n -> t_n - z t_f. Balance is preserved."""
    z = Q.of(z)
    out = dict(ends)
    out["f"] = (added(ends["f"][0], scaled(z, ends["n"][0])), ends["f"][1])
    out["n"] = (ends["n"][0], added(ends["n"][1], scaled(-z, ends["f"][1])))
    return out


def growth_under_shift(count, account, reverse=False):
    """the weight goes like z to this power when the shift z grows without limit: N - 2 - c (forward) or N - 2 + c (conjugate)"""
    return (count - 2 + account) if reverse else (count - 2 - account)


def _poly_degree(vals):
    """Exact polynomial degree from evenly spaced rational values; asserts final forward difference vanishes."""
    if all(v == 0 for v in vals):
        return None
    deg = 0
    cur = list(vals)
    for k in range(1, len(vals)):
        nxt = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
        if any(v != 0 for v in nxt):
            deg = k
        cur = nxt
    assert all(v == 0 for v in cur), "polynomial exceeded sample degree bound"
    return deg


def shift_degree_exact(count, account, al, be, ga, de, strength=1, reverse=False):
    """Exact analytic large-z Laurent degree of meeting(count, account, shifted[_other](chart, z), strength) in exact
    rational arithmetic. Clears the quadratic-in-z denominator det(f,q)(z)*det(f,p)(z), selects pole-free evenly spaced
    sample points with enough samples for the full numerator degree bound (up to count + |account|), and takes exact
    rational finite differences."""
    e = chart(al, be, ga, de)
    sh = shifted_other if reverse else shifted
    n_pts = max(12, count + abs(account) + 4)

    def factors_at(z):
        se = sh(e, z)
        f, p, n, q = se["f"], se["p"], se["n"], se["q"]
        det_fq = area(f[0], q[0]) * area(f[1], q[1])
        det_fp = area(f[0], p[0]) * area(f[1], p[1])
        return se, det_fq, det_fp, area(p[0], f[0]), area(f[1], q[1]), area(n[1], q[1])

    z0 = None
    for cand in (*range(20), Fr(1, 3), Fr(1, 5), Fr(1, 7)):
        if all(all(x != 0 for x in factors_at(Q(cand) + k)[1:]) for k in range(n_pts)):
            z0 = Q(cand)
            break
    assert z0 is not None, "could not find pole-free shift progression"

    num_vals, den_vals = [], []
    for k in range(n_pts):
        se, det_fq, det_fp, _, _, _ = factors_at(z0 + k)
        den_z = det_fq * det_fp
        den_vals.append(den_z)
        num_vals.append(meeting(count, account, se, strength) * den_z)

    deg_num = _poly_degree(num_vals)
    if deg_num is None:
        return None
    deg_den = _poly_degree(den_vals)
    assert deg_den is not None
    return deg_num - deg_den


def wrong_branch_fq(count, account, be, ga, de, strength=1):
    """Cleared fq residue on the opposite branch [f,q] = 0 (alpha = 0 in the canonical chart).
    Must vanish when no wrong-side act exists (true for account < count, nonzero for account == count)."""
    e = chart(0, be, ga, de)
    return meeting(count, account, e, strength, "fq")


def wrong_branch_fp_record(a, b, c, k, u, v, p0, p1):
    """Constructs a general closed four-end record on the 6th pole branch <f,p> = 0, [f,p] != 0
    with det(f,q) != 0 and det(f,n) != 0 (off the <f,p> = 1 chart)."""
    a, b, c, k, u, v, p0, p1 = (Q.of(x) for x in (a, b, c, k, u, v, p0, p1))
    s = a + c / k
    tn = (u, v)
    tq = (u / k, v / k)
    tf = (p0, p1)
    tp = (-s * u - p0, -s * v - p1)
    e = {"f": (pair(1, 0), tf), "p": (pair(1, 0), tp), "n": ((a, b), tn), "q": ((c, -b * k), tq)}
    assert closes([e[x] for x in "fpnq"])
    assert area(e["f"][0], e["p"][0]) == 0 and area(e["f"][1], e["p"][1]) != 0
    assert area(e["f"][0], e["q"][0]) * area(e["f"][1], e["q"][1]) != 0
    assert area(e["f"][0], e["n"][0]) * area(e["f"][1], e["n"][1]) != 0
    return e


def wrong_branch_fp(count, account, strength=1, ends=None):
    """Cleared fp residue on the 6th pole branch <f,p> = 0, [f,p] != 0 (off the <f,p> = 1 chart).
    Accepts any closed 6th-branch record `ends` (defaulting to a canonical integer witness)."""
    if ends is None:
        ends = {"f": (pair(1, 0), pair(1, 0)), "p": (pair(1, 0), pair(0, 1)),
                "n": (pair(1, 1), pair(1, 1)), "q": (pair(-2, -1), pair(1, 1))}
    assert closes([ends[k] for k in "fpnq"]) and area(ends["f"][0], ends["p"][0]) == 0 and area(ends["f"][1], ends["p"][1]) != 0
    return meeting(count, account, ends, strength, "fp")


def scalar_fixed_s_weight(g, s, t, contact):
    """Evaluates the h = 0 self-coupled scalar four-point model g^2 (1/s + 1/t + 1/u) + contact with u = -s - t."""
    g, s, t, contact = (Fr(x) for x in (g, s, t, contact))
    u = -s - t
    return g * g * (Fr(1) / s + Fr(1) / t + Fr(1) / u) + contact


def scalar_fixed_s_limit(g, s, contact):
    """Exact limit as |t| -> infinity at fixed s != 0 of scalar_fixed_s_weight(g, s, t, contact)."""
    g, s, contact = (Fr(x) for x in (g, s, contact))
    return g * g / s + contact


def bare_light_fn_residues(al, be, ga, de, strength=1):
    """Cleared fn residues of the pure bare-light sector (c = 0, 1) on BOTH fn pole branches:
    beta = 0 (<f,n> = 0, [f,n] != 0) and gamma = 0 ([f,n] = 0, <f,n> != 0). All four vanish identically."""
    e_be0 = chart(al, 0, ga, de)
    e_ga0 = chart(al, be, 0, de)
    out = []
    for e in (e_be0, e_ga0):
        det_fn = area(e["f"][0], e["n"][0]) * area(e["f"][1], e["n"][1])
        assert det_fn == 0
        for c in (0, 1):
            out.append(meeting(2, c, e, strength) * det_fn)
    return tuple(out)


def count8_web_check(k1, k2, t3_0, t3_1, scale=1):
    """Checks both count-8 webs without gravity on a closed S = 0 record with [12] = 0, <12> != 0:
      (1) act (8, 8, 8), K = 12, weight (<12>[34])^8 T^2 U^2 / S;
      (2) act (8, 8, 0), K = 8,  weight (<12>[34])^8 / S.
    `scale` applies an internal little-group rescaling (lM, tM) -> (lM/scale, scale*tM) preserving P_M = lM tM^T.
    Returns (ratio_888, ratio_880) of cleared S-residue over A_first * A_second."""
    sc = Q.of(scale)
    l1, l2 = pair(1, 0), pair(0, 1)
    t1, t2 = (Q.of(k1), Q(0)), (Q.of(k2), Q(0))
    lM, tM = (Q.of(k1) / sc, Q.of(k2) / sc), (sc, Q(0))
    l3, l4 = (Q.of(k1), Q.of(k2)), (Q.of(k1), Q.of(k2))
    t3 = (Q.of(t3_0), Q.of(t3_1))
    t4 = (-Q(1) - t3[0], -t3[1])
    ends = [(l1, t1), (l2, t2), (l3, t3), (l4, t4)]
    assert closes(ends) and area(t1, t2) == 0 and area(l1, l2) != 0
    T_inv = area(l1, l4) * area(t1, t4)
    U_inv = area(l1, l3) * area(t1, t3)
    N_val = area(l1, l2) * area(t3, t4)
    a1_888 = act(1, (8, 8, 8), (l1, l2, lM))
    a2_888 = act_other_side(1, (-8, -8, -8), (tM, t3, t4))
    a1_880 = act(1, (8, 8, 0), (l1, l2, lM))
    a2_880 = act_other_side(1, (0, -8, -8), (tM, t3, t4))
    return (N_val ** 8 * T_inv ** 2 * U_inv ** 2) / (a1_888 * a2_888), (N_val ** 8) / (a1_880 * a2_880)


def sewing_sign(count):
    """Pure-real internal sewing weight sigma(c_M) = (-1)^(c_M (c_M - 1) / 2).
    Obeys sigma(-c_M) = (-1)^(c_M) sigma(c_M), matching Koszul J <-> J^c exchange identically."""
    return -1 if ((count * (count - 1)) // 2) % 2 else 1


def graded_perm_sign(src_labels, dst_labels, counts_by_label):
    """Koszul sign (-1)^(# odd-count inversions) bringing external leg order `src_labels` to `dst_labels`."""
    pos = {lbl: idx for idx, lbl in enumerate(dst_labels)}
    seq = [pos[lbl] for lbl in src_labels]
    odd_inv = sum(
        1 for i in range(len(src_labels)) for j in range(i + 1, len(src_labels))
        if seq[i] > seq[j] and (counts_by_label[src_labels[i]] % 2) and (counts_by_label[src_labels[j]] % 2)
    )
    return -1 if odd_inv % 2 else 1


def swap_coupling_sign(K, c_i, c_j):
    """Sign (-1)^(K + c_i c_j) picked up by a 3-point coupling under swapping adjacent slots with counts c_i, c_j."""
    return -1 if (K + c_i * c_j) % 2 else 1


def conjugate_coupling(g, K):
    """Slot-symmetric conjugation (D5): g_tilde(a1', a2', a3') = (-1)^K * conj(g(a1, a2, a3)) in identical slot order."""
    sgn = -1 if K % 2 else 1
    return sgn * Q.of(g).conj()


def soft_from_raw_coupling(g_raw, account):
    """Converts raw quantum-first coupling g(Q, a, a') to soft-factor coupling g_soft = (-1)^(c(c+1)/2) g(Q, a, a')."""
    sgn = -1 if ((account * (account + 1)) // 2) % 2 else 1
    return sgn * Q.of(g_raw)


def raw_from_soft_coupling(g_soft, account):
    """Inverse of `soft_from_raw_coupling`: g(Q, a, a') = (-1)^(c(c+1)/2) g_soft."""
    sgn = -1 if ((account * (account + 1)) // 2) % 2 else 1
    return sgn * Q.of(g_soft)


def rescaled_from_soft_coupling(g_soft, account):
    """Rescaled X^K Y^c coupling g_+ = (-1)^(c+1) g_raw = -sigma(c) g_soft entering `takes_in` / `takes_in_mirror`.
    For universal soft kappa = 1: scalar (c = 0) gives g_+ = -1 and photon (c = 2) gives g_+ = +1."""
    return -sewing_sign(account) * Q.of(g_soft)


def mixed_scalar_photon_fn(kappa=1):
    """Evaluates the mixed scalar (c = 0) + photon (c = 2) graviton-exchange fn residue on BOTH fn branches
    (beta = 0 at chart(1, 0, 1, 1) and gamma = 0 at chart(1, 1, 0, 1)) from a single universal soft coupling `kappa`.
    Derives each vertex independently via both rescaled `takes_in`/`takes_in_mirror` (g_+(0) = -kappa, g_+(2) = +kappa)
    and raw graded sewing (sigma(+-4) * A_L * A_R), asserting exact agreement on both branches (-|kappa|^2), together
    with the bare-light cleared fn residues (0 on both branches).
    Returns (grav_beta0, grav_gamma0, bare_light_beta0, bare_light_gamma0)."""
    kap = Q.of(kappa)
    g_plus_0 = rescaled_from_soft_coupling(kap, 0)
    g_plus_2 = rescaled_from_soft_coupling(kap, 2)
    g_raw_0 = raw_from_soft_coupling(kap, 0)
    g_raw_2 = raw_from_soft_coupling(kap, 2)

    # Branch 1: beta = 0 at (1, 0, 1, 1)
    e1 = chart(1, 0, 1, 1)
    grav_b1_ti = (
        sewing_sign(4)
        * takes_in_mirror(g_plus_0.conj(), 4, 0, e1["f"], (pair(1, 0), pair(0, 1)), going_out(e1["n"]))
        * takes_in(g_plus_2, 4, 2, e1["p"], (pair(1, 0), pair(0, -1)), going_out(e1["q"]))
    )
    L1 = passing_end(e1["f"], e1["n"])
    grav_b1_raw = (
        sewing_sign(4)
        * act_other_side(conjugate_coupling(g_raw_0, 2), (-4, 0, 0), (going_out(L1)[1], e1["n"][1], e1["f"][1]))
        * act(g_raw_2, (4, 2, -2), (L1[0], e1["p"][0], e1["q"][0]))
    )
    assert grav_b1_ti == grav_b1_raw == -kap.size2()
    light_b1 = meeting(2, 0, e1) * determinant(total([e1["f"], e1["n"]]))

    # Branch 2: gamma = 0 at (1, 1, 0, 1)
    e2 = chart(1, 1, 0, 1)
    grav_b2_ti = (
        sewing_sign(-4)
        * takes_in(g_plus_0, 4, 0, e2["f"], (pair(0, 1), pair(-1, 0)), going_out(e2["n"]))
        * takes_in_mirror(g_plus_2.conj(), 4, 2, e2["p"], (pair(0, 1), pair(1, 0)), going_out(e2["q"]))
    )
    L2 = passing_end(e2["f"], e2["n"])
    grav_b2_raw = (
        sewing_sign(-4)
        * act(g_raw_0, (4, 0, 0), (going_out(L2)[0], e2["f"][0], e2["n"][0]))
        * act_other_side(conjugate_coupling(g_raw_2, 2), (-4, -2, 2), (L2[1], e2["q"][1], e2["p"][1]))
    )
    assert grav_b2_ti == grav_b2_raw == -kap.size2()
    light_b2 = meeting(2, 0, e2) * determinant(total([e2["f"], e2["n"]]))

    return grav_b1_ti, grav_b2_ti, light_b1, light_b2


def passing_end(a, b):
    """Exact on-shell intermediate spinor pair M = (l_M, t_M) satisfying l_M t_M^T = P_a + P_b when det(P_a + P_b) = 0."""
    X = (a[0][0] * a[1][0] + b[0][0] * b[1][0], a[0][0] * a[1][1] + b[0][0] * b[1][1])
    Y = (a[0][1] * a[1][0] + b[0][1] * b[1][0], a[0][1] * a[1][1] + b[0][1] * b[1][1])
    assert area(X, Y) == 0, "P_a + P_b is not null"
    if not X[0] and not X[1]:
        return (pair(0, 1), Y)
    j = 0 if X[0] else 1
    return ((Q(1), Y[j] / X[j]), X)


def _transform_end(e, j, d):
    (x, y), (u, v) = e
    h = Q(Fr(2 + j + d, 1 + j))
    d_q = Q(d)
    return ((h * (x + d_q * y), h * y), (u / h, (v - d_q * u) / h))


def _chart_stu(z):
    z = Q.of(z)
    return [
        (pair(1, 0), (z - 1, -z)),
        (pair(0, 1), pair(-1, 1)),
        ((1 - z, Q(1)), pair(1, 0)),
        ((z, Q(-1)), pair(0, 1)),
    ]


def _chart_s0():
    return [
        (pair(1, 0), pair(1, -1)),
        (pair(0, 1), pair(-1, 1)),
        (pair(-1, 1), pair(1, 0)),
        (pair(1, -1), pair(0, 1)),
    ]


def count8_all_branches_check():
    """Checks all 6 pole branches across 5 frame/little-group transformations (30 cuts each, 90 total) for:
      - (8, 8, 8) K = 12 on (+8, +8, -8, -8);
      - (8, 8, 0) K = 8  on (+8, +8, -8, -8);
      - (8, 0, 8) K = 8  on (+8, 0, -8, 0) with amplitude (<12>[23])^8 (1/s + 1/t), t = det(1, 4).
    Returns (total_cuts, failures, ratio_8080)."""
    bases = (_chart_s0(), _chart_stu(0), _chart_stu(1))
    total = failures = 0
    ratio_8080 = None
    for index, base in enumerate(bases):
        for flip in (0, 1):
            for d in range(1, 6):
                a, b, c, e = [_transform_end((v[1], v[0]) if flip else v, j, d) for j, v in enumerate(base)]
                s = area(a[0], b[0]) * area(a[1], b[1])
                u = area(a[0], c[0]) * area(a[1], c[1])
                t = area(a[0], e[0]) * area(a[1], e[1])
                assert (s, u, t)[index] == 0 and sum(v == 0 for v in (s, u, t)) == 1
                N_val = area(a[0], b[0]) * area(c[1], e[1])
                for k_mid in (0, 8):
                    lhs = N_val ** 8 * (t * u) ** (k_mid // 4) if s == 0 else Q(0)
                    rhs = Q(0)
                    if s == 0 and area(a[0], b[0]) != 0:
                        m = passing_end(a, b)
                        rhs = act(1, (8, 8, k_mid), (a[0], b[0], going_out(m)[0])) * act_other_side(1, (-k_mid, -8, -8), (m[1], c[1], e[1]))
                    total += 1
                    failures += (lhs != rhs)
                lhs80 = (area(a[0], b[0]) * area(b[1], c[1])) ** 8 if (s == 0 or t == 0) else Q(0)
                rhs80 = Q(0)
                if s == 0 or t == 0:
                    j_leg, l_leg = (b, e) if s == 0 else (e, b)
                    if area(a[0], j_leg[0]) != 0:
                        m = passing_end(a, j_leg)
                        rhs80 = act(1, (8, 0, 8), (a[0], j_leg[0], going_out(m)[0])) * act_other_side(1, (-8, -8, 0), (m[1], c[1], l_leg[1]))
                total += 1
                failures += (lhs80 != rhs80)
                if lhs80 != 0 and ratio_8080 is None:
                    ratio_8080 = lhs80 / rhs80
    return total, failures, ratio_8080


def graded_sew_verify():
    """Verifies the unified pure-real graded crossing, conjugation, and pole-sewing law:
      1. Actual transformed couplings AND spinor monomials under slot swaps (including (3, 0, 1) <-> (3, 1, 0))
         satisfy A_swap == (-1)^(c2 c3) A_orig on both first-side and conjugate second-side vertices.
      2. Mirror sign g_soft(a') = (-1)^(N/2) g_soft(a) holds for all even N in {2,4,6,8} and all c in -4..4.
      3. All 504 Theorem 3.6 endpoint triples (n=2..8, c=-4..4, K=1..8) verify the exact U-channel Koszul
         permutation (-1)^(c(n+c)), both internal swaps, D5, and sigma(n-c-2K), plus explicit nonzero D_down
         and D_up Count-3 partner multiplets obeying D_down + D_up = |kappa|^2.
      4. Theorem 5.6 h=1 (+5/6) and h=2 (+25/36) s, t, u cuts match (-N^2/t)^h and (-N^2/s)^h identically.
      5. All 180 six-branch factorizations of F_light (c=0,1) and sigma(c)*F_grav (c=0..3) across 5 frame/unit
         transforms match with exact ratio +1.
    Returns dict of counts and exact witness values."""
    # 1. Actual transformed coupling AND monomial on both sides under slot swap (2 <-> 3), including (3,0,1) <-> (3,1,0)
    relabel_failures = 0
    l_sample = (pair(1, 0), pair(0, 1), pair(2, 3))
    t_sample = (pair(1, 2), pair(3, -1), pair(2, 5))
    for c1, c2, c3 in ((3, 0, 1), (3, 1, 0), (2, 1, -1), (4, 3, -3), (3, 2, -1)):
        K = (c1 + c2 + c3) // 2
        g0 = Q(Fr(7, 3), Fr(-2, 5))
        sw = swap_coupling_sign(K, c2, c3)
        g_sw = sw * g0
        koszul_23 = -1 if (c2 * c3) % 2 else 1
        a1_orig = act(g0, (c1, c2, c3), l_sample)
        a1_swap = act(g_sw, (c1, c3, c2), (l_sample[0], l_sample[2], l_sample[1]))
        gt_orig = conjugate_coupling(g0, K)
        gt_swap = conjugate_coupling(g_sw, K)
        a2_orig = act_other_side(gt_orig, (-c1, -c2, -c3), t_sample)
        a2_swap = act_other_side(gt_swap, (-c1, -c3, -c2), (t_sample[0], t_sample[2], t_sample[1]))
        relabel_failures += (a1_swap != koszul_23 * a1_orig) or (a2_swap != koszul_23 * a2_orig) or (gt_swap != sw * gt_orig)

    # 2. Graded bosonic & fermionic mirror sign
    mirror_failures = 0
    for N in (2, 4, 6, 8):
        K = N // 2
        for c in range(-4, 5):
            g_raw = Q(Fr(11, 13), Fr(5, 7))
            g_soft_a = soft_from_raw_coupling(g_raw, c)
            g_raw_ap = swap_coupling_sign(K, c, -c) * g_raw
            g_soft_ap = soft_from_raw_coupling(g_raw_ap, -c)
            mirror_failures += (g_soft_ap != ((-1) ** K) * g_soft_a)

    # 3. All 504 Theorem 3.6 endpoint triples (explicit pU = (-1)^(c(n+c)) + both internal swaps) + explicit nonzero Count-3 multiplets
    tri_plus = lambda x: -1 if ((x * (x + 1)) // 2) % 2 else 1
    thm36_count = thm36_failures = susy_failures = 0
    e0, e1, es0 = _chart_stu(0), _chart_stu(1), _chart_s0()
    MT, MU, LS = passing_end(e0[0], e0[2]), passing_end(e1[0], e1[3]), passing_end(es0[0], es0[1])
    for n in range(2, 9):
        for c in range(-4, 5):
            for K in range(1, 9):
                cts = {1: n, 2: -n, 3: c, 4: -c}
                eta = -1 if K % 2 else 1
                cM_T = n + c - 2 * K
                pT = graded_perm_sign((1, 2, 3, 4), (1, 3, 2, 4), cts)
                assert pT == (-1 if (n * c) % 2 else 1)
                T_c = pT * sewing_sign(cM_T) * eta * (-1 if cM_T % 2 else 1) * act(1, (n, c, -cM_T), (e0[0][0], e0[2][0], going_out(MT)[0])) * act_other_side(1, (cM_T, -n, -c), (MT[1], e0[1][1], e0[3][1]))
                cM_U = n - c - 2 * K
                pU = graded_perm_sign((1, 2, 3, 4), (1, 4, 2, 3), cts)
                assert pU == (-1 if (c * (n + c)) % 2 else 1)
                swap_u_L = -1 if (c * cM_U) % 2 else 1
                swap_u_R = -1 if (n * cM_U) % 2 else 1
                assert swap_u_L * swap_u_R == (-1 if cM_U % 2 else 1)
                U_c = pU * swap_u_L * swap_u_R * sewing_sign(cM_U) * eta * act(1, (n, -cM_U, -c), (e1[0][0], going_out(MU)[0], e1[3][0])) * act_other_side(1, (-n, cM_U, c), (e1[1][1], MU[1], e1[2][1]))
                cL = -2 * K
                S_c = sewing_sign(cL) * eta * (-1 if c % 2 else 1) * act(1, (2 * K, n, -n), (going_out(LS)[0], es0[0][0], es0[1][0])) * act_other_side(1, (-2 * K, -c, c), (LS[1], es0[3][1], es0[2][1]))
                want_T = Q(tri_plus(n) * tri_plus(c) * eta)
                want_U = (-1 if n % 2 else 1) * want_T
                want_S = Q(-1 if (K - n) % 2 else 1)
                thm36_count += 1
                thm36_failures += (T_c != want_T or U_c != want_U or S_c != want_S)
                if n == 3 and K == 2:
                    # Explicit nonzero partner multiplet: kappa = 5, D_down = |3|^2 = 9, D_up = |4i|^2 = 16 -> D_down + D_up = 25 = |kappa|^2
                    kap = Q(5)
                    g_down, g_up = Q(3, 0), Q(0, 4)
                    X_T = g_down.size2()
                    X_U = g_up.size2()
                    X_S = raw_from_soft_coupling(kap, 3) * raw_from_soft_coupling(kap, c).conj()
                    # f(0) = -T_c * X_T, f(1) = -U_c * X_U, lim w f(1/w) = -S_c * X_S; degree 1 requires f(1) - f(0) == lim w f(1/w)
                    susy_failures += ((-U_c * X_U) - (-T_c * X_T) != (-S_c * X_S)) or (X_T + X_U != kap.size2())

    # 4. Theorem 5.6 h=1 (+5/6) and h=2 (+25/36) exact s, t, u cuts
    e_s = [(pair(1, 0), pair(2, 0)), (pair(0, 1), pair(3, 0)), (pair(2, 3), pair(1, 5)), (pair(2, 3), pair(-2, -5))]
    e_t = [(pair(2, 3), pair(1, 5)), (pair(1, 0), pair(2, 0)), (pair(0, 1), pair(3, 0)), (pair(2, 3), pair(-2, -5))]
    e_u = [(t, l) for l, t in (e_t[0], e_t[1], e_t[3], e_t[2])]
    Ls, Mt, Mu = passing_end(e_s[0], e_s[1]), passing_end(e_t[0], e_t[3]), passing_end(e_u[0], e_u[2])
    h_vals = {}
    h_failures = 0
    for h in (1, 2):
        eta = -1 if h % 2 else 1
        Ns = area(e_s[0][0], e_s[1][0]) * area(e_s[2][1], e_s[3][1])
        sew_s = sewing_sign(2 * h) * eta * act(1, (2 * h, 2 * h, -2 * h), (e_s[0][0], e_s[1][0], going_out(Ls)[0])) * act_other_side(1, (2 * h, -2 * h, -2 * h), (Ls[1], e_s[2][1], e_s[3][1]))
        tgt_s = (-Ns * Ns / (area(e_s[0][0], e_s[3][0]) * area(e_s[0][1], e_s[3][1]))) ** h
        Nt = area(e_t[0][0], e_t[1][0]) * area(e_t[2][1], e_t[3][1])
        sew_t = sewing_sign(2 * h) * eta * act_other_side(1, (-2 * h, -2 * h, 2 * h), (e_t[3][1], going_out(Mt)[1], e_t[0][1])) * act(1, (2 * h, 2 * h, -2 * h), (e_t[1][0], Mt[0], e_t[2][0]))
        tgt_t = (-Nt * Nt / (area(e_t[0][0], e_t[1][0]) * area(e_t[0][1], e_t[1][1]))) ** h
        Nu = area(e_u[0][0], e_u[1][0]) * area(e_u[2][1], e_u[3][1])
        sew_u = sewing_sign(-2 * h) * eta * act(1, (2 * h, 2 * h, -2 * h), (e_u[0][0], going_out(Mu)[0], e_u[2][0])) * act_other_side(1, (-2 * h, -2 * h, 2 * h), (e_u[3][1], Mu[1], e_u[1][1]))
        tgt_u = (-Nu * Nu / (area(e_u[0][0], e_u[1][0]) * area(e_u[0][1], e_u[1][1]))) ** h
        h_vals[h] = sew_s
        h_failures += (sew_s != tgt_s or sew_t != tgt_t or sew_u != tgt_u)

    # 5. All 180 six-branch factorizations of F_light (c=0,1) and sigma(c)*F_grav (c=0..3)
    branch_count = branch_failures = 0
    for N in (2, 4):
        K = N // 2
        eta = -1 if K % 2 else 1
        for c in range(N):
            cts = {"f": c, "p": N, "n": -c, "q": -N}
            g_c, g_4 = tri_plus(c), tri_plus(4)
            for k, base in enumerate((e0, e1, es0)):
                for flip in (0, 1):
                    for d in range(1, 6):
                        p, q, f, n = [_transform_end((v[1], v[0]) if flip else v, j, d) for j, v in enumerate(base)]
                        ends_d = {"f": f, "p": p, "n": n, "q": q}
                        ch_name = ("fp", "fq", "fn")[k]
                        if N == 2 and ch_name == "fn":
                            det_fn = area(f[0], n[0]) * area(f[1], n[1])
                            target_res = meeting(2, c, ends_d) * det_fn
                        else:
                            target_res = meeting(N, c, ends_d, without=ch_name)
                            if N == 4:
                                target_res = sewing_sign(c) * target_res
                        if k == 0:
                            if area(f[0], p[0]) == 0:
                                sew = Q(0)
                            else:
                                M = passing_end(f, p)
                                p_s = graded_perm_sign(("f", "p", "n", "q"), ("f", "p", "n", "q"), cts)
                                sew = p_s * sewing_sign(c) * eta * (g_c * g_c) * (-1 if c % 2 else 1) * act(1, (N, c, -c), (p[0], f[0], going_out(M)[0])) * act_other_side(1, (-N, -c, c), (q[1], n[1], M[1]))
                        elif k == 1:
                            if area(f[1], q[1]) == 0:
                                sew = Q(0)
                            else:
                                M = passing_end(f, q)
                                p_s = graded_perm_sign(("f", "p", "n", "q"), ("f", "q", "p", "n"), cts)
                                sew = p_s * sewing_sign(c) * eta * (g_c * g_c) * (-1 if c % 2 else 1) * act_other_side(1, (-N, -c, c), (q[1], going_out(M)[1], f[1])) * act(1, (N, c, -c), (p[0], M[0], n[0]))
                        else:
                            if N == 2:
                                sew = Q(0)
                            else:
                                p_s = graded_perm_sign(("f", "p", "n", "q"), ("f", "n", "p", "q"), cts)
                                L = passing_end(f, n)
                                if area(p[0], q[0]) != 0:
                                    sew = p_s * sewing_sign(4) * eta * g_c * g_4 * (-1 if c % 2 else 1) * act_other_side(1, (-4, -c, c), (going_out(L)[1], n[1], f[1])) * act(1, (4, 4, -4), (L[0], p[0], q[0]))
                                else:
                                    sew = p_s * sewing_sign(-4) * eta * g_c * g_4 * act(1, (4, c, -c), (going_out(L)[0], f[0], n[0])) * act_other_side(1, (-4, -4, 4), (L[1], q[1], p[1]))
                        branch_count += 1
                        branch_failures += (target_res != sew)

    return {
        "relabel_failures": relabel_failures,
        "mirror_failures": mirror_failures,
        "thm36_count": thm36_count,
        "thm36_failures": thm36_failures,
        "susy_failures": susy_failures,
        "h1_s_residue": h_vals[1],
        "h2_s_residue": h_vals[2],
        "h_failures": h_failures,
        "branch_count": branch_count,
        "branch_failures": branch_failures,
    }


def places(count, account, al, be, ga, de, strength=1, own=None, include_wrong_branch=False):
    """The places where one more particle can stand between two parts of the process. For each one a pair: determinant times weight, and the
    product of the two acts. The two have to agree. `own` is the strength with which the quantum takes in its own kind.
      after    the account, after it met q (<f,q>=0)      before   the account, after it met p (fp=0)
      after_other_branch  the opposite [f,q]=0 branch (alpha=0; expected 0 when account < count)
      passing  a quantum that goes from the account to the other quantum, by its two hands (count 4 only)"""
    g = Q.of(strength)
    k = g if own is None else Q.of(own)
    al, be, ga, de = (Q.of(x) for x in (al, be, ga, de))
    out = {}
    e = chart(al, be, ga, 0)
    middle = (pair(1, 0), (-al, Q(0)))
    out["after"] = (meeting(count, account, e, g, "fq"),
                    takes_in_mirror(g.conj(), count, account, e["f"], e["q"], middle) * takes_in(g, count, account, middle, e["p"], going_out(e["n"])))
    if include_wrong_branch:
        out["after_other_branch"] = (wrong_branch_fq(count, account, be, ga, de, g), Q(0))
    e = chart(al, be, ga, be * ga / al)
    middle = ((Q(1), be / al), (-al, -ga))
    out["before"] = (meeting(count, account, e, g, "fp"),
                     takes_in(g, count, account, e["f"], e["p"], middle) * takes_in_mirror(g.conj(), count, account, middle, e["q"], going_out(e["n"])))
    if count == 4:
        e = chart(al, 0, ga, de)
        given, taken = (pair(1, 0), (Q(0), ga)), (pair(1, 0), (Q(0), -ga))
        out["passing, one hand"] = (meeting(count, account, e, g, "fn"),
                                    takes_in_mirror(g.conj(), count, account, e["f"], given, going_out(e["n"])) * takes_in(k, count, count, e["p"], taken, going_out(e["q"])))
        e = chart(al, be, 0, de)
        given, taken = (pair(0, 1), (-be, Q(0))), (pair(0, 1), (be, Q(0)))
        out["passing, other hand"] = (meeting(count, account, e, g, "fn"),
                                      takes_in(g, count, account, e["f"], given, going_out(e["n"])) * takes_in_mirror(k.conj(), count, count, e["p"], taken, going_out(e["q"])))
    return out


# ----------------------------------------------------------------------------------------------- quanta that act on their own kind

def own_relations(helicity, S, T, U):
    """What the process of four quanta of one helicity asks of the strengths, summed over the kinds in the middle of each of the three places"""
    if helicity == 0:
        return S == 0
    if helicity == 1:
        return S == T - U
    if helicity == 2:
        return S == T == U
    return S == T == U == 0


def own_ledger_closes(helicity, table, signs=None):
    """`table[a][b][c]`: the strength with which kinds a and b meet and kind c passes. The act with every hand reversed has the conjugate
    strength. Exchanging two like quanta brings the sign (-1)^helicity. `signs` may count a kind in the middle negatively; that is not
    allowed in nature and is here as an impostor."""
    n = len(table)
    s = signs or [1] * n
    c = [[[Q.of(x) for x in row] for row in face] for face in table]
    turn = (-1) ** helicity
    if any(c[b][a][e] != turn * c[a][b][e] for a in range(n) for b in range(n) for e in range(n)):
        return False
    r = range(n)
    for a, b, x, d in itertools.product(r, repeat=4):
        S = sum((s[e] * c[a][b][e] * c[x][d][e].conj() for e in r), Q(0))
        T = sum((s[e] * c[d][e][a].conj() * c[b][e][x] for e in r), Q(0))
        U = sum((s[e] * c[a][e][x] * c[d][e][b].conj() for e in r), Q(0))
        if not own_relations(helicity, S, T, U):
            return False
    return True


def is_empty(table):
    return not any(x != 0 for face in table for row in face for x in row)


def turning_table(kinds=3, strength=1):
    """three kinds with the strengths of the turns in space"""
    t = [[[0] * kinds for _ in range(kinds)] for _ in range(kinds)]
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        t[a][b][c], t[b][a][c] = strength, -strength
    return t


def table_of_three(M):
    """the general table of three kinds that changes sign when the two that meet change places"""
    t = [[[0] * 3 for _ in range(3)] for _ in range(3)]
    for k, (a, b) in enumerate(((1, 2), (2, 0), (0, 1))):
        t[a][b] = list(M[k])
        t[b][a] = [-x for x in M[k]]
    return t


def killing_matrix(table):
    """Full Killing form matrix B_ij = tr(ad_i ad_j) = sum_{u,v} c[i][u][v] c[j][v][u] of a real Lie-bracket table."""
    r = range(len(table))
    return [[sum(table[i][u][v] * table[j][v][u] for u in r for v in r) for j in r] for i in r]


def killing_diagonal(table):
    """Diagonal entries B_ii of the real Lie-bracket Killing form."""
    B = killing_matrix(table)
    return tuple(B[i][i] for i in range(len(B)))


def det3(M):
    """Exact determinant of a 3 by 3 matrix."""
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def jacobi_holds(table):
    """Verifies the exact Jacobi identity for a real antisymmetric structure-constant table."""
    r = range(len(table))
    for a in r:
        for b in r:
            for d in r:
                for x in r:
                    tot = sum(table[a][b][e] * table[e][d][x] + table[b][d][e] * table[e][a][x] + table[d][a][e] * table[e][b][x] for e in r)
                    if tot != 0:
                        return False
    return True


def unitary_to_so3(M):
    """Constructs an explicit exact Gaussian-rational unitary matrix U in U(3) (entries in Q(i), zero floats)
    satisfying U^T M U = I for any symmetric real orthogonal 3 by 3 matrix M with entries in {-1, 0, 1}.
    Under the unitary species basis change c'_{abc} = sum_{p,q,r} U_{pa} U_{qb} conj(U_{rc}) c_{pqr},
    every surviving ternary table rotates to a unit phase in {1, -1, i, -i} times epsilon_{abc}."""
    r = range(3)
    U1 = [[Q(1 if a == b else 0) for b in r] for a in r]
    off = [(i, j) for i in r for j in range(i + 1, 3) if M[i][j] != 0]
    if off:
        i, j = off[0]
        p, m = Q(Fr(1, 2), Fr(1, 2)), Q(Fr(1, 2), Fr(-1, 2))
        U1[i][i], U1[i][j] = p, m
        U1[j][i], U1[j][j] = m, p
    D = [[sum((U1[p][a] * M[p][q] * U1[q][b] for p in r for q in r), Q(0)) for b in r] for a in r]
    assert all(D[a][b] == 0 for a in r for b in r if a != b)
    U2 = [[Q(0)] * 3 for _ in r]
    for a in r:
        assert D[a][a] in (Q(1), Q(-1))
        U2[a][a] = Q(1) if D[a][a] == Q(1) else Q(0, 1)
    U = [[sum((U1[a][k] * U2[k][b] for k in r), Q(0)) for b in r] for a in r]
    assert all(sum((U[k][i].conj() * U[k][j] for k in r), Q(0)) == (Q(1) if i == j else Q(0)) for i in r for j in r)
    return U


def verify_unitary_so3_equivalence(M):
    """Verifies explicitly in exact Gaussian rationals that table_of_three(M) rotates by a unitary U in U(3)
    to phase * turning_table(3, 1) with |phase|^2 = 1. Returns the unit phase."""
    r = range(3)
    c = table_of_three(M)
    U = unitary_to_so3(M)
    eps = turning_table(3, 1)
    c_rot = [[[sum((U[p][a] * U[q][b] * U[rr][cc].conj() * c[p][q][rr] for p in r for q in r for rr in r if c[p][q][rr]), Q(0))
               for cc in r] for b in r] for a in r]
    phase = c_rot[0][1][2]
    assert phase.size2() == 1
    assert all(c_rot[a][b][cc] == phase * eps[a][b][cc] for a in r for b in r for cc in r)
    return phase


def classify_tables_of_three():
    """All nonzero antisymmetric tables of three kinds with entries in {-1, 0, 1} solving S = T - U at count 2,
    classified both by the FULL real-bracket Killing matrix B_ij = tr(ad_i ad_j) and by exact unitary species
    equivalence: (tried, closed, compact_so3, split_sl2r, degenerate_solvable).
    All 20 survivors satisfy Jacobi, rank(M) = rank(B) = 3, B^2 = 4I, det(B) = -8, and EVERY ONE of the 20 is
    explicitly unitarily equivalent (via exact U in U(3) over Q(i)) to a phase times compact so(3) epsilon_{abc}.
    Read naively as real structure constants without species rotation, 2 have trace -6 (so(3)), 18 have trace +2
    (sl(2,R)), and 0 are degenerate solvable."""
    tried = closed = compact = split = degenerate = 0
    r = range(3)
    for v in itertools.product((-1, 0, 1), repeat=9):
        if not any(v):
            continue
        tried += 1
        M = (v[0:3], v[3:6], v[6:9])
        c = table_of_three(M)
        good = True
        for a, b, x, d in itertools.product(r, repeat=4):
            S = sum(c[a][b][e] * c[x][d][e] for e in r)
            T = sum(c[d][e][a] * c[b][e][x] for e in r)
            U = sum(c[a][e][x] * c[d][e][b] for e in r)
            if S != T - U:
                good = False
                break
        if good:
            closed += 1
            assert jacobi_holds(c)
            verify_unitary_so3_equivalence(M)
            B = killing_matrix(c)
            dB = det3(B)
            if dB == 0 or rank(M) < 3 or rank(B) < 3:
                degenerate += 1
            else:
                assert dB == -8 and all(sum(B[i][k] * B[k][j] for k in r) == (4 if i == j else 0) for i in r for j in r)
                tr = sum(B[i][i] for i in r)
                if tr == -6:
                    compact += 1
                elif tr == 2:
                    split += 1
                else:
                    raise AssertionError(f"unexpected Killing trace {tr}")
    return tried, closed, compact, split, degenerate


def closed_tables_of_three():
    """All tables of three kinds with the numbers -1, 0, 1 at count two, and how many of them close."""
    tried, closed, *_ = classify_tables_of_three()
    return tried, closed


def own_weight(helicity, ends, T=1, U=1):
    """The weight of four quanta with D1 counts (+2h, +2h, -2h, -2h) for ends (1, 2, 3, 4), using carrier
    N = <12>[34]. T and U are the channel sums over intermediate species between (1,4) and (1,3)."""
    a, b = (lambda i, j: area(ends[i][0], ends[j][0])), (lambda i, j: area(ends[i][1], ends[j][1]))
    s, t, u = a(0, 1) * b(0, 1), a(0, 3) * b(0, 3), a(0, 2) * b(0, 2)
    N = a(0, 1) * b(2, 3)
    return (-N * N / s) ** helicity * (Q.of(T) / t + Q.of(U) / u)


def own_size_square(helicity, ends, T=1, U=1):
    """The square of the size of own_weight for real ends, with the pairs l and t of every end brought to the same length. Then the size does not
    depend on the units in which the ends are written."""
    unit = [root((t[0].size2() + t[1].size2()) / (l[0].size2() + l[1].size2())) for l, t in ends]
    return own_weight(helicity, ends, T=T, U=U).size2() * (unit[0] * unit[1] / (unit[2] * unit[3])) ** (2 * helicity)


def invariants(ends):
    """<12>[12], <14>[14], <13>[13] and <12>[34]"""
    a, b = (lambda i, j: area(ends[i][0], ends[j][0])), (lambda i, j: area(ends[i][1], ends[j][1]))
    return a(0, 1) * b(0, 1), a(0, 3) * b(0, 3), a(0, 2) * b(0, 2), a(0, 1) * b(2, 3)


def order_at_the_third_place(helicity):
    """Order of the infinity of own_weight at s = 0, for one kind of quantum, where t = -u. It has to be 1: one more quantum stands there.
    (1/t + 1/u) = -s/(t u), so for one kind the order is helicity - 1."""
    return helicity - 1


# ----------------------------------------------------------------------------------------------- charges of the family

def charges_of(up, down, neutrino, electron):
    return {"up": Fr(up), "down": Fr(down), "neutrino": Fr(neutrino), "electron": Fr(electron), "proton": 2 * Fr(up) + Fr(down), "neutron": Fr(up) + 2 * Fr(down)}


def ring_sums(up, down, neutrino, electron, colors=3):
    """The sums that a closed ring of accounts asks to vanish, because a quantum does not remember who gave it out. Left hands count plus, right
    hands minus. The weak quanta read left hands only. The neutrino has one hand.
      weak      two weak quanta and light: every member of a left-handed pair with its charge
      light     three quanta of light: cubes of the charges
      gravity   light and two quanta of count 4: the charges themselves"""
    u, d, v, e = (Fr(x) for x in (up, down, neutrino, electron))
    left = [(colors, u), (colors, d), (1, v), (1, e)]
    right = [(colors, u), (colors, d), (1, e)]
    return {"weak": sum(n * x for n, x in left),
            "light": sum(n * x ** 3 for n, x in left) - sum(n * x ** 3 for n, x in right),
            "gravity": sum(n * x for n, x in left) - sum(n * x for n, x in right)}


def solve_family(step=1, colors=3):
    """The one solution of: up - down = neutrino - electron = step, the light ring and the weak ring. The light ring is neutrino^3 = 0."""
    neutrino = Fr(0)
    electron = neutrino - step
    # colors (up + down) + neutrino + electron = 0  and  up - down = step
    both = -(neutrino + electron) / colors
    return (both + step) / 2, (both - step) / 2, neutrino, electron


# ----------------------------------------------------------------------------------------------- the mark that stays

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def across(v, n):
    """the part of v that is perpendicular to the line of sight n"""
    along = dot(n, v)
    return tuple(a - along * b for a, b in zip(v, n))


def push(comes_in, goes_out, n):
    """What a burst of light leaves behind, seen from the direction n: sum of charge * velocity across / (1 - n.v), out less in.
    Each particle is (charge, energy, velocity), the speed of light is 1."""
    out = [Fr(0)] * 3
    for sign, side in ((-1, comes_in), (1, goes_out)):
        for q, _, v in side:
            w = across(v, n)
            for i in range(3):
                out[i] += sign * q * w[i] / (1 - dot(n, v))
    return tuple(out)


def stretch(comes_in, goes_out, n):
    """The same for gravity: sum of energy * (velocity across) (velocity across) / (1 - n.v), out less in, without its trace."""
    out = [[Fr(0)] * 3 for _ in range(3)]
    for sign, side in ((-1, comes_in), (1, goes_out)):
        for _, energy, v in side:
            w = across(v, n)
            size = dot(w, w)
            for i in range(3):
                for j in range(3):
                    out[i][j] += sign * energy * (w[i] * w[j] - size * ((1 if i == j else 0) - n[i] * n[j]) / 2) / (1 - dot(n, v))
    return tuple(tuple(r) for r in out)


def length2(x):
    """sum of the squares of all numbers in a vector or a table"""
    return sum(length2(y) for y in x) if isinstance(x, (tuple, list)) else x * x


def closing_totals(side):
    """(charge, energy, momentum) of a list of particles"""
    return sum(q for q, _, _ in side), sum(e for _, e, _ in side), tuple(sum(e * v[i] for _, e, v in side) for i in range(3))


# ----------------------------------------------------------------------------------------------- bodies with mass

def vector(energy, *momentum):
    return tuple(Fr(x) for x in (energy, *momentum))


def mass2(p):
    return p[0] ** 2 - p[1] ** 2 - p[2] ** 2 - p[3] ** 2


def light_on_body(mass, energy):
    """Light of this energy moves along z, meets a body at rest and leaves along x. [(body, light) in, (body, light) out]"""
    m, e = Fr(mass), Fr(energy)
    after = e * m / (m + e)
    return [vector(m, 0, 0, 0), vector(e, 0, 0, e)], [vector(m + e - after, -after, 0, e), vector(after, after, 0, 0)]


def bodies_meet(m1, m2, momentum, cosine, sine):
    """two bodies with opposite momenta along z leave at an angle, with the same energies"""
    p, c, s = Fr(momentum), Fr(cosine), Fr(sine)
    e1, e2 = root(Fr(m1) ** 2 + p * p), root(Fr(m2) ** 2 + p * p)
    return [vector(e1, 0, 0, p), vector(e2, 0, 0, -p)], [vector(e1, p * s, 0, p * c), vector(e2, -p * s, 0, -p * c)]


def root(x):
    """the square root of a fraction, when it is a fraction"""
    a, b = math.isqrt(x.numerator), math.isqrt(x.denominator)
    if a * a != x.numerator or b * b != x.denominator:
        raise ValueError(f"{x} is not the square of a fraction")
    return Fr(a, b)


def free_in_web(kinds, exchanges):
    """Count 4 for bodies: the strengths, one for each kind, for which strength * four-vector adds up before and after every exchange.
    An exchange is (names, four-vectors in, four-vectors out). Returns a basis."""
    rows = []
    for names, before, after in exchanges:
        for i in range(4):
            row = [Fr(0)] * len(kinds)
            for name, p, r in zip(names, before, after):
                row[kinds.index(name)] += p[i] - r[i]
            rows.append(row)
    return null_space(rows, len(kinds))


def body_reading(p, m):
    """The product of m copies of a four-vector, seen by every light-like direction that a quantum can probe: contracted with m copies of a
    null vector. m = 0: one number. m = 1: the four-vector. m = 2: the nine numbers without trace."""
    if m == 0:
        return [Fr(1)]
    if m == 1:
        return list(p)
    if m == 2:
        trace = mass2(p)
        eta = (1, -1, -1, -1)
        return [p[i] * p[j] - (Fr(eta[i], 4) * trace if i == j else 0) for i in range(4) for j in range(i, 4)]
    raise ValueError("only m = 0, 1, 2")


def free_for_bodies(before, after, m):
    """how many strengths, one per end, let the reading add up"""
    columns = [body_reading(p, m) for p in before] + [[-x for x in body_reading(p, m)] for p in after]
    return len(null_space([list(r) for r in zip(*columns)], len(columns)))
