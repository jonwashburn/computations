<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T02:34:37.624709+00:00, input_sha256=7d26baa16c284c45da1fb5a4ae6393a740b0bfd88db354832ed380dd998d3b07 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`

`Engineering Utility Verdict: N/A (pure theory)`

Every numbered theorem and proposition I reworked is correct under the hypotheses written in its own statement, and the table values I spot-checked agree with the companion fixtures. The mathematics is elementary and mostly textbook. The paper does not establish its headline thesis, that unitary turning, spin-1/2, the Born rule and Tsirelson correlations are "forced on this carrier" by reversible exchanges.

The most important problem is that each headline result rests on an extra input that the prose presents as an output:
- Norm preservation is Premise P3.
- The unit slope is a choice of parameter.
- The 720° sign needs a unit-determinant choice that zero price does not make.
- The Born theorem needs additivity on unnormalized vectors.
- The tensor product is part of Premise P1.

Three sentences that carry the derivation are false as written, and I give explicit counterexamples below. One displayed number in the proof of Theorem 4 is wrong, though harmlessly, and the checker advertised as covering "every" number does not cover it.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Equal forward and inverse price holds iff \|det M\|=1; given that, zero price holds iff M is unitary | PROVED | Thm 1 | Complete. Hypothesis: M ∈ GL(2,ℂ). The zero-price locus is U(2), not SU(2). |
| 2 | Price equals J(σ_max²); Pauli-average law; three-account failure | PROVED | Prop 2 | Correct. The failure is shown for n=3 only, though it extends trivially by block sum. |
| 3 | exp(−J(x/y)) is not positive-semidefinite | PROVED | Thm 4 | Correct. One displayed intermediate decimal is wrong and does not affect the result. |
| 4 | K_J = 2xy/(x²+y²) is positive-semidefinite, and strictly positive for distinct points | PROVED | Thm 5 | Correct. It is a diagonal rescaling of a Cauchy matrix, which is classical and not credited. It is never used later. |
| 5 | Persistent dynamics "must" have zero price | ARGUED, then ASSUMED (P3) | Sec. 1, end of Sec. 3 | The argument is invalid (see P0-1). P3 openly assumes the conclusion. |
| 6 | Two mirrors at d=e^{−E/2} compose to a rotation by 2·arctan(sinh(E/2)); fine steps converge to exp(−iEσ_y) | PROVED | Thm 6 | Correct identity and limit. |
| 7 | The two-mirror product is the turning law, with E an action or energy parameter and the conversion constant "fixed to 1" | IDENTIFIED | Abstract, Sec. 4 | Unsupported. The mirrors are defined, not derived from P1–P3. The constant is a convention. No observation is offered that would test it. |
| 8 | SU(2) acts as rotations; −I at 2π, +I at 4π | PROVED | Prop 9, Thm 10 | Correct and classical, and credited as such. The claim that pr(M)=0 selects SU(2) is false. |
| 9 | Born rule w(r)=r² without continuity | PROVED from (i)–(iii); hypothesis (iii) is ASSUMED | Thm 11 | The proof is complete. The physical reading for a normalized pair does not follow. |
| 10 | Z-readout erases X-certainty | PROVED | Prop 12 | Correct for the dephasing channel as defined. The stated moral about classical models does not follow. |
| 11 | Classical bound 2, quantum bound 2√2, attainment | PROVED | Thm 13 | Correct, standard and credited. The tensor product, the entangled state and the expectation rule are inputs. |
| 12 | Real scalars collapse the structure, so ℂ² is singled out | PROVED (narrow); ARGUED (broad) | Prop 14, Sec. 7.1 | The narrow proposition is correct. The broad sentence is contradicted by the paper's own theorems. |

## 3. Problems

**P0-1. The inference from persistence to zero price is false.** (`main.tex`, Sec. 1 and end of Sec. 3)

- *Text:* "To persist without freezing or blowing up, an unrecorded step between two accounts must have zero exchange price", and "Persistent dynamics on reversible pairs must therefore live on the zero-price unitary locus."
- *Counterexample:* M = [[0, −4], [1/4, 0]].
  - It has det M = 1, so it is price reversible, and M² = −I, so M⁴ = I.
  - It never freezes or blows up, yet its price is ½(16 + 1/16) − 1 = 7.03125 = J(16).
- *Continuous version:* S R(t) S⁻¹ with S = diag(2, 1/2). It obeys the group law and keeps every nonzero vector's norm within a factor of 4 for all time.
- *What is true:* boundedness gives a group conjugate to a unitary one, not a zero-price one.
- *Theorem 8(i)* treats only scalar exponentials, so its "sharp dichotomy" misses these cases.
- *Fix:* delete "must". State that norm preservation is Premise P3 and that Theorem 1 then identifies it with U(2). Remove any suggestion that unitarity is derived.

**P0-2. "Unit conversion constant fixed to 1" is a convention presented as a result.** (Abstract, Sec. 1, Thm 6(iv), text after Thm 6, Table 4)

- With d = e^{−κE} the same construction converges to exp(−2iκEσ_y). The value 1 comes from choosing κ = 1/2.
- The output side is also conventional. In the paper's own Theorem 10 notation, exp(−iEσ_y) is a spatial rotation by 2E, so the slope would be 2.
- The mirrors R₁ and R₂ are introduced by definition. Nothing in P1–P3 yields them, their dependence on d, or a reason that dynamics should be built from them. Any other line angles give another "law".
- The construction yields only real rotations generated by σ_y. The general frequencies and basis in Theorem 8(ii) are inserted by hand. No time variable or physical unit is attached to E.
- *Fix:* describe Theorem 6 as an explicit construction in a chosen parametrization. Drop "fixed to 1", "pinned" and "no tunable constant".

**P0-3. The zero-price locus is U(2), so it does not force the 720° sign.** (Text after Thm 10, Sec. 5 opening, Table 4)

- *Text:* "What Exchange Physics contributes is deriving SU(2) directly as the zero-price balance locus pr(M)=0." Theorem 1(iii) proves the locus is U(2).
- *Counterexample:* diag(1, e^{iθ}) has zero price for every θ and induces exactly the same spatial rotation as R_z(θ). It returns to +I at 360°.
- The sign at 2π therefore depends on imposing det U = 1, an extra choice.
- *Fix:* state unit determinant (a traceless generator) as an additional assumption. Say that the sign becomes observable only relative to a reference path.

**P0-4. The Born claim is overstated for a single complex pair.** (Abstract, Sec. 6.1, comparison with Gleason)

- *Text:* on a single pair, "imposing unitary phase invariance (magnitude-only dependence) together with orthogonal additivity closes uniqueness completely."
- *Countermodel on normalized pairs:* assign p = g(|⟨e,ψ⟩|²) with g(u) = 3u² − 2u³.
  - It is nonnegative, depends only on magnitude, has g(0)=0 and g(1)=1, and sums to 1 in every orthonormal basis of ℂ².
  - For amplitudes 3/5 and 4/5 it gives 0.295488 and 0.704512, not 0.36 and 0.64.
- Magnitude-only dependence therefore does not repair the failure of Gleason's theorem in dimension 2. Uniqueness comes from demanding additivity for vectors of every norm, with the same function w giving the total. The paper neither highlights nor justifies this for a physical pair.
- *Second gap:* the prose derives (iii) from the sum depending "only on the vector norm". That condition alone also allows w(r) = (1+r²)/2. The hypothesis w(0)=0 must be stated.
- *Fix:* tag (iii) as `[Assumed]`, explain its operational meaning for unnormalized vectors, and give the normalized countermodel.

**P0-5. A displayed number is wrong, and the verification claim that should have caught it is false.** (Proof of Thm 4; "Reproducing the calculations"; `check_paper.py`; `README.md`)

- The cubic base for u₃ is printed as 0.64049…. The correct value is 0.64047397…. Its fourth power gives the printed 0.16826970, whereas 0.64049⁴ is about 0.168287. I tag this P0 because the rubric lists numerical mismatch there. Only positivity of the base is used, so the theorem is unaffected.
- The paper says the checker verifies "every displayed fraction, numerical entry, and inequality direction". It does not:
  - The two cubic bases and the four eight-digit intermediate values are never compared.
  - The assertion count 138 is captured by a regular expression but never compared.
  - The price nonnegativity check (Theorem 1) and the kernel check (Theorem 5) use patterns that run on to a later "≥ 0". Flipping the displayed inequality in either theorem would still pass.
- *Fix:* correct the digit, extend the checks, anchor the patterns, and replace "every" with an accurate list.

**P1-1. The claimed collapse for real scalars is contradicted by the paper.** (Sec. 7.1)

- *Text:* "Dropping complex phase collapses the geometric and quantum structure immediately."
- The following survive with real entries: the two-mirror law (entirely in SO(2)), the Born theorem, the Z/X example, and the attainment of 2√2 (real operators σ_z, σ_x and a real state).
- What is lost is the three-dimensional rotation group. That is all Proposition 14 shows, and it does not "pin down why the minimal carrier is specifically ℂ²". ℂ² is Premise P1.
- *Fix:* limit the claim to the loss of SU(2) and SO(3).

**P1-2. Positive-semidefiniteness and reflection positivity are conflated.** (Sec. 3, Fig. 1 caption, keywords)

- No reflection is ever defined.
- *If ln x is Euclidean time*, the relevant matrix is K(u_i + u_j). Then K_J fails too: for points 0 and b, the determinant is sech(2b) − sech²(b) < 0.
- *If x and y are field values across a bond*, positive-semidefiniteness is the right test. But the two-step kernel ∫K_exp(x,z)K_exp(z,y)dz/z is automatically positive-semidefinite, so a Hilbert space can still be built.
- "Obstructing any positive Hilbert-space inner product" is therefore too strong.
- *Fix:* claim only failure of Gram positivity, or define the reflection and prove the matching statement.

**P1-3. The entanglement claim is circular.** (After Thm 13)

- *Text:* Exchange Physics provides "a unified physical origin for… its tensor-product entanglement."
- The tensor product is assumed in P1. Prices are defined only on single pairs, local unitaries cannot create |Φ⁺⟩, and no joint exchange is given.
- Theorem 13 also uses the expectation ⟨v,Sv⟩ on ℂ⁴, which Theorem 11 does not supply.
- *Fix:* list these as inputs.

**P1-4. The incompatibility moral does not follow.** (Sec. 6.2)

- Disturbance by a readout does not show that a single pair cannot be modelled classically. Explicit hidden-variable models of a single two-level system are known, and toy classical models show the same disturbance.
- *Fix:* limit the text to the proved statement, and leave non-classicality to the Bell argument with its locality assumption.

**P1-5. Standard results lack attribution.**

- Two reflections composing to a rotation by twice the angle.
- The Gudermannian function.
- Cauchy's additive equation with a one-sided bound. The text calls the absence of a continuity assumption "remarkable", but this is classical.
- The Cauchy matrix behind Theorem 5.
- The two-dimensional Gleason-type theorem for generalized measurements.
- *Fix:* cite each, and say plainly which statements are new.

**P1-6. Provenance tags mislead.** (Table 4, `README.md`)

- `[Calculated]` is defined as evaluated by `engine.py`, yet it is attached to general proofs such as the universal positivity of K_J and the Born theorem. The code cannot establish these.
- The Born row hides an assumed additivity law under `[Calculated]`.
- The README says such values use "exact rational or 50-digit precision arithmetic". The mirror, spin, CHSH and eigenvalue results are double precision.
- *Fix:* add a "Proved" tag, tag the operational hypotheses `[Assumed]`, and correct the precision statement.

**P1-7. The lockstep check can be skipped silently.** (`reproduce.py`, `run_from_scratch`)

- If `paper/main.tex` or `check_paper.py` is missing beside the script, the run exits successfully without checking the paper.
- *Fix:* fail loudly.

**P1-8. Test coverage is thin.**

- Theorem 1, the Pauli law and the Tsirelson identity are each checked on one or a few hand-picked matrices. Randomized instances and negative controls would be stronger.

**P2. Minor points.**

- *Internal jargon:* "cubic voxel grid", "eight-corner cube walk" and "retirement of rigid lattice clocks" rebut positions the reader has never met. `engine.py` mentions a "webpage, and mechanism film". Script headers say "Paper 1".
- *Uncited entries:* bibliography items `cost` and `dalembert` are never cited.
- *Fig. 1 caption:* it says Q_exp "turns strictly negative near r=7/4". It is already negative as r→1⁺, behaving like −43(ln r)⁸. By hand it is still −0.003 at r=1.9 and is positive at r=2. The value 7/4 is near the trough.
- *Prop 7:* J is defined for x > 0 but evaluated at e^{iθ}. State the extension.
- *Prop 14(ii):* it restricts to SL(2,ℝ), although the paper's own condition is |det M|=1. That gives O(2), which is non-abelian and contains the two mirrors. The conclusion about SO(3) survives.

## 4. What is solid

- **Theorem 1.** I re-expanded the sum of squares. The cross terms combine to −2|Δ|², giving ‖M‖_F² − 2 when |Δ|=1. Vanishing of both squares gives M†M=I. Scope: 2×2 invertible complex matrices.
- **Proposition 2.** The Pauli sum Σσ_μXσ_μ = 2(tr X)I gives the composition law. The three-account squared norms 5 and 6 are right.
- **Theorem 4, reworked in full.**
  - The Toeplitz weights 70, −112, 56, −16, 2 and all four J fractions are correct.
  - The four bounds hold: 0.851535, 0.499695, 0.168270, 0.034890.
  - The final sum is 70 − 95.37136 + 27.9832 − 2.6912 + 0.07 = −0.00936.
  - Direct evaluation gives −0.080075, so the least eigenvalue is at most −0.080075/70 ≈ −0.00114, consistent with the reported −0.003214.
  - *Independent check:* a positive-definite smooth even function needs a nonnegative eighth derivative at 0. For exp(1−cosh h) that derivative is −1 + 63 − 210 + 105 = −43.
- **Theorem 5.** The integral identity, the finite interchange and strict positivity are valid. The value Q_J ≈ 1.207224 is confirmed by hand, and the exact fraction matches it to about nine digits.
- **Theorem 6, reworked in full.** The matrix product, the inter-mirror angle π/2 − 2arctan(d), θ′(E)=sech(E/2), the series E − E³/24 + E⁵/384 and the limit are all correct. The N=256 deficit of 6.36×10⁻⁷ matches 1/(24N²).
- **Proposition 9 and Theorem 10.** Correct for SU(2) as stated.
- **Theorem 11.** Correct as a statement about functions satisfying (i)–(iii) on all of [0,∞).
- **Proposition 12 and Theorem 13.** The dephasing traces, the identity 8I − 2√2 S, the bound and the attainment are correct.
- **Tables and counts.** The entries I spot-checked in Tables 1–3 match the fixtures. The code contains 138 assertions and 60 fixtures, as claimed.
- **Limits section.** The four listed open problems are stated honestly.

## 5. Confidence

| # | Claim as stated | Probability | Reason |
|---|---|---|---|
| 1 | Theorem 1 | 0.99 | Reworked line by line |
| 2 | Proposition 2 | 0.99 | Reworked |
| 3 | exp(−J) not positive-semidefinite | 0.995 | Two independent arguments |
| 4 | K_J positive-semidefinite | 0.995 | Standard integral proof |
| 5 | Persistence requires zero price | 0.01 | Explicit counterexample |
| 6 | Two-mirror identity and limit | 0.99 | Reworked |
| 7 | Conversion constant physically fixed to 1 by the derivation | 0.02 | Changes with the parametrization |
| 8a | SU(2) rotation and sign facts | 0.99 | Classical and checked |
| 8b | Zero price selects SU(2) and the 720° return | 0.02 | diag(1, e^{iθ}) is a counterexample |
| 9a | Theorem 11 as mathematics | 0.99 | Proof complete |
| 9b | Born rule forced on a normalized pair by magnitude-only additivity | 0.02 | Explicit countermodel |
| 10 | Proposition 12 | 0.99 | Direct calculation |
| 11 | Theorem 13 | 0.99 | Reworked and standard |
| 12 | Real scalars collapse the quantum structure | 0.03 | Most of the paper's results survive with real entries |

**Work as a whole: 0.05.** This is my probability that the abstract-level thesis is established by this text: that P1–P3 force unitary turning, spin-1/2, the Born rule and Tsirelson correlations without further substantive assumptions. It does not measure the correctness of the numbered theorems, which is high.

## 6. What would change my mind

**Upward:**
- A derivation of norm preservation from P1–P2 plus an independent principle that excludes bounded non-unitary groups such as S R(t) S⁻¹.
- A derivation of the two mirrors and of d = e^{−E/2} from stated premises, with E defined independently of the angle it produces.
- A reason internal to the pricing rule for unit determinant.
- An operational argument for additivity on unnormalized vectors that excludes g(u) = 3u² − 2u³.
- A priced two-pair exchange that generates entanglement.
- Any prediction that differs from standard quantum mechanics or fixes a quantity it leaves free.

**Downward:**
- An error in a theorem I marked sound.
- Failure of the package to run or to reproduce the fixtures.
- Evidence that the cited foundation paper does not support P1–P3 or the Lorentz statement in the abstract.

## 7. Not checked

- **Execution.** I ran no code. Agreement with the fixtures was judged by reading and by hand arithmetic. I would need the full package and a clean environment.
- **Missing files.** `model/figures.py`, the three data-figure PDFs, `results.json`, `SHA256SUMS` and the compiled PDF text were not in the room. I could not check the figures or the layout.
- **Eigenvalues.** I confirmed the sign and a bound for the exponential kernel, not the printed digits of either minimum eigenvalue.
- **Exact Q_J fraction.** Matched numerically, not reduced exactly.
- **The cited foundation preprint.** Not supplied, so the Lorentz claim and the origin of P1–P3 are unverified here.
- **References.** Bibliographic details and DOIs of the classical papers look right from memory. I could not look them up, and I could not verify the author's own three entries.
- **Novelty.** I had no literature search. My statements that results are standard rest on general knowledge.
- **Isolation.** The session that delivered this room also loaded operator instructions describing the author's wider program and views. I did not use them as evidence, but this was not a strictly blind setting. An advisory tool was also available and I did not call it.
