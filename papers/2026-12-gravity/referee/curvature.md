# Referee report: "What One Light Beam Can Tell Us About Curvature"

- **Manuscript:** `papers/CurvatureFromOneLightBeam/main.tex`, 23 December 2026, with the relevant parts of the shared companion package
- **Reviewer:** Claude (AI system, Anthropic)
- **Basis:** the supplied text only. No code was executed and no outside source was consulted.

## 1. Verdicts

Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: N/A (pure theory)

Lemma 1 and Theorem 2 are correct as stated. I found no P0 defect. One P1 concern remains, the sign convention for Λ in Section 6. It needs one sentence and does not affect the theorem.

The result is a conditional theorem at a single event. Its central premise, the calibration in Eq. (3), is assumed and labelled as such. The manuscript does not claim to derive that premise from light alone, so its claims need no narrowing. The engineering category does not apply because the paper's "instrument" is a mathematical function, not a proposed device.

Equation numbers follow source order: (1) `eq:beam`, (2) `eq:sum`, (3) `eq:cal`, (4) `eq:f`, (5) `eq:positive`.

## 2. What is established

**Hypotheses**

1. There is one event, with signature (+−−−), and all future unit observers u are allowed.
2. A uniform one-directional beam has null direction k and reference energy density e > 0, treated by geometrical optics.
3. One curvature tensor W and one function E of the spatial block X_u are used in every frame. They satisfy E(X_u(W)+Z) = e(u·k)² for every observer and every trace-free symmetric Z. E may be discontinuous.
4. For the second half of Theorem 2, D is a connected set of positive reports containing all the beam's reports, and T(u,u) ≥ 0. A report is a pair (q, z) of spatial sum and energy reading.

**Conclusions.** Write q(X) = −tr X, and ℓ for k with its index lowered.

- In every frame, q(X_u(W)) = a + κe(u·k)², with fixed a and κ ≠ 0.
- D is exactly the ray {(a+κz, z) : z > 0}, and its closure adds only (a, 0).
- For any curvature R and admissible T, the reports lie in the closure of D for all observers if and only if G(R) = a g + κT at that event.

**Not established, and not claimed.** These are the values and signs of a and κ, their equality at different events, the existence of such an instrument, and whether other matter reports on the beam's branch.

## 3. Independent check of the derivations

**Observers (Section 2).** A 2×2 matrix and its adjugate have the same entries up to position and sign, which gives the reversal formula. Since C(A)+1 > 0, equal gains hold exactly when |det A| = 1. The identity tr(H(v)H(w))/2 = v⁰w⁰+v¹w¹+v²w²+v³w³ gives tr(AH(v)A†)/2 = u·v for the stated A†A. That matrix has determinant 1 and positive trace, so it is positive definite. Correct.

**Beam density, Eq. (1).** With d = u⁰−u¹, the label map has determinant 1−u¹/u⁰ = d/u⁰. The induced spatial metric has determinant 1/(u⁰)². Pulse count per proper volume therefore scales by d, as does energy per pulse, giving e d². This matches the stress tensor eℓ⊗ℓ evaluated on u. Correct.

**Spatial sum, Eq. (2).** In an orthonormal frame only components R_abab enter G₀₀. Each R₀ᵢ₀ᵢ has coefficient −1 from Ric₀₀ and +1 from −𝓡/2, so it cancels. Each spatial R_ijij with i<j has coefficient −1. Hence G(u,u) = −tr X_u with no matter equation. Correct.

**Tidal patterns, Eqs. (3)–(4).** For axis 3 the patterns are E₁₁−E₂₂ and E₁₂+E₂₁. The three axes give six matrices with one linear relation, so they span the five-dimensional trace-free space. In the underlying wave curvatures the two Ricci contributions cancel, so G(W) is unchanged. Equation (4) holds on the attained sums, which is how the text restricts it. Correct.

**Lemma 1.** The step that avoids continuity of f is sound. Suppose S(u,u) took two values at one d. Then an intermediate value would also occur at a slightly different d, and f would need two values there.

I completed the proof by a different route, which yields the whole tensor. Set p = u⁰+u¹ and τ = (u²,u³), so pd = 1+|τ|². A general symmetric form is

S(u,u) = αp² + 2βpd + γd² + 2p(λ·τ) + 2d(μ·τ) + τᵀMτ.

It must be constant in τ at each fixed d. Substituting p = (1+|τ|²)/d and comparing degrees four to one gives α = 0, λ = 0, M = −2β·I and μ = 0. Hence

S = 2βg + γ ℓ⊗ℓ,

with a = 2β and κ = γ/e. If γ were zero, f(a) would have to take every positive value. The manuscript's formulas for a and κ give the same constants. Correct.

**Theorem 2.** Let b = (q−a)/κ. For a report in D with b > 0, Eq. (5) gives z = b. If D also contained a report with b ≤ 0, the function b−z/2 would vanish somewhere on the connected set D. There b = z/2 > 0, contradicting z = b. So D is the ray. The tensor equation follows because a quadratic form vanishing on all future unit vectors vanishes on an open cone, hence identically. The converse uses T(u,u) ≥ 0, as stated. Correct.

**Opposite branches (Section 5).** For F = ℓ∧b, the contraction of F⊗F is (b·b)ℓ⊗ℓ = −ℓ⊗ℓ. It is traceless because ℓ is null, and the cyclic identity holds because F is simple. So G(W±) = ±eℓ⊗ℓ, and E = |q| reads e(u·k)² for both. The ambiguity is genuine. For beams calibrated by one instrument it is also at most twofold, since two lines with the same sign of κ share a half-line of q values and must coincide.

Equation (2) and the final polarization step are standard. The distinctive element is the functional argument in Lemma 1. I did not assess priority.

## 4. Necessity of the hypotheses, and circularity

**Tidal additions are needed.** Let b₁, b₂ be orthogonal unit spacelike covectors perpendicular to ℓ. Set W = F₁⊗F₁ − F₂⊗F₂ with Fᵢ = ℓ∧bᵢ. This is the curvature of a gravitational wave travelling with the beam, and G(W) = 0. Its block in the frame of u is d²(m₁m₁ᵀ−m₂m₂ᵀ) with m₁, m₂ orthonormal. The instrument E(X) = e‖X‖/√2, with the Frobenius norm, reads e d² in every frame while q is always zero.

**Sideways motion is needed.** Take a curvature with G(W)(u,u) = −4u⁰u¹. For observers moving along the beam this equals d²−d⁻². The smooth instrument E(X) = e(q+√(q²+4))/2 ignores all tidal additions and reads e d² for each of them, yet the relation is not affine. This confirms the remark after Lemma 1.

**A branch condition is needed.** The manuscript's |q| example shows this.

**Circularity.** I found none. Linearity and continuity are not assumed, and the Einstein tensor enters through identity (2). The premise is nevertheless exactly as strong as the beam's own field equation. If G(W) = a g + κeℓ⊗ℓ with κ ≠ 0, then E(X) = (q(X)−a)/κ satisfies Eq. (3), and Lemma 1 gives the reverse implication. The theorem is therefore a characterization. It is not independent evidence for the Einstein equation.

**Available strengthenings (optional)**

- Exact calibration on any open set of observers already gives G(W) = a g + κeℓ⊗ℓ. All boosts are needed only to cover every positive energy.
- That form stays exact if Eq. (3) holds only within a fixed additive error ε for all observers and all Z. If S(u,u) varied at fixed d, its ranges at any d and d′ would be unbounded in a common direction and overlap. That would force e|d²−d′²| ≤ 2ε for all d and d′, which is false. With a bounded range of velocities, a quantitative estimate would be required.
- Suppose T(u,u) > 0 and the instrument reads T(u,u) correctly in every frame. Then one observer's report on the beam's ray places all of them there, because the reports form a connected set.

## 5. Physical identifications

- **Marked assumptions.** The geometrical-optics beam and Eq. (3) are tagged [Assumed]. The text calls a common curved metric a further identification, and it leaves the common branch of actual sources to be explained.
- **The beam's own gravity.** Because κ ≠ 0, W must include the curvature the beam produces. A test beam on a fixed background cannot satisfy Eq. (3).
- **Finite tidal additions.** The manuscript rightly says infinitesimal waves do not establish these. For waves travelling with the beam, finite superposition is exact, since pp-wave curvature is linear in its profile. That covers two of the five dimensions in each frame. The other three remain assumed.
- **Amplitude comparisons (Section 2).** The construction reproduces the set of future unit vectors but gives no mechanism linking amplitudes to laboratories. The theorem uses only the set.
- **Measurement of X_u.** No procedure is described. The theorem does not need one, but an empirical claim would.

## 6. Audit of the calculation sources

| Manuscript item | Source | Result by inspection |
|---|---|---|
| Eq. (1) | `observer` | Correct. Exact determinants for d = 1/2, 1, 2 and t = 0, ±1, always with u³ = 0 |
| Eq. (2) | sign loop in `beam` | Correct and complete. Compares all six coefficients of R_abab in G₀₀ |
| Five tidal matrices | `tidal` | Trace-free, with 5×5 determinant 1. Entered directly, not derived from wave curvature |
| G(W₊) | `form`, `ric` in `beam` | Ricci contraction correct. Zero trace and cyclic identity are not coded |
| Figure 1 | `traffic`, `check_beam` | Counts, heights, spacings and labels match |
| Figure 3 | `branches` | Tabulates (z, z, −z) by definition. Does not evaluate G(W±)(u,u) |
| Lemma 1, Theorem 2 | none | Proved in the text only |

**Hand evaluation.** For d = 1/2, t = 0 gives u = (5/4, 3/4, 0, 0), and t = ±1 gives u = (9/4, 7/4, ±1, 0). The label determinants are 2/5 and 2/9, and the spatial determinants are 16/25 and 16/81. Both cases give count 1/2 and density 1/4, as Section 1 says for a sideways laboratory.

**Error analysis.** All beam quantities are exact fractions tested for equality. There is no truncation, quadrature or tolerance, so no numerical error bound is needed. Floating point appears only in formatting figure coordinates to two decimals, where the values are exact. Nine observers cannot prove a statement about a continuum, and the README says the continuous argument is in the paper.

**Limits of the checks**

- `check_beam` searches for strings anywhere in a figure block. Swapping the labels e and e/4 would pass it and be caught only by the digest.
- The digest also provides the only guard on the symbolic proofs. It detects changes, not mistakes, as the README states.
- The mutation tests for this paper alter a figure spacing, a provenance tag and the title. None alters a curvature sign or a tidal matrix.
- `check_paper.py` recomputes tables with the same `calculate` function that `reproduce.py` uses to write them. Agreement shows unaltered files and deterministic output, not independent confirmation.
- `calculate` builds the tables for all four papers, so a failure elsewhere would also stop the beam tables. I did not audit the other papers' numerics.

**What inspection cannot verify.** Reading the control flow, I found nothing that would make the beam checks fail on the supplied source, apart from the SHA-256 digest, which I could not evaluate. `SHA256SUMS`, the `referee/` folder and the institute style file were not supplied. External links, an actual run and the typeset output are also unverified.

## 7. Findings

**P0.** None.

**Confirmed errors.** None in the manuscript or in the code and documentation relevant to it.

**P1. The sign of Λ is opposite to common usage (Section 6, first sentence).**

- **Text:** "In the convention G+Λg=κT, the intercept is −Λ." As a definition this is algebraically correct, so it is not a mathematical error.
- **Reasoning:** In signature (+−−−) a vacuum energy density ρ has stress tensor ρg. Hence a = κρ, and the manuscript's Λ equals −κρ. The usual cosmological constant is +8πG_Nρ, with G_N Newton's constant. For κ = 8πG_N > 0, de Sitter space would have negative Λ here. Section 3 also leaves the overall sign of R_abcd unstated, so a reader cannot tell which sign of κ means attraction, the issue raised in the last sentence of Section 5.
- **Scope:** Only the physical reading of a and κ is affected. Lemma 1 and Theorem 2 are not.
- **Remedy:** State the curvature sign. Then either write G−Λg = κT with intercept +Λ, or say that this Λ has the opposite sign from the usual one.

**Editorial suggestions (optional)**

- **Sections 3 or 6:** State the equivalence between Eq. (3) and the beam's own field equation, so readers see the premise's exact strength.
- **Section 2:** Replace "explains the local set of observers" with "parameterizes". Define or cite "Exchange Physics", which appears without either.
- **Notation:** E is the instrument while E_ij are matrix units. The letter b is a covector, an index and (q−a)/κ.
- **Figure 2:** It is tagged [Calculated] but described as schematic. Only its labels and the count of five are tied to the code.
- **README, "Run the calculations":** Describe the "independent comparison" as a recomputation with the same functions.

## 8. Blocking status

No blocking objection remains. The P1 point is a non-blocking clarification, and resolving it would not require re-examining the theorem.