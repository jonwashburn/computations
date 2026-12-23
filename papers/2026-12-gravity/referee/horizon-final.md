# Referee report: *Counting Horizon States and Measuring Gravity*

## 1. Verdict

Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: N/A (pure theory)

I found no P0 defect and no P1 concern, and no blocking objection remains. The manuscript proves one theorem and two propositions. All are short and elementary, and the physical premises they rest on are stated. The work's value lies in separating what those premises imply from what they leave undetermined.

Acceptance covers these conditional results. It is not evidence that horizons consist of binary slots or that area responds to the proposed cost, and the manuscript does not claim that it is. The engineering line is N/A because the work proposes no device, protocol or algorithm, and its code only evaluates worked examples.

This review was carried out by Claude, an AI model, from the supplied source text alone. No code was run, no document was typeset and no digest was recomputed.

## 2. Submission, scope and inputs

**Title.** *Counting Horizon States and Measuring Gravity*, by Jonathan Washburn, preprint dated 23 December 2026.

**Abstract.** It asks whether the number of binary alternatives on a horizon determines how strongly matter gravitates. The body supports all four of its claims:

- Two ways of assigning area to the same cut agree exactly only for balanced splits.
- Even then, only the ratio of area per bit to Newton's constant G is fixed.
- With finite errors, the fraction of biased splits obeys a sharp bound.
- Heat and enthalpy data can miss a constant contribution to stress.

**First section.** It compares two descriptions of a patch with the same alternatives and probabilities, where the second doubles both the slot area and G. It also sets units and cites S = A/(4G) for stationary black holes in Einstein gravity as the reference normalization.

**Figures and tables.** Figure 1 draws the two patches. Table 1 lists three binary splits. Figure 2 plots the least excess cost against the number of biased slots. Table 2 gives two stress assignments with the same heat and enthalpy. I read the figures as TikZ source, not as rendered images.

**Missing input.** The following were not supplied:

- `SHA256SUMS`, without which `reproduce.py` stops at its first step.
- The generated CSV files and `RESULTS.sha256`.
- The other three manuscripts, which `check_paper.py` reads together with this one. They are separate submissions and are not reviewed here.
- The `referee/` folder named in the README, a typeset copy, and the optional style file `recognitionphysics-paper.sty`, for which the source has a fallback.
- The cited works, including the author's *Exchange Physics* preprint.

None of this affects the proofs. The cost function is defined in full, and the area normalization enters as a premise. The gaps limit only what can be said about reproduction (Section 5).

## 3. What is established, and under which hypotheses

**Notation.** A binary split has probabilities t and 1 − t, amplitude ratio x = √(t/(1 − t)) and J(x) = (x + 1/x)/2 − 1. A cut has m slots of equal area a, so A = ma. Its capacity is B = m ln 2. Its excess cost is D = Σ ln(1 + pᵢ), where pᵢ ≥ 0 and pᵢ = J(xᵢ) in the binary model.

**Binary cost, equations (1) and (2).** Substitution gives 1 + J = 1/(2√(t(1 − t))). Hence w(t) = −½ ln t − ½ ln(1 − t) = ln 2 + ln(1 + J) for all 0 < t < 1. The excess over ln 2 is the relative entropy of the fair law with respect to the actual one, in the order stated. It vanishes only at t = 1/2.

**Theorem 1.** *Hypotheses:* one cut, one value of G > 0, pᵢ ≥ 0, the area response A = 4G(B + D), and the capacity condition A/(4G) ≤ B. Inserting the response into the capacity condition gives D ≤ 0. Every term of D is nonnegative, so every pᵢ is zero and a = 4G ln 2. The converse is immediate. The proof is correct.

**Free scale, Section 3.** Both requirements are unchanged when a and G are multiplied by the same factor. With a mass μ held fixed, a = d/μ² and G = d/(4μ² ln 2) satisfy a = 4G ln 2 for every d > 0. The dimensionless number Gμ² = d/(4 ln 2) still varies, so the ambiguity is more than a change of units, as claimed. This shows that these two requirements do not fix G. It does not show that no additional law could.

**Proposition 2.** *Hypotheses:* the one-sided inequalities (4), with deterministic tolerances ε_w, ε_c ≥ 0 and a common G.

- Adding the inequalities gives 4GD ≤ ε_w + ε_c.
- Since 1 + J(e^(−z)) = cosh z, each slot with |z| ≥ δ adds at least ln cosh δ to D. This gives (5).
- Sharpness holds, in a slightly stronger form than stated. For any tolerances, every integer N up to min{m, (ε_w + ε_c)/(4G ln cosh δ)} is attained. Take |z| = δ on N slots, z = 0 on the rest, and A = 4GB + min(ε_c, 4GD).
- The remark that a small biased fraction does not by itself make D small is also correct.

**Thermal reading, Section 4.1.** *Additional hypothesis:* the binary odds obey detailed balance, x² = e^(−βE). Then z = βE/2 > 0, so a single positive gap is incompatible with exact agreement.

As an independent check, the cost becomes w = ln[2 cosh(βE/2)], the log partition function of a two-level system with energies ±E/2. The entropy of that system is lower by (βE/2) tanh(βE/2) and never exceeds ln 2. This confirms the statement that using ordinary entropy in place of the cost removes the conflict.

**Proposition 3.** *Hypotheses:* a homogeneous region, positive volumes, and pressure work evaluated at the initial endpoint of each step. Substituting Pₖ = uₖ − ρₖ into (6) gives Qₖ = (ρₖ₊₁ − ρₖ)Vₖ₊₁ + uₖ(Vₖ₊₁ − Vₖ), which yields the stated increments. On a known path the solutions form exactly the family (ρₖ + c, Pₖ − c). The claims about unknown volumes and about omitting u_N follow from the same formula.

The ambiguity does not come from the endpoint rule. If the work uses (1 − θ)Pₖ + θPₖ₊₁ with 0 ≤ θ ≤ 1, the density increment is multiplied by (1 − θ)Vₖ₊₁ + θVₖ instead of Vₖ₊₁. The same shift remains invisible.

## 4. Counterexamples, circularity and physical identifications

I removed or altered the hypotheses of Theorem 1 one at a time.

- **Nonnegative excess.** If negative values were allowed, p = (1, −1/2) would give D = 0 for two unbalanced slots. J(x) ≥ 0 rules this out.
- **Direction of the capacity condition.** Reversed, it requires only D ≥ 0, which always holds. The manuscript is right that an upper bound on entropy by area cannot replace it.
- **Amount of capacity.** With two bits per slot, the split t = (2 − √3)/4 is allowed, as stated.
- **Common G.** If the capacity condition used a larger value G′, biases with D ≤ (G′/G − 1)B would be allowed. A 1% mismatch would let about 3.1% of slots reach δ = ln 2. The manuscript states the common value as a condition.
- **Equal slot areas.** With unequal areas, only the mean is fixed at 4G ln 2. The manuscript assumes equal areas.

Every condition the theorem needs is stated in the manuscript.

**Circularity.** The value a = 4G ln 2 is the area law evaluated at one bit per slot. The factor 4G is an input, so the theorem does not derive it. The manuscript says so, calling the conversion factor and the identification of the cuts "physical inputs". It also notes that any cost with the same unique minimum gives the same conclusion. The exact theorem therefore cannot favor this particular cost, whose form matters only in Proposition 2 through ln cosh δ.

**Physical identifications.** The gravitational reading needs three: area responds to the cost, the geometric entropy fits in the same slots, and both statements concern one cut. Section 3 presents all three as assumptions. Section 4.1 introduces detailed balance conditionally. The shift in Proposition 3 satisfies P = −ρ, so describing it as having "the stress pattern of a vacuum term" is accurate. It is not presented as a detection or derivation of vacuum energy.

## 5. Audit of the calculation sources

The relevant code is `patch`, `mul`, `bias_budget`, `heat` and `area` in `examples.py`, `tabular`, `check_area` and `check` in `check_paper.py`, and the associated tests. I evaluated each example by hand.

| Manuscript item | Code | Hand evaluation | Match |
|---|---|---|---|
| Figure 1 | `patch` | 2·4/(4·1) = 2·8/(4·2) = 2 bits; four states in each patch; side ratio √2 | Yes |
| Table 1 | `mul`, `area` | x = 1, 1/2, 2 − √3; J = 0, 1/4, 1; e^w = 2, 5/2, 4 | Yes |
| Figure 2 | `bias_budget` | cosh(ln 2) = 5/4, so the least e^D is (5/4)^k for k = 0 to 8 | Yes |
| Table 2 | `heat` | u₀ = 4 + 1 = 6 − 1 = 5; Q₀ = 15 − 8 + 1 = 21 − 12 − 1 = 8 | Yes |

The README's description of these four tables agrees with the code. The shading in Figure 2 is on the correct side of the line.

**Error analysis.** The code carries e^w and e^D instead of logarithms, so every quantity behind these items is an exact rational or an exact element of ℚ(√3). No truncation or rounding error enters. The only decimals are drawing coordinates:

- The factor 1.41421356237 makes the drawn area ratio differ from 2 by about 9 × 10⁻¹².
- The step of 0.3 in Figure 2 is an arbitrary axis scale.

The tolerances in Proposition 2 are deterministic. No statistical error model is given or claimed.

**Independence of the checks.** The code computes e^w as 2(1 + J), which presupposes equation (2). I therefore checked Table 1 separately from e^w = 1/√(t(1 − t)), which also gives 2, 5/2 and 4. The typed values of t, x and 1/x are tested exactly through x·x⁻¹ = 1 and t(1 + x²) = x².

**Tests.** Three deliberate alterations concern this paper: the sign of √3 in Table 1, the sign of P₀ in Table 2 and the direction of (5). By inspection, each would fail at the intended check. The expected values in `test_patch`, `test_tolerance` and `test_heat_path` also follow by hand.

**What the code does not establish.** Finite examples cannot prove the general statements, which rest on the derivations in Section 3. Theorem 1, the mass family and equation (6) are guarded only by a whole-file digest. A digest detects changes, not mistakes, as the README acknowledges.

**What inspection cannot settle.** I cannot confirm that a full run completes, that the stored digests match the supplied TeX, or how the pages look when typeset. In addition, `calculate()` evaluates all four papers before any CSV file is written. Producing this paper's tables through the supplied command therefore also requires assertions from the other submissions to pass, such as the inverse-norm interval in `grid()`. I did not audit those. The function `area()` itself does not depend on them.

## 6. Findings

**P0, release-blocking:** none.

**P1, significant but not blocking:** none.

**Confirmed errors:** none.

**Open questions:** none that bear on the claims. The reproduction run remains unconfirmed for the reasons in Section 5.

**Editorial suggestions.** These are preferences and do not affect the verdict.

1. **Abstract, sentence beginning "With errors allowed".** "A fixed thermal bias" would be more exact as "a bias of at least a fixed size". Inequality (5) concerns slots with |z| ≥ δ, and "thermal" applies only after the identification in Section 4.1. In that section, (5) "bounds the number of" exceptions rather than "counts" them.
2. **Section 1 and README.** The README uses the black hole area normalization as its example of the label [Model input / derived bound]. The manuscript states that normalization without the label, and its `\modelinput` macro is never used. Adding the label would align the two.
3. **Section 4.** Inequalities (4) and D ≥ 0 also give −ε_w ≤ A − 4GB ≤ ε_c. Stating this would supply the finite-tolerance version of a = 4G ln 2.
4. **`tests/test_lock.py`.** No alteration test covers the scale factor in Figure 1 or the slope in Figure 2, although `check_area` compares both.

No blocking objection remains.