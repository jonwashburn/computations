<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T04:10:15.576652+00:00, input_sha256=88056c967c7ba0cd80cec313dadecf59a10b815feb988e016b8972510e14c8ae -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

The numbered finite results are almost all correct, and their proofs are complete under the stated hypotheses. These cover schedule and event-end bookkeeping, unitary composition, exact binomial and multiset ratios and modes, a Stirling-free concentration bound, and exact moment recursions for random pair swaps. Most are textbook facts. The introduction and Table 4 say so, but the abstract does not.

One clause inside a proposition is false. Proposition 5(iii) says that choosing 0 < U < N − 1 puts both reservoirs and the equilibrium mode strictly at positive temperature, and it does not. This is the most important problem. It is local, has a one-line fix, and no reported number depends on it.

The paper does not establish an arrow of time from causal histories. The two layers are logically independent, as the paper states. The upward drift comes from an assumed low-entropy start plus assumed external random swaps. General Model II non-concentration is announced as proved but shown only for N_A = N_B = 2.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Event count and local histories are trace invariants; list position is not | PROVED | Thm 1, Prop 1 | Correct for finite schedules. The converse is cited. Depth invariance is stated without proof and has no Table 4 entry. |
| 2 | Net balance is always zero while length grows; net flux misses internal activity | PROVED | Thms 2, 3 | Correct and elementary. Thm 3(iv) holds by definition, because f is assumed to depend only on b. |
| 3 | Event-ends determine activity, flux, internal and crossing counts; push-forward is a functor on schedules but does not descend to traces | PROVED | Thm 4, Prop 2 | Correct. The counterexample is valid. |
| 4 | Unitary schedules are invertible and entropy preserving; swap gives a subsystem reset without global erasure | PROVED, with unitarity ASSUMED (admitted) | Thm 5, Prop 3 | Correct. The Landauer cost is cited, not derived. |
| 5 | Exact coldness ratios, sign regimes, one-quantum criterion, log-concavity, modes | PROVED | Thms 6, 7 | Correct, including ties and endpoints. Thm 7(iii) needs only differentiability and concavity, as stated. |
| 6 | Model II does not concentrate at fixed N_A, N_B as U → ∞ | PROVED for (2,2) only | Sec. 5.3 | The general statement is true but not proved in the text. |
| 7 | Exponential concentration under uniform measure | PROVED | Thm 8 | Correct for N_A = N_B = U = N even. |
| 8 | A fixed bijection leaves microstate total-variation distance to uniform unchanged | PROVED | Prop 4 | Correct and standard; labelled as standard. |
| 9 | Moment formulas, schedule typicality, entropy lower bound, convergence under random swaps | PROVED given ASSUMED random swaps independent of the start | Thm 9 | Correct. The assumption carries the conclusion and is declared. The cutoff constant is ARGUED and labelled so. |
| 10 | Extension to general binary reservoirs, including positive-temperature pairs | PROVED, except one false clause | Prop 5 | Eqs. (24), (25) and convergence are correct. The closing positive-temperature clause is false. |
| 11 | Zero mean drift from equilibrium; total-variation control of drift sign | PROVED | Thm 10, Cor 1 | Correct. Parts (ii)–(iv) are near-immediate from the definition of a maximum or an inverse. |
| 12 | Excitation is energy, ln(multiplicity) is entropy, 0/1 coordinates are occupations, equal weighting, low-entropy start | IDENTIFIED / ASSUMED | Secs. 4, 5, 5.1 | Admitted explicitly. No observational test is offered. A test would be relaxation of a two-reservoir spin-type system toward the predicted mean and variance. |

## 3. Problems

**P0-1. False clause in Proposition 5(iii).** `main.tex`, Prop. `prop:gen_binary`(iii).

The text says: "choosing 0 < U < N − 1 places both reservoirs and the equilibrium mode strictly in the ordinary positive-temperature regime (β₊ > 0)." The proof never addresses this sentence. Theorem 6 requires E < (N − 1)/2 for β₊ > 0, and U < N − 1 does not give that for each reservoir.

- **Failure away from equilibrium:** take N = 50, U = 40 and start (40, 0). Then β₊(50, 40) = ln(10/41) = −1.411. This value appears in the paper's own Table 2, row (10, 40).
- **Failure at the mode:** take N = 3, U = 1. The only macrostates are (1, 0) and (0, 1), and β₊(3, 1) = ln(2/2) = 0. The same happens at the tied mode for N = 5, U = 3.

*Fix:* use U < (N − 1)/2 to cover every macrostate. For the mode alone, use ⌈U/2⌉ < (N − 1)/2. The worked example (N = 50, U = 20) satisfies the corrected condition, so its numbers stand.

**P1-1. Model II non-concentration is claimed more generally than proved.** `main.tex`, Sec. 5 scope bullet, Sec. 5.3; `README.md`.

The bullet says the paper will "prove below that Model II does not concentrate at fixed N_A, N_B as U → ∞". The proof covers only N_A = N_B = 2. The cited variance formula extends this to equal sizes, not to unequal ones.
*Fix:* restrict the claim, or add the short general limit to Beta(N_A, N_B).

**P1-2. Reversal does not reverse the directed ledger.** `main.tex`, Sec. 4 and Sec. 5.1.

The paper defines e^rev = (src, dst, U†, ℓ), keeping source and destination. The operator is inverted, but bal(h^rev) = bal(h), so flux over h ‖ h^rev doubles instead of cancelling. The claim that the exchange laws "treat forward and backward time directions symmetrically" therefore holds for state operators only. It does not hold for the debit/credit structure that Section 3 is built on.
*Fix:* say this explicitly, or define e^rev = (dst, src, PU†P, ℓ), where P is the 2×2 swap. That gives the same lifted inverse and negates the flux.

**P1-3. Proposition 5 has no numerical coverage at unequal sizes.** `model/engine.py`, `general_binary_swap_chain`; `tests/test_adversarial.py`.

The function is called only with N_A = N_B = 50, U = 20. The advertised extension to arbitrary (N_A, N_B, U) is never exercised. When n_a ≠ n_b, the code sets `exact_second = second_moment_z2`, so it would return a computed value under an "exact" key with no check.
*Fix:* add several unequal cases, and return no "exact" second moment where there is no formula. Also add a sign check for the positive-temperature condition, which would have caught P0-1.

**P1-4. Directly relevant literature is missing.** `main.tex`, Secs. 6.1 and 7.

The swap dynamics is the interchange / symmetric exclusion process on the complete graph, but it is not named as such. Existing cutoff results for that process may replace the [Argued] constant. Open frontier 2 also cites none of the work on canonical typicality, equilibration of closed quantum systems, or eigenstate thermalization. This point rests on my general knowledge, not on the room.

**P2-1. One-sided bounds are rounded in the wrong direction.** `main.tex`, Secs. 5.3 and 6.3; `README.md`.

| Printed | Computed value | Safe rounding |
|---|---|---|
| Chebyshev "≤ 0.0317" | 0.0317164 | 0.0318 |
| Chebyshev "≤ 0.0631" | 0.0631318 | 0.0632 |
| "at least 93.69%" | 93.6868% | 93.68% |
| README recurrence frequency "≥ 4.30 × 10⁻⁹" | 4.2957 × 10⁻⁹ | 4.29 × 10⁻⁹ |

The second and third statements are true, since the exact tail is 1.21 × 10⁻⁴. None of the printed figures follows from the bound cited for it. `check_paper.py` enforces nearest rounding and so locks in the first three.

**P2-2. An out-of-band sample is not disclosed.** `main.tex`, Sec. 6.3; `fixtures.json` F53.

The minimum final entropy over 200 random schedules, 56.885, equals S(15) = S(35) exactly. At least one schedule therefore ended at |E_A − 25| = 10, outside the strict band. The exact probability per schedule is 1.21 × 10⁻⁴, so seeing at least one in 200 has probability about 2.4%. This is compatible with chance but deserves a sentence.

**P2-3. Edge cases in Proposition 5 and the abstract.**
- At M = 3, t = 0, eq. (24) needs the convention 0⁰ := 1, which is stated only for part (iii).
- At M = 2, U = 1, the factor is −1. The mean oscillates and the chain is periodic, so "arbitrary binary reservoirs" in the abstract is slightly too broad.

**P2-4. Favoured direction and mean dynamical flow are never related.** Secs. 5.3 and 6.1.

Theorem 7 switches at (N_A + 1)(U + 1)/(N_A + N_B + 2), while the drift in Prop. 5 switches at N_A U/(N_A + N_B). These can differ at the mode. For (N_A, N_B, U) = (2, 20, 10) and E_A = 1, mean flow is A → B although that step has multiplicity ratio 11/20. Since the introduction opens with heat flowing from hot to cold, the relation should be stated.

**P2-5. Framing.**
- The title suggests thermodynamics arising "in" causal histories, but no thermodynamic theorem uses the trace structure. The abstract and Sec. 5 do disclose this.
- The abstract says "we prove" for modes, moment recursions and invariance without saying they are standard.
- Contribution (b) promises finite bounds for "both" reservoir types, but the concentration bounds cover Model I only.

**P2-6. Controls that cannot fail.** The "max ΔS = 0" mode control (T64, T69, Fig. 3A) is guaranteed because S* is the maximum. It checks the code, not the physics, and should be described that way.

**P2-7. Stale text and jargon in the code.** `engine.py` and `reproduce.py` still say "54 fixtures" while 56 are asserted. `engine.py` says "binary distinction-cell reservoirs", a term absent from the paper. Test T09 is named "whole_containment_without_integration".

**P2-8. Notation and wording.**
- M denotes both the macrostate map and N_A + N_B.
- E denotes excitation, environment and an event subset.
- "Exact" is used for Markov-chain values computed in double precision.
- The sentence on E_B ≥ (N_B − 1)/2 should exclude E_B = N_B, where β₊ is undefined.

## 4. What is solid

**Second-moment recursion (Theorem 9(ii)), reworked.** With k = N/2 + y, crossing swaps give p₋ = k²/[N(2N−1)] and p₊ = (N−k)²/[N(2N−1)].
- p₊ − p₋ = −2y/(2N−1).
- p₊ + p₋ = N/[2(2N−1)] + 2y²/[N(2N−1)].
- E[Δ(y²)] = −4y²/(2N−1) + p₊ + p₋ = N/[2(2N−1)] − (2/N)y².
- The fixed point is v = N²/[4(2N−1)] and the factor is 1 − 2/N, as printed.
- At N = 50, t = 400 this gives 25.0071 and 6.31318, matching the fixtures.

Holding probability, detailed balance and the entropy bound (23) also check. Scope: N_A = N_B = U = N even, with independent uniform distinct-pair swaps.

**Mode formula (Theorem 7(i)), reworked.** Substituting E_B = U − E_A cancels the quadratic terms and leaves E_A(N_A + N_B + 2) > (N_A + 1)(U + 1). The paper only says that endpoints were checked, so I checked them.
- The threshold is below both N_A + 1 and U + 1.
- For U = N_B + j, its excess over U − N_B is proportional to (N_B + 1)(N_A + 1 − j) > 0.
- The floor and the two-point tie therefore always lie in the admissible range.

Theorem 7(ii) checks in the same way for N_A, N_B ≥ 2.

**Theorem 8.** The product identity, the use of m + j ≤ N, the sum Σ(2j − 1) = k², and the count of at most N tail indices are all correct.

**Proposition 5, equations (24) and (25), and convergence.** Correct for the stated ranges, apart from the 0⁰ convention at M = 3, t = 0.

**N = 4 enumeration, reproduced by hand.**
- ΔS = ln 36 from (4, 0) implies crossing count 2.
- Then exactly 18 of the 36 mode states leave the mode: 16 to E_A ∈ {1, 3} and 2 to E_A ∈ {0, 4}.
- The total is 16 ln(36/16) + 2 ln 36 = 20.142, as reported.
- The class-mean drift +0.283 at c = 1 also reproduces.

**Model II example.** The limit 0.432 is correct. The U = 1000 value is 436875012/1006011006 = 0.43426, as reported.

**Tables.**
- Table 1's mixed and merged rows are correct.
- All 17 exact ratios in Table 2 are correct.
- In Table 3, I recomputed the N = 4 row, the N = 10 tail, and the Hoeffding column for N = 4, 50, 100 and 200. The remaining entries agree with the shipped fixtures.

**Other items.**
- Theorems 1–6 and 10, Propositions 1–4 and Corollary 1 are correct as stated.
- The counts of 151 quotient checks, 90 boundary checks, 110 assertions and 310 manuscript checks are consistent with the code.
- The listed SHA-256 values agree between the manifest and `SHA256SUMS`.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Trace invariance | 0.99 | Short complete induction |
| 2. Conservation and blindness | 0.99 | Elementary; (iv) is true by definition |
| 3. Event-ends and functor | 0.99 | Verified entrywise |
| 4. Unitary reversibility and reset | 0.99 | Standard linear algebra |
| 5. Coldness and modes | 0.99 | Reworked, including endpoints |
| 6. Model II non-concentration, general | 0.98 | True, but proved only for (2,2) |
| 7. Concentration | 0.99 | Reworked |
| 8. Fixed-bijection invariance | 0.99 | One-line proof |
| 9. Random-swap theorem | 0.98 | Reworked; cited convergence theorem is standard |
| 9a. Cutoff constant ½ N ln N | 0.95 | Heuristic, but consistent with the relaxation rate |
| 10. Proposition 5, complete statement | below 0.01 | Explicit counterexamples to the last clause |
| 10a. Proposition 5 without that clause | 0.98 | Reworked |
| 11. Equilibrium invariance and drift | 0.99 | Complete proofs |
| 12. Physical reading applies to real matter | not assigned | Assumed input; the room has no evidence bearing on it |

**Work as a whole: 0.94.** This is the probability that every numbered mathematical statement and every reported finite value is correct once the Proposition 5(iii) clause and the rounding directions are repaired. As written, the conjunction is false because of P0-1. The number does not measure novelty or physical significance.

## 6. What would change my mind

**Upward**
- Correcting Proposition 5(iii), proving or narrowing the Model II statement, and testing unequal reservoir sizes would move me to ACCEPT for the finite mathematics.
- A theorem in which trace structure, or the directed ledger, constrains the thermodynamic result would justify the title's framing.
- Equilibration of coarse observables under a fixed local rule, without external random schedules, would make this a substantive result about the arrow of time.

**Downward**
- A failed clean run of the package, or fixtures that do not regenerate.
- A counterexample to any numbered statement other than the one identified.
- Evidence that reference [1] does not contain the cited Theorem 3 or eq. (7), or that it already contains the contributions claimed as specific to this paper.
- Evidence that seeds or schedules were selected after seeing results.

## 7. Not checked

- **Code execution.** I read the code but ran nothing. PASS statuses, seeded trajectories and ensemble statistics are taken from the shipped logs. I would need a run with the pinned versions.
- **Values accepted from fixtures.** These include the total-variation distances (1.12 × 10⁻³, 6.70 × 10⁻⁴, 4.44 × 10⁻⁴, 0.1042), the large-N tails, and most joint entropies.
- **Landau's g(100).** I confirmed that 232,792,560 is attainable, with cycle lengths 16, 9, 5, 7, 11, 13, 17, 19 summing to 97. I did not verify that it is the maximum.
- **Reference [1].** It is not in the room, so its Theorem 3, eq. (7) and account framework are unverified, as is the overlap between the two papers.
- **Other citations.** I did not resolve DOIs or confirm that the cited variance formula and cutoff theorem appear in the named sources in the form used.
- **Figures and typesetting.** Only extracted text was available. The figure files and the `recognitionphysics-paper` style file are absent, so I could not compile the manuscript or inspect the plots.
- **Checksums.** I compared the listed hashes but did not recompute them.
- **Package availability.** I did not confirm that the pinned library versions can be installed.
