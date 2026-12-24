<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:10:29.254866+00:00, input_sha256=0da519e84578ba0ae14d2e36215f4d5037e804f3b4290410469efc14aa884558 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`

`Engineering Utility Verdict: N/A (pure theory)`

I reworked every displayed derivation in the manuscript and found no sign, factor or logical error, so there is no P0 item. Three things are established as mathematics:
- the work formula and the n+1 sign test;
- the n+3 rigidity theorem, with minimality of both counts;
- the two-interpolant bracket.

The link to gravity is conditional. It assumes a linearized Einstein equation with one open constant b, assumes a complete work account, and assumes that the measured response is a single line plus a polynomial in s² of known maximum degree. The most important problem is that the n+1-rate sign test cannot check this last assumption: any receiver whatever fits the form on n+1 rates, so identifying the fitted c with 1/b is a pure model input. The abstract also overstates two results, "sharp … error bounds" and "an exchange that stores this work". The known link between positive graviton energy and attraction is not attributed.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | For the drive e^t−e^{2t}, the work leaving matter is 1/(20b). | PROVED | §1, Eqs. (forced), (toy) | Correct. The direct integral and the residual oscillator energy agree. |
| 2 | One constant b governs both the transverse shear and the static field, with G_N = 1/(16πb). | PROVED, given an assumed field equation | §2 | The algebra and signs are right. The field equation is tagged **[Assumed]**. That assumption carries the physics, because it ties the two sectors together. |
| 3 | On cycles with A[s^k]=0 for k<n, polynomials of degree <n in s² cost nothing, and 2W = c\|Z_A\|². | PROVED | §4.1–§5 | Correct for real c, P and distinct positive rates. |
| 4 | An explicit cycle on n+1 rates has W = c/(2∏(1+s_j²)), so W≥0 gives c≥0. | PROVED | §5.1, Thm 1(1) | Correct. |
| 5 | c = 1/b, so the test "fixes the sign of gravity". | IDENTIFIED | Thm 1(1), §3, abstract | Rests on the model form and on the work account (both assumed). It cannot be tested with n+1 rates (Problem 1). |
| 6 | Passivity plus agreement on n+3 rates forces m=m_* at every positive real rate. | PROVED | §6, Thm 1(2) | Correct. It needs passivity on cycles that include the new rate, which the text says. |
| 7 | The counts n+1, and n+3 for c>0, are minimal. | PROVED | §8, Thm 1(3) | Correct. |
| 8 | (1+x)²m lies between two interpolants, giving an explicit error bar. | PROVED | §7, Thm 2, Eq. (errorbar) | Correct as a bound. |
| 9 | The error bounds are "sharp". | PROVED only for growth orders at 0 and ∞ | Abstract; §7.2 | The bracket is not pointwise optimal (Problem 2). |
| 10 | A store that is bounded below, with additive writes along a complete orbit, has W≥0. | PROVED | Prop. 3 | Correct. It is close to a classical result (Problem 5). |
| 11 | The controller bound z ≤ k/4+δ is sharp, and reversing the support removes the mixed term. | PROVED (two-amplitude quadratic model) | §9.3–9.4 | Correct. The physical use is argued and assumed. |
| 12 | An exchange "stores this work" for any positive coupling. | PROVED as an identity; IDENTIFIED as energy storage | §10 | The identity is right. The energy identification is not supported and is conceded as [Open] (Problem 3). |

## 3. Problems

**Problem 1 (P1). The n+1-rate hypothesis is always satisfiable.** `main.tex`, Theorem 1(1), abstract.
- The functions 1, x, …, x^{n−1}, 1/(1+x) are unisolvent on n+1 distinct positive nodes. If p(x)+c/(1+x) vanishes at all of them, then (1+x)p+c has degree at most n with n+1 zeros. It is therefore identically zero, which gives c=0 and p=0.
- So any response at all agrees with some m_* on n+1 rates. The condition "m=m_*" on S carries no testable content at this count.
- Passivity then shows only that a fitted coefficient is nonnegative. Calling it 1/b requires the prior assumption that everything non-gravitational in the reading is a polynomial in s² of degree <n. Relaxation, absorption (odd powers of s) or other resonances violate that assumption.
- The abstract says "One cycle on n+1 exponential rates fixes the sign of gravity if its energy comes from matter." The theorem supports a narrower statement: "if the reading is known to be c/(1+s²) plus an allowed polynomial, with c=1/b".
- *Fix:* state this limitation beside Theorem 1. Put the model assumption in the abstract. Note that at least n+2 rates are needed before the data can test the form.

**Problem 2 (P1). "Sharp … error bounds" is broader than what is proved.** Abstract, §7.
- The abstract says "We derive sharp identification and error bounds." Section 7.2 proves only that the orders x^{−1} and x^n cannot be improved.
- The bracket (ends) is not the tightest consequence of the data and passivity. Take n=1, m=1/(x+4), and nodes x=1,2,3,5.
  - The §6 argument, with 1+z² replaced by 4+z², determines m exactly at every positive rate.
  - At x=4, however, Theorem 2 gives only Q ∈ [3.125 − 1/280, 3.125 + 1/280].
- No optimality is shown for the constant in (errorbar) either.
- *Fix:* write "sharp rate counts, and error bounds with optimal growth at both ends".

**Problem 3 (P1). The "exchange" does not store energy in any demonstrated sense.** Abstract, §10, §11.
- The abstract says "We construct an exchange that stores this work for any positive coupling." Section 11 lists as [Open] "how the comparison price converts to energy per spatial mode". Section 10 says the shear "is a comparison of histories".
- What is shown is that F(z)=|z|²/2 has second difference h²|L|²|Z_A|². This holds for any squared norm.
- The update uses Z_A, the final state of a separately postulated oscillator, as its input. No causal receiver is built from exchanges.
- The "canonical recognition price" J is imported from a self-cited preprint with neither a definition of "canonical" nor an [Assumed] tag.
- *Fix:* say "we exhibit a quadratic comparison function that reproduces the cycle work". Tag the use of J and the update rule as assumed.

**Problem 4 (P1). The central physical link is not attributed.** §1, §2, bibliography.
- "Why does the sign of a wave coupling determine whether things fall together?" is presented as something the paper derives. To my knowledge, it is a standard result that a positive-energy (non-ghost) massless spin-2 field gives attraction between positive masses. The linearized Einstein equation and its Newtonian limit are also textbook material.
- No gravitational reference appears in the bibliography.
- *Fix:* cite the standard field-theory result and a weak-field text. State that the new element is the finite-rate, polynomial-blind work test.

**Problem 5 (P1). Classical relatives of two proofs are not cited.** Prop. 3, Thm 2.
- Proposition 3 is essentially the classical theorem that a continuous function with a one-sided bound on its symmetric second derivative is concave or convex after subtracting a quadratic.
- Theorem 2 is a sign condition on divided differences, of the kind familiar from Pick–Löwner and Markov–Stieltjes theory.
- The disclaimer "We do not claim priority for the general interpolation principle" covers Theorem 1's method. It does not clearly cover these two.
- *Fix:* add references and say what is new.

**Problem 6 (P1). There is no error bar on the headline quantity c.** §5.1, §7, §11.
- Section 4 warns that noisy data cannot be treated as exact, and §7 bounds new readings. The sign test itself has no tolerance, although the abstract says "The measurement can distinguish attraction from repulsion."
- The bound follows in one line from the paper's own formulas:
  - c = ∏_j(1+x_j) · Σ_j m(s_j)/∏_{k≠j}(x_k−x_j);
  - so |δc| ≤ ∏_j(1+x_j) · Σ_j ε_j/∏_{k≠j}|x_k−x_j|.
- *Fix:* include this formula and say when the sign is resolved.

**Problem 7 (P2). Causality and response domain are implicit.** §3, first [Assumed].
- Using −m(s)e^{st} for t<0 when the drive is cut at t=0 requires a causal receiver. It also requires that the receiver have no growth faster than the slowest sampled rate.
- The phrase "prior to switch-off" builds this in without naming it. *Fix:* add "causal" and the growth condition.

**Problem 8 (P2). There is a tension between §2 and §3.**
- Section 2 requires "no additional force in the experiment", while §3 admits a local material response in the shear channel.
- *Fix:* say explicitly that the polynomial terms belong to the receiver and are assumed absent from the static test.

**Problem 9 (P2). The §9.4 hypothesis is stronger than needed.**
- If both visible readings share the same c, then (price) already gives V(1,1)=V(1,−1). The mixed cost d is then zero on that cycle and the averaging does no work.
- The averaging does useful work under a weaker hypothesis: strengths c₊ and c₋ may differ, and the conclusion is c₊+c₋ ≥ 0.

**Problem 10 (P2). Continuity is omitted in §10.1.** The argument that a store bounded above and below must have zero coefficient applies Prop. 3 to F and −F. It should repeat the continuity hypothesis.

**Problem 11 (P2). Notation is overloaded.**
- A is both a drive and a residue in (wrong), and C is both a residue and a drive.
- Q is both the stress tensor and the weighted reading.
- H is both the support cost and a generic function.
- R is Ricci, a transfer function and a step size.
- h is both the metric and a step size.
- t is time, a rate and a scale factor.

**Problem 12 (P2). References and layout.**
- Reference [pick] lacks a venue and year.
- The closing link advertises "independent referee reports". This is process material, and the paper gives no basis for the word "independent".
- Hard `\newpage` commands fall inside §1, §2 and the proof of Theorem 2.
- Several macros (`\Ric`, `\tr`, `\ax`, `\M`) are unused.
- "Regularity rules out a point source at the origin" should say that regularity sets the integration constant to zero.

## 4. What is solid

**Rework A: the first example and the metric signs.**
- The coefficients 1/2 and 1/5 solve (forced).
- The integral is (1/b)(1/4 − 2/15 − 1/6 + 1/10) = 1/(20b). Independently, q(0)=3/10 and q̇(0)=1/10 give ½(q²+q̇²)=1/20.
- In signature (+−−−) with the stated Ricci convention, the shear part of G^{(1)} is −½(∂_t²−∂_z²)h. Contracting with Q/2 gives b(ÿ+y)=−f.
- The static components G_00=2∇²Ψ and G_rr=2(Φ′−Ψ′)/r give a_r=−M/(16πbr²).
- The matter power ½T^{μν}∂_t h_{μν} has the right sign.
- All signs and factors hold.

**Rework B: the work formula and Theorem 1.**
- The K_r identity reduces on both sides to −(s²−st+t²+r) times the common factor.
- The recurrence for W_{s²m} is exact. Removing P uses only A[s^k]=0 for k≤n−1.
- With R_A=1/D, R_A(i)=−iZ_A and |Z_A|²=1/∏(1+s_j²). Rates 1 and 2 return 1/20.
- For n+3 rates, R_A=(1+z²)/D decays as z^{−n−1} and vanishes at i. Passivity of A+tB then forces the symmetrized cross term to zero.
- The surviving term is b_s s R_A(s)(m−m_*)(s), and each prefactor is nonzero. The proof is complete and needs no analyticity of m.
- The cross term for m_* vanishes by polarizing (price) for any real c, so the appeal to c≥0 there is unnecessary but harmless.

**Rework C: Theorem 2.**
- D′(−s_j)D(s_j)=2s_j∏_{k≠j}(x_k−x_j), which gives (divdiff) with the factor ½.
- The divided-difference identity holds with the stated sign.
- The choices (1,0) and (0,1) give opposite signs, hence the bracket.
- For m_*, the degrees are at most n+1 and n+2, so both interpolation errors vanish. This holds for either sign of c.
- Equation (errorbar) follows.

**Other items checked.**
- *Minimality examples.* P₀/Z(−1) equals −1/(1+x) at n nodes and costs nothing. For n=1 and nodes x=1,2,3, I get A=3.25, B=32/3, C=56/3 and P₁=−1, and agreement holds at the nodes x=1 and x=2, where I evaluated it. The general residue signs are right.
- *The c=0 remark.* n+1 rates suffice.
- *Growth examples.* The costs ½A[1/s]² and ½A[s^n]² are correct.
- *Proposition 3.* The proof is complete under continuity on all of ℝ and boundedness below.
- *Bounded counterexample.* The middle segment has slope 1, the map is increasing, and the centered change is −2h².
- *Controller algebra.* The J_tot(2,1) identity and the sharp example hold. The 60z example gives ∓z, since ∫ḟ₁f₂=−1/60.
- *§10 and §11.* The singular-value sum, the second difference, the equivalence of drives through Z_A, and G_N=W∏(1+s_j²)/(8π) are all correct.

The manuscript is candid on several limits. It gives no value for Newton's constant. Passivity is assumed exact. Untested rates need additional drives. The background and apparatus energy accounts are open.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Work 1/(20b) | 0.99 | Two independent calculations agree. |
| 2. Shared b and G_N, given the field equation | 0.98 | Signs and factors rederived. |
| 3–4. Work formula and sign cycle | 0.99 | Full rework and a numerical check. |
| 5. One cycle "fixes the sign of gravity", as phrased in the abstract | 0.55 | True under the full assumption set. The phrasing omits the untestable model input. |
| 6. n+3 rigidity | 0.98 | Proof complete. Theorem 2 implies it independently. |
| 7. Minimal counts | 0.98 | Explicit examples verified. |
| 8. Bracket and error bar | 0.98 | Full rework. |
| 9. "Sharp" error bounds, read as pointwise optimal | 0.05 | Explicit counterexample for the bracket. Growth-order sharpness alone: 0.97. |
| 10. Proposition 3 | 0.98 | Proof checked line by line. |
| 11. Controller results | 0.98 | Direct algebra. |
| 12. Exchange "stores this work" as physical energy | 0.15 | The identity is certain. The energy identification is left open by the text. |

**Work as a whole: 0.90.** This is my probability that every numbered theorem, proposition and displayed formula is correct under its stated hypotheses and that the gravitational conclusion follows from the tagged assumptions. It does not measure whether those assumptions hold in nature, and it does not endorse the abstract's wording.

## 6. What would change my mind

**Upward**
- An abstract that states the model assumption and narrows "sharp" and "stores this work".
- A tolerance on c, with an explicit criterion for resolving its sign.
- A derivation, from a specified matter model, that the receiver's non-gravitational response is an even polynomial of known degree over the sampled rates.
- A causal receiver built from the exchange rules, with energy units fixed, whose output is Z_A and not one that takes Z_A as input.
- Citations separating the new results from the known spin-2 and interpolation results.

**Downward**
- A function m that is passive on all order-n cycles, agrees with some m_* on n+3 rates, and differs elsewhere. This would break Theorem 1(2). I believe the proof excludes it.
- A demonstration that the consistent background or the support apparatus necessarily contributes quadratic work of the same order as W_m(A). The sign test would then not apply to a real source.
- An earlier publication of the finite-rate test modulo polynomials. This would remove the novelty but not the correctness.

## 7. Not checked

- **Companion calculations.** The linked repository was not supplied. I cannot say whether its code matches the text, or what the "independent referee reports" are. I would need the files.
- **Reference [ep].** I could not verify the exchange framework, the "canonical" status of J, or the DOI. I would need the preprint.
- **References [will1], [will2], [pick].** I did not check the links, page ranges or exact statements. The attribution remarks in Problems 4 and 5 come from general knowledge, not from the room.
- **Priority.** I could not search the literature for earlier versions of Theorems 1 and 2.
- **Physical realizability.** The text supplies no matter model with which to test the signed stress drive, its background, or the claim that preparation and restoration add no quadratic work.
- **Typesetting.** I did not compile the source or view the rendered pages, and the institute style file was not supplied.
