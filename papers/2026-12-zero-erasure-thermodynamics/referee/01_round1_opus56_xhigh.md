<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T02:38:20.328389+00:00, input_sha256=a650f2fd3b69750f4e2d19e1e88f0a47bf6dd5d6ea5607e103b1c8b57c9caf1e -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

The nine numbered theorems are correct finite combinatorics and linear algebra, apart from one loosely stated expansion in Theorem 7(iii). Every table entry I recomputed by hand agrees. What is not established is the bridge from those theorems to the headline. No theorem shows that a low-entropy start under reversible exchange evolution probably gains entropy, yet Section 7 says "We proved" exactly this. That sentence is the most important problem, because it is false without an added mixing or typicality assumption. The abstract's converse, that dropping the Ω₀ = 1 start "eliminates systematic entropy growth", is also false as written, and the paper's own Theorem 9 and exhaustive N = 4 data contradict it. The thermodynamic theorems are standard counting results about hypergeometric-type distributions. They use nothing from the causal-history or double-entry sections.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Swapping disjoint events preserves length, local histories and subsystem event counts; list order is not unique | PROVED | Thm 1, Prop 1 | Complete. The converse is imported from [1] and is not needed later. |
| 2 | Net balance sums to zero while length grows; net flux misses internal events, closed pairs and self-loops | PROVED | Thms 2, 3 | Complete and elementary. Part (iv) of Thm 3 holds by construction, since f sees only b. |
| 3 | Event-ends give flux and activity, are additive on disjoint subsystems, and are preserved under account mergers | PROVED for the counts | Thm 4 | Correct. The abstract's "lossless coarse-graining functor" goes further than this (Problem 5). |
| 4 | Histories compose to unitary maps with an exact inverse, preserved norm and constant fine-grained entropy | PROVED, given that each event is unitary (ASSUMED in Def. 1) | Thm 5 | Correct. Zero erasure is put in event by event, not derived. |
| 5 | A bijective map can look many-to-one to a coarse observer, which explains apparent irreversibility | Literal statement PROVED; the explanatory use is ARGUED | Prop 2 | The argument is not valid as an explanation (Problem 6). |
| 6 | Exact one-quantum ratios and signs of discrete coldness | PROVED | Thm 6 | Complete for N ≥ 1, with N ≥ 2 where stated. |
| 7 | Multiplicity rises on moving a quantum from A to B iff β₊(B) > β₋(A); strict log-concavity; exact peak and tie formulas | PROVED | Thm 7(i), (ii) | Correct. This is a statement about counts. |
| 8 | Those count comparisons are "hot-to-cold heat flow" | IDENTIFIED | Abstract, Sec. 5, Table 2 | Needs equal weighting of microstates plus some dynamics. Neither is tagged as an assumption. Observing the direction and distribution of exchange in a concrete dynamics would test it. |
| 9 | Exponential concentration under the uniform measure | PROVED | Thm 8 | Correct. It says nothing about a specific trajectory. |
| 10 | The Ω₀ = 1 start plus reversible evolution gives "overwhelmingly probable entropy growth" | Said to be proved; supported only by one simulated schedule | Sec. 7, item 1 | Not proved, and false without a further premise (Problem 1). |
| 11 | Equilibrium starts have zero mean drift; dropping Ω₀ = 1 eliminates growth | First half PROVED (Thm 9); second half ARGUED | Abstract, Secs. 5.1, 6, 7 | The second half is false as a general statement (Problem 2). |
| 12 | The system starts at Ω₀ = 1, S₀ = 0 | ASSUMED, openly tagged | Sec. 5.1, Table 4 | Honestly labelled, but unused in Thms 6 to 9 and impossible for Model II when U > 0 (Problem 4). |

## 3. Problems

**1. [P0] Entropy growth from the minimal start is claimed as proved, but no theorem proves it.**
*Location:* `main.tex`, Section 7, item 1; related wording in Section 1, point 5, and the end of Section 6.

The paper says: "We proved that a minimal-distinction start (Ω₀ = 1, S₀ = 0) combined with zero-erasure reversible evolution produces overwhelmingly probable entropy growth."

- **No probability space is given.** Ω₀ = 1 means a single microstate, and a given history sends it to a single microstate. No measure on histories is defined, so "probable" has no meaning here.
- **There are immediate counterexamples.** The empty history, or any history of swaps inside A, keeps S = 0 forever. The history h followed by h^rev is a valid zero-erasure history that starts and ends at S = 0. The paper runs both of its halves.
- **Theorem 8 is static.** It bounds fractions under the uniform measure, yet Section 1 calls these "low-entropy return probabilities". Under repeated application of the paper's own schedule, dynamics is a permutation of 100 cells. Its order is at most Landau's g(100) = 232,792,560. The start therefore recurs with time frequency at least about 4 × 10⁻⁹, against p_start = 9.9 × 10⁻³⁰.
- **The paper contradicts itself.** Section 7, item 2, and the last row of Table 4 say mixing is not proved.

*Fix:* delete "We proved", or add a stated premise and a theorem. One line suffices: if the law of the final microstate is within total variation ε of uniform, then P(|E_A − N/2| ≥ δN) ≤ N e^(−2δ²N) + ε. For independent uniformly random distinct-pair swaps, the mean is exact:

E[E_A(t)] − N/2 = (E_A(0) − N/2)(1 − 2/(2N−1))^t

Known mixing results for random transpositions and the Bernoulli-Laplace urn supply ε. The schedule randomness must then be tagged [Assumed].

**2. [P0] The Break-It conclusion is overstated and is contradicted by the paper's own results.**
*Location:* `main.tex`, abstract, Section 5.1, end of Section 6, Section 7, item 1; also the docstring of `test_03` in `tests/test_adversarial.py`.

The abstract says "dropping the minimal-distinction boundary condition eliminates systematic entropy growth." Section 5.1 says that without a low-multiplicity condition growth "vanishes identically". Theorem 9 covers only two cases: the uniform ensemble and peak starts.

- **Theorem 9 implies the opposite for other starts.** Part (i) gives total ΔS = 0 over all microstates. Part (ii) gives ΔS ≤ 0 on the peak. So total ΔS over non-peak starts is at least 0, and is strictly positive whenever any peak state leaves the peak.
- **Fixture F45 shows this.** 18 of the 36 peak states leave, so 18 non-peak states enter.
  - The two extreme states account for 2 of these: (4,0) by the reported ΔS = ln 36, and (0,4) by bit-complement symmetry.
  - The other 16 come from the 32 states with E_A = 1 or 3, which have Ω = 16 and S = 2.773.
  - At most 2 of those 32 can fall to an extreme state, so their mean ΔS is at least (16 × 0.811 − 2 × 2.773)/32 = +0.23.
  - These starts are not minimal, and they grow on average.
- **The controls miss the informative case.** Control A cannot fail for any map at all, since nothing exceeds the maximum. A start such as (40,10), with S₀ = 46.1, is never tested.

*Fix:* say "equilibrium initial ensembles show zero mean drift; growth requires a start below typical equilibrium entropy, of which Ω₀ = 1 is one example." Add the (40,10) control.

**3. [P1] The thermodynamics is not derived from the causal histories, and the bridging identifications are untagged.**
*Location:* title; Sections 4 to 6; Table 4.

- Theorems 6 to 8 use no result from Sections 2 to 4. Theorem 9 uses only bijectivity.
- The conserved balance of Section 3 counts arrows. It is not the excitation E of Section 5, so Φ_A(h) is not the heat transferred.
- Section 4 acts on ℂⁿ. Section 5 counts bitstrings or occupation numbers. A generic U(2) event does not map bitstrings to bitstrings; swaps do.
- Model II has no exchange dynamics defined anywhere in the paper.
- Equal weighting of microstates is essential to reading counts as heat flow, but it is not listed as an assumption. Section 1 also says the work avoids "unproved ergodicity postulates".

*Fix:* tag the reservoir models, the energy identification and equal weighting as model inputs. Use "favoured direction of multiplicity" wherever no dynamics is given. Soften "from" in the title.

**4. [P1] The boundary premise does no work in the theorems and cannot hold for Model II.**
*Location:* abstract ("adopting a minimal-distinction initial boundary condition … we prove …"); Sections 1 and 5.

- Theorems 6 to 9 do not assume Ω₀ = 1.
- For Einstein solids with N_A, N_B ≥ 2 and U ≥ 1, the paper's own Theorem 6(ii) gives joint Ω ≥ 2 for every macrostate. At the Table 2B parameters the smallest joint entropy is roughly 41, at (60,0).
- For Model I, Ω₀ = 1 is possible only for U in {0, N_A, N_B, N_A + N_B}.
- Theorem 6(i) uses E = 0, which cannot evolve to E ≥ 1 at conserved excitation.

*Fix:* state that the theorems are independent of the premise. Restrict Ω₀ = 1 to Model I at U = N_A or N_B, and use "low-entropy start" for Model II.

**5. [P1] "Lossless coarse-graining functor" is more than Theorem 4 proves.**
*Location:* abstract; Theorem 4(iv); Table 4.

- **Not lossless.** If g merges 0 and 1, the events (0,2,U,ℓ) and (1,2,U,ℓ) have the same image. Only counts on unions of merged classes survive.
- **Not defined on causal traces.** Take the Proposition 1 witness and merge accounts 0 and 2. Then h₁ ~ h₂, but g∗(h₁) and g∗(h₂) have different local histories at the merged account. By Theorem 1(ii) they are not equivalent. Coarse-graining has added an order that the fine trace did not have.
- **Functor laws not stated.** Identity and composition are true and immediate, but absent.
- **No dynamics on self-loops.** Section 4 defines lifted operators only for distinct accounts.

*Fix:* replace "lossless" with "activity- and flux-preserving". State the two functor laws, and state the failure on traces with this example.

**6. [P1] Proposition 2 does not illustrate what it is introduced to explain.**
*Location:* Section 4.

The two states given are fixed points of F. The coincidence π_S(0,0) = π_S(0,1) holds before F acts. The induced map on the coarse variable is s → s, which is perfectly reversible. No apparent irreversibility appears, and the claimed link to Landauer and Bennett is not shown.

*Fix:* use a swap with a prepared environment, (s,e) → (e,s) with e = 0. Distinct system states then reach the same coarse state while the joint map stays bijective.

**7. [P1] Standard results lack direct attribution.**
*Location:* Sections 5 and 6; Table 4.

- In Model I, E_A under the uniform measure is exactly hypergeometric, and the peak formula is its textbook mode. Model II is the negative hypergeometric (beta-binomial) analogue.
- Hoeffding's bound for sampling without replacement gives 2 e^(−2δ²N), which beats the paper's prefactor N once N > 2.
- The swap model is the Bernoulli-Laplace urn driven by random transpositions.
- Theorem 9(i) is the invariance of the uniform measure under a bijection.
- The trace converse credited to [1] is a standard projection result in trace theory.

*Fix:* cite these and mark the rows of Table 4 as "standard, reproved here".

**8. [P1] Theorem 7(iii) needs more regularity than it states.**
*Location:* Section 5.

The finite-step inequality is correct for differentiable concave functions. The O((ΔE)²) remainder is not: S′(x) = 1 − √x near 0 gives a remainder of order (ΔE)^(3/2). The conclusion "> 0 whenever β_A < β_B" also requires small ΔE, since a large transfer can overshoot.

*Fix:* assume C² (or a Lipschitz derivative) and "sufficiently small ΔE", or write o(ΔE).

**9. [P1] The verification claims are stronger than the code.**
*Location:* `main.tex`, "Reproducing the Calculations"; `check_paper.py`; `model/engine.py`; `reproduce.py`.

- The paper says the checker verifies "every numerical entry, exact fraction, table cell, and inequality direction." The inline check only tests whether 34 strings occur somewhere in the file. It misses the Figure 2 and 3 captions, prose values such as 1.10 × 10⁻⁵⁹, and the intermediate inequalities in the heat-flow equivalences. A value corrupted in one of several places still passes.
- The "exact ratio" columns are not independently tested. The ratio functions return the closed form, and the consistency assertion compares it with coldnesses from the same closed forms. Nothing divides the actual counts.
- The pointwise bound in Theorem 8(iii) is never evaluated, although the paper says every bound inequality is verified.

*Fix:* narrow the statement. Add count-quotient tests over a parameter grid, a check of the pointwise bound, and position-aware prose checks.

**10. [P2] Smaller points.**

- **Clock wording:** "no universal global clock is preferred" exceeds Proposition 1, which shows only that list position is not invariant. The length of the longest chain ending at an event is an invariant global layering.
- **Section 5.1 logic:** bijectivity alone does not imply symmetry between time directions. The correct reason is that the class of histories is closed under reversal.
- **Section 1:** a balance-only record is indistinguishable from an empty one only when its balance is zero.
- **Theorem 4:** give the formula for I_B from the event-end set. The pair (O_B, Φ_B) alone does not determine it.
- **Model II peak:** 19 is the mode. By symmetry the mean of E_A is exactly 20, so "equilibrium shift" should read "shift of the mode".
- **Tail wording:** a "20% macroscopic fluctuation" is 20% of N, or 40% of the equilibrium value.
- **Landauer bound:** k_B T ln 2 assumes an equiprobable bit.
- **"Infinite-N theorems"** should read "theorems for all finite N".
- **Generation claim:** Figure 1 and Table 4 are not produced by the code, although every figure and table cell is said to be.
- **Tags:** "[Calculated] / Proved" merges proof with instance checks, and "[Model input / derived bound]" merges premises with results.
- **Leftover production wording:** "for paper, web, and film" (`engine.py`) and "interactive demonstrations" (`README.md`).
- **Phrase:** "strict non-increase" is contradictory. Use "non-increase".

## 4. What is solid

- **Theorems 1 to 4 (finite histories).** Each proof checks line by line. The Table 1 rows were recomputed from the event lists. The mixed case gives I = 2, X = 3, O = 7, Φ = −1.
- **Theorem 5.** Correct for finite schedules of events on distinct accounts, given unitary events.
- **Theorem 6.** The induction, the ratios and the sign conditions hold.
- **Theorem 7(i), (ii), reworked in full.**
  - *Model I:* with E_B = U − E_A, the condition E_A(N_B − U + E_A) > (N_A + 1 − E_A)(U + 1 − E_A) loses its E_A² terms and leaves E_A(N_A + N_B + 2) > (N_A + 1)(U + 1).
  - *Model II:* the same substitution leaves E_A(N_A + N_B − 2) > (N_A − 1)(U + 1).
  - *Peak:* the ratio R(E_A) increases strictly, so the peak is the floor of the threshold, with a tie iff the threshold is an integer. I also checked that the floor always lies in the admissible range, which the paper does not show. In Model I the A and B thresholds sum to U + 1 and are each below N + 1 for their own reservoir.
- **Theorem 8, reworked in full.** The product form ∏(m−j+1)/(m+j) equals ∏(1 − (2j−1)/(m+j)). With m + j ≤ N and Σ(2j−1) = k², the ratio is at most e^(−k²/N), and squaring gives the stated bound. At most N indices contribute to the tail. Scope: even N, N_A = N_B = U = N, uniform measure.
- **Theorem 9.** All three parts are correct. Part (ii) does not need F to be bijective.
- **Table 2.** All 17 exact ratios and their log differences were recomputed and agree, including 1600/1599 and 27/28. The threshold 19 × 61/58 = 19.98 gives the peak at 19.
- **Table 3.** All six tail bounds agree. The exact tail counts agree at N = 4, 10 and 50 (34, 33052, about 1.2176 × 10²⁵).
- **Fixture and assertion counts.** The code structure yields 45 fixtures and 61 assertions, as stated.
- **Disclosure.** The Past Hypothesis character of Ω₀ = 1, the lack of a mixing proof, and the three open questions are openly stated, apart from the conflict in Problem 1.

## 5. Confidence

| # | Claim as stated | Probability true | Reason |
|---|---|---|---|
| 1 | Trace invariance | 0.99 | Full proof checked |
| 2 | Conservation and flux blindness | 0.99 | Full proof checked |
| 3 | Event-end counts preserved under mergers | 0.99 | Follows directly from definitions |
| 3b | Coarse-graining is "lossless" | 0.05 | Explicit non-injective example |
| 4 | Unitary composition and constant fine-grained entropy | 0.99 | Standard linear algebra |
| 5 | Prop 2 explains apparent irreversibility | 0.05 | The coarse map in the example is the identity |
| 6 | Discrete coldness results | 0.99 | Reworked |
| 7 | Multiplicity criterion, log-concavity, peaks | 0.99 | Reworked, with table values |
| 7b | Thm 7(iii) expansion as written | 0.10 | Counterexample under the stated hypotheses |
| 8 | Heat flow itself is proved | 0.10 | Only counts are compared |
| 9 | Concentration bounds | 0.99 | Reworked |
| 10 | Growth from Ω₀ = 1 was proved | 0.02 | No such theorem; counterexamples exist |
| 11 | Zero mean drift for uniform starts | 0.99 | Re-indexing argument |
| 11b | Dropping Ω₀ = 1 eliminates growth | 0.02 | Contradicted by Theorem 9 and F45 |
| 12 | The boundary premise is physically true | Not assessed | Explicit assumption; the room has no evidence on it |

**Work as a whole: 0.05.** This is the probability that every headline statement in the title, abstract and Section 7 is both true and supported as written. It does not measure the numbered theorems, which I rate individually above.

## 6. What would change my mind

**Upward:**
- A theorem with an explicit measure on histories, or an explicit mixing hypothesis, showing probable growth from a low-entropy start.
- Corrected Break-It wording, plus a non-minimal, non-equilibrium control.
- An explicit map from exchange events to both reservoir models, linking energy transfer to the history.
- Any prediction that differs from standard statistical mechanics and could be tested.

**Downward:**
- A regenerated run that fails to match the shipped fixtures or tables.
- Evidence that Figure 3A depends on a selected schedule seed.
- Finding that the imported results in [1] are wrong or do not say what is attributed to them.

## 7. Not checked

- **Code execution.** I ran nothing. The trajectory values (E_A = 27 at step 400, the ensemble means and standard errors, the 18 strict drops) come from the shipped fixtures. I checked only their consistency with the formulas. Confirming them needs a clean run.
- **Remaining Table 3 values.** I did not recompute the N = 100 and N = 200 big integers or their exact tails digit by digit.
- **Missing files.** The extracted PDF text, the rendered figures, the custom LaTeX style, `LICENSE`, `SHA256SUMS` and `model/__init__.py` are not in the room. I could not check layout, figure content or checksums.
- **Reference [1].** It is not supplied. I could not check its Theorem 3, its eq. (7), its pair premises or its DOIs.
- **Other references.** The bibliographic details look right from memory. I did not verify them against sources.
- **Literature facts.** The value of g(100), the Hoeffding bound and the mixing results are from general knowledge, not from the room.
- **Isolation.** The session that produced this report also had the author's general working instructions and program background loaded in its context. I did not use them as evidence, but the review was not strictly blind and should not be described as such. A strictly blind review would need a session without that material.
