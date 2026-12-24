<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:01:01.005194+00:00, input_sha256=66941596bb5ab85ecfd06fddba9a7295bc001209217e7c82dd6f38b1e76287ba -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

**What is established.** The numbered theorems, propositions and corollary are elementary finite combinatorics, linear algebra and probability. I found no false step in their proofs, apart from one wrong parenthetical in the statement of Theorem 9(ii). Every table entry I recomputed agrees with the text and the fixtures.

**What is not established.** Several summary claims in the abstract, introduction and Section 7 go beyond those theorems:
- that systematic entropy growth "requires" a start below typical equilibrium entropy, or that such a start "yields" it;
- that exponential concentration is proved for both reservoir models;
- that Theorem 9 proves concentration under random transpositions.

**Most important problem.** The mixing hypothesis of Theorem 9(i) cannot hold for the dynamics named in the title. A fixed reversible history leaves the total-variation distance to equilibrium exactly unchanged, so a low-entropy start never satisfies the hypothesis. The paper's only general route to probable growth therefore depends on external randomness in the schedule. The paper assumes that randomness but never says it is logically necessary.

All the serious defects can be repaired by rewording and a few short lemmas.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Length, local histories and touch counts are trace invariants; list position is not | PROVED | Thm 1, Prop 1 | Correct for finite schedules. The converse is cited, not proved. |
| 2 | Net balance sums to zero while length grows; net flux misses internal activity | PROVED | Thms 2, 3 | Correct and elementary. The silent-ledger part is true by construction, because the future is *defined* to depend only on balance. |
| 3 | Event-ends give activity, flux and internal counts, and coarse-graining preserves activity and flux | PROVED | Thm 4 | Correct on schedules. |
| 4 | Coarse-graining is non-injective and does not descend to traces | PROVED | Prop 2 | Correct; the explicit witness is valid. |
| 5 | Pair unitaries compose reversibly with constant fine-grained entropy | PROVED, given ASSUMED unitarity | Thm 5 | Correct. Unitarity is openly stated as a premise. |
| 6 | A swap with a prepared environment resets a subsystem without global erasure | PROVED (map); ARGUED (heat cost) | Prop 3 and following text | The map is correct. The k_BT ln 2 sentence is not derived and is loosely worded. |
| 7 | Exact coldness ratios, favored direction, strict log-concavity, modes | PROVED | Thms 6, 7 | Correct for both models under the stated size conditions. |
| 8 | Excitation is energy; multiplicity is statistical weight; 0/1 coordinates of ℂⁿ are cell occupations | IDENTIFIED / ASSUMED | Secs 4, 5 | The first two are tagged. The third is not flagged. A test would need a physical system whose exchange gates act as classical swaps on occupations. |
| 9 | Exponential concentration under the uniform measure | PROVED for Model I, N_A=N_B=U=N even | Thm 8 | Correct in that case only. The abstract presents it as covering both models. |
| 10 | Probable concentration under mixing or random transpositions | PROVED conditionally (9(i)); mean only (9(ii)) | Thm 9 | 9(i) is a correct implication with a problematic hypothesis. 9(ii) gives no concentration. |
| 11 | Zero mean drift from uniform equilibrium; no increase from the mode | PROVED | Thm 10, Cor 1 | Correct for any bijection chosen independently of the state. |
| 12 | Systematic growth requires, and is yielded by, a start below typical equilibrium entropy | ARGUED | Abstract, Sec 1 item 5, Sec 6.2 | Not proved. Both directions fail as literally stated. |

## 3. Problems

### P0

**P0-1. The mixing hypothesis is unsatisfiable for any fixed zero-erasure history started out of equilibrium.**
*`main.tex`, Theorem 9(i), Section 6.1, Section 7 item 2.*

- For a bijection F of the shell, F preserves π. Hence d_TV(F₊μ, π) = sup_E |μ(F⁻¹E) − π(F⁻¹E)| = d_TV(μ, π), where F₊μ is the law of F(x). The distance never changes.
- From the single microstate (N,0) it stays at 1 − 1/C(2N,N). From the uniform (40,10) ensemble at N=50 it stays at about 1 − 10⁻⁹ through all 400 steps.
- So 9(i) applies only after averaging over random schedules. That averaged law does not have constant Gibbs–Shannon entropy. It rises from 0 toward ln C(2N,N), using randomness supplied from outside.
- This does not contradict Theorem 5(iv), but the paper never states the tension. It is central to the opening question of the abstract.
- Section 7 lists autonomous approach to small total-variation distance as an "open dynamical problem". For the full microstate law under a deterministic bijection it is impossible, not open. The analogous trace distance to the maximally mixed state is also invariant under unitary evolution.

*Fix:* State the hypothesis for the law of the macrostate E_A. The proof is unchanged, and closed dynamics can then satisfy it. State the invariance above explicitly. Reword frontier 2 in terms of macrostates, observables or reduced states.

**P0-2. The headline "requires" and "yields" claims are not proved and fail as stated.**
*`main.tex`, abstract, Section 1 item 5, Section 6.2.*

The abstract says the paper will "prove via a Break-It theorem and intermediate controls that … systematic entropy growth requires starting below typical equilibrium entropy". The introduction says "starting below typical equilibrium entropy yields positive drift". Neither "typical equilibrium entropy" nor "systematic" is defined.

- *"Yields" is false without a dynamical hypothesis.* The paper's own empty-history and internal-swap examples (Section 6.1) show zero drift from S=0. Drift can also be negative. At N=4, take the uniform ensemble on E_A=3. Its entropy is ln 16 ≈ 2.77, below the equilibrium mean of 3.11. Let F exchange two of its states with (4,0) and (0,4) and fix everything else. The mean drift is −(2/16) ln 16 ≈ −0.35.
- *"Requires" is false for general bijections.* At N=10 the equilibrium mean entropy is 10.571. The E_A=6 macrostate has S = ln 44100 = 10.694, which is above that mean. Its 44100 states fit injectively into the 63504 mode states, so some bijection gives mean drift ln 1.44 ≈ +0.365.
- Corollary 1 concerns *non-mode* starts summed over all of them. It does not concern below-typical starts.

*Fix:* Define S_eq = E_π[S] and add two short statements.
- (a) ΔS ≤ S* − S₀ always, so growth larger than S* − S_eq does require S₀ < S_eq.
- (b) If the macrostate law is within ε of equilibrium, the mean final entropy is within ε(S_max − S_min) of S_eq. The sign of the drift is then that of S_eq − S₀, up to that error.

**P0-3. The bridge from random swaps to concentration is misstated.**
*`main.tex`, Theorem 9(ii), the paragraph after its proof, the abstract, Section 7 item 1.*

- *Mean is not concentration.* Section 7 says Theorem 9 "proves" that a "random-transposition hypothesis, concentrates the final state near equilibrium with high probability". Theorem 9(ii) proves only the mean of E_A. A law split equally between 0 and N has the same mean. Concentration is reached only through cited mixing theorems.
- *The stated rate is wrong on its natural reading.* The text says d_TV "drops sharply to exponentially small ε on the timescale T = O(N ln N)". The paper's own eq. (21), from the separated start, gives d_TV ≥ ½(1 − 2/(2N−1))^T. At T = C·N ln N this is about ½N^(−C), which is polynomial in N. Error exponentially small in N needs T of order N². At N=50, T=400 the lower bound is 1.4×10⁻⁴, already larger than the static tail of 1.2×10⁻⁴.
- *The chain is not "equivalently the Bernoulli-Laplace urn".* The standard urn swaps one ball from each side at every step and has mean factor 1 − 2/N. The paper's chain makes a cross-reservoir swap with probability N/(2N−1), so it is a lazy, time-changed version. As I recall, the cited random-transposition theorem also uses a walk that includes identity moves. The paper's distinct-pair walk alternates parity on the permutation group and mixes only after projection to 𝒳_N.

*Fix:* Correct the rate and the equivalence, and prove concentration directly. With y = E_A − N/2, the same one-step probabilities give

E[y²_{t+1} − y²_t | y_t] = N/(2(2N−1)) − (2/N) y_t².

Hence E[y_t²] = v + (y₀² − v)(1 − 2/N)^t with v = N²/(4(2N−1)). Chebyshev's inequality then gives concentration without any cited theorem. In addition, from (N,0) the law is uniform within each macrostate by symmetry. The exact total-variation distance is therefore computable from an (N+1)-state chain.

**P0-4. The abstract claims dynamics and concentration for Model II that the paper does not supply.**
*`main.tex`, abstract, "Fourth".*

- The abstract reads: "pairing reversible bijective updates with two explicit discrete reservoir models (binary distinction cells and Einstein-solid oscillators) … we prove … uniform-measure exponential concentration".
- Section 5 says Model II is treated "without specifying an explicit oscillator exchange dynamics".
- Theorem 8 covers only Model I with N_A = N_B = U = N even.
- Unqualified, the Model II claim is false. With N_A = N_B = 2 and U → ∞, E_A/U tends to a Beta(2,2) law, and P(|E_A − U/2| ≥ 0.2U) tends to 0.432 with no decay.

*Fix:* Restrict the sentence to equal, half-filled binary reservoirs, or prove a Model II result with proportional scaling of N_A, N_B and U.

### P1

**P1-1. An unflagged identification links the unitary layer to the thermodynamic layer.** *`main.tex`, Sections 4 and 5.*
- The lifted operators act on ℂⁿ, whose basis has n vectors. Section 6 uses 2ⁿ occupation strings.
- A permutation matrix does act bijectively on 0/1 vectors in ℂⁿ, so the mathematics works. But reading amplitude coordinates as classical occupations is an extra modelling step. An occupation-level quantum swap would act on a pair space ℂ²⊗ℂ², not through a U(2) matrix on ℂ².
- *Fix:* Tag this as [Model input] and state which space Section 6 uses.

**P1-2. The N=4 check does not confirm Corollary 1 as claimed.** *`main.tex`, Section 6.3, last bullet; `reproduce.py`, T60.*
- The corollary sums over all 34 non-mode states. The +0.405 figure covers only the 32 intermediate ones.
- An arbitrary bijection can make the 32-state sum negative. Exchanging the two extreme states with two intermediate ones gives a mean of −0.17.
- The same gap affects the sentence after the corollary, which uses it to separate intermediate starts from Ω₀ = 1.
- *Fix:* Report the 34-state sum as the check of the corollary, and describe +0.405 as specific to one schedule.

**P1-3. Provenance tags overstate what is reproved.** *`main.tex`, Table 4; `README.md`, "Epistemic Provenance".*
- Table 4 lists results citing Hoeffding and Diaconis–Shahshahani as "reproved here". The README says Hoeffding's result is "reproved on finite shells".
- Only a weaker bound with prefactor N is proved. Hoeffding's inequality and the mixing theorems are cited.
- *Fix:* Add a separate [Cited] tag.

**P1-4. The described checker coverage exceeds the code.** *`check_paper.py`; `main.tex`, "Reproducing the Calculations"; `README.md`.*
- "Every cell of Tables 1–3" is wrong for Table 1. `check_table1` reads columns 2–6 only, so the row labels and the "Subsystem B" column are never compared.
- "Theorem inequalities against regenerated outputs" are substring searches of the LaTeX source. They show that the text is present, not that it is true.
- Several prose numbers are hard-coded strings rather than values taken from `results.json`. Examples are 1.10×10⁻⁵⁹, 2.31×10⁻⁸, 9.91×10⁻³⁰ and 1.60×10²⁸.
- *Fix:* Check the missing columns, derive the strings from results, and describe the rest as text-presence checks.

**P1-5. Numerical verification is overstated.** *`main.tex`, Section 6.3 and Table 4.*
- The text says the runs "verify" Theorem 9. No test evaluates a total-variation distance, and by P0-1 the fixed-schedule runs cannot satisfy 9(i).
- Table 4 claims Gaussian checks "across all N ∈ {4,…,200}". The code checks six values: 4, 10, 20, 50, 100 and 200.
- *Fix:* List the six values and add the exact finite-chain calculation from P0-3.

**P1-6. The Landauer sentence is underived and misplaces the cost.** *`main.tex`, after Prop 3.*
- For an equiprobable input, the environment bit is already uniformly random after the swap. The model has no energy levels or bath, so re-thermalizing that bit need not release heat.
- The k_BT ln 2 cost attaches to restoring the environment to its reference state e=0.
- *Fix:* Reword accordingly and mark it as a cited result.

**P1-7. Theorem scope is described too broadly.** *`main.tex`, "Reproducing the Calculations"; `README.md`.*
- Both describe proofs "for all finite N" or "all finite systems". Theorems 8 and 9 require N_A = N_B = U = N even.
- Section 5 says plainly that Theorems 6 and 7 do not follow from the causal-trace layer. The same is true of Theorems 8–10, which use only finite sets, bijections and random swaps. Given the title, this should also be stated.

**P1-8. Standard results lack attribution.** *`main.tex`, Sections 3 and 6.*
- The zero-sum balance and O_A = 2|h| are the directed handshake identities. They are tagged only [Proved].
- Landau's function, Loschmidt's reversal argument and finite recurrence are used or named without references.

**P1-9. The reproduction gate is fragile.** *`reproduce.py`, `run_from_scratch`.*
- It demands exact text identity of `fixtures.json`. That file stores round-off residuals such as 3.2079546957437097e-16.
- A different Python build, math library or processor could plausibly fail the gate with no scientific discrepancy.
- *Fix:* Compare exact fields exactly and floating-point fields with tolerances.

### P2

- **Section 6.1:** 4.30×10⁻⁹ / 9.91×10⁻³⁰ ≈ 4.3×10²⁰, so "twenty-one orders" should be "more than twenty". Item 4 shows recurrence, not absence of growth, so it is not a counterexample of the same kind as items 1–3.
- **Section 5.1:** "no transition to E ≥ 1 is possible" makes no sense at U = N_A + N_B, where the excitation is already maximal.
- **Section 2:** The realizability statement omits a consistency condition. Each event must appear on the list of every account it touches.
- **Section 4:** An internal unitary restricted to one scalar coordinate is not generally a phase factor.
- **Theorem 4(iv):** "Functor from finite sets to schedules" should name the target category, for example A ↦ ℋ(A) into sets.
- **Section 7 item 3:** X_B counts crossings in both directions, not only those "leaving" B. The k ln 2 horizon capacity is an untagged physical assertion.
- **README:** The mode does not move "linearly" with N_A, because N_A also appears in the denominator.
- **`engine.py`, F22:** `initial_system_distinct` is the constant `(0 != 1)`, so it tests nothing.
- **`test_adversarial.py`:** Test 8 needs a `results.json` that is not among the distributed files. The suite therefore appears to fail if run directly on the shipped package.
- **Wording:** "Break-It", "Two Afternoons", "silent ledger" and the details of `-O` refusal read as internal project language. "Invariance of equilibrium" would be clearer than "Break-It theorem".

## 4. What is solid

**Reworked in full:**

- **Theorem 7, both models.**
  - Substituting E_B = U − E_A gives E_A(N_A+N_B+2) > (N_A+1)(U+1) for Model I and E_A(N_A+N_B−2) > (N_A−1)(U+1) for Model II.
  - I checked the endpoints. The Model I threshold lies strictly between U−N_B and N_A+1 and is below U+1. The floor formula therefore always lands in range, and an integer threshold always gives a genuine two-point tie. The same holds for Model II with N_A, N_B ≥ 2.
- **Theorem 8.** The product identity, the bound m+j ≤ N and the count of at most N tail indices are all correct. Scope: N_A=N_B=U=N even.
- **Theorem 9(ii).** The up and down probabilities are (N−k)² and k² over N(2N−1), and eq. (21) follows. I reproduced 34.011, 28.248 and 25.007.
- **Bernoulli–Laplace ensemble.** My second-moment formula predicts standard errors of about 0.166 at t=50 and 0.176 at t=100. The fixtures give 0.168 and 0.166, which is consistent with 200 samples.
- **N=4 enumeration.**
  - The reported figures are mutually consistent. The 18 strict decreases must split into 16 moves to Ω=16 and 2 moves to Ω=1.
  - The total mode loss of 20.14 then equals the gain of 32×0.405 + 2×3.584.

**Also checked:**

- Theorems 1–5, 6 and 10, Propositions 1–3 and Corollary 1 are correct with their stated hypotheses.
- Theorem 7(iii) is correct for differentiable concave functions, including the remainder statements.
- All 17 exact ratios in Table 2 are correct, as is the Model II mode of 19 against a mean of 20.
- All counts in Table 1, and the N=4 and N=10 counts and tails in Table 3, are correct.
- The totals of 75 and 76 quotient checks (151 together) match the loops in the code.
- g(100) = 232,792,560 agrees with the known value.
- The hashes listed in the manifest and in `SHA256SUMS` agree with each other.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Trace invariants | 0.99 | Short complete induction |
| 2. Balance and flux blindness | 0.99 | One-line cancellation |
| 3. Event-end accounting | 0.99 | Direct preimage identity |
| 4. Trace failure under merging | 0.99 | Explicit witness |
| 5. Unitary composition | 0.99 | Standard linear algebra |
| 6. Swap reset (map only) | 0.99 | Four-state check |
| 6b. Heat-cost sentence as worded | 0.25 | Cost attached to the wrong step |
| 7. Coldness, direction, modes | 0.99 | Algebra and endpoints reworked |
| 8. Amplitude-to-occupation reading as physics | 0.3 | No support offered |
| 9. Concentration, Model I symmetric case | 0.99 | Proof reworked |
| 9b. Concentration as worded in the abstract | 0.03 | Not proved for Model II; fails without scaling |
| 10. Theorem 9(i) as an implication | 0.99 | Immediate from the definition |
| 10b. "Theorem 9 proves" concentration under random transpositions | 0.03 | It proves only the mean; the conclusion itself is true |
| 10c. Exponentially small ε at T = O(N ln N) | 0.05 | Contradicted by eq. (21), unless "exponential" refers to an offset in time |
| 11. Zero drift, no increase from the mode | 0.99 | Re-indexing argument |
| 12. "Requires" and "yields" as stated | 0.05 | Counterexamples in both directions |

**Work as a whole: 0.05.** This is the probability that every central claim is correct *as worded* in the abstract, introduction and Section 7, and is supported by the result cited for it. It is low because I have explicit counterexamples to some of that wording. It is not a judgement on the numbered theorems, whose mathematical content I rate at about 0.97 jointly, setting aside the "equivalently" parenthetical in Theorem 9(ii).

## 6. What would change my mind

**Upward:**
- Restating Theorem 9(i) for the macrostate law and stating that total-variation distance is invariant under fixed bijections.
- Defining typical equilibrium entropy and proving the two short drift statements in P0-2.
- Adding the second-moment proof of concentration under random swaps and correcting the mixing rate.
- Restricting the abstract to the model and sizes actually covered.
- A demonstration that some fixed or autonomous exchange dynamics drives the macrostate law to equilibrium. This would be a real advance beyond the present content.

**Downward:**
- A failed from-scratch run on scientifically relevant fields, not just round-off.
- Evidence that Theorem 3 or eq. (7) of the companion paper [1] does not say what is attributed to it.
- Keeping the "requires" or "exponentially small" wording after the counterexamples above.

**On P0-1 specifically:** I would withdraw it if the text already restricted the hypothesis to averages over random schedules and noted that no single history can satisfy it. I did not find such a statement.

## 7. Not checked

- **Execution.** I ran no code. Seeded results, including S(400) = 64.627, the 200-draw ensembles and the 83 passing assertions, are taken from the supplied fixtures and log. Checking them needs a working environment with the pinned packages.
- **One unusual fixture.** The minimum final entropy of 56.885 corresponds to |E_A − 25| = 10. That has equilibrium probability about 1.2×10⁻⁴ per draw, or roughly 2.4% across 200 draws. It is plausible and not evidence of error, but a re-run would settle it.
- **Large entries in Table 3.** For N ≥ 20 I compared the text with the fixtures but did not recompute the integers.
- **Figures 2 and 3.** The image files were not supplied. I saw only captions, plotting code and extracted labels.
- **Hashes.** I compared the listed values but did not recompute any.
- **Companion paper [1].** Its Theorem 3, eq. (7) and pair kinematics are cited but not in the room.
- **References.** DOIs and page numbers were not looked up. Those I recognise look right from memory. My remarks on the exact walk used by Diaconis and Shahshahani also rest on general knowledge, and the original papers would be needed to confirm them.
