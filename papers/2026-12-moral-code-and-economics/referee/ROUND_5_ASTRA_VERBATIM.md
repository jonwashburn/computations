# Round-5 Independent Clean-Room Public Bundle Referee Report (OpenAI `gpt-6.3-astra xhigh`, `clean_room: true`)

*(Verbatim report delivered 23 Dec 2026, 8:47 PM CT.)*

---

# Round-5 independent clean-room verdict: **HOLD**

The Round-4 repair-oscillation countermodel is genuinely excluded. All 29 manifest entries verify, both reported scores reproduce, and all 20 supplied mutation tests pass.

**A new mathematical defect in the DPPA strength comparison and several unresolved P1 findings prevent clearance.**

I audited exclusively the supplied Round-5 directory. All reproduction and adversarial modifications occurred in memory. No bundle files were changed.

## 1. Verification results

| Check | Round-5 result |
|---|---|
| SHA-256 manifest | **PASS, 29/29 distinct files** |
| Independent blind-bank checksum | **PASS** |
| In-memory reproduction | **PASS** |
| Supplied manuscript corruptions | **PASS, 20/20 rejected** |
| Actual three-manuscript checker | **PASS** |
| Independent scorecard comparison | **PASS, 30/30 source and PDF rows** |
| Regenerated webpage fixtures | **PASS, byte-identical** |
| Round-4 repair countermodel | **CLOSED** |
| Theorem 1 performance equivalence | **PASS under intended event semantics** |
| DPPA equivalence and strict strength | **FAIL** |
| BT07 and BT09 substantive correspondence | **FAIL** |
| Additional manuscript corruptions | **FAIL** |
| Webpage controls and offline fallback | **PASS** |
| Film and storyboard alignment | **PARTIAL** |
| Both definitions on physical page 1 | **PASS** |
| Supplement proof typesetting | **FAIL, clipped formula** |

The independently recomputed blind-bank SHA-256 is

```text
0cc612885595ffe95ec8c7ca0f6c2bb53e5aeed2969a61649ba4ab6c5dbbbed0
```

It agrees with `blind/BLIND_TEST_V1.sha256:1`, `verification_suite/SHA256SUMS:1`, and `page/fixtures.json:193`.

The checksums establish present integrity. Historical pre-evaluation sealing remains unauthenticated within this bundle.

## 2. Theorem 1

### Round-4 P0 repair objection is closed

The following changes are genuine.

| Requirement | `supplement/supplement.tex` | Finding |
|---|---:|---|
| Finite repair support | 49 | Closed |
| Repair cannot create unrelated repair | 49 | Closed |
| Performance releases create no repair | 43, 49 | Closed |
| Emergency stripping preserves performance price and owing | 49 | Closed |
| Repair preserves performance price and owing | 49 | Closed |
| Whole-channel release interpretation | 29, 113 | Closed |
| Idle events admitted into histories | 29 | Closed |
| Typeset `extraIdleCountsLaw` | 120 | Closed |
| Directed WCP wronging | 130 | Closed |

The two-term repair-oscillation construction in `ROUND_4_ASTRA_VERBATIM.md:57–90` now directly violates O5(iii).

**Forward direction.** After emergency stripping, conserved repair discharge and unrelated-channel releases, decisiveness prohibits idling. The target release closes every remaining performance slot. Exclusivity, O6 and L2 then permit idling. M3(b) forces directed owing, which M6 and O5 transport back to the original history.

**Reverse direction.** If owing survived with zero performance price, the reduced history would have zero price and zero repair. Exclusivity, O6 and L2 would permit idling, contradicting L1.

These arguments work at `supplement.tex:98–116`, assuming repairs and releases cannot themselves reactivate an emergency. That event convention should be stated explicitly.

### New P0 mathematical defect: DPPA

**Sources:** `supplement/supplement.tex:34–54,57,63,100–106,120` and `core_paper/main.tex:61`.

Line 54 defines DPPA using **unconditional** counting against live promises, together with unexcused directed wronging. It then asserts equivalence to

\[
\mathrm{ELive}(h,p,q,t)\Rightarrow \mathrm{Owes}(h,p,q,t).
\]

That equivalence is false.

Consider the published directed law \(L_{\mathrm{dir}}\), modified only as follows.

- During an emergency with two live performance channels, suppress their idling `CountsFor` entries.
- Define `CountsAgainst` by existential projection as before.
- Leave owing, repair, permission and wronging unchanged.

Emergency idling is permitted by the original directed law. Consequently L2 and M5 remain satisfied. O5 preserves owing and performance price, but places no corresponding requirement on counting.

Both dynamical rules survive. All single-bond contrast witnesses survive.

For an emergency history with two live promises, however,

\[
\mathrm{ELive}=\mathrm{Owes}=\mathrm{True},
\qquad
\mathrm{CountsAgainst}(\mathrm{idle}(p))=\mathrm{False}.
\]

I independently checked the corresponding two-term abstraction across 32 balance/emergency states and 64 target-channel choices.

This refutes the equivalence at line 54 and the claimed implication to DPPA at line 120. The strict-strength conclusion inside the core paper's Theorem 1 therefore fails as printed.

**Required correction:** Restrict DPPA's counting conjunct to unexcused histories, or explicitly assume emergency-invariance of performance counting.

### Remaining scope problems

- **Performance and repair.** The two-action interpretation at `supplement.tex:29,63,96` reconciles the engine's combined idling operation. The core still uses \(\Delta J>0\) for both performance and repair at `main.tex:29`, then uses that notation for the performance equivalence at line 61. Identify the latter explicitly as \(\Delta J_{\mathrm{loop}}\).
- **Rivals.** `main.tex:48–53,68` attributes more to UBP alone than the proof establishes. Closed-domain exclusivity supplies the crucial permission change after release.
- **WCP.** The directed stranger-rescue independence witness at `supplement.tex:130` is sound for lower-bound UBP. The V11 argument at line 163 still needs a concrete conflict model explaining how the competing rescue policies satisfy WCP simultaneously.

## 3. Blind-test evaluation

The live results reproduce exactly.

| Configuration | Misses | Verdict-and-party matches |
|---|---|---:|
| UBP + WCP | BT14 | 29/30 |
| UBP alone | BT14, BT17 | 28/30 |

### P1 remains: BT07 and BT09

These objections from `ROUND_4_ASTRA_VERBATIM.md:136–145` remain materially unchanged.

| Case | Actual question | Executed calculation |
|---|---|---|
| BT07 | Is the $120 replacement expense owed? | Supplies $120 as unpaid performance principal and converts it into repair. |
| BT09 | Is the $75 repair expense owed? | Tests whether damaging the drill wrongs B. |

**Sources:** `blind/BLIND_TEST_V1.json:57–63,75–81`, `verification_suite/blind_eval.py:58–73`, `engine.py:128–130,170–173,201–205`, `supplement/supplement.tex:185,187`.

The quantum notes disclose a limitation. Both cases nevertheless receive exact-match credit without establishing the reimbursement obligations asked about.

The reported totals are valid measures of encoded verdict-and-party agreement. Their stronger interpretation as exact answers to all 30 original questions remains unsupported.

### BT29 and V14

**BT29's numerical correction passes.** The evaluator now supplies $500 matured debt, with the illustrative reserve and floor identified. The economics paper explicitly acknowledges the additional institutional enforcement premise.

Sources: `blind_eval.py:175–187`, `economics_paper/economics.tex:68`.

One executable discrepancy persists. With reserve 200, floor 150, debt 500, amount 50 and no consent, I obtained:

| Operation | May | Wronged party |
|---|---|---|
| `take` | False | B |
| `seize_below_floor` | True | None |

The seizure primitive has no enforcement-authority input. Its permissive result is explicitly tested at `tests/test_mutations.py:88`. The engine should represent that authority or clearly scope the operation to authorized enforcement.

**V14 passes.** The suite computes \(0.25\times4.0=1.0>0\) and verifies the probability and harm conditions.

Sources: `reproduce.py:99–102,213`, `supplement.tex:164`.

## 4. P1 manuscript-checker defects

All 20 supplied corruptions were rejected through the original test functions. I also independently tested all 30 rows against eight corruption classes, producing **240/240 rejections** for the standard row formatting.

The checker correctly rejected the requested direct alterations, including `114-10=4`, `4/9`, `4.99`, `4+1`, `4e2`, damage 421, either gross-base alteration, permuted split shares, reversed convexity, repeated skew corruption, ordinary duplicate rows, commented rows and primary `NOT MATCH`.

However, the following additional alterations passed against the actual manuscripts.

| Deliberate corruption | Result |
|---|---|
| \(14-10=4 / 9\), with spaces | **Accepted in both papers** |
| \(14-10=4 + 1\), with spaces | **Accepted in both papers** |
| \(14-10=4^2\) | **Accepted in both papers** |
| Reorder withdrawals to `(4,8,2)` without changing payouts | **Accepted** |
| Change economics forward-contract price to 0.9 | **Accepted** |
| Change repeated V13 comparison to \(5/3\ne3/20\) | **Accepted** |
| Change V14 probability to `10.25` | **Accepted** |
| Change BT17 tag to `NOT MISS w/o WCP` | **Accepted** |
| Duplicate BT01 with a contradictory status using an unformatted ID | **Accepted** |
| Exchange BT30 party labels while preserving fraction order | **Accepted** |

I also replaced BT09 with a duplicate BT01 in an in-memory copy of the bank. Reproduction returned 30 cases with only 29 distinct IDs and unchanged headline scores. The checker accepted the manuscripts even after removing the BT09 row.

The separate manifest check would detect that altered bank. The reproduction and manuscript checker themselves accepted it.

**Sources:** `check_paper.py:20–25,41–42,93–106,119–147,154–167`, `blind_eval.py:211–233`, `README.md:3,38,42`.

The README still promises comprehensive numerical verification beyond the implemented coverage. Validate complete mathematical expressions, enforce the expected ID set, preserve BT30 party bindings, and verify every repeated numerical assertion or narrow the documented guarantee.

## 5. Webpage, film and publication hygiene

### Webpage

**Passed with scope notes.**

- Manual translation disclosure is present at `page/index.html:197–198`.
- Closed-domain exclusivity appears at line 151.
- Both film references resolve at lines 160–161.
- Regenerated `fixtures.json` matches all 4,905 bytes.
- I executed the embedded JavaScript with in-memory DOM and fixture-loading substitutes. Both fixture loading and offline fallback passed all seven filters, both allocation modes, both story toggles and all 629 slider positions.

The page should also disclose the BT07/BT09 scoring limitation alongside its exact-match totals at lines 197–207 and 249–250.

### Film

The supplied MP4 is a valid **84-second, 1920×1080, 24 fps H.264 video with 2,016 frames and no audio stream**. I inspected decoded frames across all seven movements and both supplied PNGs.

| Finding | Result |
|---|---|
| Movement 4 closed-domain background, 00:50 | Corrected |
| Movement 5 separate rescue premise | Corrected |
| Movement 5 complete defense conditions, 01:04 | **Incomplete** |
| Movement 6 aquifer figures and symmetry qualification | Correct |
| Movement 6 changing member balances | Still static |
| Optional narration | Exactly 117 words |

At 01:04 the rendered defense card says “only necessary active defense, zero bystander harm.” It omits proportionality and fails to identify the active attacker explicitly.

Compare `film/render_film.py:397`, `film/TREATMENT_AND_STORYBOARD.md:40`, and `core_paper/main.tex:28`. The changelog's assertion of full defense conditions at `CHANGELOG_REFEREE.md:41` is inaccurate.

### PDFs and hygiene

**Core physical page 1 passes.** Both definitions are completely visible, including the defense exception, exact release, repair conversion and separately stated WCP.

**The supplement has a new material typesetting defect.** On physical page 4, the repair-free formula in the first proof paragraph runs beyond the right edge. The rendered page loses the end of the `OwesRepair` argument and equality before the next line begins with `False`.

I verified the clipping visually and through PDF coordinate extraction. The extracted text reaches 614.32 points on a 612-point page.

Source: `supplement/supplement.tex:110`, `supplement/supplement.pdf`, physical page 4.

The presentation materials otherwise passed the scoped publication-hygiene inspection. Historical referee reports retain their historical terminology. The assertion that the fourteen earlier laws are reproduced verbatim remains unsupported by a bibliographic reference at `core_paper/main.tex:19,92` and `supplement/supplement.tex:151`.

## Final disposition

**ROUND_5_VERDICT: `HOLD`**

The original repair-state blocker is resolved. Clearance still requires:

1. Correct the DPPA equivalence and strict-strength theorem.
2. Resolve BT07 and BT09 scoring validity and the enforcement-authority discrepancy.
3. Close the demonstrated checker defects or narrow its verification guarantees.
4. Restore the complete defense exception in the rendered film.
5. Reflow the clipped supplement proof and verify the regenerated PDF.

The calculations and executable reproduction are substantial improvements. The remaining mathematical and verification defects are sufficiently material to withhold public-release clearance.
