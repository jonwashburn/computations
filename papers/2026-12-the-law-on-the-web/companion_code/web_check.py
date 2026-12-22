"""Random webs: the sum over histories against the Feynman diagrams, number by number.

Two batches.
  exact   every number is a Gaussian rational. Both sides are computed without rounding, so "equal" means equal.
  real    light-like real momenta that add up, credits, debts, pairs used up and pairs made, random own phases, light of both
          hands. Floats, so the miss is reported.

The rule that is tested, fixed beforehand and without any free phase:
    diagrams (vertices gamma^mu, one coupling per vertex, polarization vectors)  =  sum over histories,
with the strength of an account  g = sqrt(2) x (coupling of its line). The factors i are left out on both sides.
In the exact batch the square roots are taken out: diagrams with couplings g and polarization vectors without sqrt(2)
= 2^(number of exchanges) x sum over histories.

Standard library only.
"""
from __future__ import annotations

import math
import random
from fractions import Fraction
from itertools import permutations

import dirac_reference as dr
import weblaw_engine as wl
from weblaw_engine import CQ


# ------------------------------------------------------------------- from a web to Feynman's lines

def polarization_total(q, ref):
    """2 by 2 form of the polarization vector of a quantum, without sqrt(2), with a free reference pair."""
    if q["way"] == "in":
        return wl.scaled(1 / wl.area(ref, q["other"]), wl.tensor(q["entry"], ref))
    return wl.scaled(1 / wl.area(ref, q["entry"]), wl.tensor(ref, q["other"]))


def feynman_lines(D, web, polarizations):
    """The charged lines of the web and the photons between them, as dirac_reference.diagrams takes them."""
    lines, exchanges = [], {}
    for i, e in enumerate(web["exchanges"]):
        exchanges[("x", i)] = (D.vector(e["total"]), e["to"], e["by"])
    for a, acc in enumerate(web["accounts"]):
        K = wl.received(web, a)
        photons = []
        for name, T in K.items():
            pol = None if name[0] == "x" else polarizations[name[1]]
            photons.append((name, D.vector(T), pol))
        lines.append(dict(column=D.left(acc["first"]), row=D.bar_row(acc["last_other"]),
                          p0=D.vector(wl.tensor(acc["first"], acc["first_other"])), photons=photons))
    return lines, exchanges


def web_diagrams(D, web, polarizations, gauge=None):
    """All Feynman diagrams of the web with unit couplings. polarizations: one four-vector per quantum."""
    return dr.diagrams(D, *feynman_lines(D, web, polarizations), gauge)


def couplings(web):
    """product of the strengths, one per vertex"""
    c = 1
    for e in web["exchanges"]:
        c = c * web["accounts"][e["to"]]["g"] * web["accounts"][e["by"]]["g"]
    for q in web["quanta"]:
        c = c * web["accounts"][q["owner"]]["g"]
    return c


# ------------------------------------------------------------------- shapes

def random_shape(rng, most_accounts=4, most_histories=3000, need_light=False, need_loop=False):
    """Accounts, who exchanges with whom, who owns which quantum."""
    while True:
        N = rng.randint(1, most_accounts)
        pairs = []
        if N > 1:
            order = list(range(N))
            rng.shuffle(order)
            pairs = [(order[i], order[rng.randrange(i)]) for i in range(1, N)]
            for _ in range(rng.randint(0, 2)):
                a, b = rng.sample(range(N), 2)
                pairs.append((a, b))
        R = rng.randint(2, 3) if N == 1 else rng.randint(0, 3)
        ways = [(rng.choice(("in", "out")), rng.randrange(N)) for _ in range(R)]
        loops = len(pairs) - N + 1
        if (need_light and not R) or (need_loop and loops < 1):
            continue
        n = [sum(a in p for p in pairs) + sum(o == a for _, o in ways) for a in range(N)]
        if min(n) < 1 or max(n) > 4:
            continue
        count = 1
        for m in n:
            count *= (1, 1, 2, 12, 120)[m]
        if count <= most_histories:
            return N, pairs, ways, loops, count


# ------------------------------------------------------------------- the exact batch

def _small(rng, k=3):
    return CQ(rng.randint(-k, k), rng.randint(-k, k))


def exact_web(rng, shape):
    """A web of Gaussian rationals that balances: last entries are combinations of first ones and vice versa on the
    other side. Light read is an extra first entry, light left standing an extra last entry."""
    N, pairs, ways, _, _ = shape
    ins = [i for i, (w, _) in enumerate(ways) if w == "in"]
    outs = [i for i, (w, _) in enumerate(ways) if w == "out"]
    nf, nl = N + len(ins), N + len(outs)
    first = [(_small(rng), _small(rng)) for _ in range(nf)]
    owe = [(_small(rng), _small(rng)) for _ in range(nl)]
    C = [[_small(rng, 2) for _ in range(nf)] for _ in range(nl)]
    last = [tuple(sum((C[i][j] * first[j][c] for j in range(nf)), CQ(0)) for c in (0, 1)) for i in range(nl)]
    fo = [tuple(sum((C[i][j] * owe[i][c] for i in range(nl)), CQ(0)) for c in (0, 1)) for j in range(nf)]
    accounts = [dict(first=first[a], first_other=fo[a], last=last[a], last_other=owe[a],
                     g=CQ(Fraction(rng.randint(1, 5), rng.randint(1, 5)))) for a in range(N)]
    quanta = [None] * len(ways)
    for c, i in enumerate(ins):
        quanta[i] = dict(way="in", entry=first[N + c], other=fo[N + c], owner=ways[i][1])
    for c, i in enumerate(outs):
        quanta[i] = dict(way="out", entry=last[N + c], other=owe[N + c], owner=ways[i][1])
    rand = lambda: ((_small(rng), _small(rng)), (_small(rng), _small(rng)))
    return _fill_exchanges(accounts, quanta, pairs, rand)


def _fill_exchanges(accounts, quanta, pairs, rand):
    """Totals that go round are random. The first N - 1 exchanges form a tree and are fixed by the balance."""
    N = len(accounts)
    totals = [None] * (N - 1) + [rand() for _ in pairs[N - 1:]]
    web = dict(accounts=accounts, exchanges=[dict(to=a, by=b, total=t) for (a, b), t in zip(pairs, totals)], quanta=quanta)
    for i in range(N - 2, -1, -1):
        a = pairs[i][0]                       # this account joined with exchange i, all its later ones are known
        acc = accounts[a]
        parts = [wl.tensor(acc["last"], acc["last_other"]), wl.scaled(-1, wl.tensor(acc["first"], acc["first_other"]))]
        for j, e in enumerate(web["exchanges"]):
            if j != i and a in (e["to"], e["by"]):
                parts.append(wl.scaled(-1 if e["to"] == a else 1, e["total"]))
        for q in quanta:
            if q["owner"] == a:
                parts.append(wl.scaled(-1 if q["way"] == "in" else 1, wl.tensor(q["entry"], q["other"])))
        web["exchanges"][i]["total"] = wl.plus(*parts)
    return web


def compare_exact(web, rng):
    """(diagrams, 2^E x sum over histories, histories, histories with a weight). Exact numbers."""
    D = dr.Dirac(CQ(0, 1), Fraction(1, 2))
    refs = [(_small(rng) + 7, _small(rng) - 5) for _ in web["quanta"]]
    pol = [D.vector(polarization_total(q, r)) for q, r in zip(web["quanta"], refs)]
    book = web_diagrams(D, web, pol) * couplings(web)
    law, n, alive = wl.web_amplitude(web)
    return CQ.of(book), CQ.of(law) * 2 ** len(web["exchanges"]), n, alive


def exact_batch(seed, count, most_histories=300):
    rng = random.Random(seed)
    rows = []
    while len(rows) < count:
        shape = random_shape(rng, most_accounts=3, most_histories=most_histories)
        N, pairs, ways, loops, histories = shape
        if len(pairs) > 3:
            continue
        try:
            web = exact_web(rng, shape)
            if wl.balance_miss(web) != 0:
                raise AssertionError("an exact web does not balance")
            book, law, n, alive = compare_exact(web, rng)
        except ZeroDivisionError:            # a record in special position, where a denominator vanishes: draw again
            continue
        rows.append(dict(accounts=N, exchanges=len(pairs), loops=loops, quanta=len(ways), histories=n, alive=alive,
                         equal=book == law, zero=law == 0, web=web, book=book, law=law))
    return rows


# ------------------------------------------------------------------- the batch with real momenta

def _boost(p, K):
    m = math.sqrt(dr.dot(K, K))
    b = [k / K[0] for k in K[1:]]
    g = K[0] / m
    b2 = sum(x * x for x in b)
    if b2 < 1e-30:
        return tuple(p)
    bp = sum(x * y for x, y in zip(b, p[1:]))
    return (g * (p[0] + bp),) + tuple(p[i + 1] + ((g - 1) / b2 * bp + g * p[0]) * b[i] for i in range(3))


def share_out(n, K, rng):
    """n light-like momenta that add up to K, spread evenly over phase space (Kleiss, Stirling, Ellis 1986)"""
    q = []
    for _ in range(n):
        c, f = 2 * rng.random() - 1, 2 * math.pi * rng.random()
        e = -math.log((1 - rng.random()) * (1 - rng.random()))
        s = math.sqrt(1 - c * c)
        q.append((e, e * s * math.cos(f), e * s * math.sin(f), e * c))
    Q = [sum(x[i] for x in q) for i in range(4)]
    M = math.sqrt(dr.dot(Q, Q))
    b = [-x / M for x in Q[1:]]
    x, g = math.sqrt(dr.dot(K, K)) / M, Q[0] / M
    a = 1 / (1 + g)
    out = []
    for v in q:
        bq = sum(s * t for s, t in zip(b, v[1:]))
        p = (x * (g * v[0] + bq),) + tuple(x * (v[i + 1] + b[i] * v[0] + a * bq * b[i]) for i in range(3))
        out.append(_boost(p, K))
    return out


def entry_of(p, rng):
    """an entry with this light-like momentum and a random own phase"""
    n = math.sqrt(sum(x * x for x in p[1:]))
    th, ph = math.acos(max(-1, min(1, p[3] / n))), math.atan2(p[2], p[1])
    return wl.entry(p[0], th, ph, 2 * math.pi * rng.random())


def real_web(rng, shape):
    """Sides, momenta, own phases and charges at random. Returns None when too few entries come in or go out."""
    N, pairs, ways, _, _ = shape
    sides = [[s, s] for s in (rng.choice((1, -1)) for _ in range(N))]
    if N > 1 and rng.random() < 0.35:         # a pair is used up and a pair is made
        a, b = rng.sample(range(N), 2)
        sides[a], sides[b] = [1, -1], [-1, 1]
    light = [rng.choice((1, -1)) for _ in ways]
    # what comes in in time: first entries in credit, last entries in debt, light read in credit, light left in debt
    slot = [s[0] > 0 for s in sides] + [s[1] < 0 for s in sides] + [(s > 0) == (w == "in") for s, (w, _) in zip(light, ways)]
    if sum(slot) < 2 or len(slot) - sum(slot) < 2:
        return None
    pin = []
    for _ in range(sum(slot)):
        v = [rng.gauss(0, 1) for _ in range(3)]
        pin.append((math.sqrt(sum(x * x for x in v)), *v))
    K = [sum(p[i] for p in pin) for i in range(4)]
    pout = share_out(len(slot) - sum(slot), K, rng)
    pin, pout = iter(pin), iter(pout)
    E = [entry_of(next(pin) if s else next(pout), rng) for s in slot]
    charges = [rng.choice((-1.0, 1.0, 2 / 3, -1 / 3, 1.3)) for _ in range(N)]
    accounts = [dict(first=E[a], first_other=wl.mirror(E[a], sides[a][0]), last=E[N + a], last_other=wl.mirror(E[N + a], sides[a][1]),
                     g=math.sqrt(2) * charges[a], sides=tuple(sides[a]), charge=charges[a]) for a in range(N)]
    quanta = [dict(way=w, entry=E[2 * N + i], other=wl.mirror(E[2 * N + i], light[i]), owner=o, side=light[i])
              for i, (w, o) in enumerate(ways)]
    size = sum(p[0] for p in map(wl.momentum, E)) / len(E)

    def rand():
        if rng.random() < 0.5:                 # a real total, or a complex one
            p = [rng.gauss(0, size) for _ in range(4)]
            return ((p[0] - p[3], -(p[1] - 1j * p[2])), (-(p[1] + 1j * p[2]), p[0] + p[3]))
        c = lambda: complex(rng.gauss(0, size), rng.gauss(0, size))
        return ((c(), c()), (c(), c()))
    return _fill_exchanges(accounts, quanta, pairs, rand)


def physical_polarization(q):
    """Radiation gauge, from the momentum of the quantum and its own phase; no bracket is used. A quantum in credit is
    left-handed. One in debt runs backward in the books: what is read in debt goes out in time, right-handed, and
    what is left standing in debt comes in. The other side of an entry in debt is minus its mirror, and the state of the
    quantum carries that sign: one factor -1 for each quantum in debt."""
    k, s = q["entry"], q["side"]
    if q["way"] == "in":
        e = dr.polarization_in(k, "L") if s > 0 else dr.polarization_out(k, "R")
    else:
        e = dr.polarization_out(k, "L") if s > 0 else dr.polarization_in(k, "R")
    return tuple(s * x for x in e)


def compare_real(web, **kw):
    """(diagrams, sum over histories, histories, histories with a weight). Couplings are the charges, g = sqrt(2) x charge."""
    D = dr.Dirac()
    pol = [physical_polarization(q) for q in web["quanta"]]
    c = 1.0
    for e in web["exchanges"]:
        c *= web["accounts"][e["to"]]["charge"] * web["accounts"][e["by"]]["charge"]
    for q in web["quanta"]:
        c *= web["accounts"][q["owner"]]["charge"]
    book = web_diagrams(D, web, pol) * c
    law, n, alive = wl.web_amplitude(web, **kw)
    return book, law, n, alive


def largest_diagram(web):
    """The size of the largest single diagram of one account that meets light and no partner."""
    D = dr.Dirac()
    (line,), _ = feynman_lines(D, web, [physical_polarization(q) for q in web["quanta"]])
    c = math.prod(web["accounts"][q["owner"]]["charge"] for q in web["quanta"])
    return max(abs(c * dr.line_tensor_by_orders(D, line["column"], line["row"], line["p0"], line["photons"], [order])[()]) for order in permutations(range(len(line["photons"]))))


SMALLEST = 1e-9          # a sum of diagrams of at most this size counts as zero; a relative miss would have no meaning there


def is_real_total(T):
    """does this 2 by 2 total stand for a real momentum? Then it is its own conjugate transpose."""
    a, b, c, d = (complex(x) for row in T for x in row)
    return max(abs(a.imag), abs(d.imag), abs(b - c.conjugate())) <= 1e-9 * max(abs(a), abs(b), abs(c), abs(d))


def real_batch(seed, count, most_histories=1500, **kw):
    """One row for each web. gap = |diagrams - sum over histories|. miss = gap / |diagrams|, or None where the diagrams add to zero.
    The entries on record are real momenta. Of the totals that go round, half are drawn real and half complex: complex_total."""
    rng = random.Random(seed)
    rows = []
    while len(rows) < count:
        shape = random_shape(rng, most_histories=most_histories)
        if len(shape[1]) > 4:
            continue
        web = real_web(rng, shape)
        if web is None:
            continue
        book, law, n, alive = compare_real(web, **kw)
        size, gap = abs(book), abs(book - law)
        rows.append(dict(accounts=shape[0], exchanges=len(shape[1]), loops=shape[3], quanta=len(shape[2]), histories=n, alive=alive,
                         gap=gap, miss=(gap / size if size > SMALLEST else None), book=book, law=law, web=web,
                         complex_total=not all(is_real_total(e["total"]) for e in web["exchanges"]),
                         one_way=len(shape[1]) == 0 and len({way for way, _ in shape[2]}) == 1,          # one account, all its quanta read on the same side of the books
                         debt=any(-1 in a["sides"] for a in web["accounts"]),
                         trade=any(a["sides"][0] != a["sides"][1] for a in web["accounts"])))
    return rows


# ------------------------------------------------------------------- one exchange, and two electrons

def compare_exchange(kind, theta, energy=1.0, phases=(0.0, 0.0, 0.0, 0.0), phi=0.0):
    """(one photon between two Dirac currents, the exchange by its acts). Unit couplings on both sides, plain textbook
    spinors for every particle in time. The two may differ by one fixed factor for each kind of exchange."""
    D = dr.Dirac()
    (u, v, u2, v2), _ = wl.two_body(kind, theta, energy, phases, phi)
    here = lambda a, b: D.current(D.bar(b), a)
    p, p2 = wl.momentum(u), wl.momentum(u2)
    if kind == "turn":                                    # left-handed 1 -> 3, left-handed 2 -> 4
        q, other = [a - b for a, b in zip(p, p2)], here(D.left(v), D.left(v2))
    elif kind == "boost":                                 # left-handed 1 -> 3, right-handed 2 -> 4
        q, other = [a - b for a, b in zip(p, p2)], here(D.right(v2), D.right(v))
    else:                                                 # a pair is used up, a pair is made
        q, other = [a + b for a, b in zip(p, p2)], here(D.left(v), D.left(v2))
    return dr.dot(here(D.left(u), D.left(u2)), other) / dr.dot(q, q), wl.exchange_by_acts(1, 1, u, v, u2, v2)


def compare_graviton(kind, theta, energy=1.0, phases=(0.0, 0.0, 0.0, 0.0), phi=0.0):
    """(one graviton between two massless Dirac lines over the exchange with a count of four, 1 + 3 t / (4 s), largest j.P). The two lines have
    equal hands for a turn and opposite hands for a boost. s = det of the total of both accounts, t = the square of what passes."""
    D = dr.Dirac()
    (u, v, u2, v2), sides = wl.two_body(kind, theta, energy, phases, phi)
    here = lambda a, b: D.current(D.bar(b), a)
    p, p2, k, k2 = map(wl.momentum, (u, u2, v, v2))
    j1, j2 = here(D.left(u), D.left(u2)), here(D.left(v), D.left(v2)) if kind == "turn" else here(D.right(v2), D.right(v))
    q, P1, P2 = [a - b for a, b in zip(p, p2)], [a + b for a, b in zip(p, p2)], [a + b for a, b in zip(k, k2)]
    law, s = wl.exchange_with_count(1, 1, 1, u, v, u2, v2, *sides[0])
    return dr.one_graviton(j1, P1, j2, P2, q) / law, 1 + 3 * dr.dot(q, q) / (4 * s), max(abs(dr.dot(j1, P1)), abs(dr.dot(j2, P2)))


def dirac_electron_rates(theta, energy=1.0, phases=(0.0, 0.0, 0.0, 0.0)):
    """Two polarized electrons with Dirac matrices: rates for equal and for opposite hands, unit couplings, in units in which
    one exchange of strength one weighs 2 g1 g2 / J (so the Dirac numbers are divided by 2)."""
    D = dr.Dirac()
    l1, l2 = wl.entry(energy, 0.0, 0.0, phases[0]), wl.entry(energy, math.pi, 0.0, phases[1])
    l3, l4 = wl.entry(energy, theta, 0.0, phases[2]), wl.entry(energy, math.pi - theta, math.pi, phases[3])
    p1, p3, p4 = map(wl.momentum, (l1, l3, l4))
    t, u = ([a - b for a, b in zip(p1, p)] for p in (p3, p4))
    here = lambda a, b: D.current(D.bar(b), a)

    def amplitude(a, b, c, d):
        direct = dr.dot(here(a(l1), c(l3)), here(b(l2), d(l4))) / dr.dot(t, t)
        swapped = dr.dot(here(a(l1), d(l4)), here(b(l2), c(l3))) / dr.dot(u, u)
        return (direct - swapped) / 2
    L, R = D.left, D.right
    return abs(amplitude(L, L, L, L)) ** 2, abs(amplitude(L, R, L, R)) ** 2 + abs(amplitude(L, R, R, L)) ** 2


# ------------------------------------------------------------------- light of one hand: the short formula

def light_event(rng, charges, quanta):
    """Random momenta for the short formula. charges = 1: a charge and one quantum come in, the charge and `quanta` quanta go
    out. charges = 2: two charges come in, both and `quanta` quanta go out. All entries in credit, own phases at random.
    Returns (the two entries that come in, books [(first, last)], quanta that go out)."""
    pin = []
    for _ in range(2):
        v = [rng.gauss(0, 1) for _ in range(3)]
        pin.append((math.sqrt(sum(x * x for x in v)), *v))
    out = share_out(charges + quanta, [a + b for a, b in zip(*pin)], rng)
    a, b = (entry_of(p, rng) for p in pin)
    E = [entry_of(p, rng) for p in out]
    first = [a, b][:charges]
    return (a, b), list(zip(first, E[:charges])), E[charges:]


def light_web(start, books, out, strengths):
    """The same event as a web."""
    m = wl.mirror
    accounts = [dict(first=f, first_other=m(f), last=l, last_other=m(l), g=g, sides=(1, 1), charge=g / math.sqrt(2))
                for (f, l), g in zip(books, strengths)]
    quanta, exchanges = [], []
    if len(books) == 1:
        quanta.append(dict(way="in", entry=start[1], other=m(start[1]), owner=0, side=1))
    return accounts, quanta, exchanges


def compare_light(start, books, out, strengths):
    """(diagrams, sum over histories, short formula) for one event. For two charges every way to share the quanta among the two
    accounts is a web of its own; the webs are added."""
    from itertools import product
    m = wl.mirror
    diagrams = histories = 0
    n = 0
    for who in product(range(len(books)), repeat=len(out)):
        accounts, quanta, _ = light_web(start, books, out, strengths)
        quanta = quanta + [dict(way="out", entry=q, other=m(q), owner=o, side=1) for q, o in zip(out, who)]
        web = dict(accounts=accounts, exchanges=[], quanta=quanta)
        if len(books) == 2:
            parts = [wl.tensor(accounts[0]["last"], accounts[0]["last_other"]),
                     wl.scaled(-1, wl.tensor(accounts[0]["first"], accounts[0]["first_other"]))]
            parts += [wl.tensor(q["entry"], q["other"]) for q in quanta if q["owner"] == 0]
            web["exchanges"] = [dict(to=0, by=1, total=wl.plus(*parts))]
        book, law, count, _ = compare_real(web)
        diagrams, histories, n = diagrams + book, histories + law, n + count
    short = wl.light_formula(start[0], start[1], [(g, f, l) for (f, l), g in zip(books, strengths)], out)
    return diagrams, histories, short, n
