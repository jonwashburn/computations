"""
Exact reference model for:
"Thermodynamics and the Arrow of Time Alongside Zero-Erasure Causal Histories"
by Jonathan Washburn (2026).

Implements:
1. Clockless directed causal histories, Mazurkiewicz trace equivalence,
   local proper histories, realizability, and record-generated adjacency.
2. Double-entry conservation, net-flux blindness, balance-only ledger
   countermodel, subsystem incident event-ends, activity- and flux-preserving
   account coarse-graining (functor on schedules), and trace non-compatibility.
3. Strictly unitary microscopic composition on distinct accounts, exact
   reverse-inverse recovery, norm preservation, fine-grained entropy constancy,
   and bijective swap-reset projection with zero global bit erasure.
4. Exact discrete combinatorial statistical mechanics for binary occupation-cell
   reservoirs (Model I, hypergeometric shell) and unbounded Einstein-solid
   oscillator reservoirs (Model II, negative-hypergeometric shell) with
   independent big-integer count-quotient checks, pointwise Gaussian bounds,
   and Model II fixed-size non-concentration verification.
5. Exact (N+1)-state macrostate Markov chain for the lazy, time-changed
   Bernoulli-Laplace distinct-pair swap walk (exact first moment, second moment,
   Chebyshev concentration, and exact macrostate d_TV), Landau permutation order
   g(100), deterministic swap trajectories, and exhaustive equilibrium checks.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
import math
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Set, Tuple

import numpy as np


# ===========================================================================
# Part 1: Clockless Directed Causal Histories
# ===========================================================================

@dataclass(frozen=True)
class ExchangeEvent:
    """A directed two-sided exchange event between accounts src and dst.

    For microscopic encounters src != dst; coarse-graining may produce
    internal self-loops with src == dst.
    """

    src: int
    dst: int
    label: str = ""
    op_key: str = "I"

    def accounts(self) -> Set[int]:
        return {self.src, self.dst}

    def acct(self, side: str) -> int:
        if side == "out":
            return self.src
        if side == "in":
            return self.dst
        raise ValueError(f"Unknown side: {side!r}")


def _unitary_from_key(op_key: str) -> np.ndarray:
    """Return a canonical 2x2 unitary matrix identified by op_key."""
    if op_key == "I":
        return np.eye(2, dtype=np.complex128)
    if op_key == "X":
        return np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    if op_key == "H":
        s = 1.0 / math.sqrt(2.0)
        return np.array([[s, s], [s, -s]], dtype=np.complex128)
    if op_key == "S":
        return np.array([[1.0, 0.0], [0.0, 1.0j]], dtype=np.complex128)
    if op_key == "R30":
        th = math.pi / 6.0
        c, s = math.cos(th), math.sin(th)
        return np.array([[c, -s], [s, c]], dtype=np.complex128)
    if op_key == "Ugen":
        th = 0.7
        phi = 0.4
        c, s = math.cos(th), math.sin(th)
        return np.array(
            [
                [c * np.exp(1.0j * phi), -s * np.exp(-1.0j * phi)],
                [s * np.exp(1.0j * phi), c * np.exp(-1.0j * phi)],
            ],
            dtype=np.complex128,
        )
    raise ValueError(f"Unknown unitary op_key: {op_key!r}")


def disjoint_ends(e1: ExchangeEvent, e2: ExchangeEvent) -> bool:
    """Return True iff e1 and e2 share no account at either end."""
    return len(e1.accounts().intersection(e2.accounts())) == 0


def local_proper_history(account: int, history: Sequence[ExchangeEvent]) -> List[ExchangeEvent]:
    """Ordered subsequence of events touching account."""
    return [e for e in history if e.src == account or e.dst == account]


def are_trace_equivalent(
    h1: Sequence[ExchangeEvent],
    h2: Sequence[ExchangeEvent],
) -> bool:
    """Exact Mazurkiewicz trace equivalence check via local-order projection and bubble swaps."""
    if len(h1) != len(h2):
        return False
    accounts: Set[int] = set()
    for e in h1:
        accounts.add(e.src)
        accounts.add(e.dst)
    for e in h2:
        accounts.add(e.src)
        accounts.add(e.dst)

    for a in accounts:
        if local_proper_history(a, h1) != local_proper_history(a, h2):
            return False

    working = list(h2)
    for idx, target in enumerate(h1):
        pos = None
        for j in range(idx, len(working)):
            if working[j] == target:
                pos = j
                break
        if pos is None:
            return False
        while pos > idx:
            if not disjoint_ends(working[pos - 1], working[pos]):
                return False
            working[pos - 1], working[pos] = working[pos], working[pos - 1]
            pos -= 1
    assert working == list(h1)
    return True


def is_local_order_realizable(local_orders: Dict[int, Sequence[str]]) -> bool:
    """Return True iff the directed precedence graph of consistent local event lists is acyclic."""
    nodes: Set[str] = set()
    adj: Dict[str, Set[str]] = {}
    indeg: Dict[str, int] = {}
    for seq in local_orders.values():
        for lbl in seq:
            nodes.add(lbl)
            adj.setdefault(lbl, set())
            indeg.setdefault(lbl, 0)
        for u, v in zip(seq, seq[1:]):
            if v not in adj[u]:
                adj[u].add(v)
                indeg[v] = indeg.get(v, 0) + 1
    q = deque([u for u in nodes if indeg.get(u, 0) == 0])
    visited = 0
    while q:
        u = q.popleft()
        visited += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return visited == len(nodes)


def record_adjacent(history: Sequence[ExchangeEvent], a: int, b: int) -> bool:
    """True iff some retained exchange in history links accounts a and b."""
    return any((e.src == a and e.dst == b) or (e.src == b and e.dst == a) for e in history)


def are_causally_linked(history: Sequence[ExchangeEvent], a: int, b: int) -> bool:
    """True iff a and b lie in the same connected component of the record graph."""
    if a == b:
        return True
    adj: Dict[int, Set[int]] = {}
    for e in history:
        adj.setdefault(e.src, set()).add(e.dst)
        adj.setdefault(e.dst, set()).add(e.src)
    seen: Set[int] = {a}
    q = deque([a])
    while q:
        curr = q.popleft()
        for nxt in adj.get(curr, ()):
            if nxt == b:
                return True
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return False


# ===========================================================================
# Part 2: Double-Entry Conservation, Event-Ends, and Coarse-Graining Functor
# ===========================================================================

def incoming_count(account: int, history: Sequence[ExchangeEvent]) -> int:
    return sum(1 for e in history if e.dst == account)


def outgoing_count(account: int, history: Sequence[ExchangeEvent]) -> int:
    return sum(1 for e in history if e.src == account)


def net_balance(account: int, history: Sequence[ExchangeEvent]) -> int:
    """Signed net balance at a single account: incoming minus outgoing."""
    return incoming_count(account, history) - outgoing_count(account, history)


def subsystem_net_flux(subsystem: Iterable[int], history: Sequence[ExchangeEvent]) -> int:
    """Signed net boundary flux of subsystem B: sum of net_balance over a in B."""
    bset = set(subsystem)
    return sum(net_balance(a, history) for a in bset)


def incident_event_ends(
    subsystem: Iterable[int],
    history: Sequence[ExchangeEvent],
) -> Set[Tuple[int, str]]:
    """Set of (event_index, side) pairs whose incident account lies in subsystem B."""
    bset = set(subsystem)
    ends: Set[Tuple[int, str]] = set()
    for idx, e in enumerate(history):
        if e.src in bset:
            ends.add((idx, "out"))
        if e.dst in bset:
            ends.add((idx, "in"))
    return ends


def activity_count(subsystem: Iterable[int], history: Sequence[ExchangeEvent]) -> int:
    """Unsigned event-end activity count O_B(h) = |E_B(h)|."""
    return len(incident_event_ends(subsystem, history))


def flux_from_ends(subsystem: Iterable[int], history: Sequence[ExchangeEvent]) -> int:
    """Signed flux computed directly from incident event-ends (-1 for out, +1 for in)."""
    return sum(1 if side == "in" else -1 for _, side in incident_event_ends(subsystem, history))


def internal_count_from_ends(ends: Set[Tuple[int, str]]) -> int:
    """Compute internal event count I_B directly from the event-end set E_B(h)."""
    indices_out = {idx for idx, side in ends if side == "out"}
    indices_in = {idx for idx, side in ends if side == "in"}
    return len(indices_out.intersection(indices_in))


def internal_and_crossing_counts(
    subsystem: Iterable[int],
    history: Sequence[ExchangeEvent],
) -> Tuple[int, int]:
    """Return (I_B, X_B) directly and cross-check against incident_event_ends."""
    ends = incident_event_ends(subsystem, history)
    internal = internal_count_from_ends(ends)
    crossing = len(ends) - 2 * internal
    bset = set(subsystem)
    ib_direct = sum(1 for e in history if (e.src in bset and e.dst in bset))
    xb_direct = sum(1 for e in history if (e.src in bset) != (e.dst in bset))
    assert internal == ib_direct and crossing == xb_direct
    return internal, crossing


def map_history(
    coarse_map: Callable[[int], int],
    history: Sequence[ExchangeEvent],
) -> List[ExchangeEvent]:
    """Push forward a schedule along an account coarse-graining map g: A -> A'."""
    return [
        ExchangeEvent(
            src=coarse_map(e.src),
            dst=coarse_map(e.dst),
            label=e.label,
            op_key=e.op_key,
        )
        for e in history
    ]


@dataclass(frozen=True)
class BalanceOnlyLedger:
    """Append-only scalar balance ledger illustrating balance-only dynamical blindness."""

    balance: int
    transactions: Tuple[int, ...]

    def __post_init__(self) -> None:
        if self.balance != sum(self.transactions):
            raise ValueError("Inconsistent BalanceOnlyLedger balance")

    def post(self, amount: int) -> "BalanceOnlyLedger":
        return BalanceOnlyLedger(
            balance=self.balance + amount,
            transactions=(amount,) + self.transactions,
        )

    def balance_future(self, step: Callable[[int], int]) -> int:
        return step(self.balance)


# ===========================================================================
# Part 3: Unitary Microscopic Evolution and Zero Bit Erasure
# ===========================================================================

def lifted_unitary(n_accounts: int, event: ExchangeEvent) -> np.ndarray:
    """Lift a 2x2 unitary exchange event (src != dst) to U(n_accounts)."""
    if event.src == event.dst:
        raise ValueError("Microscopic pair lifting requires distinct accounts src != dst")
    if not (0 <= event.src < n_accounts and 0 <= event.dst < n_accounts):
        raise ValueError("Account index out of range")
    u2 = _unitary_from_key(event.op_key)
    full = np.eye(n_accounts, dtype=np.complex128)
    i, j = event.src, event.dst
    full[i, i] = u2[0, 0]
    full[i, j] = u2[0, 1]
    full[j, i] = u2[1, 0]
    full[j, j] = u2[1, 1]
    return full


def compose_global_unitary(n_accounts: int, history: Sequence[ExchangeEvent]) -> np.ndarray:
    """Compose lifted exchanges left-to-right: U(h) = U_{e_L} ... U_{e_2} U_{e_1}."""
    acc = np.eye(n_accounts, dtype=np.complex128)
    for e in history:
        acc = lifted_unitary(n_accounts, e) @ acc
    return acc


def reverse_inverse_global_unitary(
    n_accounts: int,
    history: Sequence[ExchangeEvent],
) -> np.ndarray:
    """Reverse-inverse global operator: U_rev(h) = U_{e_1}^dagger ... U_{e_L}^dagger."""
    acc = np.eye(n_accounts, dtype=np.complex128)
    for e in reversed(history):
        acc = lifted_unitary(n_accounts, e).conj().T @ acc
    return acc


def verify_ledger_and_operator_reversal(
    n_accounts: int,
    history: Sequence[ExchangeEvent],
) -> Dict[str, object]:
    """Verify e^rev = (dst, src, P U^dagger P, label) inverts BOTH U(h) and directed ledger balances."""
    p_swap = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    u_fwd = compose_global_unitary(n_accounts, history)
    u_rev_conj = np.eye(n_accounts, dtype=np.complex128)
    h_rev_events: List[ExchangeEvent] = []
    for e in reversed(history):
        if e.src == e.dst:
            raise ValueError("Expected distinct-account events for lifted unitary reversal")
        # Construct P U_e^dagger P and lift on swapped ordered basis (dst, src)
        u2_rev = p_swap @ _unitary_from_key(e.op_key).conj().T @ p_swap
        full = np.eye(n_accounts, dtype=np.complex128)
        i, j = e.dst, e.src
        full[i, i] = u2_rev[0, 0]
        full[i, j] = u2_rev[0, 1]
        full[j, i] = u2_rev[1, 0]
        full[j, j] = u2_rev[1, 1]
        assert float(np.linalg.norm(full - lifted_unitary(n_accounts, e).conj().T)) < 1e-14
        u_rev_conj = full @ u_rev_conj
        h_rev_events.append(ExchangeEvent(e.dst, e.src, f"{e.label}_rev", e.op_key))

    combined = list(history) + h_rev_events
    op_err = float(np.linalg.norm(u_rev_conj @ u_fwd - np.eye(n_accounts)))
    all_bal_zero = all(net_balance(a, combined) == 0 for a in range(n_accounts))
    sub_b = {0, 1}
    flux_zero = (flux_from_ends(sub_b, combined) == 0)
    act_doubled = (activity_count(sub_b, combined) == 2 * activity_count(sub_b, history))
    assert op_err < 1e-14 and all_bal_zero and flux_zero and act_doubled
    return {
        "reversed_operator_err": op_err,
        "combined_all_balances_zero": all_bal_zero,
        "combined_sub_flux_zero": flux_zero,
        "combined_sub_activity_doubled": act_doubled,
    }


def compose_pair_unitary(op_keys: Sequence[str]) -> np.ndarray:
    """Compose 2x2 unitaries left-to-right on a single pair: U_L ... U_1."""
    acc = np.eye(2, dtype=np.complex128)
    for key in op_keys:
        acc = _unitary_from_key(key) @ acc
    return acc


def reverse_inverse_pair_unitary(op_keys: Sequence[str]) -> np.ndarray:
    """Exact reverse-inverse 2x2 operator: U_1^dagger ... U_L^dagger."""
    acc = np.eye(2, dtype=np.complex128)
    for key in reversed(op_keys):
        acc = _unitary_from_key(key).conj().T @ acc
    return acc


def swap_reset_bijection(state: Tuple[int, int]) -> Tuple[int, int]:
    """Strictly bijective swap on {0,1} x {0,1}: (s, e) -> (e, s)."""
    s, e = state
    if s not in (0, 1) or e not in (0, 1):
        raise ValueError("Swap-reset state entries must be in {0, 1}")
    return (e, s)


def shannon_entropy(probs: Sequence[float]) -> float:
    """Natural-log Gibbs-Shannon entropy -sum p ln p."""
    total = 0.0
    for p in probs:
        if p < -1e-15:
            raise ValueError("Negative probability")
        if p > 0.0:
            total -= p * math.log(p)
    return total


def von_neumann_entropy(rho: np.ndarray) -> float:
    """Natural-log von Neumann entropy -Tr(rho ln rho) for a Hermitian density matrix."""
    evals = np.linalg.eigvalsh(rho)
    total = 0.0
    for lam in evals:
        if lam < -1e-12:
            raise ValueError(f"Negative density-matrix eigenvalue: {lam}")
        if lam > 1e-15:
            total -= float(lam) * math.log(float(lam))
    return total


# ===========================================================================
# Part 4: Discrete Combinatorial Thermodynamics (Model I & Model II)
# ===========================================================================

def binary_microstates(n_cells: int, energy: int) -> int:
    """Model I (Binary occupation cells): exact microstate count C(N, E)."""
    if n_cells < 0 or energy < 0 or energy > n_cells:
        return 0
    return math.comb(n_cells, energy)


def binary_entropy(n_cells: int, energy: int) -> float:
    """Boltzmann entropy S(N, E) = ln C(N, E) in units k_B = 1."""
    omega = binary_microstates(n_cells, energy)
    if omega <= 0:
        raise ValueError(f"Invalid binary macrostate: N={n_cells}, E={energy}")
    return math.log(omega)


def binary_growth_ratio(n_cells: int, energy: int) -> Fraction:
    """Exact rational growth factor Omega(N, E+1) / Omega(N, E) = (N - E) / (E + 1)."""
    if not (0 <= energy < n_cells):
        raise ValueError(f"Need 0 <= E < N; got N={n_cells}, E={energy}")
    return Fraction(n_cells - energy, energy + 1)


def binary_coldness_plus(n_cells: int, energy: int) -> float:
    """Forward discrete coldness beta_+(N, E) = S(N, E+1) - S(N, E)."""
    ratio = binary_growth_ratio(n_cells, energy)
    return math.log(ratio.numerator) - math.log(ratio.denominator)


def binary_coldness_minus(n_cells: int, energy: int) -> float:
    """Backward discrete coldness beta_-(N, E) = S(N, E) - S(N, E-1)."""
    if not (1 <= energy <= n_cells):
        raise ValueError(f"Need 1 <= E <= N; got N={n_cells}, E={energy}")
    return math.log(n_cells - energy + 1) - math.log(energy)


def binary_is_strictly_inverted(n_cells: int, energy: int) -> bool:
    """Strict population inversion: both beta_+ and beta_- are defined and strictly negative, i.e., (N+1)/2 < E <= N-1."""
    if not (1 <= energy <= n_cells - 1):
        return False
    res = (binary_coldness_plus(n_cells, energy) < 0.0) and (binary_coldness_minus(n_cells, energy) < 0.0)
    assert res == (2 * energy > n_cells + 1 and energy < n_cells)
    return res


def verify_binary_inversion_boundaries() -> Dict[str, object]:
    """Exhaustively verify exact beta_+ / beta_- sign regimes for 1 <= N <= 12 and boundary counterexamples."""
    pairs_checked = 0
    for n_val in range(1, 13):
        for e_val in range(0, n_val + 1):
            if e_val <= n_val - 1:
                bp = binary_coldness_plus(n_val, e_val)
                assert (bp > 0.0) == (2 * e_val < n_val - 1)
                assert (bp == 0.0) == (2 * e_val == n_val - 1)
                assert (bp < 0.0) == (2 * e_val > n_val - 1)
            if e_val >= 1:
                bm = binary_coldness_minus(n_val, e_val)
                assert (bm > 0.0) == (2 * e_val < n_val + 1)
                assert (bm == 0.0) == (2 * e_val == n_val + 1)
                assert (bm < 0.0) == (2 * e_val > n_val + 1)
            inv = binary_is_strictly_inverted(n_val, e_val)
            assert inv == (2 * e_val > n_val + 1 and e_val <= n_val - 1)
            pairs_checked += 1

    # Explicit boundary checks and partner counterexample (N_A=4, E_A=3; N_B=2, E_B=1)
    r_counter = binary_heat_flow_ratio(4, 2, 3, 1)
    om_before = binary_joint_microstates(4, 2, 3, 1)
    om_after = binary_joint_microstates(4, 2, 2, 2)
    assert Fraction(om_after, om_before) == r_counter == Fraction(3, 4)

    return {
        "pairs_checked_N1_to_12": pairs_checked,
        "odd_N3_E2_beta_minus": binary_coldness_minus(3, 2),
        "odd_N3_E2_strictly_inverted": binary_is_strictly_inverted(3, 2),
        "even_N4_E2_beta_minus": binary_coldness_minus(4, 2),
        "even_N4_E2_strictly_inverted": binary_is_strictly_inverted(4, 2),
        "even_N4_E3_strictly_inverted": binary_is_strictly_inverted(4, 3),
        "boundary_N4_E4_beta_minus": binary_coldness_minus(4, 4),
        "boundary_N4_E4_strictly_inverted": binary_is_strictly_inverted(4, 4),
        "partner_cex_omega_before": om_before,
        "partner_cex_omega_after": om_after,
        "partner_cex_ratio_num": r_counter.numerator,
        "partner_cex_ratio_den": r_counter.denominator,
    }


def binary_joint_microstates(n_a: int, n_b: int, e_a: int, e_b: int) -> int:
    """Joint multiplicity Omega_A(e_a) * Omega_B(e_b) for binary cell reservoirs."""
    return binary_microstates(n_a, e_a) * binary_microstates(n_b, e_b)


def binary_heat_flow_ratio(n_a: int, n_b: int, e_a: int, e_b: int) -> Fraction:
    """Exact ratio Omega_joint(e_a - 1, e_b + 1) / Omega_joint(e_a, e_b) for A -> B transfer."""
    if not (1 <= e_a <= n_a and 0 <= e_b < n_b):
        raise ValueError(f"Invalid transfer state: NA={n_a}, NB={n_b}, EA={e_a}, EB={e_b}")
    return Fraction(e_a * (n_b - e_b), (n_a - e_a + 1) * (e_b + 1))


def binary_exact_peak(n_a: int, n_b: int, total_u: int) -> Dict[str, object]:
    """Exact mode(s) and Vandermonde sum for coupled binary reservoirs at fixed U."""
    if not (0 <= total_u <= n_a + n_b):
        raise ValueError("Total excitation out of range")
    num = (n_a + 1) * (total_u + 1)
    den = n_a + n_b + 2
    mode_hi = num // den
    is_tie = (num % den == 0) and (mode_hi - 1 >= max(0, total_u - n_b))
    peaks = [mode_hi - 1, mode_hi] if is_tie else [mode_hi]
    e_min = max(0, total_u - n_b)
    e_max = min(n_a, total_u)
    direct_sum = sum(binary_joint_microstates(n_a, n_b, ea, total_u - ea) for ea in range(e_min, e_max + 1))
    vandermonde = math.comb(n_a + n_b, total_u)
    assert direct_sum == vandermonde
    peak_omega = binary_joint_microstates(n_a, n_b, peaks[-1], total_u - peaks[-1])
    for ea in range(e_min, e_max + 1):
        val = binary_joint_microstates(n_a, n_b, ea, total_u - ea)
        if ea in peaks:
            assert val == peak_omega
        else:
            assert val < peak_omega
    return {
        "n_a": n_a,
        "n_b": n_b,
        "total_u": total_u,
        "peaks": peaks,
        "is_tie": is_tie,
        "peak_omega": peak_omega,
        "total_omega": vandermonde,
        "peak_entropy": math.log(peak_omega),
        "total_entropy": math.log(vandermonde),
    }


def binary_equilibrium_mean_entropy(n_each: int) -> float:
    """Exact equilibrium mean macrostate entropy S_eq = E_pi[S] on N_A = N_B = U = N."""
    omega_tot = math.comb(2 * n_each, n_each)
    acc = 0.0
    for ea in range(0, n_each + 1):
        om = binary_joint_microstates(n_each, n_each, ea, n_each - ea)
        acc += (om / omega_tot) * math.log(om)
    return acc


def verify_pointwise_gaussian_bound(n_each: int) -> Dict[str, object]:
    """Verify Omega_joint(m +/- k) / Omega_joint(m) <= exp(-2*k^2/N) for every 1 <= k <= m."""
    if n_each < 2 or n_each % 2 != 0:
        raise ValueError("Expected even N >= 2")
    half = n_each // 2
    omega_peak = binary_joint_microstates(n_each, n_each, half, half)
    max_excess = -1.0
    for k in range(1, half + 1):
        omega_k = binary_joint_microstates(n_each, n_each, half + k, half - k)
        omega_k_sym = binary_joint_microstates(n_each, n_each, half - k, half + k)
        assert omega_k == omega_k_sym
        log_ratio = math.log(omega_k) - math.log(omega_peak)
        log_bound = -(2.0 * k * k) / n_each
        excess = log_ratio - log_bound
        assert excess <= 1e-13, f"Pointwise bound violated at N={n_each}, k={k}"
        if excess > max_excess:
            max_excess = excess
    return {
        "N": n_each,
        "k_checked": half,
        "max_log_excess": max_excess,
        "all_satisfied": True,
    }


def binary_scaling_summary(n_each: int, delta: float = 0.2) -> Dict[str, object]:
    """Exact integer combinatorial scaling for equal binary reservoirs N_A = N_B = N, U = N."""
    if n_each < 2 or n_each % 2 != 0:
        raise ValueError("Expected even N >= 2 for exact symmetric mode")
    half = n_each // 2
    omega_start = binary_joint_microstates(n_each, n_each, n_each, 0)
    assert omega_start == 1
    omega_peak = binary_joint_microstates(n_each, n_each, half, half)
    omega_tot = math.comb(2 * n_each, n_each)
    p_start = omega_start / omega_tot
    p_start_bound = (2 * n_each + 1) * (4.0 ** (-n_each))
    assert p_start <= p_start_bound

    delta_s_star = math.log(omega_peak) - math.log(omega_start)
    delta_s_lower_bound = 2.0 * n_each * math.log(2.0) - 2.0 * math.log(n_each + 1)
    assert delta_s_star >= delta_s_lower_bound

    pw = verify_pointwise_gaussian_bound(n_each)
    assert pw["all_satisfied"]

    tail_count = sum(
        binary_joint_microstates(n_each, n_each, ea, n_each - ea)
        for ea in range(0, n_each + 1)
        if abs(ea - half) >= delta * n_each - 1e-12
    )
    tail_prob = tail_count / omega_tot
    tail_bound = n_each * math.exp(-2.0 * (delta ** 2) * n_each)
    hoeffding_bound = 2.0 * math.exp(-2.0 * (delta ** 2) * n_each)
    assert tail_prob <= tail_bound + 1e-15
    assert tail_prob <= hoeffding_bound + 1e-15

    return {
        "N": n_each,
        "U": n_each,
        "delta": delta,
        "omega_start": omega_start,
        "omega_peak_str": str(omega_peak),
        "omega_tot_str": str(omega_tot),
        "log10_omega_peak": math.log10(omega_peak),
        "log10_omega_tot": math.log10(omega_tot),
        "delta_s_star": delta_s_star,
        "delta_s_lower_bound": delta_s_lower_bound,
        "s_eq_mean": binary_equilibrium_mean_entropy(n_each),
        "p_start": p_start,
        "p_start_bound": p_start_bound,
        "tail_count_str": str(tail_count),
        "tail_prob": tail_prob,
        "tail_bound": tail_bound,
        "hoeffding_bound": hoeffding_bound,
        "pointwise_k_checked": pw["k_checked"],
        "pointwise_max_log_excess": pw["max_log_excess"],
    }


def einstein_microstates(n_modes: int, energy: int) -> int:
    """Model II (Unbounded Einstein-solid oscillators): exact count C(E + N - 1, E)."""
    if n_modes < 1 or energy < 0:
        return 0
    return math.comb(energy + n_modes - 1, energy)


def einstein_entropy(n_modes: int, energy: int) -> float:
    """Boltzmann entropy S_Ein(N, E) = ln C(E + N - 1, E) in units k_B = 1."""
    omega = einstein_microstates(n_modes, energy)
    if omega <= 0:
        raise ValueError(f"Invalid Einstein-solid macrostate: N={n_modes}, E={energy}")
    return math.log(omega)


def einstein_growth_ratio(n_modes: int, energy: int) -> Fraction:
    """Exact rational growth factor Omega_Ein(N, E+1) / Omega_Ein(N, E) = (E + N) / (E + 1)."""
    if n_modes < 1 or energy < 0:
        raise ValueError(f"Invalid state: N={n_modes}, E={energy}")
    return Fraction(energy + n_modes, energy + 1)


def einstein_coldness_plus(n_modes: int, energy: int) -> float:
    """Forward discrete coldness beta_+^Ein(N, E) = ln((E + N) / (E + 1))."""
    ratio = einstein_growth_ratio(n_modes, energy)
    return math.log(ratio.numerator) - math.log(ratio.denominator)


def einstein_coldness_minus(n_modes: int, energy: int) -> float:
    """Backward discrete coldness beta_-^Ein(N, E) = ln((E + N - 1) / E)."""
    if n_modes < 1 or energy < 1:
        raise ValueError(f"Need N >= 1, E >= 1; got N={n_modes}, E={energy}")
    return math.log(energy + n_modes - 1) - math.log(energy)


def einstein_joint_microstates(n_a: int, n_b: int, e_a: int, e_b: int) -> int:
    """Joint multiplicity for coupled Einstein-solid exchange reservoirs."""
    return einstein_microstates(n_a, e_a) * einstein_microstates(n_b, e_b)


def einstein_heat_flow_ratio(n_a: int, n_b: int, e_a: int, e_b: int) -> Fraction:
    """Exact ratio Omega_joint^Ein(e_a - 1, e_b + 1) / Omega_joint^Ein(e_a, e_b)."""
    if n_a < 1 or n_b < 1 or e_a < 1 or e_b < 0:
        raise ValueError("Invalid Einstein-solid transfer state")
    return Fraction(e_a * (e_b + n_b), (e_a + n_a - 1) * (e_b + 1))


def einstein_exact_peak(n_a: int, n_b: int, total_u: int) -> Dict[str, object]:
    """Exact mode(s), mean, minimum macrostate, and Chu-Vandermonde total for Model II."""
    if n_a < 2 or n_b < 2 or total_u < 0:
        raise ValueError("Expected N_A >= 2, N_B >= 2, U >= 0")
    num = (n_a - 1) * (total_u + 1)
    den = n_a + n_b - 2
    mode_hi = num // den
    is_tie = (num % den == 0) and (mode_hi - 1 >= 0)
    peaks = [mode_hi - 1, mode_hi] if is_tie else [mode_hi]
    direct_sum = 0
    weighted_ea_sum = 0
    min_omega = None
    min_ea = None
    for ea in range(0, total_u + 1):
        val = einstein_joint_microstates(n_a, n_b, ea, total_u - ea)
        direct_sum += val
        weighted_ea_sum += ea * val
        if min_omega is None or val < min_omega:
            min_omega = val
            min_ea = ea
    exact_total = math.comb(total_u + n_a + n_b - 1, total_u)
    assert direct_sum == exact_total
    exact_mean = Fraction(weighted_ea_sum, exact_total)
    assert exact_mean == Fraction(n_a * total_u, n_a + n_b)
    peak_omega = einstein_joint_microstates(n_a, n_b, peaks[-1], total_u - peaks[-1])
    for ea in range(0, total_u + 1):
        val = einstein_joint_microstates(n_a, n_b, ea, total_u - ea)
        if ea in peaks:
            assert val == peak_omega
        else:
            assert val < peak_omega
    assert min_omega is not None and min_ea is not None
    return {
        "n_a": n_a,
        "n_b": n_b,
        "total_u": total_u,
        "peaks": peaks,
        "is_tie": is_tie,
        "exact_mean_num": exact_mean.numerator,
        "exact_mean_den": exact_mean.denominator,
        "exact_mean_float": float(exact_mean),
        "min_ea": min_ea,
        "min_omega_str": str(min_omega),
        "min_entropy": math.log(min_omega),
        "peak_omega_str": str(peak_omega),
        "total_omega_str": str(exact_total),
        "peak_entropy": math.log(peak_omega),
        "total_entropy": math.log(exact_total),
    }


def einstein_fixed_n_nonconcentration(u_val: int = 1000, delta: float = 0.2) -> Dict[str, object]:
    """Verify Model II at fixed N_A = N_B = 2 does not concentrate as U grows (limit Beta(2,2) -> 0.432)."""
    n_a = n_b = 2
    total = math.comb(u_val + 3, u_val)
    tail = sum(
        einstein_joint_microstates(n_a, n_b, ea, u_val - ea)
        for ea in range(0, u_val + 1)
        if abs(ea - u_val / 2.0) >= delta * u_val - 1e-12
    )
    prob = tail / total
    # Exact Beta(2, 2) limit: 1 - integral_{0.5 - delta}^{0.5 + delta} 6 u (1 - u) du
    lo = 0.5 - delta
    hi = 0.5 + delta
    beta22_limit = 1.0 - ((3.0 * hi ** 2 - 2.0 * hi ** 3) - (3.0 * lo ** 2 - 2.0 * lo ** 3))
    return {
        "N_A": n_a,
        "N_B": n_b,
        "U": u_val,
        "delta": delta,
        "exact_tail_prob": prob,
        "beta22_limit": beta22_limit,
    }


def einstein_asymmetric_nonconcentration(
    n_a: int = 2,
    n_b: int = 4,
    u_val: int = 1000,
    delta: float = 0.2,
) -> Dict[str, object]:
    """Verify Model II at fixed asymmetric (N_A, N_B) = (2, 4) approaches Beta(2, 4) without concentrating."""
    if n_a != 2 or n_b != 4:
        raise ValueError("Closed-form Beta(2, 4) CDF check expects n_a=2, n_b=4")
    total = math.comb(u_val + n_a + n_b - 1, u_val)
    mu = Fraction(n_a, n_a + n_b)
    delta_f = Fraction(delta).limit_denominator(1000)
    tail = 0
    m1 = 0
    m2 = 0
    for ea in range(0, u_val + 1):
        w = einstein_joint_microstates(n_a, n_b, ea, u_val - ea)
        m1 += ea * w
        m2 += ea * ea * w
        if abs(Fraction(ea, u_val) - mu) >= delta_f:
            tail += w
    fin_tail = tail / total
    fin_mean = m1 / (total * u_val)
    fin_var = m2 / (total * u_val * u_val) - fin_mean * fin_mean
    assert abs(fin_mean - float(mu)) < 1e-13

    # Exact Beta(2, 4) CDF: F(x) = 1 - (1 - x)^4 * (1 + 4x)
    def beta24_cdf(x: Fraction) -> Fraction:
        return 1 - ((1 - x) ** 4) * (1 + 4 * x)

    lo = mu - delta_f
    hi = mu + delta_f
    lim_tail = float(beta24_cdf(lo) + (1 - beta24_cdf(hi)))
    lim_var = Fraction(n_a * n_b, (n_a + n_b) ** 2 * (n_a + n_b + 1))
    assert abs(fin_tail - lim_tail) < 5e-3
    return {
        "N_A": n_a,
        "N_B": n_b,
        "U": u_val,
        "delta": delta,
        "exact_mean": fin_mean,
        "exact_tail_prob": fin_tail,
        "beta24_limit_tail": lim_tail,
        "exact_var": fin_var,
        "beta24_limit_var_num": lim_var.numerator,
        "beta24_limit_var_den": lim_var.denominator,
        "beta24_limit_var": float(lim_var),
    }


def verify_einstein_symmetric_variance() -> Dict[str, object]:
    """Verify exact Var(E_A/U) = (2n + U)/(4U(2n + 1)) for symmetric Model II shells."""
    checked = []
    for n_val, u_val in [(2, 100), (2, 1000), (10, 100), (20, 400)]:
        tot = math.comb(u_val + 2 * n_val - 1, u_val)
        mean = u_val / 2.0
        var_ea = sum(
            ((ea - mean) ** 2) * einstein_joint_microstates(n_val, n_val, ea, u_val - ea)
            for ea in range(u_val + 1)
        ) / tot
        var_frac = var_ea / (u_val * u_val)
        formula = (2 * n_val + u_val) / (4.0 * u_val * (2 * n_val + 1))
        assert abs(var_frac - formula) < 1e-13, f"Variance mismatch at n={n_val}, U={u_val}"
        checked.append({"n": n_val, "U": u_val, "var_frac": var_frac, "formula": formula})
    # Also record Chebyshev tail at U = n^2 with n = 100, delta = 0.2
    var_n100_u10000 = (2 * 100 + 10000) / (4.0 * 10000 * (2 * 100 + 1))
    cheb_n100 = var_n100_u10000 / (0.2 ** 2)
    return {
        "cases_checked": len(checked),
        "var_n2_u1000": checked[1]["var_frac"],
        "cheb_n100_u10000_delta02": cheb_n100,
    }


def verify_count_quotients_grid() -> Dict[str, int]:
    """Independently divide exact big-integer math.comb counts against closed-form ratios."""
    bin_checked = 0
    for n_a, n_b, total_u in [(4, 4, 4), (10, 10, 9), (12, 18, 15), (50, 50, 50)]:
        e_min = max(1, total_u - n_b + 1)
        e_max = min(n_a, total_u)
        for ea in range(e_min, e_max + 1):
            eb = total_u - ea
            direct_quot = Fraction(
                binary_joint_microstates(n_a, n_b, ea - 1, eb + 1),
                binary_joint_microstates(n_a, n_b, ea, eb),
            )
            formula_quot = binary_heat_flow_ratio(n_a, n_b, ea, eb)
            assert direct_quot == formula_quot, f"Binary quotient mismatch at {(n_a, n_b, ea, eb)}"
            bin_checked += 1

    ein_checked = 0
    for n_a, n_b, total_u in [(3, 3, 4), (6, 9, 12), (20, 40, 60)]:
        for ea in range(1, total_u + 1):
            eb = total_u - ea
            direct_quot = Fraction(
                einstein_joint_microstates(n_a, n_b, ea - 1, eb + 1),
                einstein_joint_microstates(n_a, n_b, ea, eb),
            )
            formula_quot = einstein_heat_flow_ratio(n_a, n_b, ea, eb)
            assert direct_quot == formula_quot, f"Einstein quotient mismatch at {(n_a, n_b, ea, eb)}"
            ein_checked += 1

    return {"binary_quotients_checked": bin_checked, "einstein_quotients_checked": ein_checked}


# ===========================================================================
# Part 5: Landau Order, Exact (N+1)-State Swap Chain, & Equilibrium Checks
# ===========================================================================

def landau_g(n: int) -> int:
    """Exact Landau function g(n): maximum order of an element of the symmetric group S_n."""
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n <= 1:
        return 1
    primes: List[int] = []
    for cand in range(2, n + 1):
        if all(cand % p != 0 for p in primes):
            primes.append(cand)
    dp = [1] * (n + 1)
    for p in primes:
        for s in range(n, p - 1, -1):
            best = dp[s]
            pk = p
            while pk <= s:
                val = dp[s - pk] * pk
                if val > best:
                    best = val
                pk *= p
            dp[s] = best
    return max(dp)


def lazy_bl_exact_mean(n_each: int, ea0: int, t: int) -> float:
    """Exact mean E[E_A(t)] under t independent uniformly random distinct-pair swaps on 2N cells."""
    decay = (1.0 - 2.0 / (2 * n_each - 1)) ** t
    return (n_each / 2.0) + (ea0 - n_each / 2.0) * decay


def lazy_bl_exact_second_moment(n_each: int, ea0: int, t: int) -> float:
    """Exact E[(E_A(t) - N/2)^2] = v + (y_0^2 - v)(1 - 2/N)^t with v = N^2 / (4(2N - 1))."""
    v = (n_each * n_each) / (4.0 * (2 * n_each - 1))
    y0 = ea0 - n_each / 2.0
    return v + (y0 * y0 - v) * ((1.0 - 2.0 / n_each) ** t)


def exact_swap_chain_distribution(
    n_each: int,
    n_steps: int,
    start_ea: Optional[int] = None,
    delta: float = 0.2,
) -> Dict[str, object]:
    """Exact (N+1)-state macrostate Markov chain for distinct-pair swaps from macrostate start_ea."""
    if start_ea is None:
        start_ea = n_each
    denom = float(n_each * (2 * n_each - 1))
    nu = np.zeros(n_each + 1, dtype=np.float64)
    nu[start_ea] = 1.0

    # Precompute one-step tridiagonal transition probabilities
    ks = np.arange(n_each + 1, dtype=np.float64)
    p_down = (ks * ks) / denom
    p_up = ((n_each - ks) * (n_each - ks)) / denom
    p_stay = 1.0 - p_down - p_up

    for _ in range(n_steps):
        nxt = nu * p_stay
        nxt[:-1] += nu[1:] * p_down[1:]
        nxt[1:] += nu[:-1] * p_up[:-1]
        nu = nxt

    omega_tot = math.comb(2 * n_each, n_each)
    pi_macro = np.array(
        [binary_joint_microstates(n_each, n_each, k, n_each - k) / omega_tot for k in range(n_each + 1)],
        dtype=np.float64,
    )
    entropies = np.array(
        [math.log(binary_joint_microstates(n_each, n_each, k, n_each - k)) for k in range(n_each + 1)],
        dtype=np.float64,
    )

    d_tv = 0.5 * float(np.sum(np.abs(nu - pi_macro)))
    mean_ea = float(np.sum(ks * nu))
    exact_mean = lazy_bl_exact_mean(n_each, start_ea, n_steps)
    assert abs(mean_ea - exact_mean) < 1e-11

    y = ks - (n_each / 2.0)
    second_moment = float(np.sum((y * y) * nu))
    exact_second = lazy_bl_exact_second_moment(n_each, start_ea, n_steps)
    assert abs(second_moment - exact_second) < 1e-10

    tail_mask = np.abs(y) >= delta * n_each - 1e-12
    exact_tail = float(np.sum(nu[tail_mask]))
    static_tail = float(np.sum(pi_macro[tail_mask]))
    chebyshev_bound = exact_second / ((delta * n_each) ** 2)
    tv_elem_bound = n_each * math.exp(-2.0 * (delta ** 2) * n_each) + d_tv
    tv_hoeffding_bound = 2.0 * math.exp(-2.0 * (delta ** 2) * n_each) + d_tv
    assert exact_tail <= chebyshev_bound + 1e-14
    assert exact_tail <= static_tail + d_tv + 1e-14

    mean_entropy = float(np.sum(entropies * nu))
    s_eq = float(np.sum(entropies * pi_macro))
    s_star = float(np.max(entropies))
    assert abs(mean_entropy - s_eq) <= d_tv * s_star + 1e-12

    # Direct detailed-balance, aperiodicity, and monotone-band Chebyshev entropy lower bound
    min_p_stay = float(np.min(p_stay))
    assert min_p_stay >= (n_each - 1) / float(2 * n_each - 1) - 1e-14
    for k in range(n_each):
        assert abs(pi_macro[k] * p_up[k] - pi_macro[k + 1] * p_down[k + 1]) < 1e-14

    k_band = math.ceil(n_each / 2.0 - delta * n_each)
    band_min_entropy = float(entropies[k_band])
    chebyshev_entropy_lower_bound = max(0.0, 1.0 - chebyshev_bound) * band_min_entropy
    assert mean_entropy >= chebyshev_entropy_lower_bound - 1e-12

    return {
        "N": n_each,
        "steps": n_steps,
        "start_ea": start_ea,
        "delta": delta,
        "d_tv_macro": d_tv,
        "mean_ea": mean_ea,
        "exact_mean_ea": exact_mean,
        "second_moment_y2": second_moment,
        "exact_second_moment_y2": exact_second,
        "stationary_variance_v": (n_each * n_each) / (4.0 * (2 * n_each - 1)),
        "min_p_stay": min_p_stay,
        "exact_tail_prob": exact_tail,
        "chebyshev_bound": chebyshev_bound,
        "typicality_chebyshev_fraction": 1.0 - chebyshev_bound,
        "typicality_exact_fraction": 1.0 - exact_tail,
        "band_k_boundary": k_band,
        "band_min_entropy": band_min_entropy,
        "chebyshev_entropy_lower_bound": chebyshev_entropy_lower_bound,
        "tv_elem_bound": tv_elem_bound,
        "tv_hoeffding_bound": tv_hoeffding_bound,
        "mean_entropy": mean_entropy,
        "s_eq": s_eq,
        "s_star": s_star,
        "entropy_gap": abs(mean_entropy - s_eq),
        "entropy_gap_bound": d_tv * s_star,
    }


def general_binary_swap_chain(
    n_a: int,
    n_b: int,
    total_u: int,
    n_steps: int,
    start_ea: int,
) -> Dict[str, object]:
    """Numerical macrostate Markov chain for general binary pair (N_A, N_B, U), including positive-temperature pairs."""
    n_tot = n_a + n_b
    if n_tot < 3 or not (0 < total_u < n_tot):
        raise ValueError("Expected N_tot = N_A + N_B >= 3 and 0 < U < N_tot")
    k_min = max(0, total_u - n_b)
    k_max = min(n_a, total_u)
    if not (k_min <= start_ea <= k_max):
        raise ValueError(f"start_ea={start_ea} out of admissible range [{k_min}, {k_max}]")

    n_states = k_max - k_min + 1
    ks = np.arange(k_min, k_max + 1, dtype=np.float64)
    denom = float(n_tot * (n_tot - 1) // 2)
    p_down = (ks * (n_b - total_u + ks)) / denom
    p_up = ((n_a - ks) * (total_u - ks)) / denom
    p_stay = 1.0 - p_down - p_up

    min_p_stay = float(np.min(p_stay))
    assert min_p_stay >= 1.0 / denom - 1e-15

    omega_tot = math.comb(n_tot, total_u)
    pi_macro = np.array(
        [binary_joint_microstates(n_a, n_b, int(k), total_u - int(k)) / omega_tot for k in ks],
        dtype=np.float64,
    )
    entropies = np.array(
        [math.log(binary_joint_microstates(n_a, n_b, int(k), total_u - int(k))) for k in ks],
        dtype=np.float64,
    )
    for idx in range(n_states - 1):
        assert abs(pi_macro[idx] * p_up[idx] - pi_macro[idx + 1] * p_down[idx + 1]) < 1e-14

    nu = np.zeros(n_states, dtype=np.float64)
    nu[start_ea - k_min] = 1.0
    for _ in range(n_steps):
        nxt = nu * p_stay
        nxt[:-1] += nu[1:] * p_down[1:]
        nxt[1:] += nu[:-1] * p_up[:-1]
        nu = nxt

    mu_a = (n_a * total_u) / float(n_tot)
    mean_ea = float(np.sum(ks * nu))
    exact_mean = mu_a + (start_ea - mu_a) * ((1.0 - 2.0 / (n_tot - 1)) ** n_steps)
    assert abs(mean_ea - exact_mean) < 1e-11

    z = ks - mu_a
    second_moment_z2 = float(np.sum((z * z) * nu))
    v_u = (n_a * n_b * total_u * (n_tot - total_u)) / float(n_tot * n_tot * (n_tot - 1))
    exact_second: Optional[float]
    if n_a == n_b:
        exact_second = v_u + (((start_ea - mu_a) ** 2) - v_u) * ((1.0 - 2.0 / n_a) ** n_steps)
        assert abs(second_moment_z2 - exact_second) < 1e-10
    else:
        exact_second = None

    d_tv = 0.5 * float(np.sum(np.abs(nu - pi_macro)))
    mean_entropy = float(np.sum(entropies * nu))
    s_start = float(entropies[start_ea - k_min])
    s_eq = float(np.sum(entropies * pi_macro))
    s_star = float(np.max(entropies))

    start_eb = total_u - start_ea
    beta_plus_a_start = binary_coldness_plus(n_a, start_ea) if start_ea < n_a else None
    beta_plus_b_start = binary_coldness_plus(n_b, start_eb) if start_eb < n_b else None
    eq_k_int = int(round(mu_a))
    beta_plus_a_eq = binary_coldness_plus(n_a, eq_k_int) if eq_k_int < n_a else None
    all_pos_beta_plus = all(
        (int(k) < n_a)
        and (total_u - int(k) < n_b)
        and (binary_coldness_plus(n_a, int(k)) > 0.0)
        and (binary_coldness_plus(n_b, total_u - int(k)) > 0.0)
        for k in ks
    )

    return {
        "N_A": n_a,
        "N_B": n_b,
        "U": total_u,
        "steps": n_steps,
        "start_ea": start_ea,
        "start_eb": start_eb,
        "mu_A": mu_a,
        "mean_ea": mean_ea,
        "exact_mean_ea": exact_mean,
        "second_moment_z2": second_moment_z2,
        "exact_second_moment_z2": exact_second,
        "stationary_variance_v": v_u,
        "min_p_stay": min_p_stay,
        "d_tv_macro": d_tv,
        "s_start": s_start,
        "mean_entropy": mean_entropy,
        "s_eq": s_eq,
        "s_star": s_star,
        "mean_entropy_gain": mean_entropy - s_start,
        "beta_plus_A_start": beta_plus_a_start,
        "beta_plus_B_start": beta_plus_b_start,
        "beta_plus_A_eq": beta_plus_a_eq,
        "all_macrostates_positive_beta_plus": all_pos_beta_plus,
    }


def verify_unequal_chains_and_pos_temp() -> Dict[str, object]:
    """Exercise unequal binary reservoirs in Prop. 6, mode-vs-mean shift, and positive-temperature bounds."""
    ch_30_50 = general_binary_swap_chain(n_a=30, n_b=50, total_u=20, n_steps=300, start_ea=15)
    assert ch_30_50["exact_second_moment_z2"] is None

    ch_2_20 = general_binary_swap_chain(n_a=2, n_b=20, total_u=10, n_steps=200, start_ea=1)
    assert ch_2_20["exact_second_moment_z2"] is None
    r_2_20_at_1 = binary_heat_flow_ratio(2, 20, 1, 9)
    assert r_2_20_at_1 == Fraction(11, 20)
    # One-step mean drift at E_A=1 is -(2/21)*(1 - 10/11) = -2/231 < 0
    drift_2_20_at_1 = -(2.0 / 21.0) * (1.0 - float(ch_2_20["mu_A"]))
    assert drift_2_20_at_1 < 0.0

    # Large-size asymmetric boundary example: N_A=200, N_B=100, U=100, E_A=67
    na_b, nb_b, u_b, ea_b = 200, 100, 100, 67
    ntot_b = na_b + nb_b
    mu_b = Fraction(na_b * u_b, ntot_b)
    thresh_b = Fraction((na_b + 1) * (u_b + 1), ntot_b + 2)
    gap_b = thresh_b - mu_b
    assert Fraction(0) < gap_b < Fraction(1)
    assert gap_b == Fraction(ntot_b * (na_b + 1) + u_b * (nb_b - na_b), ntot_b * (ntot_b + 2))
    r_asym_b = binary_heat_flow_ratio(na_b, nb_b, ea_b, u_b - ea_b)
    drift_asym_b = Fraction(-2, ntot_b - 1) * (ea_b - mu_b)
    assert r_asym_b == Fraction(67, 68) and r_asym_b < 1
    assert drift_asym_b == Fraction(-2, 897) and drift_asym_b < 0

    # Verify strict positive-temperature condition U < (N - 1)/2 vs counterexamples
    ch_50_20 = general_binary_swap_chain(n_a=50, n_b=50, total_u=20, n_steps=10, start_ea=18)
    ch_50_40 = general_binary_swap_chain(n_a=50, n_b=50, total_u=40, n_steps=10, start_ea=40)
    ch_3_1 = general_binary_swap_chain(n_a=3, n_b=3, total_u=1, n_steps=10, start_ea=1)
    assert ch_50_20["all_macrostates_positive_beta_plus"] is True
    assert ch_50_40["all_macrostates_positive_beta_plus"] is False
    assert ch_3_1["all_macrostates_positive_beta_plus"] is False

    return {
        "unequal_30_50_U20_mu_A": ch_30_50["mu_A"],
        "unequal_30_50_U20_mean_T300": ch_30_50["mean_ea"],
        "unequal_30_50_U20_d_tv_T300": ch_30_50["d_tv_macro"],
        "unequal_30_50_U20_exact_second_is_none": (ch_30_50["exact_second_moment_z2"] is None),
        "unequal_2_20_U10_mu_A": ch_2_20["mu_A"],
        "unequal_2_20_U10_mean_T200": ch_2_20["mean_ea"],
        "unequal_2_20_U10_ratio_1_to_0_num": r_2_20_at_1.numerator,
        "unequal_2_20_U10_ratio_1_to_0_den": r_2_20_at_1.denominator,
        "unequal_2_20_U10_mean_drift_at_1": drift_2_20_at_1,
        "asym_boundary_200_100_ratio_num": r_asym_b.numerator,
        "asym_boundary_200_100_ratio_den": r_asym_b.denominator,
        "asym_boundary_200_100_drift_num": drift_asym_b.numerator,
        "asym_boundary_200_100_drift_den": drift_asym_b.denominator,
        "asym_boundary_200_100_gap_num": gap_b.numerator,
        "asym_boundary_200_100_gap_den": gap_b.denominator,
        "pos_temp_N50_U20_all_states_positive": ch_50_20["all_macrostates_positive_beta_plus"],
        "pos_temp_N50_U40_all_states_positive": ch_50_40["all_macrostates_positive_beta_plus"],
        "pos_temp_N3_U1_all_states_positive": ch_3_1["all_macrostates_positive_beta_plus"],
    }


def verify_fixed_bijection_tv_floors(n_each: int = 50, start_k: int = 40) -> Dict[str, float]:
    """Compute exact TV floor for single microstate and centered cell-permutation variance/TV from (k, N-k)."""
    omega_tot = math.comb(2 * n_each, n_each)
    pi_macro = np.array(
        [binary_joint_microstates(n_each, n_each, k, n_each - k) / omega_tot for k in range(n_each + 1)],
        dtype=np.float64,
    )
    point_mass_tv_floor = 1.0 - float(np.max(pi_macro))

    # Fixed cell permutation moving c = N/2 cells each way from uniform (start_k, N - start_k)
    c = n_each // 2
    p = start_k / float(n_each)
    centered_var_formula = 2.0 * c * p * (1.0 - p) * (n_each - c) / float(n_each - 1)
    nu_perm = np.zeros(n_each + 1, dtype=np.float64)
    denom_a = math.comb(n_each, start_k)
    denom_b = math.comb(n_each, n_each - start_k)
    for x in range(max(0, c - (n_each - start_k)), min(c, start_k) + 1):
        px = (math.comb(c, x) * math.comb(n_each - c, start_k - x)) / denom_a
        for y in range(max(0, c - start_k), min(c, n_each - start_k) + 1):
            py = (math.comb(c, y) * math.comb(n_each - c, n_each - start_k - y)) / denom_b
            nu_perm[start_k - x + y] += px * py
    assert abs(float(np.sum(nu_perm)) - 1.0) < 1e-12
    ks = np.arange(n_each + 1, dtype=np.float64)
    perm_mean = float(np.sum(ks * nu_perm))
    perm_var = float(np.sum(((ks - perm_mean) ** 2) * nu_perm))
    assert abs(perm_mean - n_each / 2.0) < 1e-12
    assert abs(perm_var - centered_var_formula) < 1e-11
    perm_tv = 0.5 * float(np.sum(np.abs(nu_perm - pi_macro)))
    return {
        "N": float(n_each),
        "start_k": float(start_k),
        "point_mass_tv_floor": point_mass_tv_floor,
        "centered_cell_perm_var": perm_var,
        "stationary_var_v": (n_each * n_each) / (4.0 * (2 * n_each - 1)),
        "centered_cell_perm_tv": perm_tv,
    }


def _cell_perm_class_mean_drift(n_each: int, start_k: int, crossing_c: int) -> float:
    """Exact class-mean entropy drift from uniform (start_k, N-start_k) under a cell permutation with crossing count c."""
    s0 = math.log(binary_joint_microstates(n_each, n_each, start_k, n_each - start_k))
    denom_a = math.comb(n_each, start_k)
    denom_b = math.comb(n_each, n_each - start_k)
    mean_s1 = 0.0
    for x in range(max(0, crossing_c - (n_each - start_k)), min(crossing_c, start_k) + 1):
        px = (math.comb(crossing_c, x) * math.comb(n_each - crossing_c, start_k - x)) / denom_a
        for y in range(max(0, crossing_c - start_k), min(crossing_c, n_each - start_k) + 1):
            py = (math.comb(crossing_c, y) * math.comb(n_each - crossing_c, n_each - start_k - y)) / denom_b
            new_k = start_k - x + y
            s1 = math.log(binary_joint_microstates(n_each, n_each, new_k, n_each - new_k))
            mean_s1 += px * py * s1
    return mean_s1 - s0


def verify_drift_counterexamples() -> Dict[str, object]:
    """Explicitly construct both arbitrary-shell-bijection and single-microstate cell-swap drift counterexamples."""
    from itertools import combinations

    # 1. Explicit 70-state shell bijection on X_4 outside the cell-swap subgroup
    states_4 = []
    for ones in combinations(range(8), 4):
        bits = [0] * 8
        for idx in ones:
            bits[idx] = 1
        states_4.append(tuple(bits))
    assert len(states_4) == 70
    ea3_states = [s for s in states_4 if sum(s[:4]) == 3]
    ea4_state = next(s for s in states_4 if sum(s[:4]) == 4)
    ea0_state = next(s for s in states_4 if sum(s[:4]) == 0)
    assert len(ea3_states) == 16

    bij_4 = {s: s for s in states_4}
    # Swap two states of E_A=3 with (4,0) and (0,4)
    bij_4[ea3_states[0]], bij_4[ea4_state] = ea4_state, ea3_states[0]
    bij_4[ea3_states[1]], bij_4[ea0_state] = ea0_state, ea3_states[1]
    assert len(set(bij_4.values())) == 70

    s_3_4 = math.log(binary_joint_microstates(4, 4, 3, 1))
    s_eq_4 = binary_equilibrium_mean_entropy(4)
    exact_bij_n4_ea3_drift = sum(
        math.log(binary_joint_microstates(4, 4, sum(bij_4[s][:4]), 4 - sum(bij_4[s][:4]))) - s_3_4
        for s in ea3_states
    ) / len(ea3_states)
    assert abs(exact_bij_n4_ea3_drift - (-(2.0 / 16.0) * s_3_4)) < 1e-13

    # Exact Model I cell-permutation class means on N=4, E_A=3 for c=0..4 (all >= 0)
    n4_cell_perm_drifts = [_cell_perm_class_mean_drift(4, 3, c) for c in range(5)]
    assert all(d >= -1e-14 for d in n4_cell_perm_drifts)

    # 2. Exact Model I cell-permutation class means on N=10, E_A=6 for c=1..9 (all < 0)
    s_eq_10 = binary_equilibrium_mean_entropy(10)
    s_6_10 = math.log(binary_joint_microstates(10, 10, 6, 4))
    s_5_10 = math.log(binary_joint_microstates(10, 10, 5, 5))
    n10_cell_perm_drifts = [_cell_perm_class_mean_drift(10, 6, c) for c in range(1, 10)]
    assert all(d < 0.0 for d in n10_cell_perm_drifts)

    # 3. Single-microstate cell-swap counterexamples inside Model I swap dynamics
    x10 = (1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0)
    assert sum(x10[:10]) == 6 and sum(x10[10:]) == 4
    x10_after = evolve_bitstring(x10, [(0, 14)])[-1]
    assert sum(x10_after[:10]) == 5 and sum(x10_after[10:]) == 5
    single_swap_n10_drift = math.log(binary_joint_microstates(10, 10, 5, 5)) - s_6_10

    x4 = (1, 1, 1, 0, 1, 0, 0, 0)
    assert sum(x4[:4]) == 3 and sum(x4[4:]) == 1
    x4_after = evolve_bitstring(x4, [(3, 4)])[-1]
    assert sum(x4_after[:4]) == 4 and sum(x4_after[4:]) == 0
    single_swap_n4_drift = math.log(binary_joint_microstates(4, 4, 4, 0)) - s_3_4

    return {
        "N10_s_eq": s_eq_10,
        "N10_s_ea6": s_6_10,
        "N10_s_mode": s_5_10,
        "N10_above_eq_positive_drift": s_5_10 - s_6_10,
        "N10_single_swap_6_to_5_drift": single_swap_n10_drift,
        "N10_cell_perm_max_nontrivial_drift": max(n10_cell_perm_drifts),
        "N4_s_eq": s_eq_4,
        "N4_s_ea3": s_3_4,
        "N4_below_eq_negative_2swap_drift": exact_bij_n4_ea3_drift,
        "N4_single_swap_3_to_4_drift": single_swap_n4_drift,
        "N4_cell_perm_drifts_c0_to_c4": n4_cell_perm_drifts,
    }


def generate_swap_schedule(
    n_total: int,
    n_steps: int,
    seed: int = 20261223,
) -> List[Tuple[int, int]]:
    """Deterministic sequence of distinct-account pair swaps (src, dst)."""
    rng = np.random.default_rng(seed)
    schedule: List[Tuple[int, int]] = []
    for _ in range(n_steps):
        pair = rng.choice(n_total, size=2, replace=False)
        schedule.append((int(pair[0]), int(pair[1])))
    return schedule


def evolve_bitstring(
    initial_bits: Sequence[int],
    schedule: Sequence[Tuple[int, int]],
) -> List[Tuple[int, ...]]:
    """Apply a sequence of reversible bit-swap exchanges; return full state trajectory."""
    state = list(initial_bits)
    traj: List[Tuple[int, ...]] = [tuple(state)]
    for i, j in schedule:
        state[i], state[j] = state[j], state[i]
        traj.append(tuple(state))
    return traj


def reverse_evolve_bitstring(
    final_bits: Sequence[int],
    schedule: Sequence[Tuple[int, int]],
) -> List[Tuple[int, ...]]:
    """Apply exact reverse-inverse schedule to recover the initial microstate."""
    return evolve_bitstring(final_bits, list(reversed(schedule)))


def run_trajectory_experiment(
    n_each: int = 50,
    n_steps: int = 400,
    n_ensemble: int = 200,
    schedule_seed: int = 20261223,
    ensemble_seed: int = 20261224,
) -> Dict[str, object]:
    """Compare minimal start (50,0), intermediate start (40,10), and equilibrium controls."""
    n_total = 2 * n_each
    half = n_each // 2
    schedule = generate_swap_schedule(n_total, n_steps, seed=schedule_seed)

    # 1. Single-microstate start: (50, 0), Omega = 1, S = 0
    min_init = [1] * n_each + [0] * n_each
    min_traj = evolve_bitstring(min_init, schedule)
    min_ea = [sum(st[:n_each]) for st in min_traj]
    min_s = [math.log(binary_joint_microstates(n_each, n_each, ea, n_each - ea)) for ea in min_ea]

    rev_traj = reverse_evolve_bitstring(min_traj[-1], schedule)
    rev_ea = [sum(st[:n_each]) for st in rev_traj]
    rev_s = [math.log(binary_joint_microstates(n_each, n_each, ea, n_each - ea)) for ea in rev_ea]
    bit_errors = sum(1 for a, b in zip(min_init, rev_traj[-1]) if a != b)
    assert bit_errors == 0

    # 2. Intermediate non-minimal, non-equilibrium start: (40, 10), S_0 = 46.105
    rng = np.random.default_rng(ensemble_seed)
    inter_ea0 = int(round(0.8 * n_each))
    inter_eb0 = n_each - inter_ea0
    inter_s_matrix = np.zeros((n_ensemble, n_steps + 1), dtype=np.float64)
    for idx in range(n_ensemble):
        a_bits = [1] * inter_ea0 + [0] * (n_each - inter_ea0)
        b_bits = [1] * inter_eb0 + [0] * (n_each - inter_eb0)
        rng.shuffle(a_bits)
        rng.shuffle(b_bits)
        traj = evolve_bitstring(a_bits + b_bits, schedule)
        inter_s_matrix[idx, :] = [
            math.log(binary_joint_microstates(n_each, n_each, sum(st[:n_each]), n_each - sum(st[:n_each])))
            for st in traj
        ]

    # 3. Equilibrium Control A: mode starts (25, 25)
    peak_s_matrix = np.zeros((n_ensemble, n_steps + 1), dtype=np.float64)
    peak_max_delta_s = -1e9
    for idx in range(n_ensemble):
        a_bits = [1] * half + [0] * (n_each - half)
        b_bits = [1] * half + [0] * (n_each - half)
        rng.shuffle(a_bits)
        rng.shuffle(b_bits)
        traj = evolve_bitstring(a_bits + b_bits, schedule)
        s_vals = [
            math.log(binary_joint_microstates(n_each, n_each, sum(st[:n_each]), n_each - sum(st[:n_each])))
            for st in traj
        ]
        peak_s_matrix[idx, :] = s_vals
        peak_max_delta_s = max(peak_max_delta_s, max(s_vals) - s_vals[0])
    assert peak_max_delta_s <= 1e-12

    # 4. Equilibrium Control B: uniform microstate starts
    unif_s_matrix = np.zeros((n_ensemble, n_steps + 1), dtype=np.float64)
    for idx in range(n_ensemble):
        bits = [1] * n_each + [0] * n_each
        rng.shuffle(bits)
        traj = evolve_bitstring(bits, schedule)
        unif_s_matrix[idx, :] = [
            math.log(binary_joint_microstates(n_each, n_each, sum(st[:n_each]), n_each - sum(st[:n_each])))
            for st in traj
        ]

    inter_mean_s = inter_s_matrix.mean(axis=0).tolist()
    inter_delta_s = inter_s_matrix[:, -1] - inter_s_matrix[:, 0]
    peak_mean_s = peak_s_matrix.mean(axis=0).tolist()
    unif_mean_s = unif_s_matrix.mean(axis=0).tolist()
    unif_delta_s = unif_s_matrix[:, -1] - unif_s_matrix[:, 0]
    s_peak_exact = math.log(binary_joint_microstates(n_each, n_each, half, half))

    return {
        "n_each": n_each,
        "n_steps": n_steps,
        "n_ensemble": n_ensemble,
        "schedule_seed": schedule_seed,
        "ensemble_seed": ensemble_seed,
        "s_peak_exact": s_peak_exact,
        "min_ea": min_ea,
        "min_s": min_s,
        "rev_ea": rev_ea,
        "rev_s": rev_s,
        "reverse_bit_errors": bit_errors,
        "min_s_start": min_s[0],
        "min_s_final": min_s[-1],
        "min_ea_final": min_ea[-1],
        "min_delta_s": min_s[-1] - min_s[0],
        "inter_ea0": inter_ea0,
        "inter_eb0": inter_eb0,
        "inter_mean_s": inter_mean_s,
        "inter_s_start": float(inter_mean_s[0]),
        "inter_s_final": float(inter_mean_s[-1]),
        "inter_mean_delta_s": float(inter_delta_s.mean()),
        "inter_se_delta_s": float(inter_delta_s.std(ddof=1) / math.sqrt(n_ensemble)),
        "peak_mean_s": peak_mean_s,
        "peak_s_start": peak_mean_s[0],
        "peak_s_final": peak_mean_s[-1],
        "peak_mean_delta_s": peak_mean_s[-1] - peak_mean_s[0],
        "peak_max_delta_s": float(peak_max_delta_s),
        "unif_mean_s": unif_mean_s,
        "unif_s_start": unif_mean_s[0],
        "unif_s_final": unif_mean_s[-1],
        "unif_mean_delta_s": float(unif_delta_s.mean()),
        "unif_se_delta_s": float(unif_delta_s.std(ddof=1) / math.sqrt(n_ensemble)),
    }


def run_random_swap_ensemble(
    n_each: int = 50,
    n_steps: int = 400,
    n_schedules: int = 200,
    base_seed: int = 20261230,
) -> Dict[str, object]:
    """Verify exact mean and second-moment relaxation across 200 independent random swap schedules."""
    n_total = 2 * n_each
    rng = np.random.default_rng(base_seed)
    ea_mat = np.zeros((n_schedules, n_steps + 1), dtype=np.float64)
    s_final = np.zeros(n_schedules, dtype=np.float64)
    for k in range(n_schedules):
        state = [1] * n_each + [0] * n_each
        ea_mat[k, 0] = n_each
        for t in range(1, n_steps + 1):
            pair = rng.choice(n_total, size=2, replace=False)
            i, j = int(pair[0]), int(pair[1])
            state[i], state[j] = state[j], state[i]
            ea_mat[k, t] = sum(state[:n_each])
        ea_end = int(ea_mat[k, -1])
        s_final[k] = math.log(binary_joint_microstates(n_each, n_each, ea_end, n_each - ea_end))

    checkpoints = [0, 50, 100, 200, 400]
    exact_means = {str(t): lazy_bl_exact_mean(n_each, n_each, t) for t in checkpoints}
    exact_second_moments = {str(t): lazy_bl_exact_second_moment(n_each, n_each, t) for t in checkpoints}
    emp_means = {str(t): float(ea_mat[:, t].mean()) for t in checkpoints}
    emp_ses = {str(t): float(ea_mat[:, t].std(ddof=1) / math.sqrt(n_schedules)) for t in checkpoints}
    return {
        "n_each": n_each,
        "n_steps": n_steps,
        "n_schedules": n_schedules,
        "base_seed": base_seed,
        "exact_means": exact_means,
        "exact_second_moments": exact_second_moments,
        "empirical_means": emp_means,
        "empirical_ses": emp_ses,
        "mean_final_entropy": float(s_final.mean()),
        "se_final_entropy": float(s_final.std(ddof=1) / math.sqrt(n_schedules)),
        "min_final_entropy": float(s_final.min()),
    }


def run_exhaustive_equilibrium_check(
    n_each: int = 4,
    n_steps: int = 20,
    seed: int = 20261225,
) -> Dict[str, object]:
    """Exact enumeration over all C(2N, N) microstates verifying Theorem 10 and Corollary 1."""
    n_total = 2 * n_each
    half = n_each // 2
    schedule = generate_swap_schedule(n_total, n_steps, seed=seed)

    perm = list(range(n_total))
    for i, j in schedule:
        perm[i], perm[j] = perm[j], perm[i]

    all_states: List[Tuple[int, ...]] = []
    for ones in combinations(range(n_total), n_each):
        bits = [0] * n_total
        for pos in ones:
            bits[pos] = 1
        all_states.append(tuple(bits))

    omega_tot = math.comb(n_total, n_each)
    assert len(all_states) == omega_tot

    s_before_sum = 0.0
    s_after_sum = 0.0
    peak_max_delta = -1e9
    peak_strict_drops = 0
    peak_total_delta = 0.0
    non_mode_deltas: List[float] = []
    inter_deltas: List[float] = []
    min_start_delta = None
    mapped_set: Set[Tuple[int, ...]] = set()

    for st in all_states:
        after = tuple(st[perm[k]] for k in range(n_total))
        mapped_set.add(after)
        ea0 = sum(st[:n_each])
        ea1 = sum(after[:n_each])
        s0 = math.log(binary_joint_microstates(n_each, n_each, ea0, n_each - ea0))
        s1 = math.log(binary_joint_microstates(n_each, n_each, ea1, n_each - ea1))
        ds = s1 - s0
        s_before_sum += s0
        s_after_sum += s1
        if ea0 == half:
            peak_max_delta = max(peak_max_delta, ds)
            peak_total_delta += ds
            if ds < -1e-12:
                peak_strict_drops += 1
        else:
            non_mode_deltas.append(ds)
            if ea0 in (0, n_each):
                if ea0 == n_each:
                    min_start_delta = ds
            else:
                inter_deltas.append(ds)

    assert len(mapped_set) == omega_tot
    exact_uniform_drift = (s_after_sum - s_before_sum) / omega_tot
    assert abs(exact_uniform_drift) < 1e-14
    assert peak_max_delta <= 1e-14
    assert min_start_delta is not None and min_start_delta > 0.0
    non_mode_total = sum(non_mode_deltas)
    non_mode_mean = non_mode_total / len(non_mode_deltas)
    assert abs(non_mode_total + peak_total_delta) < 1e-12
    assert non_mode_total > 0.0
    inter_mean_delta = sum(inter_deltas) / len(inter_deltas)

    return {
        "n_each": n_each,
        "n_steps": n_steps,
        "seed": seed,
        "omega_tot": omega_tot,
        "bijective": len(mapped_set) == omega_tot,
        "s_eq": s_before_sum / omega_tot,
        "exact_uniform_mean_delta_s": exact_uniform_drift,
        "peak_microstate_count": binary_joint_microstates(n_each, n_each, half, half),
        "peak_max_delta_s": float(peak_max_delta),
        "peak_strict_drops": peak_strict_drops,
        "non_mode_count": len(non_mode_deltas),
        "non_mode_total_delta_s": float(non_mode_total),
        "non_mode_mean_delta_s": float(non_mode_mean),
        "intermediate_microstate_count": len(inter_deltas),
        "intermediate_mean_delta_s": float(inter_mean_delta),
        "min_start_delta_s": float(min_start_delta),
    }


# ===========================================================================
# Part 6: Verified Shared Fixture Suite (58 Fixtures)
# ===========================================================================

def build_all_fixtures() -> List[Dict[str, object]]:
    """Build 58 deterministic, exact input-to-output fixtures for manuscript verification."""
    fixtures: List[Dict[str, object]] = []

    def add(fid: str, category: str, provenance: str, inputs: Dict[str, object], outputs: Dict[str, object]) -> None:
        fixtures.append(
            {
                "id": fid,
                "category": category,
                "provenance": provenance,
                "inputs": inputs,
                "outputs": outputs,
            }
        )

    # == Category 1: Clockless causal histories (6 fixtures) ==
    e01 = ExchangeEvent(0, 1, "e1", "H")
    e23 = ExchangeEvent(2, 3, "e2", "R30")
    h_a = [e01, e23]
    h_b = [e23, e01]
    u_a = compose_global_unitary(4, h_a)
    u_b = compose_global_unitary(4, h_b)
    add(
        "F01_list_position_non_invariance",
        "causal_history",
        "[Calculated]",
        {"accounts": 4, "h1": ["0->1(H)", "2->3(R30)"], "h2": ["2->3(R30)", "0->1(H)"]},
        {
            "schedules_equal": h_a == h_b,
            "trace_equivalent": are_trace_equivalent(h_a, h_b),
            "lengths": [len(h_a), len(h_b)],
            "all_local_histories_equal": all(
                local_proper_history(a, h_a) == local_proper_history(a, h_b) for a in range(4)
            ),
            "global_unitary_diff_norm": float(np.linalg.norm(u_a - u_b)),
        },
    )

    p = ExchangeEvent(0, 1, "p", "H")
    q = ExchangeEvent(2, 3, "q", "S")
    r = ExchangeEvent(1, 2, "r", "X")
    add(
        "F02_trace_equiv_pqr_vs_qpr",
        "causal_history",
        "[Calculated]",
        {"h1": ["p(0->1)", "q(2->3)", "r(1->2)"], "h2": ["q(2->3)", "p(0->1)", "r(1->2)"]},
        {
            "trace_equivalent": are_trace_equivalent([p, q, r], [q, p, r]),
            "local_order_acct2_h1": [e.label for e in local_proper_history(2, [p, q, r])],
            "local_order_acct2_h2": [e.label for e in local_proper_history(2, [q, p, r])],
        },
    )

    add(
        "F03_trace_inequiv_pqr_vs_prq",
        "causal_history",
        "[Calculated]",
        {"h1": ["p(0->1)", "q(2->3)", "r(1->2)"], "h2": ["p(0->1)", "r(1->2)", "q(2->3)"]},
        {
            "trace_equivalent": are_trace_equivalent([p, q, r], [p, r, q]),
            "local_order_acct2_h1": [e.label for e in local_proper_history(2, [p, q, r])],
            "local_order_acct2_h2": [e.label for e in local_proper_history(2, [p, r, q])],
        },
    )

    add(
        "F04_cyclic_local_lists_unrealizable",
        "causal_history",
        "[Calculated]",
        {"local_orders": {"0": ["g", "e"], "1": ["e", "f"], "2": ["f", "g"]}},
        {"realizable": is_local_order_realizable({0: ["g", "e"], 1: ["e", "f"], 2: ["f", "g"]})},
    )

    add(
        "F05_acyclic_local_lists_realizable",
        "causal_history",
        "[Calculated]",
        {"local_orders": {"0": ["p"], "1": ["p", "r"], "2": ["q", "r"], "3": ["q"]}},
        {"realizable": is_local_order_realizable({0: ["p"], 1: ["p", "r"], 2: ["q", "r"], 3: ["q"]})},
    )

    add(
        "F06_record_adjacency_and_disconnected_whole",
        "causal_history",
        "[Calculated]",
        {"accounts": 4, "history": ["0->1", "2->3"]},
        {
            "empty_adjacent_01": record_adjacent([], 0, 1),
            "grown_adjacent_01": record_adjacent(h_a, 0, 1),
            "linked_01": are_causally_linked(h_a, 0, 1),
            "linked_02": are_causally_linked(h_a, 0, 2),
            "whole_activity_count": activity_count(range(4), h_a),
        },
    )

    # == Category 2: Conservation, Net-Flux Blindness, Coarse-Graining (13 fixtures) ==
    h_cons = [
        ExchangeEvent(0, 1, "e1"),
        ExchangeEvent(1, 2, "e2"),
        ExchangeEvent(2, 3, "e3"),
        ExchangeEvent(3, 4, "e4"),
        ExchangeEvent(4, 1, "e5"),
        ExchangeEvent(0, 3, "e6"),
        ExchangeEvent(2, 0, "e7"),
    ]
    bals = {a: net_balance(a, h_cons) for a in range(5)}
    add(
        "F07_double_entry_conservation_5_accounts",
        "conservation_and_ends",
        "[Calculated]",
        {"accounts": 5, "n_events": len(h_cons)},
        {
            "balances": [bals[a] for a in range(5)],
            "global_sum": sum(bals.values()),
            "whole_net_flux": subsystem_net_flux(range(5), h_cons),
            "whole_activity_count": activity_count(range(5), h_cons),
            "two_times_length": 2 * len(h_cons),
        },
    )

    h_rt_1 = [ExchangeEvent(0, 1, "a1"), ExchangeEvent(1, 0, "a2")]
    add(
        "F08_balanced_round_trip_k1",
        "conservation_and_ends",
        "[Calculated]",
        {"accounts": 2, "cycles_k": 1},
        {
            "empty_balances": [net_balance(0, []), net_balance(1, [])],
            "active_balances": [net_balance(0, h_rt_1), net_balance(1, h_rt_1)],
            "empty_flux_acct0": subsystem_net_flux({0}, []),
            "active_flux_acct0": subsystem_net_flux({0}, h_rt_1),
            "empty_activity_acct0": activity_count({0}, []),
            "active_activity_acct0": activity_count({0}, h_rt_1),
            "active_activity_whole": activity_count({0, 1}, h_rt_1),
        },
    )

    h_rt_5 = [
        ExchangeEvent(0, 1, f"f{k}") if i == 0 else ExchangeEvent(1, 0, f"b{k}")
        for k in range(5)
        for i in range(2)
    ]
    add(
        "F09_balanced_round_trip_k5",
        "conservation_and_ends",
        "[Calculated]",
        {"accounts": 2, "cycles_k": 5},
        {
            "active_balances": [net_balance(0, h_rt_5), net_balance(1, h_rt_5)],
            "active_flux_whole": subsystem_net_flux({0, 1}, h_rt_5),
            "active_activity_acct0": activity_count({0}, h_rt_5),
            "active_activity_whole": activity_count({0, 1}, h_rt_5),
        },
    )

    l1 = BalanceOnlyLedger(0, ())
    l2 = l1.post(50).post(-50)
    add(
        "F10_balance_only_ledger_countermodel",
        "conservation_and_ends",
        "[Calculated]",
        {"L1": [], "L2": [50, -50]},
        {
            "histories_distinct": l1.transactions != l2.transactions,
            "balances_equal": l1.balance == l2.balance,
            "balance_value": l1.balance,
            "linear_step_equal": l1.balance_future(lambda b: 3 * b + 7) == l2.balance_future(lambda b: 3 * b + 7),
            "quadratic_step_equal": l1.balance_future(lambda b: b * b - 2) == l2.balance_future(lambda b: b * b - 2),
        },
    )

    h_loop = [ExchangeEvent(0, 0, "loop")]
    add(
        "F11_self_loop_blindness",
        "conservation_and_ends",
        "[Calculated]",
        {"accounts": 2, "history": ["0->0"]},
        {
            "flux_empty": flux_from_ends(set(), h_loop),
            "flux_acct0": flux_from_ends({0}, h_loop),
            "flux_acct1": flux_from_ends({1}, h_loop),
            "flux_whole": flux_from_ends({0, 1}, h_loop),
            "activity_acct0": activity_count({0}, h_loop),
            "activity_whole": activity_count({0, 1}, h_loop),
        },
    )

    h_sub = [
        ExchangeEvent(0, 1, "i1"),
        ExchangeEvent(1, 0, "i2"),
        ExchangeEvent(0, 2, "x1"),
        ExchangeEvent(3, 1, "x2"),
        ExchangeEvent(1, 2, "x3"),
        ExchangeEvent(2, 3, "o1"),
    ]
    ib, xb = internal_and_crossing_counts({0, 1}, h_sub)
    ob = activity_count({0, 1}, h_sub)
    fb = flux_from_ends({0, 1}, h_sub)
    add(
        "F12_internal_and_crossing_identity",
        "conservation_and_ends",
        "[Calculated]",
        {"subsystem_B": [0, 1], "n_events": len(h_sub)},
        {
            "I_B": ib,
            "X_B": xb,
            "O_B": ob,
            "identity_2I_plus_X_eq_O": (2 * ib + xb == ob),
            "Phi_B": fb,
            "flux_matches_sum_balances": (fb == subsystem_net_flux({0, 1}, h_sub)),
            "abs_Phi_le_X": (abs(fb) <= xb),
        },
    )

    add(
        "F13_disjoint_additivity",
        "conservation_and_ends",
        "[Calculated]",
        {"B1": [0, 1], "B2": [2, 3], "n_events": len(h_sub)},
        {
            "O_B1": activity_count({0, 1}, h_sub),
            "O_B2": activity_count({2, 3}, h_sub),
            "O_union": activity_count({0, 1, 2, 3}, h_sub),
            "Phi_B1": flux_from_ends({0, 1}, h_sub),
            "Phi_B2": flux_from_ends({2, 3}, h_sub),
            "Phi_union": flux_from_ends({0, 1, 2, 3}, h_sub),
        },
    )

    g_merge = lambda a: 0 if a in (0, 1) else 1
    g_collapse = lambda b: 0
    h_coarse = map_history(g_merge, h_sub)
    add(
        "F14_coarse_graining_functor_and_laws",
        "conservation_and_ends",
        "[Calculated]",
        {"merge_map": {"0": 0, "1": 0, "2": 1, "3": 1}, "coarse_B": [0]},
        {
            "fine_O_preimage": activity_count({0, 1}, h_sub),
            "coarse_O_B": activity_count({0}, h_coarse),
            "fine_Phi_preimage": flux_from_ends({0, 1}, h_sub),
            "coarse_Phi_B": flux_from_ends({0}, h_coarse),
            "coarse_self_loops_in_0": sum(1 for e in h_coarse if e.src == 0 and e.dst == 0),
            "identity_law_holds": (map_history(lambda a: a, h_sub) == h_sub),
            "composition_law_holds": (
                map_history(g_collapse, map_history(g_merge, h_sub))
                == map_history(lambda a: g_collapse(g_merge(a)), h_sub)
            ),
        },
    )

    h_merged_pair = map_history(lambda _: 0, [ExchangeEvent(0, 1, "pair")])
    add(
        "F15_merged_pair_becomes_preserved_loop",
        "conservation_and_ends",
        "[Calculated]",
        {"event": "0->1", "merge_map": {"0": 0, "1": 0}},
        {
            "is_self_loop": (h_merged_pair[0].src == h_merged_pair[0].dst == 0),
            "coarse_activity": activity_count({0}, h_merged_pair),
            "coarse_flux": flux_from_ends({0}, h_merged_pair),
        },
    )

    h_before = [ExchangeEvent(0, 1, "b1"), ExchangeEvent(1, 2, "b2")]
    h_silent = [ExchangeEvent(2, 3, "s1"), ExchangeEvent(3, 2, "s2")]
    add(
        "F16_non_erasing_append_and_inactive_epoch",
        "conservation_and_ends",
        "[Calculated]",
        {"B": [0, 1], "before_len": len(h_before), "inactive_len": len(h_silent)},
        {
            "O_before": activity_count({0, 1}, h_before),
            "O_after": activity_count({0, 1}, h_before + h_silent),
            "Phi_before": flux_from_ends({0, 1}, h_before),
            "Phi_after": flux_from_ends({0, 1}, h_before + h_silent),
            "prior_ends_preserved": incident_event_ends({0, 1}, h_before).issubset(
                incident_event_ends({0, 1}, h_before + h_silent)
            ),
        },
    )

    add(
        "F17_trace_invariance_of_subsystem_ends",
        "conservation_and_ends",
        "[Calculated]",
        {"B": [0, 1], "h1": "pqr", "h2": "qpr"},
        {
            "O_h1": activity_count({0, 1}, [p, q, r]),
            "O_h2": activity_count({0, 1}, [q, p, r]),
            "Phi_h1": flux_from_ends({0, 1}, [p, q, r]),
            "Phi_h2": flux_from_ends({0, 1}, [q, p, r]),
        },
    )

    g_merge_02 = lambda a: 0 if a in (0, 2) else a
    gh_a = map_history(g_merge_02, h_a)
    gh_b = map_history(g_merge_02, h_b)
    add(
        "F18_coarse_graining_breaks_trace_equivalence",
        "conservation_and_ends",
        "[Calculated]",
        {"merge_map": {"0": 0, "1": 1, "2": 0, "3": 3}, "h1": "e1 e2", "h2": "e2 e1"},
        {
            "fine_trace_equivalent": are_trace_equivalent(h_a, h_b),
            "coarse_trace_equivalent": are_trace_equivalent(gh_a, gh_b),
            "coarse_local_0_h1": [e.label for e in local_proper_history(0, gh_a)],
            "coarse_local_0_h2": [e.label for e in local_proper_history(0, gh_b)],
        },
    )

    ev_a = ExchangeEvent(0, 2, "x", "I")
    ev_b = ExchangeEvent(1, 2, "x", "I")
    add(
        "F19_coarse_graining_non_injective_on_events",
        "conservation_and_ends",
        "[Calculated]",
        {"ev_a": "0->2", "ev_b": "1->2", "merge_map": {"0": 0, "1": 0, "2": 1}},
        {
            "fine_events_distinct": (ev_a != ev_b),
            "coarse_images_equal": (map_history(g_merge, [ev_a]) == map_history(g_merge, [ev_b])),
        },
    )

    # == Category 3: Zero-erasure unitary evolution & projection (5 fixtures) ==
    seq_keys = ["H", "S", "R30", "X", "Ugen"]
    u_pair = compose_pair_unitary(seq_keys)
    u_pair_rev = reverse_inverse_pair_unitary(seq_keys)
    v0 = np.array([0.6 + 0.2j, -0.3 + 0.7j], dtype=np.complex128)
    v1 = u_pair @ v0
    v_back = u_pair_rev @ v1
    add(
        "F20_pair_unitary_composition_and_reverse_inverse",
        "zero_erasure",
        "[Calculated]",
        {"op_sequence": seq_keys},
        {
            "left_inverse_err": float(np.linalg.norm(u_pair_rev @ u_pair - np.eye(2))),
            "right_inverse_err": float(np.linalg.norm(u_pair @ u_pair_rev - np.eye(2))),
            "norm_sq_before": float(np.vdot(v0, v0).real),
            "norm_sq_after": float(np.vdot(v1, v1).real),
            "norm_sq_diff": float(abs(np.vdot(v1, v1).real - np.vdot(v0, v0).real)),
            "state_recovery_err": float(np.linalg.norm(v_back - v0)),
        },
    )

    h_u4 = [
        ExchangeEvent(0, 1, "u1", "H"),
        ExchangeEvent(2, 3, "u2", "R30"),
        ExchangeEvent(1, 2, "u3", "Ugen"),
        ExchangeEvent(0, 3, "u4", "S"),
        ExchangeEvent(1, 3, "u5", "X"),
    ]
    u4 = compose_global_unitary(4, h_u4)
    u4_rev = reverse_inverse_global_unitary(4, h_u4)
    rev_check = verify_ledger_and_operator_reversal(4, h_u4)
    psi0 = np.array([1.0, 2.0j, -0.5 + 0.5j, 0.25], dtype=np.complex128)
    psi1 = u4 @ psi0
    add(
        "F21_global_unitary_4_accounts",
        "zero_erasure",
        "[Calculated]",
        {"accounts": 4, "n_events": len(h_u4)},
        {
            "unitarity_err": float(np.linalg.norm(u4_rev @ u4 - np.eye(4))),
            "det_modulus": float(abs(np.linalg.det(u4))),
            "norm_sq_before": float(np.vdot(psi0, psi0).real),
            "norm_sq_after": float(np.vdot(psi1, psi1).real),
            "norm_sq_diff": float(abs(np.vdot(psi1, psi1).real - np.vdot(psi0, psi0).real)),
            **rev_check,
        },
    )

    domain = [(0, 0), (0, 1), (1, 0), (1, 1)]
    x0_in = (0, 0)
    x1_in = (1, 0)
    images = [swap_reset_bijection(x) for x in domain]
    y0 = swap_reset_bijection(x0_in)
    y1 = swap_reset_bijection(x1_in)
    add(
        "F22_swap_reset_projection_no_erasure",
        "zero_erasure",
        "[Calculated]",
        {"domain": domain, "x0": list(x0_in), "x1": list(x1_in)},
        {
            "is_bijection": (len(set(images)) == len(domain)),
            "is_involution": all(swap_reset_bijection(swap_reset_bijection(x)) == x for x in domain),
            "initial_system_distinct": (x0_in[0] != x1_in[0]),
            "image_x0": list(y0),
            "image_x1": list(y1),
            "final_system_reset_to_zero": (y0[0] == 0 and y1[0] == 0),
            "final_environment_distinct": (y0[1] != y1[1]),
        },
    )

    probs = [0.40, 0.25, 0.15, 0.10, 0.05, 0.03, 0.015, 0.005]
    perm_probs = [probs[i] for i in [3, 7, 0, 5, 2, 6, 1, 4]]
    add(
        "F23_fine_grained_shannon_invariance",
        "zero_erasure",
        "[Calculated]",
        {"n_microstates": 8},
        {
            "S_before": shannon_entropy(probs),
            "S_after": shannon_entropy(perm_probs),
            "abs_diff": abs(shannon_entropy(probs) - shannon_entropy(perm_probs)),
        },
    )

    rho0 = np.diag([0.5, 0.3, 0.15, 0.05]).astype(np.complex128)
    rho1 = u4 @ rho0 @ u4.conj().T
    add(
        "F24_von_neumann_entropy_invariance",
        "zero_erasure",
        "[Calculated]",
        {"eigenvalues": [0.5, 0.3, 0.15, 0.05]},
        {
            "S_vN_before": von_neumann_entropy(rho0),
            "S_vN_after": von_neumann_entropy(rho1),
            "abs_diff": abs(von_neumann_entropy(rho0) - von_neumann_entropy(rho1)),
        },
    )

    # == Category 4: Combinatorial reservoir counting & quotients (18 fixtures) ==
    add(
        "F25_zero_excitation_binary_N50",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "N": 50, "E": 0},
        {"omega": binary_microstates(50, 0), "entropy": binary_entropy(50, 0)},
    )

    add(
        "F26_zero_excitation_einstein_N40",
        "discrete_thermo",
        "[Calculated]",
        {"model": "einstein", "N": 40, "E": 0},
        {"omega": einstein_microstates(40, 0), "entropy": einstein_entropy(40, 0)},
    )

    add(
        "F27_strict_positivity_binary_N50_E1",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "N": 50, "E": 1},
        {"omega": binary_microstates(50, 1), "entropy": binary_entropy(50, 1)},
    )

    add(
        "F28_strict_positivity_einstein_N40_E1",
        "discrete_thermo",
        "[Calculated]",
        {"model": "einstein", "N": 40, "E": 1},
        {"omega": einstein_microstates(40, 1), "entropy": einstein_entropy(40, 1)},
    )

    r_b10 = binary_growth_ratio(50, 10)
    add(
        "F29_growth_ratio_binary_N50_E10",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "N": 50, "E": 10},
        {
            "ratio_num": r_b10.numerator,
            "ratio_den": r_b10.denominator,
            "beta_plus": binary_coldness_plus(50, 10),
        },
    )

    r_b35 = binary_growth_ratio(50, 35)
    add(
        "F30_negative_coldness_binary_N50_E35",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "N": 50, "E": 35},
        {
            "ratio_num": r_b35.numerator,
            "ratio_den": r_b35.denominator,
            "beta_plus": binary_coldness_plus(50, 35),
            "beta_minus": binary_coldness_minus(50, 35),
            "is_strictly_inverted": binary_is_strictly_inverted(50, 35),
        },
    )

    add(
        "F30b_binary_inversion_boundaries_and_partner_cex",
        "discrete_thermo",
        "[Calculated]",
        {"N_range": [1, 12], "partner_cex": {"NA": 4, "EA": 3, "NB": 2, "EB": 1}},
        verify_binary_inversion_boundaries(),
    )

    hf_b_40_10 = binary_heat_flow_ratio(50, 50, 40, 10)
    add(
        "F31_multiplicity_ratio_binary_40_10",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "NA": 50, "NB": 50, "EA": 40, "EB": 10},
        {
            "ratio_num": hf_b_40_10.numerator,
            "ratio_den": hf_b_40_10.denominator,
            "beta_minus_A": binary_coldness_minus(50, 40),
            "beta_plus_B": binary_coldness_plus(50, 10),
            "delta_S": math.log(hf_b_40_10.numerator) - math.log(hf_b_40_10.denominator),
            "increases_multiplicity": (hf_b_40_10 > 1),
        },
    )

    hf_b_30_20 = binary_heat_flow_ratio(50, 50, 30, 20)
    add(
        "F32_multiplicity_ratio_binary_30_20",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "NA": 50, "NB": 50, "EA": 30, "EB": 20},
        {
            "ratio_num": hf_b_30_20.numerator,
            "ratio_den": hf_b_30_20.denominator,
            "beta_minus_A": binary_coldness_minus(50, 30),
            "beta_plus_B": binary_coldness_plus(50, 20),
            "delta_S": math.log(hf_b_30_20.numerator) - math.log(hf_b_30_20.denominator),
            "increases_multiplicity": (hf_b_30_20 > 1),
        },
    )

    hf_b_cold_to_hot = binary_heat_flow_ratio(50, 50, 10, 40)
    add(
        "F33_multiplicity_ratio_binary_10_40_rejected",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "NA": 50, "NB": 50, "EA": 10, "EB": 40},
        {
            "ratio_num": hf_b_cold_to_hot.numerator,
            "ratio_den": hf_b_cold_to_hot.denominator,
            "delta_S": math.log(hf_b_cold_to_hot.numerator) - math.log(hf_b_cold_to_hot.denominator),
            "increases_multiplicity": (hf_b_cold_to_hot > 1),
        },
    )

    b_peak_50 = binary_exact_peak(50, 50, 50)
    hf_b_peak_step = binary_heat_flow_ratio(50, 50, 25, 25)
    add(
        "F34_binary_exact_mode_and_vandermonde_N50",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "NA": 50, "NB": 50, "U": 50},
        {
            "peaks": b_peak_50["peaks"],
            "is_tie": b_peak_50["is_tie"],
            "peak_omega_str": str(b_peak_50["peak_omega"]),
            "total_omega_str": str(b_peak_50["total_omega"]),
            "peak_entropy": b_peak_50["peak_entropy"],
            "step_away_ratio_num": hf_b_peak_step.numerator,
            "step_away_ratio_den": hf_b_peak_step.denominator,
        },
    )

    b_tie = binary_exact_peak(10, 10, 9)
    hf_tie = binary_heat_flow_ratio(10, 10, 5, 4)
    add(
        "F35_binary_exact_tied_mode_N10_U9",
        "discrete_thermo",
        "[Calculated]",
        {"model": "binary", "NA": 10, "NB": 10, "U": 9},
        {
            "peaks": b_tie["peaks"],
            "is_tie": b_tie["is_tie"],
            "ratio_5_to_4_num": hf_tie.numerator,
            "ratio_5_to_4_den": hf_tie.denominator,
        },
    )

    hf_e_50_10 = einstein_heat_flow_ratio(20, 40, 50, 10)
    add(
        "F36_multiplicity_ratio_einstein_50_10",
        "discrete_thermo",
        "[Calculated]",
        {"model": "einstein", "NA": 20, "NB": 40, "EA": 50, "EB": 10},
        {
            "ratio_num": hf_e_50_10.numerator,
            "ratio_den": hf_e_50_10.denominator,
            "beta_minus_A": einstein_coldness_minus(20, 50),
            "beta_plus_B": einstein_coldness_plus(40, 10),
            "delta_S": math.log(hf_e_50_10.numerator) - math.log(hf_e_50_10.denominator),
            "increases_multiplicity": (hf_e_50_10 > 1),
        },
    )

    hf_e_20_40 = einstein_heat_flow_ratio(20, 40, 20, 40)
    add(
        "F37_einstein_mode_shift_at_mean_20_40",
        "discrete_thermo",
        "[Calculated]",
        {"model": "einstein", "NA": 20, "NB": 40, "EA": 20, "EB": 40},
        {
            "ratio_num": hf_e_20_40.numerator,
            "ratio_den": hf_e_20_40.denominator,
            "beta_minus_A": einstein_coldness_minus(20, 20),
            "beta_plus_B": einstein_coldness_plus(40, 40),
            "delta_S": math.log(hf_e_20_40.numerator) - math.log(hf_e_20_40.denominator),
            "increases_multiplicity": (hf_e_20_40 > 1),
        },
    )

    e_peak = einstein_exact_peak(20, 40, 60)
    hf_e_19_41 = einstein_heat_flow_ratio(20, 40, 19, 41)
    add(
        "F38_einstein_exact_mode_mean_and_min_20_40_60",
        "discrete_thermo",
        "[Calculated]",
        {"model": "einstein", "NA": 20, "NB": 40, "U": 60},
        {
            "peaks": e_peak["peaks"],
            "is_tie": e_peak["is_tie"],
            "exact_mean_float": e_peak["exact_mean_float"],
            "min_ea": e_peak["min_ea"],
            "min_omega_str": e_peak["min_omega_str"],
            "min_entropy": e_peak["min_entropy"],
            "peak_omega_str": e_peak["peak_omega_str"],
            "total_omega_str": e_peak["total_omega_str"],
            "peak_entropy": e_peak["peak_entropy"],
            "step_19_to_18_num": hf_e_19_41.numerator,
            "step_19_to_18_den": hf_e_19_41.denominator,
        },
    )

    qgrid = verify_count_quotients_grid()
    add(
        "F39_independent_count_quotients_grid",
        "discrete_thermo",
        "[Calculated]",
        {"binary_cases": 4, "einstein_cases": 3},
        qgrid,
    )

    e_nc = einstein_fixed_n_nonconcentration(u_val=1000, delta=0.2)
    e_var = verify_einstein_symmetric_variance()
    e_nc.update(e_var)
    add(
        "F40_einstein_fixed_N2_nonconcentration_U1000",
        "discrete_thermo",
        "[Calculated]",
        {"N_A": 2, "N_B": 2, "U": 1000, "delta": 0.2},
        e_nc,
    )

    e_asym = einstein_asymmetric_nonconcentration(n_a=2, n_b=4, u_val=1000, delta=0.2)
    add(
        "F40b_einstein_asymmetric_beta24_U1000",
        "discrete_thermo",
        "[Calculated]",
        {"N_A": 2, "N_B": 4, "U": 1000, "delta": 0.2},
        e_asym,
    )

    # == Category 5: Scaling, Exact Macrostate Chain, Recurrence, & Equilibrium Checks (16 fixtures) ==
    for idx, n_val in enumerate([4, 10, 20, 50, 100, 200], start=41):
        sc = binary_scaling_summary(n_val, delta=0.2)
        add(
            f"F{idx:02d}_scaling_N{n_val}",
            "irreversibility_scaling",
            "[Calculated]",
            {"N": n_val, "U": n_val, "delta": 0.2},
            sc,
        )

    g100 = landau_g(100)
    add(
        "F47_landau_permutation_order_g100",
        "mixing_and_recurrence",
        "[Calculated]",
        {"n_cells_total": 100},
        {
            "landau_g_100": g100,
            "min_recurrence_freq": 1.0 / g100,
        },
    )

    chain_50_400 = exact_swap_chain_distribution(n_each=50, n_steps=400, start_ea=50, delta=0.2)
    add(
        "F48_exact_macrostate_chain_N50_T400",
        "mixing_and_recurrence",
        "[Calculated]",
        {"N": 50, "steps": 400, "start_ea": 50, "delta": 0.2},
        chain_50_400,
    )

    chain_50_inter = exact_swap_chain_distribution(n_each=50, n_steps=400, start_ea=40, delta=0.2)
    add(
        "F49_exact_macrostate_chain_N50_T400_start40",
        "mixing_and_recurrence",
        "[Calculated]",
        {"N": 50, "steps": 400, "start_ea": 40, "delta": 0.2},
        chain_50_inter,
    )

    pos_temp_chain = general_binary_swap_chain(n_a=50, n_b=50, total_u=20, n_steps=400, start_ea=18)
    add(
        "F49b_positive_temperature_binary_chain_N50_U20_T400",
        "mixing_and_recurrence",
        "[Calculated]",
        {"N_A": 50, "N_B": 50, "U": 20, "steps": 400, "start_ea": 18},
        pos_temp_chain,
    )

    add(
        "F49c_unequal_binary_chains_and_pos_temp_checks",
        "mixing_and_recurrence",
        "[Calculated]",
        {"unequal_cases": [[30, 50, 20], [2, 20, 10]], "pos_temp_checks": [[50, 20], [50, 40], [3, 1]]},
        verify_unequal_chains_and_pos_temp(),
    )

    # Counterexamples to unqualified "requires" and "yields" + fixed-bijection TV floors
    cex = verify_drift_counterexamples()
    floors = verify_fixed_bijection_tv_floors(n_each=50, start_k=40)
    cex.update({f"floor_{k}": v for k, v in floors.items()})
    add(
        "F50_drift_direction_counterexamples_N10_and_N4",
        "equilibrium_invariance",
        "[Calculated]",
        {"N_above_eq": 10, "N_below_eq": 4, "N_floor": 50},
        cex,
    )

    traj_res = run_trajectory_experiment(n_each=50, n_steps=400, n_ensemble=200)
    add(
        "F51_reversible_trajectory_min_and_inter_N50",
        "equilibrium_invariance",
        "[Calculated]",
        {"N": 50, "steps": 400, "schedule_seed": 20261223, "ensemble_seed": 20261224},
        {
            "min_s_start": traj_res["min_s_start"],
            "min_s_final": traj_res["min_s_final"],
            "min_ea_final": traj_res["min_ea_final"],
            "min_delta_s": traj_res["min_delta_s"],
            "s_peak_exact": traj_res["s_peak_exact"],
            "reverse_bit_errors": traj_res["reverse_bit_errors"],
            "inter_s_start": traj_res["inter_s_start"],
            "inter_s_final": traj_res["inter_s_final"],
            "inter_mean_delta_s": traj_res["inter_mean_delta_s"],
            "inter_se_delta_s": traj_res["inter_se_delta_s"],
        },
    )

    add(
        "F52_equilibrium_controls_N50",
        "equilibrium_invariance",
        "[Calculated]",
        {"N": 50, "steps": 400, "n_ensemble": 200, "ensemble_seed": 20261224},
        {
            "peak_s_start": traj_res["peak_s_start"],
            "peak_s_final": traj_res["peak_s_final"],
            "peak_mean_delta_s": traj_res["peak_mean_delta_s"],
            "peak_max_delta_s": traj_res["peak_max_delta_s"],
            "unif_s_start": traj_res["unif_s_start"],
            "unif_s_final": traj_res["unif_s_final"],
            "unif_mean_delta_s": traj_res["unif_mean_delta_s"],
            "unif_se_delta_s": traj_res["unif_se_delta_s"],
        },
    )

    bl_res = run_random_swap_ensemble(n_each=50, n_steps=400, n_schedules=200)
    add(
        "F53_random_swap_ensemble_N50",
        "mixing_and_recurrence",
        "[Calculated]",
        {"N": 50, "steps": 400, "n_schedules": 200, "base_seed": 20261230},
        bl_res,
    )

    exh = run_exhaustive_equilibrium_check(n_each=4, n_steps=20, seed=20261225)
    add(
        "F54_exhaustive_equilibrium_check_N4",
        "equilibrium_invariance",
        "[Calculated]",
        {"N": 4, "steps": 20, "seed": 20261225},
        exh,
    )

    assert len(fixtures) == 58
    return fixtures
