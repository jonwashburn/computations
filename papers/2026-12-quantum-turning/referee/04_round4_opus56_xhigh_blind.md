<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:27:48.979012+00:00, input_sha256=3bfa723b0246f0c12731fbff1ea3949b8f02380503d623df8ff0203616c1ff66 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

Every numbered theorem and proposition is correct as stated. I re-derived each proof from the text and found no sign, normalization, or arithmetic error. The established results are finite-dimensional linear algebra, one certified five-point inequality, and a Cauchy-equation uniqueness result. Most of this is textbook material, and the paper largely says so.

Nothing physical is derived. Unitarity, the spatial identification, the readout rule, the tensor product, the entangled state, and the C⁴ expectation rule are all premises, and the text admits this.

The most important problem is the abstract-level claim that exp(−tJ) fails Gram positivity "for all t>0". It is tagged `[Proved]` but rests on an uncited, unproved statement about zeros of K_{iξ}(t), illustrated only at t=1. The claim is true, and a short proof is given in Section 3. The second problem is that the condition α(2π)∈2πℤ is presented as governing the 720° behaviour, when it fixes only the value at 2π.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | 𝒫(M⁻¹)=𝒫(M) iff \|det M\|=1. On that locus 𝒫≥0, with equality iff M∈U(2). 𝒫=J(σ_max²). Pauli-average law; failure for d≥3. | PROVED | Thm 1, Prop 2 | Complete. Hypotheses: M∈GL(2,ℂ), and \|det M\|=1 for (ii)–(iii). The control diag(√(3/2),√(1/2)) correctly shows the determinant hypothesis is needed. |
| 2 | Scalar damping violates P2. Bounded price-reversible evolution need not have zero price (225/32). | PROVED | Props 3, 4 | Complete. This justifies making P3 a premise. |
| 3 | exp(−J) is not Gram PSD: five-point witness at r=7/4, Q<−0.00936. | PROVED, with calculated decimals | Thm 5 | Complete. The enclosure was reworked by hand (Section 4). |
| 4 | exp(−tJ) is not Gram PSD for every t>0. | ARGUED | Abstract; §3.1; Table 4 | True, but not proved on the page. It depends on K_{iξ}(t) changing sign in ξ for every t, which is asserted without citation. |
| 5 | K_J=2xy/(x²+y²) is Gram PSD, strictly for distinct nodes, and fails the Hankel test. | PROVED | Thm 6 and following paragraph | Complete. Correctly attributed as a rescaled Cauchy matrix. |
| 6 | Two mirrors give rotation by θ(E)=2arctan(sinh(E/2)), with fine-step limit exp(−iEσ_y). | PROVED, given a `[Model input]` | Thm 7 | Complete. The Gudermannian form comes entirely from choosing d=e^{−E/2}, which the paper admits. |
| 7 | U(2) preserves t and x²+y²+z². V_z, W_z and U_disc share one spatial action but differ at 2π. | PROVED | Thm 11(i)–(iii) | Complete. |
| 8 | For a continuous lift, U(2π)=−I iff α(2π)∈2πℤ. det U=1 forces α≡0. | PROVED | Thm 11(iv) | Correct. The "iff" is immediate once U=e^{iα}R is written. The substantive part is the existence and uniqueness of α and the det=1 corollary. |
| 9 | w(r)=r² follows from unnormalized additivity without continuity. 3u²−2u³ survives on normalized ℂ². Normalized ℂ³/ℂ⁴ restores r². | PROVED from ASSUMED inputs | Thm 12, Prop 13, §6.1 item 3 | Complete. The additivity assumption carries the conclusion, and the text says the exponent 2 enters through the Euclidean norm. |
| 10 | Dephasing removes X-coherence on \|+⟩. CHSH bound 2, Tsirelson bound 2√2, attainment on \|Φ⁺⟩. | PROVED from ASSUMED state and expectation rule | Prop 14, Thm 15 | Complete and standard. Attribution is given for the CHSH results. |
| 11 | P1–P3 alone do not suffice for finite-dimensional quantum kinematics. | ARGUED | Abstract; §7.2 | Reasonable item by item, but there is no formal statement of what is not derivable. See problem 4. |
| 12 | (x,y,z) is physical space, and the −I sign is the one seen in neutron interferometry. | IDENTIFIED / ASSUMED | §§1.1, 5 | Openly assumed. The test is the fringe pattern against rotation angle in a two-path experiment. That tests the whole function α(θ), not only α(2π). |

## 3. Problems

**P0.** None found.

**1. (P1) The "all t>0" claim is tagged as proved but is not proved.**
- *Location:* `main.tex`, abstract result (1); §3.1, "Second, for *every* t>0…"; Table 4, row 3.
- *What is wrong:*
  - The abstract says "exp(−tJ) fails Gram positive-semidefiniteness for all t>0". Table 4 says "Moments and Bessel 2K_{iξ}(t) rule out all t>0" under `[Proved]`.
  - The sign change of K_{iξ}(t) for every t is only stated. No reference is given, and the numerical evidence is at t=1 only. The code also checks only t=1.
  - The other two arguments do not fill the gap. Schoenberg's theorem excludes positivity for all t simultaneously, not for each t.
  - For general t, the moments are m₂=t, m₄=3t²−t, m₆=15t³−15t²+t. The inequality m₄²≤m₂m₆ is then violated only for t<3/2.
- *Fix:* cite a theorem on the zeros of K_{iν}(x) in ν, or use this argument.
  - Suppose f_t(h)=exp(−t(cosh h−1)) were positive definite. It would be the characteristic function of a symmetric probability measure.
  - Since f_t is entire, exponential moments exist and E[e^{yX}]=exp(t(1−cos y)).
  - At y=2π this gives E[cosh 2πX]=1, so X=0 almost surely and f_t≡1. This is a contradiction for every t>0.

**2. (P1) The lift criterion is given more scope than it has.**
- *Location:* §5, "obtaining the 720° sign flip is governed sharply by the continuous-lift criterion α(2π)∈2πℤ"; §1.1, Section 5 input.
- *What is wrong:*
  - The criterion fixes U(2π)=−I and nothing else. It does not give the return U(4π)=+I.
  - Countermodel: α(θ)=θ(θ−2π)/(8π) is continuous with α(0)=α(2π)=0, so U(2π)=−I. But α(4π)=π, so U(4π)=−I.
  - It also does not fix interferometric fringes. W_z satisfies the criterion, yet ½Re tr W_z(θ)=cos θ cos(θ/2), not cos(θ/2).
  - Theorem 11(iv) itself is correct, because it claims U(4π)=+I only under det U=1.
- *Fix:* say the criterion governs the 360° sign only. State that the 720° return needs α(4π)∈2πℤ as well, and that the standard spin-½ fringe law needs α≡0 (for example from det U=1 with continuity). Add the countermodel above.

**3. (P2) "Sharp criterion" oversells an immediate restatement.**
- *Location:* Thm 11(iv), §1 item 3, §5 prose.
- *What is wrong:* since R(2π)=−I, the statement "U(2π)=−I iff e^{iα(2π)}=1" is a one-line substitution.
- *Fix:* present the unique continuous factorization as the result and the criterion as a remark.

**4. (P2) The headline insufficiency claim is not formulated.**
- *Location:* abstract, "countermodels showing that P1–P2 (and P3) alone do not suffice for finite-dimensional quantum kinematics".
- *What is wrong:*
  - No proposition defines the target or the notion of a model.
  - P1–P3 contain no readout rule, so failure to derive the Born rule is automatic.
  - The ℂ² countermodel g is excluded on the ℂ⁴ already in P1 once the same weight is used there, as the paper itself shows.
  - No countermodel is offered for the entanglement part.
  - P1 already assumes complex linearity, the Hermitian norm, and the tensor product, which are part of quantum kinematics.
- *Fix:* list the specific non-implications, each with its countermodel, and drop the general phrase.

**5. (P2) Unqualified "Zero price selects U(2)".**
- *Location:* abstract result (3); §1 item 3.
- *What is wrong:* the paper's own M_zero has zero price and is not unitary. The qualification appears in the abstract's first sentence and in Theorem 1, but not here.
- *Fix:* add "on |det M|=1".

**6. (P2) Provenance tags are used ambiguously.**
- *Location:* Thm 11(iv) heading; §4 scope paragraph.
- *What is wrong:* `[Assumed]` is attached to the heading of a proved statement, although only the determinant condition is assumed. The exact linear parametrization d=tan(π/4−E/4) is tagged `[Calculated]`, although the text gives a complete algebraic derivation.
- *Fix:* tag the hypothesis rather than the theorem, and tag the linear parametrization `[Proved]`.

**7. (P2) One symbol θ for two different angles.**
- *Location:* §4 against §5; Fig. 3(a) against Fig. 4(a).
- *What is wrong:* in §4, U=exp(−iθσ_y) rotates ℂ² by θ and space by 2θ. In §5, θ is the spatial angle. The text notes the factor of 2 only for the limit exp(−iEσ_y).
- *Fix:* use separate symbols and state the factor for finite E.

**8. (P2) Results placed or supported too lightly.**
- *Location and content:*
  - The ℂ³/ℂ⁴ uniqueness proof is an abstract-level claim but sits inside a list item. It should be a numbered proposition.
  - The expansion Q_exp(r)=−43(ln r)⁸+… is given without noting that the quadratic form is the eighth central difference of f.
  - Theorem 1 is credited to ref. [1] only in the abstract and Table 4, not at the theorem.

**9. (P2) Headings broader than their content.**
- *Location:* §6.2, "Z/X incompatibility"; Fig. 4(b), "Born rule uniqueness".
- *What is wrong:* the first is a single dephasing example, not a joint-measurability result. The second is a sweep within power laws only.
- *Fix:* rename both.

**10. (P2) Leftover internal vocabulary.**
- *Location:*
  - `engine.py`: `debit_mirror` and `credit_mirror`, described as "Backward-compatible aliases"; also `three_account_*`.
  - `main.tex` §5: "without a discrete spatial lattice", which refers to nothing in the paper.
- *Fix:* remove or rename.

**11. (P2) Limits of the automated checks.**
- *Location:* `reproduce.py`, `check_paper.py`.
- *What is wrong:*
  - The printed eigenvalue −0.003214 is compared only with the engine's own output. The independent assertion is just "< −0.001".
  - The checker does not cover the values 2/3 and 1 in Prop 2(iii), the shear price 1/2, equations (13) and (16), or the Theorem 11 matrices as printed.
  - There is no test of the kernel claim at any t≠1.
- *Fix:* add these checks, or list the omissions in the README.

## 4. What is solid

**Theorem 5, reworked by hand.**
- The weights give 70, −112, 56, −16, 2. These are the eighth-difference coefficients.
- J at r=7/4 gives 9/56, 1089/1568, 77841/43904, and 4601025/1229312, as printed.
- The cubic bases are 0.96061777… and 0.64047397…. Their fourth powers are 0.851534950… and 0.168269….
- The quartic denominators are 2.00121877… and 28.66152…, giving 0.499695… and 0.034890….
- Both Taylor inequalities point the right way, and each is used with the right sign of coefficient.
- The sum is 70 − 95.37136 + 27.9832 − 2.6912 + 0.07 = −0.00936. The proof holds.
- Direct evaluation gives Q≈−0.08007 at r=1.75, −0.0725 at 1.70, −0.0758 at 1.80, and +0.2083 at 2.0. This agrees with the trough and crossing statements.

**f⁽⁸⁾(0)=−43 and the moments (1, 2, 1).** I recomputed these from cumulants: −1+28+35−210+105=−43. They hold at t=1.

**Theorem 15(ii)–(iii), reworked.**
- M₁²=4I−2√2A₀(B₀+B₁)+{B₀,B₁} and M₂²=4I−2√2A₁(B₀−B₁)−{B₀,B₁}. They sum to 8I−2√2S.
- S|Φ⁺⟩=(2,0,0,2)ᵀ=2√2|Φ⁺⟩.
- Scope: commuting Hermitian involutions on ℂ⁴.

**Theorem 1.** The cross term equals −2|Δ|², so the identity holds exactly on |det M|=1. Part (iii) follows in both directions.

**Theorem 7.** R₂R₁ has entries 6d²−1−d⁴ and ±4d(1−d²) over (1+d²)². θ′(E)=sech(E/2) gives E−E³/24+E⁵/384. This holds for all real E, given the chosen mirrors and parametrization.

**Theorem 11(iv).** The commutant argument and path lifting are valid. Scope: continuous families on ℝ with U(0)=I.

**Theorem 12, Prop 13, and the ℂ³ route.**
- Monotonicity from nonnegativity replaces continuity correctly.
- 4617/15625, 11008/15625, 11/128, 5/32, and 13/16 are all correct.

**Other results checked and sound.**
- Prop 2, including the Pauli twirl and the 3×3 example.
- Prop 4 (225/32).
- Theorem 6 and the Hankel failure.
- Props 8, 10, 14 and 16, and Theorem 9.

**Tables and code.**
- I spot-checked Tables 1–3 by hand and found no mismatch with the text or `fixtures.json`.
- The denominator of Q_J factors as 13·1873·2657·5830337, consistent with the kernel fractions.
- The assertion count of 197 matches the code by my count.
- The hashes in `SHA256SUMS` agree with the manifest for every file common to both.

**Candour.** Section 7.2 states plainly what is not derived, and it is accurate.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Price reversibility, zero-price unitarity | 0.99 | Re-derived. |
| 2. Damping and bounded counterexamples | 0.99 | Re-derived. |
| 3. Five-point witness | 0.99 | Enclosure recomputed by hand. |
| 4. Failure for all t>0 | 0.99 true; 0.1 that the page proves it | Independent proof above; the text lacks one. |
| 5. K_J positivity, Hankel failure | 0.99 | Re-derived. |
| 6. Two-mirror angle and limit | 0.99 | Re-derived. |
| 7. U(2) action and countermodels | 0.99 | Re-derived. |
| 8. Lift theorem | 0.99 as a theorem; 0.3 for the "720° governed" prose | Explicit countermodel for the return at 4π. |
| 9. Born uniqueness and countermodel | 0.99, conditional on the assumed additivity | Re-derived. |
| 10. Dephasing, CHSH, Tsirelson | 0.99 | Re-derived; standard. |
| 11. P1–P3 insufficient | 0.9 | True in substance, loosely formulated. |
| 12. Physical identifications | Not assigned | Premises. The room contains no evidence that would test them. |

**Work as a whole: 0.93.** This is the probability that all numbered mathematical results are correct and that the abstract's mathematical statements are true. It is not a probability that the premises describe nature, nor a measure of novelty, which is modest.

## 6. What would change my mind

**Upward, to ACCEPT:**
- A proof or precise citation for the all-t kernel claim.
- Restriction of the lift criterion to the 2π sign, with the 4π return and the fringe law tied to stronger conditions.
- A precise list of non-implications replacing the general insufficiency claim.

**Downward:**
- An error in a numbered proof that I missed.
- A clean run of the package that does not reproduce the printed eigenvalues or tables.
- Evidence that ref. [1] states P1–P3 differently from this paper.
- Evidence that the five-point witness or the countermodel catalog, which the paper calls specific to itself, was already published.

## 7. Not checked

- **Code execution.** I read the code but ran nothing. Reported outputs are taken from `TESTS.txt` and `fixtures.json`. A run in the pinned environment is needed.
- **Eigenvalues −0.003214 and +0.012113.** I confirmed only that they are consistent with the Rayleigh bounds Q/70 (about −0.00114 and +0.01725). An independent diagonalization is needed.
- **2K_{4i}(1)=−0.004321.** I confirmed sign and size with a small-argument approximation (about −0.0044), not to six digits.
- **Q_exp(1.9).** I took this from the code output.
- **Refs. [1]–[3].** Their contents, their DOIs, and whether [1] contains P1–P3 and Theorem 1 cannot be determined from the room. The texts are needed.
- **Other bibliography entries.** They look consistent with standard sources, but I could not look them up.
- **Figures and typesetting.** The figure PDFs and the style file were not supplied. I judged figures only from the generating code, captions, and extracted text.
- **File hashes.** I compared listed values and did not recompute them.
- **Novelty.** A literature search is needed to assess whether the five-point witness or the catalog has appeared before.
