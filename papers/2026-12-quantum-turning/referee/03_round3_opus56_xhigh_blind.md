<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:09:38.159515+00:00, input_sha256=5a9063d7bd6956c7ef525586e8ee045dd635cb56665dafd5b7608d6f68de4e39 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

The numbered theorems and propositions are elementary finite-dimensional linear algebra and real analysis. I found no false displayed equation, no wrong table entry and no stop-ship (P0) error. The paper establishes a set of correct identities, explicit constructions and countermodels. Unitarity, the phase convention, the additivity behind the Born rule, the entangled state and the C⁴ expectation rule are all put in by hand, and the body mostly says so.

The paper does not establish that its premises are "exact" or "required". No theorem shows the list to be complete, minimal or necessary, and the body itself shows several items are replaceable. That mismatch between framing and proofs is the most important problem. The main mathematical gap is that "sufficiency of det U = 1" for the 720° sign flip fails unless the family is assumed continuous (or a one-parameter group), and this is never stated. Most of the content is textbook material, so the novelty claim should be narrowed.

## 2. Claims

| # | Claim (my words) | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | For M ∈ GL(2,C), P(M⁻¹)=P(M) iff \|det M\|=1. On that locus P ≥ 0, with P=0 iff M is unitary. | PROVED | Thm 1 | Complete. Hypotheses are invertibility and, for (ii)–(iii), \|det M\|=1. The control diag(√(3/2),√(1/2)) correctly shows the determinant hypothesis is needed. It is the AM–GM inequality on squared singular values. |
| 2 | The price equals J(σ_max²). A Pauli average multiplies 1+P. Price reversibility fails for d ≥ 3 at unit determinant. | PROVED | Prop 2 | Correct. Uniqueness of x is asserted but not argued. |
| 3 | Bounded price-reversible dynamics need not have zero price. | PROVED | Prop 4 | Correct: 225/32 and (225/32)sin²t. |
| 4 | Isolated evolution is unitary. | ASSUMED | P3 | Admitted openly. P3 is unitarity, and the price functional does no further work in Sections 4–6. |
| 5 | exp(−J(x/y)) is not Gram positive-semidefinite. | PROVED | Thm 5 | Correct at unit coefficient, with a valid rational enclosure. |
| 6 | 2xy/(x²+y²) is Gram positive-semidefinite, and strictly so on distinct points. It fails a Hankel test. | PROVED | Thm 6, §3.1 | Correct and classical (Cauchy matrix / sech). |
| 7 | Two reflections compose to a rotation by 2arctan(sinh(E/2)). N fine steps converge to exp(−iEσ_y). | PROVED, given a chosen parametrization | Thm 7 | Correct. The Gudermannian form comes entirely from choosing d=e^{−E/2}, which is admitted. |
| 8 | Zero price gives U(2), not SU(2), and det U=1 is not necessary for the sign flip. | PROVED | Thm 11(i)–(iii) | Correct. V_z and W_z are valid controls. |
| 9 | det U=1 is sufficient for the 720° sign flip. | PROVED only for the displayed family R_n(θ); the general claim is ARGUED | Thm 11(iv), abstract, Table 4 | Needs continuity and U(0)=I, which are not stated. See Problem 2. |
| 10 | Nonnegative, normalized, unnormalized-additive w must be r². On normalized pairs alone 3u²−2u³ survives. Normalized C⁴ restores uniqueness. | PROVED from an ASSUMED additivity | Thm 12, Prop 13, §6.1 item 3 | Correct. The additivity assumption carries the conclusion, and the exponent 2 enters through √(x²+y²). |
| 11 | The CHSH bound is 2 classically and 2√2 for commuting involutions. The latter is attained on \|Φ⁺⟩. | PROVED; state and expectation rule ASSUMED | Thm 15 | Correct, standard and cited. |
| 12 | The complex pair is a physical spin-1/2, (x,y,z) is physical space, and w is a measurement probability. | IDENTIFIED | §5, §6 | Supported by the standard spinor map and by citations to 4π neutron interferometry. Those experiments test the 4π sign of spin-1/2. They do not test "exchange price", for which the paper offers no distinguishing observation. |

## 3. Problems

I found no P0 defects.

**P1-1. The title and abstract claim more than is proved.** (`main.tex`, title and abstract)
- The title promises "Required Premises". The abstract says "we determine the exact obstructions, explicit constructions, and additional premises that separate reversible complex pairs from finite-dimensional quantum kinematics."
- The body says otherwise:
  - Theorem 11(iii): "det U=1 is not necessary."
  - §6.1: "Several distinct extra operational inputs restore uniqueness, among them…"
  - §4: the mirrors and Gudermannian form are "not consequences forced by P1–P3."
- No theorem states that P1–P3 plus a given list yields finite-dimensional quantum kinematics, or that each item is independent of the others.
- *Fix:* replace "Required" with "Additional" or "Sufficient". Replace "determine the exact … premises that separate" with wording such as "exhibit sufficient extra premises, and countermodels showing P1–P2 (and P3) alone do not suffice."

**P1-2. "Sufficiency of det U=1" lacks a continuity hypothesis.** (Theorem 11(iv), abstract, §1 item 3, Table 4)
- Both +I and −I have determinant 1, and both act trivially on H. Unit determinant alone therefore cannot fix the sign at 360°.
- Explicit countermodel: let U(θ)=R_z(θ mod 2π), with representatives in [0,2π). It has zero price and det U=1 for every θ, and it induces exactly the rotation (20). Yet U(2π)=+I.
- The proof only evaluates the specific family R_n(θ). The parenthetical "equivalently a traceless generator" hints at a one-parameter group, but this is never made a hypothesis.
- I rate this P1 rather than P0 because the displayed statements about R_n(θ) are true and the repair is short.
- *Fix:* assume θ↦U(θ) is continuous with U(0)=I. Then U(θ)=ε(θ)R_n(θ) with ε continuous in {±1}, so ε≡1 and U(2π)=−I. The sharp version is also available. Every continuous lift is e^{iα(θ)}R_n(θ) with α(0)=0, and it flips sign at 2π iff α(2π)∈2πZ. That is a necessary and sufficient condition, which the paper currently lacks.

**P1-3. The list of inputs is incomplete, and one summary sentence is wrong.** (§1.1, §5, §6.1)
- §1.1 says "Every analytical theorem below follows from linear algebra, real analysis, and the following three premises." This is false for Theorems 11(iv), 12 and 15, which need further inputs. The same subsection later lists those inputs.
- Two inputs are missing from that later list:
  - (a) The identification of the coordinates (x,y,z) of H with physical space. This is needed before "spin-1/2" and the neutron experiments are relevant.
  - (b) The magnitude-only, basis-independent form w(r) of the readout weight. In Theorem 12 only hypothesis (iii) carries an `[Assumed]` tag.
- The paper should also say plainly that the exponent 2 enters through the Euclidean norm in (21).
- *Fix:* correct the sentence and add both inputs to the list and to Table 4.

**P1-4. The novelty statement and attribution need correction.** (abstract, §2, §3.1, Table 4)
- The abstract lists as "Specific to this paper" the reciprocal kernel K_J and the two-mirror construction. The body describes the first as "a diagonal rescaling of a classical Cauchy matrix" and the second as "applying the classical planar fact".
- The abstract credits the SL(2,C)–Lorentz action to the author's own preprint ("as established in [1]"). This is textbook material. Section 1 cites Penrose–Rindler for it; the abstract does not.
- Theorem 1 is credited only to [1], without noting that it is AM–GM on singular values.
- Theorem 5 omits a classical and stronger route. The Fourier transform of e^{−t cosh u} is 2K_{iξ}(t), the modified Bessel function of imaginary order, which changes sign in ξ. By Bochner's theorem, positivity therefore fails for every t>0, not only t=1.
- The paper's own remark that Q_exp(r) = −43(ln r)⁸+… is already a complete proof of failure. The five-point enclosure adds an explicit witness, not the qualitative fact.
- *Fix:* claim the explicit rational witness as the specific contribution, and credit the rest.

**P2-1. The mirrors conflict with the later phase-fixing condition.** (§4 versus §5)
- R₁ and R₂ have determinant −1, so imposing det U=1 on every elementary exchange excludes them.
- Rephasing both by i gives (iR₂)(iR₁)=−U(d), which changes the very sign at issue. The paper should say whether det U=1 applies to elementary steps or only to composed rotations.

**P2-2. Small omissions in proofs.**
- Prop 2(i): uniqueness of x needs the remark that J is strictly increasing on [1,∞).
- Theorem 11(i): preservation of Hermiticity is claimed but not mentioned in the proof.
- §6.1 item 3: the last step, "nonnegativity forces g(u)=u", is asserted on [0,1], whereas Theorem 12 is stated on [0,∞). The same argument works but should be said. C³ already suffices.
- §3.1: "ψ(h)=O(h²)" should say as |h|→∞, for continuous ψ.

**P2-3. Provenance tags.**
- The manuscript uses five tags but defines none of them as a set. The legend exists only in `README.md` and the code.
- The last row of Table 4 pools three results under three tags, so the reader cannot tell which tag applies to which result.
- Universal statements appear under `[Calculated]`. Examples are "for every p≠2" (Fig. 4) and "vanishing uniquely at p=2" (Table 3). These are true because x^p+y^p is strictly monotone in p for x,y∈(0,1), not because of a sweep. The one-line argument should be added.

**P2-4. Test documentation overstates coverage.** (`tests/test_adversarial.py`)
- The module docstring says the suite reverses Taylor directions "for k_1..k_4", corrupts "u_1..u_4", and corrupts 5/32. The code mutates only k₁, k₂ and u₂, and never mutates 5/32. The README describes this more accurately.

**P2-5. Limits of the checker and tests.**
- `check_paper.py` does not check −43, the r=1.9/2.0 bracket, or 6.36×10⁻⁷, although all three appear in the manuscript.
- Nothing tests the C⁴ Born route or the alternative parametrizations in §4.
- 72 of the 187 assertions are the same nine two-mirror identities at eight values of E.

**P2-6. The fixture test is brittle.**
- `test_01` requires exact equality of floating-point fixtures, including residuals of order 1e−16 and LAPACK outputs. It may fail on another platform with no real defect. A tolerance should be used.
- `scipy` is pinned in `requirements.txt` but never imported in the supplied code.

**P2-7. Wording and jargon.**
- "Accounts", "debit/credit mirror", "comparison faces" and "freeze" are undefined or decorative.
- The "four Pauli half-turns" include the identity, which is not a half-turn.
- The PDF metadata says "Gudermannian phase law", while the text says the Gudermannian form is only a coordinate choice.
- Code leakage includes "House palette matching Recognition Physics papers", "break-it sweep" and `chsh_classical_wall`.
- The abstract is too dense to serve as a summary.

**P2-8. Proposition 16(i) is not about real scalars.**
- Conservation of a+b under (a+x, b−x) holds equally over C. It does not illustrate what is lost by dropping complex entries and could be deleted.

## 4. What is solid

**Reworked: Theorem 1.** The cross terms of the two squares are −2Re(Δ̄m₀₀m₁₁) and +2Re(Δ̄m₀₁m₁₀). They sum to −2|Δ|²=−2, so the right side is ½(‖M‖_F²−2)=P(M). If both squares vanish, then |m₁₀|²+|m₁₁|²=1. The off-diagonal entry of M†M is −|Δ|²m₁₁m̄₁₀+m̄₁₀m₁₁=0. The theorem holds for all M∈GL(2,C) under its stated hypotheses.

**Reworked: Theorem 5.**
- The lag weights are 70, −112, 56, −16, 2, and they sum to 0.
- All four fractions check: 9/56, 1089/1568, 77841/43904, 4601025/1229312.
- By hand, the cubic bases are 0.960617777 and 0.64047397, and their fourth powers are 0.85153495 and 0.1682697. The quartic denominators are 2.0012188 and 28.661525, with inverses 0.4996955 and 0.03488998.
- The final arithmetic is 70−95.37136+27.9832−2.6912+0.07=−0.00936. Using the listed K_exp values gives Q_exp=−0.0800746.

**Independent check of Theorem 5.** Suppose f(h)=exp(1−cosh h) were positive-definite. It would be the characteristic function of a probability measure with even moments m₂=1, m₄=2, m₆=1. This violates m₄²≤m₂m₆. The coefficient f⁽⁸⁾(0)=−1+63−210+105=−43 is also right.

**Trough location.** I get Q_exp ≈ −0.0725 at r=1.7 and −0.0758 at r=1.8. "Near r=7/4" is therefore accurate.

**Reworked: Theorem 7.** Direct multiplication gives diagonal entries 4d²−(1−d²)² and off-diagonal entries ∓4d(1−d²), over (1+d²)². The series E−E³/24+E⁵/384 and the 1/(24N²) deficit are correct. The alternative d=tan(π/4−E/4) does give θ=E.

**Also checked and sound, within their stated hypotheses:**
- Prop 2, including the 2/d versus 3/d extension.
- Prop 3 and Prop 4.
- Theorem 6, including strict positivity, the Fourier transform π sech(πξ/2) and the Hankel value −0.154172.
- Props 8 and 10, Theorem 9, and Theorem 11(i)–(iii).
- Theorem 12, whose monotonicity-plus-rationals argument is complete and needs no continuity.
- Prop 13, all fractions.
- The C⁴ route, Prop 14 and Prop 16(ii).
- Theorem 15: the sum-of-squares identity is exact, and S|Φ⁺⟩=2√2|Φ⁺⟩.

**Tables and code.** I recomputed the K_J fractions and Q_J ≈ 1.2072238 in Table 1. I also checked representative entries of Tables 2 and 3. All printed Table 1–3 values that I compared agree with `fixtures.json`. The stated totals of 187 assertions and 67 fixtures match a count from the source. The hash strings in `SHA256SUMS` match the manifest for every file supplied.

**Disclosure.** The section on what the paper does not prove is candid and mostly accurate.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Price reversibility and unitarity (Thm 1) | 0.995 | Reworked fully. |
| 2. Singular-value cost, Pauli average, d≥3 failure | 0.99 | Reworked; only a one-line uniqueness remark is missing. |
| 3. Bounded non-unitary counterexamples | 0.995 | Direct computation. |
| 4. P3 (isolated evolution is unitary) | Not rated | A premise; the texts do not test it. |
| 5. exp(−J) not Gram PSD | 0.995 | Enclosure reworked, plus an independent moment proof. |
| 6. K_J Gram PSD | 0.995 | Explicit integral of a square; classical. |
| 7. Two-mirror rotation and limit | 0.995 | Reworked; true as a parametrized identity. |
| 8. U(2) versus SU(2), non-necessity of det U=1 | 0.99 | Explicit controls verified. |
| 9. det U=1 sufficient for the sign flip | 0.3 literally; 0.99 with continuity and U(0)=I | An explicit discontinuous countermodel exists; how one reads "sufficient" matters. |
| 10. Born uniqueness, countermodel and C⁴ route | 0.99 | Reworked; conditional on assumed additivity. |
| 11. CHSH 2, Tsirelson 2√2, attainment | 0.995 | Standard and reworked. |
| 12. Physical identification (spin-1/2, space, probability) | Not rated | Standard as quantum mechanics; the texts give no test specific to this framework. |
| Framing: "the exact … premises that separate" pairs from quantum kinematics | 0.1 | No completeness or necessity theorem, and the body shows alternatives. |

**Work as a whole: 0.96.** This is my probability that no numbered theorem, proposition or Table 1–3 entry contains an error that would change its displayed conclusion, reading Theorem 11(iv) as its displayed statements about R_n(θ). It is not a probability that the physical premises are true, nor a rating of novelty.

## 6. What would change my mind

**Upward, to plain ACCEPT:**
- Retitling, and restating the abstract in terms of sufficient premises and countermodels.
- Adding the continuity hypothesis with its short proof, or better the necessary and sufficient condition α(2π)∈2πZ.
- Completing the input list and correcting the novelty and attribution statements.
- For a stronger paper: a theorem that a stated list of premises yields finite-dimensional quantum kinematics, with a countermodel for each omitted premise. Alternatively, a consequence of the price functional that standard quantum mechanics does not already contain.

**Downward:**
- A numerical disagreement on actually running the package, especially in the exact rational values.
- Evidence that the rational five-point witness, the one clearly specific item, was already published.
- A revision that presents unitarity, spin-1/2 or the Born rule as derived from price reversibility.

## 7. Not checked

- **Code execution.** I read the code but ran nothing. Checking the PASS lines, fixtures, eigenvalues (−0.003214 and +0.012113), the Laplace quadrature and the checker's behaviour would need the pinned environment. The printed eigenvalues are consistent with the Rayleigh bounds Q/70.
- **Hashes.** I compared strings only. Recomputing them needs the files.
- **Figures.** Only extracted text was available, not the PDF graphics. `outputs/results.json` and the CSV tables were also absent.
- **LaTeX build.** The `recognitionphysics-paper` style file is not supplied.
- **The exact fraction for Q_J.** I confirmed its decimal value and that its denominator is consistent with the summands to leading digits. I did not verify every digit of the numerator.
- **References [1]–[3].** I could not verify that these self-cited works exist, or what they contain. No theorem here depends on them, since the needed facts are reproved or standard. I would need the texts to judge the attributions to them.
- **Other bibliography entries.** Volumes, pages and DOIs look consistent with my recollection but were not checked against sources.
- **Novelty.** A literature search would be needed to settle whether the five-point witness is new.
