# Verbatim Independent Clean-Room Referee Report (Round 4 — Astra)

# Round 4 independent clean-room verdict: **HOLD**

The bundle passes cryptographic verification, reproduces the reported numerical results, and resolves many earlier objections. **One P0 mathematical defect remains in Theorem 1.** Additional defects remain in the blind-test encodings, manuscript checker, economic derivations, and alignment between the papers and public presentations.

I audited exclusively the supplied Round-4 directory. All execution and adversarial modifications occurred in memory. No bundle files were changed.

## 1. Verification results

| Check | Round 4 result |
|---|---|
| SHA-256 manifest | **PASS — 27/27** |
| Separate blind-bank checksum | **PASS** |
| In-memory reproduction | **PASS** |
| Supplied mutation tests | **PASS — 5 groups, 12 manuscript corruptions** |
| Actual three-manuscript checker | **PASS** |
| Independently recomputed scorecard | **PASS — 30/30 printed rows agree with evaluator** |
| Additional adversarial corruptions | **FAIL** |
| Complex SU(2) and reciprocal-cost calculations | **PASS** |
| Shapley split calculation | **PASS** |
| Regenerated webpage fixtures | **PASS — byte-identical** |
| Webpage controls and offline fallback | **PASS**, with scientific scope issues |
| Both definitions on physical PDF page 1 | **PASS** |
| Film, poster and storyboard | **PARTIAL** |
| Theorem 1 on arbitrary histories | **FAIL** |

The independently recomputed blind-bank SHA-256 is:

```text
0cc612885595ffe95ec8c7ca0f6c2bb53e5aeed2969a61649ba4ab6c5dbbbed0
```

It agrees with `blind/BLIND_TEST_V1.sha256:1`, `verification_suite/SHA256SUMS:1`, and `page/fixtures.json:193`. All 27 manifest entries are distinct and correct.

I executed the reproduction entry point with in-memory filesystem substitutions and the original mutation-test source. Its generated fixtures matched the supplied file byte for byte. Persistent filesystem creation and the actual child-process launch were outside this read-only verification.

## 2. P0. Theorem 1 remains unproved on the advertised domain

**Sources:** `supplement/supplement.tex:29–55,94–115`, `core_paper/main.tex:60–62`.

### Confirmed Round-3 repairs

All 16 numbered clauses are present. The following changes are genuine.

| Requirement | Location | Finding |
|---|---|---|
| M5 physical-executability guard | Supplement:42 | Correct |
| M6 other-channel invariance, including different terms with the same promisee | Supplement:43 | Correct |
| O5 emergency stripping | Supplement:49 | Present |
| O5 Owes-guarded deadline conversion | Supplement:49 | Correct |
| O5 repair-discharge invariance of performance owing | Supplement:49 | Present |
| O6 universal physical ability to idle | Supplement:50 | Correct |
| Non-vacuous faithfulness definition | Supplement:54–56 | Present, incompletely specified |
| Forward and reverse arguments | Supplement:110–114 | Both present |

### The remaining defect

The proof at line 108 assumes that repairing every currently indebted channel produces a history with **zero outstanding repair obligations**.

O5 guarantees that repairing a particular channel clears that channel and preserves performance owing. It does not prohibit creating a repair obligation on another channel.

M6 protects performance owing across other-channel releases. It supplies no corresponding protection for repair balances.

Consequently, the common preprocessing step required by both directions of Theorem 1 does not follow from the stated interface.

### Explicit countermodel

Consider one promisor, one promisee, and two terms.

1. Before the first missed owed deadline, ordinary accepted promises generate directed obligations.
2. A missed owed deadline creates repair debt as required by O5.
3. Repairing or freely discharging an active repair on either term clears that term and opens a repair on the other term. Performance owing remains unchanged.
4. While a repair exists, new promises generate performance owing only upon reliance. Those obligations survive revocable withdrawal until delivery, release or expiry.
5. With no emergency, prohibit idling whenever any physical performance slot or repair remains open. Define directed wronging on idling exactly by L3. Permit other actions and make physical execution universally available.

This construction respects the printed guards. Once repair begins, it can never be eliminated completely. Closed-domain exclusivity consequently supplies no restriction in that part of the history space.

Two histories expose the failure:

| History following the first default | Physical performance slot | Performance owing |
|---|---:|---:|
| Accept another unrelied-on promise | Open | False |
| Accept a revocable promise, rely, then withdraw | Closed | True |

I independently enumerated a finite two-term implementation of this countermodel across **416 reachable states and 13,312 transitions**. The encoded structural, release, emergency, repair and dynamical conditions passed. Both displayed failures were reachable.

The intended conserved repair ledger may exclude this construction. That exclusion must appear among the theorem's hypotheses.

**Required correction:** Specify finite repair support, prohibition of creating unrelated repair debts during discharge, preservation of zero repair under performance releases, and preservation of physical performance slots under repair and emergency stripping. Alternatively, directly assume and justify the existence of the repair-free reduction history used in line 108.

Also specify whether releasing a channel closes every active slot with identical `(p,q,t)` or only the named amount. Lines 94 and 111 move between offer slots and entire channels without resolving this distinction.

### Additional performance-versus-repair inconsistency

`core_paper/main.tex:29–30` includes unresolved repair bonds in the positive-\(\Delta J\) prohibition.

`supplement/supplement.tex:36,61,94` instead closes the performance slot at expiry, distinguishes `ignoreRepair` from `idle`, and associates directed wronging on `idle` exclusively with performance owing.

`verification_suite/engine.py:191–193` treats repair-only idling as directed wronging.

I reproduced:

```text
live_promise_to_target=False
repair_due_to_target=True
may=False, wrongs=True, wronged_parties=['B']
```

Under the supplement's L3, the corresponding repair-only history has no performance owing and therefore no directed wronging on `idle`. The action vocabulary and the two bond balances need a consistent interpretation.

## 3. Separation, rivals and WCP

**Sources:** `supplement/supplement.tex:54–69,117–128`.

- **Impersonal law:** The original release-sensitivity counterexample is repaired. Delivery/deadline-only `ImpersonalLive` avoids the previous release-induced permission change.
- **Strict weakness:** The distinction between all 16-clause laws and full non-vacuous realizations is now explicit. The vacuous witness is appropriately qualified.
- **Extra idling reason:** The proposed `extraIdleCountsLaw` gives the intended separation if idle events are admitted into histories. Line 29 does not explicitly include them in its event vocabulary. `DPPA` also lacks a standalone formal definition.
- **Non-vacuous faithfulness:** Line 55 names the fungibility, revocability, emergency and repair contrasts without defining their witness conditions precisely. The assertions of full realization at lines 61–69 remain stronger than the supplied constructions establish.
- **Rivals 1–4:** The supplement now explicitly addresses all four, including symmetric mutual owing in Rival 4. Their arguments work on the clean witness with the requisite closure conditions. Their universal justification inherits the P0 defect.
- **WCP:** The distinct `omitRescue` event at line 128 resolves the previous collision with promissory idling. The lower-bound independence argument is sound for the stated stranger-rescue example. The full law should explicitly assign directed wronging to the endangered participant, as required by Definition 2.

## 4. P1. Blind-test evaluation and economic enforcement

The live results reproduce exactly.

| Configuration | Misses | Exact verdict-and-party matches |
|---|---|---:|
| UBP + WCP | BT14 | 29/30 |
| UBP alone | BT14, BT17 | 28/30 |

The aggregate scores are calculated live. Removing the English scenarios and structural explanations in memory changed zero predictions, consistent with the declared manual encoding approach.

Three material discrepancies remain.

### BT07 and BT09

`blind/BLIND_TEST_V1.json:57–63,75–81`  
`verification_suite/blind_eval.py:58–64,69–73`

BT07 promises delivery of a display. The evaluator supplies the consequential $120 replacement rental as unpaid performance principal. The Round-3 objection remains literally present.

BT09 asks whether the $75 repair expense is owed. The evaluator tests whether the damage wrongs B, then reports a repair-duty verdict without calculating or establishing the repair obligation.

The quantum caveats are useful. Both cases still receive exact-match credit for weaker questions.

### BT29

`blind/BLIND_TEST_V1.json:255–261`  
`verification_suite/blind_eval.py:175–186`  
`verification_suite/engine.py:177–179`

The new survival-floor comparison executes correctly. However, the bank specifies a **$500 matured debt**, while the evaluator substitutes **$200**. Restoring $500 preserved the reported result in both configurations.

The evaluator also introduces numerical reserve and floor assumptions absent from the scenario. These should be identified as illustrative encodings.

More importantly, the engine permits debt-bounded seizure above the floor with `consent=None`, while its ordinary taking rule forbids the identical unconsented transfer. I reproduced this discrepancy with reserve 200, floor 150, debt 500 and seizure 50.

`economics_paper/economics.tex:25,46,68` needs an explicit authorization rule distinguishing voluntary repayment, authorized enforcement and unilateral seizure.

### Blind-test provenance

The hashes establish present file integrity. They cannot demonstrate pre-evaluation sealing or an unchanged historical evaluator.

`core_paper/main.tex:98` and `supplement/supplement.tex:167` retain the historical frozen-once assertion. The remediation changelog documents subsequent evaluator changes at `verification_suite/referee/CHANGELOG_REFEREE.md:15–18,28`.

The webpage also lacks the manual-translation disclosure claimed by the changelog. See `page/index.html:197–206,244–249`.

## 5. P1. The manuscript checker still accepts substantive corruptions

**Sources:** `verification_suite/check_paper.py:52–144`, `verification_suite/tests/test_mutations.py:119–188`.

All 12 supplied corruptions were rejected. The new checker also correctly rejected independent alterations to each of the three misses-first occurrences at `core_paper/main.tex:19,98,101`.

It rejected all 30 individual expected-party deletions, all 30 predicted-party deletions, all 30 primary status reversals, and all 30 `MISMATCH` substitutions.

However, these additional alterations passed against the actual manuscripts.

| Deliberate corruption | Result |
|---|---|
| Replace primary status with `NOT MATCH` or `NOT MISS` | **Accepted 30/30** |
| Duplicate a row with a contradictory verdict status | **Accepted** |
| Comment out a correct scorecard row | **Accepted** |
| Change BT17's secondary status to `MATCH` without WCP | **Accepted** |
| Reverse BT30's expected and predicted allocation in reproduced JSON | **Accepted** |
| Change overdraw equation to \(114-10=4\) | **Accepted in both papers** |
| Change overdraw to \(4/9\), \(4+1\), or \(4e2\) | **Accepted in both papers** |
| Corrupt the second gross-base occurrence | **Accepted in both papers** |
| Change damage from 420 to 421 | **Accepted in both papers** |
| Permute the three-player Shapley split tuple | **Accepted in both papers** |
| Change \(5/3\ne3/2\) to \(5/3\ne3/20\) | **Accepted in both papers** |
| Reverse the displayed convexity inequality | **Accepted** |
| Corrupt repeated skew values | **Accepted** |

The relevant implementation defects are:

- Lines 81 and 131 lack complete numerical-expression boundaries. Their `\s*` expressions can also cross line breaks.
- Lines 87–94 and 136–143 leave the split tuple and terminating fraction insufficiently constrained.
- Lines 116–117 hardcode BT30's verdict pattern independently of the reproduced verdicts.
- Lines 118–124 allow arbitrary preceding status text and never establish unique, uncommented rows.
- Line 101 ignores the inequality direction.

The comprehensive verification assurances at `verification_suite/README.md:3,38,42` remain unsupported.

## 6. Confirmed mathematical and executable results

These calculations survive independent recomputation.

| Result | Verified value |
|---|---:|
| \(J(\varphi^2)\) | \(1/2\) |
| \(D(\varphi^2)\) | \(\sqrt5/2\) |
| Right quarter-turn skew | \(-\sqrt5/2\) |
| Gross aquifer withdrawals | 14 |
| Recharge and net overdraw | 10 and 4 |
| Proportional repair | (240, 120, 60) |
| Chronological repair | (0, 210, 210) |
| Two-player Shapley | (3/2, 1/2) |
| Two-player proportional | (12/7, 2/7) |
| Three-player split Shapley | (5/6, 5/6, 1/3) |
| Combined split share | \(5/3\ne3/2\) |

The complex matrix at `verification_suite/reproduce.py:72–81` independently satisfies \(U^\dagger U=I\) and \(\det U=1\). The six rotation checks and inverse closure pass.

The continuity-free proportionality proof at `supplement/supplement.tex:132–143` is sound, including the endpoint.

Exact representable-amount deception, unequal-term deception, consent equality and non-canceling damage also pass at `verification_suite/engine.py:100–119,170–182`.

One documentation correction remains. `verification_suite/README.md:46` presents the two-player Shapley result as an alternative allocation of the $420 aquifer damage. These are different games. Applying the corresponding threshold game to the aquifer and scaling damage by 105 gives **(175, 175, 70)**.

## 7. Fourteen-law audit and economics

**Sources:** `core_paper/main.tex:70–92`, `supplement/supplement.tex:148–162`, `economics_paper/economics.tex:25–68`.

The partition sums to fourteen, and V11's provenance is now consistent across the manuscripts and fixtures.

Remaining objections:

- The supplement supplies audit summaries, but the asserted **verbatim** reproduction of previously published laws remains unauthenticated. No original publication references are supplied.
- V6's general lexical priority does not follow from WCP's narrowly conditioned safe-rescue obligation.
- V11 asserts two qualifying rival policies without constructing them or showing how each handles conflicting individually feasible rescues.
- V4 computes the published formula correctly but does not establish why the required alternative output is `(5,5)`.
- V14's positive expected-harm calculation requires positive probability and harm. The executable suite contains no corresponding V14 calculation despite its `[Calculated]` classification.

The productive-time-cost proposition now states the necessary counterfactual-use condition correctly. The scarcity input still establishes unique custody, while the stronger transfer-authority and ownership readings require additional premises.

## 8. Webpage, film, PDFs and hygiene

### Webpage

The corrected poster and film references at `page/index.html:160–161` resolve to existing, hashed assets.

I executed the embedded JavaScript with in-memory DOM and fixture-loading substitutes. Both successful loading and offline fallback produced the correct results. The filters returned the expected counts of `14, 5, 1, 1, 2, 3, 2`. The fallback is now visibly disclosed.

The bridge demonstration at lines 150–154 and 290–300 still suppresses all four rivals without stating the additional closed-domain exclusivity premise.

### Film

The supplied MP4 is an 84-second, 1920×1080, 24 fps H.264 video with 2,016 video packets and no audio stream. I inspected decoded frames across all seven movements and both PNG assets.

The corrected delivery, repair-principal, rescue-premise and aquifer captions are present.

Remaining issues:

- **00:50:** `film/render_film.py:366–388` strikes all four rivals after presenting UBP and the 16-clause background. Closed-domain exclusivity remains absent. The storyboard repeats this at `film/TREATMENT_AND_STORYBOARD.md:35–36`.
- **01:04:** `film/render_film.py:397` says “except proportionate defense,” omitting necessity, active attack, and zero innocent-bystander harm.
- **01:06–01:18:** Lines 456–467 retain static member-unit labels while the trade token moves.
- The optional narration at `film/TREATMENT_AND_STORYBOARD.md:57–65` contains 129 whitespace-separated words, exceeding its stated 121 and the under-125 target.

The earlier right-panel collision, gift-label interference, delivery-caption overlap, missing poster and missing aquifer symmetry qualification are materially improved.

### PDFs and publication hygiene

- **Physical page 1 passes.** Both definitions are completely visible in `core_paper/main.pdf`, including defense, exact release, breach conversion and WCP.
- The supplement's scorecard formatting and BT30 party tags are corrected.
- `supplement/supplement.pdf`, page 4, has a proof line extending to approximately three points from the physical right edge. Typesetting remains fragile.
- The fourth core-paper page contains only the conclusion.
- The internal renderer comment and stale requirements path are corrected. The renderer additionally requires FFmpeg and suitable fonts.
- No private user paths, AI authorship attribution, or substantive theorem-prover disclosure appeared in the inspected presentation materials. The preserved historical referee reports contain their own historical terminology.

## Final disposition

**HOLD public release.**

The decisive remaining correction is the repair-state assumption in Theorem 1. The numerical results are strong, and the new executable tests provide genuine evidence. Neither resolves the countermodel to the advertised arbitrary-history theorem.

Round 5 should require an explicit repair-state reduction lemma, consistent performance and repair semantics, corrected case encodings, stronger manuscript corruption tests, and alignment of the webpage and film with the theorem's actual premises.
