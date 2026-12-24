<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T04:52:13.546140+00:00, input_sha256=d332b9e0bfe2fa665c8ba1665f0c79541731d2bc831ad1504c779a1225e1cf0c -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`

`Engineering Utility Verdict: N/A (pure theory)`

Every numbered theorem, proposition and corollary checks out, provided Theorem 9(ii) is read with swaps independent across time steps, which its text does not say. The results are finite combinatorics, elementary unitary algebra, urn-chain moments and one Beta limit. Most are textbook facts, and the paper largely says so.

The paper does not derive a thermodynamic arrow from causal histories. The upward entropy drift comes from an assumed low-entropy start plus externally supplied random swaps, and no thermodynamic theorem uses the causal-history layer. I found no defect that breaks a theorem as intended. I did find a missing hypothesis, one false general remark, one probability attached to the wrong event and one undefined "[Proved]" number.

The most important problem is the missing across-step independence in Theorem 9(ii), because the statement is false as literally written.

## 2. Claims

| # | Claim (my words) | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Swapping adjacent disjoint events preserves length, local histories and touch counts, but not list position. | PROVED | Thm 1, Prop 1 | Correct and elementary. The converse is cited and needs unique labels, which is stated. |
| 2 | Net balances sum to zero while length grows. Net flux misses internal events, closed pairs and self-loops. | PROVED | Thms 2, 3 | Correct. Thm 3(iv) is true by definition, since a function of the balance depends only on the balance. |
| 3 | Event-ends determine flux, activity, internal and crossing counts. Account merging is a functor on schedules that keeps these counts but does not descend to traces. | PROVED | Thm 4, Prop 2 | Correct. The functor is an entrywise map on lists. |
| 4 | Distinct-account unitary exchanges compose to a unitary with exact reversal. The reversed event also cancels the ledger. Fine-grained entropy is constant. | PROVED, given unitarity as a premise | Sec. 4, Thm 5 | Correct. Unitarity is openly built into Definition 1. |
| 5 | A swap with a prepared environment resets a subsystem with no global erasure. | PROVED (map); heat cost cited | Prop 3 | Correct. No bath is modelled, and the paper says so. |
| 6 | Exact one-quantum ratios, coldness signs, strict log-concavity and modes for Models I and II. | PROVED | Thms 6, 7 | Correct, including ties and endpoints. |
| 7 | Model II at fixed sizes converges to Beta(N_A, N_B) and does not concentrate. | PROVED | Prop 4 | Correct. |
| 8 | Uniform measure on the symmetric Model I shell concentrates exponentially. | PROVED | Thm 8 | Correct. The Hoeffding version is cited. |
| 9 | Random distinct-pair swaps give exact moments, schedule typicality, an entropy lower bound and convergence. | PROVED only if swaps are independent across steps | Thm 9(ii), Prop 6 | Correct as intended. Thm 9(ii) omits the needed hypothesis (Problem 1). The final convergence step uses a cited theorem. |
| 10 | A fixed bijection preserves total-variation distance to uniform. Equilibrium has zero mean drift. Mixing fixes the drift sign up to an error. | PROVED | Prop 5, Thm 10, Cor 1 | Correct. |
| 11 | An entropy arrow follows from a low-entropy start plus schedule independence. | ASSUMED (both ingredients), with ARGUED linking prose | Secs. 5.1, 7 | The assumptions are admitted. "Therefore requires" is stronger than what is proved (Problem 5). |
| 12 | Excitation is energy, 0/1 coordinates are cell occupations, and multiplicity ratios are statistical weights. | IDENTIFIED / ASSUMED | Secs. 4, 5 | Tagged openly. Support is by analogy with standard models. A test would need a physical two-level system with measured exchange statistics, and none is proposed. |

## 3. Problems

I found no P0 defects. Problems 1 to 3 are literal errors. I grade them P1 because each has a local fix and no other result depends on the faulty wording.

**Problem 1 (P1). Theorem 9(ii) omits independence across steps.** `main.tex`, Theorem 9(ii).
- The text says that at each step one pair "is chosen independently of the initial state and uniformly from all" pairs. It never says the pairs at different steps are independent of each other.
- Counterexample: draw one uniform pair and reuse it at every step. Each step's pair is uniform and independent of x_0, yet y_2 = y_0 always, which contradicts eq. (21).
- The abstract, Proposition 6 and the counting statement over all C(2N,2)^t schedules show that independence was intended.
- Fix: write "chosen uniformly, independently of the initial state and of all other steps".

**Problem 2 (P1). A general remark about cell-permutation variance is false.** `main.tex`, Sec. 6.1, after Proposition 5.
- For any start with p = k/N ≠ 1/2, the paper says the centred variance "is smaller than the equilibrium variance by roughly 4p(1−p)".
- The exact ratio is 4p(1−p)·(2N−1)/(2N−2). This is below 1 only when |k − N/2| > √v, where v = N²/(4(2N−1)).
- Counterexample at N = 10, k = 6, c = 5, a macrostate the paper uses elsewhere: the variance is 4/3 ≈ 1.333, against v = 25/19 ≈ 1.316. At N = 50, k = 26 it is 6.367 against 6.313.
- The variance formula itself and the printed (40,10) example are correct.
- Fix: add the condition |k − N/2| > √v.

**Problem 3 (P1). A probability is attached to the wrong event.** `main.tex`, Sec. 6.3, multi-schedule bullet; also `README.md` and `check_paper.py`.
- The text describes "one schedule landing at |E_A − 25| = 10, whose single-draw probability is 1.21 × 10⁻⁴", with a 2.4% chance in 200 draws.
- That figure is the tail probability for |E_A − 25| ≥ 10. The probability of exactly 10 is 2·C(50,15)²/C(100,50) ≈ 1.00 × 10⁻⁴, which gives about 2.0%.
- `check_paper.py` hard-codes this sentence and fills it with the tail value, so the automated check confirms the mislabel.
- The fixtures store only the minimum entropy, so "one schedule" is not recorded there either.
- Fix: write "≥ 10", or change the numbers.

**Problem 4 (P1). "Typical history" and "time" in Section 6 depend on list order, which Section 2 calls non-invariant.** `main.tex`, Sec. 1(b), Thm 9(ii), Sec. 6.3, Fig. 3A.
- Typicality counts ordered schedules uniformly. That weights each causal trace by its number of linear orderings. At t = 2, a trace of two disjoint swaps gets twice the weight of a trace of two overlapping swaps.
- The result is therefore not typicality under a uniform count of causal histories.
- Fig. 3A plots entropy against list index. The endpoint is trace-invariant, but the intermediate curve is not, since reordering disjoint swaps changes intermediate states.
- The paper does not mention either point, although its framework is called clockless.
- Fix: state that the measure and the time axis belong to schedules, and that only the endpoint descends to traces.

**Problem 5 (P1). Some conditional results are stated unconditionally.** `main.tex`, Secs. 5.1 and 6.1.
- "Notice that (21)–(23) prove concentration and positive mean entropy drift directly from first principles." Eq. (23) gives positive drift only when its right side exceeds S_0. From a mode start the drift cannot be positive, by the paper's own Theorem 10(ii).
- "An asymmetric macroscopic arrow therefore requires an asymmetric initial boundary condition." This does not follow from closure under reversal. Theorem 10(i) covers a fixed bijection, and hence schedules independent of x_0. A state-dependent schedule can raise entropy from a uniform start. The paper itself names schedule independence as a second ingredient two paragraphs later.
- Fix: attach the conditions, and tag the second sentence [Argued].

**Problem 6 (P1). The title promises more integration than the paper delivers.** `main.tex`, title and Sec. 5.
- Title: "Thermodynamics and the Arrow of Time in Zero-Erasure Causal Histories".
- Section 5 says the thermodynamic theorems "do *not* follow from the Mazurkiewicz trace combinatorics or arrow-count conservation". The abstract calls the layers "logically independent".
- The body is candid. The title is not matched by any theorem joining the two layers.
- Fix: retitle, or prove one result that uses both layers.

**Problem 7 (P1). A "[Proved]" tail value is undefined.** `main.tex`, paragraph after Proposition 4.
- "Limiting tail 0.2835" for (N_A, N_B) = (2,4) is given with no centre or width. The code shows it means |E_A/U − 1/3| ≥ 0.2.
- Read by analogy with the preceding sentence, which is centred on U/2, the value would be 0.5026.
- Fix: write out the event.

**Problem 8 (P2). Reference and tag slips.**
- `README.md`, [Assumed] entry, cites "Theorem 9 and Proposition 5". It should be Proposition 6, since Proposition 5 is the total-variation invariance. The docstring of `verify_unequal_chains_and_pos_temp` in `engine.py` has the same stale number.
- Section 5 lists "Theorems 6–10 and Proposition 6" as independent of the trace layer and omits Propositions 4 and 5 and Corollary 1.
- Table 4 calls this whole block "finite proofs". Proposition 4 is an asymptotic limit and Theorem 7(iii) concerns differentiable functions.

**Problem 9 (P2). Code and text differ, or coverage is thin.**
- The paper's reversed event keeps the label ℓ_e. The code appends `_rev`. Keeping the label also makes labels repeat in h‖h^rev, which breaks the unique-label condition for the cited converse.
- `is_local_order_realizable` tests only acyclicity, not the consistency condition stated in Section 2.
- `run_random_swap_ensemble` says it verifies second-moment relaxation, but no empirical second moment is computed. The deterministic chain does check it.
- The "286 automated numerical consistency checks" include text labels, Yes/No cells and a figure filename.
- The bundled `main.tex` needs `recognitionphysics-paper.sty` and two figure files that are not in the distributed manifest, so it cannot be compiled from the package alone.

**Problem 10 (P2). Easy strengthenings are missed.**
- For unequal binary reservoirs the second moment also closes linearly with the first, with factor 1 − 4/N_tot. The code returns `None` there, and typicality is claimed only for the symmetric shell.
- With self-loops allowed, g_* descends to traces exactly when g is injective. This is sharper than a single counterexample.

**Problem 11 (P2). Wording and citations.**
- "Parts (iv) and (v) clarify why sharper hypotheses are needed than unqualified claims about S_0 < S_eq" answers a claim nobody makes in the paper. It reads as leftover revision dialogue.
- Exclusion and interchange are treated as synonyms. On 0/1 strings the process is exclusion; interchange tracks labelled particles.
- Feller and *The Book of Traces* are cited without page or theorem numbers.
- The abstract is too dense to serve as a summary.

## 4. What is solid

**Theorem 9(ii) moments, reworked** (N_A = N_B = U = N even, swaps independent across steps).
1. With k ones in A, k² pairs lower E_A and (N−k)² pairs raise it, out of N(2N−1).
2. With y = k − N/2, the mean step is −2Ny/[N(2N−1)] = −2y/(2N−1).
3. The mean squared step is (N²/2 + 2y²)/[N(2N−1)].
4. Hence E[Δ(y²)|y] = N/[2(2N−1)] − (2/N)y², with fixed point v = N²/[4(2N−1)].

Both formulas in (21) follow. The Chebyshev bound, the band entropy bound, the holding probability and detailed balance also hold.

**Theorem 7 thresholds, reworked.**
- Model I: E_A(N_B−E_B) > (N_A−E_A+1)(E_B+1) reduces to E_A(N_A+N_B+2) > (N_A+1)(U+1).
- Model II: the analogous reduction gives E_A(N_A+N_B−2) > (N_A−1)(U+1).
- Mode ranges, ties and endpoints are correct.

**Proposition 4, reworked.** The product of polynomial counts over the shell total gives p(u)/U + O(U⁻²) uniformly, so the weak limit is right. The Beta(2,2) tail 0.432, the Beta(2,4) distribution function, the variance 2/63 and the tail 0.2835 (about the mean) are correct.

**Proposition 6.** The mean recursion, detailed balance, aperiodicity, equal-size second moment and positive-temperature condition hold for the stated ranges. The threshold–mean gap formula, its (0,1) range and the 67/68 versus −2/897 example are correct.

**Other proofs.** Theorems 1–6, 7(iii), 8 and 10, Propositions 1–3 and 5, and Corollary 1 are complete as written. The PU†P reversal is correct.

**Numbers recomputed by hand.**
- Table 1, "Internal + boundary mix" row.
- Every exact ratio in Table 2, and most coldness entries.
- Table 3: the N = 4 and N = 10 peaks, totals and tails, plus selected bounds.
- g(100) = 232,792,560 is consistent with lcm(1,…,20), whose prime powers sum to 97.
- Section 6.3: means, second moments, the Chebyshev bound, 93.68%, and 53.293.
- The N = 4 enumeration totals, including +20.142 and 18 strict decreases.

**Package bookkeeping.** The counts of 58 fixtures, 119 assertions, 151 quotients, 90 boundary pairs, 286 + 26 manuscript checks and 10 mutations agree with the source. The entries in `SHA256SUMS` match the manifest.

**Attribution and disclosure.** The paper states that many ingredients are textbook results. It also discloses the infinite-temperature symmetric shell, the external schedule randomness and the lack of Model II dynamics.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Trace invariance | 0.99 | Short induction, checked. |
| 2. Conservation and flux blindness | 0.99 | Direct counting. |
| 3. Event-ends and functor | 0.99 | Entrywise identity, checked. |
| 4. Unitary reversal | 0.99 | Basis change rechecked. |
| 5. Swap reset | 0.99 | Four-state evaluation. |
| 6. Ratios and modes | 0.99 | Re-derived, including edge cases. |
| 7. Beta limit | 0.98 | Re-derived. |
| 8. Static concentration | 0.99 | Each inequality checked. |
| 9. Random-swap results | 0.02 literal; 0.98 with across-step independence | A counterexample defeats the literal Theorem 9(ii). |
| 10. Equilibrium invariance | 0.99 | Re-indexing and oscillation bound checked. |
| 11. The two stated ingredients give upward mean drift in Model I | 0.95 | Holds when the bound in (23) exceeds S_0; "requires" is only argued. |
| 12. Physical identifications | Not assigned | Model choices with no test offered. |

**Work as a whole: 0.96.** This is my probability that every numbered theorem, proposition and corollary is correct once Theorem 9(ii) states independence across steps. It does not cover novelty, physical relevance, the unnumbered remarks (some are wrong, as listed above) or an actual run of the code.

## 6. What would change my mind

**Upward**
- Problems 1 to 7 fixed as described. I would then accept the mathematics without reservation, at its stated finite scope.
- A theorem that needs both layers, for example typicality or drift under a measure defined on causal traces. That would justify the title.
- Autonomous dynamics, without an external random schedule, shown to produce the same drift.

**Downward**
- An error in a numbered proof under its intended hypotheses.
- A clean run whose fixtures disagree with the shipped values.
- Evidence that a result listed as specific to this paper already appears in reference [1] or the trace literature without credit.

## 7. Not checked

- **Code execution.** I had no way to run anything. The PASS lines, the seeded simulation outputs, the d_TV values and the hashes were read, not reproduced. I would need the environment and pinned packages.
- **The from-scratch build and test suite.** I read the logic only. I could not confirm that the pinned versions install.
- **Figures.** The PDF figure files were not supplied. I saw only captions, plotting code and extracted text.
- **Reference [1].** Its Theorem 3, eq. (7) and account definitions are relied on but were not supplied, so I cannot judge overlap or novelty against it.
- **External citations.** Titles, volumes and DOIs were not looked up. The ones I recognise look right from memory. I would need the sources to confirm that the 1977 Mazurkiewicz report contains the projection theorem, and that Feller states the beta-binomial variance.
- **The cutoff constant ½N ln N.** It is tagged [Argued]. The time-change reasoning is plausible and consistent with the mean-relaxation rate, but I did not prove it.
- **The end of the extracted PDF text.** It is truncated in the last references. I used `main.tex` for those entries.
