"""The textbook side: massless quantum electrodynamics in 4 by 4 Dirac matrices.

This file knows nothing of the Web Law. It has no area bracket, no acts, no histories and no books. It takes the same external data
(four-component spinors, momenta, polarization vectors) and adds all Feynman diagrams of a given set of photon lines:
every order of the vertices on every charged line, propagators P-slash / P^2, photon propagators g_{mu nu} / q^2.

Factors i, coupling constants and powers of 2 pi are left out here: a vertex is gamma^mu, a fermion propagator is
P-slash / P^2, a photon propagator is g_{mu nu} / q^2.

Standard library only. The same code runs on floats and on exact Gaussian rationals.

Conventions: metric (+, -, -, -); chiral form of the Dirac matrices, gamma^0 = [[0, 1], [1, 0]],
gamma^i = [[0, sigma^i], [-sigma^i, 0]]; a 2 by 2 total T stands for the momentum p with T = p0 - p.sigma.
"""
from __future__ import annotations

import cmath
import math
from itertools import permutations, product

METRIC = (1, -1, -1, -1)


def dirac_matrices(i):
    """gamma^0..gamma^3 as 4 by 4 row lists. `i` is the imaginary unit of the number type in use (1j or an exact one)."""
    s = (((0, 1), (1, 0)), ((0, -i), (i, 0)), ((1, 0), (0, -1)))
    g = [[[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]]
    for a in s:
        M = [[0] * 4 for _ in range(4)]
        for r in (0, 1):
            for c in (0, 1):
                M[r][c + 2] = a[r][c]
                M[r + 2][c] = -a[r][c] if a[r][c] != 0 else 0
        g.append(M)
    return g


def mul(A, B):
    return [[sum((A[r][k] * B[k][c] for k in range(4)), 0) for c in range(4)] for r in range(4)]


def on_column(A, v):
    out = []
    for r in range(4):
        t = 0
        row = A[r]
        for k in range(4):
            a, b = row[k], v[k]
            if a != 0 and b != 0:
                t = t + a * b
        out.append(t)
    return out


def row_column(u, v):
    t = 0
    for a, b in zip(u, v):
        if a != 0 and b != 0:
            t = t + a * b
    return t


class Dirac:
    """Dirac matrices over floats (default) or over an exact number type."""

    def __init__(self, imaginary=1j, half=0.5):
        self.i = imaginary
        self.half = half
        self.g = dirac_matrices(imaginary)

    # --- momenta and slashes
    def vector(self, T):
        """four-vector of a 2 by 2 total T = p0 - p.sigma (complex allowed)"""
        h, i = self.half, self.i
        return ((T[0][0] + T[1][1]) * h, (T[0][1] + T[1][0]) * -h, (T[0][1] - T[1][0]) * -h * i, (T[1][1] - T[0][0]) * h)

    def slash(self, p):
        M = [[0] * 4 for _ in range(4)]
        for m in range(4):
            c = p[m] * METRIC[m]
            for r in range(4):
                for k in range(4):
                    a = self.g[m][r][k]
                    if a != 0:
                        M[r][k] = M[r][k] + c * a
        return M

    # --- external states
    @staticmethod
    def left(l):
        """four-spinor of a left-handed massless particle whose two-component spinor is l"""
        return [l[0], l[1], 0, 0]

    @staticmethod
    def right(l):
        """four-spinor of the right-handed particle of the same momentum"""
        return [0, 0, l[1].conjugate(), -l[0].conjugate()]

    def bar(self, u):
        """u-bar = u^dagger gamma^0, as a row"""
        c = [x.conjugate() if hasattr(x, "conjugate") else x for x in u]
        return [row_column(c, [self.g[0][r][k] for r in range(4)]) for k in range(4)]

    @staticmethod
    def bar_row(o):
        """the row u-bar when its two components are given directly (complex momenta)"""
        return [0, 0, o[0], o[1]]

    def current(self, out_row, column):
        return tuple(row_column(out_row, on_column(self.g[m], column)) for m in range(4))


def dot(p, q):
    return p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3]


def line_tensor(D, column, row, p0, photons):
    """One charged line: all orders of its vertices.

    column: spinor at the start, row: u-bar at the end, p0: momentum at the start.
    photons: list of (name, momentum that flows in, polarization vector or None). A photon with None is
    exchanged with another line and keeps an open index.
    Returns {(mu for each open photon, in list order): number}. The orders are added with a table over subsets."""
    n = len(photons)
    opens = [j for j in range(n) if photons[j][2] is None]
    out = {}
    fixed = {j: D.slash(photons[j][2]) for j in range(n) if photons[j][2] is not None}
    full = (1 << n) - 1
    prop = {}
    for S in range(1, full):
        P = list(p0)
        for j in range(n):
            if S >> j & 1:
                P = [a + b for a, b in zip(P, photons[j][1])]
        P2 = dot(P, P)
        M = D.slash(P)
        prop[S] = [[a / P2 if a != 0 else 0 for a in r] for r in M]
    for mus in product(range(4), repeat=len(opens)):
        index = dict(zip(opens, mus))
        state = {0: column}
        for S in range(1, full + 1):
            acc = [0, 0, 0, 0]
            for j in range(n):
                if S >> j & 1:
                    before = state[S ^ (1 << j)]
                    v = on_column(D.g[index[j]] if j in index else fixed[j], before)
                    acc = [a + b for a, b in zip(acc, v)]
            state[S] = acc if S == full else on_column(prop[S], acc)
        out[mus] = row_column(row, state[full])
    return out


def line_tensor_by_orders(D, column, row, p0, photons, orders=None):
    """The same, one order after another. Slow; used to test `line_tensor`. `orders` picks single ones, which are single diagrams."""
    n = len(photons)
    opens = [j for j in range(n) if photons[j][2] is None]
    out = {}
    for mus in product(range(4), repeat=len(opens)):
        index = dict(zip(opens, mus))
        total = 0
        for order in orders or permutations(range(n)):
            v, P = column, list(p0)
            for c, j in enumerate(order):
                v = on_column(D.g[index[j]] if j in index else D.slash(photons[j][2]), v)
                P = [a + b for a, b in zip(P, photons[j][1])]
                if c < n - 1:
                    P2 = dot(P, P)
                    v = [a / P2 for a in on_column(D.slash(P), v)]
            total = total + row_column(row, v)
        out[mus] = total
    return out


def diagrams(D, lines, exchanges, gauge=None):
    """Sum of all diagrams for a set of charged lines joined by photons.

    lines: list of dict(column, row, p0, photons = [(name, inflow, polarization or None)]).
    exchanges: {name: (q, line a, line b)}; each named photon appears once on each of its two lines.
    gauge: None for g_{mu nu}/q^2, or a number x for (g_{mu nu} - x q_mu q_nu / q^2) / q^2."""
    tensors, names = [], []
    for L in lines:
        tensors.append(line_tensor(D, L["column"], L["row"], L["p0"], L["photons"]))
        names.append([p[0] for p in L["photons"] if p[2] is None])
    order = list(exchanges)
    prefactor = 1
    for x in order:
        prefactor = prefactor / dot(exchanges[x][0], exchanges[x][0])
    if gauge is None:
        total = 0
        for mus in product(range(4), repeat=len(order)):
            at = dict(zip(order, mus))
            w = 1
            for m in mus:
                w = w * METRIC[m]
            for T, nm in zip(tensors, names):
                w = w * T[tuple(at[x] for x in nm)]
            total = total + w
        return total * prefactor
    # general gauge: two indices per photon
    total = 0
    N = {}
    for x in order:
        q = exchanges[x][0]
        q2 = dot(q, q)
        low = [q[m] * METRIC[m] for m in range(4)]
        N[x] = [[(METRIC[m] if m == k else 0) - gauge * low[m] * low[k] / q2 for k in range(4)] for m in range(4)]
    for both in product(range(16), repeat=len(order)):
        at = {x: divmod(b, 4) for x, b in zip(order, both)}
        w = 1
        for x in order:
            w = w * N[x][at[x][0]][at[x][1]]
        for li, (T, nm) in enumerate(zip(tensors, names)):
            key = tuple(at[x][0] if exchanges[x][1] == li else at[x][1] for x in nm)
            w = w * T[key]
        total = total + w
    return total * prefactor


def one_graviton(j1, P1, j2, P2, q):
    """One graviton between two massless lines: T1^{mu nu} T2_{mu nu} / q^2 with T = (j P + P j) / 4, where j is the current of the line and
    P the sum of its momenta before and after. No T has a trace, because j.P = 0, so the trace part of the graviton's propagator drops out."""
    return (dot(j1, j2) * dot(P1, P2) + dot(j1, P2) * dot(j2, P1)) / 8 / dot(q, q)


# ---------------------------------------------------------------------------- polarization vectors

def polarization_in(k, hand):
    """Polarization vector of an incoming photon in radiation gauge, from its momentum direction and own phase.
    k is the left-handed spinor of the photon's momentum. The vector is built from sigma matrices only."""
    n = abs(k[0]) ** 2 + abs(k[1]) ** 2
    a, b = k
    # k^T e sigma^i k with e = [[0, 1], [-1, 0]]; k^T e = (-b, a)
    x = a * a - b * b
    y = 1j * (a * a + b * b)
    z = -2 * a * b
    v = [c / (math.sqrt(2) * n) for c in (x, y, z)]
    if hand == "R":
        v = [c.conjugate() for c in v]
    return (0j, *v)


def polarization_out(k, hand):
    return tuple(c.conjugate() if isinstance(c, complex) else c for c in polarization_in(k, hand))


# ---------------------------------------------------------------------------- textbook rates for the self-test

def self_test(entry, momentum, rng):
    """Checks of this file against textbook identities and rates. Returns {name: worst miss}."""
    D = Dirac()
    out = {}
    worst = 0
    for m in range(4):
        for n in range(4):
            A, B = mul(D.g[m], D.g[n]), mul(D.g[n], D.g[m])
            for r in range(4):
                for c in range(4):
                    want = 2 * METRIC[m] if (m == n and r == c) else 0
                    worst = max(worst, abs(A[r][c] + B[r][c] - want))
    out["anticommutators of the Dirac matrices"] = worst
    w1 = w2 = w3 = 0
    g5 = mul(mul(mul(D.g[0], D.g[1]), D.g[2]), D.g[3])
    g5 = [[1j * x for x in r] for r in g5]
    for _ in range(50):
        l = entry(rng.uniform(.2, 3), rng.uniform(0, math.pi), rng.uniform(0, 6.28), rng.uniform(0, 6.28))
        p = momentum(l)
        for u, sign in ((D.left(l), -1), (D.right(l), 1)):
            w1 = max(w1, max(abs(x) for x in on_column(D.slash(p), u)))
            w2 = max(w2, max(abs(a - sign * b) for a, b in zip(on_column(g5, u), u)))
        L, R = D.left(l), D.right(l)
        S = D.slash(p)
        for r in range(4):
            for c in range(4):
                w3 = max(w3, abs(L[r] * D.bar(L)[c] + R[r] * D.bar(R)[c] - S[r][c]))
    out["Dirac equation"], out["hands (gamma5)"], out["sum over hands of u u-bar"] = w1, w2, w3
    # rates: electron on muon, pair to pair, two electrons, electron and positron, light on an electron
    bad = {k: 0 for k in ("electron on muon", "pair to another pair", "electron and positron", "light on an electron")}
    for _ in range(12):
        E, th = rng.uniform(.3, 3), rng.uniform(.3, 2.8)
        l1, l2 = entry(E, 0, 0, rng.uniform(0, 6)), entry(E, math.pi, 0, rng.uniform(0, 6))
        l3, l4 = entry(E, th, 0, rng.uniform(0, 6)), entry(E, math.pi - th, math.pi, rng.uniform(0, 6))
        p1, p2, p3, p4 = map(momentum, (l1, l2, l3, l4))
        s = dot([a + b for a, b in zip(p1, p2)], [a + b for a, b in zip(p1, p2)])
        t = dot([a - b for a, b in zip(p1, p3)], [a - b for a, b in zip(p1, p3)])
        u = -s - t
        H = (D.left, D.right)
        em = pp = bh = 0
        for a, b, c, d in product((0, 1), repeat=4):
            A, B, C, F = H[a](l1), H[b](l2), H[c](l3), H[d](l4)
            Mt = dot(D.current(D.bar(C), A), D.current(D.bar(F), B)) / t          # 1 -> 3, 2 -> 4
            Ms = dot(D.current(D.bar(B), A), D.current(D.bar(C), F)) / s          # 1, 2bar -> 3, 4bar
            Mb = dot(D.current(D.bar(C), A), D.current(D.bar(B), F)) / t          # positron line 4 -> 2
            em += abs(Mt) ** 2
            pp += abs(Ms) ** 2
            bh += abs(Mb - Ms) ** 2
        bad["electron on muon"] = max(bad["electron on muon"], abs(em / (8 * (s * s + u * u) / t ** 2) - 1))
        bad["pair to another pair"] = max(bad["pair to another pair"], abs(pp / (8 * (t * t + u * u) / s ** 2) - 1))
        book = 8 * ((s * s + u * u) / t ** 2 + (u * u + t * t) / s ** 2 + 2 * u * u / (s * t))
        bad["electron and positron"] = max(bad["electron and positron"], abs(bh / book - 1))
        co = 0
        for a, c in product((0, 1), repeat=2):
            for h1, h2 in product("LR", repeat=2):
                e1, e2 = polarization_in(l2, h1), polarization_out(l4, h2)
                T = line_tensor(D, H[a](l1), D.bar(H[c](l3)), p1,
                                [("in", p2, e1), ("out", [-x for x in p4], e2)])
                co += abs(T[()]) ** 2
        # massless Compton: sum over all hands of |M|^2 = 8 (-u/s - s/u), with u = (p1 - k')^2
        uu = dot([a - b for a, b in zip(p1, p4)], [a - b for a, b in zip(p1, p4)])
        bad["light on an electron"] = max(bad["light on an electron"], abs(co / (8 * (-uu / s - s / uu)) - 1))
    for k, v in bad.items():
        out["rate, all hands: " + k] = v
    return out
