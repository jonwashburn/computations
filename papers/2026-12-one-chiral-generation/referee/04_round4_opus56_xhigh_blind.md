<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:40:27.318129+00:00, input_sha256=c42ef1724bcd9d01199b0221384c196902cea1f6c8b452db05c1d38f4f324849 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

Every numbered theorem, proposition and corollary is correct as stated under its listed premises. I re-derived the main ones by hand, including every row of the stress table and every count in the Gaussian-integer table. The charge table, anomaly cancellation and Yukawa freedom are textbook Spin(10)/Standard Model facts. The manuscript attributes them as such and lists its inputs openly.

It does not establish any derivation of the five switches, the 3+2 split, the parity rule or the hypercharge ansatz. It also establishes no link between the 2×2 exchange algebra and the switches, and it says so.

The most important problem is one prose sentence: "Thus Standard Model running cannot rescue the two independent ratios simultaneously". It omits neutrino-Yukawa running, which the paper's own field content allows. By my estimate that effect can be as large as the gaps in question. I found no P0 defect.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Even-parity 5-bit strings number 16 and carry the charges of one generation plus ν_R^c | PROVED, given A1–A5; matching to particles is IDENTIFIED | Thm 1, Table 2 | Correct. Representations, parity, ansatz and λ_c are all inputs, so this is a restatement of Λ^even(C⁵). The identification rests on matching known quantum numbers. |
| 2 | All five perturbative anomaly sums vanish on E₁₆ | PROVED, given A1–A5 | Thm 2 | Correct and standard; attributed. |
| 3 | λ_c/λ_w = 2/3 is the unique anomaly-free ratio with zero offset | PROVED, given A1–A3 and the ansatz | Thm 3(a) | Correct. The zero offset carries the conclusion, as Prop. 4 makes clear. |
| 4 | Deletion, swap and non-parity results; anomalies do not force even parity | PROVED | Thm 3(b,c), Table 3 | Correct in every entry. |
| 5 | With an offset, the solutions form a two-parameter plane; with free charges, three planes | PROVED (Prop. 4); short but complete derivation in text (three planes) | Sec. 3 | Correct. Prior literature cited. |
| 6 | Only ν_R^c ν_R^c is a gauge-invariant bare mass; colour locks triplet masses | PROVED by enumeration and symmetry | Sec. 4 | Correct. |
| 7 | Anomaly conditions hold for every N_g, Yukawa matrix and M_R | PROVED, relying on the cited fact that anomalies depend only on fermion representations | Thm 5 | Correct and nearly immediate. The text calls it "standard". |
| 8 | Quark and lepton masses, CKM, and (Dirac or leading seesaw) neutrino masses and PMNS are unconstrained | PROVED constructively, given A1–A6 | Cor. 6 | Correct. The seesaw part can be made exact for the masses (Section 4). |
| 9 | Over Z[i], price ≥ 1/2 for non-unitary matrices, with minimum σ_max = φ | PROVED | Thm 7 | Correct. Relevance to physics is ASSUMED (A7), and the text admits it. |
| 10 | No matrices at price 3 over Z, Z[i], Z[ω]; attained over Z[√−2] | PROVED | Prop. 8 | Correct and complete case analysis. |
| 11 | Charged-lepton pole-mass ratios are not integer powers of φ | PROVED arithmetic on experimental inputs | Thm 9, Table 5 | Correct. The ansatz is the author's own test case, with no physical derivation. |
| 12 | Running cannot repair the ladder | Prop. 10 is PROVED but is only a threshold statement; the physical conclusion is ARGUED | Sec. 5.2 | Valid for one-loop QED plus charged-lepton Yukawas. Not valid for the field content of eq. (8). |

## 3. Problems

**P0:** none found.

**P1-1. The "no rescue" conclusion is wider than its support** (`main.tex`, Sec. 5.2, paragraph after Prop. 10).
- **What the text says:** "Thus Standard Model running cannot rescue the two independent ratios simultaneously." The abstract is narrower and accurate: "leading one-loop QED running to a common scale still leaves discrepancies".
- **What is missing:** Eq. (8) includes Y_ν, and Corollary 6 insists it is unconstrained. Above the M_R threshold, charged-lepton Yukawas receive a flavour-dependent term −(3/2)Y_νY_ν†/(16π²). I take this coefficient from memory; it parallels the up-type term in down-quark running.
- **Size of the effect:** After the QED shift, the remaining logarithmic gaps are −0.0550 for τ/μ and +0.0568 for μ/e. Running from M_Pl to M_R ≈ 10¹⁴ GeV gives (3/32π²)·11.7 ≈ 0.111 per unit of Yukawa-squared difference. A muon-aligned coupling with |Y_ν|² ≈ 0.5 therefore closes both gaps, with the correct signs.
- **Scope:** Theorem 9 is unaffected, because it concerns pole-mass ratios.
- **Fix:** Restrict the sentence to "one-loop QED and charged-lepton Yukawa running, without neutrino Yukawas", or add the neutrino term and state the condition. Cite a source for both running formulas; none is given now.

**P1-2. Doubtful provenance of m_μ/m_e = 206.7682827(46)** (`main.tex`, eq. (12) and following text; `engine.py`, `PDG_2024_LEPTONS`).
- **What the text says:** This is "the direct muonium/CODATA ratio tabulated in the PDG 2024 Lepton Summary Table".
- **Why I doubt it:** From memory, this is the CODATA 2022 value, while the PDG 2024 lepton masses use CODATA 2018, whose ratio is 206.7682830(46). The paper's own quotient of the listed masses is 206.7682830, which fits that reading. I also do not recall this ratio appearing in that summary table.
- **Effect:** None on any conclusion (0.06σ). It is a sourcing error if confirmed.
- **Why the code misses it:** `check_paper.py` compares the manuscript with constants typed into `engine.py`.
- **Fix:** Verify the source and cite it exactly.

**P2-1. Theorem 5 does not state mass freedom** (Sec. 4). It is titled "The Mass Wall: Yukawa and generation freedom", but parts (i)–(iii) concern only spectrum, anomalies and doublet parity. Mass freedom is Corollary 6. Retitle the theorem or merge the two.

**P2-2. Seesaw error estimate is not uniform** (Sec. 4, Casas–Ibarra bullet). For general R, corrections to U_PMNS can be enhanced when light masses are nearly degenerate. "Relative corrections of order O(‖m_D M_R⁻¹‖²)" needs that caveat. Corollary 6's specific construction is not affected.

**P2-3. Seesaw mixing is not tested end to end** (`engine.py`, `verify_mass_wall_yukawa_freedom`). The full 2N_g diagonalization checks masses and non-unitarity. It never compares the active block with the target U_PMNS. For N_g = 4 and 5, checking |V| and one Jarlskog invariant does not fix all the phases.

**P2-4. Some checks are weaker than they look.**
- Anomaly sums in the N_g profiles never receive the Yukawa matrices, so they do not test independence from them.
- The running estimates are recomputed from the same formulas, so the formulas themselves are untested.
- The three-planes check samples one point per plane, not completeness.
- `check_paper.py` does not parse the percentages and σ values in Theorem 9's statement, or the matching pole-ratio values in the abstract.

**P2-5. The main non-parity counterexample is physically trivial** (Thm 3(c)). 000|00 and 111|11 are identical under the Standard Model group, so the swap leaves the gauge content unchanged. Say so. The odd half O₁₆ also cancels all five sums and deserves mention in the same place.

**P2-6. The near-hit in the dependent ratio is not quantified** (Sec. 5.2). The text says the QED shift moves m_τ/m_e "near" φ¹⁷. The shifted value is about 3576.2, only +0.14% from φ¹⁷. Print the number.

**P2-7. The provenance-tag statement is not met** (Sec. 1). "Every table and quantitative calculation carries an explicit provenance tag" fails for Propositions 4 and 8, which have no tag.

**P2-8. Wording and notation.**
- "11.090170…" and "17.944272…" are rounded values followed by an ellipsis; the true digits are 11.0901699… and 17.9442719….
- The abstract calls φ the smallest σ_max of a "shear"; the theorem covers all matrices with |det M| = 1.
- SU(4)×SU(2)×SU(2) maps to Spin(10) with a Z₂ kernel, so "⊂" holds only at Lie-algebra level.
- "Six … multiplets of one Standard Model generation plus a sterile right-handed neutrino" should read five plus one.
- The Section 5 heading promises "why" φⁿ ladders fail; the section shows that they fail.
- "Exchange slots" suggests a link to [1] that the text disclaims in Section 2. Repeat the disclaimer in the abstract.
- "Fail loudly" is software idiom in a paper.

**P2-9. Missing context.** SL(2, Z[i]) is the Picard group, and the price equals cosh of a hyperbolic displacement minus one. A standard reference would place Section 5.1. State plainly which results, if any, are claimed as new.

## 4. What is solid

**Theorem 3(a), reworked.** I expanded the cubic sum directly over multiplets:

6(λ_w−λ_c)³ + 3(−2λ_c)³ + 3(2λ_w−2λ_c)³ + 2(λ_w−3λ_c)³ + (2λ_w)³ = 40λ_w³ − 108λ_w²λ_c + 144λ_wλ_c² − 108λ_c³.

This equals (2λ_w−3λ_c)(36λ_c²−24λ_cλ_w+20λ_w²). The quadratic factor is 36(λ_c−λ_w/3)²+16λ_w² > 0. The three linear sums also check. Scope: zero-offset, count-linear charges on E₁₆.

**Proposition 4 and the three planes.** The linear conditions give the stated parametrization, and the cubic condition reduces to 18q(s²−t²). All three planes and the witness (0, 1, −1, 0, 2, −2) are right.

**Table 3.** All 14 rows agree with hand calculation, including +5/18 for the low-weight half and +17/16 for ratio 1/2.

**Corollary 6, reworked.** The CKM and PMNS conventions are consistent with eq. (8). For the seesaw choice, rotating by U splits the full matrix into exact 2×2 blocks [[0, iμ],[iμ, D]] with μ² = dD.
- The singular values satisfy m₁m₂ = μ² and m₂−m₁ = D, so m₁ = d(1 − d/D + …), as claimed.
- The active block is U times diag(cos θ_i), up to phases, with sin²θ_i = m₁/(m₁+m₂).
- This predicts a non-unitarity of √3×10⁻⁷ for the code's N_g = 3 test, matching the logged 1.732e-07.
- Choosing μ² = d(D+d) gives the light mass exactly, so the corollary could be strengthened.

**Theorem 7, Proposition 8 and Table 4, reworked.** I counted every shell by hand.

| ‖M‖² | Contributing patterns | Count with \|det M\| = 1 |
|---|---|---|
| 2 | {1,1,0,0} | 32 |
| 3 | {1,1,1,0} | 256 |
| 4 | {2,1,1,0} | 256 |
| 5 | {2,1,1,1} | 512 |
| 6 | {4,1,1,0}: 256; {2,2,1,1}: 128 | 384 |
| 7 | {5,1,1,0}: 512; {4,1,1,1}: 256 | 768 |
| 8 | none | 0 |

Dividing by 4 gives the SL(2, Z[i]) column. The Z[ω] case list is complete, and the Z[√−2] witness is valid.

**Theorem 9, Proposition 10 and Table 5.** The rational brackets, percentages, σ counts and both links of eq. (14) are arithmetically correct given the inputs. σ_max(A_n) = φⁿ holds for all n.

**Running numbers.** +0.98%, +1.86%, +2.84%, 0.004%, −5.4% and +5.8% follow from the stated formulas.

**Asymptotic freedom.** N_g ≤ 8 and N_g ≤ 5 are correct at one loop.

**Package consistency.** The listed check counts sum to 484, and the adversarial suite's 19 items match the code. The checksum list agrees with the room manifest for every listed companion file and for `main.tex`.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Charge table | 0.99 | Finite count, checked. |
| 2. Anomaly cancellation | 0.99 | Checked; standard. |
| 3. Unique ratio | 0.99 | Re-derived by a different route. |
| 4. Stress tests | 0.99 | Every table row checked. |
| 5. Cartan plane and three planes | 0.99 | Re-derived. |
| 6. Bare masses and colour locking | 0.99 | Hypercharges alone exclude all other pairs. |
| 7. Theorem 5 | 0.99 | Follows from a standard fact. |
| 8. Corollary 6 | 0.98 | Construction solved exactly. |
| 9. Price gap | 0.99 | Re-derived. |
| 10. Price-3 gap | 0.99 | Case analysis complete. |
| 11. Pole ratios off the ladder | 0.99 | Gaps are vastly larger than any plausible input error. |
| 12a. Prop. 10 as an inequality | 0.99 | Checked. |
| 12b. "Standard Model running cannot rescue" | 0.85 for the Standard Model without neutrino Yukawas; 0.1 for the paper's own field content | See P1-1. |
| m_μ/m_e is tabulated in the PDG 2024 summary table | 0.2 | See P1-2; from memory. |

**Work as a whole: 0.95.** This is the probability that every numbered theorem, proposition, corollary and table is correct under its stated premises. It does not cover the physical truth of premises A1–A7, the importance of the work, or the two prose claims in P1-1 and P1-2.

## 6. What would change my mind

**Upward**
- Narrowing the running sentence, or including the neutrino-Yukawa term, and confirming the m_μ/m_e source. With both done I would accept without reservation.
- A derivation of any of A1–A4 from the two-account rules, or an explicit map from exchange matrices to switches. That would turn a careful restatement into a new result.

**Downward**
- An error in a numbered proof that I missed, such as an omitted norm pattern in Proposition 8 or a sign inconsistency in eq. (8).
- A failed run of `reproduce.py` in a clean environment.
- Evidence that the tau or muon mass inputs do not match PDG 2024.
- On P1-1 specifically: if the neutrino-Yukawa term were absent or much smaller than I recall, I would withdraw that objection.

## 7. Not checked

- **Code execution.** I read the code but ran nothing. The pass results come from the shipped log. In particular, I did not confirm the numerical stability of inverting the physical-scale seesaw matrix. I would need the environment and a run.
- **File hashes.** I compared listed values only and did not recompute them.
- **Figures 2 and 3.** I saw the generating code and extracted text, not the rendered images.
- **Reference [1].** Its claims about the Lorentz group and causal order are taken from the manuscript's summary. I would need the preprint.
- **Experimental inputs.** Lepton masses, N_ν and coupling values were not checked against PDG 2024. I would need the tables.
- **Bibliography.** I recognised most entries from memory but verified no DOI, including those for [1].
- **Neutrino-Yukawa running coefficient.** Used from memory in P1-1. A standard two-Yukawa renormalization-group reference would settle it.
- **PDF build.** The house style file is not in the room, so I could not confirm that the source compiles to the supplied text.
- **Novelty of Proposition 8.** I do not know whether the price-3 gap appears in the literature on discrete subgroups of SL(2, C).
