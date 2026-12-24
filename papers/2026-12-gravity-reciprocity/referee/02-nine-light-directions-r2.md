<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:24:31.667385+00:00, input_sha256=c427db0d9c7a126fa242356604e8e17a9bcf14533c48668b6fe33923af2a7a76 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: N/A (pure theory)`

The central mathematics holds. For a real two-derivative operator on one symmetric tensor field in four dimensions, the two Ward identities force the form H = nᵀCn. The characteristic set for k₀ ≠ 0 is then the single quadric kᵀadj(C)k = 0. The nine listed characteristic covectors plus one regular covector fix the operator to a nonzero multiple of the linearized Einstein operator. I reworked this chain, the eight-direction counterexample, and the static spherical limit from scratch, and found no sign, factor or logical error.

The paper does not establish, and mostly says it does not establish, that nature satisfies the Ward identities, the minimal coupling or the nine exact zeros. It also leaves the sign and size of b open.

I found no P0 defect. The most important problem is in Section 11, which asks "Which observations would be enough?" but discusses only the nine zeros. It omits the regularity condition, which the paper's own Section 8 shows is indispensable.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The two Ward identities imply reciprocity B(k;h,s) = B(k;s,h) | PROVED | §3 | Correct. Hypotheses: B real, bilinear in (h,s), a homogeneous quadratic polynomial in k, and (1) for all real k, u, v. The last quantifier is implicit. |
| 2 | H(k,u,v) = nᵀCn with a unique symmetric C | PROVED | §3, eq. (2) | Correct and complete. No metric or chart is used. |
| 3 | Ranks of L_D are 6, 4, 3, 0, with 0, 2, 3, 6 modes | PROVED | §4, Table 1 | Correct. Requires k₀ ≠ 0, as stated. |
| 4 | A mode exists iff det D = 0, and det D = k₀⁴ kᵀadj(C)k, including singular C | PROVED | §5, eq. (6) | Correct for k₀ ≠ 0. |
| 5 | Theorem 1: nine characteristic covectors plus one regular covector give the linearized Einstein operator up to a nonzero scale | PROVED | §§3–6 | Correct. Regularity carries real weight, and the text says so. |
| 6 | Proposition 2: for any eight optical covectors there is a consistent alternative with a different cone | PROVED | §7 | Correct. This is the sharpness result. |
| 7 | Two explicit false positives: the skewed cone and C = diag(0,1,1,0) | PROVED | §8 | Both correct. The figure geometry is also correct. |
| 8 | The Ward identities represent coordinate invariance and output conservation; "characteristic" means a gravitational phase speed equal to light's | IDENTIFIED | §§1, 2, 11 | Reasonable, and conditional on the leading equation. It would be tested by propagation in many directions. §11 states most of the caveats. |
| 9 | Minimal coupling B(k;h,s) = −T:s, with h the perturbation of the physical metric | ASSUMED | §9 | Tagged `[Assumed]`. The restriction to constant coefficients on a flat background with only this term is stated just before the tag. |
| 10 | Exchange formula (9) and transverse residue 2(u²+v²) | PROVED, given 9 | §9 | Correct in sign and factor. |
| 11 | Φ′ = Ψ′ and a_r = −GM(<r)/r² with G = 1/(16πb) | PROVED, given 9 plus a static, spherical, pressureless source, a regular centre and geodesic motion | §10 | Correct. |
| 12 | Outlook: requiring dependence only on spinor determinants constrains C | ARGUED | §11 | Labelled as outlook. The construction is not defined. Under the natural reading it is true (see Section 4). |

**Prose against proofs.** I found no material overclaim in the title or abstract. The nearest case is the abstract: "With an added minimal matter-coupling assumption, we recover equal clock and spatial potential gradients in a weak spherical field." The body also uses a static, negligible-pressure source and says "take constant coefficients on a flat background and use just this term in the weak field equation." See P2-1.

## 3. Problems

**P0.** None found.

**P1-1. The regularity condition is missing from the discussion of sufficient observations.** (`main.tex`, §11)
- Section 11 is titled "Which observations would be enough?" It opens with "The nine conditions in Theorem 1 are exact statements about a local equation" and later refers to "the nine exact zeros."
- Theorem 1 has a tenth condition, one regular covector. Section 8 shows that without it C = diag(0,1,1,0) passes every one of the nine tests with the correct mode count.
- The paper never says what observation would show that a covector is regular.
- *Fix:* add two or three sentences stating that the nine zeros are insufficient alone. Say what would show regularity, for example evidence that some (ω, **k**) with ω ≠ 0 carries no free physical wave. Restate that the Ward identities and the single-field premise are also inputs.

**P1-2. Companion checks are weaker than their descriptions.** (`verify_part1.py`, `check_paper.py`, `test_lock.py`)
- The `verify_part1.py` docstring says it "Covers every mathematical identity, matrix calculation, determinant, sign, factor, table entry, and counterexample." The `verify_paper2` docstring says "Verify every claim." Neither is accurate for this paper.
- The key deduction of §3, from the Ward identities to reciprocity and then to nᵀCn, is not tested. The code starts from nᵀCn and checks the converse at one rational point.
- The determinant identity (6) is checked on 6 matrices × 3 covectors. The operator expansion (7) and its match to −2G⁽¹⁾ are each checked at one sample point. These are exact evaluations, not symbolic identities.
- Proposition 2 is checked only for the nine 8-element subsets of Table 2, with one u and one s.
- For this paper the "lockstep" test consists of twelve hard-coded strings and one row count. The strings are not generated from the computed tables.
- The strings omit the displayed counterexample matrix C, equations (7)–(9), and the §10 coefficient display. A sign error in any of these would pass.
- Only one LaTeX mutation test targets this paper.
- The README is more candid: it says the code does not "replace reading the analytical proofs." The proofs do not depend on the code, so this does not affect the theorem.
- *Fix:* correct the docstrings. Solve the Ward identities as a linear system for a general B and confirm that the solution space has dimension 10. Make (6) and (7) symbolic with the existing `MPoly` class. Generate the LaTeX strings from the tables, and include the matrix C and the §10 display.

**P2-1. The abstract omits conditions on the force result.** Add "static" and mention that only the leading two-derivative term is kept, on a flat background.

**P2-2. Quantifiers in Theorem 1.** Write "(1) holds for all real k, u, v." This is clearly intended but not stated.

**P2-3. Unneeded restriction to k₀ ≠ 0 for the regular covector.** Equation (2) is GL(4)-covariant, so the same argument in a chart with another nonzero component gives the same quadric. Regularity at any nonzero covector therefore suffices. A one-line remark would strengthen the theorem and remove an apparent dependence on the time axis.

**P2-4. Ambiguous wording of Proposition 2.** In "no mode at u that misses at least one optical direction," the clause attaches to the wrong noun. Suggested wording: "There is an equation satisfying both Ward identities that has a mode on each kᵢ, none at u, and none on at least one further optical covector."

**P2-5. Loose parameter count in §5.** "One overall scale and nine trace-free coefficients" conflates the η-trace of C with its scale. For example, C = diag(3,1,1,1) has zero η-trace but nonzero scale. The correct count is ten coefficients modulo one common factor.

**P2-6. Pairing sentence in §9.** "Matter work ½h:T paired against ½B(k;h,s)" mixes a function of h with a bilinear form in h and s. Write the test version, ½T:s, or give the functional whose variation yields (8). Equation (8) itself is unambiguous.

**P2-7. Literature context.** This item rests on background knowledge, not on the room.
- The nine non-scale coefficients of C appear to be the standard dimension-four, non-birefringent coefficients of the Lorentz-violation literature. I recall that sector being introduced by Bailey and Kostelecký (2006). I also recall reference [7] quoting bounds on the same coefficients from its single line of sight.
- The manuscript credits the dual form to [4] but does not make this connection.
- The map p ↦ pp† is the standard two-spinor description of null vectors, but it is cited only to the author's preprint.
- *Fix:* confirm these points and add a sentence and citations.

**P2-8. Small items.**
- The code comment "Operator expansion eq. (6)" is stale. That equation is now (7).
- Reference [6] has no identifier or link, yet the text points to it for the sign question.
- Wald [3] is cited without a section.
- "Expanding the determinant twice by minors" is the Cauchy–Binet formula and could be named.
- The symbols u, a and A each carry several meanings across §§2–10.
- The outlook construction in the last paragraph of §11 should be defined by a formula or cited.

I found no broken cross-reference, no leftover draft text, and no misleading provenance tag in the manuscript. The hard-coded references to Sections 2 and 10 and to Table 2 are correct.

## 4. What is solid

I reworked the following by hand.

**A. Ward identities ⇒ reciprocity ⇒ nᵀCn (§3). Every step holds.**
1. Fix v. Setting u = 0 in (1) gives F(k,k) = 0.
2. Shifting the second slot by minus the first gives F(k+u,k) = F(k+u,−u) = F(k+u,u) and F(k−u,k) = F(k−u,u).
3. Sum the two. The parallelogram identity in the first slot turns the left side into 2F(k,k) + 2F(u,k) and the right side into 2F(k,u) + 2F(u,u). The diagonal terms vanish, so F(u,k) = F(k,u).
4. The swaps (k,u) and (k,v) generate all permutations of the three slots.
5. H(k,u+ck,v) is a quadratic polynomial in c with period one, hence constant. With slot scaling, this gives H(XA) = (det A)²H(X).
6. H therefore depends only on n. On the plane spanned by two normals, varying one column shows it is a quadratic form.
7. Quadratic dependence on each coordinate separately makes it a polynomial, and scaling fixes its degree at two. Hence C exists and is unique.

**B. Characteristic quadric (§§4–5). Every sign and factor holds.**
1. For spatial u, v and x = **u**×**v**, n⁰ = **k**·x and nⁱ = −k₀xⁱ. This reproduces (3).
2. For diagonal D, the diagonal block of L_D has determinant 2d₁d₂d₃ and the off-diagonal entries are −d₁, −d₂, −d₃. This reproduces all of Table 1.
3. For the inverse identity, (L_D M_D T)₁₁ = d₂d₃(d₂T₂₂ + d₃T₃₃ − ΣdᵢTᵢᵢ) = −d₁d₂d₃T₁₁, and T₂₃ ↦ −d₁d₂d₃T₂₃.
4. For singular nonzero D, xᵀM_D(xxᵀ)x = λ² − λ²/2 = λ²/2 ≠ 0, so a mode exists.
5. The signed maximal minors of N are −k₀²k_a, so det D = k₀⁴ kᵀadj(C)k.

**C. Nine directions (§6).**
- All nine spinor-to-covector conversions are correct.
- The three opposite pairs give Q₀ᵢ = 0 and Qᵢᵢ = −Q₀₀. The oblique covectors then leave −24Q_xz = 0, −24Q_yz = 0 and 8Q_xy = 0.
- Regularity excludes Q₀₀ = 0. Hence C is invertible and C = bη, with adj(bη) = −b³η.

**D. Einstein operator (§6).**
- With ε⁰¹²³ = 1, n·n = −Gram(k,u,v). I checked the sign on a basis triple.
- The dyadic expansion of k²h̄:s − 2(k·h̄)·(k·s̄) matches the displayed H/b term by term.
- It also equals −2G⁽¹⁾(h):s for the stated curvature convention.

**E. Proposition 2 (§7).**
- Eight equations on nine variations have a nonzero solution.
- In dimension four, adj(adj Q) = (det Q)²Q.
- Fixing the time-time entry excludes proportionality to η.
- The result holds for every choice of eight optical covectors.

**F. Counterexamples (§8).**
- 3C⁻¹ gives k₀² − k_x² − k_y² − k_z² + k_xk_y, which equals 4 at (3,−2,−2,1).
- The ellipse semi-axes √2 and √(2/3) are drawn correctly.
- C = diag(0,1,1,0) gives exactly two modes for every k₀ ≠ 0.

**G. Matter coupling and static limit (§§9–10), conditional on the stated assumptions.**
- Equation (9) and its Fourier sign are correct, and h = −T̄/(bk²) solves (8).
- The transverse residue is 2(u²+v²).
- With h₀₀ = 2Φ and hᵢⱼ = 2Ψδᵢⱼ, the coefficients are −4b∇²Ψ, −4b(a−c_r), and −2b(A−C_r+a−c_r).
- These give ∇²Ψ = κρ/2 and G = κ/(8π) = 1/(16πb).
- The profile gives M = 8πr³/(1+r)³ and Φ′ = κr/(1+r)³.
- Reversing b reverses the force and leaves the nine tests unchanged.

**H. Outlook claim (§11), under my reading.** Take the field as UU − VV. Then the operator value is −2H(k,u,v). Dependence only on spinor determinants makes nᵀCn Lorentz-invariant on an open set of n, which forces C ∝ η. The manuscript does not give this argument.

**I. Companion code.** By reading, not running, the Paper 2 functions implement the formulas in the text, and I found no mismatch with the displayed numbers.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| Reciprocity from the Ward identities | 0.99 | Short algebraic proof, fully reworked |
| H = nᵀCn, C unique | 0.99 | Fully reworked; no regularity gap, because everything is polynomial |
| Table 1 ranks and modes | 0.99 | Explicit diagonal calculation |
| Mode iff kᵀadj(C)k = 0 for k₀ ≠ 0 | 0.99 | Two independent steps, both reworked |
| Theorem 1 | 0.99 | Follows from the above plus a 9×10 linear system solved by hand |
| Proposition 2 | 0.99 | Dimension count plus the adjugate identity |
| Two false positives | 0.99 | Direct evaluation |
| Exchange formula and residue, given the coupling | 0.98 | Reworked; the only risk is convention |
| Static result and G = 1/(16πb), given the assumptions | 0.98 | Reworked; agrees with the standard weak-field limit |
| Outlook claim on spinor determinants | 0.85 | True under my reading, but the text does not define the construction |
| Descriptions of references [4] and [5] | 0.80 | Consistent with my recollection, not checked |

**Work as a whole: 0.96.** This is my probability that every central mathematical claim, and every physical claim conditional on its stated assumptions, is correct as written. It is not a probability that nature satisfies those assumptions.

## 6. What would change my mind

**Downward**
- A real B, quadratic in k, that satisfies both Ward identities for all k, u, v but is not of the form nᵀCn. A linear solve giving a solution space of dimension other than 10 would show this.
- A symmetric Q not proportional to η that vanishes on all nine listed covectors.
- A set of eight optical covectors for which the Proposition 2 construction fails.
- Evidence that the "equation plus two identities, no action assumed" version of (2), or the nine-direction test with its sharpness, is already published. That would reduce novelty, not correctness.

**Upward**
- The dimension-10 linear solve and symbolic checks of (6) and (7) in the companion code.
- A revised §11 that states what evidence would establish regularity.
- Confirmed literature context for the nine coefficients.

## 7. Not checked

- **Execution of the code.** I read it but ran nothing. `verify_part2.py`, `SHA256SUMS`, the generated CSV files and the other five manuscripts were not supplied, so the full pipeline cannot be run from this room. I would need the complete repository.
- **Cited literature.** I could not open any reference. In particular, I could not confirm that [4] gives the dual form "directly after their quadratic Lagrangian," or that [5] explains the need for a gauge-aware dispersion test. I would need both papers.
- **The author's preprints [1] and [6].** The exchange description and the separate sign test are unverified. No proof in this manuscript depends on them.
- **The DOI, arXiv and repository links.** Not resolved.
- **Literature recollections in P2-7.** These come from general knowledge and need confirmation against the sources.
- **The other README claims.** Those about the five companion papers, the referee reports and the resolution log are outside what was supplied.
- **PDF layout.** I had only extracted text. Its equation numbers, tables and statements agree with the source where I compared them. The figure was checked from its TikZ code, not from a rendering.
