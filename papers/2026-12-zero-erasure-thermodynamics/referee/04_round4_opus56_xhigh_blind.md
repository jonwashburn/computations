<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:47:43.280362+00:00, input_sha256=a8df3e7c5a78da5122e39e41ad8abd30a14e9931789b3254beaf93723c72ba94 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

The manuscript gives short, mostly complete proofs of elementary finite results. They cover trace and incidence bookkeeping, unitary composition, reservoir modes, static concentration on one symmetric shell, exact first and second moments for a random-swap urn, and invariance of the uniform measure under bijections. Most are textbook facts, and the paper says so.

The most important problem is that one clause of Theorem 6(iii) is false. "Strict population inversion" does not hold for all E > N/2: it fails for every odd N at E = (N+1)/2. A follow-up sentence about "any non-inverted partner" is also false and conflicts with the paper's own Theorem 7. Both errors are local, and no later theorem uses them.

The paper does not prove convergence of the schedule-averaged macrostate law, although the abstract and introduction say it does. It also does not derive any thermodynamics from causal histories, explain the low-entropy start, or show dynamical heat flow between two ordinary positive-temperature reservoirs.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Trace equivalence preserves length, local histories and counts of touching events; list position is not invariant | PROVED | Thm 1, Prop 1 | Complete induction. The converse (local histories determine the trace) is [Cited]. |
| 2 | Total balance is zero while history length grows; net flux misses internal events, closed pairs and self-loops | PROVED | Thms 2–3 | Correct and elementary. Thm 3(iv) is true by construction, because the future is defined to depend only on the balance. |
| 3 | Event-ends give activity, flux, internal and crossing counts; coarse-graining is a functor on schedules but does not descend to traces | PROVED | Thm 4, Prop 2 | Correct. O = 2I + X is the definition of X, as the text admits. |
| 4 | Pair unitaries compose reversibly with constant fine-grained entropy; a swap gives a subsystem reset without global erasure | PROVED, given the ASSUMED premise that each event is unitary | Thm 5, Prop 3 | Correct standard linear algebra. The premise is admitted explicitly. |
| 5 | Exact coldness ratios, positivity and inversion regime | PROVED except one clause, which is **false** | Thm 6 | The ratios and the sign of β₊ are right. The strict-inversion range is wrong (Problem 1). |
| 6 | Multiplicity-favored direction, strict log-concavity and exact modes for Models I and II | PROVED | Thm 7 | Correct, including the tie conditions and endpoints. |
| 7 | Model II has a Beta(2,2) limit at fixed N_A = N_B = 2, but concentrates when n and U both grow | Limit PROVED; variance formula stated without proof | §5.3 | Both are true. The variance formula is standard but has no derivation or tag. |
| 8 | Exponential concentration under the uniform measure | PROVED, with equal weighting ASSUMED (admitted) | Thm 8 | Correct for N_A = N_B = U = N even. |
| 9 | Fixed bijections preserve microstate total-variation (TV) distance; equilibrium has zero mean drift; TV controls mean entropy | PROVED | Prop 4, Thm 10, Cor 1 | Correct. |
| 10 | Random swaps: exact moments and a typicality fraction over schedules | PROVED, with independent uniform swaps ASSUMED (admitted) | Thm 9(ii) | Correct. It applies at a single time t. |
| 11 | "Schedule-averaged macrostate convergence" and positive entropy drift under random swaps | ARGUED in general; [Calculated] at N = 50 | Abstract, §1, §7 item 1 | Not proved by the stated route (Problem 2). |
| 12 | 0/1 coordinates are cell occupations; excitation E is energy; the low-entropy start stands for the physical past | IDENTIFIED / ASSUMED | §§4, 5, 5.1 | Openly tagged. No observation that would test the identifications is proposed. |

## 3. Problems

**1. [P0] False inversion clause in Theorem 6(iii), and a false sentence after it.** `main.tex`, Thm 6(iii) and the paragraph following its proof.

- *Theorem.* It states: "Strict population inversion (where both β₊ < 0 and β₋ < 0) holds above half filling (E > N/2)."
  - Since β₋ = ln[(N−E+1)/E], β₋ < 0 requires E > (N+1)/2.
  - Counterexample: N = 3, E = 2. Here C(3,2) = C(3,1) = 3, so β₋ = 0. The same happens at E = (N+1)/2 for every odd N.
  - At E = N, β₊ is undefined under the paper's own definition.
  - The proof says only that logarithms "determine the signs". It never checks this threshold.
- *Prose.* It says moving energy out of an inverted subsystem "increases its own multiplicity as well as any non-inverted partner's".
  - Counterexample: N_A = 4, E_A = 3 (strictly inverted) and N_B = 2, E_B = 1 (half filled, so not inverted by the theorem's own wording).
  - The transfer changes B from 2 states to 1, and the joint multiplicity from 4·2 = 8 to 6·1 = 6.
  - Theorem 7 agrees that this transfer is disfavored: the threshold is 25/8 = 3.125 > 3.
- *Code.* Fixture F30 sets `is_population_inverted` from β₊ < 0 alone, which is not the paper's definition. It is tested only at N = 50, E = 35. By that criterion E = 25 would count as inverted, contradicting the theorem.
- *Fix.* State strict inversion as (N+1)/2 < E < N, with a convention for E = N. Restrict the partner sentence to E_B < (N_B−1)/2. Correct the code flag and test odd N.
- *Impact.* No other theorem depends on this clause.

**2. [P1] Convergence of the macrostate law is claimed but not proved.** `main.tex`, abstract, §1 item 5, §7 item 1.

- The abstract says the moment results yield "both schedule-averaged macrostate convergence and a typicality bound". The introduction says convergence is established "directly via exact first and second moments".
- Two moments do not determine a law. Theorem 9(i) *assumes* d_TV ≤ ε, and the paper's own ledger lists macrostate mixing as [Assumed].
- §7 item 1 says random pair swaps yield "positive mean entropy drift" through Theorem 10(v). That theorem needs the TV premise, which is computed only at N = 50.
- *Fix.* Either write "convergence of the first two moments", or add the short missing argument. Each swap preserves π, and the finite chain is irreducible and has holding probability, so it converges. For entropy, use concavity of S and the band probability from Theorem 9(ii).

**3. [P1] The dynamical results cover only a special thermal regime, and this is not stated as a limitation.** `main.tex`, §6.

- With N_A = N_B = U = N, the condition E_A > N/2 forces E_B < N/2. Every off-equilibrium state therefore pairs a reservoir above half filling with one below it, and equilibrium sits at essentially zero coldness (infinite temperature).
- The introduction motivates the work with heat flowing "from hotter bodies to colder bodies". No dynamical theorem covers two positive-temperature reservoirs.
- *Fix.* State the limit, or generalize. For arbitrary N_A, N_B, U with M = N_A + N_B, I find that the mean deviation from N_A·U/M contracts by 1 − 2/(M−1) per step. The second moment also closes.

**4. [P1] Some general statements have missing or wrong provenance.** `main.tex`, §§5.3, 6.1.

- The TV value 0.1042 is called an "exact macrostate floor" that "does not vanish as N grows", tagged [Calculated]. The code evaluates one N and one crossing count (N = 50, c = 25).
  - It does not minimize over c, and a variance mismatch alone is not a TV lower bound.
  - The claim is probably true. My normal approximation gives a limit near 0.108 for p = 0.8, and nearby c appear worse. It still needs a proof or a narrower statement.
- The variance (2n+U)/(4U(2n+1)) is correct but has no derivation, specific citation or tag. The code checks four cases.
- The cutoff at ½N ln N + cN for the lazy chain is a time-change argument from a cited theorem about a different chain. It should be marked as argued, not covered by [Cited].

**5. [P1] The test suite shows consistency, not correctness.** `reproduce.py`, `check_paper.py`, `model/TESTS.txt`.

- The transcript reports 100 assertions and 302 manuscript checks passing while Theorem 6(iii) is false.
- T59 and T60 describe the comparisons S(6) > S_eq and S(3) < S_eq but assert only the drifts.
- T56, T58, T65 and T66 take their bounds from the same output they test, so they are not independently "pre-stated".
- `run_from_scratch` skips the fixture comparison if `fixtures.json` is missing, yet always writes "Fixture regression comparison … PASS".
- *Fix.* Fail when the file is missing, assert the described inequalities, and add odd-N and boundary cases.

**6. [P2] "Unique minimum-entropy start (50, 0)".** Figure 3 caption and the premise title in §5.1. On this shell (0, 50) also has Ω = 1 and S = 0. Say "a single-microstate start".

**7. [P2] The title suggests a link the paper disclaims.** The title places thermodynamics "in" causal histories. §5 says the thermodynamic theorems "do *not* follow" from the trace layer. The abstract discloses this, so the problem is the title alone.

**8. [P2] The coarse-graining functor is purely kinematic.** `main.tex`, §§3–4. The pushed-forward event keeps U_e, but no relation between coarse and fine evolution is given. The text disclaims this only for self-loops. It should also do so for coarse events with distinct ends, which Definition 1 labels "microscopic".

**9. [P2] README wording on floors.** It files 0.1042 under "fixed-bijection floors". That number concerns cell permutations only. An arbitrary shell bijection can spread the (40, 10) class almost exactly in proportion to π_macro.

**10. [P2] Leftover jargon and software detail.**
- `engine.py` still says "distinction cells" and "Minimal-distinction start", while the paper says "occupation cells".
- "Causal integration" and "exclusive event-assignment" in Theorem 4 are unmotivated, and the first is undefined.
- Notes such as "authored directly in TikZ" and the mutation-test inventory belong in the README.

**11. [P2] Inaccurate descriptions of the software.**
- `check_paper.py` claims "zero hard-coded numerical literals", but its templates contain several, for example 63,504 and C(79,60).
- "Hermetic" is too strong: package versions are pinned but not enforced at run time.
- The introduction says "every finite calculation" is packaged and checked. The 44,100 count, for example, is not checked against the text.
- The key `delta_s_eq` stores the mode gain, not a gain to S_eq.

**12. [P2] Small omissions.**
- h^rev is used without a definition as a schedule.
- Theorem 10 needs every macrostate to be nonempty.
- Equation (21) needs 0⁰ = 1 at N = 2, t = 0.
- Seeds 20261224 and 20261225 are used but not given in the paper.
- "Almost all" schedules in §6.1 needs large N and t well beyond N.
- The symbols E, U, A and e each carry more than one meaning.

## 4. What is solid

**Theorem 9(ii), reworked in full.** For N_A = N_B = U = N even, let k = N/2 + y.
- A swap lowers E_A only by pairing one of the k ones in A with one of the k zeros in B, so p₋ = k²/[N(2N−1)]. Likewise p₊ = (N−k)²/[N(2N−1)].
- The mean step is [(N/2−y)² − (N/2+y)²]/[N(2N−1)] = −2y/(2N−1).
- The mean squared step is N/[2(2N−1)] + 2y²/[N(2N−1)].
- So E[Δ(y²)] = N/[2(2N−1)] − (2/N)y², whose fixed point is v = N²/[4(2N−1)].
- Both formulas in (21) follow, and (22) is Markov's inequality.
- At N = 50, t = 400 from (50, 0), I get a mean of 25.0071, a second moment of 6.3132 and a bound of 0.0631. All match the paper. The means at t = 50, 100 and 200 also match.

**Theorem 8(iii), reworked in full.**
- C(2m, m+k)/C(2m, m) = ∏_{j≤k} [1 − (2j−1)/(m+j)] ≤ exp(−k²/N), because m+j ≤ N and Σ(2j−1) = k².
- Squaring gives (18). At most N indices lie in the tail, which gives (19).
- Exact tails at N = 4 (34/70) and N = 10 (33052/184756) match Table 3.

**Theorem 7, reworked.**
- Both thresholds follow from the algebra.
- For Model I, the threshold T satisfies max(0, U−N_B) < T < min(N_A, U) + 1. The floor is therefore always admissible, and the tie condition is exact.
- The Model II endpoints also check.
- I recomputed all 17 exact ratios in Table 2 and found no error.

**Other results checked, under their stated hypotheses.**
- Theorems 1–5, Propositions 1–4, Theorem 10 and Corollary 1.
- Table 1's internal-plus-boundary-mix and coarse-grained-merge rows.
- The Beta(2,2) limit 0.432, the finite value 0.4343, and the Chebyshev value 0.0317.
- The bound d_TV ≥ ½(1 − 2/(2N−1))^t.
- The variance 200/49 and the point-mass floor 0.8416.
- The N = 4 and N = 10 single-swap and shell-bijection drifts, and the N = 4 class means.
- The N = 4 enumeration totals (18 strict decreases, +20.142).

**Attribution.** The paper is candid that many ingredients are textbook results, and it labels its main physical premises.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Trace invariance | 0.99 | Short complete induction |
| 2. Conservation and blindness | 0.99 | Direct counting |
| 3. Event-ends and coarse-graining | 0.99 | Preimage identity and explicit counterexample |
| 4. Unitary layer and reset | 0.99 | Standard linear algebra and a four-state check |
| 5. Theorem 6 as written | 0.01 | Explicit counterexample at N = 3, E = 2; the rest of the theorem is about 0.99 |
| 6. Direction and modes | 0.98 | Reworked, including endpoints |
| 7. Model II limit and variance | 0.98 | Limit reworked; formula agrees with the standard beta-binomial variance |
| 8. Static concentration | 0.99 | Reworked |
| 9. Invariance and drift bounds | 0.99 | Re-indexing and an oscillation bound |
| 10. Moments and typicality | 0.99 | Reworked and matched numerically |
| 11. Convergence claim, by the stated route | 0.05 | Two moments are insufficient; the convergence itself is almost certainly true (0.99) |
| 12. Physical identifications | No number given | Modeling choices with no test offered |

**Work as a whole: 0.95.** This is my probability that every numbered theorem, proposition and corollary is correct under its stated hypotheses *once Theorem 6(iii) is repaired*. It says nothing about novelty or physical relevance. Taken literally as written, the full set is already refuted by Problem 1.

## 6. What would change my mind

**Toward a stronger verdict**
- A corrected Theorem 6(iii) and partner sentence.
- A proof of macrostate-law convergence, or wording limited to moments.
- A dynamical result for general N_A, N_B, U that includes two positive-temperature reservoirs.
- A theorem in which the causal-trace structure affects the thermodynamic conclusion.

**Toward a weaker verdict**
- An error in Theorem 7, 8, 9(ii) or 10, which carry the thermodynamic content.
- A clean run that fails to reproduce the shipped fixtures or tables.
- Evidence that reference [1] does not contain the cited Theorem 3 or equation (7), or defines the exchange events differently.

## 7. Not checked

- **Code execution.** I read the code but ran nothing. The seeded results (the 400-swap trajectory, the 200-draw ensembles and their standard errors) need a run in the pinned environment.
- **Exact d_TV values.** 1.12×10⁻³ and 6.70×10⁻⁴ agree with my leading-mode estimate, and their ratio is the expected 0.6. I did not recompute them, and the same applies to 0.1042.
- **Large integers and entropies.** I spot-checked some S_joint values, not every entry in Tables 2 and 3.
- **Checksums.** The hashes in `SHA256SUMS` match those in the manifest. I did not recompute any from file contents.
- **Figures 2 and 3.** Only the plotting code, captions and extracted text were available. I would need the PDF files.
- **PDF against source.** I compared them by reading, not by a complete diff.
- **LaTeX build.** The `recognitionphysics-paper` style file was not supplied.
- **Reference [1].** Its Theorem 3, equation (7) and account definitions need the preprint itself.
- **External literature.** I could not confirm bibliographic details, DOIs or the exact cutoff statements from the room.
