"""Independent second-route verification of the aperture, binding, and continuity properties.

    python3 tests/test_independent.py

Nothing in this file imports aperture_binding_engine.py or build_fixtures.py.
Tested properties:
  1. Pure tripartite double-entry conservation, monotonicity, two-sided mark formulas, and the (4, 16, 8)
     rank-15 support-purification counterexample via dense 50-digit density matrices.
  2. Ten-exchange 256-state simulation (shares at 50 digits, CHSH via binary64 local unmarking across all
     66 (V, sin^2 t) pairs, no-signaling after-visit zero trace distance, before-visit Helstrom bias
     sin^2 t sqrt(1 - V^2)), plus Bell-pair dial counterexample.
  3. Return-pair bottleneck connectivity in exact rational arithmetic via two independent return-pair
     extractors (anchor-checked successor scan and 4-contact interval-window scan) AND two independent
     connectivity algorithms (threshold component merging and max-min Floyd-Warshall clique closure), verified
     across all 1,530 nonempty subsets of the six matched histories at k = 3, closed forms at k = 1, 3, 257,
     2049, forbidden two-account counterexample, exact rational gap regressions at N = 10^30 (~1.25e-61) and
     N = 10^22 (~1.25e-45), and scope-boundary counterexamples (shift-free 3-order alternating-order lockstep
     and literal 2-order negative controls, 8-round fixed-order common-sign witness, single do-nothing event
     fragility, sparse-square & irrational-rotation aperiodic sequences, non-(alpha, beta) 6/7-spoke stars,
     and true 6-neighbor non-uniform concatenation).
  4. Post-extraction U(2) transfer-frame conjugation invariance (binary64 complex arithmetic), orientation
     reversal, and laminarity on random histories.
  5. Independent 7-support active-participation (C4) and C1..C4 verification across all 9 continuity histories
     (6 main + 3 C1-false controls), exact per-key self-loop stream counts/weights/idle flags, and all 3 support degeneracies.
"""
from __future__ import annotations

import itertools
import json
import math
import os
import random
import sys
import unittest
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations

from mpmath import matrix, mp, mpc, mpf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.dont_write_bytecode = True

mp.dps = 50
RNG = random.Random(20261222)


def load_fixtures():
    for rel in ("out/fixtures.json", "published/fixtures.json"):
        p = os.path.join(ROOT, rel)
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                return json.load(f)
    raise FileNotFoundError("no fixtures.json found in out/ or published/")


FIX = load_fixtures()


# --------------------------------------------------------------------------------------------- Independent Part 1 math

def H_bin(x):
    x = mpf(x)
    if x <= 0 or x >= 1:
        return mpf(0)
    return -(x * mp.log(x, 2) + (1 - x) * mp.log(1 - x, 2))


def dense_rdm(psi, dims, keep):
    """Reduced density matrix for pure state vector psi over tensor-product dimensions `dims`."""
    n = len(dims)
    trace_out = [i for i in range(n) if i not in keep]
    d_keep = math.prod(dims[i] for i in keep)
    strides = [1] * n
    for i in range(n - 2, -1, -1):
        strides[i] = strides[i + 1] * dims[i + 1]
    keep_strides = [1] * len(keep)
    for i in range(len(keep) - 2, -1, -1):
        keep_strides[i] = keep_strides[i + 1] * dims[keep[i + 1]]

    buckets = {}
    for idx, amp in enumerate(psi):
        if abs(amp) < mpf("1e-45"):
            continue
        coords = [(idx // strides[i]) % dims[i] for i in range(n)]
        k_idx = sum(coords[keep[m]] * keep_strides[m] for m in range(len(keep)))
        t_key = tuple(coords[i] for i in trace_out)
        buckets.setdefault(t_key, []).append((k_idx, amp))

    rho = matrix(d_keep, d_keep)
    for items in buckets.values():
        for i, a in items:
            for j, b in items:
                rho[i, j] += a * mp.conj(b)
    return rho


def vn_entropy(rho):
    vals = [mp.re(e) for e in mp.eighe(rho, eigvals_only=True)]
    return -mp.fsum(e * mp.log(e, 2) for e in vals if e > mpf("1e-40"))


def dense_share(psi, dims, R, A):
    sR = vn_entropy(dense_rdm(psi, dims, R))
    sA = vn_entropy(dense_rdm(psi, dims, A))
    sRA = vn_entropy(dense_rdm(psi, dims, list(R) + list(A)))
    return (sR + sA - sRA) / (2 * sR)


def trace_distance_half(rho1, rho2):
    diff = rho1 - rho2
    vals = [mp.re(e) for e in mp.eighe(diff, eigvals_only=True)]
    return mp.fsum(abs(e) for e in vals) / 2


def simulate_8_accounts(V, sin2_t, extra_after=None):
    """Independent dense 256-state simulation of the 10-exchange protocol."""
    psi = [mpf(0)] * 256

    def idx_of(bits):
        v = 0
        for b in bits:
            v = (v << 1) | b
        return v

    psi[idx_of((1, 0, 1, 0, 0, 0, 1, 0))] = mpf(1)

    def apply_ex(vec, a, b, c, s):
        out = list(vec)
        ba, bb = 7 - a, 7 - b
        for k in range(256):
            xa, xb = (k >> ba) & 1, (k >> bb) & 1
            if xa == 1 and xb == 0:
                partner = k ^ (1 << ba) ^ (1 << bb)
                va, vb = vec[k], vec[partner]
                out[k] = c * va - s * vb
                out[partner] = s * va + c * vb
        return out

    V, sin2_t = mpf(V), mpf(sin2_t)
    e = mp.sqrt(mpf(1) / 2)
    u, v = mp.sqrt((1 + V) / 2), mp.sqrt((1 - V) / 2)
    c, s = mp.sqrt(1 - sin2_t), mp.sqrt(sin2_t)
    seq = [
        (0, 1, e, e), (2, 3, e, e),
        (2, 0, 0, 1), (0, 3, e, e), (2, 0, 0, -1),
        (6, 0, 0, 1), (0, 7, u, v), (6, 0, 0, -1),
        (6, 4, c, s), (7, 5, c, s),
    ]
    snapshots = [list(psi)]
    for step_idx, (a, b, ca, sa) in enumerate(seq, 1):
        psi = apply_ex(psi, a, b, ca, sa)
        if extra_after is not None and extra_after[0] == step_idx:
            _, ea, eb, ec, es = extra_after
            psi = apply_ex(psi, ea, eb, ec, es)
        snapshots.append(list(psi))
    return snapshots


# --------------------------------------------------------------------------------------------- Independent Part 2 math

def indep_edges_and_rows(history):
    """Independent return-pair extraction with strict anchor verification on BOTH legs."""
    n = len(history)
    own = {}
    for idx, (a, b, _) in enumerate(history):
        own.setdefault(a, []).append(idx)
        if b != a:
            own.setdefault(b, []).append(idx)

    pos_in_own = {}
    for acc, lst in own.items():
        for k, idx in enumerate(lst):
            pos_in_own[(acc, idx)] = k

    ends = {}
    for a, b, _ in history:
        ends[a] = ends.get(a, 0) + 1
        ends[b] = ends.get(b, 0) + 1

    taus = []
    for _, _, U in history:
        u10, u01 = U[1][0], U[0][1]
        if isinstance(u10, (int, Fr)) and isinstance(u01, (int, Fr)):
            taus.append(Fr(u10) * Fr(u01))
        else:
            taus.append(complex(u10) * complex(u01).conjugate())

    def trace_return(start_idx, expected_hub):
        if start_idx < 0:
            return None
        src, nxt, _ = history[start_idx]
        if src != expected_hub or nxt == expected_hub:
            return None
        k_hub = pos_in_own[(expected_hub, start_idx)]
        if k_hub + 1 >= len(own[expected_hub]):
            return None
        home_idx = own[expected_hub][k_hub + 1]
        if history[home_idx][1] != expected_hub:
            return None
        cur = start_idx
        visited = {expected_hub}
        path = []
        times = []
        prod = Fr(1) if isinstance(taus[cur], Fr) else 1.0 + 0j
        while True:
            _, v, _ = history[cur]
            prod = prod * taus[cur]
            times.append(cur)
            if v == expected_hub:
                if cur != home_idx:
                    return None
                next_hub_pos = pos_in_own[(expected_hub, home_idx)] + 1
                next_idx = own[expected_hub][next_hub_pos] if next_hub_pos < len(own[expected_hub]) else -1
                val = prod if isinstance(prod, Fr) else prod.real
                return tuple(path), val, next_idx, tuple(times)
            if v in visited:
                return None
            visited.add(v)
            path.append(v)
            kv = pos_in_own[(v, cur)]
            if kv + 1 >= len(own[v]):
                return None
            cur = own[v][kv + 1]
            if cur > home_idx or history[cur][0] != v:
                return None

    obs = {}
    time_obs = {}
    for i in range(n):
        hub = history[i][0]
        r1 = trace_return(i, hub)
        if r1 is None or r1[2] < 0:
            continue
        r2 = trace_return(r1[2], hub)
        if r2 is None:
            continue
        p1, x1, _, t1 = r1
        p2, y1, _, t2 = r2
        if len(p1) == len(p2) and hub not in p1 and hub not in p2 and set(p1).isdisjoint(p2):
            key = (hub, p1, p2)
            obs.setdefault(key, []).append((x1, y1))
            time_obs.setdefault(key, []).append((t1, t2))

    weights = {}
    for key, seq in obs.items():
        M = len(seq)
        if M < 5:
            continue
        nn = (M - 3) // 2
        L = M - 2 - nn
        dx = [seq[j + 1][0] - seq[j][0] for j in range(M - 1)]
        dy = [seq[j + 1][1] - seq[j][1] for j in range(M - 1)]
        sx0 = sum(dx[j] * dx[j + L] for j in range(nn))
        sx1 = sum(dx[j] * dx[j + L + 1] for j in range(nn))
        sy0 = sum(dy[j] * dy[j + L] for j in range(nn))
        sy1 = sum(dy[j] * dy[j + L + 1] for j in range(nn))
        det = abs(sx0 * sy1 - sx1 * sy0)
        w = Fr(det, 4 * nn * ends[key[0]]) if isinstance(det, (int, Fr)) else det / (4 * nn * ends[key[0]])
        if w > 0:
            weights[key] = w
    return ends, time_obs, weights


def indep_score_from_weights(B, weights):
    """Exact bottleneck connectivity via threshold connected components in exact descending order."""
    B = set(B)
    if len(B) < 2:
        return Fr(0)
    parts = [{v} for v in B]
    for (a, p, q), wt in sorted(weights.items(), key=lambda item: item[1], reverse=True):
        S = {a, *p, *q}
        if S <= B:
            parts = [P for P in parts if P.isdisjoint(S)] + [set.union(S, *(P for P in parts if P & S))]
            if len(parts) == 1:
                return wt
    return Fr(0)


def indep_score_floyd(B, weights):
    """Second independent bottleneck connectivity algorithm: max-min Floyd-Warshall widening paths on the
    clique expansion of internal hyperedges (no component merging or cut enumeration)."""
    B = sorted(set(B))
    if len(B) < 2:
        return Fr(0)
    B_set = set(B)
    cap = {(u, v): Fr(0) for u in B for v in B}
    for (a, p, q), wt in weights.items():
        S = {a, *p, *q}
        if S <= B_set:
            for u, v in combinations(S, 2):
                if wt > cap[(u, v)]:
                    cap[(u, v)] = cap[(v, u)] = wt
    for mid in B:
        for u in B:
            um = cap[(u, mid)]
            if um == 0:
                continue
            for v in B:
                mv = cap[(mid, v)]
                via = um if um < mv else mv
                if via > cap[(u, v)]:
                    cap[(u, v)] = via
    return min(cap[(u, v)] for u, v in combinations(B, 2))


def indep_phi(B, history):
    _, _, weights = indep_edges_and_rows(history)
    return indep_score_from_weights(B, weights)


def window_streams(history):
    """Second independent extractor scanning consecutive 4-contact hub windows without next-contact pointers."""
    own = defaultdict(list)
    ends = Counter()
    for t, (a, b, _) in enumerate(history):
        ends.update([a, b])
        for c in {a, b}:
            own[c].append(t)

    def leg(a, start, stop):
        if history[start][0] != a or history[start][1] == a or history[stop][1] != a:
            return None
        path, times, active = [], [], a
        for t in range(start, stop + 1):
            x, y, _ = history[t]
            if active not in (x, y):
                continue
            if x != active or y in path or y == x:
                return None
            times.append(t)
            if y == a:
                return (tuple(path), times) if t == stop else None
            path.append(y)
            active = y
        return None

    rows = defaultdict(list)
    for a, ts in own.items():
        for i, j, k, l in zip(ts, ts[1:], ts[2:], ts[3:]):
            p = leg(a, i, j)
            if p:
                q = leg(a, k, l)
                if q and len(p[0]) == len(q[0]) and set(p[0]).isdisjoint(q[0]):
                    rows[(a, p[0], q[0])].append((p[1], q[1]))

    weights = {}
    for w, pairs in rows.items():
        if len(pairs) < 5:
            continue
        n = (len(pairs) - 3) // 2

        def lags(which):
            vals = []
            for pair in pairs:
                prod = Fr(1)
                for t in pair[which]:
                    U = history[t][2]
                    prod *= Fr(U[1][0]) * Fr(U[0][1])
                vals.append(prod)
            dif = [Fr(b - a, 2) for a, b in zip(vals, vals[1:])]
            return [sum(i * j for i, j in zip(dif[:n], tail)) / n for tail in (dif[-n - 1:-1], dif[-n:])]

        a0, b0 = lags(0)
        c0, d0 = lags(1)
        wt = abs(a0 * d0 - b0 * c0) * 4 * n / ends[w[0]]
        if wt > 0:
            weights[w] = wt
    return ends, rows, weights


def indep_active_support(B, history, occupied, theta=Fr(1, 12)):
    """Exact 7-support active-participation checker for signed-permutation post-histories."""
    ends, rows, weights = window_streams(history)
    failing = []
    never_away = True
    back_at_end = True
    for mask in range(1, 8):
        S = {a for a, bit in occupied.items() if mask & bit}
        seen = set()
        never_away &= S <= set(B)
        for t, (x, y, U) in enumerate(history):
            if S & {x, y}:
                seen.add(t)
            # Signed-permutation exchange: off-diagonal nonzero iff U[1][0] != 0
            if U[1][0] != 0 and ((x in S) != (y in S)):
                S ^= {x, y}
            never_away &= S <= set(B)
        back_at_end &= S <= set(B)
        live = {w: wt for w, wt in weights.items() if all(seen.intersection(p + q) for p, q in rows[w])}
        if indep_score_from_weights(B, live) <= theta:
            failing.append(mask)
    phi_val = indep_score_from_weights(B, weights)
    c1 = phi_val > theta
    c2 = back_at_end
    c3 = never_away
    c4 = (len(failing) == 0)
    return phi_val, sum(ends[a] for a in B), (c1, c2, c3, c4), failing


# --------------------------------------------------------------------------------------------- Test suites

class IndependentApertureTests(unittest.TestCase):
    def test_random_pure_tripartite_double_entry_and_monotonicity(self):
        for dims in ((2, 2, 2), (2, 3, 2), (3, 2, 3)):
            N = math.prod(dims)
            vec = [mpc(RNG.uniform(-1, 1), RNG.uniform(-1, 1)) for _ in range(N)]
            norm = mp.sqrt(mp.fsum(abs(z) ** 2 for z in vec))
            psi = [z / norm for z in vec]
            sA = dense_share(psi, dims, [0], [1])
            sO = dense_share(psi, dims, [0], [2])
            self.assertLess(abs(sA + sO - 1), mpf("1e-35"))
            self.assertTrue(mpf("-1e-35") <= sA <= mpf("1") + mpf("1e-35"))
            sAO = dense_share(psi, dims, [0], [1, 2])
            self.assertLess(abs(sAO - 1), mpf("1e-35"))

        # Rank-15 purification counterexample in qubit-register dimensions (4, 16, 8)
        psi15 = [mpf(0)] * (4 * 16 * 8)
        amp = 1 / mp.sqrt(15)
        for i in range(3):
            for j in range(5):
                psi15[(i * 16 + (5 * i + j)) * 8 + j] = amp
        self.assertLess(abs(dense_share(psi15, (4, 16, 8), [0], [1]) - 1), mpf("1e-35"))
        self.assertLess(abs(dense_share(psi15, (4, 16, 8), [0], [2])), mpf("1e-35"))
        ranks = tuple(sum(1 for e in mp.eighe(dense_rdm(psi15, (4, 16, 8), [p]), eigvals_only=True) if mp.re(e) > mpf("1e-30")) for p in (0, 1, 2))
        self.assertEqual(ranks, (3, 15, 5))
        self.assertFalse(any(16 % a == 0 and a >= 3 and (16 // a) >= 5 for a in range(1, 17)))

    def test_two_sides_general_formula_and_special_cases(self):
        for _ in range(12):
            p = mpf(RNG.uniform(0.08, 0.92))
            vA = mpf(RNG.uniform(0.0, 0.9))
            vO = mpf(RNG.uniform(0.0, 0.9))
            psi = [mpf(0)] * 8
            psi[0] = mp.sqrt(p)
            sA, sO = mp.sqrt(1 - vA * vA), mp.sqrt(1 - vO * vO)
            rt = mp.sqrt(1 - p)
            psi[4] = rt * vA * vO
            psi[5] = rt * vA * sO
            psi[6] = rt * sA * vO
            psi[7] = rt * sA * sO
            got = dense_share(psi, (2, 2, 2), [0], [1])
            ell = lambda x, v: (1 + mp.sqrt(1 - 4 * x * (1 - x) * (1 - v * v))) / 2
            want = mpf("0.5") + (H_bin(ell(p, vA)) - H_bin(ell(p, vO))) / (2 * H_bin(ell(p, vA * vO)))
            self.assertLess(abs(got - want), mpf("1e-35"))

    def test_bell_pair_dial_counterexample_and_66_unmarked_circuits(self):
        # Bell pair R:O with trivial A0 at q = 1/2 -> optimal CHSH is max(2, 2 sqrt(2) q) = 2 < 1 + sqrt(2)
        q = 0.5
        traceless_opt = max(2 * q * (math.cos(i * math.pi / 400) + math.sin(i * math.pi / 400)) for i in range(201))
        self.assertAlmostEqual(max(2.0, traceless_opt), 2.0, places=12)
        self.assertGreater((2 * (1 - q) + 2 * math.sqrt(2) * q) - max(2.0, traceless_opt), 0.41)

        # 66-circuit unmarked local readout matching Theorem 5.4(d) across all (V, q) in aperture.dial.grid (binary64)
        def turn(v, a, b, angle):
            c, s = math.cos(angle), math.sin(angle)
            i, j = 1 << a, 1 << b
            for x in range(256):
                if (x & i) and not (x & j):
                    y = x ^ i ^ j
                    v[x], v[y] = c * v[x] - s * v[y], s * v[x] + c * v[y]

        def mark(v, a, b, ref, angle):
            turn(v, a, ref, math.pi / 2)
            turn(v, ref, b, angle)
            turn(v, a, ref, -math.pi / 2)

        worst = 0.0
        for row in FIX["aperture"]["dial"]["grid"]["rows"]:
            V, q = float(row[0]), float(row[1])
            v = [0.0] * 256
            v[69] = 1.0  # accounts 0, 2, 6 full
            turn(v, 0, 1, math.pi / 4)
            turn(v, 2, 3, math.pi / 4)
            mark(v, 2, 3, 0, math.pi / 4)
            mark(v, 6, 7, 0, math.acos(V) / 2)
            for k in (0, 1):
                turn(v, 6 + k, 4 + k, math.asin(math.sqrt(q)))
            # Local unmark on receivers (4, 5) controlled by account 2
            mark(v, 4, 5, 2, -math.acos(V) / 2)
            self.assertLess(sum(a * a for i, a in enumerate(v) if i & 32), 1e-25)
            score = 0.0
            for x, y, arrived in itertools.product(range(2), repeat=3):
                b = [a if bool(i & 16) == arrived else 0.0 for i, a in enumerate(v)]
                turn(b, 0, 1, -x * math.pi / 4)
                turn(b, 2, 3, ((-1) ** (1 + y)) * math.atan(1.0 if arrived else V) / 2)
                score += ((-1) ** (x * y)) * sum(a * a * ((-1) ** ((i & 1) + ((i >> 2) & 1))) for i, a in enumerate(b))
            worst = max(worst, abs(score - float(row[5])))
        self.assertLess(worst, 1e-13)

    def test_ten_exchange_simulation_matches_fixtures_and_no_signaling(self):
        V = mp.sqrt(mpf("0.5"))
        sin2 = mp.sin(mp.pi / 5) ** 2
        snaps = simulate_8_accounts(V, sin2)
        dims = (2,) * 8
        s5 = dense_share(snaps[5], dims, [0, 1], [2, 3, 4, 5])
        s8 = dense_share(snaps[8], dims, [0, 1], [2, 3, 4, 5])
        s10 = dense_share(snaps[10], dims, [0, 1], [2, 3, 4, 5])
        self.assertLess(abs(s5 - 1), mpf("1e-35"))
        self.assertLess(abs(s8 - mpf(FIX["aperture"]["history"]["after_8"]["share"]["value"])), mpf("1e-13"))
        self.assertLess(abs(s10 - mpf(FIX["aperture"]["history"]["after_10"]["share"]["value"])), mpf("1e-13"))
        want10 = (1 - sin2) * (1 - H_bin((1 + V) / 2) / 2) + sin2
        self.assertLess(abs(s10 - want10), mpf("1e-35"))

        rdm_far_0 = dense_rdm(simulate_8_accounts(V, 0)[10], dims, [0, 1])
        rdm_far_36 = dense_rdm(snaps[10], dims, [0, 1])
        rdm_far_90 = dense_rdm(simulate_8_accounts(V, 1)[10], dims, [0, 1])
        self.assertLess(trace_distance_half(rdm_far_0, rdm_far_36), mpf("1e-35"))
        self.assertLess(trace_distance_half(rdm_far_0, rdm_far_90), mpf("1e-35"))

        snaps_after = simulate_8_accounts(V, sin2, extra_after=(8, 0, 1, mpf(0), mpf(1)))
        td_after = trace_distance_half(dense_rdm(snaps[10], dims, [2, 3, 4, 5]), dense_rdm(snaps_after[10], dims, [2, 3, 4, 5]))
        self.assertLess(td_after, mpf("1e-35"))

        snaps_before = simulate_8_accounts(V, sin2, extra_after=(5, 0, 1, mpf(0), mpf(1)))
        td_before = trace_distance_half(dense_rdm(snaps[10], dims, [2, 3, 4, 5]), dense_rdm(snaps_before[10], dims, [2, 3, 4, 5]))
        self.assertLess(abs(td_before - sin2 * mp.sqrt(1 - V * V)), mpf("1e-35"))
        self.assertLess(abs(td_before - mpf(FIX["aperture"]["silence"]["contrast"]["earlier_act_signal"]["value"])), mpf("1e-13"))


class IndependentBindingAndContinuityTests(unittest.TestCase):
    X = ((Fr(0), Fr(1)), (Fr(1), Fr(0)))
    F = ((Fr(0), Fr(1)), (Fr(-1), Fr(0)))
    F_REV = ((Fr(0), Fr(-1)), (Fr(1), Fr(0)))
    Z = ((Fr(1), Fr(0)), (Fr(0), Fr(-1)))
    OPS = {"X": X, "F": F, "F_rev": F_REV, "Z": Z}

    def decode(self, raw):
        return [(a, b, self.OPS[ch]) for a, b, ch in raw]

    def ping(self, a, b, minus):
        return [(a, b, self.X), (b, a, self.F if minus else self.X)]

    def star(self, a, leaves, m):
        return [e for j in range(m) for i, b in enumerate(leaves) for e in self.ping(a, b, (j // 2 if i == 1 else j) % 2)]

    def test_two_account_anchor_regression_and_1530_subset_cross_check(self):
        # Two-account anchor-selection regression: 8 rounds of P(0,1;fast) + P(2,0;slow) MUST score 0 on {0, 1}
        h_two = [e for j in range(8) for e in (self.ping(0, 1, j % 2) + self.ping(2, 0, (j // 2) % 2))]
        self.assertEqual(indep_phi({0, 1}, h_two), Fr(0))
        self.assertEqual(indep_score_from_weights({0, 1}, window_streams(h_two)[2]), Fr(0))
        for B in combinations(range(3), 2):
            self.assertEqual(indep_phi(B, h_two), Fr(0))

        # Exhaustive comparison across all 255 nonempty subsets of all 6 matched histories (1,530 subsets)
        lists = FIX["histories"]["lists"]
        for name in ("reference", "split", "lockstep", "one_way", "feed_forward", "outside_drive"):
            h = self.decode(lists[name])
            _, _, w_indep = indep_edges_and_rows(h)
            _, _, w_win = window_streams(h)
            self.assertEqual(w_indep, w_win, name)
            for mask in range(1, 256):
                B = {i for i in range(8) if (mask >> i) & 1}
                s1 = indep_score_from_weights(B, w_indep)
                s2 = indep_score_from_weights(B, w_win)
                s3 = indep_score_floyd(B, w_win)
                self.assertEqual(s1, s2, f"{name} {sorted(B)}")
                self.assertEqual(s1, s3, f"{name} floyd {sorted(B)}")
                if len(B) < 3:
                    self.assertEqual(s1, Fr(0), f"2-account set scored nonzero: {name} {sorted(B)}")
        # Specifically confirm the previously failing reference subsets are 0
        h_ref = self.decode(lists["reference"])
        for B in ({3, 5}, {0, 2, 3, 5}, {0, 1, 2, 3, 5}):
            self.assertEqual(indep_phi(B, h_ref), Fr(0))

    def test_exact_rational_gap_regressions(self):
        # Arbitrary-precision rational gap regressions: N = 10^30 (gap ~1.25e-61) and N = 10^22 (gap ~1.25e-45)
        for N, round_idx, want_gap_zero, want_persp in (
            (10 ** 30, 0, True, [(0, 1, 2, 3, 4)]),
            (10 ** 22, 1, False, [(0, 1, 2), (0, 1, 2, 3, 4)]),
        ):
            g = self.star(0, [1, 2], 8) + self.star(3, [2, 4], 8)
            d, s = Fr(2 * N, N * N + 1), Fr(N * N - 1, N * N + 1)
            g[32 + 4 * round_idx] = (3, 2, ((d, s), (s, -d)))
            _, _, w1 = indep_edges_and_rows(g)
            _, _, w2 = window_streams(g)
            self.assertEqual(w1, w2)
            full_score = indep_score_from_weights(range(5), w1)
            if want_gap_zero:
                self.assertEqual(full_score, Fr(1, 8))
            else:
                self.assertEqual(full_score, Fr(1, 8) - d * d / 32)
                self.assertLess(full_score, Fr(1, 8))
            passing = []
            for r in range(2, 6):
                for B in combinations(range(5), r):
                    sc = indep_score_from_weights(B, w1)
                    if sc > Fr(1, 12):
                        passing.append((frozenset(B), sc))
            persp = sorted(tuple(sorted(B)) for B, sc in passing if all(sc2 < sc for C, sc2 in passing if B < C))
            self.assertEqual(persp, want_persp)

    def test_closed_forms_and_u2_frame_invariance(self):
        for k in (3, 257, 2049):
            blk = FIX["binding"][f"k{k}"]
            self.assertEqual(Fr(blk["reference"]["exact"]), Fr(k, 6 * (k + 1)))
            self.assertEqual(Fr(blk["embedded"]["exact"]), Fr(k, 8 * (k + 1)))
            self.assertEqual(Fr(blk["three_accounts"]["exact"]), Fr(k, 4 * (k + 1)))
            for decoy in ("split_whole", "lockstep", "one_way", "feed_forward", "outside_drive"):
                self.assertEqual(Fr(blk[decoy]["exact"]), Fr(0))
        # Direct independent computation at k = 257 (1032 rounds)
        m = 1032
        h = []
        for j in range(m):
            f_op = self.F if j % 2 else self.X
            s_op = self.F if (j // 2) % 2 else self.X
            h += [
                (0, 1, self.X), (1, 0, f_op), (0, 2, self.X), (2, 0, s_op),
                (3, 4, self.X), (4, 3, f_op), (3, 5, self.X), (5, 3, s_op),
                (0, 3, self.X), (3, 0, f_op), (6, 7, self.X), (6, 7, self.X),
            ]
        self.assertEqual(indep_phi(range(6), h), Fr(257, 1548))

        # Post-extraction U(2) frame conjugation invariance on reference(16)
        h16 = self.decode(FIX["histories"]["lists"]["reference"])
        ends, rows, w_base = window_streams(h16)
        G = []
        for _ in range(8):
            th = RNG.uniform(0, 2 * math.pi)
            ph1, ph2, ph3 = (RNG.uniform(0, 2 * math.pi) for _ in range(3))
            c, s = math.cos(th), math.sin(th)
            u00 = complex(math.cos(ph1), math.sin(ph1)) * c
            u01 = complex(math.cos(ph2), math.sin(ph2)) * s
            u10 = -complex(math.cos(ph3 - ph2), math.sin(ph3 - ph2)) * s
            u11 = complex(math.cos(ph3 - ph1), math.sin(ph3 - ph1)) * c
            G.append(((u00, u01), (u10, u11)))

        def mm(A, B):
            return tuple(tuple(A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in (0, 1)) for i in (0, 1))

        def adj(A):
            return ((A[0][0].conjugate(), A[1][0].conjugate()), (A[0][1].conjugate(), A[1][1].conjugate()))

        T_conj = [mm(G[b], mm(((complex(U[1][0]), 0j), (0j, complex(U[0][1]))), adj(G[a]))) for a, b, U in h16]
        for key, pairs in rows.items():
            if len(pairs) < 5:
                continue
            vals = []
            for p_times, q_times in pairs:
                res = []
                for leg_t in (p_times, q_times):
                    H = ((1 + 0j, 0j), (0j, 1 + 0j))
                    for t in leg_t:
                        H = mm(T_conj[t], H)
                    tr = H[0][0] + H[1][1]
                    frob2 = sum(abs(x) ** 2 for row in H for x in row)
                    res.append((abs(tr) ** 2 - frob2) / 2)
                vals.append(tuple(res))
            nn = (len(vals) - 3) // 2
            dx = [(vals[j + 1][0] - vals[j][0]) / 2 for j in range(len(vals) - 1)]
            dy = [(vals[j + 1][1] - vals[j][1]) / 2 for j in range(len(vals) - 1)]
            c0x = sum(dx[j] * dx[j + len(vals) - 2 - nn] for j in range(nn)) / nn
            c1x = sum(dx[j] * dx[j + len(vals) - 1 - nn] for j in range(nn)) / nn
            c0y = sum(dy[j] * dy[j + len(vals) - 2 - nn] for j in range(nn)) / nn
            c1y = sum(dy[j] * dy[j + len(vals) - 1 - nn] for j in range(nn)) / nn
            w_c = abs(c0x * c1y - c1x * c0y) * 4 * nn / ends[key[0]]
            self.assertAlmostEqual(w_c, float(w_base.get(key, Fr(0))), places=12)

    def test_orientation_flip_and_laminarity_independently(self):
        h = self.decode(FIX["histories"]["lists"]["three_accounts"])
        g = self.decode(FIX["histories"]["lists"]["three_accounts_upward"])
        self.assertEqual(indep_phi((0, 1, 2), h), Fr(1, 8))
        self.assertEqual(indep_phi((0, 1, 2), g), Fr(0))
        # Exact single-particle unitary evolution agrees on every basis vector using the 3-field fixture legend
        for start in range(3):
            p1, p2 = {start: Fr(1)}, {start: Fr(1)}
            for (a1, b1, U1), (a2, b2, U2) in zip(h, g):
                for p, a, b, U in ((p1, a1, b1, U1), (p2, a2, b2, U2)):
                    x, y = p.get(a, Fr(0)), p.get(b, Fr(0))
                    p[a], p[b] = U[0][0] * x + U[0][1] * y, U[1][0] * x + U[1][1] * y
                self.assertEqual(p1, p2)

        h_rand = []
        for _ in range(400):
            a = RNG.randint(0, 4)
            b = (a + RNG.randint(1, 4)) % 5
            op = self.F if RNG.randint(0, 1) else self.X
            h_rand += [(a, b, self.X), (b, a, op)]
        subsets = [frozenset(i for i in range(5) if mask & (1 << i)) for mask in range(1, 32) if bin(mask).count("1") >= 2]
        scores = {S: indep_phi(S, h_rand) for S in subsets}
        for A in subsets:
            for B in subsets:
                if A & B:
                    self.assertLessEqual(min(scores[A], scores[B]), scores[A | B])

    def test_continuity_all_9_cases_and_3_degeneracies_independently(self):
        expected_9 = {
            "witness": (Fr(3, 16), 128, (True, True, True, True)),
            "dead_wire": (Fr(3, 16), 128, (True, False, False, False)),
            "parked_outside": (Fr(2, 11), 134, (True, True, False, False)),
            "parked_inside": (Fr(12, 97), 390, (True, True, True, False)),
            "fetched_back_first": (Fr(2, 11), 134, (True, True, False, True)),
            "sent_off_at_the_end": (Fr(12, 65), 129, (True, False, False, True)),
            "swap_empty": (Fr(0), 0, (False, True, True, False)),
            "dead_wire_empty": (Fr(0), 0, (False, False, False, False)),
            "double_park": (Fr(0), 6, (False, True, False, False)),
        }
        seen_tuples = set()
        for name, (want_phi, want_ends, want_c) in expected_9.items():
            spec = FIX["histories"]["lists"][name]
            B = set(spec["accounts_beyond"])
            hand = self.decode(spec["handover"])
            after = self.decode(spec["after"])
            # Track occupied accounts after handover for each of the 3 local inputs {0:1, 1:2, 2:4}
            occ = {}
            for src, bit in ((0, 1), (1, 2), (2, 4)):
                pos = src
                for a, b, U in hand:
                    if U[1][0] != 0 and pos in (a, b):
                        pos = b if pos == a else a
                occ[pos] = occ.get(pos, 0) | bit
            phi_v, ends_v, c_tuple, _ = indep_active_support(B, after, occ)
            self.assertEqual((phi_v, ends_v, c_tuple), (want_phi, want_ends, want_c), name)
            seen_tuples.add(c_tuple)
            # Confirm fixtures.json agrees with independent C4 verdict
            tbl = FIX["continuity"]["table"] if name in FIX["continuity"]["table"] else FIX["continuity"]["c1_false_controls"]
            self.assertEqual(tbl[name]["takes_part"]["text"], "yes" if c_tuple[3] else "no", name)
        # All 9 truth assignments consistent with (C4 => C1) and (C3 => C2) are realized
        self.assertEqual(len(seen_tuples), 9)

        # Shifted non-affine voices beta_j, beta_{j+1} give phi = 0; uniform 6-spoke (alpha, beta) star stays < 1/12
        h_shift16 = [e for j in range(16) for e in (self.ping(0, 1, (j // 2) % 2) + self.ping(0, 2, ((j + 1) // 2) % 2))]
        self.assertEqual(indep_phi((0, 1, 2), h_shift16), Fr(0))
        h_star6 = [
            e
            for j in range(16)
            for idx, b in enumerate((1, 2, 3, 4, 5, 6))
            for e in self.ping(0, b, (j // 2) % 2 if idx % 2 else j % 2)
        ]
        self.assertEqual(indep_phi(range(7), h_star6), Fr(3, 48))
        self.assertLess(indep_phi(range(7), h_star6), Fr(1, 12))

        # Scope-boundary counterexamples verified independently:
        # 1) Alternating-order lockstep (one common round sign): 3-account 1/8 at m = 8, 16, 64, 1024;
        #    shift-free 3-order E0/E/O matched 8-account 43/393 (m = 1048) and 341/3075 (m = 8200);
        #    literal 2-order E/O negative controls 85/1548 (m = 1032) and 341/6150 (m = 8200), both <= 1/12
        sig8 = (1, -1, 1, -1, -1, 1, -1, 1)
        for m in (8, 16, 64, 1024):
            h_alt3 = [
                e
                for j in range(m)
                for a, b in (((0, 1), (0, 2)) if (j // 2) % 2 == 0 else ((0, 2), (0, 1)))
                for e in self.ping(a, b, 1 if sig8[j % 8] == -1 else 0)
            ]
            self.assertEqual(indep_phi((0, 1, 2), h_alt3), Fr(1, 8))

        def alt8_clean(m, use_e0=True):
            E0 = ((0, 3), (0, 2), (3, 5), (0, 1), (3, 4))
            E = ((0, 2), (3, 5), (0, 3), (0, 1), (3, 4))
            O = ((0, 2), (0, 1), (3, 5), (3, 4), (0, 3))
            out = []
            for j in range(m):
                if j % 2 == 0:
                    i = j // 2
                    minus = i % 2
                    order = E0 if (use_e0 and j == 0) else E
                else:
                    i = (j - 1) // 2
                    minus = 1 if (1, 1, -1)[i % 3] == -1 else 0
                    order = O
                for a, b in order:
                    out += self.ping(a, b, minus)
                out += [(6, 7, self.X), (6, 7, self.X)]
            return out

        h_alt8_1048 = alt8_clean(1048, use_e0=True)
        ends_1048, _, w_alt8_1048 = window_streams(h_alt8_1048)
        self.assertEqual([ends_1048[a] for a in range(8)], [6 * 1048, 2 * 1048, 2 * 1048, 6 * 1048, 2 * 1048, 2 * 1048, 2 * 1048, 2 * 1048])
        self.assertEqual(indep_score_from_weights(range(6), w_alt8_1048), Fr(43, 393))
        self.assertEqual(indep_phi(range(6), alt8_clean(8200, use_e0=True)), Fr(341, 3075))
        # Literal 2-order periodic controls fail threshold
        self.assertEqual(indep_phi(range(6), alt8_clean(1032, use_e0=False)), Fr(85, 1548))
        self.assertEqual(indep_phi(range(6), alt8_clean(8200, use_e0=False)), Fr(341, 6150))

        # 2) Fixed-order 8-round common-sign triple passes phi = 3/16 and all C1..C4
        h_fix8 = [e for s in (0, 1, 0, 1, 0, 0, 1, 0) for e in (self.ping(3, 4, s) + self.ping(3, 5, s))]
        self.assertEqual(indep_active_support({3, 4, 5}, h_fix8, {3: 1, 4: 2, 5: 4})[:3], (Fr(3, 16), 64, (True, True, True, True)))

        # 3) Single do-nothing event fragility on h_ref(8200)
        h_ref8200 = []
        for j in range(8200):
            f_op = self.F if j % 2 else self.X
            s_op = self.F if (j // 2) % 2 else self.X
            h_ref8200 += [
                (0, 1, self.X), (1, 0, f_op), (0, 2, self.X), (2, 0, s_op),
                (3, 4, self.X), (4, 3, f_op), (3, 5, self.X), (5, 3, s_op),
                (0, 3, self.X), (3, 0, f_op), (6, 7, self.X), (6, 7, self.X),
            ]
        idx = 12 * 2050 + 1
        h_frag = h_ref8200[:idx] + [(1, 1, self.X)] + h_ref8200[idx:]
        _, _, w_frag = window_streams(h_frag)
        self.assertEqual(indep_score_from_weights(range(6), w_frag), Fr(1, 24600))
        passing_f = [
            (frozenset(B), indep_score_from_weights(B, w_frag))
            for r in range(2, 9)
            for B in combinations(range(8), r)
            if indep_score_from_weights(B, w_frag) > Fr(1, 12)
        ]
        persp_f = sorted(tuple(sorted(B)) for B, sc in passing_f if all(sc2 < sc for C, sc2 in passing_f if B < C))
        self.assertEqual(persp_f, [(0, 2, 3, 4, 5)])

        # 4) Aperiodic non-washing sequences: square-defect (17025/88408) and irrational-rotation (474601/2763530 at 4074, dip 4356/8419355 at 4105)
        h_sq1032 = [
            e
            for j in range(1032)
            for b, base in ((1, (-1) ** j), (2, (-1) ** (j // 2)))
            for e in self.ping(0, b, 1 if ((-1 if (j > 0 and math.isqrt(j) ** 2 == j) else 1) * base) == -1 else 0)
        ]
        self.assertEqual(indep_phi((0, 1, 2), h_sq1032), Fr(17025, 88408))
        phi_g, rt3 = (1 + math.sqrt(5)) / 2, math.sqrt(3)
        h_irr4074 = [
            e
            for j in range(4074)
            for b, flag in ((1, (j * phi_g) % 1.0 >= 0.5), (2, (j * rt3) % 1.0 >= 0.5))
            for e in self.ping(0, b, 1 if flag else 0)
        ]
        self.assertEqual(indep_phi((0, 1, 2), h_irr4074), Fr(474601, 2763530))
        h_irr4105 = [
            e
            for j in range(4105)
            for b, flag in ((1, (j * phi_g) % 1.0 >= 0.5), (2, (j * rt3) % 1.0 >= 0.5))
            for e in self.ping(0, b, 1 if flag else 0)
        ]
        self.assertEqual(indep_phi((0, 1, 2), h_irr4105), Fr(4356, 8419355))

        # 5) Non-(alpha, beta) 6/7-spoke stars (4/45, 16/189) and true 6-neighbor non-uniform concatenation (3/32)
        p3 = lambda j: 1 if (1, 1, -1)[j % 3] == -1 else 0
        h6_p3 = [e for j in range(15) for s in range(6) for e in self.ping(0, s + 1, j % 2 if s % 2 == 0 else p3(j))]
        h7_p3 = [e for j in range(27) for s in range(7) for e in self.ping(0, s + 1, j % 2 if s % 2 == 0 else p3(j))]
        self.assertEqual(indep_phi(range(7), h6_p3), Fr(4, 45))
        self.assertEqual(indep_phi(range(8), h7_p3), Fr(16, 189))
        h_deg6 = self.star(0, [1, 2], 16) + self.star(3, [0, 4], 8) + self.star(5, [0, 6], 8) + self.star(7, [0, 8], 8) + self.star(9, [0, 10], 8)
        self.assertEqual(sorted({b if a == 0 else a for a, b, _ in h_deg6 if 0 in (a, b) and a != b}), [1, 2, 3, 5, 7, 9])
        self.assertEqual(indep_phi(range(11), h_deg6), Fr(3, 32))

        # Three degeneracy checks: weak support, inactive side, and self-loop flip (including exact per-key streams)
        B7 = set(range(3, 10))
        I = self.star(3, [4, 5, 9], 16) + [(3, 6, self.X), (4, 7, self.X), (5, 8, self.X)] + self.star(6, [7, 8, 9], 16)
        weak_occ = {3: 1, 4: 2, 5: 4, 6: 1, 7: 2, 8: 4, 9: 2}
        self.assertEqual(indep_active_support(B7, I, weak_occ)[:3], (Fr(12, 97), 390, (True, True, True, True)))

        cycles = [
            e
            for j in range(8)
            for e in [
                (3, 4, self.X), (4, 5, self.X), (5, 6, self.X), (6, 3, self.F if j % 2 else self.X),
                (3, 7, self.X), (7, 8, self.X), (8, 9, self.X), (9, 3, self.F if (j // 2) % 2 else self.X),
            ]
        ]
        self.assertEqual(indep_active_support(B7, cycles, {4: 1, 5: 2, 6: 4})[:3], (Fr(1, 8), 128, (True, True, True, True)))

        sl_h = self.ping(3, 6, 0) + [(5, 6, self.X)] + self.ping(3, 4, 0) + self.ping(3, 5, 0) + [(6, 5, self.X), (3, 3, self.X)]
        for j in range(28):
            sl_h += self.ping(3, 4, j % 2) + self.ping(3, 5, 1 if (j + int(j >= 14)) % 3 == 2 else 0) + self.ping(3, 6, 1 if j % 3 == 2 else 0)
        sl_after = sl_h[:4] + [(4, 4, self.X)] + sl_h[4:]
        self.assertEqual(indep_active_support(set(range(3, 7)), sl_h, {4: 1, 5: 2, 6: 4})[:3], (Fr(1, 11), 354, (True, True, True, False)))
        self.assertEqual(indep_active_support(set(range(3, 7)), sl_after, {4: 1, 5: 2, 6: 4})[:3], (Fr(1, 11), 356, (True, True, True, True)))

        # Verify exact per-key stream lengths, weights, and idle (1, 1) counts for input on leaf 5 (mask = 2)
        def leaf5_key_table(hist):
            _, rows_sl, w_sl = window_streams(hist)
            pos = {5}
            touched = set()
            for t, (x, y, U) in enumerate(hist):
                if pos & {x, y}:
                    touched.add(t)
                if U[1][0] != 0 and ((x in pos) != (y in pos)):
                    pos ^= {x, y}
            out = {}
            for k in ((3, (6,), (4,)), (3, (4,), (5,)), (3, (5,), (6,))):
                idle = sum(1 for p, q in rows_sl[k] if touched.isdisjoint(p) and touched.isdisjoint(q))
                out[k] = (len(rows_sl[k]), w_sl[k], idle)
            return out

        self.assertEqual(leaf5_key_table(sl_h), {
            (3, (6,), (4,)): (28, Fr(1, 11), 28),
            (3, (4,), (5,)): (29, Fr(12, 143), 1),
            (3, (5,), (6,)): (28, Fr(1, 11), 0),
        })
        self.assertEqual(leaf5_key_table(sl_after), {
            (3, (6,), (4,)): (27, Fr(2, 11), 27),
            (3, (4,), (5,)): (28, Fr(1, 11), 0),
            (3, (5,), (6,)): (28, Fr(1, 11), 0),
        })


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} independent tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
