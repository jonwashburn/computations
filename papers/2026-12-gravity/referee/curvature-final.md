# Referee report: *What One Light Beam Can Tell Us About Curvature*

## 1. Verdict

Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: N/A (pure theory)

The main theorem is correct under its stated hypotheses. I re-derived Lemma 1, Theorem 2 and the formulas they rest on, and found no error that affects a conclusion. There are no release-blocking defects (P0) and no significant lesser concerns (P1). No blocking objection remains. Section 7 lists one incomplete citation to correct and one recommended clarification.

The result is conditional. It shows what a strong calibration premise implies for the curvature accompanying a light beam, and for any other source that shares the beam's calibration. It does not show that nature satisfies the premise, and the manuscript says so.

## 2. Submission, scope and missing input

**Submission.** *What One Light Beam Can Tell Us About Curvature*, by Jonathan Washburn, preprint dated 23 December 2026. The LaTeX source is complete, including the abstract, first section and all three figures.

**Abstract.** It supposes that a single rule reads a beam's energy density from spacetime curvature on spatial planes. The answer must survive arbitrary trace-free tidal additions in every frame. It claims that the signed spatial curvature sum is then affine in the energy density, with no continuity assumed. On the connected positive branch containing the beam, agreement for all observers is claimed to be equivalent to the Einstein equation with two undetermined constants. The abstract claims no more than the body proves.

**First section, "The moving laboratory".** A laboratory chasing a pulse train sees half the frequency and a quarter of the energy density. The section asks whether the functional dependence between curvature and energy density can itself be inferred.

**Figures.**
- Figure 1 compares pulse spacing and pulse energy in two laboratories.
- Figure 2 sketches two tidal polarizations and gives the count of five independent trace-free patterns.
- Figure 3 shows the two branches q = ±z of the instrument |q|, which meet only at the vacuum limit.

**Companion files examined.** These were the README, `observer`, `determinant` and `beam` in `examples.py`, `check_beam` and the shared checks in `check_paper.py`, `reproduce.py`, and the tests that touch this paper. I did not assess calculations for the other three manuscripts.

**Missing from the material supplied to me:**
- `SHA256SUMS`. `reproduce.py` stops without it, so the documented command cannot run on the files as supplied.
- The other three manuscripts, which `check_paper.py` reads in the same pass.
- The generated CSV tables, `RESULTS.sha256` and any run log.
- A compiled PDF and the optional style file. I judged the figures from their drawing code.
- The `referee/` folder linked from the README, and the cited papers.

None of these is needed to judge the proofs, but they limit what can be said about reproduction.

**Basis of this report.** It was prepared by Claude, an AI model, from the supplied text alone. No code was run and no literature was consulted, so novelty was not assessed.

## 3. What is established, and under which hypotheses

Work at one event with signature (+−−−). X_u is the symmetric 3×3 matrix of curvature components on the spatial planes of an observer with unit velocity u, and q(X) = −tr X. The beam has direction k = (1,1,0,0) and reference energy density e, and ℓ is k with its index lowered. W is the unknown curvature accompanying the beam, G the Einstein tensor and T the stress tensor.

**Hypotheses**

1. The beam is uniform and obeys geometrical optics, so an observer measures energy density e(u·k)².
2. One function E of X_u, the same in every frame, reads the energy density. It may be discontinuous and nonlinear.
3. Equation (3) holds: E(X_u(W) + Z) = e(u·k)² for every observer and every trace-free symmetric Z.

**Conclusions.** There are unique constants a and κ ≠ 0 such that:

- G(W) = a g + κe ℓ⊗ℓ.
- E(X) = (q(X) − a)/κ wherever the right side is positive.
- Any connected set D of positive readings (q, z) containing all the beam's readings is exactly the ray (a + κz, z) with z > 0. Its closure adds only (a, 0).
- For any curvature tensor and any T with T(u,u) ≥ 0 for all observers, the pairs (q(X_u), T(u,u)) all lie in the closure of D if and only if G = a g + κT.

The argument does not determine a, κ or the sign of κ. It applies at one event, so using the same constants elsewhere is a further assumption. The manuscript states both limits.

## 4. Independent check of the derivations

**Beam energy, Eq. (1).** Write d = u·k. On the observer's simultaneous plane, the map to initial pulse labels has Jacobian 1 − u¹/u⁰ = d/u⁰, and the proper volume element is d³x/u⁰. Pulse density therefore scales as d. Energy per pulse also scales as d, so energy density scales as d². The 2×2 matrix description of observers in Section 2 is also correct, but the theorem does not depend on it.

**Curvature identity, Eq. (2).** With the stated conventions, Ric₀₀ = −Σ R₀ᵢ₀ᵢ, and the scalar curvature is −2Σ R₀ᵢ₀ᵢ + 2Σ Rᵢⱼᵢⱼ with i < j in the second sum. The time–space terms cancel in G₀₀, leaving q(X_u) = G(u,u) with the sign given.

**Tidal reduction, Eq. (4).** Take a plane-wave curvature along axis n, built from transverse unit vectors v₁ and v₂. It has zero Ricci tensor and spatial block v₂v₂ᵀ − v₁v₁ᵀ. Rotation by 45° gives the mixed matrices. Over three axes these span all five trace-free symmetric matrices, so E depends only on q at every sum the beam attains.

**Lemma 1.** The proof is correct. I checked it by a route that also gives the full tensor. Let m = (1,−1,0,0), so k·m = 2, and let S = G(W). Every future unit observer has the form below, with s transverse:

```
u = [(1+|s|²)/(2d)]·k + (d/2)·m + s

S(u,u) = [(1+|s|²)²/(4d²)]·S(k,k) + [(1+|s|²)/d]·S(k,s) + S(s,s)
       + [(1+|s|²)/2]·S(k,m) + d·S(m,s) + (d²/4)·S(m,m)
```

- If S(u,u) took two values at one d, an intermediate value would recur at a nearby d, and E would have to assign it two energies. This is the manuscript's argument, applied at every d and in every transverse direction.
- So S(u,u) is independent of s. That forces S(k,k) = S(k,s) = S(m,s) = 0 and S(s,s) = −½S(k,m)|s|².
- Hence S = a g + κe ℓ⊗ℓ with a = ½S(k,m) and κe = ¼S(m,m), matching the manuscript's coefficients.
- If κ vanished, one curvature sum would have to carry every positive energy.

**Theorem 2.** Write b = (q − a)/κ on D. Where b > 0, Eq. (5) gives b = z. If some point had b ≤ 0, the continuous function b − z/2 would take both signs on a connected set and vanish somewhere. There b = z/2 > 0, contradicting b = z, so D is the ray. The tensor equation follows because a quadratic form vanishing on all future unit vectors vanishes on an open cone, and hence identically.

**Branch example, Section 5.** Let F = ℓ∧b, with b a unit spacelike covector orthogonal to ℓ. Contracting F⊗F on its first and third indices gives −ℓ⊗ℓ, with zero trace. The curvatures ∓e F⊗F therefore have Einstein tensors ±e ℓ⊗ℓ, and the instrument |q| accepts both.

## 5. Counterexamples, circularity and interpretation

Dropping any of these conditions breaks the result:

| Condition dropped | Counterexample |
|---|---|
| Tidal additions (only Z = 0 allowed) | Let W be a plane gravitational-wave curvature with null direction k. Then G(W) = 0 and q = 0 for every observer, but the Frobenius norm of X_u scales as (u·k)². A normalized norm reads the beam's energy correctly in every frame. |
| Sideways observers | Let G(W)(u,u) = −2u⁰u¹. Motion along the beam gives (d² − d⁻²)/2, which increases strictly with d. A consistent rule exists, yet the sum is not affine in d². |
| Connectedness | Let E be the absolute value of q, with G(W) = e ℓ⊗ℓ. A block with q = −1 reads 1 and lies off the line q = z. |
| Vacuum by limit | The rule E = q, altered to E = 1 at q = 0, passes the beam test and misreads the vacuum. |

**Circularity.** Equation (3) can hold for some E exactly when the beam already satisfies G(W) = a g + κe ℓ⊗ℓ with κ ≠ 0. The premise therefore contains the Einstein equation for the beam. Section 6 of the manuscript says this and adds that the test supplies no independent evidence, so the circularity is disclosed. The mathematical content is that linearity and continuity of E need not be assumed. The final equivalence likewise does not show that any other source lies on the beam's line.

**Physical identifications.** The manuscript presents each of these as an assumption or an open question:
- Observers are frames of one Lorentzian metric (Section 2).
- The instrument exists and is unaffected by tidal additions (Section 3).
- All actual sources share one branch (Section 6).

**Two relaxations.** These are my additions and are not needed for acceptance.

- *Small additions suffice for the beam equation.* Suppose E is unaffected only by trace-free additions below some positive size, which may depend on the frame. If q were constant, or not a function of d alone, some continuous path of observers would keep q fixed while d changed. Nearby blocks on that path differ by small trace-free matrices, so E would again need two values for one block. The statement about every reading in D still needs the full premise.
- *A uniform reading error is tolerable if boosts are unrestricted.* Any s-dependent term, or κ = 0, would make the ranges of q overlap at widely different d, which a bounded error cannot allow.

## 6. Audit of the calculation sources

I read the code and evaluated the assertions in `beam` by hand. All of them hold.

| Manuscript item | Where checked | Finding from reading |
|---|---|---|
| Eq. (1), Figure 1 | `observer`, `beam`, `check_beam` | Nine exact observers (d = 1/2, 1, 2 with t = 0, ±1) give pulse density d and energy density d². The drawn 8 and 4 pulses, spacings 0.85 and 1.7, heights 0.56 and 0.28, and labels e and e/4 all agree. |
| Eq. (2) | Coefficient loop in `beam` | Covers all six sectional components, which is complete for this identity. |
| Five patterns, Figure 2 | Trace and rank tests in `beam` | Correct. The step from waves to patterns is not coded, and I checked it by hand. |
| Branch example, Figure 3 | Two-form contraction in `beam` | Tests the cyclic identity, Ricci tensor and zero trace for one choice of b with e = 1. The second branch is a sign change, valid by linearity. |
| Eqs. (4) and (5), Lemma 1, Theorem 2 | Not coded | These rest on the written proofs, as the README indicates. |

**Error analysis.** The four tables for this paper (`observers`, `traffic`, `tidal`, `branches`) use exact fractions, so there is no rounding, truncation or tolerance to audit. Floating point appears only when four figure lengths are printed to two decimals, and those values are exact at that precision. The README's sensitivity formula, 2h + h² for a fractional change h in the Doppler factor, is exact. The README also says correctly that a finite sample gives no tolerance for the universal calibration.

**Tests.** Those touching this paper alter the pulse spacing, an energy label, two signs, a tidal entry, a provenance tag and the title. From reading the code, each alteration reaches the check it is meant to trigger.

**What inspection cannot settle.** I cannot confirm that the programs run as described, that the SHA-256 digests match, what the generated files contain, or how the figures look when typeset. The text comparisons guard against transcription errors and are not evidence for the proofs. The shared commands process all four papers together, so a failure elsewhere in the package would also stop this paper's check.

## 7. Findings

**P0:** none.

**P1:** none.

**Confirmed, minor: incomplete citation.**
- *Location:* Section 6, second paragraph, "Conversely, the lemma forces this beam equation."
- *Reasoning:* Lemma 1 as stated gives the affine relation for at least one observer at each energy, which is not enough for a tensor equation. The conclusion is true. It follows from Theorem 2 with R = W and T = e ℓ⊗ℓ, or from the stronger form of the lemma in Section 4 above.
- *Scope:* this sentence only.

**Recommended clarification, not an error: what selects the Einstein tensor.**
- *Location:* Section 3 (definition of X_u) and Section 6.
- *Reasoning:* the choice of spatial planes does the selecting. The same beam test, applied to an instrument reading the time–space components R₀ᵢ₀ⱼ, goes through unchanged and gives Ric = a′g + κ′T. For light, whose stress is trace-free, this still has Einstein form, with intercept −a′. For matter with nonzero trace it is a different field equation. The premise decides between the two, and the beam cannot.
- *Scope:* interpretation only. The abstract and Section 3 state the spatial-plane premise openly, so no claim needs narrowing. One sentence in Section 6 would suffice.

**Editorial preferences.**
- Figure 3 draws the line labelled q = z with slope 2/3. Either state that the axes use different units or draw it at 45°. `check_beam` compares fixed endpoints and does not test the scale.
- Section 5 uses b for (q − a)/κ, for a covector and for a tensor index.
- The CSV column `D` is the Doppler factor d, while D in Theorem 2 is a set.

**Question, not affecting the verdict.** Does the released folder contain `SHA256SUMS`? It was not in my input, and `reproduce.py` will not start without it. Any edit to `main.tex` will also require new digests there and in `check_paper.py`.

**Blocking status.** No blocking objection remains. Neither the citation fix nor the clarification changes a theorem, table or figure.