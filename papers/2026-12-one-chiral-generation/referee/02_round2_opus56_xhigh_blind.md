<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:01:05.290411+00:00, input_sha256=b85780a851c89de962d707e7cc8763dbdc58ab614e72e8c713b9a8ee4954f4cc -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: SALVAGEABLE COMPONENT`

Every numbered theorem and proposition holds under the hypotheses written in its own statement. I reworked the anomaly sums, the count-linear uniqueness polynomials, the Gaussian-integer shell counts, the gap at 𝒫 = 3, and the lepton-ratio arithmetic by hand and found no numerical or table mismatch. Most of the physics content is textbook (one Standard Model generation as the 16 of Spin(10), its anomaly cancellation, and free Yukawa matrices), and the paper largely says so.

Several statements surrounding the theorems are false as written. The most important is the claim that premises A1–A4 alone fix λ_c/λ_w = 2/3 and cancel the anomalies. They leave λ_c free, and the paper's own Table 3 contains rows that satisfy A1–A4 and fail to cancel. The abstract also calls the empty gap at 𝒫 = 3 "specific to SL(2, ℤ[i])", which is false because SL(2, ℤ) is a subgroup and inherits it. Nothing about the origin of the switches, the number of generations, or any mass is established, and the paper mostly admits this.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The 16 even-parity five-bit states carry the multiplets and charges of one generation plus ν_R^c | PROVED as combinatorics; IDENTIFIED as matter | Thm 1, Table 2 | Correct given A1–A3, the representation map A2, and eq. (3) with λ_c = 1/3. A2 carries the identification with quarks and leptons, and this is admitted. Measured charges support it. Evidence for or against a sterile ν_R would test the 16th slot. |
| 2 | E₁₆ is the weight basis of the half-spin 16 of Spin(10) | ARGUED, with citations | §2 | Valid and standard. Honestly attributed. |
| 3 | All five perturbative anomaly sums vanish | PROVED | Thm 2 | Correct for eq. (3). It does not follow from A1–A4 alone (Problem 1). |
| 4 | λ_c/λ_w = 2/3 is the unique cancelling ratio in the zero-offset count-linear family | PROVED | Thm 3(a), Prop 4 | Correct and complete. The zero-offset hypothesis is essential, and the paper says so. |
| 5 | Deletion, swap, and non-parity residuals, including counterexamples to "anomalies force even parity" | PROVED | Thm 3(b),(c), Table 3 | All values correct. One Witten-parity fact is omitted (Problem 10). |
| 6 | Bare masses are forbidden for 15 slots; color locks triplet masses | PROVED (enumeration, or hypercharge alone); color locking ARGUED | §4 | Correct. Locking assumes unbroken SU(3)_c, which is stated in the text but not listed in Table 1. |
| 7 | Mass Wall: anomalies and Witten parity hold for every N_g and all Yukawa and Majorana matrices | PROVED | Thm 5 | Correct but nearly immediate, since anomalies do not depend on couplings. Replication in N_g identical copies is assumed. |
| 8 | Charges and anomalies fix no N_g, mass scale, mass ratio, or mixing parameter | ARGUED | Cor 6 | Valid for quarks and charged leptons through the SVD paragraph. The neutrino part is loosely stated (Problem 6). No proof is given. |
| 9 | Non-unitary unimodular Gaussian matrices have 𝒫 ≥ 1/2, attained with σ_max = φ | PROVED | Thm 7 | Correct and elementary. A6 is assumed explicitly. |
| 10 | No unimodular Gaussian matrix has 𝒫 = 3 | PROVED | Prop 8 | Correct. The added claim that this is "specific to SL(2, ℤ[i])" is false (Problem 2). |
| 11 | Charged-lepton ratios are not integer powers of φ | PROVED given the quoted PDG inputs | Thm 9, Table 5 | Arithmetic correct. The stated motivation for the ansatz fails (Problem 3). |
| 12 | Standard running cannot rescue φ⁶ | Threshold PROVED; physical conclusion ARGUED from one-loop estimates | Prop 10 and following text | The threshold is correct and the conclusion is reasonable for the Standard Model. "Order of magnitude" is overstated (Problem 7). |

## 3. Problems

**Problem 1 (P0). Premises A1–A4 do not fix λ_c.**
- *Location:* `main.tex`, §6 first paragraph and item 4; Table 1 caption.
- *What is wrong:* A4 fixes the form Y = λ_w n_w − λ_c n_c and sets λ_w = 1/2. It never sets λ_c.
  - §6 says that "under the explicit premises A1–A4" the switches "reproduce the complete charge table … and cancel all five perturbative anomalies identically". It also says "premises A1–A4 fix 6Y ∈ ℤ and λ_c/λ_w = 2/3".
  - Both statements are false. The Table 3 row λ_c/λ_w = 1/2 with λ_w = 1/2 satisfies A1–A4 and gives ΣY = +2.
  - The value λ_c = 1/3 enters by hand just before eq. (3). It is then either an unlisted premise or an output of requiring anomaly cancellation. Cancellation cannot be both the condition that selects λ_c and an independent result of the premises.
  - The Table 1 caption, "All theorems … are exact mathematical consequences of the listed premises", therefore fails for Theorems 1 and 2.
- *Fix:* Add either "λ_c = 1/3" or "perturbative anomaly cancellation is imposed" as a listed premise, and rewrite §6 to match.

**Problem 2 (P0). The 𝒫 = 3 gap is not specific to SL(2, ℤ[i]).**
- *Location:* abstract; §1 item 4; §5.1 ("What is specific to SL(2, ℤ[i]) …"); Table 5's predecessor, the Gaussian spectrum table (Table 4), caption.
- *What is wrong:* ℤ ⊂ ℤ[i], so Proposition 8 immediately gives the same gap over ℤ.
  - The companion records this. Fixture F53 has `sl2_Z_count: 0` at ‖M‖² = 8.
  - The gap also holds over the Eisenstein integers by my own case check. The norms available up to 8 are 0, 1, 3, 4, 7.
    - If an entry vanishes, a norm-6 entry would be needed, and none exists.
    - The only all-nonzero pattern is {3,3,1,1}. It gives |det| ≥ 2 when the 3s share a diagonal. Otherwise det is divisible by √−3.
  - The gap does fail in some rings. Over ℤ[√−2], the matrix (1, 2+√−2; 0, 1) has determinant 1 and squared norm 8.
- *Fix:* Say the gap is ring-dependent: it holds over ℤ and ℤ[i] and fails over ℤ[√−2]. Only the shell counts are specific to ℤ[i].

**Problem 3 (P1). Repeated minimal shears do not generate a φⁿ ladder.**
- *Location:* §5.2, first sentence.
- *What is wrong:* The text motivates the ansatz by "whether repeated minimal shears set charged-lepton mass ratios" at φⁿ. But Sⁿ = (1, n; 0, 1), whose largest singular value grows roughly like n. The paper's own table lists S² with σ_max = 1 + √2, not φ². Powers φⁿ arise from alternating products S S† S ⋯.
- *Fix:* State the alternating construction, or present the ladder as a stand-alone ansatz with no derivation from Theorem 7. Cite a proponent if one exists.

**Problem 4 (P1). False description of φ in the §5 introduction.**
- *Location:* §5, first paragraph: φ "appears naturally as the minimal nonzero singular value".
- *What is wrong:* S has singular values φ and φ⁻¹, so φ is its larger one. Over all unimodular Gaussian matrices the nonzero singular values have no positive minimum. The correct statement is that φ is the smallest σ_max exceeding 1. I grade this P1 because eq. (11) and the abstract state it correctly.
- *Fix:* Replace the phrase.

**Problem 5 (P1). Free-multiplet solution set misdescribed.**
- *Location:* §3, paragraph after Proposition 4: "Besides the s = ±t plane of (7) … an extra non-linear q = 0 branch".
- *What is wrong:* Matching eq. (7) to the parametrization gives t = −λ_w and s = +λ_w, so eq. (7) is only the plane s = −t. The plane s = +t is separate and lies outside the count-linear family. It is the relabelling u^c ↔ d^c. Also, q = 0 is itself a plane, so "non-linear" is wrong. The solution set is three planes. I grade this P1 because the statement is right up to relabelling and no theorem uses it.
- *Fix:* State the three planes and the relabelling symmetry.

**Problem 6 (P1). The neutrino mixing statement is not correct in general.**
- *Location:* §4, paragraph after eq. (8).
- *What is wrong:*
  - U_νL is never defined; the SVD is given only for f ∈ {u, d, e}.
  - With M_R ≠ 0 the diagonalizing matrix is 2N_g × 2N_g. The N_g × N_g active block is generally not unitary, so "arbitrary unitary flavor-mixing matrices" fails for PMNS outside the pure Dirac case or the leading seesaw limit.
  - "Arbitrary neutrino mass eigenstates" ignores the zero left-left block of the mass matrix, which constrains masses and mixings jointly.
- *Fix:* Treat the Dirac and seesaw cases separately, with a standard seesaw parametrization reference.

**Problem 7 (P1). "Exceeds Standard Model running by an order of magnitude".**
- *Location:* sentence before Proposition 10.
- *What is wrong:* The paper's own figures are 6.48% required against 0.98% from QED, a factor of about 6.6. The estimates also address only m_τ/m_μ, although all three ratios are discussed.
- *Fix:* Say "by a factor of about 6.6", and add one line on the other ratios.

**Problem 8 (P1). The companion verifies less than it reports.**
- *Location:* `model/engine.py`, `reproduce.py`, `tests/test_adversarial.py`, `README.md`, and the paper's reproduction section.
- *What is wrong:*
  - "58 fixtures verified" is misleading. The fixtures are written from the same run, and T18 checks only that there are 58. Nothing compares fresh results with the shipped `fixtures.json`.
  - The advertised "Yukawa/Majorana SVD realization" does not cover neutrinos. `Ynu` is generated and never used, `MR` is only tested for symmetry, and no neutrino mass matrix or PMNS matrix is built.
  - The anomaly check in that routine never uses the random matrices, so it cannot test independence from them.
  - The adversarial test of 𝒫 ≥ 1/2 is vacuous. It asserts that (k−2)/2 > 0 implies ≥ 1/2 for integer k.
  - `reproduce.py` copies the adversarial suite but does not run it.
- *Fix:* Compare against stored fixtures, diagonalize the full neutrino matrix or drop the claim, replace the vacuous test, and run the suite from `reproduce.py`.

**Problem 9 (P1). The provenance-tag claim is untrue.**
- *Location:* §1: "Every table, numerical claim, and calculation carries an explicit provenance tag".
- *What is wrong:* Untagged items include the N_g ≤ 8 and N_g ≤ 5 bounds, the 136-pair count, the values of α_em⁻¹, sin²θ_W and α_s in §6, and Theorem 7's counts. The asymptotic-freedom bounds are also absent from the companion and uncited.
- *Fix:* Tag them or weaken the sentence.

**Problem 10 (P1). Witten parity omitted for Q_L deletion.**
- *Location:* Theorem 3(b), Table 3, Figure 2(b).
- *What is wrong:* Only the L_L deletion is marked as Witten-odd. Deleting Q_L leaves one doublet, which is also odd. Fixture F24 and test T06 both record this.
- *Fix:* Mark both rows.

**Problem 11 (P1). Corollary 6 and its gloss.**
- *Location:* Corollary 6; opening of §5.
- *What is wrong:* "Section 4 proves that charge-slot combinatorics cannot generate particle masses" exceeds Theorem 5, which shows only that anomaly conditions do not restrict couplings in a posited one-Higgs theory. Corollary 6 needs realizability of arbitrary masses and mixings, which appears only in prose. The result also assumes only the Standard Model gauge group; imposing full Spin(10) invariance could relate Yukawas. The text calls the theorem a "standard structural fact" but gives no reference.
- *Fix:* Add a short proof (for example Y_u = D_u, Y_d = V D_d), the gauge-group qualifier, and a citation.

**Problem 12 (P2). Minor items.**
- The statement that stress tests "map the exact boundaries" (abstract) overstates a finite list of examples. The cancelling subsets are not classified.
- "Any union of 8 complementary pairs" is called "vector-like", but such unions need not be closed SU(3)×SU(2) representations. The sums vanish regardless, and the code's example is closed.
- With eq. (8) in left-handed Weyl form, the stated SVD gives V_CKM = (U_uL† U_dL)*, the complex conjugate of the formula printed. This flips the sign of the CP invariant, though no claim depends on it.
- The m_e and m_μ in eq. (12) give a quotient of 206.7682830, not the listed 206.7682827. The difference is about 0.06σ. State the source of the direct ratio.
- Proposition 10's proof should note that the cubic Taylor polynomial is decreasing on the interval.
- The list of five anomalies should note that SU(2)³ vanishes identically.
- "Breaks anomalies" and "anomalies satisfied" should read "breaks cancellation" and "anomaly conditions satisfied".
- `check_paper.py` and the CSV names use an older table numbering (Table 1 for what is now Table 2, and so on). An `engine.py` heading says "56 shared fixtures" where there are 58.
- `check_paper.py` tests the polynomials of eq. (6) only as text strings.
- Percentage and σ labels in Figure 3(b) are hard-coded in `generate_figures.py`.
- Figure 1 prints "1 slots". The extracted PDF text shows "^--from-scratch", so check the typeset command.

## 4. What is solid

**Reworked: cubic anomaly polynomial (Theorem 3(a)).**
1. Write Y = Y_ctr − Δ with Δ = −F/2 and F = 2λ_w − 3λ_c.
2. The centered cubic sum by multiplet is (3/4)λ_c³ from Q_L and −(27/4)λ_c³ from L_L. The singlet pair gives (27/4)λ_c³ + 9λ_cλ_w². The antitriplets give −(3/4)λ_c³ − 9λ_cλ_w². The total is 0.
3. ΣY_ctr² = 12λ_c² + 8λ_w².
4. Hence ΣY³ = (3F/2)(12λ_c² + 8λ_w²) + 2F³ = F(36λ_c² − 24λ_cλ_w + 20λ_w²), as printed.
5. The quadratic equals 36(λ_c − λ_w/3)² + 16λ_w², which is positive away from the origin. The three linear sums 8F, 6F, 4F also check.

**Reworked: Gaussian-integer shells (Theorem 7, Table 4, Proposition 8).** Counts for |det M| = 1:

| ‖M‖² | Derivation | Total |
|---|---|---|
| 2 | 16 + 16 | 32 |
| 3 | 4·64 | 256 |
| 4 | one zero, one norm-2 entry: 4·64 | 256 |
| 5 | pattern {2,1,1,1}, half the phases work | 512 |
| 6 | 256 with a zero + 128 from {2,2,1,1} | 384 |
| 7 | 512 with a zero + 256 from {4,1,1,1} | 768 |
| 8 | zero entry needs norm 6; {2,2,2,2}, {4,2,1,1}, {5,1,1,1} all excluded | 0 |

These match the table. The proof of Proposition 8 is complete.

**Also checked and sound:**
- Theorem 1 and Table 2, all rows and column sums, given eq. (3).
- Theorem 2: 6 − 192 + 24 − 54 + 216 = 0, and the other four sums.
- All 14 rows of Table 3, including ΣY³ = 5/18 for the low-weight half.
- Proposition 4, and the free-multiplet cubic 18q(s² − t²).
- The bare-mass exclusion. No two of the six hypercharges sum to zero except 0 + 0.
- All Yukawa hypercharge sums, and Theorem 5 as stated.
- Eq. (9), and the equivalence of |det M| = 1 with equal forward and inverse price.
- Theorem 9: 1.12658/0.0008518 ≈ 1322.6σ, 7.76326/0.0000046 ≈ 1.6877 × 10⁶σ, and 93.635/0.17613 ≈ 531.6σ.
- Proposition 10: 17.94424 × 0.9380043 ≈ 16.83177 > 16.8315 > 16.83132.
- The one-loop estimates 0.98% and 0.004%, and the bounds N_g ≤ 8 and N_g ≤ 5.

Attribution of Spin(10), Pati–Salam, and anomaly cancellation is explicit and fair. The paper states openly that the switches, the 3+2 split, parity, and ℤ[i] integrality are not derived.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Slot and multiplet table | 0.99 | Checked directly, conditional on A2 and λ_c = 1/3 |
| 2. Spin(10) identification | 0.99 | Standard, and the weights agree |
| 3. Five anomaly sums vanish | 0.99 | Recomputed |
| 3′. A1–A4 alone imply this (§6) | 0.01 | Contradicted by Table 3 |
| 4. Uniqueness of 2/3 | 0.99 | Full proof reworked |
| 5. Stress-test values | 0.98 | All rows recomputed |
| 6. Bare-mass exclusion and color locking | 0.98 | Follows from hypercharge and unbroken color |
| 7. Theorem 5 | 0.99 | Immediate from its hypotheses |
| 8. Corollary 6 | 0.93 | True in substance; proof absent and neutrino wording loose |
| 9. Price gap and φ | 0.99 | Reworked |
| 10. No 𝒫 = 3 over ℤ[i] | 0.99 | Reworked |
| 10′. Gap "specific to SL(2, ℤ[i])" | 0.01 | False for the subgroup SL(2, ℤ) |
| 11. Leptons off the φⁿ ladder | 0.99 | Margins far exceed any plausible input error |
| 12. Standard Model running cannot rescue φ⁶ | 0.95 | One-loop estimates fall short by a factor of about 6.6 |

**Work as a whole: 0.95.** This is my probability that every numbered theorem, proposition, and corollary is mathematically correct under the hypotheses in its own statement. It is not a probability that the surrounding prose is correct, since Problems 1 and 2 show that some of it is not. It is also not a probability that five switches describe nature.

## 6. What would change my mind

**Upward:**
- Listing λ_c = 1/3 or anomaly cancellation as a premise, and correcting §6 and the Table 1 caption.
- Removing the "specific to SL(2, ℤ[i])" claim everywhere.
- Correcting the §5 motivation, the solution planes, and the neutrino statement. With these I would accept the mathematics without narrowing.
- A derivation of any of A1–A4 from the two-account rules. That would turn a restatement of known structure into a new result.

**Downward:**
- An actual run of the companion that disagrees with the manuscript tables or the shipped fixtures.
- A cited PDG value differing enough to alter Table 5. The ladder conclusion would survive any small change.
- Evidence that the premises were presented elsewhere as derived, or that a published φⁿ proposal was refuted here in a form its authors did not make.

## 7. Not checked

- **Code execution.** I read the scripts but did not run them. I cannot confirm that `reproduce.py`, `check_paper.py`, or the adversarial suite pass. No output log for the last two is in the room. A clean run with logs is needed.
- **Checksums and package versions.** Not verified. I would need the files and an installer.
- **Figures 2 and 3.** I saw only the generating code and extracted text, not the rendered images.
- **Reference [1].** The derivation of the Lorentz group and causal order, and its identifiers, are outside the room. I used only the definitions repeated here.
- **Bibliographic details and PDG inputs.** Volumes, pages, DOIs, the lepton masses, the direct m_μ/m_e value, and N_ν = 2.9963 ± 0.0074 were taken as quoted. The cited sources are needed.
- **Novelty.** I could not search for earlier statements of the count-linear uniqueness result or the ℤ[i] shell counts.
- **Higher-order running.** I checked only the two leading one-loop estimates.
- **LaTeX build.** The custom style file `recognitionphysics-paper` is not supplied, so I could not confirm that the source compiles to the extracted PDF text.
