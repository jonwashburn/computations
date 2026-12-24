<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T04:27:50.047321+00:00, input_sha256=6a1f319f7d86ac33397a912f8abb9a4897bd5d0e65760b9580ba6e554c7ae52a -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

I checked every numbered theorem, proposition and corollary, and found no false statement and no broken proof. The abstract's claims hold within the scopes it states. What is established is a set of elementary finite results in two logically independent modules: incidence bookkeeping on directed event lists, and finite combinatorics and Markov-chain facts for binary cells and Einstein solids. An arrow of time is not derived from causal histories or from any autonomous dynamics. The upward entropy drift comes from an assumed low-entropy start plus swap schedules drawn at random from outside, and the paper says so.

The most important problem is a false sentence after Proposition 5. It says the static multiplicity threshold and the dynamical mean fixed point "coincide" for symmetric reservoirs and asymptotically. They do not, even in the paper's own N = 50 example (25.5 against 25). No theorem depends on that sentence, but it is the paper's only explicit bridge between the coldness criterion of Section 5 and the dynamics of Section 6.

## 2. Claims

| # | Claim (my words) | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Swapping adjacent disjoint events preserves length, each account's local list and subsystem event counts. List position is not preserved. | PROVED | Thm 1, Prop 1 | Complete structural induction. The converse is tagged [Cited]. |
| 2 | Net balances sum to zero while length grows. Net flux misses internal events, closed pairs and self-loops. | PROVED | Thms 2, 3 | Correct handshaking identities, attributed as such. Thm 3(iv) is true by definition: a rule that sees only the balance sees only the balance. |
| 3 | Event-ends determine O, Φ, I, X. Account merging is functorial on schedules and preserves these counts on preimages. It is not injective and does not descend to traces. | PROVED | Thm 4, Prop 2 | Correct and elementary. The trace counterexample is valid. |
| 4 | Unitary pair exchanges compose to an invertible, norm-preserving map. The reversed schedule cancels both operator and balances. Fine-grained entropy is constant. | PROVED, with unitarity ASSUMED | Thm 5, Eq. (7) | Correct. Unitarity is explicitly a premise. Standard linear algebra, stated as such. |
| 5 | A swap with a prepared environment resets a subsystem many-to-one without global erasure. | PROVED | Prop 3 | Correct four-state check. The heat cost is [Cited]. |
| 6 | Exact one-quantum ratios, coldness signs, strict log-concavity and modes for Models I and II. | PROVED | Thms 6, 7 | Correct, including ties and endpoints. Textbook results, acknowledged. |
| 7 | Model II with fixed N_A, N_B ≥ 2 does not concentrate: E_A/U converges to Beta(N_A, N_B). | PROVED | Unnumbered prose, Sec. 5.3 | Correct; the error terms are uniform. |
| 8 | Exponential concentration under the uniform measure on the symmetric half-filled Model I shell. | PROVED | Thm 8 | Correct for N even. Weaker than Hoeffding, which the paper says. |
| 9 | Under independent uniform distinct-pair swaps: exact first and second moments, schedule typicality, an entropy lower bound, and convergence. | PROVED given an ASSUMED random schedule | Thm 9, Prop 5 | Correct. Convergence uses a [Cited] theorem whose hypotheses are verified. The external randomness carries the conclusion, and the text admits it. |
| 10 | Fixed bijections preserve distance to uniform. Uniform ensembles have zero mean entropy drift. Drift sign is controlled under mixing. | PROVED | Prop 4, Thm 10, Cor 1 | Correct. Parts (ii)–(iv) of Thm 10 are close to immediate from the definitions. |
| 11 | Cutoff for the distinct-pair walk lies near ½ N ln N + cN. | ARGUED | Remark 2, Sec. 6.1 | Valid heuristic, correctly tagged. Its literature support is mis-cited (Problem 2). |
| 12 | Excitation E is energy, 0/1 coordinates are cell occupations, and finite differences of ln Ω are inverse temperature. | IDENTIFIED | Secs. 4, 5 | Declared [Model input]. No observation is proposed. A test would be a finite two-level system under random pair swaps, checking the predicted relaxation factor 1 − 2/(N_tot − 1) per swap. |

## 3. Problems

I found no P0 defect.

**Problem 1 (P1). False statement linking the multiplicity threshold to the dynamical mean.**
- **Location:** `main.tex`, paragraph after the proof of Proposition 5.
- **Text:** the threshold (N_A+1)(U+1)/(N_A+N_B+2) and μ_A = N_A U/(N_A+N_B) are compared, and "the two coincide for symmetric reservoirs (N_A = N_B with even U) and asymptotically as N_A, N_B → ∞".
- **What is wrong:** with N_tot = N_A + N_B, direct subtraction gives

  threshold − μ_A = [N_tot(N_A+1) + U(N_B−N_A)] / [N_tot(N_tot+2)].

  This lies strictly between 0 and 1. For N_A = N_B it equals exactly 1/2 at every size, so at N_A = N_B = U = 50 the values are 25.5 and 25.
- **The asymptotic claim also fails at the one-quantum level.** Take N_A = 2n, N_B = U = n with n ≡ 1 (mod 3), and E_A = (2n+1)/3.
  - Then E_A > μ_A = 2n/3, so the mean drift runs A → B.
  - The multiplicity ratio for that step is (2n+1)/(2n+4) < 1 for every such n.
  - At n = 100, E_A = 67, the drift is −2/897 and the ratio is 67/68.
- **Severity:** the sentence is false as written. I tag it P1 rather than P0 because it is a remark that no theorem, table or abstract claim uses.
- **Fix:** say that for N_A = N_B and even U the *mode* equals the mean. Say that in general the mode is within one quantum of the mean, so only the densities E_A/N agree as the system grows. Giving the gap formula above would be better still.

**Problem 2 (P1). Citation does not match the process, and a direct reference appears to be missing.**
- **Location:** Sec. 6.1, technical remark 1; Table 4, [Cited] row.
- **What is wrong:** the text says the exclusion process "on the complete graph K_2N" has had its mixing and cutoff studied in works including [lacoin]. That reference's own title concerns the *adjacent* transposition shuffle, which is nearest-neighbour on a line, not the complete graph.
- **Missing reference:** from general knowledge outside this room, I recall a paper by Lacoin and Leblond on cutoff for simple exclusion on the complete graph. The author should verify it.
- **Fix:** cite the complete-graph result, or say plainly that [lacoin] treats a different geometry. If the time normalizations match, the [Argued] ½ N ln N constant could become [Cited].

**Problem 3 (P2). "Necessarily correlates" is too strong.**
- **Location:** Sec. 5.1, on the "two asymmetric ingredients".
- **What is wrong:** drawing the schedule independently of x_0 is said to correlate x_t with the schedule "necessarily". If x_0 is uniform, x_t is uniform for every schedule and hence independent of it. The second ingredient is therefore time-asymmetric only in combination with the first.
- **Fix:** add "whenever the law of x_0 is not uniform", and say the two ingredients act jointly.

**Problem 4 (P2). Title and framing suggest a derivation the text disclaims.**
- **Location:** title and Sec. 1, against Sec. 5.
- **What is wrong:** the title places thermodynamics "in Zero-Erasure Causal Histories". Section 5 says the reservoir theorems "do *not* follow from the Mazurkiewicz trace combinatorics or arrow-count conservation". The unitary layer acts on ℂⁿ, while the swap dynamics acts on occupation strings through a declared [Model input].
- **Severity:** the abstract discloses the independence in its second sentence, so this is not materially misleading.
- **Fix:** a title that says "alongside" or "two finite modules".

**Problem 5 (P2). Ambiguous scope in the summary.**
- **Location:** Sec. 7, item 1.
- **What is wrong:** "(including for positive-temperature pairs)" closes a list containing typicality and the entropy bound (23). Those are stated only for the half-filled shell. Proposition 5 proves the mean and convergence generally, and the second moment only for equal sizes.
- **Fix:** attach the parenthetical to convergence and mean relaxation only, or state the equal-size Chebyshev corollary of (25).

**Problem 6 (P2). The Beta(N_A, N_B) limit is not a numbered result and is thinly tested.**
- **Location:** Sec. 5.3; `einstein_fixed_n_nonconcentration` in `engine.py`.
- **What is wrong:** a claim featured in the abstract sits in running prose, with its N_A, N_B ≥ 2 hypothesis inline. The code compares only N_A = N_B = 2 with the Beta limit.
- **Fix:** make it a proposition and add one asymmetric case.

**Problem 7 (P2). The reproduction section misdescribes the checker.**
- **Location:** "Reproducing the Calculations".
- **What is wrong:** `check_paper.py` is described as verifying tables and prose "across 151 direct count-quotient checks and 90 inversion-boundary checks". Those are assertions inside `engine.py`. `check_paper.py` only confirms that the numbers 151 and 90 are printed. Its own tally is 286 numerical checks and 25 text-presence checks.
- **Fix:** separate the two.

**Problem 8 (P2). "Mutation test suite" overstates the tests.**
- **Location:** `tests/test_adversarial.py`, README.
- **What is wrong:** only test 08 injects corruptions, and they go into the manuscript text. Tests 04 and 06 perturb data, and the others mostly evaluate the engine at chosen inputs. No mutation of `engine.py` is attempted.
- **Fix:** rename the suite, or add engine mutations.

**Problem 9 (P2). Figure 3A annotation.**
- **Location:** `generate_fig3` in `reproduce.py`.
- **What is wrong:** "Equilibrium starts: no net drift" is printed in the colour of the mode-start curve, whose mean drift is −0.48. Only the uniform ensemble has zero mean drift.
- **Fix:** write "Uniform starts" and match the colour of that curve.

**Problem 10 (P2). Wording, labels and leftovers.**
- "Concave-band entropy lower bound" uses only monotonicity of S up to the mode, not concavity.
- "Arbitrary bijections … violate the class-mean sign" should read "can violate".
- The `build_all_fixtures` docstring says 54 fixtures and its category comments sum to 54. The code asserts 57.
- The README calls the chain d_TV "exact", while the code uses float64 and the manuscript says "numerical".
- The exclusive event-assignment clause in Theorem 4(ii) is unmotivated and never used.
- The introduction cites textbooks (Gibbs, Callen, Albert) under "standard cited theorems" without naming a theorem, and Gibbs is cited nowhere else.
- Software check counts appear in the epistemic table, and code packaging is listed as a contribution. Both read as project reporting.

## 4. What is solid

**Reworked in full**

1. **Swap-chain moments (Thm 9(ii), Prop 5(iii)).**
   - With k ones in A, the pairs that lower E_A number k² and those that raise it number (N−k)², out of N(2N−1).
   - With y = k − N/2, the mean step is −2y/(2N−1) and the mean squared step is N/(2(2N−1)) + 2y²/(N(2N−1)).
   - The y² drift coefficient is (2−4N)/(N(2N−1)) = −2/N, and the fixed point is v = N²/(4(2N−1)). This matches Eq. (21).
   - The equal-size general-U version gives v_U = U(2N−U)/(4(2N−1)), as stated.
   - At N = 50, t = 400 from (50, 0), I get mean 25.0071, second moment 6.31318, Chebyshev value 0.06313 and entropy bound 53.293. All match.

2. **Modes and ties (Thm 7).**
   - Substituting E_B = U − E_A gives both thresholds exactly.
   - In Model I the thresholds for A and B sum to U+1 and each is below N+1 for its own reservoir. An integer threshold therefore always gives two admissible tied modes.
   - The Model II threshold lies below U+1, so the floor is admissible.

3. **Beta limit.**
   - The expansion is uniform in k/U and the summed error is O(1/U).
   - For N_A = N_B = 2, U = 1000, the exact tail is 72,812,502 / 167,668,501 = 0.43426. The limit is 0.432.

**Checked and sound**

- Theorems 1–5 and Propositions 1–3, for finite schedules and distinct-account events where operators are lifted. This includes the P U† P reversal and its double application.
- Theorem 6 in all sign regimes, including N = 1 and the odd and even boundary cases.
- Theorem 8 for N = 2m, including the product bound and the count of tail indices.
- Proposition 5: drift, irreducibility, the pigeonhole aperiodicity argument, detailed balance, and the positive-temperature condition.
- Proposition 4, Theorem 10 and Corollary 1 for any finite shell with nonempty macrostates.
- The lower bound d_TV ≥ ½(1 − 2/(2N−1))^t. It is stated without derivation, but follows from the mean gap divided by the range N.
- The cell-permutation variance 2c·p(1−p)(N−c)/(N−1), which gives 200/49 at the quoted values.

**Numbers against code**

- Every ratio in Table 2 and every row of Table 1 agrees with my hand calculation.
- Table 3 agrees with `fixtures.json`, and I recomputed several entries independently.
- The counts 151, 90, 116, 57 and 286 + 25 agree with the source.
- The hash strings in `SHA256SUMS` match those in the manifest.

**Attribution** is mostly honest. The introduction names the textbook components explicitly.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Trace invariants | 0.99 | Short complete induction |
| 2. Conservation and blindness | 0.99 | Handshaking identities |
| 3. Event-ends and coarse-graining | 0.99 | Set identity plus explicit counterexample |
| 4. Unitary reversal | 0.99 | Reworked |
| 5. Swap-reset | 0.99 | Four-state check |
| 6. Coldness and modes | 0.99 | Reworked, including edge cases |
| 7. Beta non-concentration | 0.98 | Reworked, with an exact finite check |
| 8. Static concentration | 0.99 | Each inequality checked |
| 9. Random-swap relaxation | 0.98 | Moments and balance reworked |
| 10. Invariance and drift bounds | 0.99 | Elementary |
| 11. Cutoff constant (argued) | 0.93 | Consistent with the spectral scale, not proved |
| 12. Physical identifications | not scored | Modelling choices, not claims with a truth value here |
| Threshold and mean "coincide" | 0.01 | Explicit counterexamples in Problem 1 |

**Work as a whole: 0.95.** This is my probability that every numbered result and every abstract claim is true in its stated scope. It excludes the false remark in Problem 1, and it is not a judgement of novelty or physical significance, which I consider modest.

## 6. What would change my mind

**Upward**
- Correcting Problem 1 and fixing the citation in Problem 2 would move me to ACCEPT for the stated finite results.
- A theorem that uses the causal-trace structure to constrain the thermodynamic behaviour would justify the title.
- Relaxation proved for a fixed autonomous rule, without external randomness, would make the arrow-of-time content substantially new.

**Downward**
- A counterexample to any numbered theorem within its hypotheses.
- A from-scratch run that fails to reproduce the shipped fixtures or tables.
- Evidence that any numbered result or abstract claim depends on the coincidence statement in Problem 1. I found no such dependence.
- Evidence that the cited theorems in reference [1] differ from how they are used here.

## 7. Not checked

- **Code execution.** I read the code but ran nothing. Seed-dependent values (the 400-swap trajectory, the 200-draw ensembles, the 200-schedule averages) are checked only for agreement between text, fixtures and theory. Confirming them needs a run with the pinned packages.
- **File hashes.** I compared strings only and did not recompute digests.
- **Figures 2 and 3.** I saw the generating code and extracted text, not the rendered images.
- **LaTeX build.** The style file is not in the room.
- **Reference [1].** Its Theorem 3 and Eq. (7) are cited but not supplied. The first is also attributed to the trace-theory literature, and the second is reproved here.
- **External references.** I could not open any of them. My comment on the missing complete-graph exclusion paper is from memory and needs confirmation.
- **Large integers in the fixtures.** I verified ratios, logarithms and small cases, not every full digit string.
