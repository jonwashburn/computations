<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:52:19.791013+00:00, input_sha256=70132f27291f676bfca769b956e77aa49132300f7e9d35404782e53e4d5e6f55 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT`
`Engineering Utility Verdict: BUILD ON`

Every numbered theorem, proposition and corollary holds within its stated hypotheses. I re-derived the algebra, the counts and the numerical tables by hand and found no P0 defect. Most of the content is classical, and the manuscript says so. The new material is small: the ‖M‖²=8 gap, a comparison of φⁿ with lepton masses, and a premise inventory.

The paper does not establish where the five switches, the 3+2 split, the parity rule or the representation assignments come from. It also shows no link between them and the 2×2 exchange algebra. It admits all of this.

The most important problem is in the companion code. The assertions said to confirm the Dirac-neutrino masses and the physical-scale light seesaw masses are vacuous, because NumPy's default absolute tolerance is far larger than the masses tested. The underlying mathematics is correct by hand, so this is a verification overclaim and not a false theorem. "BUILD ON" covers the exact-arithmetic parts and excludes those neutrino-mass assertions until they are fixed.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Even-parity five-bit strings number 16 and carry the charges of one Standard Model (SM) generation plus ν_R^c | PROVED for the count and charges; SU(3)×SU(2) content ASSUMED (A2) | Thm 1, Table 2 | Correct. The representations are put in by hand. The derived content is the count, the multiplicities and the charge arithmetic. |
| 2 | All five perturbative anomaly sums vanish on E₁₆ | PROVED from A1–A5 | Thm 2 | Correct and classical, with attribution. |
| 3 | λ_c/λ_w = 2/3 is the unique zero-offset count-linear solution | PROVED from A1–A3 plus the ansatz in the statement | Thm 3(a) | Correct. Any one of the four hypercharge sums suffices. The zero-offset assumption carries the result, as Prop 4 shows. |
| 4 | Deletion and swap residuals; the five sums do not force even parity | PROVED | Thm 3(b,c), Table 3 | Correct. The 000\|00→111\|11 example leaves the SM gauge content unchanged, as stated. |
| 5 | With an offset, the solutions form a two-parameter plane; with six free charges, they form three planes | PROVED (Prop 4); short complete derivation in prose for the three planes | Prop 4 and following text | Correct. The cubic condition is 18q(s²−t²)=0. |
| 6 | Bare masses are forbidden for 15 of 16 slots; colour locks triplet masses | PROVED by exhaustion for the first; ARGUED, validly, for the second | Sec. 4 | Correct. Hypercharge alone excludes every pair except ν_R^c ν_R^c. |
| 7 | Anomaly conditions hold for every N_g, Yukawa matrix and M_R; masses and mixings are unconstrained | PROVED at the level of the tree-level Lagrangian | Thm 5, Cor 6 | Correct. Thm 5 is close to immediate, since anomalies do not involve Yukawas, and is labelled standard. Cor 6 carries the constructive content. |
| 8 | Minimum non-unitary price is 1/2, with σ_max = φ | PROVED | Thm 7 | Correct over ℤ[i]. The stated extension to imaginary quadratic integer rings is also correct. |
| 9 | No unimodular matrix has ‖M‖²=8 over ℤ, ℤ[i] or ℤ[ω]; one exists over ℤ[√−2] | PROVED | Prop 8 | Correct and complete. Context is missing (Problem 3). |
| 10 | Bare φⁿ fails for charged-lepton pole-mass ratios | Arithmetic PROVED given the quoted masses; the reading "mass ratio = φⁿ" is IDENTIFIED and has no physical derivation | Thm 9, Table 5 | Correct for the zero-theory-error pole-mass ansatz. The quoted masses are themselves the test. |
| 11 | Ordinary one-loop running does not rescue the ladder | PROVED for the threshold (Prop 10); ARGUED for the size of the running | Prop 10 and following text | Correct for QED plus charged-lepton Yukawas. Not established for the paper's own field content (Problem 2). |
| 12 | The companion reproduces the listed results, including the "Dirac and Type-I seesaw Yukawa realization" | Partly supported | "Reproducing the calculations"; README | True of the exact arithmetic. Not true of several neutrino-mass checks (Problem 1). |

## 3. Problems

No P0 defect found.

**1. [P1] Vacuous neutrino-mass assertions. `model/engine.py`, `verify_mass_wall_yukawa_freedom`.**
`np.allclose(a, b, rtol=…)` accepts |a−b| ≤ atol + rtol·|b|, with a default atol of 1e‑8. Several calls leave atol unset.

- **Dirac masses.** The check of `snu_c` against `target_mnu_d` uses `rtol=1e-12`, but the targets are about 1.5e‑11 to 1e‑10. A spectrum of zeros would pass.
- **Physical-scale light seesaw masses.** The check of `s_light_full` against `target_m_light` uses `rtol=1e-10`, but the targets are 1e‑11 to 5e‑11. Again, zeros would pass.
- **Moderate-scale and "exact-light-mass" checks.** The light targets are about 1e‑3 and the effective tolerance is at least 1e‑8. The leading-order and exact constructions differ in the light mass by d²/D, about 1e‑10 to 5e‑10. The heavy-mass comparison cannot separate them either. The test therefore cannot tell the exact construction from the approximate one it is meant to improve on.

The README advertises "direct SVD recovery of … Dirac-neutrino masses", "physical-scale spectrum inversion" and "the exact-light-mass μ² = d(D+d) construction". The manuscript says the seesaw realization is "reproduced from scratch". `TESTS.txt` T11 prints none of the affected residuals, so the log hides the problem. The adversarial suite mutates only the manuscript text, so it cannot find it.

*Not affected:* the m_eff identities (atol=1e‑24), the heavy masses at physical scale, the mixing-matrix recovery and the non-unitarity check.

*Fix:* set `atol=0`, and use extended precision or rescaled units, since double precision may then fail at `rtol=1e-10`. Print the residuals. Add a negative test that feeds in wrong light masses.

**2. [P1] The scope of the ladder refutation under running is understated. `main.tex`, Sec. 5.2, after Prop 10.**
The text says 𝒪(1) neutrino Yukawas "can shift charged-lepton ratios at the few-percent level". It shows no calculation, and the code contains none. It does not say that this shift is large enough to close both gaps.

A leading-log estimate uses the standard one-loop SM+ν_R coefficient, −(3/2)Y_νY_ν†/16π², which I supply from outside the room.

- The shift in a log ratio is (3/32π²)·Δ(y_ν²)·ln(M_Pl/M_R).
- For M_R near 10¹⁴ GeV this is about 0.11 per unit of Δ(y_ν²).
- After QED running, the required log shifts are +0.055 for τ/μ and −0.057 for μ/e.
- Both are met by y_ν² of about 0.5 for the muon flavour and small values for the other two.

So a high-scale φ⁶/φ¹¹ ladder is not excluded in the field content of eq. (8). The paper's claims about bare pole ratios, and about running without large neutrino Yukawas, remain correct.

*Fix:* show the estimate, tag it `[Estimated]`, and say plainly that only the pole-mass ladder and the ladder without large neutrino Yukawas are refuted.

**3. [P2] The 𝒫=3 gap lacks context. `main.tex`, Prop 8, Table 4, abstract; `fixtures.json` F49–F53.**
- Over ℤ, the shells ‖M‖²=4 and 5 (𝒫=1 and 3/2) are also empty. For norm 4, entries {1,1,1,1} give det ∈ {0,±2}. For norm 5, entries {4,1,0,0} give |det| ∈ {0,2}.
- So 𝒫=3 is the first gap over ℤ[i] and ℤ[ω], but not over ℤ. The paper does not say this.
- The spectrum fixtures record ℤ counts for norms 2, 3, 6, 7 and 8 only, omitting exactly these two shells.
- Enumeration stops at 8, so nothing is known here about later gaps.

*Fix:* add one sentence and a ℤ column to Table 4.

**4. [P2] "Exact" masses in Cor 6 are tree-level. `main.tex`, Cor 6 proof.**
The construction gives exact Lagrangian mass matrices, not pole masses. Section 5.2 itself uses percent-level differences between pole and common-scale ratios. Arbitrarily heavy masses also require non-perturbative Yukawas. The conclusion about charge assignments is unaffected.
*Fix:* insert "at tree level".

**5. [P2] One branch of the summary is circular. `main.tex`, Sec. 6, first paragraph.**
The text allows anomaly cancellation to replace A5, then lists satisfaction of the anomaly conditions as an output. In that branch the hypercharge conditions are inputs. The real result is that any one of them implies the rest.
*Fix:* say that instead.

**6. [P2] The normalization remark is too general. `main.tex`, Sec. 3, after the five conditions.**
The slot-sum dimension factors apply to the non-abelian conditions. They do not apply to ΣY or ΣY³, although the text says the residuals in Table 3 "carry that factor".
*Fix:* restrict the statement to conditions 3–5.

**7. [P2] No source is given for the refuted hypothesis. `main.tex`, Secs. 1 and 5.2.**
The φⁿ refutation is listed as an original contribution, but no proponent or earlier version of the ansatz is cited. Its motivation is only that alternating shear products have singular values φⁿ.
*Fix:* cite a source, or state that the ansatz is the author's own test case.

**8. [P2] "Every table and quantitative calculation carries an explicit provenance tag" is not literally true. `main.tex`, Sec. 1.**
Thm 5, Cor 6 with its error estimates, and eqs. (9)–(10) have no tag. The neutrino-running remark has no tag of its own.
*Fix:* add tags or soften the sentence.

**9. [P2] Test-suite wording and strength. `tests/test_adversarial.py`, `reproduce.py`, `check_paper.py`.**
- `_assert_rejected` accepts any `AssertionError`, not the intended one.
- The log says fixtures match "exactly", but floats are compared to 1e‑9.
- The shipped fixtures come from the same engine, so the 60/60 result shows stability, not independent confirmation.
- The PDG 2022 ratio and its uncertainty are matched as literals in a regular expression, not compared with the engine.

**10. [P2] Presentation.**
- φ¹¹ is printed as "199.0050250…", but its digits are 199.00502499…. This is a rounded value followed by an ellipsis.
- "At most 5 mass eigenstates per generation" should read "distinct mass eigenvalues".
- The low-weight half is a closed SU(3)×SU(2) representation, so its failure is a genuine gauge anomaly. Table 3 groups it with arithmetic residuals.
- "Exchange slots" and "exchange switches" suggest a link that the text disclaims.
- "Fixtures", "adversarial" and "nonzero exit status" are software terms in a physics manuscript.
- The abstract is overloaded.

## 4. What is solid

**Reworked in full**

- **Cubic polynomial, Thm 3(a).** I summed directly over multiplets with (count; n_c, n_w).
  - Σn_w³ = 40, Σn_w²n_c = 36, Σn_w n_c² = 48, Σn_c³ = 108.
  - So ΣY³ = 40λ_w³ − 108λ_cλ_w² + 144λ_c²λ_w − 108λ_c³.
  - Expanding (2λ_w−3λ_c)(36λ_c²−24λ_cλ_w+20λ_w²) gives the same polynomial.
  - The quadratic factor equals 36(λ_c−λ_w/3)²+16λ_w², which is positive away from the origin. Uniqueness holds.
- **Shell counts, Table 4, by entry-norm pattern over ℤ[i] with |det|=1.**

| ‖M‖² | Contributing patterns | Count |
|---|---|---|
| 2 | two units on one diagonal | 32 |
| 3 | {1,1,1,0} | 256 |
| 4 | {2,1,1,0} | 256 |
| 5 | {2,1,1,1} | 512 |
| 6 | {4,1,1,0} and {2,2,1,1} | 256+128 = 384 |
| 7 | {5,1,1,0} and {4,1,1,1} | 512+256 = 768 |
| 8 | none | 0 |

  The det=1 counts are one quarter of these. All agree with the table.
- **Prop 8.** The zero-entry case requires norm 6, which is absent in ℤ[i] and ℤ[ω]. The all-nonzero multisets are complete ({2,2,2,2}, {4,2,1,1}, {5,1,1,1}; and {3,3,1,1} for ℤ[ω]), and each is correctly excluded. The ℤ[√−2] witness has determinant 1 and squared norm 8.
- **Exact seesaw variant, Cor 6.** For the block [[0,iμ],[iμ,D]], the singular values satisfy s₁s₂=μ² and s₂−s₁=D. Then μ²=d(D+d) gives s₁=d exactly.

**Also checked and sound**

- Thms 1 and 2, all of Table 2, every row of Table 3, and the odd-slot labels in Figure 1.
- Prop 4, the SU(5) trace remark, and the factorization 18q(s²−t²).
- The Yukawa hypercharge sums, the ε-contraction signs, the V_CKM and U_PMNS conventions, and the Casas–Ibarra identity as written.
- Eqs. (9) and (10), the hyperbolic-distance formula, and σ_max(A_n)=φⁿ.
- Thm 9: the ratios, propagated errors, Fibonacci brackets, percentages and σ counts, given the quoted masses.
- Prop 10: f(0.064)=5496119/5859375, and 16.83177 > 16.8315 > 16.83132.
- The one-loop QED shifts (0.98%, 1.86%, 2.84%), the charged-lepton Yukawa shift (0.004%), and the asymptotic-freedom bounds N_g ≤ 8 and N_g ≤ 5.
- The printed hashes in `SHA256SUMS` match the manifest. The check counts sum to 494, consistent with the code.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Slot count and charges | 0.99 | Finite enumeration, checked by hand; conditional on A1–A5. |
| 2. Anomaly cancellation | 0.99 | Integer sums rechecked. |
| 3. Uniqueness of 2/3 | 0.99 | Polynomial re-derived independently. |
| 4. Stress tests and counterexamples | 0.99 | Every table row recomputed. |
| 5. Cartan plane and three planes | 0.99 | Re-derived. |
| 6. Bare-mass prohibition and colour locking | 0.99 | Follows from hypercharge and unbroken SU(3). |
| 7. Thm 5 and Cor 6 | 0.97 | Construction verified; "exact" means tree level. |
| 8. Minimal price and φ | 0.99 | Short integrality proof. |
| 9. 𝒫=3 gap | 0.99 | Case analysis complete, and it agrees with the hand count. |
| 10. Pole-mass φⁿ ladder fails | 0.98 | Arithmetic checked; depends on the quoted masses. |
| 11. QED and charged-lepton Yukawa running insufficient | 0.96 | The shortfall is a factor of about 6.6 for τ/μ, and the shift has the wrong sign for μ/e. |
| 12. Companion verifies all listed neutrino-mass realizations | 0.03 | The assertions as written accept zero masses. |

**Work as a whole: 0.96.** This is the probability that every numbered theorem, proposition and corollary is true under its stated hypotheses and that the printed tables are numerically correct. It excludes claim 12, the physical truth of the premises, and any judgement of novelty.

## 6. What would change my mind

**Upward**
- Neutrino-mass checks rerun with `atol=0` in adequate precision, residuals printed, and a negative test that fails on wrong light masses.
- An explicit neutrino-Yukawa running estimate and a matching statement of what is and is not refuted.
- A derivation of any of premises A1–A5 from the exchange algebra. This would raise the paper's significance, which is now modest.

**Downward**
- An arithmetic counterexample to any table row or shell count.
- Evidence that the quoted lepton masses or uncertainties are misreported.
- A corrected neutrino test that fails for a reason other than floating-point precision.
- Prior literature containing the ring-dependent ‖M‖²=8 observation, which would remove one of the stated original contributions.

## 7. Not checked

- **Code execution.** I read the code but did not run it. `TESTS.txt` is a supplied log that I could not reproduce. I need an execution environment with the pinned packages.
- **Actual accuracy of the affected neutrino spectra.** The vacuous assertions and the log do not reveal it. I need the printed residuals.
- **File hashes.** I compared the printed values but did not recompute them.
- **Experimental inputs.** The PDG 2024, PDG 2022 and CODATA masses, and N_ν = 2.9963 ± 0.0074, are taken as quoted. I need the source publications.
- **References.** Bibliographic details, DOIs and the accuracy of historical attributions cannot be verified from the room.
- **The cited Exchange Physics paper.** Its Lorentz-group and causal-order results are quoted, not shown. No theorem here depends on them.
- **Rendered figures.** I read the TikZ source and plotting code but did not see the images.
- **Novelty of Prop 8 and of the φⁿ comparison.** This needs a literature search.
- **LHC limits on a fourth generation.** The statement is qualitative and cited, with no numbers to test.
