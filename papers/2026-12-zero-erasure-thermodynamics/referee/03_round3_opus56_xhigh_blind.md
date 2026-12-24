<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:27:31.496236+00:00, input_sha256=cc08786b1e5f5603773f84ce59f458f03226f364911b086be377cdc0325dd60d -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

I found no error in any numbered theorem, proposition or corollary. The finite combinatorics, linear algebra and moment calculations hold under their stated hypotheses, and every table entry I recomputed matches.

What is not established is a thermodynamic arrow arising from "zero-erasure causal histories." The thermodynamic half does not use the causal-history half. The low-entropy start, the uniform weighting and the mixing are all assumed.

The most important problem is the claim that macrostate laws "can mix" under a fixed bijection. From the paper's headline start (N, 0), a fixed bijection leaves the macrostate law a point mass forever. All the mixing shown from that start comes from external randomness in the schedule.

Several prose statements outside the theorems are also false or unsupported, including one about Model II concentration. Most of the results are textbook-level, and the paper does not say so.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Event count, local histories and touch counts are trace invariants; list position is not | PROVED | Thm 1, Prop 1 | Complete. The converse (projection theorem) is cited, and the text says so. |
| 2 | Total balance is zero while length grows; net flux misses internal activity | PROVED | Thms 2, 3 | Complete. Thm 3(iv) is true by definition: a rule that reads only the balance cannot see the record. |
| 3 | Event-end sets give activity, flux and internal counts; coarse-graining is a functor on schedules but not on traces | PROVED | Thm 4, Prop 2 | Complete. The inequality \|Φ\| ≤ X is cited to [1], not proved here (it is a one-line fact). |
| 4 | Pair unitaries compose to invertible, norm- and entropy-preserving maps; swapping with a prepared bit resets a subsystem | PROVED, given unitarity (ASSUMED, admitted) | Thm 5, Prop 3 | Correct and standard. |
| 5 | Exact one-quantum ratios, strict log-concavity and modes for Models I and II | PROVED | Thms 6, 7 | Correct. The endpoint check for the Model I mode is asserted, not shown; I verified it. |
| 6 | Exponential concentration of the uniform measure, N_A = N_B = U = N even | PROVED | Thm 8 | Correct. A static counting statement only. |
| 7 | Microstate total-variation distance is invariant under fixed bijections | PROVED | Prop 4 | Correct. |
| 8 | "…while macrostate laws can mix" | ARGUED | Abstract, §6.1 | Not valid as a general contrast. See Problem 1. |
| 9 | If the macrostate law is within ε of equilibrium, tails and mean entropy are near equilibrium | PROVED as a conditional; mixing ASSUMED (admitted) | Thms 9(i), 10(v) | Correct, but the assumption carries nearly all of the conclusion. |
| 10 | Exact first and second moments and a Chebyshev bound for random distinct-pair swaps | PROVED; random schedule ASSUMED (admitted) | Thm 9(ii) | Correct. This is the strongest dynamical result. |
| 11 | Zero mean drift from the uniform ensemble; no increase from the mode; nonnegative total drift off the mode | PROVED | Thm 10(i)–(iv), Cor 1 | Correct. Parts (ii)–(iv) are near-immediate from definitions. |
| 12 | Excitation E is energy; 0/1 coordinates are cell occupations; counts are statistical weights | IDENTIFIED / ASSUMED (admitted) | §§4, 5, Table 4 | Supported only by convention. No observation is proposed. A test would need a physical two-reservoir system with measured exchange statistics. |

## 3. Problems

No P0 defects found.

**P1-1. The micro/macro mixing contrast is misleading for the paper's own headline start.** *(main.tex, abstract; §6.1 after Prop 4; §7 item 2)*

- The abstract says any fixed bijection leaves microstate distance invariant "while macrostate laws can mix." Section 6.1 says "By contrast, the macrostate law … can approach π_macro."
- From the single microstate (N, 0), a fixed bijection gives a point-mass macrostate law at all times. At N = 50 its distance from π_macro is at least 1 − π_macro(25) ≈ 0.84.
- For the uniform (k, N−k) ensemble, a cell permutation moving c cells each way gives variance 2c·p(1−p)(N−c)/(N−1), with p = k/N. When the mean is centred (c = N/2), this is smaller than the equilibrium variance by a factor of about 4p(1−p).
- For (40, 10) at N = 50 that is 4.08 against 6.31. In a normal approximation the distance therefore stays near 0.10 at best, and this floor does not vanish as N grows.
- The reported d_TV values (1.12×10⁻³ and 6.70×10⁻⁴) are for schedule-averaged laws. The averaged microstate law gains fine-grained entropy, as the paper itself notes in the preceding sentence.
- *Fix:* State that the demonstrated mixing is over random schedules. Restate Thm 9(ii) as a typicality result: for most schedules, the final E_A is near N/2. That reading is valid for individual reversible histories and is what the paper needs.

**P1-2. The statement about Model II concentration is false.** *(main.tex §5 "Scope of dynamics" and §5.3; README "Sensitivity Notes")*

- The text says Model II "does not concentrate without proportional scaling of (N_A, N_B, U)." The only evidence is the fixed case N_A = N_B = 2.
- For N_A = N_B = n, Var(E_A/U) = (2n + U) / [4U(2n + 1)]. This goes to zero whenever n and U both go to infinity, in any ratio.
- With U = n², Chebyshev gives P(|E_A − U/2| ≥ 0.2U) ≤ 0.032 at n = 100 and ≤ 0.0032 at n = 1000.
- I tag this P1, not P0, because no theorem, table or conclusion depends on it.
- *Fix:* Say "does not concentrate at fixed N_A, N_B as U → ∞."

**P1-3. The drift counterexamples use maps the paper's dynamics cannot perform.** *(main.tex, paragraph after Cor 1; fixture F50)*

- The paper offers two "arbitrary bijection" examples to show that S₀ < S_eq does not fix the drift sign. Model I dynamics are cell swaps, which generate only cell permutations.
- At N = 4, E_A = 3, I computed the class-mean drift for every possible crossing number c = 0, 1, 2, 3, 4. It is 0, +0.283, +0.405, +0.283, 0. The claimed −0.347 is unreachable, and the drift is never negative.
- At N = 10, E_A = 6, every cell permutation with 0 < c < 10 gives a negative class-mean drift. The claimed +0.365 is unreachable.
- In both examples the "naive slogan" therefore holds for class averages under the paper's own dynamics.
- The code only evaluates arithmetic such as `-(2.0/16.0)*s_3_4`; it builds no bijection.
- *Fix:* Say these maps lie outside the swap dynamics, or use single-microstate examples. One cross swap can take E_A = 6 to 5 at N = 10, or E_A = 3 to 4 at N = 4.

**P1-4. The title and framing claim more than the content.** *(title; §1; §5)*

- The title is "Thermodynamics and the Arrow of Time in Zero-Erasure Causal Histories."
- Section 5 says the thermodynamic theorems "do *not* follow from the Mazurkiewicz trace combinatorics or arrow-count conservation." The low-entropy start is assumed.
- No thermodynamic result uses event-ends, the functor or trace equivalence. The macrostate map M is not an instance of the coarse-graining g_*.
- *Fix:* Retitle, or say in the abstract that the two halves are logically independent and the arrow's origin is assumed.

**P1-5. Standard results are not identified as standard, and key precedents are missing.** *(main.tex §§4–6, Table 4)*

- Handshaking, the shell distributions and Hoeffding's bound are attributed. The following appear only as [Proved], with no note that they are textbook material:
  - unitary composition;
  - the hypergeometric mode formula;
  - total-variation invariance under bijections;
  - the linear moment recursion for a Bernoulli–Laplace-type chain;
  - the oscillation bound in Thm 10(v).
- The Ehrenfest urn and the Kac ring are the standard toy models for relaxation with simple or reversible microdynamics. Neither is cited. The typicality literature is represented only by Lebowitz and Albert.
- *Fix:* Add a short statement of what is new, and cite these precedents.

**P1-6. The source of time asymmetry is only partly accounted for.** *(main.tex §5.1, Thm 9(ii))*

- Section 5.1 concludes that an arrow "therefore requires an asymmetric initial boundary condition," from closure of the schedule class under reversal.
- Thm 9(ii) needs a second ingredient: swaps drawn independently of the *initial* microstate. The final microstate is not independent of those swaps.
- If the state at one instant were independent of random swaps on both sides of it, entropy would be expected to rise in both time directions.
- The random schedule is tagged [Assumed], but its role in creating the asymmetry is not stated.
- *Fix:* Add one paragraph saying so.

**P1-7. The verification package is described more strongly than it performs.** *(main.tex "Reproducing the Calculations"; check_paper.py; reproduce.py)*

- The paper says the adversarial suite confirms that check_paper.py "rejects every defect." It tests eight chosen corruptions.
- Prose checks are substring searches over a whole section, so repeated values are not protected. "25.007" appears twice in the §6 prose. Corrupting the exact-chain value alone would pass, because the second occurrence satisfies the check.
- Table 2's panel headings (mode, mean, sizes) are skipped by the parser.
- The shipped fixtures come from the same engine they are compared with. That is a regression test, not independent verification.
- The 24 T48–T51 checks repeat assertions already made inside `binary_scaling_summary`. The "expected" values in T53 and T54 are read from the same fixtures.
- *Fix:* Say "rejects the eight injected corruptions," anchor each check to its sentence, and describe the fixtures as regression data.

**P2 items**

- **Population inversion mislabelled (Thm 6(iii)).** For even N, E = N/2 satisfies E > (N−1)/2, so exact half filling is called "population inversion." There β₊ < 0 but β₋ > 0. The later text says "above half filling," which is inconsistent.
- **"As well as the colder partner's" (§5.2).** This is false when the partner is also inverted. With N = 50, E_A = 48 and E_B = 40, the transfer raises joint multiplicity but lowers B's.
- **"Only the activity and flux counts … survive arbitrary mergers" (§3).** Internal counts, crossing counts and length survive too, as Table 1 shows.
- **Provenance of |Φ_B| ≤ X_B.** Event-end accounting is tagged [Proved] in Table 4, but this inequality is only cited to [1].
- **Cutoff constant (§6.1, remark 2).** The ½N ln N figure is for the lazy chain. The standard chain in [16] relaxes about twice as fast, so its constant must be about half this. The conversion is not stated.
- **Beta(2,2) limit.** It is tagged [Calculated], but a limiting law is not established by one evaluation at U = 1000. Cite or prove it.
- **Notation.** ΔS_eq uses the mode entropy, while S_eq is the mean entropy. At N = 50 these are 64.941 and 64.444.
- **Thm 4(ii).** "Exclusive event-assignment" is not defined.
- **§7 item 2.** "Interacting … Hamiltonians (built from general U(2) pair gates)" does not fit the paper's setup. Those gates act on a single amplitude space ℂⁿ, where there is no interaction between occupations.
- **§1.** The "two persistent mistakes" are attributed to no one.
- **Jargon.** Examples are "distinction cells," "Minimal-Distinction Start," "lockstep," "adversarial suite" and the filename `fig3_break_it_scaling.pdf`.
- **PDF text.** The command extracts as "^--from-scratch." Check how it renders.

## 4. What is solid

**Reworked in full**

- **Thm 9(ii).**
  - With k ones in A, the down and up probabilities are k²/[N(2N−1)] and (N−k)²/[N(2N−1)].
  - The mean change is −2y/(2N−1), and the mean squared change is N/[2(2N−1)] + 2y²/[N(2N−1)].
  - Combining them gives E[Δ(y²)] = N/[2(2N−1)] − (2/N)y², hence v = N²/[4(2N−1)]. Both formulas in (21) and the bound (22) follow.
  - *Scope:* every initial state, symmetric Model I, independent uniform distinct-pair swaps.
  - *Numbers at N = 50, t = 400:* mean 25.0071, second moment 6.31318 and Chebyshev bound 0.0631, all as printed.
- **Thm 7 modes.**
  - Substituting E_B = U − E_A gives exactly the stated thresholds in both models.
  - I checked the omitted endpoint step. The Model I threshold lies strictly above max(0, U−N_B) and strictly below min(N_A, U)+1, so the mode and tie statements hold with no edge exceptions.
- **Thm 8.** The product identity, the use of m + j ≤ N, the squaring step and the index count are all correct.
- **Thm 10(v).** The centring argument is correct and gives the constant ε(S* − S_min).
- **Exhaustive N = 4 check.** A permutation that moves two cells each way reproduces every reported figure by hand: 18 strict decreases, +20.1419 total, +0.4055 intermediate mean and +3.5835 from (4, 0).

**Checked and correct**

- Thms 1–6, Props 1–4 and Cor 1, each within its stated finite hypotheses.
- All 17 exact ratios in Table 2, all rows of Table 1, and the N = 4 and N = 10 rows of Table 3 with the bounds at larger N.
- C(79, 60) ≈ 8.84×10¹⁷, the Model II value 0.4343 at U = 1000, and the limit 0.432.
- 151 quotient checks (75 + 76), 95 assertions and 339 manuscript checks (318 + 21), counted from the source.
- lcm(1,…,20) = 232,792,560 is attainable with total cycle length 97. This agrees with the stated g(100).

**Consistency of the simulations**

- The fixed schedule sends (50, 0) to E_A = 27, so it moves 23 cells each way.
- I then predict mean entropy changes of about +18.40 from (40, 10) and −0.50 from the mode. The paper reports +18.327 ± 0.050 and −0.484, which is consistent.
- The reported minimum entropy of 56.885 over 200 schedules corresponds to |E_A − 25| = 10. The paper's exact chain gives this a probability of about 2.4% in 200 draws. That is unusual but not alarming.

**Disclosure**

- The paper openly tags its model inputs and assumptions, and it lists the origin of the low-entropy start and autonomous equilibration as open.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Trace invariance | 0.99 | Short complete induction. |
| 2. Conservation and blindness | 0.99 | Elementary; one part is definitional. |
| 3. Event-ends and functor | 0.99 | Direct set identity; counterexample checked. |
| 4. Unitary layer and swap reset | 0.99 | Standard linear algebra. |
| 5. Ratios, log-concavity, modes | 0.99 | Rederived, including endpoints. |
| 6. Static concentration | 0.99 | Rederived; numbers agree. |
| 7. Total-variation invariance | 0.99 | One-line proof. |
| 8. "Macrostate laws can mix" under a fixed bijection | 0.25 | True for some ensembles and arbitrary bijections; false from (N, 0), and bounded away from zero for separated ensembles under swaps. |
| 9. Conditional mixing bounds | 0.99 | Correct as implications. |
| 10. Random-swap moments | 0.99 | Fully rederived. |
| 11. Equilibrium invariance and drift | 0.99 | Re-indexing and maximality. |
| 12. Physical identifications | Not assignable | Modelling choices with no test offered. |

**Work as a whole: 0.95.** This is my probability that every numbered theorem, proposition and corollary is correct as stated and every printed table value is right. It does not cover the surrounding prose, where I found false statements, or the physical interpretation.

## 6. What would change my mind

**Upward**

- A theorem showing that a deterministic, state-independent reversible rule drives macrostate laws or coarse observables toward equilibrium from a broad class of low-entropy ensembles, with a rate.
- A typicality restatement of Thm 9(ii) for individual schedules, with the independence assumption stated.
- A thermodynamic result that needs the trace or event-end structure.
- A clear statement of what is new relative to the Ehrenfest, Kac-ring and Bernoulli–Laplace literature.

**Downward**

- A counterexample to any numbered result within its hypotheses.
- A from-scratch run that fails to reproduce the shipped fixtures or tables.
- Evidence that [1] does not contain the cited Theorem 3 or equation (7), or defines events incompatibly.
- Retaining the abstract's mixing claim or the Model II statement after correction is requested.

## 7. Not checked

- **Code execution.** I ran nothing. Seeded outputs (trajectories, the 200-draw ensembles, the 200 schedules) are taken from the logs, with only the plausibility checks above. I would need a runnable copy with the pinned dependencies.
- **Exact d_TV and entropy-gap values.** I confirmed their size by approximation, not digit by digit.
- **Larger Table 3 entries.** I did not recompute the exact tails at N = 20, 50, 100 and 200.
- **Maximality of g(100).** I confirmed the value is attainable and matches the known figure, but did not prove it is the maximum.
- **Figures 2 and 3.** The image files are not in the room; I saw only plotting code and extracted text.
- **Reference [1].** Not supplied. I could not check the imported definitions, its Theorem 3 or its equation (7).
- **Other references.** I could not verify DOIs, page numbers or the exact statements of cited theorems from the room. My remarks on [16] and on missing precedents use general knowledge.
- **Checksums.** The listed hashes agree between the manifest and SHA256SUMS. I did not recompute them.
