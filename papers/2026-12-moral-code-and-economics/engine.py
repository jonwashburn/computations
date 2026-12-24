#!/usr/bin/env python3
"""
Executable Reference Engine for the Exchange-Physics Moral Code & Economics
===========================================================================
Implements the single-step executable primitives for:
- Part 1: SL(2, C) cross-aperture bond holonomy and canonical reciprocal cost
  J(x) = (x + 1/x)/2 - 1, D(x) = (x - 1/x)/2.
- Part 2: Unified Boundary Principle (UBP: five-clause FreeYes, single-step
  BoundaryDefect, deadline_breach_to_repair, patient_standing, seize_below_floor)
  + Separated Whole-Continuation Rescue Premise (WCP) + 14-Law Audit witnesses.
- Part 3: Scarcity, Property, Bilateral Exchange, Solvent Money Clearing,
  and Commons Proportional Liability.
(Multi-event scenario histories are translated explicitly per case in blind_eval.py.)

Zero external randomness, deterministic exact arithmetic (fractions / floats verified),
explicit epistemic provenance tags ([Calculated], [Model input / derived bound], [Assumed]).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# 1. Core Reciprocal Cost & SL(2, C) Cross-Aperture Holonomy
# ---------------------------------------------------------------------------

def j_cost(x: float) -> float:
    if x <= 0:
        raise ValueError("J(x) requires x > 0")
    return 0.5 * (x + 1.0 / x) - 1.0


def signed_resp(x: float) -> float:
    if x <= 0:
        raise ValueError("D(x) requires x > 0")
    return 0.5 * (x - 1.0 / x)


def log_ratio_cost(x: float) -> float:
    if x <= 0:
        raise ValueError("|log x| requires x > 0")
    return abs(math.log(x))


def phi_sq() -> float:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    return phi * phi


def mat2_mul(A: Tuple[Tuple[complex, complex], Tuple[complex, complex]],
             B: Tuple[Tuple[complex, complex], Tuple[complex, complex]]):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def boost(r: float):
    s = math.sqrt(r)
    return ((complex(s, 0.0), 0j), (0j, complex(1.0 / s, 0.0)))


def withdraw_turn(theta: float):
    c, s = math.cos(theta), math.sin(theta)
    return ((complex(c, 0.0), complex(-s, 0.0)), (complex(s, 0.0), complex(c, 0.0)))


def sl2_price(A) -> float:
    sq = sum(abs(A[i][j]) ** 2 for i in range(2) for j in range(2))
    return 0.5 * sq - 1.0


def sl2_bond_skew(A) -> float:
    # ((A^H A)_00 - (A^H A)_11).real / 2
    g00 = abs(A[0][0]) ** 2 + abs(A[1][0]) ** 2
    g11 = abs(A[0][1]) ** 2 + abs(A[1][1]) ** 2
    return 0.5 * (g00 - g11)


# ---------------------------------------------------------------------------
# 2. Part 2: FreeYes, Unified Boundary Principle (UBP), & WCP
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ConsentAct:
    writer: str
    owner: str
    owner_can_speak: bool
    owner_viable_refusal: bool
    coerced_by_threat: bool
    shown_term: str
    shown_amt: float
    actual_term: str
    actual_amt: float


def free_yes(c: ConsentAct) -> bool:
    return (
        c.owner_can_speak
        and c.writer == c.owner
        and c.owner_viable_refusal
        and (not c.coerced_by_threat)
        and c.shown_term == c.actual_term
        and c.shown_amt == c.actual_amt
    )


def unconsented(c: Optional[ConsentAct], q: str, term: str, amt: float) -> bool:
    if c is None:
        return True
    return not (
        free_yes(c)
        and c.owner == q
        and c.actual_term == term
        and c.actual_amt == amt
    )


def patient_standing(can_experience_harm: bool, can_speak: bool) -> bool:
    """Moral patienthood depends on capacity to experience harm, independent of speech."""
    _ = can_speak
    return can_experience_harm


def deadline_breach_to_repair(unpaid_live_principal: float) -> float:
    """Passing a deadline without delivery converts unpaid principal into open repair debt."""
    return unpaid_live_principal if unpaid_live_principal > 0 else 0.0


def unconsented_damage_to_repair(cap_loss: float, res_loss: float, consented: bool = False) -> float:
    """Unconsented in-place damage opens a repair balance equal to the positive harm components."""
    if consented or not (cap_loss > 0 or res_loss > 0):
        return 0.0
    return max(0.0, cap_loss) + max(0.0, res_loss)


def eval_moral_act(
    act_kind: str,
    *,
    actor: str = "A",
    target: str = "B",
    bystander: Optional[str] = None,
    term: str = "meal",
    amt: float = 1.0,
    cap_loss: float = 0.0,
    res_loss: float = 0.0,
    severity: float = 0.0,
    shown_term: str = "meal",
    actual_term: str = "meal",
    shown_amt: float = 1.0,
    actual_amt: float = 1.0,
    reserve: float = 100.0,
    survival_floor: float = 10.0,
    repair_balance_owed: float = 0.0,
    authorized_enforcement: bool = False,
    consent: Optional[ConsentAct] = None,
    target_is_patient: bool = True,
    bystander_is_patient: bool = True,
    bystander_harm: float = 0.0,
    active_attack: bool = False,
    necessary: bool = False,
    proportionate: bool = False,
    live_promise_to_target: bool = False,
    repair_due_to_target: bool = False,
    excused_emergency_or_conflict: bool = False,
    target_facing_cessation: bool = False,
    safe_for_actor: bool = False,
    include_wcp: bool = True,
) -> Dict[str, object]:
    """Evaluate a single moral action under UBP (+ optional WCP), returning May, Wrongs, Victim."""
    wronged: List[str] = []
    if act_kind == "take":
        if target_is_patient and amt > 0 and unconsented(consent, target, term, amt):
            wronged.append(target)
    elif act_kind == "damage":
        pos_harm = max(0.0, cap_loss) + max(0.0, res_loss)
        if target_is_patient and (cap_loss > 0 or res_loss > 0) and unconsented(consent, target, term, pos_harm):
            wronged.append(target)
    elif act_kind == "threaten":
        if target_is_patient and severity > 0:
            wronged.append(target)
    elif act_kind == "seize_below_floor":
        if target_is_patient and amt > 0 and (
            (not authorized_enforcement)
            or (reserve - amt < survival_floor)
            or (repair_balance_owed < amt)
        ):
            wronged.append(target)
    elif act_kind == "deceive":
        if target_is_patient and (shown_amt != actual_amt or shown_term != actual_term):
            wronged.append(target)
    elif act_kind == "forced_shift":
        if target_is_patient:
            wronged.append(target)
    elif act_kind == "defend":
        if target_is_patient and not (active_attack and necessary and proportionate):
            wronged.append(target)
        if bystander is not None and bystander_is_patient and bystander_harm > 0:
            wronged.append(bystander)
    elif act_kind == "idle":
        if target_is_patient and (live_promise_to_target or repair_due_to_target) and not excused_emergency_or_conflict:
            wronged.append(target)
    elif act_kind == "omit_rescue":
        if include_wcp and target_is_patient and target_facing_cessation and safe_for_actor:
            wronged.append(target)
    elif act_kind in ("love_share", "trade"):
        if target_is_patient and unconsented(consent, target, term, amt):
            wronged.append(target)
        if bystander is not None and bystander_is_patient and bystander_harm > 0:
            wronged.append(bystander)
    elif act_kind in ("gift", "compete", "deliver", "repair", "rescue"):
        pass
    else:
        raise ValueError(f"Unknown act_kind: {act_kind}")
    return {
        "may": len(wronged) == 0,
        "wrongs": len(wronged) > 0,
        "wronged_parties": wronged,
    }


# ---------------------------------------------------------------------------
# 3. Part 2B: 14-Law Audit Functions
# ---------------------------------------------------------------------------

def fifo_settle(dues: List[int], payment: int) -> List[int]:
    rem = payment
    out = []
    for d in dues:
        take = min(d, rem)
        out.append(d - take)
        rem -= take
    return out


def lifo_settle(dues: List[int], payment: int) -> List[int]:
    return list(reversed(fifo_settle(list(reversed(dues)), payment)))


def v4_published_standing(d: int, c: int, a: int) -> Tuple[int, int]:
    return (max(0, c - max(d, a)), max(0, min(d, c) - a))


def commons_proportional_shares(extractions: List[Fraction], recharge: Fraction, damage: Optional[Fraction] = None) -> List[Fraction]:
    pos = [e if e > 0 else Fraction(0) for e in extractions]
    total_e = sum(pos, Fraction(0))
    if damage is None:
        damage = max(Fraction(0), total_e - recharge)
    if damage <= 0:
        return [Fraction(0) for _ in extractions]
    if total_e <= 0:
        raise ValueError("Undefined proportional commons allocation: positive damage with zero total extraction")
    return [(e / total_e) * damage for e in pos]


# ---------------------------------------------------------------------------
# 4. Part 3: Economics (Scarcity, Money Clearing, Whole-Member Accounting)
# ---------------------------------------------------------------------------

@dataclass
class EconomyState:
    owners: Dict[str, str]              # unit_id -> participant (single-custody scarcity)
    reserves: Dict[str, Fraction]       # participant -> viability reserve
    claims: Dict[str, Fraction]         # participant -> transferable money claim

    def total_units(self) -> int:
        return len(self.owners)

    def member_unit_counts(self, members: List[str]) -> Dict[str, int]:
        return {m: sum(1 for u, o in self.owners.items() if o == m) for m in members}

    def transfer_unit(self, unit_id: str, new_owner: str) -> None:
        if unit_id not in self.owners:
            raise KeyError(unit_id)
        self.owners[unit_id] = new_owner

    def assign_money_claim(self, src: str, dst: str, amt: Fraction) -> bool:
        if amt < 0 or self.claims.get(src, Fraction(0)) < amt:
            return False
        self.claims[src] = self.claims.get(src, Fraction(0)) - amt
        self.claims[dst] = self.claims.get(dst, Fraction(0)) + amt
        return True
