"""The aperture law, the binding score, and what goes on after a part falls silent.

Part 1  An aperture and a thing. One joint state of three parts: the thing, the aperture, and everything outside both.
        share = [S(thing) + S(aperture) - S(thing and aperture)] / (2 S(thing)), S the entropy of a part.
Part 2  The binding score phi of a set of accounts over a history of exchanges.
Part 3  The whole, and histories in which one part falls silent and another goes on.

Conventions
  * Entropies are in bits. V, between 0 and 1, says how alike the outside is on the two sides of the thing: 1 when nothing outside tells
    the sides apart, 0 when something outside tells them apart for certain.
  * Part 1 works with 50 digits. A state is a dictionary {(x0, x1, ...): amplitude}. In the history of ten exchanges every account is
    empty (0) or full (1), and an exchange turns one unit between two accounts: with (c, s) a unit at the first account goes to
    c (first) + s (second), and a unit at the second goes to -s (first) + c (second).
  * Part 2 works in fractions wherever the history allows it. An exchange is (a, b, U): a gives, b receives, and U is a unitary 2 x 2
    matrix that acts on the pair (amplitude at a, amplitude at b). What counts for the score is the one number
    tau = U[1][0] * conjugate(U[0][1]), the amplitude that passes from a to b times the conjugate of the one that passes back.
  * Nothing here is random. Where a test needs many cases, Dice gives them: x -> 48271 x mod (2^31 - 1), the same on every machine.

Needs mpmath (see requirements.txt). The tests of this file are in build_fixtures.py.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations

from mpmath import matrix, mp, mpc, mpf

VERSION = "1.0.0"
mp.dps = 50
TINY = mpf(10) ** -40          # smaller weights are what rounding leaves of a zero
THETA = Fraction(1, 12)        # the threshold of the binding score, a setting and not a result


def high(x):
    """a number with 50 digits"""
    if isinstance(x, Fraction):
        return mpf(x.numerator) / x.denominator
    return mpc(x) if isinstance(x, complex) else x if isinstance(x, (mpf, mpc)) else mpf(x)


def is_exact(x):
    return isinstance(x, (int, Fraction)) and not isinstance(x, bool)


def _as_exact_real(x):
    """Maps any real int, Fraction, float, or finite mpmath.mpf to an exact Python Fraction
    (using exact dyadic mantissa*2^exp for binary floats and mpf), guaranteeing a strictly
    transitive total order across mixed exact/floating collections."""
    if isinstance(x, Fraction):
        return (0, x)
    if isinstance(x, int) and not isinstance(x, bool):
        return (0, Fraction(x))
    if isinstance(x, float):
        if x != x:
            raise ValueError("cannot order NaN")
        if x == float("inf"):
            return (1, Fraction(0))
        if x == float("-inf"):
            return (-1, Fraction(0))
        return (0, Fraction(x))
    if isinstance(x, mpf):
        if mp.isnan(x):
            raise ValueError("cannot order NaN")
        if mp.isinf(x):
            return (1 if x > 0 else -1, Fraction(0))
        sign, man, exp, _ = x._mpf_
        if man == 0:
            return (0, Fraction(0))
        val = Fraction(man << exp) if exp >= 0 else Fraction(man, 1 << (-exp))
        return (0, -val if sign else val)
    return _as_exact_real(high(x))


def above(x, y):
    """x > y under exact real ordering (fractions and exact dyadic values of floats/mpf)."""
    return _as_exact_real(x) > _as_exact_real(y)


def strictly_below(x, y):
    """x < y under exact real ordering (fractions and exact dyadic values of floats/mpf),
    strictly consistent with above(y, x)."""
    return _as_exact_real(x) < _as_exact_real(y)


class _ExactDesc:
    """Strictly transitive descending total order key across exact rationals, floats, and mpf."""
    __slots__ = ("v", "key")

    def __init__(self, v):
        self.v = v
        self.key = _as_exact_real(v)

    def __lt__(self, other):
        if self.key != other.key:
            return self.key > other.key
        return is_exact(self.v) and not is_exact(other.v)

    def __eq__(self, other):
        return self.key == other.key and (is_exact(self.v) == is_exact(other.v))


class _ExactAsc:
    """Strictly transitive ascending total order key across exact rationals, floats, and mpf."""
    __slots__ = ("v", "key")

    def __init__(self, v):
        self.v = v
        self.key = _as_exact_real(v)

    def __lt__(self, other):
        if self.key != other.key:
            return self.key < other.key
        return is_exact(self.v) and not is_exact(other.v)

    def __eq__(self, other):
        return self.key == other.key and (is_exact(self.v) == is_exact(other.v))


class Dice:
    """the same sequence of numbers on every machine: x -> 48271 x mod (2^31 - 1)"""
    M = 2 ** 31 - 1

    def __init__(self, seed):
        self.x = seed % self.M or 1

    def roll(self):
        self.x = 48271 * self.x % self.M
        return self.x

    def pick(self, a, b):
        """a whole number from a to b"""
        return a + self.roll() % (b - a + 1)

    def between(self, a, b):
        return high(a) + (high(b) - high(a)) * self.roll() / self.M


# ====================================================================================================== Part 1. The aperture

def _small_side(x):
    """min(x, 1 - x) in 50-digit mpf without catastrophic cancellation when x is an exact rational near 1."""
    if is_exact(x):
        return high(x if x <= Fraction(1, 2) else 1 - x)
    u = high(x)
    return u if u <= mpf("0.5") else 1 - u


def entropy(weights):
    """- sum p log2 p, using log1p on the largest weight when near 1 and a relative SVD zero floor
    (10^-(2*dps - 12)) so tiny genuine probabilities such as 1e-40..1e-80 are never discarded."""
    ws = sorted(w for w in map(high, weights) if w > 0)
    if not ws:
        return mpf(0)
    floor = ws[-1] * (mpf(10) ** -(2 * mp.dps - 12))
    ws = [w for w in ws if w > floor]
    if len(ws) <= 1 and abs(ws[0] - 1) < mpf(10) ** -(mp.dps - 6):
        return mpf(0)
    total = mp.fsum(ws)
    if len(ws) >= 2 and ws[-1] > mpf("0.5") and abs(total - 1) < mpf(10) ** -(mp.dps - 6):
        small = ws[:-1]
        rest = mp.fsum(small)
        return -(mp.fsum(w * mp.log(w) for w in small) + (1 - rest) * mp.log1p(-rest)) / mp.log(2)
    return -mp.fsum(w * mp.log(w) for w in ws) / mp.log(2)


def coin(x):
    """H(x), the entropy of a coin that shows heads with chance x, in bits.
    Uses u = min(x, 1 - x) and log1p(-u) with no TINY cutoff so extreme probabilities remain accurate."""
    u = _small_side(x)
    if u <= 0:
        return mpf(0)
    return -(u * mp.log(u) + (1 - u) * mp.log1p(-u)) / mp.log(2)


def share_even(V):
    """Share of the aperture in a thing with two sides of equal weight, when contact with the outside has only left marks and the
    aperture holds an account of the thing: 1 - H((1 + V)/2)/2"""
    return 1 - coin((1 + high(V)) / 2) / 2


def share_without_an_end(V_inside):
    """The same when the aperture holds none of the accounts of the thing, only traces of it. V_inside is the likeness of what it holds
    on the two sides: H((1 + V_inside)/2)/2, at most one half"""
    return coin((1 + high(V_inside)) / 2) / 2


def smaller_weight(p, V):
    """l = [1 - sqrt(1 - 4 p(1 - p)(1 - V^2))]/2 = 2 x / [1 + sqrt(1 - 4 x)],
    where x = u(1 - u)(1 - V^2) and u = min(p, 1 - p). Rationalized to avoid cancellation at extreme imbalance."""
    u = _small_side(p)
    one_minus_v2 = high((1 - V) * (1 + V)) if is_exact(V) else (1 - high(V)) * (1 + high(V))
    x = u * (1 - u) * one_minus_v2
    if x <= 0:
        return mpf(0)
    return (2 * x) / (1 + mp.sqrt(max(mpf(0), 1 - 4 * x)))


def larger_weight(p, V):
    """L = [1 + sqrt(1 - 4 p (1 - p)(1 - V^2))]/2 = 1 - smaller_weight(p, V), the larger weight of the state outside"""
    return 1 - smaller_weight(p, V)


def share_uneven(p, V):
    """Sides that weigh p and 1 - p, 0 < p < 1, the aperture in two orthogonal states on the two sides: 1 - H(L)/(2 H(p)).
    Evaluated via the rationalized smaller eigenvalue l = 1 - L and stable log1p binary entropy for full 50-digit accuracy
    even at extreme imbalance (e.g. p = 1e-51, 1e-52)."""
    if is_exact(p):
        if not (0 < p < 1):
            raise ValueError("p has to lie between 0 and 1")
    elif not (0 < high(p) < 1):
        raise ValueError("p has to lie between 0 and 1")
    denom = 2 * coin(p)
    if denom <= 0:
        raise ValueError("p is too close to 0 or 1 to resolve at current precision")
    return 1 - coin(smaller_weight(p, V)) / denom


def signature(V):
    """the best score in the two-question test of Clauser, Horne, Shimony and Holt: 2 sqrt(1 + V^2)"""
    return 2 * mp.sqrt(1 + high(V) ** 2)


def turned(before, with_outsider, sin2):
    """the dial: cos^2 t (value before) + sin^2 t (value with the outsider counted in)"""
    return (1 - high(sin2)) * high(before) + high(sin2) * high(with_outsider)


def share_turned(V, sin2):
    """the share after the ten exchanges: cos^2 t [1 - H((1 + V)/2)/2] + sin^2 t"""
    return turned(share_even(V), 1, sin2)


def signature_turned(V, sin2):
    """the best score after the ten exchanges: cos^2 t 2 sqrt(1 + V^2) + sin^2 t 2 sqrt 2"""
    return turned(signature(V), signature(1), sin2)


def best_chance_of_earlier_act(V, sin2):
    """An act of the far side BEFORE its last meeting with the outsider: the best chance that the aperture tells it from doing nothing,
    [1 + sin^2 t sqrt(1 - V^2)]/2. One half is a coin flip."""
    return (1 + high(sin2) * mp.sqrt(1 - high(V) ** 2)) / 2


# ------------------------------------------------------------------------------------------------ joint states

def entropy_of(state, part):
    """entropy of the listed places in a pure joint state, from the eigenvalues of what they hold"""
    n = len(next(iter(state)))
    rest = [k for k in range(n) if k not in part]
    a = {tuple(x[k] for k in part) for x in state}
    b = {tuple(x[k] for k in rest) for x in state}
    return entropy(weights_of(state, part if len(a) <= len(b) else rest))          # in a pure state both sides have the same weights


def own_state(state, part):
    """what the listed places hold by themselves: {(x, x'): entry}, everything else summed over"""
    n = len(next(iter(state)))
    rest = [k for k in range(n) if k not in part]
    by_rest, out = {}, {}
    for x, amp in state.items():
        by_rest.setdefault(tuple(x[k] for k in rest), []).append((tuple(x[k] for k in part), amp))
    for column in by_rest.values():
        for x, a in column:
            for y, b in column:
                out[x, y] = out.get((x, y), 0) + a * mp.conj(b)
    return out


def eigenvalues(entries):
    """of a Hermitian matrix {(x, y): entry}, block by block"""
    near = {}
    for (x, y), v in entries.items():
        near.setdefault(x, set()).add(x)
        if abs(high(v)) > TINY:
            near[x].add(y)
            near.setdefault(y, set()).add(x)
    out, seen = [], set()
    for x in sorted(near):
        if x in seen:
            continue
        block, todo = [], [x]
        seen.add(x)
        while todo:
            y = todo.pop()
            block.append(y)
            for z in sorted(near[y] - seen):
                seen.add(z)
                todo.append(z)
        block.sort()
        if len(block) == 1:
            out.append(mp.re(entries.get((x, x), 0)))
            continue
        M = matrix(len(block), len(block))
        real = True
        for i, u in enumerate(block):
            for j, v in enumerate(block):
                e = high(entries.get((u, v), 0))
                real = real and mp.im(e) == 0
                M[i, j] = e
        if real:
            out += list(mp.eigsy(M.apply(mp.re), eigvals_only=True))
        else:
            out += [mp.re(e) for e in mp.eighe(M, eigvals_only=True)]
    return out


def weights_of(state, part):
    """Squared Schmidt singular values of a pure joint state across (part, complement), computed directly via SVD
    on the rectangular amplitude matrix to avoid squaring the condition number at extreme imbalance."""
    n = len(next(iter(state)))
    part = list(part)
    rest = [k for k in range(n) if k not in part]
    rows = sorted({tuple(x[k] for k in part) for x in state})
    cols = sorted({tuple(x[k] for k in rest) for x in state})
    if len(rows) > len(cols):
        rows, cols, part, rest = cols, rows, rest, part
    r_idx = {r: i for i, r in enumerate(rows)}
    c_idx = {c: j for j, c in enumerate(cols)}
    A = matrix(len(rows), len(cols))
    real = True
    for x, amp in state.items():
        v = high(amp)
        real = real and mp.im(v) == 0
        A[r_idx[tuple(x[k] for k in part)], c_idx[tuple(x[k] for k in rest)]] = v
    if len(rows) == 1:
        return [mp.fsum(abs(A[0, j]) ** 2 for j in range(len(cols)))]
    with mp.workdps(mp.dps * 2):
        S = mp.svd_r(A.apply(mp.re), compute_uv=False) if real else mp.svd_c(A, compute_uv=False)
        return [mp.re(s) ** 2 for s in S]


def _exact_rank_le_one(state, part):
    """Exact rank <= 1 check across (part, complement) for states with exact int/Fraction amplitudes."""
    n = len(next(iter(state)))
    rest = [k for k in range(n) if k not in part]
    by_row = {}
    for x, amp in state.items():
        if amp != 0:
            by_row.setdefault(tuple(x[k] for k in part), {})[tuple(x[k] for k in rest)] = amp
    rows = list(by_row.values())
    if len(rows) <= 1:
        return True
    r0 = rows[0]
    k0, v0 = next(iter(r0.items()))
    for r in rows[1:]:
        if set(r) != set(r0):
            return False
        vr0 = r[k0]
        for k, v in r0.items():
            if v * vr0 != r[k] * v0:
                return False
    return True


def _entropy_with_workdps(state, part):
    return entropy(weights_of(state, part))


def shared_bits(state, thing, aperture):
    """S(thing) + S(aperture) - S(both)"""
    return entropy_of(state, thing) + entropy_of(state, aperture) - entropy_of(state, list(thing) + list(aperture))


MAX_SHARE_DPS = 2000


def share(state, thing, aperture):
    """the share of the aperture in the thing, straight from the joint state. The thing must be able to stand in more than one way.
    Adaptively raises working precision through the final subtraction and division when exact amplitudes have S(R) << max(S(A), S(RA)),
    and refuses with ValueError if an approximate input state cannot resolve the ratio."""
    thing, aperture = list(thing), list(aperture)
    both = thing + aperture
    base_dps = mp.dps
    all_exact = bool(state) and all(is_exact(a) for a in state.values())
    if all_exact and _exact_rank_le_one(state, thing):
        raise ValueError("the thing stands in one way only, so there is nothing to share")

    work = base_dps
    while True:
        with mp.workdps(work):
            sR = _entropy_with_workdps(state, thing)
            if sR <= 0:
                if not all_exact:
                    raise ValueError("the thing stands in one way only, so there is nothing to share")
                if work >= MAX_SHARE_DPS:
                    raise ValueError(f"unresolved share: S(R) remains below zero floor at {work} digits")
                work = min(MAX_SHARE_DPS, max(work * 2, 120))
                continue
            sA = _entropy_with_workdps(state, aperture)
            sRA = _entropy_with_workdps(state, both)
            scale = max(sR, sA, sRA)
            loss_digits = max(0, int(mp.ceil(mp.log10(scale / sR)))) if scale > sR else 0
            if not all_exact:
                if loss_digits >= base_dps - 10:
                    raise ValueError(
                        f"unresolved share: S(R) ~ 10^-{loss_digits} of max(S(A), S(RA)) cannot be resolved at {base_dps} input digits"
                    )
                return +((sR + sA - sRA) / (2 * sR))
            needed = base_dps + loss_digits + 25
            if work >= needed:
                return +((sR + sA - sRA) / (2 * sR))
            if needed > MAX_SHARE_DPS:
                raise ValueError(f"unresolved share: requires ~{needed} digits (exceeds cap {MAX_SHARE_DPS})")
            work = needed


def apply(state, places, sizes, U):
    """a lossless act U on the listed places, which have the given numbers of states. The last place runs fastest."""
    out = {}
    for x, amp in state.items():
        column = 0
        for k, d in zip(places, sizes):
            column = column * d + x[k]
        for row in range(len(U)):
            if U[row][column] != 0:
                y, left = list(x), row
                for k, d in reversed(list(zip(places, sizes))):
                    left, y[k] = divmod(left, d)
                y = tuple(y)
                out[y] = out.get(y, 0) + U[row][column] * amp
    return {x: a for x, a in out.items() if a != 0}


def lossless(dice, n):
    """an n x n unitary matrix: columns of complex numbers made orthogonal one after another"""
    columns = []
    while len(columns) < n:
        v = [mpc(dice.between(-1, 1), dice.between(-1, 1)) for _ in range(n)]
        for w in columns:
            c = mp.fsum(mp.conj(a) * b for a, b in zip(w, v))
            v = [b - c * a for a, b in zip(w, v)]
        size = mp.sqrt(mp.fsum(abs(a) ** 2 for a in v))
        if size > mpf(1) / 100:
            columns.append([a / size for a in v])
    return [[columns[j][i] for j in range(n)] for i in range(n)]


def world(dice, *sizes):
    """a joint state of parts with the given numbers of states"""
    state = {}

    def fill(x):
        if len(x) == len(sizes):
            state[x] = mpc(dice.between(-1, 1), dice.between(-1, 1))
        else:
            for i in range(sizes[len(x)]):
                fill(x + (i,))
    fill(())
    norm = mp.sqrt(mp.fsum(abs(a) ** 2 for a in state.values()))
    return {x: a / norm for x, a in state.items()}


def relation(V, p=Fraction(1, 2)):
    """A thing with two sides that weigh p and 1 - p, an aperture that stands differently on the two sides, and an outside whose two
    states have the likeness V. Places: 0 the thing, 1 the aperture, 2 the outside."""
    p_hi = high(p)
    one_minus_p = high(1 - p) if is_exact(p) else 1 - p_hi
    v_hi = high(V)
    one_minus_v2 = high((1 - V) * (1 + V)) if is_exact(V) else (1 - v_hi) * (1 + v_hi)
    rt_1mp = mp.sqrt(max(mpf(0), one_minus_p))
    state = {(0, 0, 0): mp.sqrt(max(mpf(0), p_hi)), (1, 1, 0): rt_1mp * v_hi, (1, 1, 1): rt_1mp * mp.sqrt(max(mpf(0), one_minus_v2))}
    return {x: a for x, a in state.items() if a != 0}


# ------------------------------------------------------------------------------------------------ one history of ten exchanges

ACCOUNTS = ("far 1", "far 2", "aperture 1", "aperture 2", "aperture 3", "aperture 4", "outsider 1", "outsider 2")
FAR, APERTURE, OUTSIDER = (0, 1), (2, 3, 4, 5), (6, 7)
BEGIN = {(1, 0, 1, 0, 0, 0, 1, 0): mpf(1)}          # three units: one with the far side, one with the aperture, one with the outsider


def exchange(state, a, b, c, s):
    """one unit turns between the accounts a and b. Two empty accounts stay empty, two full ones stay full."""
    out = {}
    for x, amp in state.items():
        if x[a] == x[b]:
            out[x] = out.get(x, 0) + amp
            continue
        y = list(x)
        y[a], y[b] = x[b], x[a]
        y, across = tuple(y), s if x[a] else -s
        out[x] = out.get(x, 0) + c * amp
        out[y] = out.get(y, 0) + across * amp
    return {x: a for x, a in out.items() if abs(a) > TINY}


def mark(outsider, end, c, s):
    """an outsider takes a trace of an end in three exchanges and leaves the end as it was"""
    first, second = outsider
    return [(first, end, 0, 1), (end, second, c, s), (first, end, 0, -1)]


def ten_exchanges(V, sin2):
    """The history, as a list of (a, b, c, s). Exchanges 1 to 5 open a relation between the far side and the aperture, 6 to 8 leave a trace
    of the far side with the outsider, so that the outside has the likeness V, and 9 and 10 turn that trace toward the aperture."""
    V, sin2 = high(V), high(sin2)
    e, u, v = mp.sqrt(mpf(1) / 2), mp.sqrt((1 + V) / 2), mp.sqrt((1 - V) / 2)
    c, s = mp.sqrt(1 - sin2), mp.sqrt(sin2)
    return ([(0, 1, e, e), (2, 3, e, e)] + mark((2, 3), 0, e, e)          # exchanges 1 and 2 stay inside one part, 3 to 5 join two
            + mark((6, 7), 0, u, v)
            + [(6, 4, c, s), (7, 5, c, s)])


def run(history, state=None):
    state = dict(BEGIN if state is None else state)
    for a, b, c, s in history:
        state = exchange(state, a, b, c, s)
    return state


def two_questions():
    """the two best questions to the far side: which of its accounts is full, and the same after an even turn between them"""
    first, second = (1, 0), (0, 1)
    look = {(first, first): 1, (second, second): -1}
    return look, {(first, second): -1, (second, first): -1}


def signature_of(state, thing=FAR, aperture=APERTURE):
    """the best score at the two questions above, over everything that the aperture can read: |F0 + F1| + |F0 - F1|, with F what a
    question leaves with the aperture and | | the sum of the sizes of the eigenvalues"""
    n = len(next(iter(state)))
    out = [k for k in range(n) if k not in thing and k not in aperture]
    columns = {}
    for x, amp in state.items():
        columns.setdefault(tuple(x[k] for k in out), []).append((tuple(x[k] for k in thing), tuple(x[k] for k in aperture), amp))
    left = []
    for question in two_questions():
        F = {}
        for column in columns.values():
            for y, m, a in column:
                for y2, m2, b in column:
                    q = question.get((y2, y), 0)
                    if q:
                        F[m, m2] = F.get((m, m2), 0) + q * a * mp.conj(b)
        left.append(F)
    total = mpf(0)
    for sign in (1, -1):
        both = {k: left[0].get(k, 0) + sign * left[1].get(k, 0) for k in set(left[0]) | set(left[1])}
        total += mp.fsum(abs(e) for e in eigenvalues(both))
    return total


def signature_of_pair(state):
    """best CHSH score of two places with two states each over all Hermitian readings with eigenvalues in [-1, 1]
    (including constant +-1 readings): max(2, 2 sqrt(lambda_1 + lambda_2)) (Horodecki, Horodecki and Horodecki, 1995)"""
    rho = own_state(state, [0, 1])
    pauli = [{(0, 1): 1, (1, 0): 1}, {(0, 1): mpc(0, -1), (1, 0): mpc(0, 1)}, {(0, 0): 1, (1, 1): -1}]
    T = matrix(3, 3)
    for i, A in enumerate(pauli):
        for j, B in enumerate(pauli):
            T[i, j] = mp.re(mp.fsum(rho.get(((a1, b1), (a0, b0)), 0) * x * y for (a0, a1), x in A.items() for (b0, b1), y in B.items()))
    w = sorted(mp.eigsy(T.T * T, eigvals_only=True))
    return max(mpf(2), 2 * mp.sqrt(max(mpf(0), w[-1] + w[-2])))


def distance(rho, sigma):
    """largest difference between the entries of two states"""
    return max((abs(rho.get(k, 0) - sigma.get(k, 0)) for k in set(rho) | set(sigma)), default=mpf(0))


def best_chance(rho, sigma):
    """best chance of telling two equally likely states apart in one reading: 1/2 + (sum of the sizes of the eigenvalues of the difference)/4"""
    d = {k: rho.get(k, 0) - sigma.get(k, 0) for k in set(rho) | set(sigma)}
    return mpf(1) / 2 + mp.fsum(abs(e) for e in eigenvalues(d)) / 4


def found_with_the_aperture(state):
    """the chance that the aperture finds the outsider's unit on its own two receiving accounts"""
    return mp.fsum(abs(a) ** 2 for x, a in state.items() if x[4] + x[5])


# ====================================================================================================== Part 2. The binding score

SWAP = ((0, 1), (1, 0))            # X: the two accounts trade what they hold
FLIP = ((0, 1), (-1, 0))           # F: the same, and what goes from the giver to the receiver changes sign
FLIP_REV = ((0, -1), (1, 0))       # F_rev = X F X = -F: FLIP written from the opposite endpoint orientation
KICK = ((1, 0), (0, -1))           # Z: nothing passes; the sign of the receiver's own amplitude changes
OPERATORS = {"X": SWAP, "F": FLIP, "F_rev": FLIP_REV, "Z": KICK}


def tau(U):
    """the one number of an exchange that the score uses: 1 for X, -1 for F, 0 for Z"""
    return U[1][0] * U[0][1].conjugate()


def pairs_of_returns(h, factors=None):
    """Every pair of returns in a history, in the order in which they begin.

    A return leaves the hub a by an exchange a -> v1, goes on by the very next exchange of v1, which has to be v1 -> v2, and so on, and
    comes home to a by the very next exchange in which a takes part. A pair is a return and the one that a begins right after it, with
    equally many accounts on the way and no account twice. Its key is (a, first way, second way). Its observation is (x, y): for each
    return the real part of the product of the numbers tau of its exchanges.
    Gives back the number of ends of each account and {key: [observations]}. An account has one end in every exchange that it gives or
    receives in, so an exchange of an account with itself counts twice."""
    f = factors if factors is not None else [tau(U) for _, _, U in h]
    next_of_giver, next_of_receiver, last, ends = [-1] * len(h), [-1] * len(h), {}, {}
    for i in range(len(h) - 1, -1, -1):
        a, b = h[i][0], h[i][1]
        next_of_giver[i], next_of_receiver[i] = last.get(a, -1), last.get(b, -1)
        last[a] = last[b] = i
        ends[a] = ends.get(a, 0) + 1
        ends[b] = ends.get(b, 0) + 1

    def trip(i, a):
        """(accounts on the way, value, index of the next exchange of a), or None"""
        if i < 0 or h[i][0] != a or h[i][1] == a:
            return None
        home = next_of_giver[i]
        if home < 0 or h[home][1] != a:
            return None
        way, seen, product = [], {a}, 1
        while True:
            v = h[i][1]
            product = product * f[i]
            if v == a:
                return (tuple(way), product.real, next_of_receiver[i]) if i == home else None
            if v in seen:
                return None
            way.append(v)
            seen.add(v)
            i = next_of_receiver[i]
            if i < 0 or i > home or h[i][0] != v:
                return None

    seen_by_key = {}
    for i in range(len(h)):
        a = h[i][0]
        one = trip(i, a)
        two = trip(one[2], a) if one else None
        if two and len(one[0]) == len(two[0]) and not set(one[0]) & set(two[0]):
            seen_by_key.setdefault((a, one[0], two[0]), []).append((one[1], two[1]))
    return ends, seen_by_key


def weight(z, ends_of_hub):
    """Weight of a key with the observations z = (x_0, y_0), (x_1, y_1), ...

    With M observations put n = floor((M - 3)/2) and L = M - 2 - n. The half differences are v_j = (z_(j+1) - z_j)/2, and
    C_t = (1/n) sum_(j<n) v_j v_(j+L+t) for t = 0, 1, for x and for y separately. The weight is (4 n/ends) |C_0(x) C_1(y) - C_1(x) C_0(y)|.
    Fewer than five observations weigh nothing. Whole numbers and fractions stay exact."""
    M = len(z)
    if M < 5:
        return 0
    n = (M - 3) // 2
    L = M - 2 - n
    S = []
    for part in (0, 1):
        d = [z[j + 1][part] - z[j][part] for j in range(M - 1)]
        for t in (0, 1):
            total = 0
            for j in range(n):
                total = total + d[j] * d[j + L + t]
            S.append(total)
    area = abs(S[0] * S[3] - S[1] * S[2])          # 16 n^2 times the determinant
    return Fraction(area) / (4 * n * ends_of_hub) if is_exact(area) else area / (4 * n * ends_of_hub)


def edges_of(h, factors=None):
    """[(weight, set of accounts, key, number of observations)] of all keys of a history, exact descending order"""
    ends, rows = pairs_of_returns(h, factors)
    found = [(weight(z, ends[key[0]]), frozenset((key[0],) + key[1] + key[2]), key, len(z)) for key, z in rows.items()]
    return sorted(found, key=lambda e: (_ExactDesc(e[0]), e[2]))


def bottleneck(B, edges):
    """Over all ways to cut B into two parts, the smallest of the largest weights that cross the cut and lie inside B.
    Sorts internal edges in exact descending order so rational scores never lose precision."""
    B = frozenset(B)
    inside = sorted([(w, V) for w, V, *_ in edges if V <= B and above(w, 0)], key=lambda e: _ExactDesc(e[0]))
    if len(B) < 2 or not inside:
        return Fraction(0)
    if len(B) > 14:
        raise ValueError("too many accounts to go through all cuts")
    first, *others = sorted(B)
    lightest = 0                                           # place in the list of the lightest of the heaviest crossing edges so far
    for r in range(len(others)):
        for more in combinations(others, r):
            side = frozenset((first,) + more)
            here = next((n for n, (_, V) in enumerate(inside) if V & side and V - side), None)
            if here is None:
                return Fraction(0)
            lightest = max(lightest, here)
    return inside[lightest][0]


def phi(B, h):
    """the binding score of the set B of accounts over the history h"""
    return bottleneck(B, edges_of(h))


def passing_sets(accounts, edges, theta=THETA):
    """[(set, score)] of all sets of two or more accounts that score more than theta"""
    out = []
    for r in range(2, len(accounts) + 1):
        for B in combinations(sorted(accounts), r):
            score = bottleneck(B, edges)
            if above(score, theta):
                out.append((frozenset(B), score))
    return out


def perspectives(passing):
    """Of the sets that score more than the threshold, those whose score strictly falls on every strict superset.
    Uses exact rational comparison for fractions and TINY tolerance only for approximate floating/mpf scores.
    Any two perspectives are disjoint or strictly nested."""
    return [(B, s) for B, s in passing if all(strictly_below(t, s) for C, t in passing if B < C)]


def crosses(key, B, side):
    """does the key lie inside B and on both sides of the cut?"""
    V = frozenset((key[0],) + key[1] + key[2])
    return V <= frozenset(B) and bool(V & frozenset(side)) and bool(V - frozenset(side))


def count_ends(B, h):
    B = set(B)
    return sum((a in B) + (b in B) for a, b, _ in h)


def act(event, psi):
    """what one exchange does to the amplitudes psi, a dictionary {account: amplitude}. An exchange of an account with itself does nothing."""
    a, b, U = event
    if a == b:
        return psi
    out, x, y = dict(psi), psi.get(a, 0), psi.get(b, 0)
    out[a], out[b] = U[0][0] * x + U[0][1] * y, U[1][0] * x + U[1][1] * y
    return out


def evolve(h, psi):
    """the earliest exchange first"""
    for event in h:
        psi = act(event, psi)
    return psi


def weight_in(B, psi):
    """the squared size of the amplitudes on B"""
    total = 0
    for a in sorted(B):
        x = psi.get(a, 0)
        total = total + (x * x.conjugate()).real
    return total


# ------------------------------------------------------------------------------------------------ histories

def fast(j):
    """the sign that changes every round"""
    return j % 2


def slow(j):
    """the sign that changes every second round"""
    return j // 2 % 2


def ping(a, b, minus):
    """a -> b and straight back. The return has the value 1, or -1 when minus is set."""
    return [(a, b, SWAP), (b, a, FLIP if minus else SWAP)]


def rounds(one_round, m):
    return [event for j in range(m) for event in one_round(j)]


def halves(j, second=slow):
    """the two halves, 0 1 2 and 3 4 5, each with its hub first"""
    return ping(0, 1, fast(j)) + ping(0, 2, second(j)) + ping(3, 4, fast(j)) + ping(3, 5, second(j))


FILL = [(6, 7, SWAP), (6, 7, SWAP)]          # two exchanges outside, so that all histories have the same number of ends everywhere


def reference(m):
    """six accounts, two halves, joined by a two-way bridge between the hubs"""
    return rounds(lambda j: halves(j) + ping(0, 3, fast(j)) + FILL, m)


def split(m):
    """the same without the bridge: each hub exchanges with itself instead"""
    return rounds(lambda j: halves(j) + [(0, 0, SWAP), (3, 3, SWAP)] + FILL, m)


def lockstep(m):
    """the bridge is there, and all signs change together"""
    return rounds(lambda j: halves(j, fast) + ping(0, 3, fast(j)) + FILL, m)


def one_way(m):
    """both exchanges of the bridge run from 0 to 3"""
    return rounds(lambda j: halves(j) + [(0, 3, SWAP), (0, 3, SWAP)] + FILL, m)


def feed_forward(m):
    """the reference with every exchange written from the lower to the higher number, so that nothing ever returns"""
    return [(min(a, b), max(a, b), U) for a, b, U in reference(m)]


def outside_drive(m):
    """no bridge. Two accounts outside, 6 and 7, touch both hubs in every round and pass nothing on."""
    return rounds(lambda j: halves(j) + [(6, 0, KICK), (6, 3, KICK), (0, 7, KICK), (3, 7, KICK)], m)


def chance_exchange(dice):
    """an exchange with the matrix ((a + ib, c + id), (-c + id, a - ib))/sqrt(N), N = a^2 + b^2 + c^2 + d^2, for whole numbers a, b, c, d
    from a ball: all directions alike, up to the grid of whole numbers"""
    while True:
        a, b, c, d = (dice.pick(-1000, 1000) for _ in range(4))
        N = a * a + b * b + c * c + d * d
        if 0 < N <= 10 ** 6:
            r = mp.sqrt(N)
            return ((mpc(a, b) / r, mpc(c, d) / r), (mpc(-c, d) / r, mpc(a, -b) / r))


BATH_SEED = 271828


def embedded(m, seed=BATH_SEED):
    """the six accounts of the reference inside a bath of three more, 6 7 8. All exchanges with the bath and in it are chance exchanges."""
    dice = Dice(seed)

    def one_round(j):
        bath = []
        for a, b in ((3, 6), (6, 7), (6, 8)):
            bath += [(a, b, chance_exchange(dice)), (b, a, chance_exchange(dice))]
        return halves(j) + ping(0, 3, fast(j)) + bath
    return rounds(one_round, m)


def bath_only(m, seed=BATH_SEED):
    """the ways of the reference, with a chance exchange in place of every one of its exchanges"""
    dice = Dice(seed)
    return [(a, b, chance_exchange(dice)) for a, b, _ in reference(m)]


def three(a0, a1, a2, m):
    """one hub and two leaves"""
    return rounds(lambda j: ping(a0, a1, fast(j)) + ping(a0, a2, slow(j)), m)


def four(a0, a1, a2, a3, m):
    """one hub and three leaves"""
    return rounds(lambda j: ping(a0, a1, fast(j)) + ping(a0, a2, slow(j)) + ping(a0, a3, fast(j)), m)


def web(m, joined=True):
    """six accounts and nothing else: two islands, joined by a bridge between the hubs or not"""
    return rounds(lambda j: halves(j) + (ping(0, 3, fast(j)) if joined else [(0, 0, SWAP), (3, 3, SWAP)]), m)


CLUSTER_M = frozenset(range(6))
LEFT, RIGHT = frozenset((0, 1, 2)), frozenset((3, 4, 5))


def letters(h):
    """a history with letters for its operators, [[a, b, "X"], ...]"""
    name = {U: s for s, U in OPERATORS.items()}
    return [[a, b, name[U]] for a, b, U in h]


# ------------------------------------------------------------------------------------------------ what leaves the score alone

def commuted(h):
    """neighbors with no account in common trade places, once through the list. Gives the new list and the number of trades."""
    h, i, trades = list(h), 0, 0
    while i + 1 < len(h):
        if {h[i][0], h[i][1]}.isdisjoint((h[i + 1][0], h[i + 1][1])):
            h[i], h[i + 1] = h[i + 1], h[i]
            trades += 1
            i += 2
        else:
            i += 1
    return h, trades


def renamed(h, names):
    return [(names[a], names[b], U) for a, b, U in h]


def turned_over(event):
    """the same exchange written from the other side: giver and receiver trade places, and so do the rows and the columns of U.
    Amplitudes move exactly as before."""
    a, b, U = event
    return (b, a, ((U[1][1], U[1][0]), (U[0][1], U[0][0])))


def upward(h):
    """every exchange written from the lower to the higher number, with its operator turned over as well"""
    return [turned_over(e) if e[0] > e[1] else e for e in h]


def times(A, B):
    return tuple(tuple(A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in (0, 1)) for i in (0, 1))


def adjoint(A):
    return ((A[0][0].conjugate(), A[1][0].conjugate()), (A[0][1].conjugate(), A[1][1].conjugate()))


def transfer_matrix(U):
    """2 x 2 transfer matrix T(e) = diag(U_10, U_01) for post-extraction U(2) gauge conjugation."""
    return ((U[1][0], 0), (0, U[0][1]))


def value_of_loop(H):
    """(|trace H|^2 - |H|^2)/2, |H|^2 the sum of the squared sizes of the entries. For a diagonal H = diag(u, v) it is Re(u conj v)."""
    trace = H[0][0] + H[1][1]
    return ((trace * trace.conjugate()).real - sum((x * x.conjugate()).real for row in H for x in row)) / 2


# ------------------------------------------------------------------------------------------------ two accounts as two two-state systems

def lift(U, last):
    """A 4 x 4 matrix for two accounts that may be empty or full, in the order empty-empty, empty-full, full-empty, full-full. U acts on the
    pair (full-empty, empty-full), two empty accounts stay, and two full ones get the factor `last`."""
    L = [[0] * 4 for _ in range(4)]
    L[0][0], L[3][3] = 1, last
    order = (2, 1)
    for i in (0, 1):
        for j in (0, 1):
            L[order[i]][order[j]] = U[i][j]
    return L


def determinant(U):
    return U[0][0] * U[1][1] - U[0][1] * U[1][0]


def passed_on(L):
    """What the second account shows of the first after one exchange, when the second was even before: the three sizes (singular values) of
    the map from the three axes of the first account to those of the second, the largest first"""
    pauli = [((0, 1), (1, 0)), ((0, mpc(0, -1)), (mpc(0, 1), 0)), ((1, 0), (0, -1))]
    T = matrix(3, 3)
    for p, A in enumerate(pauli):
        for q, B in enumerate(pauli):
            total = mpc(0)
            for i in range(4):                                             # trace of (1 x B) L (A x 1) L*
                for k in range(4):
                    for l in range(4):
                        a = A[k >> 1][l >> 1] if (k & 1) == (l & 1) else 0
                        if a == 0:
                            continue
                        for j in range(4):
                            b = B[j & 1][i & 1] if (i >> 1) == (j >> 1) else 0
                            if b != 0:
                                total += b * high(L[i][k]) * a * mp.conj(high(L[j][l]))
            T[q, p] = mp.re(total) / 4
    return [mp.sqrt(abs(w)) for w in sorted(mp.eigsy(T.T * T, eigvals_only=True), reverse=True)]


# ====================================================================================================== Part 3. After a part falls silent

def causal_future(A, h):
    """The exchanges that the accounts A can have reached through a chain of exchanges and that lie outside the causal past of every exchange
    in which A takes part. The order in which unrelated exchanges are listed does not matter for it."""
    reach, forward = set(A), []
    for e in h:
        if e[0] in reach or e[1] in reach:
            reach |= {e[0], e[1]}
            forward.append(e)
    past, out = set(A), []
    for e in reversed(forward):
        if e[0] in past or e[1] in past:
            past |= {e[0], e[1]}
        else:
            out.append(e)
    return out[::-1]


def _clean_start(start):
    """Drops explicit zero coefficients and empty account rows so sparse storage never affects participation."""
    out = {}
    for a, v in start.items():
        row = {i: c for i, c in v.items() if c != 0}
        if row:
            out[a] = row
    return out


def carried(h, start):
    """Runs a history on inputs instead of on one state. start: {account: {input: coefficient}}. Gives the coefficients before every
    exchange and at the end."""
    states, now = [], _clean_start(start)
    for a, b, U in h:
        states.append(now)
        if a == b:
            continue
        x, y, now = now.get(a, {}), now.get(b, {}), dict(now)
        for place, (p, q) in ((a, U[0]), (b, U[1])):
            mix = {i: p * x.get(i, 0) + q * y.get(i, 0) for i in set(x) | set(y)}
            row = {i: c for i, c in mix.items() if c != 0}
            if row:
                now[place] = row
            else:
                now.pop(place, None)
    return states, now


def _validate_inputs(start):
    """Validates and normalizes an input map {account: {input: coefficient}}.
    Drops explicit zero entries on accounts when the input is live elsewhere, and rejects empty domains
    or malformed zero-only input columns consistently across takes_part, least_weight, most_weight, and all_norm_inside."""
    raw_inputs = sorted({i for v in start.values() for i in v})
    clean = _clean_start(start)
    live_inputs = sorted({i for v in clean.values() for i in v})
    if not raw_inputs or not live_inputs:
        raise ValueError("input map requires a nonempty input domain")
    if live_inputs != raw_inputs:
        missing = sorted(set(raw_inputs) - set(live_inputs))
        raise ValueError(f"input map contains zero-only input column(s): {missing}")
    return clean, live_inputs


def takes_part(B_after, after, start, theta=THETA):
    """Is the carried state at work in the exchanges that are scored?

    For every input that is not zero and for every cut of B_after there has to be a key across the cut that weighs more than theta, and in
    every one of its observations at least one exchange on one of its two returns must act on an amplitude that is not zero.

    Rejects successor sets with fewer than two accounts, empty input domains, zero-only input columns, and mixed account rows.
    Gives back (answer, {input: [keys that are at work]}, number of observations that are idle for every input)."""
    B = sorted(set(B_after))
    if len(B) < 2:
        raise ValueError("takes_part requires a successor set of at least two accounts")
    clean, inputs = _validate_inputs(start)
    states, _ = carried(after, clean)
    if any(len(v) > 1 for now in states for v in now.values()):
        raise ValueError("an account holds a mixture of inputs; going through the inputs one by one would not settle the question")
    heavy = [(V, key) for w, V, key, _ in edges_of(after) if above(w, theta) and V <= frozenset(B)]
    at_work, idle = {}, None
    for i in inputs:
        flags = [0 if any(now.get(place, {}).get(i, 0) != 0 for place in e[:2]) else 1 for e, now in zip(after, states)]
        rows = pairs_of_returns(after, flags)[1]                           # an observation is (1, 1) when nothing on either way acts on the input
        at_work[i] = [key for _, key in heavy if all(z != (1, 1) for z in rows[key])]
        quiet = {(key, n) for key, zs in rows.items() for n, z in enumerate(zs) if z == (1, 1)}
        idle = quiet if idle is None else idle & quiet
    everything = True
    for i in inputs:
        for r in range(1, len(B)):
            for side in combinations(B, r):
                if not any(crosses(key, B, side) for key in at_work[i]):
                    everything = False
    return everything, at_work, len(idle or ())


def _real_diag(val):
    """Extracts the real value of a Hermitian diagonal entry, preserving int/Fraction exactly."""
    if is_exact(val):
        return val
    if isinstance(val, complex):
        if abs(val.imag) > 1e-12:
            raise ValueError(f"Hermitian diagonal entry has nonzero imaginary part: {val}")
        return val.real
    if isinstance(val, mpc):
        if abs(mp.im(val)) > TINY:
            raise ValueError(f"Hermitian diagonal entry has nonzero imaginary part: {val}")
        return mp.re(val)
    return val


def _gram_extrema(B, now, inputs):
    """Minimum and maximum of ||P_B U psi||^2 over all unit complex input states psi on `inputs`.
    Exact in arbitrary-precision integer/Fraction arithmetic whenever the compressed Gram matrix is diagonal with
    exact entries (compared natively via _ExactAsc without 50-digit truncation). Extracts real parts of complex
    Hermitian diagonals cleanly. For general non-diagonal Hermitian Gram matrices, falls back to the 50-digit
    numerical eigensolver (approximate, TINY = 1e-40 zero floor)."""
    if not inputs:
        return 0, 0
    B_list = sorted(B)
    entries, diagonal = {}, True
    for p, i in enumerate(inputs):
        for q, j in enumerate(inputs):
            val = 0
            for a in B_list:
                v = now.get(a, {})
                ci, cj = v.get(i, 0), v.get(j, 0)
                if ci != 0 and cj != 0:
                    conj_ci = mp.conj(ci) if isinstance(ci, mpc) else (ci.conjugate() if isinstance(ci, complex) else ci)
                    val = val + conj_ci * cj
            if p != q and (val != 0 if is_exact(val) else abs(val) > TINY):
                diagonal = False
            if val != 0 or p == q:
                entries[(p, q)] = val
    if diagonal:
        diag = [_real_diag(entries.get((p, p), 0)) for p in range(len(inputs))]
        return min(diag, key=_ExactAsc), max(diag, key=_ExactAsc)
    vals = [mpf(0) if abs(e) < TINY else e for e in eigenvalues({k: high(v) for k, v in entries.items()})]
    return min(vals), max(vals)


def _state_all_norm_inside(B_set, now, inputs):
    """Exact check that every unit input state on `inputs` has squared norm identically 1 inside B_set:
    (1) the complementary transfer matrix outside B_set is identically zero, and
    (2) the compressed Gram matrix on B_set is the identity on `inputs`.
    Avoids all spectral approximation for exact rational histories."""
    if not inputs:
        return False
    for a, v in now.items():
        if a not in B_set:
            for i in inputs:
                c = v.get(i, 0)
                if c != 0 if is_exact(c) else abs(c) > TINY:
                    return False
    B_list = sorted(B_set)
    for p, i in enumerate(inputs):
        for q, j in enumerate(inputs):
            val = 0
            for a in B_list:
                v = now.get(a, {})
                ci, cj = v.get(i, 0), v.get(j, 0)
                if ci != 0 and cj != 0:
                    conj_ci = mp.conj(ci) if isinstance(ci, mpc) else (ci.conjugate() if isinstance(ci, complex) else ci)
                    val = val + conj_ci * cj
            target = 1 if p == q else 0
            if is_exact(val):
                if val != target:
                    return False
            elif abs(val - target) > TINY:
                return False
    return True


def all_norm_inside(B, after, start, at_all_prefixes=True):
    """Exact C3 (at_all_prefixes=True) or C2 (at_all_prefixes=False) norm-preservation check:
    verifies identically zero complementary transfer matrix outside B and identity Gram matrix on B
    without spectral tolerance on exact rational histories (uses TINY = 1e-40 tolerance on floating entries).
    Validates nonempty, non-zero-column input domain consistently with takes_part."""
    clean, inputs = _validate_inputs(start)
    states, end = carried(after, clean)
    B_set = frozenset(B)
    snapshots = states + [end] if at_all_prefixes else [end]
    return all(_state_all_norm_inside(B_set, now, inputs) for now in snapshots)


def least_weight(B, after, start):
    """Infimum over all unit complex input states on `start` of the squared norm on B across all prefixes of `after`.
    Exact for diagonal rational Gram matrices (using native rational comparisons); approximate (50-digit eigensolver)
    for general non-diagonal matrices. Validates input domain consistently with takes_part."""
    clean, inputs = _validate_inputs(start)
    states, end = carried(after, clean)
    mins = [_gram_extrema(B, now, inputs)[0] for now in states + [end]]
    return min(mins, key=_ExactAsc)


def most_weight(B, after, start):
    """Supremum over all unit complex input states on `start` of the squared norm on B across all prefixes of `after`.
    Exact for diagonal rational Gram matrices (using native rational comparisons); approximate (50-digit eigensolver)
    for general non-diagonal matrices. Validates input domain consistently with takes_part."""
    clean, inputs = _validate_inputs(start)
    states, end = carried(after, clean)
    maxs = [_gram_extrema(B, now, inputs)[1] for now in states + [end]]
    return max(maxs, key=_ExactAsc)


def swaps(*pairs):
    return [(a, b, SWAP) for a, b in pairs]


def kicks(*pairs):
    return [(a, b, KICK) for a, b in pairs]


LOCAL, BEYOND = (0, 1, 2), (3, 4, 5)
HANDOVER = swaps((0, 3), (1, 4), (2, 5))
DEAD_WIRE = kicks((0, 3), (1, 4), (2, 5))
PARK = swaps((3, 6), (4, 7), (5, 8))
INPUTS = {a: {a: 1} for a in LOCAL}          # one input on each local account


def continuity(name, m):
    """(accounts beyond, handover, history after it) of the examples of Part 3, with m rounds"""
    if name == "witness":                    # the three accounts beyond take over and go on
        return BEYOND, HANDOVER, three(3, 4, 5, m)
    if name == "dead_wire":                  # the same history afterwards, but nothing was handed over
        return BEYOND, DEAD_WIRE, three(3, 4, 5, m)
    if name == "parked_outside":             # what was handed over waits on 6 7 8 while 3 4 5 go on without it
        return BEYOND, HANDOVER, PARK + three(3, 4, 5, m) + PARK
    if name == "parked_inside":              # seven accounts. First 3 4 5 9 are busy and 6 7 8 hold the state, then the other way round
        opening = [(0, a, SWAP) for a in (3, 3, 4, 4, 5, 5, 9, 9)]
        return tuple(range(3, 10)), opening + swaps((0, 6), (1, 7), (2, 8)), four(3, 4, 5, 9, m) + PARK + four(6, 7, 8, 9, m)
    if name == "fetched_back_first":         # parked and fetched back before the exchanges that are scored
        return BEYOND, HANDOVER, PARK + PARK + three(3, 4, 5, m)
    if name == "sent_off_at_the_end":        # at work all the time, and then one amplitude leaves
        return BEYOND, HANDOVER, three(3, 4, 5, m) + swaps((3, 6))
    if name == "swap_empty":                 # C1-false control: handed over, empty post-history (C1=0, C2=1, C3=1, C4=0)
        return BEYOND, HANDOVER, []
    if name == "dead_wire_empty":            # C1-false control: nothing handed over, empty post-history (C1=0, C2=0, C3=0, C4=0)
        return BEYOND, DEAD_WIRE, []
    if name == "double_park":                # C1-false control: handed over, parked and returned with no active triple (C1=0, C2=1, C3=0, C4=0)
        return BEYOND, HANDOVER, PARK + PARK
    raise ValueError(name)
