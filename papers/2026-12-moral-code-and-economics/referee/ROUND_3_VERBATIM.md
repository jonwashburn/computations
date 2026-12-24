# Verbatim Independent Clean-Room Referee Report (Round 3)

# Round-3 Independent Clean-Room Referee Audit

**Verdict: HOLD**

I audited only the 25 files inside `/tmp/clean_room_public_bundle_r3/` with zero outside context and zero modifications. Round 3 achieves major, verified improvements (notably both Definition 1 and Definition 2 complete on physical page 1 of `core_paper/main.pdf`, the `ImpersonalLive` fix for `L_imp`, transparent manual-encoding disclosures, exact consent equality in `free_yes`, non-canceling damage in `engine.py`, and substantially tighter `check_paper.py` coverage). However, **one P0 mathematical proof/domain defect in Theorem 1** and **five P1 verification/packaging/alignment defects** remain and require repair before public release.

---

## 1. Sandbox Verification Matrix & Read-Only Scope Disclosure

| Check | Status | Method / Notes |
|---|---|---|
| Manifest inventory (`verification_suite/SHA256SUMS`) | **VERIFIED (25/25 files present & read)** | All 25 listed files exist and were inspected directly (`.tex`, `.pdf` images+text, `.py`, `.json`, `.html`, `.md`, `.png`, `.mp4` frames 0–84s). |
| Blind-bank hash text consistency | **VERIFIED (text match)** | `blind/BLIND_TEST_V1.sha256`, `SHA256SUMS:1`, and `page/fixtures.json:182` all agree on `0cc612885595ffe95ec8c7ca0f6c2bb53e5aeed2969a61649ba4ab6c5dbbbed0`. |
| Cryptographic SHA-256 recomputation (`sha256sum -c`) | **UNEXECUTED (read-only sandbox)** | No shell execution tool is available in this clean-room file-reading sandbox; file bytes were not re-hashed. |
| Live execution of `reproduce.py`, `check_paper.py`, `test_mutations.py` | **UNEXECUTED (read-only sandbox)** | Audited statically by complete line-by-line hand trace of every formula, 30/30 blind-test case, and regex rule. |
| Hand-trace of 30 blind cases (`blind_eval.py` vs `BLIND_TEST_V1.json` vs `supplement.tex`) | **VERIFIED (30/30 rows match)** | Full (`UBP+WCP`): 1 hard miss (`BT14`), 29/30 exact. `UBP` alone: 2 misses (`BT14`, `BT17`), 28/30 exact. |
| Physical page 1 of `core_paper/main.pdf` | **PASS** | Inspected rendered high-res page 1 directly: both **Definition 1 (`UBP`)** (complete with defense exception, exact-amount free release, and deadline-to-repair conversion) and **Definition 2 (`WCP`)** fit completely on physical page 1. |
| Rendered PDFs (`main.pdf`, `supplement.pdf`, `economics.pdf`) & `mara_and_eli_draft.mp4` | **INSPECTED DIRECTLY** | All pages and 0–84s film frames visually audited. |
| Publication hygiene | **PASS WITH 1 MINOR P2** | Zero theorem-prover jargon, zero private user paths, zero AI authorship, zero forbidden brands; one internal docstring comment remains in `film/render_film.py:12`. |

---

## 2. P0 — Release Blocker (Mathematical / Proof Defect)

### P0.1 — Theorem 1 (Conditional Directedness Reduction on Arbitrary Multi-Bond Histories) is unproved and false as stated, and its strict-weakness claim commits a domain bait-and-switch
*Citations:* `supplement/supplement.tex:24-39, 48-51, 75-97`; `core_paper/main.tex:60-62`.

Five concrete mathematical defects undermine the newly added multi-bond reduction proof and scope claim:

1. **Unjustified stripping of emergencies and clearing of repair debts (`supplement.tex:83-84`):**
   The proof begins: *"Fix any history $h$ with $\Delta J_{\mathrm{loop}}(h,p,q,t)>0$, strip active emergencies (by `O6`/`O7`) and clear any repair debts..."* Neither `O6` (physical ability to idle, `supplement.tex:38`) nor `O7` (stripping wish-only events, `supplement.tex:39`) nor any other clause in the 16-clause interface asserts that removing active emergency events or clearing repair debts preserves `Owes(h,p,q,t)`. Without explicit invariance axioms for both operations, Step (2) (`DynDecisive`, requiring `¬Emergency`), Step (4) (`DynClosedLoopFree`, requiring zero repair owed on any channel), and Step (5) (contrapositive of `M3(b)`, which otherwise yields only `Owes ∨ OwesRepair`) fail on general histories containing emergencies or open repair debts.
2. **Missing `PhysCan` hypothesis makes Theorem 1 literally false as stated (`supplement.tex:29, 38, 75-81, 89`):**
   Step (4) applies `L2` (`PhysCan(h,a) ∧ ¬CountsAgainst(h,a) ⇒ May(h,a)`) to deduce `May(h_R^*, idle(p))` without assuming `PhysCan(h_R^*, idle(p))`. Worse, if `PhysCan(h, idle(p)) = False` on a history with $\Delta J_{\mathrm{loop}}(h,p,q,t) > 0$, clause `O6` (*"owing implies physical ability to idle"*) forces `¬Owes(h,p,q,t)`, directly contradicting Theorem 1's universal conclusion for *"any finite history $h$ with $\Delta J_{\mathrm{loop}}(h,p,q,t) > 0$"*.
3. **Step (6) over-invokes `M6` on same-counterparty multi-bond histories (`supplement.tex:24, 34, 84, 90-91`):**
   Step (6) invokes `M6` to pull `Owes` back across `otherReleases(p,q,t)`, which appends `release(q',p,t',true)` for every distinct open channel `(q',t') ≠ (q,t)` — including a release by the *same promisee* `q' = q` on a *different term* `t' ≠ t`. Yet `M6` (`supplement.tex:34`) asserts invariance only under *bystander releases* (which `supplement.tex:24` lists as a distinct event class from promisee releases). Multi-bond reduction across distinct terms with the same promisee requires an explicit *other-channel release invariance* clause.
4. **Unproved reverse direction advertised in the core paper (`core_paper/main.tex:61` vs `supplement.tex:75-92`):**
   Core Paper Theorem 1 claims the biconditional `Owes ⇔ ΔJ > 0`. Supplement Theorem 1 states and attempts only the forward implication `ΔJ > 0 ⇒ Owes` and never proves `Owes ⇒ ΔJ > 0` (which requires the same unstated `¬Emergency`, zero-repair, `PhysCan`, and other-channel invariance hypotheses).
5. **Undefined "non-vacuous faithfulness" and domain bait-and-switch on strict weakness of `DynDecisive` (`main.tex:61-62`, `supplement.tex:48-51, 76, 93-97`):**
   - Neither manuscript defines *"non-vacuous faithfulness"* or *"full non-vacuous contrast"*.
   - The new `ImpersonalLive` construction for `L_imp` (`supplement.tex:48-51`) genuinely fixes Round 2's `M3(b)`/`M6` counterexample (once `M5` and `O5` are properly guarded; see P1.1) and satisfies `DynDecisive` without `DPPA`. **However, `L_imp` sets `Owes = False` identically and is therefore vacuous.**
   - Theorem 1 assumes non-vacuous faithfulness, and the scope note (`supplement.tex:95`) shifts back to *"over full non-vacuous realizations"* for the strict-strength claim. Yet over non-vacuous laws obeying `M3(a)` (where some promise `(p,q_0,t_0)` creates `Owes` and can coexist cleanly with an unrelied-on promise `(p,q,t)` without erasing `(p,q_0,t_0)`), **`DynDecisive` alone already refutes `¬Owes` on `(p,q,t)` without `DynClosedLoopFree`**: if `¬Owes(h,p,q,t)` held, `(p,q_0,t_0)` would be `p`'s sole obligation, so `M3(a)` would require `May(idle(p))` after `q_0`'s free release, directly contradicting `DynDecisive` on the still-open `(p,q,t)` bond.
   - **Required fix:** Explicitly state all preconditions (`PhysCan`, emergency/repair invariance or no-emergency/no-repair domain, other-channel release invariance, formal definition of non-vacuous faithfulness), prove the reverse implication `Owes ⇒ ΔJ > 0` (or narrow `main.tex:61` to `ΔJ > 0 ⇒ Owes`), and explicitly qualify that `L_imp` proves strict weakness of `DynDecisive` over *all* (including vacuous) 16-clause laws, not over non-vacuous realizations.

---

## 3. P1 — Major Formal, Code, Reproducibility, and Alignment Gaps

### P1.1 — Missing preconditions in `M5`/`O5` and incomplete Rival-4 proof
*Citations:* `supplement/supplement.tex:33, 37, 98-103`; `core_paper/main.tex:49`.
- `M5` (`supplement.tex:33`) states `¬May(h,e) ⇒ CountsAgainst(h,e)` without `PhysCan(h,e)`. Whenever `¬PhysCan(h,e)`, `O6` forces `¬May(h,e)` while `CountsAgainst(h,e) = False` in `L_sil` (and for non-idle acts in `L_dir, L_rel, L_imp, L_weak, L_inc`), violating `M5` as written. Add the `PhysCan(h,e)` guard explicitly.
- `O5` (`supplement.tex:37`) states *"missed deadline activates repair"* without specifying whether the trigger is `Owes(h,p,q,t)` or `ELive(h,p,q,t)`. If triggered by `ELive`, then `L_rel, L_inc, L_imp, L_weak, L_sil` all violate `O5`. Guard `O5` explicitly by `Owes(h,p,q,t)`.
- `main.tex:49` promises *"complete proofs in the Supplement"* for the four rivals, whereas `supplement.tex:98-103` supplies only a 5-line sketch. In particular, Rival 4 (*She Owes Him*) cites only `O2` and `ΔD = +√5/2`, which does not rule out symmetric mutual obligation (`Owes(W,Eli,Mara,t) ∧ Owes(W,Mara,Eli,t)`) without invoking `ΔJ = 0 ⇒ ¬Owes` (currently unproved in Theorem 1).

### P1.2 — `README.md` makes unimplemented claims and cites a nonexistent file
*Citations:* `verification_suite/README.md:25-26, 50`; `verification_suite/reproduce.py:53, 105-113`; `verification_suite/SHA256SUMS`.
- `README.md:26` asserts that `reproduce.py` computes the Shapley split-violation `(6 -> 3 + 3)` raising the split combined Shapley share from `3/2` to `5/3`. Although the arithmetic (`5/6 + 5/6 = 5/3 > 3/2` at `R = 5, e' = (3,3,1)`) is valid, **this calculation appears nowhere in `reproduce.py`, `check_paper.py`, `fixtures.json`, `supplement.tex`, or `economics.tex`**. Either implement and verify it in code and manuscripts, or remove the claim from `README.md`.
- `README.md:50` references `referee/CHANGELOG_REFEREE.md`, which **does not exist** in the bundle or in `SHA256SUMS`.
- `README.md:25` claims *"random port rotations"*, whereas `reproduce.py:53` checks a deterministic 6-angle list of real `SO(2)` rotations (not random and not general complex `SU(2)`).

### P1.3 — Residual `engine.py` / `blind_eval.py` bugs and modeling gaps
*Citations:* `verification_suite/engine.py:6-10, 153-155, 169`; `verification_suite/blind_eval.py:34-39, 59-64, 173-178`; `economics_paper/economics.tex:72-75`.
- **Unpatched tolerance and missing term check in `deceive` (`engine.py:153-155`):** While `free_yes` and `unconsented` now enforce exact float equality, `eval_moral_act("deceive", ...)` STILL checks `abs(shown_amt - actual_amt) > 1e-12` (permitting a `1e-13` lie) AND never checks `shown_term != actual_term` (so lying about the nature of a transaction at equal amount returns `may = True, wrongs = False`).
- **No history reducer in `engine.py`:** `engine.py:6-10` advertises mirroring enriched 2-term promise histories, `PLive`, `PRepairDue`, and `BoundaryDefect`, yet `engine.py` implements no history-state evaluator; `blind_eval.py` passes pre-decided booleans `live_promise_to_target=True/False` on `BT01, BT02, BT03, BT13, BT14, BT16` (and calls empty no-op actions `"trade"`, `"compete"`, `"love_share"`, `"gift"` on `BT10, BT13, BT15, BT25`). Narrow the `engine.py` docstring accurately or implement a minimal history reducer.
- **Debtor survival floor bypassed in `BT29` (`blind_eval.py:173-178`) and under-specified in `economics.tex:72-75`:** `BT29` never checks `reserve - amt < floor`; it calls `eval_moral_act("take", consent=None)`, which forbids *any* non-consensual taking (survival meds or luxury goods alike). Correspondingly, `economics.tex:72-75` does not explain how `UBP` specifically separates lethal survival-floor seizure from ordinary non-consensual debt collection (since `UBP` prohibits all unconsented taking).
- **`BT07` principal conflation (`blind_eval.py:59-64`):** Passes B's `$120` consequential replacement rental expense as `unpaid_live_principal` into `deadline_breach_to_repair(120.0)` even though A's promised performance was delivering a display, not `$120` cash (partially mitigated by the quantum note).

### P1.4 — Concrete `check_paper.py` lockstep bypasses and one remaining misses-first violation
*Citations:* `verification_suite/check_paper.py:48-105`; `core_paper/main.tex:43, 50, 96, 107`; `supplement/supplement.tex:121-138, 185`; `economics_paper/economics.tex:87-89`.
- **Remaining misses-first violation + unchecked third score (`core_paper/main.tex:96`):** Bullet 2 still writes `"drops the score to 28 out of 30 (2 misses)"` (exact matches before misses), and `check_paper.py:53-60` checks only the 2 occurrences of `"2 misses (28 out of 30)"` on lines 18 and 93. Corrupting `main.tex:96` to `"17 out of 30 (13 misses)"` passes `check_paper.py` undetected.
- **`re.DOTALL` cross-line bypass on gross base / net overdraw (`check_paper.py:67, 102`):** `rf"T\s*=\s*{base_T}\b.*?=\s*{net_over}\b"` with `re.DOTALL` allows corrupting `14 - 10 = 4` in `supplement.tex:121` to `14 - 10 = 999` because `.*?=\s*4\b` matches `= 4` inside `J(10) = 4.0500` on `supplement.tex:136`! Furthermore, corrupting `14 - 10 = 4` to `14 - 10 = 4.99` passes in both `supplement.tex:121` and `economics.tex:87` because `\b` matches before the decimal point.
- **Unbound labels & unchecked calculated values (`check_paper.py:48, 70, 105`):** Swapping the labels `"Shapley"` and `"proportional"` in `supplement.tex:123` or `economics.tex:89` passes `check_paper.py`; corrupting `ΔJ = 0.5` on `main.tex:43, 50, 107` passes; corrupting `J(10) = 4.0500`, `2J(2) = 0.5000`, `J(4)+J(1) = 1.1250`, FIFO `[1,2]` / LIFO `[2,1]`, or `v4(5,0,0) = (0,0)` in `supplement.tex:134-138` passes.
- **Optional party capture and unanchored status token (`check_paper.py:82-87`):** Because `(?:\({re.escape(c['expected_party'])}\))?` is optional (to tolerate `BT30` omitting `(none)` on `supplement.tex:185`), deleting every directed victim/creditor `(A)/(B)/(C)` from all 30 rows passes; and `[^\n]*MATCH` matches `MISMATCH` or `NOT MATCH`.

### P1.5 — Broken webpage poster asset, film-claim drift, and missing citations for the 14 published laws
*Citations:* `page/index.html:154`; `film/render_film.py:366-367, 391`; `film/TREATMENT_AND_STORYBOARD.md:29, 45, 54`; `core_paper/main.tex:19, 77`; `supplement/supplement.tex:125-138`.
- **Broken image reference (`page/index.html:154`):** `<video ... poster="../film/frame_m2.png">` points to a file that **does not exist** in the bundle or `SHA256SUMS` (only `frame_m3.png` and `frame_m6.png` exist).
- **Rendered film claim drift (`film/render_film.py:366-367, 391`; `mara_and_eli_draft.mp4` at `00:40–01:04`):**
  - Movement 4 prints `"THE ONE STATED INPUT (PAGE ONE): An unclosed cross-boundary bond counts decisively against walking away"` and then strikes out all four rivals — omitting the emergency/scarcity excuse, omitting the rest of `UBP` and `WCP`, and contradicting the papers' own Theorem 1 result that decisiveness alone does not defeat Rivals 1 and 3 (`L_imp`).
  - Movement 5 Card 1 (`Taking & Harm`, `render_film.py:391`) omits the self-defense exception that was added to `TREATMENT_AND_STORYBOARD.md:45` and `core_paper/main.tex:28-29`.
- **Uncited "14 previously published moral laws" (`main.tex:19, 77`, `supplement.tex:125-138`, `page/index.html:160`):** Carried over from Round 1 P1.1. None of the three manuscripts includes a bibliography citing where `V1`–`V14` were published or quotes the original statements of `V4, V7, V9, V11, V14` being audited.

---

## 4. P2 — Minor Presentation, Typesetting, and Sharpening Notes

1. **Internal production comment in public script (`film/render_film.py:12`):** Remove `"Zero mention of computer verification, zero citations to withdrawn work, zero AI clues."` Also fix stale path `drafts/film/render_film.py` in `verification_suite/requirements.txt:3`.
2. **Film visual collisions & minor omissions (`mara_and_eli_draft.mp4`, `frame_m3.png`, `frame_m6.png`):**
   - `00:04–00:08`: `"Origin end (Eli)"` / `"Receipt end (Mara)"` touch the person arcs.
   - `frame_m3.png` (right panel): port indicator line crosses through `"Eli"`, and the bond endpoint collides with `"M"` of `"Mara"`.
   - `01:00–01:04` (Movement 5, Card 5): `"debt = 0"` touches the circles.
   - `frame_m6.png` (Movement 6): aquifer box does not note that proportional `$240/$120/$60` requires the extra anonymous-splitting symmetry (unlike `TREATMENT_AND_STORYBOARD.md:54`, `page/index.html`, and the papers); `"4 units"` / `"3 units"` stay static while the trade token animates between Eli and Mara.
   - `01:20` (Movement 7): `"Delivered"` overlaps the top of Eli's outer circle.
3. **LaTeX typesetting & provenance harmonization:**
   - `core_paper/main.pdf`: page 4 contains only 3 trailing lines of Section 6; minor vertical tightening makes a clean 3-page paper.
   - `supplement/supplement.pdf` page 6: add `\raggedright\arraybackslash` to the `p{4.1cm}` status column to prevent stretched whitespace (`MATCH       (quantum`); include `(none)` on `BT30` (`supplement.tex:185`) so `check_paper.py` can require party tags on all 30 rows.
   - Harmonize provenance tags: `V11` is tagged `[Calculated]` in `main.tex:88`, `[Calculated / Model input]` in `supplement.tex:133`, and `[Model input / derived bound]` in `reproduce.py:153` / `fixtures.json:112` despite no `V11` computation in `reproduce.py`; `supplement.tex:13-17` defines 3 tags while `README.md` / `reproduce.py` define 4.
   - `tests/test_mutations.py:111`: docstring says `"all 7 manuscript corruptions"` while `corruptions` contains 8.
   - `economics.tex:32`: Input E2's upper bound `yield(inp,lab) ≤ M(inp+lab)` and `yield(0,0)=0` are never used in any proposition (Proposition 4 uses only an extra hypothesis `yield(0,lab)+1 < yield(1,lab)`).
   - `supplement.tex:70-73`: state explicitly that slot right-multiplication by `B(r_0^{-1})` fires only on an open slot (idempotent on already-closed slots).
   - `supplement.tex:103-107`: clarify in the `WCP` independence witness that `L_Full` treats `omitRescue` as distinct from closed-domain promissory `idle(p)` (or drops `DynClosedLoopFree` on life-threatening stranger emergencies).

---

## 5. Confirmed Sound Results Surviving Round-3 Audit

- **Physical Page-1 Placement:** Both Definition 1 (`UBP`) and Definition 2 (`WCP`) appear completely on physical page 1 of `core_paper/main.pdf`.
- **Holonomy & Reciprocal Cost Calculations:** `J(φ^2) = 0.5`, `D(φ^2) = √5/2 ≈ 1.1180`, left-unitary invariance `(UM)†(UM) = M†M`, right-unitary sign flip of `bondSkew`, and right-inverse closure `(UB(r_0))B(r_0^{-1}) = U` (`price = skew = 0`) are exact and clearly labeled as model inputs/calculations.
- **Identical-Counts Barrier (`L_inc`):** Sound across the 16-clause interface (modulo `M5`/`O5` guards).
- **Continuity-Free Cauchy Proof (`V13*`) & Commons Benchmarks:** The proof without continuity in `supplement.tex:112-119` is completely valid (including the boundary `x = T`); aquifer gross base `T = 14`, recharge `10`, net overdraw `4`, damage `420`, proportional `(240, 120, 60)`, chronological `(0, 210, 210)`, and Shapley `(3/2, 1/2)` vs proportional `(12/7, 2/7)` are all exact and consistent across manuscripts and `fixtures.json`.
- **Engine Fixes:** Non-canceling damage (`cap_loss > 0 or res_loss > 0`) and exact consent equality in `free_yes`/`unconsented` are genuinely fixed in `engine.py`.

---

**FINAL ROUND-3 VERDICT: HOLD** (resolve P0.1 and P1.1–P1.5 before public release).
