<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:24:54.490744+00:00, input_sha256=664b0b4bc5cf8f1bbd40fbd516cca17975e31208246bb562ec2cf62a81a76db2 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

The manuscript proves a conditional uniqueness theorem. For a real, constant-coefficient, two-derivative symbol on symmetric tensors in four dimensions that obeys both Ward identities, ten equal readings on the listed preparations force it to be a real multiple of the linearized Einstein symbol. I reworked the ten-row table, the elimination, the normal form behind it, the three-turn probability identity, the tidal reconstruction and the oscillating-scalar source, and all of them hold. The manuscript does not establish that the gravitational field has equal readings on those preparations. It says so openly, and given the Ward identities those equalities are logically equivalent to the conclusion.

The most important problem is a sign error in Section 13. The printed spatial Einstein tensor for static potentials has the wrong overall sign, and the supplied script's own static calculation contradicts it. The error does not affect the pressureless force law, because the spatial equation is used there only with zero right-hand side. It should still be corrected before release. "Narrowed scope" means two things: read the result as a conditional theorem plus proposals in principle, and do not use the printed spatial equation until it is fixed.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Experiments built only from linear combinations and complex areas depend only on [p,q], so preparations A and B cannot be distinguished by them. | PROVED | §2, eq. (1) | Correct. It is a direct determinant identity plus induction. |
| 2 | The equal-phase gap satisfies g² = −\|τ\|²/4, and an eight-step invertible sequence returns x + τy with both auxiliaries restored. | PROVED | §§3–4, eqs. (3)–(5) | Correct, including signs and ordering. |
| 3 | Three unitary turns give P/P₀ = \|a+b+c−c b̄ a\|², which equals \|β\|⁶\|τ\|² for the chosen phases. | PROVED | §5, eqs. (6)–(7) | Correct. The text rightly concedes that the controls alone already fix this number. |
| 4 | The two Ward identities force H(k,u,v) = nᵀCn with C an arbitrary real symmetric 4×4 matrix. | PROVED | §6 (sketch), §9 (proof) | Complete as written. Hypotheses: real, bilinear in (h,s), homogeneous quadratic in k, both Ward identities, four dimensions. |
| 5 | Theorem 1: 𝒟 = d on the ten preparations implies B = 2dℰ. Nine readings never suffice. | PROVED, conditional on the ten equalities | §7 | Correct. The ten equalities and the Ward identities carry the conclusion. |
| 6 | If the trial depends only on P/P₀, its response must be linear in that ratio. Cancelling the one-switch amplitudes is necessary for a three-turn match. | PROVED, conditional | §8 | Correct within the stated model. |
| 7 | The gravitational trial sees only the oriented area (the ten equalities hold in nature). | ASSUMED | §2, §12 | Explicitly tagged and repeated. No internal evidence is offered. |
| 8 | Three nonsingular tidal responses to a known source determine all ten coefficients: D = −M_S(T_s)/det S. | PROVED algebra; IDENTIFIED for tide, source and coupling | §10, eq. (13) | The algebra is correct. The physical reading assumes calibrated coupling, constant coefficients and an exactly second-order law, all stated. |
| 9 | An oscillating scalar gives T_s/k₀² = −(A²/8)diag(1,q_v,q_v). A rest-frame-isotropic tide then forces C = bη and a = πGA². | PROVED, conditional on isotropy in all three experiments | §11 | Correct. It could be tested by the phase and size of the tide. No observation is claimed. |
| 10 | C_δ = diag(1−δ,−1,−1,−1) obeys all structural assumptions, matches preparation A, differs on B, and has wave speed √(1−δ). | PROVED | §12, eqs. (14)–(15) | Correct. The observational bound on δ is cited, not derived. |
| 11 | With order at most two and minimal coupling, G⁽¹⁾ = T/(4d), the force is attractive for d > 0, and G = 1/(32πd). | PROVED from an ASSUMED coupling | §13, eq. (16) | The conclusions are correct. One intermediate equation has the wrong sign, and the argument removing lower-order terms is worded ambiguously. |

## 3. Problems

**P0-1. Sign error in the static spatial Einstein tensor.**
*Location:* `main.tex`, §13, paragraph after eq. (16); same in the PDF text.

The manuscript prints

> G⁽¹⁾_{ij} = δ_ij∇²(Ψ−Φ) − ∂_i∂_j(Ψ−Φ).

I computed this in the paper's own conventions: signature (+,−,−,−), R_ab = ∂_cΓ^c_ab − ∂_bΓ^c_ac + ⋯, h₀₀ = 2Φ, h_ij = 2Ψδ_ij. For static fields:

- R₀₀ = ∇²Φ
- R_ij = ∂_i∂_j(Ψ−Φ) + δ_ij∇²Ψ
- R = 2∇²Φ − 4∇²Ψ

These give G₀₀ = 2∇²Ψ, as printed. They also give

G_ij = δ_ij∇²(Φ−Ψ) − ∂_i∂_j(Φ−Ψ),

which is the negative of the printed expression.

The companion script agrees with me. In `verify_paper2`, the asserted coefficient `coeff_s[1] == -4*hb*(ha - hcr)` equals −2b G₁₁. Hence G₁₁ = 2(Φ′−Ψ′)/r, while the printed formula gives 2(Ψ′−Φ′)/r.

*Consequence:* for pressureless matter the equation is used only as G_ij = 0, so Φ′ = Ψ′, the force law and G = 1/(32πd) all survive. With pressure, the printed equation would give pressure the wrong gravitational sign. That matters in a paper that proposes a pressure test.

*Fix:* replace Ψ−Φ by Φ−Ψ in both places, and add an assertion for this formula.

**P1-1. The companion script claims coverage it does not have.**
*Location:* `verify_part1.py`, module docstring ("Covers every mathematical identity … sign, factor") and `verify_paper3` docstring ("Verify every claim, table, equation, and counterexample").

These are not checked for this paper:

- the static G₀₀ and G_ij formulas of §13, which is how P0-1 went unnoticed;
- the necessity direction of eq. (8), that is, Ward identities imply nᵀCn (only the converse is sampled, in `verify_paper2`);
- the vanishing of zero- and first-order terms;
- the tidal relation R₀ᵢ₀ⱼ = k₀²S_ij/2;
- the second-flat-metric remark in §12.

Several assertions are vacuous:

- `a_c - a_c == QComplex(0)` stands in for S(−a)S(a) = I.
- `P0_AB` and `P_AB` are both typed in as (1/2)³ and never computed from the turns.
- `c_sq_half = 1 − 1/2` is compared with 1/2.

`check_paper.py` only searches for literal strings. For this paper that means ten table rows and seven formulas, and the wrong equation is not among them.

*Fix:* narrow the docstrings and add the missing checks. The normal form can be tested exactly by solving the linear Ward constraints on a general B and confirming a ten-dimensional solution space.

**P1-2. The first-order argument in §13 is ambiguous and false in the paper's established notation.**
*Location:* `main.tex`, §13, "[Assumed] Second-order operator and minimal coupling."

The text says a first-order term is "trilinear in (k,u,v), antisymmetric in (k,u) … and symmetric in (u,v)." Everywhere else (k,u,v) means H(k,u,v) = B(k;uu,vv), which is quadratic in u and in v and has no evident (u,v) symmetry at first order.

The conclusion is right under another reading. Fix s and set T(k;u,v) = B₁(k;u⊙v,s). This is trilinear and symmetric in (u,v). Gauge invariance T(k;k,v) = 0 makes it antisymmetric in (k,u). These two symmetries force T = 0.

*Fix:* define T explicitly with s held fixed. Also state that the Ward identities are assumed for the full operator, since §6 imposes them only on the leading symbol.

**P1-3. The relation of eq. (8) to known results is understated.**
*Location:* `main.tex`, §6 and §12.

The ten-parameter form is credited to the author's own preprint [9] and called "consistent with" the published classification [3,5,6]. The text should say whether C is that published set of two-derivative gauge-invariant coefficients in another notation, and give the map if so. The §12 remark that an invertible Lorentzian C is the Einstein symbol of a second flat metric carries no citation. Reference [9] also has no identifier, although it is cited for both the normal form and the wave condition.

*Fix:* state the correspondence, cite the metric-redefinition point, and give a locator for [9]. The proofs in this paper do not depend on [9].

**P2-1. The counting of conditions could mislead.** *Location:* §2, §7. Ten equal readings of an unspecified value d amount to nine independent homogeneous conditions on C. One sentence would explain how "nine leave an alternative" fits with the companion paper's nine-direction result, which uses a different kind of data.

**P2-2. Conservation is not stated where it is needed.** *Location:* §10. The equation L_D(S) = T_s uses only spatial test tensors. The remaining components follow only if the driving harmonic is conserved. This appears in §11 but belongs in §10.

**P2-3. The wave-speed bound needs a qualifier.** *Location:* §12. The text says "observed lines of sight," but only one event is cited. A timing bound of this type also depends on assumptions about the emission delay, which should be mentioned.

**P2-4. Assumption and calculation are mixed.** *Location:* §13. The paragraph tagged "[Assumed]" also contains a derived lemma. Separate the two.

**P2-5. Notation is overloaded.** *Location:* throughout.
- D is a shear sequence, the screen matrix, and c b̄ a; 𝒟 is the trial.
- A is an endpoint, a preparation, an amplitude sum and a field amplitude.
- p is a spinor and a pressure.
- U is a light vector and a four-velocity.
- a, b, c change meaning between §4 and §5.

**P2-6. Housekeeping.**
- Comments in `verify_part1.py` cite old equation numbers. The shear sequence is called eq. (3) but is now (5); the trial is called (7) and (8) but is now (9) and (10).
- `paper3_unitary_and_scalar_drive` puts unrelated text under fixed column names, for example "P=1/8,P0=1/8" under `S_11_over_a`.
- The label `proofscreen` is never referenced.
- The README says "Gaussian-integer minors," but the minors are ordinary integers.
- Only one mutation test targets this paper.

## 4. What is solid

**Rework 1: Theorem 1, from the spinors to C = 2dη.** Every sign, factor and step holds.

- *Setup.* Let e = (0,1), so q = it·p + e. Then U = t²K + tX₂ + K(e) and V = K + U + X₁. Here X₁ comes from pe†+ep† and X₂ from i(pe†−ep†). Terms parallel to K or U drop out, leaving n = tε(K,X₂,X₁) + ε(K,K(e),X₁).
- *Second term.* Evaluated with ε⁰¹²³ = 1 and lowered indices, it contributes (y, 0, 1, −y) to 2n.
- *First term.* It contributes t(−1−|z|², −2x, −2y, −1+|z|²).
- *Sum.* This is exactly the printed 2n.
- *Table.* All ten rows follow from it, and each satisfies mᵀηm = −1.
- *Factor.* 𝒟 = −2nᵀCn = −½mᵀCm, so 𝒟 = d means mᵀCm = −2d. This is met by C = 2dη, so mᵀWm = 0 for W = C − 2dη.
- *Elimination.*
  - Row 1 gives W_yy = 0.
  - Rows 2–5 give W₀₀+W_zz = 0 and W₀y = W_yz = W₀z = 0.
  - Row 6 gives 9W₀₀+W_zz = 0, so both vanish.
  - The sum of rows 7 and 8 gives 8W_xx = 0.
  - Their difference gives 2W₀x − W_xy = 0, and row 9 gives 2W₀x + W_xy = 0.
  - Row 10 leaves −8W_xz = 0.
- *Fewer trials.* Nine linear conditions on ten unknowns always leave a kernel. That kernel is not along η if any ℰ reading is nonzero.

**Rework 2: the normal form (8).** The proof in §9 holds.

- The first shift gives H(k,k) = 0 and H(k±u,k) = H(k±u,u). The parallelogram law then gives H(u,k) = H(k,u). The other shift does the same for slots one and three.
- Column operations therefore multiply H by the squared determinant, so H depends only on n.
- Two distinct three-planes share a two-plane, which gives quadratic dependence on every two-plane of normals.
- Each coordinate line lies in such a plane, so successive interpolation yields a polynomial. Homogeneity leaves a quadratic form.
- No continuity hypothesis is missing, because polynomial dependence is part of the definition of B.

**Rework 3: tidal reconstruction and scalar source.** All signs and factors hold.

- For D = I, L(S) = tr(S)I − S and M(T) = T − ½tr(T)I, so ML = −I. Congruence and polynomial extension give −det(D)I for every symmetric D. Because the 3×3 adjugate is quadratic, L_D(S) = L_S(D), and eq. (13) follows.
- For the scalar, T¹¹ = −ργ² and T²² = −ρ. With k₀² = 4m²γ² this gives the printed source.
- With S = a·diag(q_v,1,1), M_S(T_s/k₀²) = (a²A²q_v/16)diag(q_v,1,1) and det S = a³q_v. Hence D/k₀² = −(A²/16a)diag(q_v,1,1).
- Matching to C = bη with b = 2d gives a = A²/(32d) = πGA².

**Other results checked by hand, within their stated scope:**

- Eqs. (1)–(5), including the shear sequence for arbitrary auxiliary values.
- Eqs. (6)–(7), and the necessity of a+b+c = 0 when the match is required at s = 1, 2, 3.
- 𝒟 = d|τ|² for every pair with r = p+q, which gives eq. (11).
- Eq. (12) and det D = k₀⁴kᵀadj(C)k.
- Three velocities suffice to recover C, and two do not in general.
- C_δ gives 𝒟_δ = ½|τ|² + 2δ(n⁰)², Table 2 is right, and the cone is k₀² = (1−δ)|**k**|².
- ℰ = −2G⁽¹⁾, checked at purely temporal k. With B(∂)h = −T this gives eq. (16).
- R₀ᵢ₀ⱼ = k₀²S_ij/2 in the stated convention.
- a_r = −M/(32πd r²), unaffected by P0-1.

**Prose against proofs.** The abstract does not overclaim. It says the ten values are "assumed," that the controls "alone already determine" the count ratio, that the reconstruction is "in principle," and that excluding the extra clock from internal data "remains open." All of these match the body.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Area-only experiments cannot separate A from B | 0.99 | Elementary identity, rechecked. |
| 2. Gap and shear identities | 0.99 | Rechecked by hand. |
| 3. Three-turn probability ratio | 0.99 | Direct multiplication, rechecked. |
| 4. Normal form nᵀCn | 0.98 | Full proof followed step by step. |
| 5. Theorem 1, and insufficiency of nine | 0.99 | Table and elimination both rederived. |
| 6. Linear response, and necessity of cancellation | 0.98 | Short consequences of claims 3 and 5. |
| 7. The ten equalities hold in nature | Not scored | A tagged hypothesis; the room holds no internal evidence for it. |
| 8. Tidal reconstruction algebra | 0.98 | Operator identity rechecked; the physical calibration is separate. |
| 9. Oscillating-scalar source and C = bη | 0.97 | All factors rederived, conditional on isotropy. |
| 10. Extra-clock counterexample | 0.99 | Direct computation. |
| 11. Force law and G = 1/(32πd) | 0.97 | Rederived with the corrected spatial equation. |
| 11a. Spatial Einstein tensor as printed in §13 | 0.01 | Contradicted by my derivation and by the companion script. |

**Work as a whole: 0.95.** This is the probability that all the headline conclusions (claims 1–6 and 8–11) are correct under their stated assumptions. It is not the probability that every displayed equation is right, since one is not. It also says nothing about whether nature satisfies the hypothesis in claim 7.

## 6. What would change my mind

**Upward:**

- Correct the §13 sign and add an assertion for it.
- Restate the first-order argument with s fixed and the Ward identities imposed on the full operator.
- Add an exact computation showing that the Ward constraints leave exactly a ten-dimensional space of symbols.
- Give a physical argument, independent of Lorentz invariance, for why the field trial should be blind to n⁰. That would turn a conditional theorem into a derivation.

**Downward:**

- A symbol satisfying both Ward identities that is not of the form nᵀCn.
- An arithmetic error in any of the ten rows that lowers the rank below ten.
- Evidence that the printed sign of G_ij was carried into a calculation with nonzero pressure in this paper or its companions.
- A prior publication containing the same finite-trial theorem, which would affect novelty but not correctness.

## 7. Not checked

- **Code execution.** I ran nothing. Statements about the scripts come from reading them. `check_paper.py` imports `verify_part2.py`, which is not in the room, so the full pipeline could not be run from these files. I would need that file, the other five manuscripts and `SHA256SUMS`.
- **File integrity.** I did not verify the manifest hashes.
- **References.** I had none of the cited works. The content of [1], [2] and [9], the exact form of the classifications in [3,5,6], the 10⁻¹⁵ speed bound in [7], the fixed-point search comparison [8], the precedent in [10] and all bibliographic details are unconfirmed from the room.
- **Novelty.** I could not search for earlier versions of the finite-trial theorem or of the tidal reconstruction.
- **Experimental feasibility.** The text gives no noise model, source size or signal estimate for the pressure test or the three-contact exchange, so I make no judgment on feasibility.
- **Other papers in the package.** I read the code for the two companion papers only where it bore on this one. I did not review those manuscripts.
- **External links and the published referee archive.** Neither was available.
