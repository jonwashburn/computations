<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:08:03.056043+00:00, input_sha256=47e3dc95b4dba4c70f25778d3121e14ddf2846f232d7525734da14759e6ff997 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`

`Engineering Utility Verdict: N/A (pure theory)`

The mathematical core is established. A two-derivative response satisfying both Ward identities has the form H = nᵀCn with C symmetric. Its characteristic set (for k₀ ≠ 0) is the single quadric kᵀadj(C)k = 0. The nine listed covectors plus one regular covector force C = bη with b ≠ 0, which is the linearized Einstein operator. The sharpness result for eight directions is also proved.

I reworked every displayed calculation that carries the argument and found no sign, factor or rank error. The weak-field section is correct, but it depends on an assumed minimal coupling, which the text admits. The paper does not establish the sign of gravity, that nature satisfies the nine conditions, or that light signals built from "Exchange Physics" have any special link to gravity. It says so.

The most important problem is a convention hazard in Section 9. Equations (8)–(9) use k as a derivative symbol without factors of i, but the text then discusses poles and residues at real k. A reader who takes k as a Fourier momentum gets the opposite overall sign from Section 10. I found no P0 defect.

## 2. Claims

Equation numbers follow the compiled order: (1) Ward, (2) volume, (3) screen, (4) L_D, (5) M_D, (6) cone, (7) operator, (8) source, (9) residue, (10) gravity.

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The two Ward identities force H(k,u,v) to be symmetric in all three slots, hence B(k;h,s) = B(k;s,h) | PROVED | Sec. 3 | Correct. Hypotheses: B is real, bilinear and a homogeneous quadratic polynomial in k, and (1) holds for all arguments. No action is assumed. |
| 2 | H = nᵀCn for a unique symmetric C | PROVED | Sec. 3, Eq. (2) | Correct and complete. A volume convention is used, but no metric. |
| 3 | After gauge removal the operator is L_D, with ranks 6, 4, 3, 0 and mode counts 0, 2, 3, 6 | PROVED | Sec. 4, Table 1 | Correct for k₀ ≠ 0, which is stated. |
| 4 | A mode exists exactly when kᵀadj(C)k = 0 | PROVED | Sec. 5, Eq. (6) | Correct for k₀ ≠ 0, including singular C. |
| 5 | Theorem 1: nine characteristic covectors plus one regular covector give a nonzero multiple of the linearized Einstein pairing on η | PROVED | Secs. 2–6 | Correct. The regularity hypothesis is essential and is used. |
| 6 | Proposition 2: any eight optical covectors admit an alternative with a different cone | PROVED | Sec. 7 | Correct. Also holds in a slightly stronger form (Section 4 below). |
| 7 | Two explicit false positives: a skewed cone passing eight tests, and C = diag(0,1,1,0) with two modes at every k₀ ≠ 0 | PROVED | Sec. 8 | Both examples are correct. One summary sentence about them is ambiguous and false on its natural reading. |
| 8 | Source equation B(k;h,s) = −T:s with h the physical metric perturbation | ASSUMED | Sec. 9 | Explicitly tagged [Assumed]. |
| 9 | Exchange relation (9) and zero residue for equal transverse compression | PROVED, given claim 8 | Sec. 9 | Algebra correct. The meaning of k needs clarifying. |
| 10 | Φ′ = Ψ′ and a_r = −GM(<r)/r² with G = 1/(16πb); both signs of b allowed | PROVED, given claim 8 and a weak, static, pressureless, centrally regular source | Sec. 10 | Correct. |
| 11 | k(p), built from pp†, is the covector of a physical light signal, and gravity has modes there | IDENTIFIED | Secs. 2, 11 | The null-vector map is standard algebra. That gravity has modes there is a hypothesis, and Sec. 11 says so. Comparing gravitational and optical phase speeds in nine directions would test it. |
| 12 | GW170817 does not supply the nine conditions; a "field-variation" route could restrict C | ARGUED | Sec. 11 | The first part is valid. The second is a sketch, not a result. |

## 3. Problems

**No P0 defects found.**

**P1-1. Derivative symbol versus Fourier momentum (`main.tex`, Sec. 9, Eqs. (8)–(9)).**
- Section 2 defines B "with each derivative replaced by k and no factor i". Section 9 then uses k = (1,0,0,1) and speaks of "the numerator of the pole" without repeating this.
- For real Fourier momentum ∂∂ → −kk, so the left side of (9) changes sign.
- Static example: take T₀₀ = ρ and U₀₀ = 1. Equation (9) gives k²h₀₀ = −κρ.
  - With k as a derivative symbol, k² = −∇². This gives ∇²Φ = κρ/2, which is attractive for b > 0 and agrees with Sec. 10.
  - With k as a real momentum, k² = −|**k**|². This gives Φ = κρ/(2|**k**|²) > 0, which is repulsive for b > 0.
- The paper stresses that the sign of the residue matters and refers it to [work], so this ambiguity is significant.
- *Fix:* state in Sec. 9 that k stands for ∂, and give the version of (9) for real momentum.

**P1-2. Ambiguous sentence, false on its natural reading (Sec. 8, last paragraph).**
- Quote: "Counting modes only on the nine rays could accept both equations."
- The section opens with "Both alternatives below", so "both equations" reads as the two alternatives. The first alternative has value 4 on (3,−2,−2,1), so it has no mode on the ninth ray and is rejected.
- The sentence is true only if "both" means the Einstein equation and the second alternative.
- *Fix:* "could accept both the Einstein equation and this one."

**P1-3. The nature of the alternatives is not stated (Secs. 5, 7, 8).**
- Equation (2) is covariant under GL(4). For invertible C, B_C is therefore the linearized Einstein operator of the flat metric whose inverse is proportional to adj(C).
- The Proposition 2 alternatives, and the first example in Sec. 8, are thus linearized vacuum Einstein equations on a flat metric different from the optical one. They are not a different kind of gravitational dynamics.
- Theorem 1 then says that nine null directions match the gravitational metric to the optical metric up to scale, once degenerate C is excluded. This is the clearest reading of the result, and a reader could miss it.
- *Fix:* add a short remark after Eq. (6).

**P1-4. Incomplete attribution of standard material (Secs. 5, 6, 9, 10).** These points rest on general knowledge, not on the supplied text.
- The uniqueness of the gauge-invariant two-derivative spin-2 operator (Fierz–Pauli and later uniqueness results) is not cited.
- The trace-reversed exchange amplitude, Φ = Ψ and the Poisson limit are textbook linearized gravity but carry no source.
- Kostelecký and Mewes are credited for the dual form. The text does not say that the ten entries of C split into one overall scale and nine trace-free coefficients, which is why the count is nine.
- *Fix:* add citations and one sentence on the 1 + 9 split. State the new content explicitly: no action assumed, exact treatment of singular C, and the finite test with its sharpness.

**P2-1. Wave normals versus rays (abstract, Secs. 1, 11).** The theorem concerns wave covectors, that is, phase speed along a wave normal. Arrival times from a distant source probe rays, which are governed by the dual quadric. The two directions differ for a skewed cone. The abstract's "directions in which gravity travels" blurs this, and the Sec. 11 list of observational complications omits it.

**P2-2. Opening question of the abstract.** Quote: "Can the directions in which gravity travels determine how a mass attracts another mass?" The proved answer is: only with an added coupling assumption, and never the sign or strength. The abstract contains these pieces but does not state the answer directly.

**P2-3. Provenance tags are uneven.** Only three tags appear. The main derived results (Eqs. (2) and (6)) have none. Neither do the static, pressureless and slow-motion assumptions of Sec. 10, or the identification of k(p) with light.

**P2-4. Table 1 caption.** "Losing one rank in D releases two field components" holds for rank 3 → 2. The next step releases one and the last releases three.

**P2-5. "Matter work with coefficient 1/2" (Sec. 9).** The factor is not used visibly. Equation (8) follows if the field side is also varied as ½B. Say so.

**P2-6. Final physics paragraph of Sec. 11.** "Equal readings whenever all comparisons internal to the three signals agree" and "extra clock" are undefined here. Either state the restriction on C as a formula or mark the paragraph as an outlook.

**P2-7. References and layout.**
- Journal details are missing for the three published papers.
- [work] has no locator.
- The calculations link points to a folder named `gravity-reciprocity`, which does not match the title.
- "Table 2" is hard-coded; the number is currently correct.
- Forced page breaks follow most sections.

## 4. What is solid

I reworked the following from scratch.

**A. Slot symmetry and the volume form (Sec. 3). Every step holds.**
- Setting u = 0 in (1) gives F(k,k) = 0.
- Subtracting the first slot from the second gives F(k+u,k) = F(k+u,−u) = F(k+u,u) and F(k−u,k) = F(k−u,u).
- Summing and applying the parallelogram law in the first slot gives 2F(u,k) = 2F(k,u).
- A quadratic polynomial with period one is constant, so invariance extends to all real shears.
- Shears and scalings generate GL(3), giving the factor (det A)².
- Two independent normals share a two-plane of columns, so H is quadratic on their span. Coordinatewise interpolation and homogeneity then give a global quadratic form.

**B. Gauge reduction and ranks (Sec. 4). Holds for k₀ ≠ 0.**
- The gauge choices for a₀ and a_i are correct.
- For spatial u, v, the minors are n = (**k**·x, −k₀x), and D follows with the stated signs.
- The polarized adjugate gives tr(L_D(uuᵀ)vvᵀ) = xᵀDx.
- The diagonal block of L_D has determinant 2d₁d₂d₃, and the off-diagonal entries are −d₁, −d₂, −d₃. All four rank entries follow, and so does the kernel in the Table 1 caption.

**C. Inverse identity and cone (Sec. 5). Holds, including singular C.**
- Off-diagonal: −d₁·d₂d₃T₂₃ = −(det D)T₂₃.
- Diagonal: d₂d₃(d₂t₂ + d₃t₃ − Σd_jt_j) = −d₁d₂d₃t₁. The reverse order M_D L_D also checks.
- For a unit eigenvector with eigenvalue λ, the contraction is λ² − λ²/2 = λ²/2, so the kernel vector is nonzero.
- Deleting the top row of N gives the minor −k₀³. The signed-minor vector is ∓k₀²k, hence det D = k₀⁴kᵀadj(C)k.

**D. Nine directions (Sec. 6). All covectors and consequences hold.**
- I recomputed all nine covectors from pp†. All match the table and all are null.
- The axial pairs remove Q₀ᵢ and fix Qᵢᵢ = −Q₀₀.
- The three oblique tests reduce to −24Q_xz = 0, −24Q_yz = 0 and 8Q_xy = 0.
- Regularity excludes Q = 0, so C is invertible and C = bη.

**E. Operator identification (Sec. 6). Holds.**
- H = −b × Gram determinant, with every term of the displayed expansion correct.
- Equation (7) reproduces it on dyads. The two −½k²u²v² contributions combine to −k²u²v².
- The bracket equals −2G⁽¹⁾ in the stated curvature convention.
- adj(C) = −b³η is correct.

**F. Sharpness (Sec. 7). Holds.**
- Nine unknowns and eight homogeneous equations give a nonzero X.
- adj(adj Q) = (det Q)²Q in dimension four.
- The contradiction through the time-time entry is valid.
- The result can be strengthened. Since C_s is invertible and N has rank three, D has corank at most one. The alternative therefore has exactly two modes at each tested direction, and counting polarizations would not detect it either.

**G. Examples and figure (Sec. 8). Hold.**
- 3C⁻¹ gives k₀² − k_x² − k_y² − k_z² + k_xk_y. It vanishes on the first eight covectors and equals 4 on the ninth.
- The ellipse semi-axes √2 and √(2/3), and the marked points, are correct.
- C = diag(0,1,1,0) gives the stated two-mode kernel for every k₀ ≠ 0.

**H. Matter and static field (Secs. 9, 10). Hold under the stated assumptions.**
- Equation (9) and the particular solution are correct with k as the derivative symbol. The null example gives 2(u² + v²).
- With h₀₀ = 2Φ and h_ij = 2Ψδ_ij, the trace-reversed field is (Φ + 3Ψ, (Φ − Ψ)δ_ij). This reproduces all three coefficients in the static equation.
- The s¹¹ equation gives Φ′ = Ψ′ directly. The s⁰⁰ equation gives ∇²Ψ = κρ/2, and G = κ/(8π) = 1/(16πb).
- For ρ = 6/(1+r)⁴, M = 8πr³/(1+r)³ and Φ′ = κr/(1+r)³.

**I. Limits stated by the author.** The text correctly says that b → −b passes all nine tests, that the operator does not fix a source, and that a single-direction delay is insufficient.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Slot symmetry and reciprocity | 0.99 | Short proof, fully reworked |
| 2. H = nᵀCn | 0.99 | Every step reworked, including the interpolation |
| 3. Rank table | 0.99 | Direct diagonal computation |
| 4. Quadratic cone | 0.99 | Two independent identities checked |
| 5. Theorem 1 | 0.98 | Follows from 2–4 and a checked linear system |
| 6. Proposition 2 | 0.99 | Dimension count and construction both checked |
| 7. Two false positives | 0.99 for the examples; 0.3 that the "both equations" sentence is true as most readers will take it | Examples recomputed; sentence ambiguous |
| 8. Minimal coupling describes nature | Not scored | An assumption the material does not test |
| 9. Exchange relation (9) | 0.98 with k as derivative symbol | Algebra checked; the sign reverses for real momentum |
| 10. Static spherical result | 0.98 | All coefficients recomputed, given claim 8 |
| 11. Gravity has modes on the nine rays | Not scored from this material | Physical hypothesis; no data in the room |
| 12. GW170817 insufficiency / alternative route | 0.95 / 0.6 | First is logically clear; second is underspecified |

**Work as a whole: 0.96.** This is the probability that Theorem 1, Proposition 2, the two examples and the conditional static result are all correct under their stated hypotheses. It is not a probability that the physical premises hold, and it is not a novelty score.

## 6. What would change my mind

**Toward a lower assessment**
- A B satisfying the hypotheses of Sec. 2 and both identities that is not of the form nᵀCn.
- An invertible C not proportional to η that passes all nine tests.
- A prior publication containing both the finite-direction theorem and its sharpness. This would reduce novelty, not correctness.
- Evidence that later use of Eq. (9), for example in [work], takes k as a real momentum without the sign change. That would turn P1-1 into a P0 for the combined argument.

**Toward a higher assessment**
- Fixing P1-1 and P1-2, which are each one- or two-sentence changes.
- Stating the GL(4) equivalence and the 1 + 9 count, and adding the standard citations.
- Strengthening Proposition 2 to include mode counting.
- An error-tolerant version of Theorem 1 that bounds C − bη when the nine conditions hold only approximately. This would make the result usable with data.

## 7. Not checked

- **Companion calculations.** The linked repository was not supplied, so I could not check its code, outputs, agreement with the paper, or the "independent referee reports" it is said to contain. The proofs do not depend on it. I would need the files.
- **Cited works.** I could not confirm the descriptions of Kostelecký–Mewes (including "directly after their quadratic Lagrangian"), the GW170817 paper, or the author's two preprints. I would need the texts.
- **Identifiers.** I did not resolve the DOI, arXiv or repository links.
- **Novelty.** I had no literature search. My comments on missing citations come from general knowledge.
- **Compiled document.** I did not compile either format, so rendered numbering, page layout and figure appearance were judged from source only. The institute style file was not supplied.
- **Numerical verification.** All checks were by hand; I ran no computer algebra.
- **Physical premises.** Whether gravity is described by one symmetric field with this leading response and minimal coupling cannot be settled from this material.
