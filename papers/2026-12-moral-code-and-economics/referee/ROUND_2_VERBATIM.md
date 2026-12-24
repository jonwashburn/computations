# Verbatim Independent Clean-Room Referee Report (Round 2)

# Round 2 clean-room verdict: HOLD

The remediation fixes several important defects, but **three P0 findings remain**. The bundle reproduces its reported numbers. It does not yet establish the full scientific claims attached to them.

I audited only the supplied directory. No files were modified.

## Verification results

| Check | Result |
|---|---|
| SHA-256 manifest | **PASS** — 20/20 files |
| Separate blind-bank checksum | **PASS** |
| Five mutation test groups | **PASS** in memory |
| Reversed aquifer tuple rejected | **PASS** |
| Corrupted UBP-only score rejected | **PASS** for prescribed mutation |
| Flipped BT14 prediction rejected | **PASS** |
| Actual three-manuscript checker | **PASS** |
| Recomputed website fixtures | **PASS** — byte-identical |
| All 30 published scorecard rows | **PASS** |
| Additional adversarial manuscript mutations | **FAIL** |

The exact mutation command exited at temporary-directory creation because the environment is read-only. I reran all five original test functions with in-memory file storage, preserving their assertions and checker logic. All passed. The full filesystem-based reproduction command remains unverified.

## P0 — Release blockers

### P0.1 — The blind evaluator computes scores live but hardcodes substantive case inputs

`verification_suite/blind_eval.py:20–179`

The aggregate scores and miss lists are genuinely calculated. I reproduced:

| Configuration | Misses | Exact matches |
|---|---|---:|
| UBP + WCP | BT14 | 29/30 |
| UBP alone | BT14, BT17 | 28/30 |

However, each case ID selects a handwritten implementation. Several supply the very conclusion under evaluation.

- **BT07 and BT22** supply `repair_due_to_target=True`.
- **BT23** supplies `target_is_patient=True` when patienthood is the question.
- **BT30** supplies the extraction vector directly.

I erased every scenario and structural explanation in memory. **Every prediction remained unchanged.** Changing an expected verdict did change the scores.

The bundle establishes reproducible scoring of manually encoded cases. It does not establish independent blind inference from the supplied scenarios. The checksum also cannot establish when the evaluator was frozen relative to opening the bank.

### P0.2 — The five-law separation contains an explicit counterexample to its own interface

`supplement.tex:27–62, 106`

The impersonal law permits closure by anyone’s release while denying directed owing and wronging.

Take one open promise without emergency or repair debt. The impersonal law forbids idling. Append the promisee’s release. Idling becomes permitted despite there having been no directed obligation.

**That violates M3 directly.** Bystander closure also conflicts with M6. Consequently, this law cannot serve as the stated witness for the five-law separation or the strict-weakness argument.

Additional incompleteness remains:

- `CountsFor` is never fully defined for the directed law.
- Several six-tuple components are omitted.
- M5 lacks a precise mathematical condition.
- The inclusive-permissive construction asserts interface satisfaction without establishing every clause.

### P0.3 — The core theorem exceeds the supplement’s proof

`main.tex:60–62`; `supplement.tex:89–106`

The five-step reduction works on the stated **single-open-bond, no-repair, no-emergency** domain.

It does not establish the advertised general equivalence across arbitrary histories. With two open bonds, releasing one need not restore permission to idle. Step 3 then fails, and M3 cannot establish the individual obligation by that argument.

The global incomparability paragraph supplies only one direction of separation. Its other proposed witness is defective as described above.

The core theorem must be narrowed or the missing results proved.

## P1 — Material corrections required

### P1.1 — The rendered film contradicts the corrected storyboard

I inspected the actual MP4 across all seven movements.

| Timestamp | Rendered problem |
|---|---|
| 00:32 | “Only her free release closes the bond.” |
| 01:03 | Generic breach conversion, without the exact unpaid-principal rule |
| 01:12 | “Overdraw Damage = 4” conflates physical overdraw with damage |
| 01:22 | Delivery correctly closes the bond, contradicting the earlier caption |

The MP4 has no audio stream. The optional narration cannot correct its displayed wording.

### P1.2 — Closure language remains inconsistent

- **Core:** Correct in Definition 1.
- **Website:** Correct in the stated input.
- **Economics:** Correct in the forward-contract proposition, but the opening UBP omits exact-amount qualification.
- **Supplement:** Allows revocable withdrawal to close `ELive` without reconciling that exception with the bond dynamics.
- **Film:** Fails as described above.

The five-piece consistency requirement remains open.

### P1.3 — The reference engine contradicts an explicit manuscript claim

`main.tex:72`; `engine.py:153–155`

The manuscript says capability and resource losses are checked independently so negative offsets cannot conceal harm.

The implementation adds them together.

I tested `cap_loss=1, res_loss=-1`. The engine returned permission and no wronged party.

The engine also accepts slightly unequal consent amounts through a `1e-12` tolerance despite the exact-amount specification.

### P1.4 — The checker still accepts corrupted manuscripts

The prescribed three adversarial tests pass. Additional mutations against the actual manuscripts exposed substantial gaps.

| Deliberate corruption | Checker |
|---|---|
| Abstract alone changed from 28/30 to 17/30 | Accepted |
| Core results alone changed from 29/30 to 14/30 | Accepted |
| BT23 predicted verdict reversed | Accepted |
| Economics gross base changed from 14 to 4 | Accepted |
| Shapley allocation reversed | Accepted |
| Supplement `0.5000` changed to `0x5000` | Accepted |

`check_paper.py:42–73` searches for matching occurrences, allowing correct duplicates to conceal contradictory statements. Only BT14 receives a dedicated row check.

### P1.5 — Misses-first ordering remains incomplete

The supplement and website pass. The abstract and core still present the UBP-only result as **28 out of 30 (2 misses)**. The checker explicitly requires that ordering at line 45.

### P1.6 — Several claimed derivations remain unsupported

The supplement does not supply the promised complete four-rival proofs or a full independence construction for WCP.

The economics paper also treats technical productivity as sufficient to establish actual foregone output without specifying the counterfactual productive use of the lent unit.

## P2 — Remaining presentation and scope issues

- **Page placement:** Definition 1 correctly includes defense and breach conversion on PDF page 1. Definition 2 begins on page 2, despite wording promising both inputs on page one.
- **Website fallback:** `index.html:211–237` silently substitutes hardcoded scores if fixture loading fails. The Python reproduction path has no equivalent aggregate-score hardcoding.
- **Provenance:** Some `[Calculated]` classifications originate in manually populated descriptions.
- **Hygiene:** No substantive theorem-prover or private AI-discovery disclosures were found in the inspected text, PDF extractions, metadata, poster or sampled film frames. Ordinary verification-suite terminology and an explicit disclaimer about mechanical proof verification remain. Absolute zero-hit certification across every video frame is unwarranted.

## Confirmed scientific fixes

The following survive independent inspection and recalculation:

- Reciprocal price \(J(\varphi^2)=0.5\) and skew \(D(\varphi^2)=\sqrt5/2\).
- Conditional proportionality proof without a continuity assumption.
- Gross aquifer allocation base \(14\), recharge \(10\), physical overdraw \(4\), and damage \(420\) in the written benchmarks.
- Proportional allocation \((240,120,60)\) and chronological allocation \((0,210,210)\).
- Shapley counterexample \((3/2,1/2)\) versus proportional \((12/7,2/7)\).
- Explicit defensive-force exception and breach conversion in Definition 1 on the rendered core PDF’s first page.

**Final disposition: HOLD.** The decisive blockers are the blind-test interpretation, the invalid competing-law witness, and the gap between the proved reduction and the advertised theorem. The numerical improvements are genuine. They do not resolve those three defects.
