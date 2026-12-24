<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T05:01:39.848763+00:00, input_sha256=87f2637fe5a94033a12b0d730d965defd42dee1d8c6cd4003aa474a5162bbcda -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: N/A (pure theory)`

Every theorem, proposition and corollary in the manuscript follows from its stated hypotheses. I found no false proof, no broken hypothesis, and no numerical mismatch between the text, the tables and the companion outputs.

What is established is a set of finite combinatorial and probabilistic facts. For two-reservoir binary-cell systems under independent, uniformly random pair swaps, the mean relaxes exactly. In the half-filled equal-size case, most swap schedules carry a separated start into the equilibrium band.

Not established, and openly disclaimed, are the origin of the low-entropy start, equilibration without external randomness, and any dynamics for the oscillator model. No theorem makes the causal-history layer bear on the thermodynamic layer. Most components are textbook results, and the paper says so for most of them.

The most important problem is attribution. The Beta-limit result (Proposition 4) is a classical limit law, yet it appears under "What is specific to this paper" with no citation. Acceptance assumes the two P1 items below are corrected; neither affects a proof.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Swapping adjacent disjoint events preserves history length, each account's local history, and subsystem touch counts. List position is not preserved. | PROVED | Thm 1, Prop 1 | Complete for finite schedules. The converse is cited, not proved, and is tagged so. |
| 2 | Total directed balance is always zero while length grows. Net flux misses internal events, closed pairs and self-loops. A balance-only ledger cannot distinguish a cancelled history from an empty one. | PROVED | Thms 2, 3 | Correct and elementary. Part 3(iv) is true by construction, because the rule is defined to see only the balance. |
| 3 | Event-ends determine activity, flux, internal and crossing counts. Account merging is functorial on schedules, preserves these counts on preimages, is non-injective, and does not descend to traces. | PROVED | Thm 4, Prop 2 | Complete. The trace counterexample is valid. |
| 4 | Unitary pair exchanges compose to an invertible, norm- and entropy-preserving map. The reversed event cancels both operator and balance. A swap with a prepared environment resets the subsystem. | PROVED (mathematics); IDENTIFIED (calling this "zero erasure") | Thm 5, Prop 3 | Standard linear algebra, and labelled as such. Unitarity is a premise, admitted explicitly. The Landauer cost is cited. |
| 5 | Exact one-quantum ratios, coldness sign regimes, favored direction, strict log-concavity and modes for both reservoir models. | PROVED | Thms 6, 7 | Correct, including ties. One endpoint check is asserted, not shown (P2-7). |
| 6 | At fixed sizes, the Model II energy fraction converges to Beta(N_A, N_B) and does not concentrate. | PROVED | Prop 4 | Correct. A classical result, unattributed. |
| 7 | Exponential concentration of the uniform measure on the half-filled equal-size Model I shell. | PROVED | Thm 8 | Correct for N_A = N_B = U = N even. Hoeffding's sharper bound is cited. |
| 8 | A fixed bijection leaves the microstate total-variation distance to uniform unchanged. | PROVED | Prop 5 | Correct and standard. |
| 9 | Under random pair swaps: exact first and second moments, schedule typicality, a mean-entropy lower bound, and convergence. | PROVED, given ASSUMED independent uniform swaps | Thm 9 | Correct. The assumption carries the irreversibility and is stated explicitly. Typicality is a Chebyshev bound of order 1/N, not exponential. |
| 10 | Mean relaxation and convergence for general binary pairs, with the second moment for equal sizes. | PROVED, same assumption | Prop 6 | Correct. No typicality or entropy-increase theorem is stated here. |
| 11 | Zero mean entropy drift from the uniform ensemble, non-increase from the mode, a drift-sign bound under mixing, and nonnegative total drift off the mode. | PROVED | Thm 10, Cor 1 | Correct. Part (v) needs a distance bound ε, which the paper supplies at finite t only numerically. |
| 12 | Excitation is energy; 0/1 coordinates are cell occupations; microstates are equally weighted; the start is low-entropy. An arrow requires an asymmetric boundary condition. | IDENTIFIED / ASSUMED; the last is ARGUED | Secs 4, 5.1 | Premises are disclosed. A test would be a two-level system with randomized resonant pair exchange, checking the per-swap mean factor 1 − 2/(N_tot − 1) and hypergeometric occupation statistics. |

## 3. Problems

**P0:** none found.

### P1

**P1-1. The Beta limit is unattributed and listed as specific to this paper.**
- *Location:* `main.tex` Section 1, Proposition 4, and Table 4 (fourth row); README, "Epistemic Provenance".
- *Problem:* Section 1 lists the standard results being reproved, and the Beta limit is not among them. Item (b) of "What is specific to this paper" instead includes "fixed-size non-concentration limits for Model II oscillator reservoirs". Section 5.3 itself calls the law "beta-binomial". Convergence of a beta-binomial fraction to its Beta law is the classical Pólya-urn limit.
- *Fix:* Cite a standard source, add the result to the textbook list in all three places, and describe the contribution as its application to Einstein-solid reservoirs.

**P1-2. The provenance ledger omits the paper's main physical argument.**
- *Location:* `main.tex` Section 5.1 versus Table 4 and README.
- *Problem:* Section 5.1 tags as [Argued] the statement that "an asymmetric macroscopic arrow requires an asymmetric initial boundary condition". The [Argued] entries in Table 4 and the README list only the ½ N ln N cutoff scaling. This is the paper's central arrow-of-time statement, and the paper presents its epistemic accounting as a feature.
- *Fix:* Add the claim to both ledgers. Part of it can be upgraded: Theorem 10(i) already proves that a uniform initial law gives zero mean entropy drift under any bijection chosen independently of the state. A non-uniform initial law is therefore necessary for nonzero mean drift.

### P2

1. **Scope wording exceeds the theorem.**
   - *Location:* Section 7, item 1.
   - *Problem:* It says that "on symmetric equal-size shells" one obtains typicality and the entropy bound (23). Theorem 9 assumes N_A = N_B = U = N even, while Proposition 6(iii) uses "equal-size" for arbitrary U.
   - *Fix:* Write "half-filled", or add the one-line corollary: Proposition 6(iii) plus Chebyshev gives typicality for every U. That would also cover positive-temperature pairs, which the current typicality theorem does not.

2. **"All" is too strong for the manuscript check.**
   - *Location:* Section 1(c), "all tabulated and reported finite calculations … checked directly against the manuscript source".
   - *Problem:* `check_paper.py` does not anchor the drift −2/231, the comparison "25.5 vs. 25", the RNG seeds, or the claim that every crossing 0 < c < 10 gives negative drift. The first two are correct by my own calculation. The Reproducing section describes the coverage accurately.
   - *Fix:* Match the wording used in the Reproducing section.

3. **The two layers are never exercised together.**
   - *Problem:* The abstract honestly calls them "logically independent", but no calculation reports history quantities for a swap trajectory.
   - *Fix:* Report activity, flux, internal and crossing counts for reservoir A on the 400-swap schedule, alongside the change in E_A. This would make the pairing concrete and show that arrow flux differs from energy transfer.

4. **"Erasure" is never defined.**
   - *Location:* the title, Theorem 5 and Proposition 3.
   - *Problem:* It functions as a synonym for non-injectivity. Theorem 5 concerns amplitudes in ℂⁿ, where no bits have been specified.
   - *Fix:* Add a one-line definition. Also note that the 0/1 vectors in Section 4 are not normalized quantum states.

5. **The recurrence estimate lacks a time unit.**
   - *Location:* Section 6.1.
   - *Problem:* The frequency 1/g(100) is per application of F_h, not per swap. For a 400-swap h, the per-swap figure is about 1.1 × 10⁻¹¹, roughly eighteen orders above p_start, not "more than twenty". In addition, "at least … ≈ 4.30 × 10⁻⁹" rounds a lower bound upward, whereas the README uses 4.29.
   - *Fix:* State the unit and round down.

6. **Untagged claim.**
   - *Location:* the remark after Theorem 9.
   - *Problem:* "Requires t = Θ(N²)" has a proved lower half, from the displayed total-variation bound. The upper half is neither proved nor tagged.
   - *Fix:* State the lower bound only, or tag it.

7. **Omitted endpoint step.**
   - *Location:* the proof of Theorem 7(i), "checking endpoints confirms".
   - *Fix:* Add the argument. With θ_A and θ_B the two thresholds, θ_A + θ_B = U + 1 and θ_B < N_B + 1, so θ_A > U − N_B. Also 0 < θ_A < min(N_A, U) + 1.

8. **Small gaps in the history section.**
   - The label set is unspecified, although the functor and the relabelling (ℓ^rev)^rev = ℓ need a fixed set with a suitable involution.
   - Theorem 4(v) omits I_B and X_B, which are invariant by the same argument.
   - The abstract's "disjoint additivity" should name activity and flux only, because internal and crossing counts are not additive.

9. **Code fidelity.**
   - *Location:* `model/engine.py`.
   - `verify_ledger_and_operator_reversal` stores reversed events with the forward `op_key`. The operator and balance checks therefore run on different representations.
   - Several docstrings and names say "exact" for double-precision chain results that the manuscript correctly calls "numerical".

10. **Test coverage.**
    - The Beta limit is checked at one U, with tolerance 5 × 10⁻³ and no convergence-rate check.
    - The 0⁰ edge cases (N = 2, N_tot = 3) and the threshold gap over a parameter grid are not exercised.

11. **Table 3 caption.** It says pointwise checks are "recorded" in `fixtures.json`. The file stores only the number of k values checked and the maximum excess.

12. **Internal-process residue.**
    - An `engine.py` comment reads "Counterexamples to unqualified "requires" and "yields"".
    - Test `T09_whole_containment_vs_coarse_merge` involves no coarse merge.
    - The manuscript uses "manuscript-corruption test suite" and "sentence-anchored prose values".
    - The "exclusive event-assignment" aside in Theorem 4(ii) has no context.

13. **Horizon entropy.** Section 7, item 3 has no connection to any result in the paper and could be cut.

## 4. What is solid

I reworked the following by hand from the supplied text.

**Theorem 9(ii), moment recursion** (N_A = N_B = U = N even, independent uniform distinct pairs).
- With E_A = N/2 + y, a downward step pairs a one in A with a zero in B, giving (N/2 + y)² of the N(2N − 1) pairs. An upward step has (N/2 − y)².
- The difference gives E[Δy | y] = −2y/(2N − 1).
- The sum gives E[(Δy)² | y] = N/[2(2N − 1)] + 2y²/[N(2N − 1)].
- Hence E[Δ(y²) | y] = N/[2(2N − 1)] + (2 − 4N)y²/[N(2N − 1)] = N/[2(2N − 1)] − (2/N)y².
- The fixed point is v = N²/[4(2N − 1)] and the contraction factor is 1 − 2/N, as stated.
- At N = 50, t = 400 this gives a mean of 25.0071 and a second moment of 6.31318, matching the fixtures.
- The entropy bound (23) follows. It is non-vacuous from (N, 0) for every even N ≥ 2 at large t, taking δ close to ½.

**Proposition 6** (N_tot ≥ 3).
- The k² and Uk terms cancel in p₊ − p₋, leaving −2(k − μ_A)/(N_tot − 1).
- For equal sizes, the constant term equals (2/N)v_U with v_U = U(2N − U)/[4(2N − 1)].
- Irreducibility, aperiodicity and detailed balance all hold.
- The threshold gap formula is correct and lies in (0, 1). At (200, 100, 100) it equals 503/906. At E_A = 67 the drift is −2/897 and the ratio is 67/68.

**Theorem 7.** Both threshold inequalities and both mode formulas are correct. For (20, 40, 60) the threshold is 1159/58 ≈ 19.98, so the mode is 19 while the mean is 20.

**Theorem 8.** The product identity, the bound m + j ≤ N, the squaring step and the count of at most N tail terms are all valid.

**Proposition 4.** The expansion is uniform on [0, 1], and the variance limit follows because the variable is bounded.
- For Beta(2,2), the limiting tail is 0.432. The finite value at U = 1000 is 2 × 36,406,251 / 167,668,501 = 0.43426.
- For Beta(2,4), the limiting tail is 0.28355 and the variance is 2/63.

**Theorem 10 and Corollary 1.** Both are correct as stated, for any finite shell and any macrostate partition.

**Other checks.**
- *Theorems 1–6 and Propositions 1–3, 5:* each proof is complete under its hypotheses.
- *Tables:* I recomputed every exact ratio in Table 2, both bound columns of Table 3, the exact tails at N = 4, 10 and 20, and the mixed row of Table 1. All agree.
- *Counterexamples:* the N = 4 class-mean drifts for c = 1 and c = 2 (0.283, 0.405) and the 70-state bijection drift (−0.347) are correct.
- *Inventory counts:* 58 fixtures, 119 assertions, 151 quotients, 90 boundary pairs, and 286 + 26 manuscript checks all match a count from the source.
- *Checksums:* the entries in `SHA256SUMS` match those in the manifest.

**Cutoff scaling (ARGUED).** The heuristic is sound. The crossing probability N/(2N − 1) does not depend on the state, so the walk is an exact constant-laziness version of the standard urn. This could probably be turned into a short proof.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Trace invariance | 0.99 | Short complete induction |
| 2. Conservation and blindness | 0.99 | Elementary counting |
| 3. Event-ends, functor, trace failure | 0.98 | Direct verification; only minor formal gaps about labels |
| 4. Unitary reversal and swap reset | 0.98 | Standard algebra, rechecked, including P U† P |
| 5. Coldness, direction, modes | 0.98 | Algebra redone; endpoints supplied |
| 6. Beta limit | 0.98 | Proof valid; finite value reproduced |
| 7. Static concentration | 0.99 | Each inequality rechecked |
| 8. Bijection invariance | 0.99 | One-line argument |
| 9. Random-swap moments, typicality, entropy bound | 0.98 | Full rederivation, conditional on the stated swap assumption |
| 10. General binary pairs | 0.98 | Full rederivation, same condition |
| 11. Equilibrium invariance and drift bounds | 0.99 | Re-indexing and a standard bound |
| 12. Physical identifications and the boundary argument | 0.85 as disclosed modelling premises | Reasonable and labelled, but not testable from this material |

**Work as a whole: 0.95.** This is my probability that every numbered theorem, proposition and corollary is true under its stated hypotheses, and that every tabulated value matches the companion output to the displayed precision. It does not measure novelty, or whether real matter behaves like these models.

## 6. What would change my mind

**Downward:**
- A counterexample to any numbered result within its hypotheses.
- A from-scratch run that fails, or that produces values different from the shipped fixtures.
- Evidence that the cited Bernoulli-Laplace cutoff constant or beta-binomial variance is misquoted.
- Evidence that other results listed as specific to this paper, such as the coarse-graining counterexample, already appear in the literature.

**Upward:**
- Attribution of the Beta limit and a complete [Argued] ledger entry.
- Typicality and entropy-increase statements for positive-temperature pairs, and ideally for unequal sizes.
- A result in which causal-trace structure constrains relaxation, for example a bound in terms of causal depth instead of schedule length.
- A proof of equilibration for a fixed, non-random local dynamics.

## 7. Not checked

- **Code execution.** I ran nothing. Agreement with code rests on reading the source, comparing it with the shipped fixtures and transcript, and hand calculation. Confirming it needs a clean run with the pinned packages.
- **Simulation-only numbers.** The fixed-schedule trajectory, the 200-draw ensembles and the 200-schedule averages depend on the random generator. I checked only that they are statistically plausible and consistent across files. The numerical total-variation distances agree with a rough Gaussian estimate, but I did not reproduce them exactly.
- **g(100) = 232,792,560.** I read the algorithm but did not run it.
- **Checksums.** I compared listed strings and did not recompute hashes.
- **Figures and typesetting.** The figure PDFs and the style file were not supplied. I reviewed captions and plotting code only.
- **Truncated text.** The end of `main.tex` and the end of the extracted PDF text, both in the bibliography, were cut off.
- **References.** I could not open any source. In particular, I could not confirm Theorem 3 and equation (7) of the companion preprint, its DOIs, or whether the cited Feller volume contains the beta-binomial variance formula. Page-level citations would help.
- **Novelty.** Judging it properly needs a literature search, which this room does not allow.
