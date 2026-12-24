<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:42:39.110367+00:00, input_sha256=b92640b285ed222e452cbb215a19fb5562606da64aa2d4902ad3e3915fa6715a -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: N/A (pure theory)`

Every numbered theorem and proposition holds as stated. I rechecked the proofs and the main tables by hand and found no mathematical error, false hypothesis or numerical mismatch, so there is no P0. The paper establishes a set of mostly elementary or classical facts about 2×2 complex matrices, two ratio kernels, U(2) lifts, magnitude-only weights and CHSH operators, plus countermodels showing which premises are needed. It does not derive unitarity, spin-1/2, the Born rule or entanglement from price reversibility, and it says so plainly.

The most important problem is attribution. Theorem 12 is essentially Everett's published argument for the squared-amplitude measure, but the paper credits only the functional-equation literature. A second revision is needed in Section 5: two of the four lift countermodels work only because they break the rotation composition law, and the text does not disclose this.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | For M ∈ GL(2,ℂ), equal price of M and M⁻¹ ⇔ \|det M\|=1. On that locus, zero price ⇔ M ∈ U(2). | PROVED | Thm 1 | Complete. The hypothesis \|det M\|=1 is needed, as diag(√(3/2),√(1/2)) shows. Credited to [1] and to AM–GM. |
| 2 | The price equals J(σ²_max); the Pauli average multiplies; reversibility fails for d≥3. | PROVED | Prop 2 | Correct. Elementary. |
| 3 | Boundedness plus price reversibility does not force zero price. | PROVED | Prop 4 | Correct. The price 225/32 and the family G(t) both check. |
| 4 | exp(−tJ) is not Gram-PSD for any t>0. | PROVED | Thm 5(i) | Correct. Uses Bochner and analytic characteristic functions, both cited. |
| 5 | Five-point witness at t=1, r=7/4: Q < −0.00936. | PROVED | Thm 5(ii) | Correct. I recomputed all four enclosures. |
| 6 | K_J = 2xy/(x²+y²) is Gram-PSD, and strictly positive on distinct points. It fails the two-point Hankel test. | PROVED | Thm 6, §3.1 | Correct. Credited as a rescaled Cauchy matrix. |
| 7 | Two swapped reflections compose to a rotation through 2arctan(sinh(E/2)), with fine-step limit exp(−iEσ_y). | PROVED, given a model input | Thm 7 | Correct. The Gudermannian form comes entirely from choosing d=e^{−E/2}, which the paper states. |
| 8 | Continuous U(2) lifts factor uniquely as e^{iα}R_n̂. The 2π, 4π and fringe conditions are read off α. | PROVED; necessity of α≡0 for the fringe law is ARGUED | Thm 11 and following text | True. The fringe-law necessity is asserted from an example (Problem 3). Scope note in Problem 2. |
| 9 | Unnormalized orthogonal additivity forces w=r². Normalized ℂ² does not; normalized d≥3 does. | PROVED from an ASSUMED additivity rule | Thm 12, Props 13–14 | Correct. The assumption carries the conclusion, since the square enters through √(x²+y²). The text admits this. |
| 10 | CHSH ≤ 2 classically, ≤ 2√2 for commuting involutions on ℂ⁴, attained on \|Φ⁺⟩. | PROVED, with state and expectation rule ASSUMED | Thm 16 | Correct and standard. Properly cited. |
| 11 | (x,y,z) is physical space, so the lift phase is a spinor phase. | IDENTIFIED | §5 | Openly tagged `[Assumed]`. Supported only by the standard spinor map. Tested by interference against an unrotated reference path, as in the cited neutron 4π experiments. |
| 12 | Isolated steps preserve the reference norm (P3). | ASSUMED | §1.1 | Openly admitted. Claim 3 shows why P1–P2 plus boundedness cannot replace it. |

## 3. Problems

### P0

None found.

### P1

**1. Theorem 12 lacks its standard physics attribution.**
- **Location:** `main.tex`, §6.1, Theorem 12 and Table 4.
- **Problem:** Everett's relative-state paper (Rev. Mod. Phys. 29, 454) takes a positive measure that depends only on amplitude magnitude. It requires additivity over orthogonal components of an unnormalized sum, substitutes g(x)=m(√x), and concludes that m is proportional to the squared amplitude. Theorem 12 has the same hypotheses, substitution and conclusion. The paper credits only Darboux and Aczél, yet §1 says "classical theorems are cited explicitly wherever they enter." The abstract does not list Theorem 12 among the results "specific to this paper", so this is an omission rather than a novelty claim. The Everett comparison is from my own knowledge, not from the room.
- **Fix:** Cite Everett at Theorem 12 and in Table 4. State that the theorem is his argument with the monotonicity step written out.

**2. Two lift countermodels depend on dropping the composition law, and this is not disclosed.**
- **Location:** `main.tex`, abstract; Theorem 11(iii)(c),(d); the "Phase conditions" paragraph.
- **Problem:** V_z and W_z satisfy U(θ₁)U(θ₂)=U(θ₁+θ₂). U_disc and Y_z do not. If the composition law is imposed, both gaps close:
  - *Continuity becomes unnecessary when det U=1.* Write U=χR_n̂ with χ=±1. Then χ is a homomorphism on ℝ, so χ(θ)=χ(θ/2)²=1.
  - *The 720° return follows from the 360° sign.* U(4π)=U(2π)²=+I whenever U(2π)=−I. By contrast, Y_z(2π)²=+I while Y_z(4π)=−I.

  The theorem is correct as stated for arbitrary families. However, P3 already composes consecutive exchanges by matrix multiplication, so a reader will naturally assume the group law. The broader statement that zero price does not fix the 720° return does survive: α(θ)=θ/4 is a one-parameter group with U(4π)=−I.
- **Fix:** Add a sentence saying that U_disc and Y_z are not one-parameter groups, and state the result under the group law. Also change "additionally requires": U(4π)=+I holds iff α(4π)∈2πℤ, whatever happens at 2π. V_z returns at both angles.

### P2

**3. The necessity of α≡0 for the fringe law is not proved.**
- **Location:** §5, item (c), and the abstract ("needs α≡0").
- **Problem:** The text says this is "demonstrated by W_z". One failing example does not prove necessity.
- **Fix:** Add the short argument. Since cos α(θ)cos(θ/2)=cos(θ/2), α∈2πℤ except possibly at odd multiples of π. Continuity and α(0)=0 then give α≡0. Also say that ½Re tr U is the unpolarized-input fringe term; it is currently undefined.

**4. "Verifies" overstates some checks in `check_paper.py`.**
- **Location:** "Reproducing the calculations" in `main.tex`; `check_paper.py`, blocks for `eq:U-alg`, `eq:theta-taylor` and Theorem 11.
- **Problem:** These blocks only test that fixed LaTeX strings are present. The formulas for c(d) and s(d) in (13) are never evaluated in `engine.py`, which compares R₂R₁ with a rotation through the Gudermannian angle. The stated return values of V_z, W_z, U_disc and Y_z are tested in the engine but not compared with the manuscript. I rate this P2 because I confirmed the formulas by hand.
- **Fix:** Evaluate (13) against `mirror_two(d) @ mirror_one(d)`, and describe the remaining checks as text-presence checks.

**5. The angle notation in the exported data conflicts with the paper.**
- **Location:** `reproduce.py` (`table_two_mirror_turning.csv` columns `theta_rad`, `cos_theta`, `sin_theta`); `engine.py` and `fixtures.json` (`theta_full_angle`).
- **Problem:** The paper reserves θ for the spatial angle, θ=2φ_{ℂ²}. The code uses "theta" for the ℂ² angle. A reader of the CSV could be wrong by a factor of two.
- **Fix:** Rename these fields to `varphi`.

**6. Premise scoping is loose.**
- **Location:** §1.1 and Table 4.
- **Problem:** "P3 already implies Premise P2" holds only for isolated steps. P2 governs every admissible exchange, including boosts that P3 does not cover. Also, "Every analytical theorem below follows from linear algebra, real analysis, and the core premises P1–P3" is inaccurate: Theorems 5 and 6 use none of the premises, and Theorem 5(i) uses complex analysis and probability.
- **Fix:** Restrict both sentences.

**7. Provenance tags overlap.**
- **Location:** §1, Theorem 16 and Table 4.
- **Problem:** `[Derived bound]` covers both "derived mathematical or cited literature bounds". Theorem 16 is fully proved on the page but is never tagged `[Proved]`, and part (iii) has no tag.
- **Fix:** Tag Theorem 16 `[Proved]` and add "classical" with the citations.

**8. Theorem 5(i) could note its classical context.**
- **Location:** §3.1.
- **Problem:** The Fourier transform of exp(−t cosh h) is 2K_{iξ}(t), whose oscillation in ξ is classical. The paper gives only the t=1 sign change. The step from real weights to Bochner's complex weights is also unstated; it follows by splitting real and imaginary parts.
- **Fix:** Add one sentence for each.

**9. Wording and packaging.**
- The §5 title and Table 4 refer to a "720-degree sign". The sign change is at 360°; 720° is the return.
- `README.md` contains raw `\eqref{eq:U-alg}` and `\eqref{eq:theta-taylor}`, which will not render.
- The `check_paper.py` module docstring contains unescaped `\ge` and `\le`, which trigger invalid-escape warnings on recent Python versions.
- Some comments are stale: `reproduce.py` says "BOTH U(2) counterexamples (V_z and W_z)" and `engine.py` says "all three lift counterexamples". There are four.
- No Python version is given alongside the pinned packages.
- "Comparison faces" (code) and `prop:three-faces` (LaTeX label) are leftover internal names.
- The abstract is too dense to serve as a summary.

## 4. What is solid

All checks below were done by hand; I did not run the code.

**Reworked in full: Theorem 5(ii).**
1. The autocorrelation of c=(1,−4,6,−4,1) gives coefficients 70, −112, 56, −16, 2.
2. J(r^m) at r=7/4 gives 9/56, 1089/1568, 77841/43904 and 4601025/1229312. All match.
3. The cubic bases are 0.9606177772 and 0.6404739723. Their fourth powers are 0.8515349502 and 0.1682697084.
4. The reciprocal quartic bounds are 0.499695493 and 0.034889979.
5. The inequality directions match the coefficient signs, and both Taylor inequalities are derived correctly.
6. 70 − 95.37136 + 27.9832 − 2.6912 + 0.07 = −0.00936.

The result holds. Direct evaluation gives Q=−0.0800746. Reducing the Gram matrix to its 3×3 symmetric sector gives an eigenvalue of about −0.003214, matching the reported minimum.

**Reworked in full: Theorem 5(i).**
1. If f_t were positive definite, it would be the characteristic function of a symmetric X.
2. f_t is entire, so all exponential moments exist and E[e^{yX}]=exp(t(1−cos y)).
3. At y=2π this equals 1, so E[cosh(2πX)]=1 and X=0 almost surely.
4. Then f_t≡1, a contradiction.

This holds for every t>0.

**Reworked in full: Theorem 11(iv).** Substituting H′=RHR† shows that Q=UR† commutes with every Hermitian matrix, so Q is a unit scalar. Path lifting gives a unique continuous α with α(0)=0. With det U=1, α takes values in πℤ, so it is zero. This holds for continuous families with U(0)=I.

**Also checked and correct:**
- **Theorem 1:** the sum-of-squares expansion and both directions of (iii).
- **Proposition 2:** the Pauli identity, and the prices 2/3 and 1.
- **Proposition 4:** both parts.
- **§3.1:** the moments t, 3t²−t and 15t³−15t²+t; the gap 3t³(3−2t); f⁽⁸⁾(0)=−43; the sign change between r=1.9 and r=2.0; the trough near 7/4; the Hankel value −0.154172.
- **Theorem 6:** the integral identity and strict positivity. The K_J fractions and Q_J=1.207224 in Table 1 agree.
- **Theorem 7:** the matrix product, the angle, the series through E⁵/384 and the N⁻² limit. The N=256 deficit is 6.36×10⁻⁷.
- **Theorem 12, Propositions 13 and 14:** complete, with no continuity assumption. All fractions agree.
- **Theorem 16:** the operator identity, both signs of the bound, and attainment.
- **Table 3:** the entries I recomputed in each column agree.
- **Package consistency:** the listed hashes agree between the manifest and `SHA256SUMS` for every supplied companion file.

The section on what the paper does not prove is accurate and matches the theorems.

## 5. Confidence

| # | Probability true as stated | Reason |
|---|---|---|
| 1 | 0.99 | Short algebra, rechecked. |
| 2 | 0.99 | Direct computation. |
| 3 | 0.99 | Explicit matrices. |
| 4 | 0.98 | Short argument from standard cited theorems. |
| 5 | 0.99 | Enclosures recomputed independently. |
| 6 | 0.99 | One-line integral identity. |
| 7 | 0.99 | Direct matrix product and series. |
| 8 | 0.98 | Factorization proved; I supplied the missing fringe-law step. |
| 9 | 0.99 | Complete elementary proofs, conditional on assumed additivity. |
| 10 | 0.99 | Standard, rechecked. |
| 11 | 0.97 as a standard identification | Not derived here; the evidence is in cited experiments I could not consult. |
| 12 | Not scored | A premise, not a result. |

**Work as a whole: 0.95.** This is the probability that every numbered theorem, proposition and printed numerical value is correct as stated under its listed hypotheses. It does not score novelty, physical significance or the underlying Exchange Physics program.

## 6. What would change my mind

**Towards a lower verdict:**
- A counterexample to any numbered statement, or a clean run whose outputs differ from the printed tables.
- Evidence that Theorem 1 or the premises are stated differently in [1] than they are here.
- A revision that presents Theorem 12, the double cover or the Tsirelson bound as new, or that drops the `[Assumed]` tags on additivity, spatial identification or P3.

**Towards a higher verdict:**
- Fixing the Everett attribution and adding the group-law statement would remove both P1 items.
- A derivation of P3, of the phase condition, or of additivity from weaker independent premises would raise the paper's significance. At present it catalogues what must be assumed.

## 7. Not checked

- **Execution.** I ran nothing. The 213 passing assertions are a shipped log. I would need a clean environment with the pinned packages.
- **Values taken from the log.** I did not independently compute 2K_{4i}(1), the 9×9 Gram eigenvalues, the minimum eigenvalue of G_J, or the randomized-suite results. I would need arbitrary-precision software.
- **Files not in the room.** These include `outputs/results.json`, the CSV tables and the figure PDFs. I saw only the figure code and extracted text, so I could not inspect the rendered figures or confirm those hashes.
- **Reference [1].** The premises and Theorem 1 are credited to it, and I could not read it. References [2] and [3] are in the same position.
- **Citations.** The classical references look right from memory. I did not resolve any DOI or confirm the Lukacs theorem number.
- **Novelty.** I could not search the literature for the five-point witness or for earlier catalogues of this kind.
