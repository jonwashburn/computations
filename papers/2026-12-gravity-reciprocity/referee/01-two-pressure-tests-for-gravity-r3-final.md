<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:33:15.153049+00:00, input_sha256=7f26a2190d1ed19ed8f032080bdded17db8e965ab66eb83e129b3573c3c91675 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: N/A (pure theory)`

I found no P0 defect. Both theorems hold as stated, and every displayed coefficient I reworked is correct.

What is established is conditional. Suppose a reciprocal bilinear response reads light as `a(k)(P·K)²` and one massless propagator governs both waves and static fields. Suppose also that matter couples through `½h:T`. Then `C = (100/81)P + (25/16)D`, and nonnegative energy in the two driven modes forces `C ≥ 0`, with `C > 0` if either mode responds.

What is not established is any of the premises: the light identification, the common pole, the metric coupling and the passivity. The manuscript says so in tagged blocks and in the theorem hypotheses, and the abstract is conditional in the same way.

The most important problem is the parenthetical in Section 3. It calls the difference between `F(PP,KK)` and pointwise null focusing a "gauge piece" and speaks of "harmonic gauge λ=0". In fact λ is the physical scalar strength that the second test is designed to measure. My acceptance assumes the P1 items below are corrected; none of them changes a theorem.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Two exchange orders give equal final weights, distinguishable next weights and a phase comparison `2|z|²`; summed over a stream this is `4|β|²K·P` | PROVED (algebra), given the chosen alternating input | §3 | Correct. The alternating bilinear input is a declared model choice. |
| 2 | Crossing rate is `nK·P` per transverse area and affine interval | PROVED | §3 | Correct. |
| 3 | The local detector rate is the reduced long-range response, `F(PP,KK)=a(k)(P·K)²` | ASSUMED / IDENTIFIED | §3, eq. (2) | Admitted explicitly. Nothing in the text derives it. Ray-integrated light focusing by sources of varied `P` would test it. The accompanying gauge remark is misleading (Problem 1). |
| 4 | One reciprocal, frequency-independent massless response serves waves and static fields | ASSUMED | §2, eq. (1) | Admitted explicitly. It carries the wave-to-static inference, and §10 shows that dropping it breaks the conclusion. |
| 5 | Theorem 1: `F = A T:U + B trT trU`; light leaves `B` free | PROVED | §4 | Complete proof. Hypotheses: `F` real, symmetric, bilinear on all symmetric tensors, and eq. (2) for null and massive streams with a gain independent of `P`. |
| 6 | Conserved plane-wave stress gives `F(S,S)=2A(u²+v²)+2(A+2B)w²`; the Table 1 contrasts isolate the two terms | PROVED | §5 | Correct, including all table entries. |
| 7 | Free Maxwell and scalar fields plus two null streams realise `S₊` and `S₀` with constant `T⁰⁰`, `T³³` and zero `T⁰ⁱ` | PROVED for mutually independent null streams | §6 | Correct algebra. Not correct for literal coherent light beams (Problem 2). |
| 8 | Theorem 2: the sum rule, and `P,D≥0 ⇒ C>0`, `|L|≤C`, with `L=C` iff `D=0` | PROVED, conditional | §7 | The sum rule is an identity. The sign follows from the assumed nonnegative mode energy, which the calculation shows equals `(π²/2)R`. |
| 9 | A reversible spin–mode model fixes the relative sign of read and drive and allows any `R>0` | PROVED within the model | §8 | Correct. Positivity enters through `Z_i>0`, which is tagged as assumed. |
| 10 | Bodies fall inward; `G_N=A/(8π)` when `D=0` | PROVED from the metric reading, which is ASSUMED / IDENTIFIED | §9 | Correct. |
| 11 | `γ=L/C ∈ [-1,1]`, `D/P=(64/81)(1-γ)/(1+γ)`; Cassini is consistent with `D=0` | PROVED (formula); IDENTIFIED (solar-system reading) | §9.1 | Correct. The text rightly denies that this supports the §3 detector. |
| 12 | Three modifications show which premises are needed | PROVED | §10 | All three check. |

**Prose against proof.** The abstract says "any nonzero response gives attraction." Theorem 2 proves this under its listed hypotheses, and the abstract states most of them. It omits the metric coupling assumption (Problem 4). I found no claim in the title or abstract that contradicts the mathematics.

## 3. Problems

**P0:** none found.

**Problem 1 (P1). `main.tex` §3, "[Assumed] Field identification": misleading gauge language about a physical quantity.**
The text says `-½□h(K,K)` equals `Ric(K,K)` "in harmonic gauge λ=B+A/2=0" and calls `(K·∂)²χ` "the gauge piece."

- I rederived the relation. With `V_b=∂^c h_{cb}-½∂_b h`, eq. (1) and a conserved source give `□V_b=2λ∂_b trT`. The coordinates of eq. (1) are therefore harmonic only if `λ=0`, and `Ric(K,K)=A T(K,K)+(K·∂)²χ` with `□χ=2λ trT`.
- The formula and the ray-integration remark are correct.
- However, linearized `Ric` about flat space is coordinate-invariant, and so is `A T(K,K)`. Their difference is observable: it is the scalar field's contribution to local focusing. It is "gauge" only in the sense that `-½□h` itself depends on coordinates.
- §4 then treats λ as a physical coefficient, and §9 uses pointwise focusing to force `f=g`, which is λ=0. A reader told in §3 that λ=0 is a gauge condition will misread both.
- The heading "What light cannot determine" is true of eq. (2) and of ray-integrated focusing. It is not true of pointwise focusing.
- `A`, `B`, `λ` and `χ` are also used here before they are defined; `χ` is never defined.

*Fix:* call it a total-derivative term produced by the scalar part. Say that the eq. (1) coordinates are harmonic exactly when the scalar strength vanishes. State that for general `B`, eq. (2) represents ray-integrated focusing. Define `χ`, and move the remark after Theorem 1.

**Problem 2 (P1). `main.tex` abstract and §6: "light beams" do not have additive stress unless they are independent.**
The body says "independent null streams," while the abstract says "compensating light beams" and §6 claims "exact solutions for free matter."

- Maxwell stress is quadratic. If the beams are ordinary waves of the same electromagnetic field, cross terms appear.
- Example: a `+z` beam with `E_x=B_y=e₊` added to `B_x=U, E_y=V` contributes `T¹²=-e₊(U+V)`. The other linear polarization contributes a cross term to `T⁰⁰`.
- Two coherent counter-propagating beams also interfere in the transverse block, which affects the scalar test too.
- The construction is exact for collisionless massless particles (null dust) or for separate decoupled species. It holds only after averaging for incoherent light.

*Fix:* add one sentence specifying which of these is meant, and adjust the abstract.

**Problem 3 (P1). `verify_part1.py`: the sign-carrying physical steps are not tested.**

- The code verifies the ODE solution, the integral `π²`, and the sum rule. It enters the coupling `+½h:T` by hand in `work_coeff_pi2_R = -half * int_coeff_pi2`.
- For Paper 1 it does not test the variation `2Eδp₀=h_{ab}P^aP^b`, the reduction of eq. (1) to `∇²Φ=Cρ` and `∇²Ψ=Lρ`, or the relation in Problem 1.
- For Theorem 1 it tests only that the dyads span, not the reciprocity steps.
- I checked all of these by hand and they hold, so this is a coverage gap and not an error.

*Fix:* add an exact test of the mass-shell variation and the static reduction. Add a linear-algebra test that symmetric bilinear forms obeying eq. (2) with constant gain form the expected family.

**Problem 4 (P2). Abstract: incomplete list of premises.** It does not mention that source and falling body couple minimally to `h` as a metric perturbation, or that the calculation is leading order in weak coupling. *Fix:* add a short clause.

**Problem 5 (P2). §3, eq. (2): the strength of the gain assumption is easy to miss.** The gain depends on `k` but not on `P`, and is the same for massive and null streams. This does real work. For example, `F=A T:U+c(T⁰⁰trU+U⁰⁰trT)` is reciprocal and gives the correct light–light response, yet it fails eq. (2) for massive streams. *Fix:* say in the tagged block that independence from the source is part of the premise.

**Problem 6 (P2). §§2, 6, 7: initial condition.** Section 2 specifies retarded boundary conditions, and the §6 fields exist for all time. Section 7 starts the mode from rest at `t=0`. An eternal resonant drive would not leave the mode at rest then. Theorem 2 does state "from rest," so nothing is wrong. *Fix:* say that zero strain at `t=0` is a separate preparation.

**Problem 7 (P2). `check_paper.py`, `test_lock.py`: lockstep checks are weaker than described.**

- Paper 1 formulas are compared as hard-coded strings, not generated from computed values.
- Checks such as finding "2" or "40" somewhere in the file are nearly vacuous.
- The `test_lock.py` docstring says "math assertions reject defects," but no test mutates a mathematical assertion in `verify_part1.py`.
- The CSV row for the static-scalar counterexample reports "zero light/wave change" as `[Calculated]`, while the code checks only `C-2C=-C`.

*Fix:* generate the strings from computed values and narrow the descriptions.

**Problem 8 (P2). §5, eq. (4): attribution.** The split into two shear terms and one area term is the standard massless tensor-plus-scalar residue for conserved sources. Section 4 credits the structures generally, but eq. (4) is introduced only as "the result is." *Fix:* repeat the attribution there and add a standard field-theory reference for one-graviton exchange.

**Problem 9 (P2). Notation and terminology.**

- `P` is a momentum and a response. `L` is a turn, a photon and a spatial coefficient. `λ` is a scalar strength and an eigenvalue. `f,g` are wave amplitudes and potential gradients. `U,V` are also reused.
- "Comparison price," "silent area channel" and the bracketed tags are not defined in the manuscript.

*Fix:* rename the worst collisions, above all `P` and `L`, and define the tags once.

**Problem 10 (P2). §10, last sentence.** "The extra mechanism needed to obtain it" is stronger than what is shown. The paper identifies missing premises, not a mechanism. *Fix:* write "the extra premises needed."

## 4. What is solid

I reworked the following from scratch by hand.

**Theorem 1: every step holds.**
- Reciprocity on two null dyads gives `(a(k)-a(l))(K·L)²=0`. A third ray handles parallel pairs.
- For `Q_P(1,n)=c+2b·n+nᵀDn=0` on the sphere, opposite directions give `b=0`, axes give `D_ii=-c`, and diagonal directions give `D_ij=0`. Hence `Q_P(V)=c(P)V²`.
- The rest dyad is a legitimate stream, since `K(1,0)+K(0,1)=e₀`. Reciprocity then gives `c(P)=c(e₀)P²`.
- Null dyads plus the rest dyad span the ten-dimensional space, so bilinearity finishes the proof.
- No continuity assumption is needed, because the space is finite-dimensional.
- Scope: any `F` meeting the stated hypotheses.

**Screen formula and sum rule: every sign and factor holds.**
- With `S⁰ᵇ=S³ᵇ`, all entries carrying index 0 or 3 cancel in `S:S`, and `trS=-2w`. This gives eq. (4).
- `P=2A(9/20)²=81A/200` and `D=2(A+2B)(2/5)²=8(A+2B)/25`.
- Then `(100/81)P=A/2` and `(25/16)D=A/2+B`. Their sum is `A+B=C` and their difference is `-B=L`.
- The cross response `F(S₊,S₀)` vanishes, so the two tests are independent.

**Work calculation in Theorem 2: every sign and factor holds.**
- Contracting eq. (1) gives `y''+y=-2R sin t`. The solution `y=R(t cos t-sin t)` satisfies it with zero initial data, and `y'=-Rt sin t`.
- From `δg^{ab}=-h^{ab}` at fixed `p_i`, `2Eδp₀=h_{ab}P^aP^b`, so the energy shift is `+½h:T`.
- `∫₀^{2π}t sin²t dt=π²`, so `ΔE_m=-(π²/2)R` and the mode gains `+(π²/2)R`.
- A coordinate shift drops out because the transverse stress depends only on `t,z`.
- The torus constraint `2G⁽¹⁾₀₀=∇²h_ii-∂_i∂_jh_ij` also has the correct sign.

**Table 1.** Counts, energies, fluxes and half-differences are all correct.

**Section 6 fields.**
- Both fields solve their equations, and the stresses and the momentum sign are correct.
- `½+f+g+f²+g²+n₊+n₋=5/2`, and the total momentum density is zero.
- `n±≥¼` for `|b|≤1`.
- The remaining product is `2fg=(b²/4)(cos2z-cos2t)`, which confirms the stated static `k=2` and uniform `k=0` pieces.
- Scope: independent null streams, flat space, leading order.

**Section 3 algebra.** The turn products, the weights `1/2` and `1`, `|det[k,u]|²=2K·K(u)`, and the crossing Jacobian are correct.

**Section 8.**
- The Bloch equations, the energy rate, the free solution and the shear cost are correct.
- `d_i=-s_i/(2Z_i)` and `R=Σs_i²/(4Z_i)` follow. The resulting mode energy after one cycle matches `(π²/2)R` from §7.
- Scope: the model only.

**Section 9.**
- `∇²Φ=Cρ`, `∇²Ψ=Lρ`, the inward acceleration and the linearized Ricci components are correct.
- `(f-g)'=(f-g)/r` gives `f-g` proportional to `r`, which decay removes.
- `G_N=A/(8π)`, `γ=L/C` and the factor `64/81` are correct.

**Section 10.**
- The instantaneous term gives a response proportional to `sin t`, so its net work is proportional to `∫sin t cos t dt=0`, while the rest coefficient becomes `-C`.
- The radiating scalar gives `D=16λ/25`.
- `Z=1/(4R)` realises any positive `R`.

**Consistency.** The supplied PDF text matches the LaTeX source in the equations, numbering and table entries I compared. Internal cross-references are correct.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| Section 3 detector algebra and crossing rate | 0.99 | Reworked directly. |
| Theorem 1 | 0.99 | Complete finite-dimensional proof, reworked. |
| Eq. (4) and Table 1 | 0.99 | Reworked directly. |
| Section 6 source construction, with independent null streams | 0.98 | All components reworked. |
| Section 6 source construction, with literal coherent light beams | 0.03 | Interference terms spoil it. |
| Theorem 2 as a conditional theorem | 0.98 | Signs and factors reworked; the hypotheses are explicit. |
| Section 8 model results | 0.98 | Reworked; positivity is an input. |
| Section 9 force, `γ` and `G_N`, given the premises | 0.98 | Reworked and consistent with the standard Einstein limit. |
| Section 10 modifications | 0.97 | Each reworked. |
| The light identification of eq. (2) follows from the detector calculation | 0.02 | It is assumed, and the paper does not claim otherwise. |

**Work as a whole: 0.96.** This is the probability that the central conditional mathematical claims are correct as stated, reading "beams" as independent null streams. It is not a probability that the exchange detector describes nature or that the premises hold.

## 6. What would change my mind

**Toward a lower verdict:**
- A symmetric bilinear `F` that satisfies eq. (2) on all streams but is not of the form (3).
- A sign error in `+½h:T` for the field sources, or an omitted leading-order exchange between the `cos z` mode and the uniform background.
- A demonstration that the two driven modes cannot be balanced independently for some allowed `A,B`.
- Any later presentation of the result as a derivation of attraction from the exchange detector alone.

**Toward a stronger verdict:**
- Correction of Problems 1 and 2, and tests covering the sign-carrying steps.
- A derivation of eq. (2) or of the common pole from the exchange model, in place of assuming them.
- An independent principle that excludes the scalar mode or fixes the coupling strength.

## 7. Not checked

- **Code execution.** I read `verify_part1.py`, `check_paper.py`, `reproduce.py` and `test_lock.py` but ran nothing. I would need an execution environment.
- **Missing files.** `verify_part2.py`, the generated CSV files, `SHA256SUMS`, the `referee/` directory and the other five manuscripts were not supplied. The full pipeline, the 21-table count and the README statements about papers 2–6 are unverified. I did not audit the paper 2 and 3 portions of `verify_part1.py`.
- **File hashes** in the manifest were not recomputed.
- **Cited works.** I could not consult any reference. In particular, I could not confirm that `opt` contains the spherical light equilibrium attributed to it, that `ep` contains the comparison function, or that `np` and `will` support the exchange decomposition as cited. The Cassini value and bibliographic data match my general knowledge but were not checked against the sources.
- **Links and DOIs** were not resolved.
- **Rendered layout and figures.** I saw extracted text only and would need the PDF.
- **Beyond leading order.** I did not check a self-consistent gravitating version of the source, or the uniform `k=0` response. The manuscript does not claim either.
