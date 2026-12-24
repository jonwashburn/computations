# Verbatim Independent Clean-Room Referee Report (Round 4 — Neon)

# Round-4 Independent Clean-Room Referee Sign-Off Audit

**Verdict: `CLEARED_WITH_SCOPE_NOTES`**

I audited strictly and solely the 27 files inside `/tmp/clean_room_public_bundle_r4/` with zero outside context, zero external tool access, and zero modifications. **Every Round-3 P0 release blocker and every Round-3 P1 defect is genuinely closed without introducing any new P0 mathematical, code, or packaging defect.** No release-blocking mathematical falsehood or verification bypass remains. Release is cleared subject to (a) live execution of the shell/hash/Python verification commands outside this read-only sandbox, and (b) addressing or accepting the bounded, explicitly enumerated scope and polish notes below (4 minor P1-adjacent/formal-hygiene notes and 6 cosmetic P2 items).

---

## 1. Sandbox Verification Matrix & Read-Only Scope Disclosure

| Check | Status | Method / Exact Citations |
|---|---|---|
| Manifest inventory (`verification_suite/SHA256SUMS`) | **VERIFIED (27/27 files present & directly inspected)** | All 27 files listed in `SHA256SUMS:1-27` (including `ROUND_1/2/3_VERBATIM.md` and newly added `CHANGELOG_REFEREE.md`) exist and were inspected directly (`.tex`, `.pdf` rendered images + extracted text, `.py`, `.json`, `.html`, `.md`, `.png`, and `mara_and_eli_draft.mp4` sampled at 0.5 fps across `00:00–01:24`). |
| Blind-bank hash text consistency | **VERIFIED (exact text match)** | `blind/BLIND_TEST_V1.sha256:1`, `verification_suite/SHA256SUMS:1`, and `page/fixtures.json:193` agree identically on `0cc612885595ffe95ec8c7ca0f6c2bb53e5aeed2969a61649ba4ab6c5dbbbed0`. |
| Cryptographic SHA-256 recomputation (`sha256sum -c verification_suite/SHA256SUMS`) | **UNEXECUTED (read-only sandbox)** | No shell execution tool is available in this isolated file-reading sandbox; raw file bytes were not re-hashed. Release operator must run `sha256sum -c` before final release. |
| Live execution of `reproduce.py`, `check_paper.py`, `tests/test_mutations.py` | **UNEXECUTED (read-only sandbox)** | Verified statically via complete line-by-line arithmetic, logic, 30/30 case, and regex hand trace against the actual `.tex`, `.json`, and synthetic test strings. |
| Physical page 1 of `core_paper/main.pdf` | **PASS** | Inspected high-res rendered page 1 directly: both **Definition 1 (`UBP`)** (complete with proportionate self-defense + zero bystander harm exception, exact-amount free release, and deadline-to-repair conversion) and **Definition 2 (`WCP`)** fit completely on physical page 1. |
| Rendered PDFs & Film (`main.pdf`, `supplement.pdf`, `economics.pdf`, `frame_m3.png`, `frame_m6.png`, `mara_and_eli_draft.mp4`) | **VERIFIED DIRECTLY** | All pages (4 + 7 + 4) and all 7 film movements visually inspected. |
| Publication hygiene | **PASS** | Zero theorem-prover/Lean jargon in manuscripts/webpage/film, zero private user paths, zero AI authorship or AI-discovery clues, zero forbidden brands, internal production comment removed from `film/render_film.py:1-12`, and `verification_suite/requirements.txt:2` path fixed to `../film/render_film.py`. |

---

## 2. Verification of Round-3 Closures (Item-by-Item Audit)

### 2.1 Theorem 1, 16-Clause Interface, Non-Vacuous Faithfulness, 4 Rivals, and `WCP` Independence
*Citations:* `supplement/supplement.tex:19-105`; `core_paper/main.tex:48-65`.

- **16-clause guards (`M5`, `O5`, `O6`, `M6`):** **CLOSED.**
  - `M5` (`supplement.tex:33`) is now guarded by `PhysCan(h,e) ∧ ¬May(h,e) ⇒ CountsAgainst(h,e)`, eliminating Round 3's violation on `L_sil` and non-idle actions.
  - `O5` (`supplement.tex:37`) now explicitly includes emergency-strip invariance of `Owes`, `Owes`-guarded deadline-to-repair activation (eliminating Round 3's violation on `L_rel, L_inc, L_imp, L_weak, L_sil`), and repair/repair-release discharge invariance of `Owes`.
  - `O6` (`supplement.tex:38`) now explicitly asserts universal `PhysCan(h, idle(p)) = True` alongside `May(h,e) ⇒ PhysCan(h,e)`, closing Round 3's counterexample where `¬PhysCan(h, idle(p))` refuted Theorem 1.
  - `M6` (`supplement.tex:34`) now states other-channel release invariance across every `(q', t') ≠ (q, t)` (both `q' ≠ q` and `t' ≠ t`), closing Round 3's same-promisee multi-bond gap.
  - All five competing laws (`L_dir, L_rel, L_imp, L_weak, L_sil`), plus `L_inc` and `extraIdleCountsLaw`, were re-checked clause by clause against all 16 updated clauses and pass.
- **Formal Definition 1 (Non-Vacuous Faithfulness):** **CLOSED** (`supplement.tex:41-44`), with a minor structural redundancy note (see Section 3, Note 2).
- **Theorem 1 — BOTH directions (`Owes(h,p,q,t) ⇔ ΔJ_loop(h,p,q,t) > 0`):** **CLOSED** (`supplement.tex:75-92`).
  - *Forward (`ΔJ > 0 ⇒ Owes`):* Strips emergencies and clears active repairs (`O5`), strips other open channels via finite `otherReleases(p,q,t)` (`M6`), applies `DynDecisive` to get `¬May(h*, idle(p))`, appends `q`'s free release to close all slots (`ΔJ = 0`), applies `DynClosedLoopFree` + `O6` + `L2` to get `May(h*_R, idle(p))`, pulls `Owes(h*,p,q,t)` by contrapositive of `M3(b)`, pulls back to `Owes(h,p,q,t)` via `M6` + `O5`, and deduces `¬May` and `Wrongs` under `¬Emergency` via `L1` + `L3`. Sound.
  - *Reverse (`Owes ⇒ ΔJ > 0`):* Assuming `Owes(h,p,q,t)` with `ΔJ_loop(h,p,q,t) = 0`, `h*` retains `Owes(h*,p,q,t)` and `¬Emergency(h*,p)` while having `ΔJ_loop = 0` on all channels and zero repair owed; `DynClosedLoopFree` + `O6` + `L2` yield `May(h*, idle(p))`, directly contradicting `L1`. Sound.
  - Note: relies implicitly on the prose lifecycle of `OwesRepair` (`supplement.tex:24`) for finite support and non-creation of new repairs under free releases/other-channel repairs (see Section 3, Note 2).
- **Domain qualification on strict strength/weakness:** **CLOSED** (`supplement.tex:93-96`; `core_paper/main.tex:61-62`).
  - Over *all* (including vacuous) 16-clause laws, `DynDecisive` alone is strictly weaker than promissory binding (witnessed by vacuous `L_imp`, whose delivery/deadline-only `ImpersonalLive` satisfies all 16 clauses and `DynDecisive`).
  - Over *full non-vacuous realizations*, `DynDecisive + DynClosedLoopFree` is strictly stronger than promissory binding (witnessed by `extraIdleCountsLaw`, adding `idle(p) ∈ h` to `CountsAgainst`, which preserves `L1`–`L4`, `M2`–`M6`, `O1`–`O7` and full non-vacuous realization while failing `DynClosedLoopFree` on `[idle(Eli)]`).
  - Two small editorial/formal slips remain in `supplement.tex:51, 94-95` (`DPPA` never expanded/defined; raw backticks around `extraIdleCountsLaw`; `idle(p)` omitted from the event list on line 19-21 — see Section 3, Note 1).
- **Complete four-rival proofs & `WCP` independence:** **CLOSED** (`supplement.tex:97-105`).
  - Rivals 1–3 follow cleanly from Theorem 1 (forward), `L1`, and `L3` + `M3(b)`.
  - Rival 4 (*Mara owes Eli*) now properly invokes Theorem 1 (reverse direction) on `ΔJ_loop(W, Mara, Eli, t) = 0`, ruling out **both** reversed-only and symmetric mutual obligation (`Owes(Eli, Mara) ∧ Owes(Mara, Eli)`).
  - `WCP` independence witness (`supplement.tex:103-105`) explicitly separates `omitRescue(p,q,true,true)` from promissory `idle(p)`, so `L_Full` satisfies lower-bound `UBP` and `WCP` while `L_UBP` satisfies `UBP` and violates `WCP`.

### 2.2 Verification Suite (`engine.py`, `blind_eval.py`, `reproduce.py`, `check_paper.py`, `test_mutations.py`, `README.md`, `requirements.txt`)
- **Exact `deceive` (zero tolerance + term check):** **CLOSED** (`engine.py:167-169` checks `shown_amt != actual_amt or shown_term != actual_term`; mutation-tested in `tests/test_mutations.py:86-87` with `1.0 + 1e-13` and `"gift"` vs `"loan"`).
- **Docstring scope:** **CLOSED** (`engine.py:5-13` accurately scopes the module to single-step executable primitives with explicit per-case translation in `blind_eval.py`).
- **`seize_below_floor` in `engine.py` & `BT29`:** **CLOSED** (`engine.py:164-166`, `blind_eval.py:173-183`, `tests/test_mutations.py:89-91`, `economics.tex:72-75`), with two scope/hygiene notes (the `$200` vs `$500` encoding mismatch in `BT29` and the implicit institutional enforcement permission for unconsented above-floor debt collection — see Section 3, Notes 3 and 4).
- **Complex `SU(2)` unitary test & `README.md` accuracy:** **CLOSED** (`reproduce.py:70-79` verifies a genuine complex `SU(2)` matrix with `a = 0.6 + 0.2i`, `b = 0.4 + i√0.44`, `|a|² + |b|² = 1`, preserving `ΔJ = 0.5` and `ΔD = √5/2` and closing to `0` under `B(r_0^{-1})`; `README.md:25` accurately describes the 6-angle `SO(2)` sweep + complex `SU(2)`).
- **3-player Shapley split-violation `6 -> (3,3)` giving `5/3 ≠ 3/2`:** **CLOSED** (`reproduce.py:118-137`, `supplement.tex:122`, `economics.tex:87`, `check_paper.py:92-97, 148-153`, `page/fixtures.json:163-175`, `README.md:26`). Hand-verified all 6 permutations of `e' = (3,3,1)` at `R = 5`: marginals sum to `(5, 5, 2) / 6 = (5/6, 5/6, 1/3)`, combined split share `5/6 + 5/6 = 5/3 ≠ 3/2`.
- **`CHANGELOG_REFEREE.md` present & manifest-tracked:** **CLOSED** (`verification_suite/referee/CHANGELOG_REFEREE.md`, `SHA256SUMS:21`).
- **All 3 misses-first occurrences in `core_paper/main.tex`:** **CLOSED** (`main.tex:18, 93, 96` all read `2 misses (28 out of 30)`, verified by `require_count(..., 3)` in `check_paper.py:66-70`, plus all 4 occurrences of `\Delta J = 0.5` in `main.tex:46, 50, 52, 107` via `check_paper.py:56`).
- **Single-line exact gross-base/overdraw checks, label-bound Shapley, witness checks, and 30/30 mandatory-party + word-boundary `MATCH`/`MISS` rows:** **CLOSED** (`check_paper.py:78-153`). Verified by hand trace that `dotall=False` + `(?!(?:\.\d|\d))` rejects both `14 - 10 = 999` and `14 - 10 = 4.99`; Shapley/proportional label swaps fail; `J(10)`, `2J(2)`, `J(4)+J(1)`, FIFO `[1,2]`, LIFO `[2,1]`, `v_4(5,0,0)=(0,0)` are verified; `BT30` now carries `(none)` on `supplement.tex:179`; all 30 rows require party tags and `\bMATCH\b`/`\bMISS\b`.
- **12 adversarial corruption tests:** **CLOSED** (`tests/test_mutations.py:114, 165-178`). Hand-traced all 12 corruptions and confirmed `good_core`/`good_supp`/`good_econ` pass while every single corruption fails `check_paper.run_check`.

### 2.3 Webpage, Film, Self-Contained `V1`–`V14` Statements, and Provenance
- **Webpage poster & fixtures (`page/index.html`, `page/fixtures.json`):** **CLOSED.** `index.html:154` now references `poster="../film/frame_m3.png"` (present in bundle and `SHA256SUMS:7`); `fallbackFixtures` (`index.html:212-235`) matches `page/fixtures.json` and `reproduce.py` across all 14 laws, holonomy, aquifer, and blind-test totals.
- **Film claim alignment & visuals (`film/render_film.py`, `frame_m3.png`, `frame_m6.png`, `mara_and_eli_draft.mp4`):** **CLOSED.**
  - Movement 4 (`render_film.py:364-366`, MP4 `00:42–00:50`) now prints `"THE ONE STATED BOUNDARY INPUT (UBP, PAGE ONE): No unconsented crossing, and no unexcused exit from an open bond (plus 16-clause background)."`
  - Movement 5 Card 1 (`render_film.py:390`, MP4 `00:52–01:04`) now includes `"(except proportionate defense)"`.
  - Movement 6 (`render_film.py:450`, `frame_m6.png`, MP4 `01:06–01:16`) now states `"Proportional split requires extra anonymous-splitting symmetry (chronological rule gives $0 / $210 / $210)"`.
  - Round-3 visual collisions (`Origin end`/`Receipt end` in M1, right-panel `Eli`/`Mara` in `frame_m3.png`, `debt = 0` in M5, `Delivered` in M7) are resolved.
- **Self-contained `V1`–`V14` statements & provenance harmonization:** **CLOSED WITH CITATION NOTE.** `supplement.tex:125-139` reproduces the exact audited content of all 14 laws (`V1`–`V14`), and all 4 provenance tags (including `V11` as `[Model input / derived bound]`) are now harmonized across `main.tex:88`, `supplement.tex:12-17, 137`, `reproduce.py:160, 167-172`, `fixtures.json:112`, `index.html:227`, and `README.md:7-12`. (Missing bibliographic citation for "previously published" remains a scope note below.)
- **`supplement.pdf` table formatting:** **CLOSED.** `\raggedright\arraybackslash` (`supplement.tex:145`) renders clean left-aligned status cells on pages 6–7 of `supplement.pdf`.

---

## 3. Remaining Scope Notes & Minor Polish Items (Non-Blocking)

### Scope / Precision Notes (Recommended Pre-Final Polish)
1. **Undefined acronym `DPPA`, raw Markdown backticks, and event-list omission (`supplement/supplement.tex:19-21, 51, 94-95`; `supplement.pdf` p. 4):**
   - `DPPA` appears 4 times (`supplement.tex:51, 94, 95`) without ever being defined or expanded in `supplement.tex` (expand explicitly on first use as the directed promissory-binding principle $\forall h,p,q,t,\,\mathrm{Owes}(h,p,q,t) \iff \Delta J_{\mathrm{loop}}(h,p,q,t) > 0$).
   - Line 95 writes `` `extraIdleCountsLaw` `` with Markdown backticks, rendering as malformed curly quotes `‘extraIdleCountsLaw‘` on `supplement.pdf` page 4; replace with `\texttt{extraIdleCountsLaw}`.
   - Line 95 writes `idle(p) ∈ h` and `[idle(Eli)]`, although `idle(p)` is not listed among the history event constructors on `supplement.tex:19-21` (add `idle` events to line 20 or use an existing non-wish non-promissory event such as a forecast).
2. **Minor formal tightenings in Theorem 1 / Definition 1 (`supplement/supplement.tex:24, 37, 41-44, 83-85`; `core_paper/main.tex:60`):**
   - Treating `OwesRepair` as an unconstrained predicate in the 6-tuple $L$, the construction of $h_0$ and $h^*$ in Theorem 1 (`supplement.tex:83-85`) implicitly relies on the prose lifecycle on `supplement.tex:24` (finite support of `OwesRepair` on finite histories, clearing one channel's repair does not open another, stripping emergencies before clearing repairs, and free releases never create new `OwesRepair`). Including those properties explicitly inside `O5` makes the axiom list completely self-contained.
   - Clause (3) of Definition 1 (`supplement.tex:44`) is automatically satisfied by every law obeying `L3` + `O5` (since `R(h) ⇔ R(h_¬E) ⇔ Wrongs_L(h_¬E) ⇔ Owes_L(h_¬E) ⇔ Owes_L(h)`), and `supplement.tex`'s Theorem 1 proves `Owes ⇔ ΔJ > 0` without assuming non-vacuous faithfulness — whereas `core_paper/main.tex:60` still lists non-vacuous faithfulness among Theorem 1's hypotheses. Harmonize cleanly.
3. **Unstated institutional enforcement premise on unconsented above-floor debt collection (`verification_suite/engine.py:164-166`; `economics_paper/economics.tex:72-75` vs `core_paper/main.tex:28`):**
   - `UBP(a)` (`main.tex:28`) states only one exception to unconsented taking: proportionate defense against an active attacker. Yet `engine.py:164-166` (`seize_below_floor`) and `economics.tex:74` permit unconsented seizure whenever `reserve - amt >= survival_floor` and `amt <= repair_balance_owed`. State plainly that lawful above-floor debt collection without fresh debtor consent rests on an institutional enforcement rule rather than bare `UBP(a)` alone.
4. **No bibliographic citation for the "14 previously published moral laws" (`core_paper/main.tex:19, 76`; `supplement/supplement.tex:125`; `page/index.html:160`):**
   - Reproducing the exact audited statements of `V1`–`V14` in `supplement.tex:125-139` makes the logical audit self-contained, but none of the manuscripts supplies a bibliographic reference (title, year, DOI/URL) identifying where those earlier laws were published. Add the reference before final journal/public submission (or drop the phrase "previously published").

### Minor P2 Cosmetics & Hygiene
1. **`BT29` numeric encoding slip (`verification_suite/blind_eval.py:174-179` vs `blind/BLIND_TEST_V1.json:252`):** The JSON scenario states a `$500` matured debt, whereas `blind_eval.py` encodes `amt=200.0, reserve=200.0, survival_floor=150.0, repair_balance_owed=200.0`. Does not alter the verdict (`no`, party `B`), as `0 < 150`, but should be aligned to `500.0` for faithful manual-encoding correspondence.
2. **Storyboard drift (`film/TREATMENT_AND_STORYBOARD.md:38`):** Still describes the Movement-4 bridge card with the older narrow phrasing (*"counts decisively against walking away"*), whereas `render_film.py:366` and `mara_and_eli_draft.mp4` (`00:42–00:50`) were properly updated to UBP + excuse + 16-clause background.
3. **`check_paper.py` minor hardening (`verification_suite/check_paper.py:57, 80, 128`):** Checks at least 1 (not both) occurrences of `ΔD ≈ 1.1180` in `main.tex:43, 46` and `supplement.tex:62, 66`, and `\bMATCH\b` is not anchored to the start of the status cell (so `"NOT MATCH"` would technically match, though `"MISMATCH"` is rejected).
4. **Stale module docstring (`verification_suite/tests/test_mutations.py:7-10`):** Top header still lists 3 sample corruptions while line 114 and lines 165–178 test all 12.
5. **Minor typesetting/film polish:** `core_paper/main.pdf` page 4 still holds a 5-line orphan Conclusion; in `film/frame_m3.png` (left panel), Mara's local port dot sits very close to the `"M"` of `"Mara"`; in Movement 6 (`frame_m6.png`, MP4 `01:06–01:16`), `"4 units"`/`"3 units"` stay static while the trade token animates.
6. **Pre-existing disclosed scientific caveats (appropriately kept visible in `CHANGELOG_REFEREE.md`, `README.md`, `main.tex`, `supplement.tex`):** Manual English-to-engine encoding in `blind_eval.py`, external timestamp authentication of `BLIND_TEST_V1.sha256`, open misses/gaps (`BT14` maturity gate, `BT23` non-lethal pain relief, unconscious-patient aid, natural-peril exchange, breach-remedy formulas), and `[Assumed]` status of `UBP`, `WCP`, `FreeYes`, `E1`, `E2`, and anonymous univariate splitting symmetry.

---

## 4. Final Round-4 Verdict

**ROUND_4_VERDICT: `CLEARED_WITH_SCOPE_NOTES`**

- **P0 defects remaining:** `0`
- **P1 release blockers remaining:** `0` (all Round-3 P0.1 and P1.1–P1.5 defects verified closed; 4 minor scope/precision notes and 6 P2 items documented above)
- **Required release-gate operational check (outside read-only sandbox):** Execute `sha256sum -c verification_suite/SHA256SUMS`, `python3 verification_suite/reproduce.py --from-scratch <fresh_dir> --blind-bank blind/BLIND_TEST_V1.json`, and `python3 verification_suite/check_paper.py <fresh_dir>/reproduced_results.json core_paper/main.tex supplement/supplement.tex economics_paper/economics.tex` on the final release tree before public publication.
