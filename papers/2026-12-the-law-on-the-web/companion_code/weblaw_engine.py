"""The Web Law, as a small calculator.

Standard library only. Every function that is built from + - * / works on
  * ordinary complex floats, and
  * exact numbers: int, Fraction, and Gaussian rationals (class CQ below).

Words used here
  entry        a pair of complex numbers (l0, l1) that an account has written
  other side   a second pair that belongs to the entry; entry (x) other side is a 2 by 2 total
  credit       other side = + complex conjugate of the entry (written forward in time)
  debt         other side = - complex conjugate of the entry (written backward in time)
  area         <u, v> = u0 v1 - u1 v0
  act          an account that goes from its last entry l to its next entry n weighs g / <l, n>
  exchange     two acts, with <u, v><v, u> of the two starting entries in front
  cost         J = 2 b c / det for the exchange matrix [[a, b], [c, d]]
  quantum      an entry of light: read and used up ("in"), or written and left standing ("out")
  history      one way to write the record: an order of the meetings in every book, and for every
               entry in the middle that nobody recorded one posting that passes it

Dictionary to momenta: entry (x) mirror = p0 - p.sigma, so an entry in credit is a left-handed
particle of momentum p, with its own phase.
"""
from __future__ import annotations

import cmath
import math
from fractions import Fraction
from itertools import combinations, product

__version__ = "1.0.0"


# ----------------------------------------------------------------------------------------------
# 0. Exact complex numbers
# ----------------------------------------------------------------------------------------------

class CQ:
    """A Gaussian rational (a + b i) / d with integers a, b, d, d > 0 and no common factor. Exact."""

    __slots__ = ("a", "b", "d")

    def __init__(self, re=0, im=0):
        re, im = Fraction(re), Fraction(im)
        d = re.denominator * im.denominator // math.gcd(re.denominator, im.denominator)
        self.a, self.b, self.d = re.numerator * (d // re.denominator), im.numerator * (d // im.denominator), d

    @staticmethod
    def _of(a, b, d):
        """(a + b i) / d in lowest terms; d is not zero"""
        g = math.gcd(a, b, d)
        if d < 0:
            g = -g
        x = CQ.__new__(CQ)
        x.a, x.b, x.d = (a, b, d) if g == 1 else (a // g, b // g, d // g)
        return x

    @staticmethod
    def of(x):
        if isinstance(x, CQ):
            return x
        if isinstance(x, int):
            return CQ._of(x, 0, 1)
        return CQ(x)

    @property
    def re(self):
        return Fraction(self.a, self.d)

    @property
    def im(self):
        return Fraction(self.b, self.d)

    def __add__(self, o):
        o = CQ.of(o)
        if self.d == o.d:
            return CQ._of(self.a + o.a, self.b + o.b, self.d)
        return CQ._of(self.a * o.d + o.a * self.d, self.b * o.d + o.b * self.d, self.d * o.d)

    __radd__ = __add__

    def __neg__(self):
        return CQ._of(-self.a, -self.b, self.d)

    def __sub__(self, o):
        o = CQ.of(o)
        if self.d == o.d:
            return CQ._of(self.a - o.a, self.b - o.b, self.d)
        return CQ._of(self.a * o.d - o.a * self.d, self.b * o.d - o.b * self.d, self.d * o.d)

    def __rsub__(self, o):
        return CQ.of(o) - self

    def __mul__(self, o):
        o = CQ.of(o)
        return CQ._of(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a, self.d * o.d)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = CQ.of(o)
        n = o.a * o.a + o.b * o.b
        if n == 0:
            raise ZeroDivisionError("division by zero in CQ")
        return CQ._of((self.a * o.a + self.b * o.b) * o.d, (self.b * o.a - self.a * o.b) * o.d, n * self.d)

    def __rtruediv__(self, o):
        return CQ.of(o) / self

    def __pow__(self, n):
        out = CQ(1)
        for _ in range(abs(n)):
            out = out * self
        return out if n >= 0 else 1 / out

    def __eq__(self, o):
        if not isinstance(o, CQ):
            if isinstance(o, int):
                return self.b == 0 and self.d == 1 and self.a == o
            o = CQ.of(o)
        return self.a == o.a and self.b == o.b and self.d == o.d

    def __hash__(self):
        return hash((self.a, self.b, self.d))

    def conjugate(self):
        return CQ._of(self.a, -self.b, self.d)

    def __complex__(self):
        return complex(self.a / self.d, self.b / self.d)

    def __abs__(self):
        return abs(complex(self))

    def __repr__(self):
        return f"({self.re} + {self.im} i)"


EXACT = (int, Fraction, CQ)


def is_exact(x):
    return isinstance(x, EXACT)


# ----------------------------------------------------------------------------------------------
# 1. Pairs and 2 by 2 totals
# ----------------------------------------------------------------------------------------------

def area(u, v):
    """<u, v>"""
    return u[0] * v[1] - u[1] * v[0]


def tensor(u, v):
    """entry (x) other side"""
    return ((u[0] * v[0], u[0] * v[1]), (u[1] * v[0], u[1] * v[1]))


def plus(*Ms):
    return tuple(tuple(sum((M[i][j] for M in Ms[1:]), Ms[0][i][j]) for j in (0, 1)) for i in (0, 1))


def scaled(c, M):
    return tuple(tuple(c * M[i][j] for j in (0, 1)) for i in (0, 1))


def det(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def pair_plus(u, v, c=1):
    """u + c v"""
    return (u[0] + c * v[0], u[1] + c * v[1])


def conj(z):
    return z.conjugate() if hasattr(z, "conjugate") else z


def size2(z):
    """squared size, exact when z is exact"""
    if is_exact(z):
        z = CQ.of(z)
        return Fraction(z.a * z.a + z.b * z.b, z.d * z.d)
    return abs(z) ** 2


def mirror(u, side=1):
    """the other side of an entry on record: + its complex conjugate in credit, - in debt"""
    return (side * conj(u[0]), side * conj(u[1]))


# ----------------------------------------------------------------------------------------------
# 2. One act and one exchange
# ----------------------------------------------------------------------------------------------

def act(g, last, nxt):
    """The law of one act: g / <last entry, next entry>."""
    return g / area(last, nxt)


def front(u, v):
    """What stands in front of two acts: the two areas between the entries they start from."""
    return area(u, v) * area(v, u)


def exchange_by_acts(g1, g2, u, v, u2, v2):
    """One exchange. Account 1 goes u -> u2, account 2 goes v -> v2."""
    return front(u, v) * act(g1, u, u2) * act(g2, v, v2)


def exchange_matrix(u, v, u2, v2):
    """[[a, b], [c, d]] with u2 = a u + b v and v2 = c u + d v."""
    D = area(u, v)
    return ((area(u2, v) / D, area(u, u2) / D), (area(v2, v) / D, area(u, v2) / D))


def cost(A):
    """J = 2 b c / det"""
    return 2 * A[0][1] * A[1][0] / det(A)


def price(A):
    """half the sum of the four squared sizes, less one"""
    s = sum(size2(x) for row in A for x in row)
    return s / 2 - 1


def chance(J, gg=1):
    """4 (g1 g2)^2 / J^2"""
    return 4 * gg * gg / (J * J)


def kind_of(J):
    """turn: -2 < J < 0;  boost: J >= 0;  trade: J <= -2."""
    if J >= 0:
        return "boost"
    return "trade" if J <= -2 else "turn"


def price_of_cost(J):
    """0 for a turn, J for a boost, -J - 2 for a trade"""
    k = kind_of(J)
    return {"turn": 0 * J, "boost": J, "trade": -J - 2}[k]


def rapidity_of_price(p):
    """price = cosh r - 1"""
    return math.acosh(1 + float(p))


def deflection_of_rapidity(r):
    """2 arctan(sinh(r/2))"""
    return 2 * math.atan(math.sinh(r / 2))


def cost_at_angle(kind, theta):
    """Two accounts that meet head on; theta is the angle by which account 1 is deflected
    (for a trade: the angle from the pair used up to the pair made)."""
    x = math.sin(theta / 2) ** 2
    if kind == "turn":
        return -2 * x
    if kind == "boost":
        return 2 * x / (1 - x)
    if kind == "trade":
        return -2 / (1 - x)
    raise ValueError(kind)


def angle_at_cost(kind, J):
    if kind == "turn":
        return 2 * math.asin(math.sqrt(-J / 2))
    if kind == "boost":
        return 2 * math.atan(math.sqrt(J / 2))
    if kind == "trade":
        return 2 * math.atan(math.sqrt((-J - 2) / 2))
    raise ValueError(kind)


# ----------------------------------------------------------------------------------------------
# 3. Records with real momenta
# ----------------------------------------------------------------------------------------------

def entry(energy, theta, phi=0.0, phase=0.0):
    """The entry of a light-like momentum with this energy and direction, with an own phase."""
    s = math.sqrt(2 * energy)
    f = cmath.exp(1j * phase)
    return (-s * math.sin(theta / 2) * cmath.exp(-1j * phi) * f, s * math.cos(theta / 2) * f)


def momentum(l):
    """(p0, px, py, pz) of entry (x) mirror = p0 - p.sigma"""
    z = l[1] * conj(l[0])
    a, b = abs(l[0]) ** 2, abs(l[1]) ** 2
    return ((a + b) / 2, -z.real, -z.imag, (b - a) / 2)


KINDS = ("turn", "boost", "trade")
SIDES = {"turn": ((1, 1), (1, 1)), "boost": ((1, -1), (1, -1)), "trade": ((1, -1), (-1, 1))}


def two_body(kind, theta, energy=1.0, phases=(0.0, 0.0, 0.0, 0.0), phi=0.0):
    """Entries of one exchange, head on, read along the books.

    In time: 1 and 2 come in along +z and -z, 3 goes out at theta, 4 opposite to 3.
      turn    two accounts in credit:     1 -> 3,  2 -> 4
      boost   a credit and a debt:        1 -> 3,  4 -> 2   (the debt's book runs backward in time)
      trade   a pair used up, a pair made: 1 -> 2, 4 -> 3
    Returns (u, v, u2, v2) and their sides."""
    l1 = entry(energy, 0.0, 0.0, phases[0])
    l2 = entry(energy, math.pi, 0.0, phases[1])
    l3 = entry(energy, theta, phi, phases[2])
    l4 = entry(energy, math.pi - theta, phi + math.pi, phases[3])
    es = {"turn": (l1, l2, l3, l4), "boost": (l1, l4, l3, l2), "trade": (l1, l4, l2, l3)}[kind]
    return es, SIDES[kind]


# ----------------------------------------------------------------------------------------------
# 4. Two electrons: the asymmetry
# ----------------------------------------------------------------------------------------------

def _no_front(u, v, u2, v2):
    return act(1, u, u2) * act(1, v, v2)


def rates_of(l1, l2, l3, l4, rule="law"):
    """Rates of two electrons l1, l2 -> l3, l4 for equal and for opposite hands, strengths one.

    A left-handed electron is an account in credit, a right-handed one an account in debt.
    Equal hands: nobody can say which next entry is whose, so the two readings are subtracted.
    Opposite hands: the two are told apart, so the two chances are added.
    rule: 'law', 'no_front' (the two areas in front are left out), 'plus' (the readings are added),
          'apart' (equal hands, chances added)."""
    w = _no_front if rule == "no_front" else (lambda *e: exchange_by_acts(1, 1, *e))
    a, b = w(l1, l2, l3, l4), w(l1, l2, l4, l3)
    if rule == "plus":
        equal = size2(a + b)
    elif rule == "apart":
        equal = size2(a) + size2(b)
    else:
        equal = size2(a - b)
    return equal, size2(w(l1, l4, l3, l2)) + size2(w(l1, l3, l4, l2))


def electron_rates(theta, rule="law", energy=1.0, phases=(0.0, 0.0, 0.0, 0.0)):
    """The same, head on at angle theta with this energy each."""
    return rates_of(entry(energy, 0.0, 0.0, phases[0]), entry(energy, math.pi, 0.0, phases[1]),
                    entry(energy, theta, 0.0, phases[2]), entry(energy, math.pi - theta, math.pi, phases[3]), rule)


def right_angle_entries():
    """Four entries of a right-angle event in exact numbers: (1 + i)/2 has the size 1/sqrt(2)."""
    h = CQ(Fraction(1, 2), Fraction(1, 2))
    return (CQ(1), CQ(0)), (CQ(0), CQ(1)), (h, h), (h, -h)


def asymmetry(theta, rule="law", **kw):
    """(opposite hands - equal hands) / (sum)"""
    eq, op = electron_rates(theta, rule, **kw)
    return (op - eq) / (op + eq)


def asymmetry_closed(theta, rule="law"):
    """The same in closed form, c = cos(theta)."""
    c2 = math.cos(theta) ** 2
    if rule == "law":
        return -(7 + c2) * (1 - c2) / (3 + c2) ** 2
    if rule == "no_front":
        return -(1 - c2) / (3 + c2)
    if rule == "plus":
        return (1 - c2) ** 2 / (1 + 14 * c2 + c2 * c2)
    raise ValueError(rule)


# ----------------------------------------------------------------------------------------------
# 5. Light: the closed formula
# ----------------------------------------------------------------------------------------------

def _orders(items):
    items = list(items)
    if not items:
        yield ()
        return
    for i, x in enumerate(items):
        for rest in _orders(items[:i] + items[i + 1:]):
            yield (x,) + rest


def one_book(g, first, quanta, last):
    """sum over the orders in which one account writes these quanta: product of g/<entry, next entry>"""
    total = 0
    for order in _orders(quanta):
        chain = (first,) + order + (last,)
        w = 1
        for a, b in zip(chain, chain[1:]):
            w = w * act(g, a, b)
        total = total + w
    return total


def light_formula(L1, L2, books, quanta):
    """<L1,L2><L2,L1> x sum over who wrote which quantum and in which order x product g/<entry, next>.

    L1, L2: the two entries the record starts from (two charges, or a charge and one quantum).
    books: list of (g, first, last). quanta: entries of light that are left standing, all of one hand."""
    total = 0
    for who in product(range(len(books)), repeat=len(quanta)):
        w = 1
        for i, (g, first, last) in enumerate(books):
            w = w * one_book(g, first, [q for q, j in zip(quanta, who) if j == i], last)
        total = total + w
    return front(L1, L2) * total


# ----------------------------------------------------------------------------------------------
# 6. Webs: the sum over histories
# ----------------------------------------------------------------------------------------------
#
# A web is a dict
#   accounts:  list of dict(first, first_other, last, last_other, g)
#   exchanges: list of dict(to, by, total)      account `to` gets the 2 by 2 total, account `by` gives it
#   quanta:    list of dict(way, entry, other, owner)   way = 'in' (read and used up) or 'out' (left standing)
# Meetings are named ('x', i) for exchange i and ('q', i) for quantum i.

def meetings(web, a):
    m = [("x", i) for i, e in enumerate(web["exchanges"]) if a in (e["to"], e["by"])]
    return m + [("q", i) for i, q in enumerate(web["quanta"]) if q["owner"] == a]


def received(web, a):
    """what account a gets in each of its meetings"""
    K = {}
    for i, e in enumerate(web["exchanges"]):
        if e["to"] == a:
            K[("x", i)] = e["total"]
        elif e["by"] == a:
            K[("x", i)] = scaled(-1, e["total"])
    for i, q in enumerate(web["quanta"]):
        if q["owner"] == a:
            K[("q", i)] = scaled(1 if q["way"] == "in" else -1, tensor(q["entry"], q["other"]))
    return K


def balance_miss(web):
    """first (x) other + all that is received - last (x) other, largest entry over all accounts"""
    worst = 0
    for a, acc in enumerate(web["accounts"]):
        M = plus(tensor(acc["first"], acc["first_other"]), *received(web, a).values(),
                 scaled(-1, tensor(acc["last"], acc["last_other"])))
        worst = max(worst, max(abs(x) for row in M for x in row))
    return worst


def books(names):
    """Every way to write one book: an order of the meetings, and one middle passed at a time.

    A single meeting is ('m', name). Otherwise ('p', before, left, right): one posting runs from the first
    entry of the stretch to its last and passes the middle entry that stands after the meetings `before`."""
    names = tuple(names)
    if len(names) == 1:
        return [("m", names[0])]
    out = []
    for r in range(1, len(names)):
        for before in combinations(names, r):
            after = tuple(x for x in names if x not in before)
            for a in books(before):
                for b in books(after):
                    out.append(("p", before, a, b))
    return out


def order_of(tree):
    """the meetings of a book, first to last"""
    return (tree[1],) if tree[0] == "m" else order_of(tree[2]) + order_of(tree[3])


def middle(l, kt, M):
    """Split a total M = m (x) m~ + x l (x) k~. Returns the amount x, its rate, and the entry m with m~."""
    rate = M[0][0] * l[1] * kt[1] - M[0][1] * l[1] * kt[0] - M[1][0] * l[0] * kt[1] + M[1][1] * l[0] * kt[0]
    x = det(M) / rate
    m = (M[0][0] * kt[1] - M[0][1] * kt[0], M[1][0] * kt[1] - M[1][1] * kt[0])
    mt = ((M[0][0] * l[1] - M[1][0] * l[0]) / rate, (M[0][1] * l[1] - M[1][1] * l[0]) / rate)
    return x, rate, m, mt


def lay_out(tree, l, lt, k, kt, K, finished=False):
    """Where every meeting of one book stands: {meeting: (first, first_other, last, last_other)}, and what
    the postings that pass the middles weigh (one over the amount, per unit of the total in the middle: 1/det).

    Where a passing posting goes into the last entry, the act weighs with what it wrote itself: k less x l.
    finished=True is the wrong rule that uses the finished entry instead (a decoy for the tests)."""
    if tree[0] == "m":
        return {tree[1]: (l, lt, k, kt)}, 1, []
    _, before, left, right = tree
    M = plus(tensor(l, lt), *(K[j] for j in before))
    x, rate, m, mt = middle(l, kt, M)
    P1, w1, x1 = lay_out(left, l, pair_plus(lt, kt, -x), m, mt, K, finished)
    P2, w2, x2 = lay_out(right, m, mt, k if finished else pair_plus(k, l, -x), kt, K, finished)
    P1.update(P2)
    return P1, w1 * w2 / det(M), x1 + [x] + x2


def _size(u):
    return math.hypot(abs(u[0]), abs(u[1])) or 1.0


def quantum_act(g, q, place):
    """An act with light. A quantum read ('in') is read on the side of the holdings, one left standing ('out')
    on the other side. At such a meeting one side of the book has area zero; if it is the side on which the act is
    read, the two areas in front are zero and the history weighs nothing."""
    first, first_o, last, last_o = place
    if q["way"] == "in":
        k, a, b = q["entry"], first, last
        other_side = (first_o, q["other"])
    else:
        k, a, b = q["other"], last_o, first_o
        other_side = (last, q["entry"])
    s = area(a, k)
    if is_exact(s):
        return 0 if s == 0 else front(a, k) * act(g, a, b)
    here = abs(s) / (_size(a) * _size(k))
    there = abs(area(*other_side)) / (_size(other_side[0]) * _size(other_side[1]))
    return 0 if here < there else front(a, k) * act(g, a, b)


def histories(web, finished=False, front_rule=front, only=None):
    """Yield (trees, weight) for every history of the web."""
    laid = []
    for a, acc in enumerate(web["accounts"]):
        K = received(web, a)
        rows = []
        for tree in books(meetings(web, a)):
            P, w, _ = lay_out(tree, acc["first"], acc["first_other"], acc["last"], acc["last_other"], K, finished)
            own = w
            for i, q in enumerate(web["quanta"]):
                if q["owner"] == a:
                    own = own * quantum_act(acc["g"], q, P[("q", i)])
            rows.append((tree, P, own))
        laid.append(rows)
    for combo in product(*laid):
        w = 1
        for _, _, own in combo:
            w = w * own
        if not (is_exact(w) and w == 0) and w != 0:
            for i, e in enumerate(web["exchanges"]):
                P, Q = combo[e["to"]][1][("x", i)], combo[e["by"]][1][("x", i)]
                f = front_rule(P[0], Q[0])
                if is_exact(f) and f == 0:
                    w = 0
                    break
                w = w * f * act(web["accounts"][e["to"]]["g"], P[0], P[2]) * act(web["accounts"][e["by"]]["g"], Q[0], Q[2])
        yield tuple(c[0] for c in combo), w


def web_amplitude(web, **kw):
    """The sum over histories, strengths included, without the factors i."""
    total, n, alive = 0, 0, 0
    for _, w in histories(web, **kw):
        n += 1
        if w != 0:
            alive += 1
            total = total + w
    return total, n, alive


def writable_in_order(web, trees):
    """True when all accounts agree on one order of the exchanges, so that the history can be written
    one entry after another."""
    after = {}
    for tree in trees:
        seq = [m for m in order_of(tree) if m[0] == "x"]
        for x, y in zip(seq, seq[1:]):
            after.setdefault(x, set()).add(y)
    seen, done = set(), set()

    def loops(x):
        if x in done:
            return False
        if x in seen:
            return True
        seen.add(x)
        hit = any(loops(y) for y in after.get(x, ()))
        done.add(x)
        return hit

    return not any(loops(x) for x in list(after))


def book_name(tree, names):
    """Plain text for one book: meetings in order, a bar at the middle that the outer posting passes."""
    if tree[0] == "m":
        return names[tree[1]]
    return "(" + book_name(tree[2], names) + " | " + book_name(tree[3], names) + ")"


# ----------------------------------------------------------------------------------------------
# 7. Two worked webs with a closed loop
# ----------------------------------------------------------------------------------------------

def _F(*v):
    return tuple(Fraction(x) for x in v)


def small_loop_web():
    """Two accounts that exchange twice, no entry in between on record. One value of the total that goes round."""
    return {
        "accounts": [
            dict(first=_F(1, 0), first_other=_F(2, 1), last=_F(2, 1), last_other=_F(1, 0), g=Fraction(1)),
            dict(first=_F(0, 1), first_other=_F(1, 1), last=_F(1, 1), last_other=_F(0, 1), g=Fraction(1)),
        ],
        "exchanges": [dict(to=0, by=1, total=(_F(1, 1), _F(0, 2))), dict(to=0, by=1, total=(_F(-1, -2), _F(1, -2)))],
        "quanta": [],
    }


def lit_loop_web():
    """The same shape with light: account 0 takes in one quantum, account 1 leaves one standing."""
    return {
        "accounts": [
            dict(first=_F(-1, 2), first_other=_F(3, -1), last=_F(-1, 0), last_other=_F(0, 1), g=Fraction(1)),
            dict(first=_F(-1, 0), first_other=_F(0, 1), last=_F(-2, 1), last_other=_F(1, -3), g=Fraction(1)),
        ],
        "exchanges": [dict(to=0, by=1, total=(_F(-3, 3), _F(1, -2))), dict(to=0, by=1, total=(_F(3, -8), _F(-4, 7)))],
        "quanta": [dict(way="in", entry=_F(3, -3), other=_F(1, 1), owner=0),
                   dict(way="out", entry=_F(-1, -1), other=_F(-2, 2), owner=1)],
    }


# ----------------------------------------------------------------------------------------------
# 8. Three meetings: which histories are in the sum
# ----------------------------------------------------------------------------------------------
#
# One account meets three partners, one after another, and nobody recorded its two entries in the middle.
# Three postings can pass a middle:  x  first entry -> second middle,   y  first middle -> last entry,
# w  first entry -> last entry. One amount stays free, so a whole curve of histories leaves the one record.

THREE = {
    "account": dict(first=_F(0, -2), first_other=_F(1, 0), last=_F(-1, -2), last_other=_F(0, 1)),
    "partners": [
        dict(first=_F(-1, 0), first_other=_F(4, -4), last=_F(-2, -2), last_other=_F(3, -1)),
        dict(first=_F(0, 1), first_other=(Fraction(-11, 2), Fraction(1, 2)), last=_F(-2, 1),
             last_other=(Fraction(-3, 2), Fraction(-1, 2))),
        dict(first=_F(1, 2), first_other=(Fraction(1, 2), Fraction(-5, 4)), last=_F(-1, 2),
             last_other=(Fraction(1, 2), Fraction(-3, 4))),
    ],
}


def three_meeting_web():
    acc = dict(THREE["account"], g=Fraction(1))
    accounts, exchanges = [acc], []
    for i, p in enumerate(THREE["partners"]):
        accounts.append(dict(p, g=Fraction(1)))
        total = plus(tensor(p["first"], p["first_other"]), scaled(-1, tensor(p["last"], p["last_other"])))
        exchanges.append(dict(to=0, by=i + 1, total=total))
    return {"accounts": accounts, "exchanges": exchanges, "quanta": []}


def curve_amounts(t):
    """The three amounts at place t of the curve (order of the meetings: partner 1, 2, 3)."""
    return -(t + 2) / (t + 10), -(t + 22) / (t - 6), -16 * (t + 8) / ((t - 6) * (t + 6))


def curve_middles(t):
    """The two entries in the middle, with their other sides, at place t."""
    m1, m1t = (Fraction(1), (t + 10) / (t + 6)), _F(2, 2)
    m2, m2t = (-(t + 6) / (t + 10), Fraction(0)), ((t + 10) / (t + 6), -2 * (t + 8) * (t + 10) / ((t - 6) * (t + 6)))
    return m1, m1t, m2, m2t


def curve_weight(t):
    """Weight per unit of t on the curve, strengths one: (t+6)^2 / (32 (t+2)(t+8)(t+22)).
    Its four poles are the four histories with only two passing postings."""
    return (t + 6) ** 2 / (32 * (t + 2) * (t + 8) * (t + 22))


def solve_two(u, v, n):
    """n = a u + b v"""
    d = area(u, v)
    return area(n, v) / d, area(u, n) / d


def run_curve_postings(t):
    """Write the history at place t posting by posting. A posting of amount x from entry i to entry j adds
    x * entry i to entry j and charges x * (other side of j) to the other side of i. Returns True when the books
    end exactly as the record says."""
    acc, (p1, p2, p3) = THREE["account"], THREE["partners"]
    x, y, w = curve_amounts(t)
    m1, m1t, m2, m2t = curve_middles(t)
    A = solve_two(acc["first"], p1["first"], m1) + solve_two(acc["first"], p1["first"], p1["last"])
    B = solve_two(m1, p2["first"], pair_plus(m2, acc["first"], -x)) + solve_two(m1, p2["first"], p2["last"])
    own_last = pair_plus(pair_plus(acc["last"], m1, -y), acc["first"], -w)
    C = solve_two(m2, p3["first"], own_last) + solve_two(m2, p3["first"], p3["last"])
    # entries: 0 first, 1..3 partners' first, 4 and 5 the middles, 6..8 partners' last, 9 last
    posts = [(0, 4, A[0]), (1, 4, A[1]), (0, 6, A[2]), (1, 6, A[3]),
             (4, 5, B[0]), (2, 5, B[1]), (4, 7, B[2]), (2, 7, B[3]), (0, 5, x),
             (5, 9, C[0]), (3, 9, C[1]), (5, 8, C[2]), (3, 8, C[3]), (4, 9, y), (0, 9, w)]
    zero = _F(0, 0)
    hold = [acc["first"], p1["first"], p2["first"], p3["first"]] + [zero] * 6
    owe = [acc["first_other"], p1["first_other"], p2["first_other"], p3["first_other"], m1t, m2t,
           p1["last_other"], p2["last_other"], p3["last_other"], acc["last_other"]]
    for i, j, a in posts:
        hold[j] = pair_plus(hold[j], hold[i], a)
        owe[i] = pair_plus(owe[i], owe[j], -a)
    want_hold = [acc["first"], p1["first"], p2["first"], p3["first"], m1, m2, p1["last"], p2["last"], p3["last"], acc["last"]]
    want_owe = [zero] * 6 + [p1["last_other"], p2["last_other"], p3["last_other"], acc["last_other"]]
    return hold == want_hold and owe == want_owe


def _determinant(rows):
    """determinant by elimination, exact on fractions, pivoted on floats"""
    A = [list(r) for r in rows]
    n, d = len(A), 1
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c]))
        if A[p][c] == 0:
            return 0
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d = d * A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            if f != 0:
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return d


def history_by_amounts(posts, entries, others, amounts, fields):
    """Weight of one history of one account with n meetings, straight from what is written: the product of its
    acts, one over each passing amount, and one over the determinant that turns the amounts and middle entries into the
    totals in the middle. `posts` holds (from, to) for the n - 1 passing postings, entries are numbered 0 .. n.
    `fields[j]` is the 2 by 2 matrix V of partner j, so that an act of it weighs <other(j+1), V[entry(j)]>."""
    n = len(fields)
    H, O, X = list(entries), list(others), list(amounts)
    for m in range(1, n):                     # unit of each middle entry: first component one
        p = H[m][0]
        H[m] = (H[m][0] / p, H[m][1] / p)
        O[m] = (O[m][0] * p, O[m][1] * p)
        for i, (a, b) in enumerate(posts):
            if a == m:
                X[i] = X[i] * p
            if b == m:
                X[i] = X[i] / p
    size = 4 * (n - 1)
    J = [[0] * size for _ in range(size)]
    e2, r0 = (0, 1), (1, 0)

    def put(j, col, M):
        for r in range(4):
            J[4 * (j - 1) + r][col] = J[4 * (j - 1) + r][col] + M[r // 2][r % 2]

    for j in range(1, n):
        put(j, 4 * (j - 1), tensor(e2, O[j]))
        put(j, 4 * (j - 1) + 1, tensor(H[j], r0))
        put(j, 4 * (j - 1) + 2, tensor(H[j], e2))
        for i, (a, b) in enumerate(posts):
            if a < j < b:
                put(j, 4 * i + 3, tensor(H[a], O[b]))
                if a >= 1:
                    put(j, 4 * (a - 1), scaled(X[i], tensor(e2, O[b])))
                if b <= n - 1:
                    put(j, 4 * (b - 1) + 1, scaled(X[i], tensor(H[a], r0)))
                    put(j, 4 * (b - 1) + 2, scaled(X[i], tensor(H[a], e2)))
    value = 1
    for j in range(1, n + 1):
        V, u = fields[j - 1], H[j - 1]
        got = (u[0] * V[1][0] - u[1] * V[0][0], u[0] * V[1][1] - u[1] * V[0][1])
        value = value * area(O[j], got)
    for x in X:
        value = value / x
    return value / _determinant(J)


def partner_field(p):
    """V of a partner whose two entries are on record: first (x) (other side of its last) / det(total it gives)"""
    total = plus(tensor(p["first"], p["first_other"]), scaled(-1, tensor(p["last"], p["last_other"])))
    return scaled(1 / det(total), tensor(p["first"], p["last_other"])), total


class Root:
    """a + b sqrt(d) with fractions a and b, for one fraction d that is not a square. Without b the result is the fraction a."""

    def __init__(self, a, b, d):
        self.a, self.b, self.d = Fraction(a), Fraction(b), d

    def _with(self, o, f):
        if isinstance(o, (int, Fraction)):
            o = Root(o, 0, self.d)
        if not isinstance(o, Root) or o.d != self.d:
            return NotImplemented
        a, b = f(self.a, self.b, o.a, o.b)
        return Root(a, b, self.d) if b else a

    def __add__(self, o):
        return self._with(o, lambda a, b, p, q: (a + p, b + q))
    __radd__ = __add__

    def __neg__(self):
        return Root(-self.a, -self.b, self.d)

    def __sub__(self, o):
        return self._with(o, lambda a, b, p, q: (a - p, b - q))

    def __rsub__(self, o):
        return -self + o

    def __mul__(self, o):
        return self._with(o, lambda a, b, p, q: (a * p + b * q * self.d, a * q + b * p))
    __rmul__ = __mul__

    def __truediv__(self, o):
        return self._with(o, lambda a, b, p, q: ((a * p - b * q * self.d) / (p * p - q * q * self.d), (b * p - a * q) / (p * p - q * q * self.d)))

    def __rtruediv__(self, o):
        return Root(o, 0, self.d) / self

    def __eq__(self, o):
        return isinstance(o, Root) and (self.a, self.b, self.d) == (o.a, o.b, o.d)

    def __complex__(self):
        return float(self.a) + float(self.b) * cmath.sqrt(float(self.d))

    def __abs__(self):
        return abs(complex(self))

    def __repr__(self):
        return f"{self.a} + {self.b} sqrt({self.d})"


def square_root(x):
    """of a fraction: exact, a fraction or a Root; of any other number: in decimals"""
    if not isinstance(x, (int, Fraction)):
        return cmath.sqrt(complex(x))
    x = Fraction(x)
    if x >= 0:
        n, d = math.isqrt(x.numerator), math.isqrt(x.denominator)
        if n * n == x.numerator and d * d == x.denominator:
            return Fraction(n, d)
    return Root(0, 1, x)


def neighbour_histories(account, partners):
    """The other rule for three meetings in one order: every middle passed by its two neighbours, {x, y}.
    Yields (entries, others, (x, y)). The first middle solves a quadratic equation, so there are two. A record in
    fractions stays exact: the numbers are then fractions or a + b sqrt(d)."""
    l, lt, k, kt = (account[s] for s in ("first", "first_other", "last", "last_other"))
    K = [partner_field(p)[1] for p in partners]
    if not all(isinstance(c, (int, Fraction)) for row in (l, lt, k, kt, *K[0], *K[1], *K[2]) for c in row):
        l, lt, k, kt = (tuple(complex(c) for c in e) for e in (l, lt, k, kt))
        K = [tuple(tuple(complex(c) for c in row) for row in M) for M in K]
    M1 = plus(tensor(l, lt), K[0])
    M2 = plus(M1, K[1])
    # M1 = m1 (x) m1~ + x l (x) m2~ : direction of m1~ is fixed by l;  M2 = m2 (x) m2~ + y m1 (x) k~
    b = (l[0] * M1[1][0] - l[1] * M1[0][0], l[0] * M1[1][1] - l[1] * M1[0][1])
    w = (-l[1].conjugate(), l[0].conjugate())
    h0 = pair_plus((0, 0), w, 1 / area(l, w))                     # <l, h0> = 1, m1~ = b
    R = plus(M1, scaled(-1, tensor(h0, b)))
    n2 = abs(l[0]) ** 2 + abs(l[1]) ** 2
    q0 = tuple((l[0].conjugate() * R[0][j] + l[1].conjugate() * R[1][j]) / n2 for j in (0, 1))
    f = lambda u, v: area(v, (u[0] * M2[1][0] - u[1] * M2[0][0], u[0] * M2[1][1] - u[1] * M2[0][1]))
    A2, A1, A0 = -f(l, b), f(l, q0) - f(h0, b), f(h0, q0)
    root = square_root(A1 * A1 - 4 * A2 * A0)
    for sgn in (1, -1):
        c = (-A1 + sgn * root) / (2 * A2)
        m1, m2t = pair_plus(h0, l, c), pair_plus(q0, b, -c)       # x is put to one by the unit of m2
        y_num = plus(M2)
        # y from the balance of M2 along k~:  M2 = m2 (x) m2~ + y m1 (x) k~
        rate = y_num[0][0] * m1[1] * kt[1] - y_num[0][1] * m1[1] * kt[0] - y_num[1][0] * m1[0] * kt[1] + y_num[1][1] * m1[0] * kt[0]
        y = det(M2) / rate
        rest = plus(M2, scaled(-y, tensor(m1, kt)))
        j = 0 if abs(m2t[0]) > abs(m2t[1]) else 1
        m2 = (rest[0][j] / m2t[j], rest[1][j] / m2t[j])
        yield (l, m1, m2, k), (None, b, m2t, kt), (1, y)


def nested_histories(account, partners):
    """The law's rule for three meetings in one order: {w, y} and {x, w}. Yields (entries, others, posts, amounts)."""
    l, lt, k, kt = (account[s] for s in ("first", "first_other", "last", "last_other"))
    K = [partner_field(p)[1] for p in partners]
    M1 = plus(tensor(l, lt), K[0])
    M2 = plus(M1, K[1])
    # the outer posting passes the first middle; then one from the first middle passes the second
    w, _, m1, m1t = middle(l, kt, M1)
    y, _, m2, m2t = middle(m1, kt, plus(M2, scaled(-w, tensor(l, kt))))
    yield (l, m1, m2, k), (None, m1t, m2t, kt), ((0, 3), (1, 3)), (w, y)
    # the outer posting passes the second middle; then one from the first entry passes the first
    w, _, m2, m2t = middle(l, kt, M2)
    x, _, m1, m1t = middle(l, m2t, plus(M1, scaled(-w, tensor(l, kt))))
    yield (l, m1, m2, k), (None, m1t, m2t, kt), ((0, 2), (0, 3)), (x, w)


# ----------------------------------------------------------------------------------------------
# 9. What breaks when "the reading is not seen" is dropped
# ----------------------------------------------------------------------------------------------

def reading_number(l, r, n):
    """x = <l, r><r, n> / <l, n>. Frames and the units of l and n allow any function F(x) on top of 1/<l, n>."""
    return area(l, r) * area(r, n) / area(l, n)


def exchange_with_reading(F, u, v, u2, v2, read1, read2):
    """The exchange when each act weighs F(x)/<l, n>. read1 is the partner entry that account 1 read: 'before' (v)
    or 'after' (v2); read2 likewise (u or u2). Strengths one."""
    r1 = v if read1 == "before" else v2
    r2 = u if read2 == "before" else u2
    return front(u, v) * F(reading_number(u, r1, u2)) * act(1, u, u2) * F(reading_number(v, r2, v2)) * act(1, v, v2)


def recorded_chain():
    """Four accounts, three exchanges, every entry on record, exact numbers with own phases of size one:
    a turn (1 with 2), a boost (2 with 3), a trade (3 with 4). Returns [(u, v, u2, v2)] and their sides."""
    ph = [CQ(Fraction(a, c), Fraction(b, c)) for a, b, c in
          ((3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (12, 35, 37), (9, 40, 41), (4, 3, 5), (12, 5, 13), (15, 8, 17))]
    F = Fraction
    turn = ((F(3, 5), F(4, 5)), (F(-4, 5), F(3, 5)))
    boost = ((F(5, 4), F(3, 4)), (F(3, 4), F(5, 4)))
    trade = ((F(3, 4), F(5, 4)), (F(5, 4), F(3, 4)))

    def step(A, u, v, p, q):
        n = pair_plus(tuple(A[0][0] * x for x in u), v, A[0][1])
        m = pair_plus(tuple(A[1][0] * x for x in u), v, A[1][1])
        return tuple(p * x for x in n), tuple(q * x for x in m)

    e1, e2 = (ph[0], CQ(0)), (CQ(0), ph[1])
    e1b, e2b = step(turn, e1, e2, ph[2], ph[3])
    e3 = (ph[4] * F(12, 5), ph[4] * F(1, 5))
    e2c, e3b = step(boost, e2b, e3, ph[5], ph[6])
    e4 = (ph[7] * F(-1, 5), ph[7] * F(7, 5))
    e3c, e4b = step(trade, e3b, e4, ph[8], ph[9])
    return [(e1, e2, e1b, e2b), (e2b, e3, e2c, e3b), (e3b, e4, e3c, e4b)], [((1, 1), (1, 1)), ((1, -1), (1, -1)), ((-1, 1), (1, -1))]


def chain_with_unit(chain, z, front_rule=front):
    """Weight of the first two exchanges of the chain when the entry between them stands in the unit z."""
    (u, v, u2, m), (_, w, m2, w2) = chain[0], chain[1]
    m = (z * m[0], z * m[1])
    return (front_rule(u, v) * act(1, u, u2) * act(1, v, m)) * (front_rule(m, w) * act(1, m, m2) * act(1, w, w2))


# ----------------------------------------------------------------------------------------------
# 10. A quantum with another count
# ----------------------------------------------------------------------------------------------

def exchange_with_count(m, g1, g2, u, v, u2, v2, su, sv):
    """The exchange when the quantum between the two accounts counts 2 m + 2 times per unit:
    g1 g2 (-s)^m / (b c), s = det of the total that the two accounts have together. su, sv: sides of u and v."""
    s = det(plus(tensor(u, mirror(u, su)), tensor(v, mirror(v, sv))))
    return exchange_by_acts(g1, g2, u, v, u2, v2) * (-s) ** m, s


def act_with_quantum(m, g, l, q, n):
    """The act of a charge l that takes in a quantum q which counts 2 m + 2 times and writes n."""
    return front(l, q) * act(g, l, n) * (area(l, q) * area(q, n) / area(l, n)) ** m


def exchange_over_total(l, p, n1o, n2o):
    """The exchange times the determinant of the total that passes: <l, p><n1~, n2~>. It stays finite where a quantum can
    stand between the two accounts, and there it is what the pole of the exchange holds."""
    return area(l, p) * area(n1o, n2o)


def record_at_cost_zero(l, lo, q, po, a, b):
    """Two accounts and one quantum that stands between them. Account 1 takes it in, read on the holdings: l -> l + b q,
    the other side stays. Account 2 has written it, read on the other side: a q -> q. The quantum is q (x) b l~.
    Returns (entry, other side) for l, n1, p, n2 and the quantum."""
    qo = (b * lo[0], b * lo[1])
    return ((l, lo), (pair_plus(l, q, b), lo), ((a * q[0], a * q[1]), po), (q, pair_plus((a * po[0], a * po[1]), qo, -1)), (q, qo))


# ----------------------------------------------------------------------------------------------
# 11. Strength, and a pair that comes and goes
# ----------------------------------------------------------------------------------------------

def strength_squared(alpha, charge=1.0):
    """g = sqrt(2) e Q / (2 pi)^2 with e^2 = 4 pi alpha, so g^2 = alpha Q^2 / (2 pi^3)."""
    return alpha * charge ** 2 / (2 * math.pi ** 3)


def growth_per_account(g2):
    """the fraction by which g^2 grows per unit of ln(Q^2), from one account: (pi^2/3) g^2"""
    return math.pi ** 2 / 3 * g2


def closed_book_share(U):
    """Share of a closed book beside a turn or a boost, per squared strength, for entries up to energy E, U = 2 E / Q."""
    return -(math.pi ** 2 / 4) * ((U ** 3 / 3 + U) * math.log(abs((U + 1) / (U - 1))) - 2 * U * U / 3
                                  + 4 / 3 * math.log(abs(U * U - 1)))


def closed_book_share_trade(U):
    """The same beside a trade, for all directions cut alike: the real part of the share."""
    return -(math.pi ** 2 / 3) * (U * U + math.log(abs(U * U - 1)))


def closed_book_at(m, side, meets):
    """A book that closes on itself, one of its entries is m, written by the acts. meets = [(l, n, total it gets)] for
    its two partners; both orders are added. Strengths one, without the minus sign of the closed book."""
    mt = mirror(m, side)
    total = 0
    for (l1, n1, K1), (l2, n2, _) in (meets, meets[::-1]):
        P = plus(tensor(m, mt), K1)
        x, _, p, _ = middle(m, mt, P)
        total = total + (exchange_by_acts(1, 1, l1, m, n1, p) * exchange_by_acts(1, 1, l2, p, n2, pair_plus(m, m, -x))
                         / det(P))
    return total
