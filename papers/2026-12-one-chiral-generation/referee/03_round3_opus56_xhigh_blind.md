<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:26:13.114805+00:00, input_sha256=ced5d81bd36ca038c5f9e391b333d71e79ab76c60518f953e20f4de119c1e920 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: BUILD ON`

Given premises A1–A5, the paper correctly establishes the 16-slot charge table, the vanishing of all five anomaly sums, and the uniqueness of λ_c/λ_w = 2/3 within the zero-offset count-linear ansatz. It also correctly establishes the Gaussian-integer results: the 𝒫 ≥ 1/2 gap, σ_max = φ, the shell counts, and the empty 𝒫 = 3 shell. The lepton arithmetic is right for the quoted inputs. I found no P0 defect.

The paper does not establish that five switches, a 3+2 split, even parity or Z[i] integrality follow from anything, and it says so. The "Mass Wall" is a standard fact, honestly labelled as such: anomaly conditions do not involve Yukawa couplings.

The most important problem is the seesaw half of Corollary 6. Its proof says the construction "realizes those exact masses", but the masses are only leading-order, and the seesaw regime is stated with a condition that is not sufficient. The conclusion survives a local repair.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | The 16 even-parity slots carry the charges of one Standard Model generation plus ν_R^c, and form the **16** of Spin(10) | PROVED (count, charges); standard cited result (Spin(10)) | Thm 1, Table 2, eqs. (3)–(4) | Correct under A1–A5. The SU(3)×SU(2) content is an input (A2), so this is a consistency result, not a prediction. |
| 2 | All five perturbative anomaly sums vanish on E₁₆ | PROVED | Thm 2 | Correct under A1–A5. If A5 is replaced by its stated alternative, "imposing perturbative anomaly cancellation", the theorem becomes tautological. The λ_c = 1/3 route is not circular. |
| 3 | λ_c/λ_w = 2/3 is unique in the zero-offset count-linear family; an offset gives a two-parameter plane; free charges give three planes | PROVED | Thm 3(a), Prop 4, following text | Correct. All four sums are proportional to the single factor 2λ_w − 3λ_c. The zero-offset assumption carries the uniqueness, and Prop 4 says so. |
| 4 | Deletion and swap residuals; anomaly cancellation does not force even parity | PROVED | Thm 3(b),(c), Table 3 | All values correct. The stated hypotheses (A1–A3) are incomplete (Problem 2). |
| 5 | Bare masses are forbidden for 15 of 16 slots; color locks masses within a triplet | PROVED (136-pair check); ARGUED (color) | Sec. 4, items 1–2 | Both valid. Hypercharge alone excludes every pair except ν_R^c ν_R^c. |
| 6 | Anomaly and Witten conditions hold for every N_g and all Yukawa/Majorana matrices | PROVED | Thm 5 | Correct and nearly immediate. The paper calls it a "standard structural fact". |
| 7 | Masses, CKM and PMNS are unconstrained by charges and anomalies | PROVED (quarks, charged leptons, Dirac neutrinos); leading order only (seesaw) | Cor 6 | The conclusion holds. The seesaw wording is wrong (Problem 1). |
| 8 | Non-unitary unimodular Z[i] matrices have 𝒫 ≥ 1/2, with equality at σ_max = φ | PROVED | Thm 7, Table 4 | Correct. The extension to imaginary quadratic rings is also valid. |
| 9 | 𝒫 = 3 is empty over Z, Z[i], Z[ω] but attained over Z[√−2] | PROVED | Prop 8 | Correct and complete. |
| 10 | Charged-lepton mass ratios are not integer powers of φ | PROVED (arithmetic, given PDG inputs); IDENTIFIED (ladder with pole-mass ratios) | Thm 9, Table 5 | Arithmetic correct. The σ figures assume exact equality of pole ratios with no theory error (Problem 3). |
| 11 | Standard Model running cannot rescue the ladder | PROVED (Prop 10 inequality); ARGUED (running estimates) | Prop 10 and following text | The inequality is correct. The physical conclusion rests on one-loop estimates, tagged `[Estimated]`. |
| 12 | Five switches, 3+2 split, parity, Z[i] entries; slots are physical fermions | ASSUMED (A1–A7); IDENTIFIED (slots with fermions) | Table 1, Sec. 6 | Explicitly admitted. The identification rests on matching charges that were largely put in. A test would need a new consequence, and none is offered. |

## 3. Problems

**P0:** none found.

**Problem 1 (P1). Seesaw statements in Corollary 6 and Section 4.** `main.tex`, proof of Cor 6 and second neutrino bullet.

- *"Exact" is false.* The proof says the choices, including M_R = D_R and Y_ν = (√2/v) i U*√D_ν √D_R, realize "those exact masses". For N_g = 1 this gives m_D² = −D_ν D_R, and the light singular value is (√(D_R² + 4D_νD_R) − D_R)/2 = D_ν(1 − D_ν/D_R + …). With D_ν = 1 and D_R = 100 the light mass is 0.9902, not 1, and the heavy mass is 100.990. The parenthetical "(leading-order)" is attached only to U_PMNS.
- *The regime condition is insufficient.* The text uses "‖m_D‖ ≪ ‖M_R‖ with invertible M_R". Take m_D = I₂ and M_R = diag(10⁶, 10⁻⁶). The norm ratio is 10⁻⁶ and M_R is invertible, yet the second generation is pseudo-Dirac with mass about 1, while the effective formula gives 10⁶.
- *Related scaling claim.* The O(m_D² M_R⁻²) non-unitarity is stated for M_R ≠ 0 generally, but it holds only in the true seesaw regime.
- *Fix:* require ‖m_D M_R⁻¹‖ ≪ 1, read "D_R ≫ D_ν" as min D_R ≫ max D_ν, and call both light masses and mixing leading-order with relative corrections O(D_ν/D_R).

**Problem 2 (P1). Theorem 3 omits hypotheses it uses.** `main.tex`, Thm 3.

- The theorem is stated "under premises A1–A3". Parts (b) and (c) use Y(ν_R^c) = 0, shifts of ±1/3 and ±1/2, and all the Y-dependent residuals in Table 3. These need A4 and A5.
- This contradicts the Table 1 caption, which says each theorem follows from "the subset of listed premises stated in its hypotheses".
- *Fix:* state A1–A3 for part (a), and A1–A5 for parts (b) and (c).

**Problem 3 (P1). The abstract's significance range is weaker than it reads.** `main.tex`, abstract.

- The abstract says the ladders are "falsified … at 532 σ up to about 1.7 million standard deviations". It does not say these are pole-mass ratios tested with zero theory error.
- The 532σ entry is m_τ/m_e, a dependent ratio. The paper's own +2.84% QED shift moves it to about 3576, within about 0.15% of φ¹⁷ = 3571.0. The body discloses this; the abstract does not.
- The conclusion itself is robust. At a common scale the two independent ratios still miss by about −5.4% (from φ⁶) and +5.8% (from φ¹¹).
- *Fix:* say "pole-mass ratios", quote the two independent ratios (1323σ and 1.69×10⁶σ), and give the percentage misses (−6.28%, +3.90%).

**Problem 4 (P1). The Corollary 6 test is close to a tautology.** `model/engine.py`, `verify_mass_wall_yukawa_freedom`.

- `Yu_con` is defined as (√2/v)·`target_du` and then asserted equal to the same expression.
- The down-quark assertion reduces to VᵀV* = I. The code never diagonalizes the constructed matrices and never recovers V_CKM = V. No constructed charged-lepton or Dirac-neutrino case is checked.
- `s_full`, the spectrum at the physical seesaw scale, is computed and never asserted. Only a moderate-scale case is tested, at relative tolerance 10⁻⁵.
- `README.md` nevertheless lists "constructive Corollary 6 realizability" as checked.
- *Fix:* draw independent target spectra and unitaries, build the Yukawas, run a fresh SVD, and compare masses and rephasing-invariant mixing data.

**Problem 5 (P1). Gaps in the manuscript checker.** `check_paper.py`.

- The tolerance on m_μ/m_e is 10⁻⁴, about 22 times the quoted uncertainty of 4.6×10⁻⁶. A misprint of many σ would pass, in both Table 5 and eq. (13).
- The displayed PDG inputs in eq. (12) are never parsed.
- Also not parsed: the prose numbers in Thms 3(b),(c) and 7, the free-charge solutions, the rational brackets in the proof of Thm 9, and the running estimates. The engine computes most of these but does not compare them with the text.
- *Fix:* set tolerances from the printed precision, and parse eq. (12) at least.

**Problem 6 (P2). Anomaly normalization.** `main.tex`, Sec. 3 list.

- The text says each *slot* carries T = 1/2. The index belongs to a multiplet, not to a color or isospin component.
- Slot sums therefore overcount the usual coefficients by 3 (color) and 2 (weak). The quoted "SU(3)_c³ = +3" for u_R^c deletion corresponds to a standard coefficient of +1.
- Zeros are unaffected. *Fix:* one sentence on the normalization.

**Problem 7 (P2). Chirality of the odd states.** `main.tex`, Spin(10) paragraph and Fig. 1.

- O₁₆ is called the "conjugate right-handed representation" and also "mirror states".
- Right-handed fields in the conjugate representation are the CPT conjugates of the same generation. Left-handed fields in it are a mirror generation.
- Theorem 3(c) needs the second reading. *Fix:* say so.

**Problem 8 (P2). Unstated conventions in Section 4.** `main.tex`, eq. (8).

- The SU(2) contraction is not given. With the usual ε contraction and the stated H̃, the up and down mass terms have opposite signs. This can be absorbed by rephasing, but it should be mentioned.
- The Casas–Ibarra formula assumes the basis in which the charged-lepton mass matrix is diagonal. This is not stated.

**Problem 9 (P2). Missing context for standard results.** `main.tex`, Secs. 3 and 5.

- The condition 3λ_c = 2λ_w is the tracelessness condition for hypercharge on the **5** of SU(5). SU(5) is never mentioned and Georgi–Glashow is not cited. I rate this P2 because the paper already calls the lattice classical and cites Baez–Huerta.
- The matrix SS† = (2 1; 1 1) with eigenvalue φ² is the familiar "cat map" matrix, and its link to Fibonacci numbers is textbook. No source is given.

**Problem 10 (P2). Scope of Section 6, item 3.** `main.tex`.

- The text says "bare integer powers φⁿ" do not determine (Y_u, Y_d, Y_e, Y_ν, M_R) or the CKM and PMNS angles. Only charged-lepton ratios were tested.
- *Fix:* restrict the sentence to charged leptons.

**Problem 11 (P2). Success messages that can overstate.** `reproduce.py`, `check_paper.py`, `tests/test_adversarial.py`.

- If `fixtures.json` is missing, or `--bootstrap-fixtures` is used, the fixture comparison is skipped silently. The final banner still reports "FIXTURE CHECK … SUCCEEDED".
- A missing `summary.json` is likewise ignored by `check_paper.py`.
- `_assert_rejected` accepts `ValueError` and `AttributeError`, so a mutation that merely breaks parsing counts as a rejection.

**Problem 12 (P2). Leftovers and wording.**

- `model/TESTS.txt` contains an internal path, `/tmp/test_p3_r3_final2/paper/main.tex`.
- `engine.py` retains exploratory comments in the seesaw block.
- `README.md` calls `paper/main.tex` "self-contained". It needs `recognitionphysics-paper.sty` and pre-generated figure files, and neither is listed in `SHA256SUMS`.
- Section 3 calls charge-perturbed or multiplet-deleted spectra "genuine gauge theories". Most of them are anomalous, so "gauge-covariant field content" would be accurate.
- "Exchange" in the title and the Section 2 heading suggests a link to the 2×2 exchange algebra. No map between the switches and that algebra is defined.

## 4. What is solid

I reworked the following by hand from the text.

**Charge table and anomalies (Thms 1 and 2, given A1–A5).**
- Σ6Y = 6 − 12 + 6 − 6 + 6 = 0, and Σ(6Y)³ = 6 − 192 + 24 − 54 + 216 = 0.
- The color sum is 6 − 12 + 6 = 0, the doublet sum is 6 − 6 = 0, and the cubic color sum is 6 − 6 = 0.

**Cubic polynomial (Thm 3(a)).**
1. Write F = 2λ_w − 3λ_c and Δ = −F/2.
2. The centered cubic sum is (27/4 − 3/4 + 3/4 − 27/4)λ_c³ + (9 − 9)λ_cλ_w² = 0.
3. The centered quadratic sum is 12λ_c² + 8λ_w².
4. So ΣY³ = −3Δ(12λ_c² + 8λ_w²) − 16Δ³ = F(18λ_c² + 12λ_w² + 2F²) = F(36λ_c² − 24λ_cλ_w + 20λ_w²).
5. Direct checks at (λ_c, λ_w) = (0,1), (1,0), (1,1) give 40, −108, −32, all matching.
6. The quadratic factor equals 36(λ_c − λ_w/3)² + 16λ_w², which is positive away from the origin.

**Stress tests.** I recomputed all 14 rows of Table 3, and all agree. This includes 5/18 for the low-weight half and 17/16 at ratio 1/2.

**Free charges.** The linear conditions give the stated parametrization, and the cubic reduces to 18q(s² − t²). The three planes are the full solution set.

**Mass construction for quarks, charged leptons and Dirac neutrinos.** The SVD conventions are consistent. Y_d ∝ V*D_d with Y_u diagonal gives V_CKM = V. The Casas–Ibarra algebra gives m_eff = U*D_νU† as claimed.

**Shell counts (Table 4, |det M| = 1).**

| ‖M‖² | Contributing entry patterns | Count |
|---|---|---|
| 2 | {1,1,0,0} on one diagonal | 16 + 16 = 32 |
| 3 | {1,1,1,0} | 4·64 = 256 |
| 4 | {2,1,1,0}; {1,1,1,1} gives none | 4·4·16 = 256 |
| 5 | {2,1,1,1}, half of phase choices | 4·4·64/2 = 512 |
| 6 | {4,1,1,0}; {2,2,1,1} with the 2s on one diagonal | 256 + 128 = 384 |
| 7 | {5,1,1,0}; {4,1,1,1} | 512 + 256 = 768 |
| 8 | none | 0 |

Dividing by 4 gives the SL(2, Z[i]) column.

**The 𝒫 = 3 gap (Prop 8).** The case lists are complete over Z[i] and Z[ω]. The divisibility and triangle-inequality steps are valid, and the Z[√−2] witness has determinant 1 and squared norm 8.

**Other algebra.** Equation (9) expands to ½‖M‖² − 1 when |det M| = 1. The identity A_nA_n† = (SS†)ⁿ gives σ_max(A_n) = φⁿ for every n.

**Lepton numbers, for the quoted inputs.**
- m_τ/m_μ = 16.8176918 ± 0.0008518, and the gap to φ⁶ is 1322.6σ.
- m_μ/m_e misses φ¹¹ by 1.688×10⁶σ, and m_τ/m_e misses φ¹⁷ by 531.6σ.
- The Fibonacci rational brackets are correct.

**Prop 10.** f(0.064) = 0.93800431, so φ⁶e^(−δ) > 16.83177 > 16.8315 > 16.8313206.

**Running estimates.** The +0.98%, +1.86%, +2.84% and 0.004% figures follow from the stated one-loop formulas. The asymptotic-freedom limits N_g ≤ 8 and N_g ≤ 5 are correct.

**Provenance and attribution.** Tags are generally accurate, and the classical origin of the lattice and of generation-wise cancellation is acknowledged. On reading, the engine's formulas and shipped fixtures agree with the manuscript tables.

## 5. Confidence

| # | Claim | Probability true as stated | Reason |
|---|---|---|---|
| 1 | Slot decomposition | 0.99 | Recomputed; conditional on A1–A5 |
| 2 | Anomaly cancellation | 0.99 | Recomputed exactly |
| 3 | Uniqueness, Cartan plane, three planes | 0.99 | Rederived |
| 4 | Stress tests and counterexamples | 0.97 | Values recomputed; needs A4–A5 added |
| 5 | Bare-mass restriction, color locking | 0.99 | Hypercharge alone suffices; color is standard |
| 6 | Mass Wall theorem | 0.99 | Anomalies are independent of couplings |
| 7 | Mass and mixing freedom | 0.95 | Statement holds at leading order; the proof's "exact" is false for the seesaw |
| 8 | 𝒫 ≥ 1/2 and φ | 0.99 | Short complete proof, rechecked |
| 9 | 𝒫 = 3 ring dependence | 0.99 | All cases rechecked |
| 10 | Pole-mass ratios off the φⁿ ladder | 0.98 | Arithmetic verified; inputs taken from the text |
| 11 | Running does not rescue the ladder | 0.95 | Inequality proved; physics is a one-loop estimate with a wide margin |
| 12 | Premises A1–A7 follow from exchange rules | Not assigned | The paper disclaims this and the room gives no evidence |

**Work as a whole: 0.96.** This is my probability that every numbered theorem, proposition and corollary is correct once the local repairs in Section 3 are made, with the premises granted and the PDG inputs taken as quoted. It is not a probability that the premises describe nature, nor a judgment of novelty, which is modest.

## 6. What would change my mind

**Upward:**
- Restating Corollary 6 and the seesaw regime correctly, and listing A4–A5 in Theorem 3. With the abstract's σ range also fixed, I would move to plain ACCEPT.
- A Corollary 6 test that recovers independently chosen masses and mixings from the constructed matrices.
- A derivation of any of A1–A4 from the two-account rules, or a consequence not already contained in the **16** of Spin(10). This would raise the significance, not the correctness.

**Downward:**
- An error in the quoted PDG values large enough to matter. For the two independent ratios this would need shifts of several percent, so it is very unlikely.
- An independent enumeration that disagrees with any shell count in Table 4.
- Evidence that the cited exchange-physics preprint defines price or reversibility differently from the form used here.
- A later version that presents the charge table as derived from exchange physics rather than assumed.

## 7. Not checked

- **Code execution.** I ran nothing. The pass results come from the shipped `TESTS.txt`. Confirming them needs a machine with the pinned packages.
- **Checksums.** The hashes in `SHA256SUMS` match those in the manifest, but I did not recompute any.
- **PDG inputs.** I could not consult the source. In particular, I could not confirm that m_μ/m_e = 206.7682827(46) is printed in the PDG 2024 Lepton Summary Table, as claimed. The conclusion does not depend on its last digits. I also could not confirm N_ν = 2.9963 ± 0.0074.
- **References.** I did not resolve any DOI or check any cited paper's content, including the author's own preprint [1]. Its Lorentz-group and causal-order results are taken as background.
- **Figures.** I read the plotting code and the extracted text, not the rendered images. I would need the PDF files.
- **Compilation.** The style file was not supplied, so I could not check that the manuscript builds.
- **Random-matrix fixtures.** The numerical values in fixture F48, such as the Jarlskog value, depend on a seeded generator and were not reproduced. The non-unitarity value 1.732×10⁻⁷ does match my estimate √3 × 10⁻⁷.
- **Higher-order running.** I did not check anything beyond the one-loop estimates.
