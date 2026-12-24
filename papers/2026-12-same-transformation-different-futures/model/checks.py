"""Every calculation behind the paper, grouped so the groups can run in parallel.

Each check states its expected value before it is computed. A group returns
(records, values). A record is [label, paper location, statement, passed].

[Calculated] marks an exact value, an evaluated formula or a numerical run of
the stated equations. A run of the drive names the response it uses.
[Model input / derived bound] marks the value of a proved inequality.
"""
import random
from decimal import Decimal, localcontext
from fractions import Fraction as Fr
from math import cos, exp, log, pi, sin, sqrt

from . import counts as C
from . import curve
from . import engine as E

CALC, BOUND = "[Calculated]", "[Model input / derived bound]"


class Log:
    def __init__(self):
        self.rows, self.values = [], {}

    def ok(self, where, text, passed, label=CALC):
        self.rows.append([label, where, text, bool(passed)])

    def near(self, where, text, got, want, tol):
        self.ok(where, "%s: expected %.12g, tolerance %.1e" % (text, want, tol),
                abs(got - want) <= tol)

    def done(self):
        return self.rows, self.values


def s(x):
    return str(Fr(x))


# ------------------------------------------------------------------- opening
def opening():
    L = Log()
    amap = ((0, 1), (2, 0), (1, 0), (3, -1))
    L.ok("Eq. 2", "prq and qrp have the same ideal map on all four inputs",
         E.ideal_map(E.X) == E.ideal_map(E.Y) == amap)
    after = {}
    for name, word, left, right in (("X", E.X, Fr(23, 4), Fr(17, 4)),
                                    ("Y", E.Y, Fr(8), Fr(2))):
        done, sig, l, r, _ = E.run(word, right=Fr(5))
        L.ok("Section 1.1", "%s returns (0,1,1,0) and leaves stores %s, %s"
             % (name, left, right), done and sig == E.SEED and (l, r) == (left, right))
        after[name] = r
        path, sg, a, b = [], E.SEED, Fr(5), Fr(5)
        path.append([s(sg[1]), s(sg[2]), s(a), s(b)])
        for x in word:
            sg, a, b = E.step(sg, a, b, x)
            path.append([s(sg[1]), s(sg[2]), s(a), s(b)])
        L.values["path_" + name] = path
    L.ok("Section 1", "a fourth pulse q completes after X and fails after Y",
         E.run(E.X + "q", right=Fr(5))[0] and not E.run(E.Y + "q", right=Fr(5))[0])
    for conv in (False, True):
        for R4 in range(1, 33):
            R = Fr(R4, 4)
            for name, T in ((E.X, Fr(15, 4)), (E.Y, Fr(6))):
                want = R > T if conv else R >= T
                got = E.run(name + "q", left=Fr(5), right=R, strict=conv)[0]
                assert got == want
    L.ok("Eq. 4", "thresholds of prqq and qrpq are 15/4 and 6 at every quarter unit up to 8, both conventions", True)
    # A pooled store cannot tell the orders apart.
    rng = random.Random(4)
    same = True
    for _ in range(300):
        tail = "".join(rng.choice("pqrs") for _ in range(8))
        pool = [None, None]
        for i, w in enumerate((E.X, E.Y)):
            sg, l, r = E.SEED, Fr(5), Fr(5)
            for x in w:
                sg, l, r = E.step(sg, l, r, x)
            out = []
            for x in tail:
                n = E.step(sg, l, r, x)
                if n[1] + n[2] < 0:
                    out.append(False)
                    break
                sg, l, r = n
                out.append(sg)
            pool[i] = out
        same &= pool[0] == pool[1]
    L.ok("Section 1.2", "with one pooled store 300 random continuations answer identically after X and Y", same)
    f, v = E.pulse(2.0, 1.0, steps=256)
    top = exp(f)
    L.ok("Section 4", "smooth fourth pulse after Y ends below 7/2 and above 1", 1 < top < 3.5)
    L.ok("Section 4", "smooth fourth pulse after X reaches 4 exactly", E.pulse(4.25, 1.0)[0] == E.K)
    coarse = exp(E.pulse(2.0, 1.0, steps=64)[0])
    L.near("Section 4", "smooth output converged under step refinement", coarse, top, 1e-5)
    L.values.update(right_after_X=s(after["X"]), right_after_Y=s(after["Y"]),
                    fourth_after_X=4.0, fourth_after_Y=round(top, 5),
                    threshold_X="15/4", threshold_Y="6")
    # Section 10: error budget at R = 5 +- eta.
    worst = max(exp(E.pulse(2.0 + e, 1.0, steps=128)[0]) - (3.5 + e) for e in (0, .1, .2, .3, .4, .49))
    L.ok("Section 10", "low output stays below 7/2 + eta for supply errors up to 0.49", worst < 0)
    return L.done()


# --------------------------------------------------------------------- price
def price():
    L = Log()
    J = lambda g: (g + 1 / g) / 2 - 1
    good = True
    for g in (Fr(2), Fr(3), Fr(4), Fr(9, 2), Fr(7, 3)):
        for x in (Fr(1), Fr(1, 5), Fr(12)):
            A, B = x - x / g, g * x - x
            TX, TY = A + B, 2 * B
            good &= (TY - TX) / (2 * x) == J(g)
            good &= 1 + (TY - TX) / (2 * x) == (g + 1 / g) / 2 and TX / (2 * x) == (g - 1 / g) / 2
            good &= (1 + (TY - TX) / (2 * x)) ** 2 - (TX / (2 * x)) ** 2 == 1
    L.ok("Theorem 1, Eq. 6", "threshold width equals the pair price for linear energy, and the two coordinates satisfy c^2 - s^2 = 1", good)
    L.ok("Eq. 5", "J(4) = 9/8", J(Fr(4)) == Fr(9, 8))
    L.ok("Theorem 1", "the width law fails for energy x^2 at g = 2",
         ((4 - 1) - (1 - Fr(1, 4))) / Fr(2) != J(Fr(2)))
    back = 0                                  # p backward raises B by four at the left's expense
    b, c = Fr(1), Fr(1)
    for _ in range(2):
        back += 3 * b
        b, c = c, 4 * b
    ends = {w: E.run(w, left=Fr(5), right=Fr(5)) for w in (E.X, E.Y)}
    L.ok("Section 3", "with dark outer ports the request p^-1 r p^-1 costs 6 at the left: Y has 8, X has 23/4, while q completes only after X",
         back == 6 and [ends[w][2] for w in (E.X, E.Y)] == [Fr(23, 4), Fr(8)]
         and [E.run(w + "q", left=Fr(5), right=Fr(5))[0] for w in (E.X, E.Y)] == [True, False])
    h = lambda u: u if u <= 1 else 1 + (u - 1) / 4
    L.ok("Section 3", "for the bent law both orders cost 3/4 at x = 1",
         h(Fr(1)) - h(Fr(1, 4)) == h(Fr(4)) - h(Fr(1)) == Fr(3, 4))
    wave = lambda x: x * (1 + .1 * sin(2 * pi * log(x) / log(4)))
    grid = [10 ** (k / 200 - 3) for k in range(1201)]
    L.ok("Section 2", "at the single gain 4 an increasing law that is not linear passes the width test at every x tried",
         all(v < w for v, w in zip(map(wave, grid), map(wave, grid[1:])))
         and all(abs((2 * (wave(4 * x) - wave(x)) - (wave(4 * x) - wave(x / 4))) / (2 * wave(x)) - 9 / 8) < 1e-9 for x in grid)
         and abs(wave(2.) - 2 * wave(1.)) < 1e-9 < abs(wave(2 ** 1.5) / 2 ** 1.5 - wave(1.)))
    lit = (Fr(1, 2), Fr(1), Fr(1), Fr(0))
    after = {w: E.run(w, lit, Fr(5), Fr(5)) for w in (E.X, E.Y)}
    nxt = {w: [E.run(t, *after[w][1:4])[0] for t in "pq"] for w in after}
    L.ok("Section 3", "with light at A the two histories return (2,1,1,0) and neither set of continuations contains the other",
         all(z[0] and z[1] == (2, 1, 1, 0) for z in after.values())
         and after[E.X][2:4] == (Fr(17, 4), Fr(17, 4)) and after[E.Y][2:4] == (Fr(13, 2), Fr(2))
         and nxt == {E.X: [False, True], E.Y: [True, False]})
    # Theorem 2: a separating continuation between any two supplies.
    rng = random.Random(11)
    good = True
    for _ in range(400):
        lo, hi = sorted((Fr(rng.randint(1, 9000), 1000), Fr(rng.randint(1, 9000), 1000)))
        if lo == hi:
            continue
        j = 0
        while Fr(3, 4) / 4 ** j >= hi - lo:
            j += 1
        tick = Fr(3, 4) / 4 ** j
        reps = lo // tick + 1
        bill = reps * tick
        good &= lo < bill < hi
        if reps < 400:
            word = "p" * j + "prqr" * int(reps)
            good &= E.run(word, right=hi)[0] and not E.run(word, right=lo)[0]
    L.ok("Theorem 2", "400 random pairs of supplies separated by p^j (prqr)^a", good)
    good = all((R - Fr(3, 4)) // Fr(3, 4) - (R - 3) // Fr(3, 4) == 3
               for R in (Fr(k, 7) for k in range(21, 200)))
    L.ok("Section 3", "exactly three more repetitions of X fit after X than after Y", good)
    L.values["price"] = "9/8"
    return L.done()


# ----------------------------------------------------------------- histories
def histories():
    L = Log()
    for n in range(5):
        M = 4 ** n
        words = [E.H(m, n) for m in range(M)]
        e = 6 * n + 5
        want = ((0, e), (2, 0), (1, 0), (3, -e))
        L.ok("Theorem 6", "n = %d: %d distinct histories, one ideal map, %d of each letter" % (n, M, e),
             len(set(words)) == M and all(E.ideal_map(w) == want for w in words)
             and all(w.count(x) == e for w in words for x in "pqr"))
        L.ok("Eq. 16", "n = %d: every simulated cost equals 6 + 9(m + 1/4)/M and lies in (6, 15)" % n,
             all(E.cost(w) == E.history_cost(m, n) and 6 < E.cost(w) < 15 for m, w in enumerate(words)))
    for n in (0, 1, 2, 3):
        M = 4 ** n
        good, edge = True, True
        for R, inside in ((Fr(21), True), (21 - Fr(9, 2 * M) + Fr(1, 10 ** 6), True),
                          (21 + Fr(9, 2 * M) - Fr(1, 10 ** 6), True)):
            if n == 3 and R != 21:
                continue
            for m in range(M):
                ok1, sg, l, r, _ = E.run(E.H(m, n), right=R)
                good &= ok1 and sg == E.SEED
                for k in range(M):
                    good &= E.run(E.H(M - 1 - k, n), sg, l, r)[0] == (m <= k)
        if n:
            low, high = 21 - Fr(9, 2 * M), 21 + Fr(9, 2 * M)
            edge = (not E.run(E.H(0, n) + E.H(M - 1, n), right=low, strict=True)[0]
                    and E.run(E.H(1, n) + E.H(M - 1, n), right=high)[0])
        where = " at R = 21 and at 1e-6 inside both ends of the open interval" if n < 3 else " at R = 21"
        L.ok("Theorem 6", "n = %d: all %d comparisons complete exactly when m <= k%s" % (n, M * M, where), good)
        if n:
            L.ok("Theorem 6", "n = %d: at the exact ends of the interval an answer changes, at the lower end under strict completion and at the upper end under ordinary completion" % n, edge)
    for n in (4, 5):
        M = 4 ** n
        near = sorted({(m, k) for k in range(M) for m in (max(0, k - 1), k, min(M - 1, k + 1))})
        L.ok("Eq. 17", "n = %d: the %d pairs on and next to the diagonal keep the margin 9/(2M), and the total rises with m - k" % (n, len(near)),
             all((21 - E.sum_cost(m, k, n) >= Fr(9, 2 * M)) if m <= k else (E.sum_cost(m, k, n) - 21 >= Fr(9, 2 * M)) for m, k in near)
             and E.sum_cost(1, 0, n) > E.sum_cost(0, 0, n) > E.sum_cost(0, 1, n))
    L.ok("Section 6.2", "digits 12 give value 6, digits 22 ask m <= 5 and 21 ask m <= 6",
         E.digits(6, 2) == (1, 2) and E.digits(15 - 5, 2) == (2, 2) and E.digits(15 - 6, 2) == (2, 1))
    L.ok("Section 6.2", "the two requests after H_6 miss and spare 9/32",
         E.sum_cost(6, 5, 2) - 21 == Fr(9, 32) == 21 - E.sum_cost(6, 6, 2))
    # Worst-case and averaged supply errors.
    M, eps = 16, Fr(1, 2)
    yes = (eps - (E.sum_cost(6, 6, 2) - 21)) / (2 * eps)
    no = (eps - (E.sum_cost(6, 5, 2) - 21)) / (2 * eps)
    L.ok("Section 6.3", "uniform supply error: the combined request completes with probability 1/2 +- 9/(4 M eps)",
         yes == Fr(1, 2) + Fr(9, 4 * M) / eps and no == Fr(1, 2) - Fr(9, 4 * M) / eps)
    lim = Fr(9, 2 * M) / (21 + Fr(9, 2 * M))
    good = all(((1 + d) * E.sum_cost(m, k, 2) <= 21) == (m <= k)
               for d in (lim * Fr(999, 1000), -lim * Fr(999, 1000)) for m in range(16) for k in range(16))
    bad = all(((1 - lim) * E.sum_cost(m, k, 2) <= 21) == (m <= k) for m in range(16) for k in range(16))
    L.ok("Section 6.3", "common intensity error: every answer survives below the stated bound and one changes at it", good and not bad)
    # A gain error on q alone.
    def bill(word, e):
        b, c, total = Fr(1), Fr(1), Fr(0)
        for ch in word:
            if ch == "p":
                b /= 4
            elif ch == "q":
                total += (3 + 4 * e) * c
                c *= 4 * (1 + e)
            else:
                b, c = c, b
        return total, b, c
    e = Fr(1, 1000)
    L.ok("Section 6.3", "a q gain of 4(1 + e) returns (1, 1 + e) after X and (1 + e, 1) after Y",
         bill(E.X, e)[1:] == (1, 1 + e) and bill(E.Y, e)[1:] == (1 + e, 1))
    edge = {}
    for n in (1, 2, 3):
        M = 4 ** n
        yes = [E.H(m, n) + E.H(M - 1 - m, n) for m in range(M)]
        no = [E.H(m + 1, n) + E.H(M - 1 - m, n) for m in range(M - 1)]
        flip = []
        for words, sign in ((yes, 1), (no, -1)):
            lo, hi = 0, 2 ** 20
            while hi - lo > 1:
                mid = (lo + hi) // 2
                e = Fr(sign * mid, 2 ** 24)
                wrong = any((bill(w, e)[0] > 21) if sign > 0 else (bill(w, e)[0] <= 21) for w in words)
                lo, hi = (lo, mid) if wrong else (mid, hi)
            flip.append(hi / 2 ** 24)
        edge[n] = flip
        e = Fr(27, 168 * M - 36)
        L.ok("Section 6.3", "n = %d: the closest comparisons change at gain errors %.5f and -%.5f, inside the bound %.5f" % (n, flip[0], flip[1], e),
             max(flip) < e and all(bill(w, Fr(1, 500))[0] >= (1 + Fr(4, 1500)) * E.cost(w) for w in yes))
        if n < 3:
            small = [Fr(flip[0]) - Fr(1, 2 ** 24), Fr(1, 2 ** 24) - Fr(flip[1])]
            L.ok("Section 6.3", "n = %d: just inside those two errors all %d answers are right" % (n, M * M),
                 all((bill(E.H(m, n) + E.H(M - 1 - k, n), z)[0] <= 21) == (m <= k)
                     for z in small for m in range(M) for k in range(M)))
    L.values["gain_error"] = {str(n): ["%.4f" % z for z in edge[n]] for n in edge}
    for n in (0, 1, 2):
        M = 4 ** n
        good = all(E.ideal_map(E.W(m, n)) == E.IDENTITY and E.cost(E.W(m, n)) == 2 * E.history_cost(m, n)
                   for m in range(M))
        for m in range(M):
            for k in range(M):
                good &= E.run(E.W(m, n) + E.W(M - 1 - k, n), right=Fr(42))[0] == (m <= k)
        L.ok("Theorem 7", "n = %d: identity maps, cost 2 C_m, and every comparison at 42" % n, good)
    pts = sorted(2 * E.history_cost(m, 4) for m in range(256))
    L.ok("Theorem 7", "at n = 4 the identity costs have spacing 18/256 inside (12, 30)",
         all(b - a == Fr(18, 256) for a, b in zip(pts, pts[1:])) and 12 < pts[0] and pts[-1] < 30)
    extra = Fr(4 ** 17 - 1)
    nu = Fr(9, 16) / (2 * extra)
    L.near("Section 7", "stray intensity that flips a neighboring answer at n = 2", float(nu), 1.637e-11, 1e-14)
    seed = (Fr(1, 10 ** 12), Fr(1), Fr(1), Fr(0))
    base, lit = E.run(E.W(6, 2), right=Fr(42)), E.run(E.W(6, 2), seed, right=Fr(42))
    L.ok("Section 7", "intensity nu at A moves a further (4^17 - 1) nu from left to right",
         lit[0] and lit[3] - base[3] == extra * seed[0] == base[2] - lit[2])
    hi = (Fr(164, 10 ** 13), Fr(1), Fr(1), Fr(0))
    lo = (Fr(163, 10 ** 13), Fr(1), Fr(1), Fr(0))
    pair = E.W(6, 2) + E.W(15 - 5, 2)
    L.ok("Section 7", "at n = 2 the answer flips between 1.63e-11 and 1.64e-11",
         E.run(pair, hi, right=Fr(42))[0] and not E.run(pair, lo, right=Fr(42))[0])
    plain = []
    for n in (1, 2):
        M, G = 4 ** n, 4 ** (6 * n + 5)
        yes, no = E.stray_limits(E.H, n)
        plain.append(min(yes, no) == (17 + Fr(9, 2 * M)) / (G * G - 1))
        yes, no = E.stray_limits(E.W, n, right0=Fr(42))
        plain.append(min(yes, no) == Fr(9, 2 * M) / (G - Fr(1, G)))
    L.ok("Section 7", "common outer intensity at n = 1, 2: H_m limit (17 + 9/(2M))/(G^2 - 1) and W_m limit 9/(2M(G - 1/G)), G = 4^(6n+5), exactly", all(plain))
    L.values["plain_n2"] = "%.3g" % float(E.stray_limits(E.H, 2)[0])
    L.values["gain_shortfall"] = "%.1f" % (100 * (1 - (15 / 16) ** .5))
    L.ok("Section 10", "a common shortfall of 3.2% in the q gain takes the high output 4(1 - e)^2 to 15/4",
         abs(4 * (1 - .03175) ** 2 - 3.75) < 1e-3 and L.values["gain_shortfall"] == "3.2")
    L.values.update(costs={str(n): [s(E.history_cost(m, n)) for m in range(4 ** n)] for n in range(5)},
                    letters={str(n): 6 * n + 5 for n in range(5)}, nu_n2="%.3g" % float(nu),
                    word_6=E.H(6, 2))
    return L.done()


# --------------------------------------------------------------------- phase
def solver():
    """The drive solver against two sided sums, far from easy cases."""
    L = Log()
    inside, below, worst, tried = True, True, 0.0, 0
    for v in (-.49, -.3, -.05, 0.0, .4, 1.0, 2.9):
        for u in (.01, .3, 1.0, 30.0, 1024.0, 1e6):
            if 3 * u <= v:
                continue
            tried += 1
            f, after = E.pulse(v, u)
            lo, hi = E.pulse_bracket(v, u)
            inside &= lo - 1e-9 <= f <= hi + 1e-9
            below &= after > -.5
            worst = max(worst, hi - lo)
    L.ok("Eq. 8", "flat response: the default solver lies between two sided sums on %d inputs up to intensity 1e6" % tried, inside and worst < 1e-3 and tried == 37)
    L.ok("Eq. 8", "flat response: no balance reaches the cutoff at -1/2 on those inputs", below)
    f, after = E.pulse(1.0, 1024.0)
    L.ok("Eq. 8", "flat response: intensity 1024 from supply 1 ends at %.4f, above the cutoff" % after, after > -.5)
    return L.done()


def phase():
    L = Log()
    for name, word, want in (("X", E.X, (0.0, -0.75)), ("Y", E.Y, (-3.0, 0.0)),
                             ("XY", E.X + E.Y, (-3.75, 0.0)), ("YX", E.Y + E.X, (0.0, -3.75))):
        got = E.slopes(word)
        L.ok("Section 5", "%s returns conjugate slopes %s at B, C" % (name, want),
             max(abs(a - b) for a, b in zip(got, want)) < 1e-8)
        work = float(E.cost(word))
        L.near("Theorem 4", "work from the slopes of %s" % name, -sum(got), work, 1e-8)
    good = True
    for i in range(41):
        th = -pi + i * pi / 20
        A, B = 2 * cos(th) ** 2 + 0.5 * (1 - cos(th) ** 2), -0.75 * E.sin(2 * th)
        xb, xc = E.quadratures(E.X, right=th)
        yb, yc = E.quadratures(E.Y, right=th)
        for got, want in ((xb, (1, 0)), (xc, (A / 2, B / 2)), (yb, (A / 2, 2 * B)), (yc, (1, 0))):
            good &= max(abs(g - w) for g, w in zip(got, want)) < 1e-12
    L.ok("Section 5.1", "the table of returned quadratures at 41 angles", good)
    # General seeds: the work form from the slopes, any word, any lit amplitudes.
    rng = random.Random(5)
    good = True
    for _ in range(60):
        word = "".join(rng.choice("pqr") for _ in range(7))
        zb, zc = rng.uniform(.3, 2), rng.uniform(.3, 2)
        h = 1e-5
        st = ((zb, 0.0), (zc, 0.0))
        hi, lo, mid = (E.quadratures(word, right=x, start=st) for x in (h, -h, 0.0))
        w = -sum(mid[i][0] * (hi[i][1] - lo[i][1]) / (2 * h) for i in (0, 1))
        b, c, work = zb * zb, zc * zc, 0.0
        for x in word:
            if x == "p":
                b /= 4
            elif x == "q":
                work += 3 * c
                c *= 4
            else:
                b, c = c, b
        good &= abs(w - work) < 1e-6 * (1 + work)
    L.ok("Theorem 4", "60 random words on random lit inputs", good)
    # The drive of Appendix B integrated directly, dark D, phases aligned and turned.
    def field(z1, z2, y1, y2, th, Jt):
        E_ = z1 * z1 + z2 * z2 + y1 * y1 + y2 * y2
        s_ = Jt - E_ - 2.0
        chi = 1.0 - E.smooth_step(-2.0 * s_)
        eps = 1e-6
        dchi = ((1.0 - E.smooth_step(-2.0 * (s_ + eps))) - (1.0 - E.smooth_step(-2.0 * (s_ - eps)))) / (2 * eps)
        g = z1 * y1 - z2 * y2
        KK = E.K
        # omega = 2 dz^dy + d theta ^ dJ, H = K chi(s) g
        dHz1, dHz2 = KK * (chi * y1 - 2 * z1 * dchi * g), KK * (-chi * y2 - 2 * z2 * dchi * g)
        dHy1, dHy2 = KK * (chi * z1 - 2 * y1 * dchi * g), KK * (-chi * z2 - 2 * y2 * dchi * g)
        return (dHy1 / 2, dHy2 / 2, -dHz1 / 2, -dHz2 / 2, KK * dchi * g, 0.0)

    def flow(state, steps=400):
        h = 1.0 / steps
        for _ in range(steps):
            k1 = field(*state)
            k2 = field(*[x + h * k / 2 for x, k in zip(state, k1)])
            k3 = field(*[x + h * k / 2 for x, k in zip(state, k2)])
            k4 = field(*[x + h * k for x, k in zip(state, k3)])
            state = [x + h * (a + 2 * b + 2 * c + d) / 6 for x, a, b, c, d in zip(state, k1, k2, k3, k4)]
        return state
    out = flow([1.0, 0.0, 0.0, 0.0, 0.0, 2.0 + 2.0 + 1.0])
    f, _ = E.pulse(2.0, 1.0, steps=400)
    L.near("Appendix B.2", "Hamiltonian flow reproduces the scalar pulse after Y", out[0] ** 2, exp(f), 2e-6)
    out = flow([1.0, 0.0, 0.0, 0.0, 0.0, 4.25 + 2.0 + 1.0])
    L.near("Appendix B.2", "Hamiltonian flow delivers full gain after X", out[0] ** 2, 4.0, 1e-9)
    th = 0.7
    z, y = E.rotate(1.0, 0.0, -th)
    out = flow([z, 0.0, y, 0.0, th, 8.0 + 2.0 + 1.0])
    back = E.rotate(out[0], out[2], th)
    A, B = 2 * cos(th) ** 2 + 0.5 * E.sin(th) ** 2, -1.5 * E.sin(th) * cos(th)
    L.ok("Section 5.1", "Hamiltonian flow at right phase 0.7 returns (A, B)",
         abs(back[0] - A) < 1e-9 and abs(back[1] - B) < 1e-9)
    return L.done()


# --------------------------------------------------------------------- meter
def metering():
    L = Log()
    L.ok("Eq. 20", "the meter reads 4 at phase 0 and 1/4 at -pi/2",
         abs(E.meter(0) - 4) < 1e-15 and abs(E.meter(-pi / 2) - .25) < 1e-15)
    t = 2 * pi / 9
    good = True
    for R in (6.5, 8.0, 21.0):
        a = -t * (R - .75)
        good &= abs(E.meter(a + t * (R - .75)) - 4) < 1e-12 and abs(E.meter(a + t * (R - 3)) - .25) < 1e-12
    L.ok("Section 8", "with t = 2 pi/9 the two orders read 4 and 1/4 at R = 6.5, 8 and 21", good)
    # Sufficiency for unequal gaps, necessity by a common answer.
    rng = random.Random(8)
    good, tried = True, 0
    for _ in range(300):
        d = rng.uniform(.05, .6)
        T, rho, b = rng.uniform(.2, 2.5) / d, rng.uniform(0, .45), rng.uniform(0, .25)
        top = E.error_ceiling(T, d, rho, b)
        if top <= 1e-6:
            continue
        tried += 1
        v = [9.0]
        for _ in range(5):
            v.append(v[-1] - d * (1 if rng.random() < .4 else rng.uniform(1, 2)))
        m, left = rng.randrange(6), list(range(6))
        while len(left) > 1:
            hi, lo = v[left[0]], v[left[-1]]
            q = min(T * d, pi / 2)
            t = q / (hi - lo)
            a = -pi / 4 - t * (hi + lo) / 2
            xi, psi = rng.choice((-1, 1)) * rho * d, rng.choice((-1, 1)) * b
            r = E.meter(a + t * (v[m] + xi) + psi) + rng.choice((-1, 1)) * top * (1 - 1e-9)
            left = left[:-1] if r > 17 / 8 else left[1:]
        good &= left == [m]
    L.ok("Theorem 8", "%d random lists with a bound above 1e-6 identified with errors just below it, %d other draws skipped" % (tried, 300 - tried), good and tried > 200)
    good = True
    for _ in range(4000):
        d, T = rng.uniform(.05, .6), rng.uniform(.2, 30)
        rho, b = rng.uniform(0, .5), rng.uniform(0, .6)
        t, a = rng.uniform(0, T), rng.uniform(-9, 9)
        x = (t * d + pi / 2) % pi - pi / 2
        shift = rho * x / t if t else 0
        gap = (1 - 2 * rho) * x
        psi = max(-b, min(b, gap / 2))
        hi = E.meter(a + t * (5 + d - shift) - psi)
        lo = E.meter(a + t * (5 + shift) + psi)
        good &= abs(shift) <= rho * d + 1e-12 and abs(hi - lo) / 2 <= E.error_ceiling(T, d, rho, b) + 1e-9
    L.ok("Theorem 8", "4000 random settings: allowed errors bring the closest pair within twice the bound", good)
    good = True
    for n in (1, 2, 3):
        M = 4 ** n
        for v0, d in ((15 - Fr(9, 4 * M), Fr(9, M)), (30 - Fr(18, 4 * M), Fr(18, M))):
            v0, d = float(v0), float(d)
            rho, b = 7 / 18, 0.05
            top = E.error_ceiling(pi / (2 * d), d, rho, b) * (1 - 1e-9)
            for m in range(M):
                for xi in (-rho * d, rho * d):
                    for psi in (-b, b):
                        for e in (-top, top):
                            good &= E.read_digits(m, n, v0, d, xi, psi, e) == m
    L.ok("Corollary 9", "all histories through n = 3 read in 2n digits at every corner of the error box", good)
    L.ok("Section 8.2", "supplies are 15 - d/4 - m d and 30 - d/4 - m d",
         all(21 - E.history_cost(m, 3) == 15 - Fr(9, 256) - m * Fr(9, 64)
             and 42 - 2 * E.history_cost(m, 3) == 30 - Fr(18, 256) - m * Fr(18, 64) for m in range(64)))
    L.near("Section 9", "detector ceiling (15/8) cos(7 pi/18)", E.error_ceiling(1e9, 1.0, 7 / 18, 0), 15 / 8 * cos(7 * pi / 18), 1e-12)
    L.values.update(ceiling_7_18=round(15 / 8 * cos(7 * pi / 18), 6))
    return L.done()


# ------------------------------------------------------------------ extremes
class G:
    """Gaussian rationals."""
    __slots__ = ("x", "y")

    def __init__(self, x, y=0):
        self.x, self.y = Fr(x), Fr(y)

    def __add__(self, o):
        return G(self.x + o.x, self.y + o.y)

    def __sub__(self, o):
        return G(self.x - o.x, self.y - o.y)

    def __mul__(self, o):
        return G(self.x * o.x - self.y * o.y, self.x * o.y + self.y * o.x)

    def conj(self):
        return G(self.x, -self.y)

    def n2(self):
        return self.x ** 2 + self.y ** 2

    def inv(self):
        n = self.n2()
        return G(self.x / n, -self.y / n)

    def __eq__(self, o):
        return self.x == o.x and self.y == o.y


def act(M, i, v):
    v = list(v)
    v[i], v[i + 1] = M[0][0] * v[i] + M[0][1] * v[i + 1], M[1][0] * v[i] + M[1][1] * v[i + 1]
    return v


def debits(P, Wm, Q, v):
    """Signal energy increase at P in the order PWQ and in the order QWP."""
    n = lambda u: u[0].n2() + u[1].n2()
    one = act(P, 0, v)
    w = act(Q, 2, v)
    w = act(Wm, 1, w)
    two = act(P, 0, w)
    return n(one) - n(v), n(two) - n(w), two


def extremes():
    L = Log()
    rng = random.Random(3)
    g = lambda: G(rng.randint(-4, 4), rng.randint(-4, 4))
    z, o = G(0), G(1)
    basis = [[o if i == j else z for i in range(4)] for j in range(4)]
    good_match, good_ext = True, True
    for trial in range(200):
        u = rng.choice([G(1), G(-1), G(0, 1), G(Fr(3, 5), Fr(4, 5))])
        k = Fr(rng.randint(1, 6), rng.randint(1, 6))
        pbb = G(k)
        if trial % 2:
            P = [[u * pbb.inv(), z], [z, pbb]]
            Wm = [[g(), g()], [g(), g()]]
            Q = [[pbb.inv(), z], [z, g()]]
        else:
            P = [[u * pbb.inv(), z], [g(), pbb]]
            Wm = [[o, g()], [z, g()]]
            Q = [[pbb.inv(), z], [z, g()]]
        for v in basis:
            a = act(Q, 2, act(Wm, 1, act(P, 0, v)))
            b = act(P, 0, act(Wm, 1, act(Q, 2, v)))
            good_match &= all(x == y for x, y in zip(a, b))
        # Matrix of the debit difference from polarization on a, b, c.
        val = lambda v: (lambda t: t[0] - t[1])(debits(P, Wm, Q, v))
        F = [[None] * 3 for _ in range(3)]
        e = basis[:3]
        for i in range(3):
            F[i][i] = G(val(e[i]))
        for i in range(3):
            for j in range(i + 1, 3):
                re = (val([x + y for x, y in zip(e[i], e[j])]) - F[i][i].x - F[j][j].x) / 2
                im = (val([x + G(0, 1) * y for x, y in zip(e[i], e[j])]) - F[i][i].x - F[j][j].x) / 2
                F[i][j] = G(re, -im)
                F[j][i] = F[i][j].conj()
        det = (F[0][0] * (F[1][1] * F[2][2] - F[1][2] * F[2][1])
               - F[0][1] * (F[1][0] * F[2][2] - F[1][2] * F[2][0])
               + F[0][2] * (F[1][0] * F[2][1] - F[1][1] * F[2][0]))
        minors = sum((F[i][i] * F[j][j] - F[i][j] * F[j][i]).x for i, j in ((0, 1), (0, 2), (1, 2)))
        price_ = sum(x.n2() for r in P for x in r) / 2 - 1
        good_ext &= det == z and minors == -2 * price_ * Wm[0][1].n2()
    L.ok("Theorem 10", "200 matched triples: both orders agree on every input", good_match)
    L.ok("Theorem 10", "the eigenvalue product is -2 pi(P)|gamma|^2 and the determinant vanishes, exactly", good_ext)
    good = True
    for _ in range(300):
        P, Wm, Q = ([[g(), g()], [g(), g()]] for _ in range(3))
        e = basis
        inputs = [e[1], e[2], [x + y for x, y in zip(e[0], e[2])],
                  [x + G(0, 1) * y for x, y in zip(e[0], e[2])],
                  [x + y for x, y in zip(e[1], e[2])], [x + G(0, 1) * y for x, y in zip(e[1], e[2])]]
        runs = [debits(P, Wm, Q, v) for v in inputs]
        B0, C0, U, Ui, V, Vi = [a - b for a, b, _ in runs]
        v0 = ((U - C0) / 2) ** 2 + ((C0 - Ui) / 2) ** 2
        w0 = ((V - B0 - C0) / 2) ** 2 + ((B0 + C0 - Vi) / 2) ** 2
        Z = v0 + w0 - B0 * C0
        FL = runs[1][2][0].n2() + runs[1][2][1].n2()
        DL = runs[2][0] + runs[0][0]
        detP = (P[0][0] * P[1][1] - P[0][1] * P[1][0]).n2()
        good &= Z - DL * FL == (1 - detP) * (FL + C0)
    L.ok("Eq. 27", "300 arbitrary triples satisfy the residual identity on the six inputs, exactly", good)
    L.ok("Appendix A", "for p, r, q the signed extremes are -3/4 and 3 with product 9/4 = 2 J(4)",
         Fr(3, 4) * 3 == Fr(9, 4) == 2 * Fr(9, 8))
    return L.done()


# -------------------------------------------------------------------- counts
def counts():
    L = Log()
    rows = []
    for k in range(4):
        tick = Fr(3, 4) / 4 ** k
        rows.append([k, s(tick)] + [E.strict_count(v, tick) for v in (Fr(5), Fr(17, 4), Fr(2))])
    want = [[0, "3/4", 7, 6, 3], [1, "3/16", 27, 23, 11], [2, "3/64", 107, 91, 43], [3, "3/256", 427, 363, 171]]
    L.ok("Table 1", "strict completion counts at four scales", rows == want)
    good = True
    for k in range(3):
        tick = Fr(3, 4) / 4 ** k
        for word, col in (("", 2), (E.X, 3), (E.Y, 4)):
            c = rows[k][col]
            # The count includes a = 0, so repetitions 0 .. c-1 succeed and c fails.
            good &= E.run(word + "p" * k + "prqr" * (c - 1), right=Fr(5), strict=True)[0]
            good &= not E.run(word + "p" * k + "prqr" * c, right=Fr(5), strict=True)[0]
    L.ok("Table 1", "the counts agree with simulated runs", good)
    L.ok("Appendix C.3", "363/427 and 171/427 lie within 1/427 of 17/20 and 2/5",
         abs(Fr(363, 427) - Fr(17, 20)) < Fr(1, 427) and abs(Fr(171, 427) - Fr(2, 5)) < Fr(1, 427))
    L.ok("Eq. 34", "426/107 < 4 < 427/106", Fr(426, 107) < 4 < Fr(427, 106))
    L.ok("Appendix C.2", "x^2 at gain 2 and x at gain 4 have the same energies, with prices 1/4 and 9/8",
         (Fr(2) + Fr(1, 2)) / 2 - 1 == Fr(1, 4) and (Fr(4) + Fr(1, 4)) / 2 - 1 == Fr(9, 8)
         and all((Fr(2) ** j) ** 2 == Fr(4) ** j for j in range(-6, 7)))
    L.values["counts"] = rows
    return L.done()


# --------------------------------------------------------------- stray light
def stray():
    L = Log()
    table = []
    for n in (1, 2, 3):
        M = 4 ** n
        L.ok("Eq. 38", "n = %d: identities, inner cost C_m, letter counts (6n+5, 6n+5, 12n+10, 12n+10)" % n,
             all(E.ideal_map(E.T(m, n)) == E.IDENTITY and E.cost(E.T(m, n)) == E.history_cost(m, n)
                 and [E.T(m, n).count(x) for x in "pqrs"] == [6 * n + 5] * 2 + [12 * n + 10] * 2
                 for m in range(M)))
        yes, no = E.stray_limits(E.T, n)
        floor = 1 / (32 * M ** 1.5)
        L.ok("Theorem 12", "n = %d: all %d comparisons survive stray light beyond 1/(32 M^(3/2))" % (n, M * M),
             min(yes, no) >= floor)
        wy, wn = E.stray_limits(E.W, n, right0=Fr(42))
        table.append([n, M, float(min(wy, wn)), float(min(yes, no)), floor])
        eta = Fr(1, 32 * 8 ** n)
        good = True
        rng = random.Random(n)
        for _ in range(60):
            m, k = rng.randrange(M), rng.randrange(M)
            x, y = rng.choice((0, eta, eta / 3)), rng.choice((0, eta, eta / 7))
            good &= E.run(E.T(m, n) + E.T(M - 1 - k, n), (x, Fr(1), Fr(1), y))[0] == (m <= k)
        L.ok("Theorem 12", "n = %d: 60 random comparisons at the guaranteed intensity" % n, good)
        hard = min(yes, no) * Fr(1001, 1000)
        broken = any(E.run(E.T(m, n) + E.T(M - 1 - k, n), (hard, Fr(1), Fr(1), hard))[0] != (m <= k)
                     for k in range(M) for m in (k, k + 1) if m < M)
        L.ok("Theorem 12", "n = %d: just past the computed limit an answer is wrong" % n, broken)
    # Neighboring pairs alone would overstate the limit for some families.
    xa, ya = E.loops("A")
    four = [xa * 8, ya * 3, ya * 4, ya * 5]
    close = [(m, k) for k in range(4) for m in (k, k + 1) if m < 4]
    L.ok("Appendix D", "for the family X^8, Y^3, Y^4, Y^5 at A the search over all pairs gives 17/48 where neighbors alone give 11/24",
         E.stray_limits(four, 1)[0] == Fr(17, 48) and E.stray_limits(four, 1, pairs=close)[0] == Fr(11, 24)
         and not E.run(four[0] * 2, (Fr(2, 5), Fr(1), Fr(1), Fr(0)))[0] and E.run(four[0] * 2, (Fr(17, 48), Fr(1), Fr(1), Fr(0)))[0])
    # The routed family at n = 6, the first depth the theorem covers: the two
    # splits a = 2, 3, and four random cuts for each.
    rng = random.Random(6)
    n, M, good, counts_ok = 6, 4 ** 6, True, True
    for a in (2, 3):
        P, Z = 16 ** a, Fr(M, 16 ** a)
        if not Z >= 1:
            continue
        eta = Fr(P, 16 * M * M)
        for _ in range(4):
            k = rng.randrange(M - 1)
            for m in (k, k + 1):
                w = E.routed(E.digits(m, n), a)
                counts_ok &= [w.count(x) for x in "pqrs"] == [6 * n + 5, 5 * n + 5, 10 * n + 10, 8 * a + 12 * (n - a) + 10]
                counts_ok &= E.cost(w) == E.history_cost(m, n) - 1 + Fr(1, M)
                for x, y in ((0, 0), (eta, eta), (eta, 0), (0, eta)):
                    x, y = Fr(x), Fr(y)
                    first = E.run(w, (x, Fr(1), Fr(1), y))
                    counts_ok &= first[1] == (P * x, Fr(1, M), Fr(1), Z * y)
                    second = E.run(E.routed_test(E.digits(M - 1 - k, n)), first[1], first[2], first[3])
                    good &= first[0] and second[0] == (m <= k)
    L.ok("Eq. 39", "routed histories at n = 6, sampled at 2 splits and 4 random cuts each: letter counts, cost C_m - 1 + 1/M and outputs (P x, 1/M, 1, Z y)", counts_ok)
    L.ok("Theorem 12", "the same sampled comparisons survive stray intensity P/(16 M^2)", good)
    # The closed inequalities of the upper bound.
    L.ok("Appendix D.1", "constants: 400*4/3 <= 600, 600*48*84 < 1600^2, 2400*84 = 201600, 1200 <= 40^2",
         Fr(1600, 3) <= 600 and 600 * 48 * 84 < 1600 ** 2 and 2400 * 84 == 201600 and 1200 <= 1600)
    L.values["stray"] = table
    return L.done()


# ---------------------------------------------------------------- long tests
def visible():
    L = Log()
    H = log(2)
    out = {"flat": [], "quadratic": []}
    for name, kappa, law, depths in (("flat", None, E.loss, (2,)), ("quadratic", 1, E.quadratic(1), (2, 3, 4))):
        for n in depths:
            u = Fr(1, 4 ** n)
            D = 2 * u
            floor = C.pulse_floor(D, u, kappa=kappa)
            stages, N, y, J = C.long_test(Fr(3, 2), D, u, kappa=kappa)
            u, D = float(u), float(D)
            hb, hc, hv = E.drive_stages(stages, 1.5, law)
            # J is the least count allowed by J L(d - 3t) >= H, with t = L(d).
            each = law(D - u - 3 * law(D - u))
            L.ok("Appendix E.3", "%s response, M = %d: %d visits lose at least log 2 by the proof's bound and %d would not" % (name, 4 ** n, J, J - 1),
                 (J - 1) * each < H <= J * each, BOUND)
            ratio = []
            for v in (1.5 - D, 1.5 - 1.5 * D, 0.9):
                lb, lc, _ = E.drive_stages(stages, v, law)
                ratio += [lb * lc / (hb * hc), lc / hc]
            L.ok("Theorem 13", "%s response, M = %d: funded run ends at (1, 1/M) and in three low runs both the product and the C output end at most at half" % (name, 4 ** n),
                 (hb, hc) == (1.0, u) and hv >= 0 and max(ratio) <= .5)
            L.ok("Theorem 13", "%s response, M = %d: the construction uses %d right pulses and fewer than %d are excluded" % (name, 4 ** n, N, floor),
                 floor <= N, BOUND)
            scale = law(D - u) / H
            out[name].append({"M": 4 ** n, "lower_bound": floor, "constructed": N,
                              "lower_bound_scaled": round(floor * scale, 5), "constructed_scaled": round(N * scale, 5)})
    q = out["quadratic"]
    L.ok("Theorem 13", "quadratic response: the lower bound and the constructed count, times L(D-u)/log 2, both approach 1",
         all(abs(a[i] - 1) > abs(b[i] - 1) for a, b in zip(q, q[1:]) for i in ("lower_bound_scaled", "constructed_scaled"))
         and abs(q[-1]["constructed_scaled"] - 1) < .03, BOUND)
    # Pulse counts from the necessary bound for the flat response.
    counts_ = []
    for n in (2, 3, 4):
        M = 4 ** n
        low = C.pulse_floor(Fr(2, M), Fr(1, M))
        counts_.append([M, low, exp(M / 2) / (2 * exp(1))])
    L.ok("Eq. 47", "flat response: the lower bound on the pulse count over exp(M/2)/(2e) approaches 1 for M = 16, 64, 256",
         all(abs(b[1] / b[2] - 1) < abs(a[1] / a[2] - 1) for a, b in zip(counts_, counts_[1:]))
         and abs(counts_[-1][1] / counts_[-1][2] - 1) < .03, BOUND)
    good = True
    for D, u in ((1 / 8, 1 / 16), (.14, 1 / 16), (.2, 1 / 16), (.05, 1 / 64)):
        N, total = C.pulse_floor(D, u), 0.0
        for j in range(N):
            before, total = total, total + E.loss(D - u * (1.0 - 4.0 ** -j))
        good &= before < H <= total * (1 + 1e-12)
    L.ok("Eq. 42", "the lower bound is the first N at which the summed ceiling reaches log 2", good, BOUND)
    L.ok("Eq. 40", "the floating point values of L(d) agree with their enclosures to 1e-12 at 60 deficits",
         all(float(z.lo) * (1 - 1e-12) <= law(float(d)) <= float(z.hi) * (1 + 1e-12)
             for law, kappa in ((E.loss, None), (E.quadratic(1), Fr(1))) for d in (Fr(k, 57) for k in range(1, 31)) for z in [C.certified(C.lost, d, kappa)]))
    small = Fr(1, 2 ** 30)
    L.ok("Eq. 42", "quadratic response, u = 2^-30, D = 2u, H = 1: the bound is exactly 2^60 - 3",
         C.pulse_floor(2 * small, small, 1, 1) == 2 ** 60 - 3, BOUND)
    V, M = 15 - Fr(23, 1024), 256
    stages, used = C.long_test(V, Fr(2, M), Fr(1, M))[:2]
    L.ok("Appendix E.3", "flat response, M = 256, cut k = 0: the word of %.4e right pulses costs less than V, exactly, by less than 1e-54" % used,
         0 <= V - C.bill(stages) < Fr(1, 10 ** 54) and sum(w.count("q") * z for w, z in stages) == used)
    low, better, used = C.pulse_floor(Fr(1, 8), Fr(1, 16)), C.pulse_floor(Fr(1, 8), Fr(1, 16), last=True), C.long_test(Fr(3, 2), Fr(1, 8), Fr(1, 16))[1]
    L.ok("Eq. 42", "flat response, D = 1/8, u = 1/16: Eq. 42 excludes fewer than %d right pulses, a tighter bound on the last pulse excludes fewer than %d, and the construction uses %d" % (low, better, used),
         low < better < used, BOUND)
    # Raising the required final intensity to the supply gap ends the effect.
    caps = []
    for ratio in (Fr(1, 2), 1, 2):
        c = C.ceiling(Fr(1, 8), ratio * Fr(1, 8))
        caps.append([str(ratio), "unbounded" if c is None else c.show(6)])
    top = Fr(caps[1][1]) + Fr(1, 10 ** 6)
    L.ok("Theorem 13", "at D = 1/8, once u reaches D, the bounds of Eq. 42 add up to %s, so the product falls by less than 8.62%%" % caps[1][1],
         E.loss(1 / 8) <= float(top) and float(caps[2][1]) <= float(caps[1][1]) and 1 - exp(-float(top)) < .0862, BOUND)
    # Every letter: blocks q^i r p^i r cost 2 + 2/i letters per right pulse.
    good = True
    for i in (1, 2, 5):
        w = "q" * i + "r" + "p" * i + "r"
        sg = (Fr(0), Fr(1), Fr(1, 4 ** 8), Fr(0))
        good &= E.run(w, sg)[1] == sg and len(w) == 2 * i + 2 and E.cost(w, sg) == Fr(4 ** i - 1, 4 ** 8)
    L.ok("Appendix E.3", "blocks q^i r p^i r return the pair and cost (4^i - 1) y", good)
    # Stray light during a long comparison. The theorem uses the flat response.
    # The quadratic response replaces it here so the count stays small.
    law, n = E.quadratic(1), 2
    u, D = 1 / 16, 1 / 8
    stages, N, y, J = C.long_test(Fr(3, 2), Fr(1, 8), Fr(1, 16), kappa=1)
    P = sum(w.count("p") * r for w, r in stages)
    L.ok("Theorem 17", "in the word for the quadratic response, left pulses exceed right pulses by exactly n", P == N + n)

    def lit(v, x, yy):
        a, b, c, d, left = x, 1.0, 1.0, yy, 5.0
        for w, reps in stages:
            for _ in range(reps):
                for ch in w:
                    if ch == "r":
                        b, c = c, b
                    elif ch == "p":
                        left -= 3 * a - .75 * b
                        a, b = 4 * a, b / 4
                        if left < 0:
                            return None
                    else:
                        need = 3 * c - .75 * d
                        if need <= v:
                            v -= need
                            c, d = 4 * c, d / 4
                        else:
                            f, h_ = 0.0, 1 / 16
                            rate = lambda f: E.K - law(c * E.expm1(f) + d * E.expm1(-f) - v)
                            for _ in range(16):
                                k1 = rate(f); k2 = rate(f + h_ * k1 / 2); k3 = rate(f + h_ * k2 / 2); k4 = rate(f + h_ * k3)
                                f += h_ * (k1 + 2 * k2 + 2 * k3 + k4) / 6
                            v -= c * E.expm1(f) + d * E.expm1(-f)
                            c, d = c * exp(f), d * exp(-f)
        return b * c
    eta = 4.0 ** -P
    hi, lo = lit(1.5, eta, eta), lit(1.5 - D, eta, eta)
    L.ok("Theorem 17", "with the quadratic response in place of the flat one, at stray intensity 4^-P the long test still separates by a factor of two",
         hi is not None and lo is not None and lo / hi <= .5)
    L.ok("Theorem 17", "with the quadratic response, at stray intensity 4^(3-P) the left store runs out", lit(1.5, 4.0 ** (3 - P), 0.0) is None)
    L.values.update(rates=out, pulse_bounds={"eq_42": low, "last_pulse": better, "constructed": used},
                    pulse_lower_bounds=[{"M": a, "lower_bound": b, "leading_order": float("%.6g" % c)} for a, b, c in counts_], brightness=caps)
    return L.done()


# --------------------------------------------------------------------- curve
def optimum():
    L = Log()
    r = curve.evaluate()
    L.values["curve"] = r
    # Read each row back from its printed digits, with the definition of F
    # written out again in plain 50 digit decimals.
    with localcontext() as ctx:
        ctx.prec = 50
        def F(a, t):
            return ((a + (t * (-a * t).exp()).exp()) / (a + (-a * t).exp())).ln()
        good, step = len(r["table"]) == 7, Decimal("2e-6")
        for a, k, t, x, ratio in ([Decimal(z) for z in row] for row in r["table"]):
            mid = F(a, t)
            good &= F(a, t - step) < mid > F(a, t + step) and abs(mid - x) < Decimal("6e-7")
            good &= abs(a * t - k) < Decimal("2e-6") and abs((-mid).exp() - ratio) < Decimal("6e-7")
            good &= all(F(a, Decimal(j) / 20) <= mid for j in range(1, 400))
        L.ok("Table 2", "each of the seven rows gives a local maximum of F within 2e-6 of the printed t, the largest value on a grid to t = 20, and the printed contrast and ratio", good)
        a, off = Decimal(r["a_half"]), Decimal("1e-7")
        best = lambda a: max(F(a, Decimal(j) / 10 ** 4) for j in range(24000, 28001, 5))
        L.ok("Appendix G.1", "the best contrast on a fine grid passes log 2 within 1e-7 of the printed critical coefficient",
             best(a - off) > Decimal(2).ln() > best(a + off))
    for a, t in ((1.0, 2.723091), (.5, 4.044252), (2.0, 1.946345)):
        w, c = E.walk(a, t, 1e-4), E.contrast(a, t)
        L.near("Eq. 58", "the finite walk at a = %g tends to F(a, t)" % a, w, c, 1e-4)
        coarse = E.walk(a, t, 1e-2)
        L.ok("Eq. 58", "the finite walk at a = %g converges with step size" % a, abs(w - c) < abs(coarse - c))
    # Rescaled recursion of the probe. The rate exp(u) and the exact bend of the
    # response are both retained. L(beta) is far below the floating point range
    # at this beta, so the step l is set on its own as a stand-in for it.
    a, t = 1.0, 2.0
    beta = 2e-4
    l = 1e-4
    x, w = 0.0, -a * t
    for _ in range(int(t / l)):
        delta = l * exp(w / (1 + 2 * beta * w))
        x_new = x + delta
        w += a * l * exp(-x) * (4 * exp(-delta) - 1) / 3
        x = x_new
    L.near("Appendix I.5", "rescaled probe recursion with step l = 1e-4 and bend beta = 2e-4 set independently", x, E.contrast(a, t), 2e-3)
    good = True
    prev = None
    for i in range(1, 60):
        a = i / 10
        best = max(E.contrast(a, j / 200) for j in range(0, 200 * 30, 5))
        good &= prev is None or best < prev
        prev = best
    L.ok("Theorem 16", "the unrestricted optimum decreases in a on a grid", good)
    # Theorem 15 inequalities on random data.
    rng = random.Random(9)
    good = all((1 + N * x) * exp(-j * x) <= 1 + N * x - j * x + 1e-12
               for N, j, x in ((n_, rng.randint(0, n_), rng.uniform(0, 3)) for n_ in range(1, 400)))
    L.ok("Appendix F", "(1 + Nx) exp(-jx) <= 1 + Nx - jx", good)
    return L.done()


GROUPS = [("opening", opening), ("solver", solver), ("price", price), ("histories", histories), ("phase", phase),
          ("metering", metering), ("extremes", extremes), ("counts", counts), ("stray", stray),
          ("visible", visible), ("optimum", optimum)]
