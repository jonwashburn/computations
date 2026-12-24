<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T02:38:21.345227+00:00, input_sha256=5a8a23e715b5e54b899ae595d8f5f87c65f078234f1b4b77eb945f15af16e06e -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

The finite mathematics is sound. This covers the 16-slot count, the multiplet table, the four hypercharge sums, the uniqueness of α/β = 2/3 within a zero-offset linear family, the Gaussian-integer norm spectrum, and the bracketing of the lepton ratios between powers of φ. The physical content is not established: the 3+2 split, the parity rule, the hypercharge weights and the SU(3)×SU(2) labels are chosen to match the Standard Model, and nothing links them to the "exchange" formalism.

Three statements must be corrected before release. The displayed inequality in Proposition 10 is numerically false, and the companion checker requires that false string to be present. The parenthetical about "S² conjugated" is wrong. The Mass Wall section assigns 16 independent masses per generation to Weyl slots, which these gauge charges do not permit.

The most important problem is the Mass Wall. Its theorem is formally true only because the mass function never enters any of its conclusions, yet the title, abstract and Corollary 6 present it as a rigorous result about particle masses.

## 2. Claims

Numbering follows the shared theorem counter: Theorems 1, 2, 3; Proposition 4; Theorem 5; Corollary 6; Theorem 7; Proposition 8; Theorem 9; Proposition 10.

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Even-parity 5-bit strings number 16 and reproduce the charges and multiplicities of one generation plus ν_R^c | PROVED (counting and arithmetic); IDENTIFIED (bits as colour and weak quantum numbers) | Thm 1, Table 1 | The arithmetic is correct. The SU(3)×SU(2) labels are assigned by definition, not derived from the bits. |
| 2 | E₁₆ is the weight basis of the 16 of Spin(10) | ARGUED, with citation | Sec. 2 | Correct, standard and credited. |
| 3 | The four sums ΣY, ΣY³, Σ_col Y, Σ_dbl Y vanish | PROVED | Thm 2 | Correct. "Precisely when four traces … vanish" is wrong as an equivalence, because SU(3)³ is a separate condition. |
| 4 | α/β = 2/3 is forced | PROVED for Y = βn_w − αn_c with zero offset, (α,β) ≠ (0,0) | Thm 3(a), Prop 4 | Correct. The zero offset, which is Y(ν_R^c) = 0, carries the conclusion. The abstract omits it. |
| 5 | Deleting any charged slot, or any one-bit parity swap, breaks the sums; "non-parity 16-state subsets fail" | PROVED for deletions, 80 swaps and two named subsets | Thm 3(b),(c), Table 2 | The proved parts are correct. The generic sentence about non-parity subsets is false (see P1-1). |
| 6 | Mass Wall: charges and anomalies hold for all N_g and all positive masses | PROVED formally; the "mass" reading is IDENTIFIED and defective | Thm 5 | True because m is idle. The domain of m is not the domain of physical masses. |
| 7 | No deduction from these premises fixes N_g, a mass, a mass ratio or a mixing angle | ARGUED | Cor 6 | Valid for N_g. Not valid as written for mass ratios. Mixing angles never appear in the theorem. |
| 8 | The minimum non-zero price for unimodular Gaussian-integer matrices is 1/2, with σ_max = φ; no matrix has P = 3 | PROVED | Thm 7, Prop 8, Table 3 | Correct, with one skipped case in Thm 7. Not specific to ℤ[i]. The restriction to ℤ[i] is ASSUMED and not tagged. |
| 9 | The charged-lepton mass ratios are not integer powers of φ | PROVED given the PDG inputs | Thm 9, Table 4 | Correct. |
| 10 | Shifts δ ≤ 0.064 leave φ⁶ more than 16σ above the measured m_τ/m_μ; Standard Model running cannot close the gap | First part PROVED in the proof body but FALSE as displayed; second part ARGUED | Prop 10 and following text | The displayed chain fails. The running estimates are plausible but uncited. |
| 11 | The construction builds on two-account exchange physics | ASSUMED or IDENTIFIED | Abstract, Sec. 1 | No derivation is given. The closing section partly admits this. No observation is offered that would test it. |
| 12 | The checker compares "every table cell, fraction, and inequality" with fresh calculations | Contradicted by the code | Reproducing section, `check_paper.py` | False by inspection. |

## 3. Problems

### P0

**P0-1. The displayed inequality in Proposition 10 is false.** `main.tex`, Prop. 10; `check_paper.py`, `check_displayed_equations_and_inequalities`.

- The paper states φ⁶e^{−δ} > 16.831 > (m_τ/m_μ) + 16σ.
- Its own proof computes the right side as 16.83132, which exceeds 16.831. The value 16.831 is only 15.6σ above the ratio: (16.831 − 16.8176918)/0.0008518 = 15.62.
- The outer comparison, 16.83177 > 16.83132, is true. The intermediate number is not.
- The checker tests only that the string `\varphi^6 e^{-\delta} > 16.831 >` is present. It therefore passes the false inequality and would reject a corrected intermediate value.
- The engine asserts only a 14σ margin.

*Fix:* change 16σ to 15σ (15σ gives 16.83047), or change 16.831 to 16.8315. Make the checker parse and evaluate each link of the chain.

**P0-2. The Mass Wall's mass function does not represent particle masses.** `main.tex`, Sec. 4, Thm 5, Cor 6, abstract, title.

The theorem lets m assign an independent positive number to each of the 16N_g Weyl slots. The text says the charge structure places "zero constraint on … what positive masses their particles carry." For a gauge theory with these charges, that is incorrect in three ways:

- *Bare masses.* A bare mass term must be a gauge singlet bilinear. In E₁₆ only ν_R^c ν_R^c qualifies. The other 15 slots are forbidden a bare mass, so the charges do constrain masses.
- *After electroweak breaking.* A Dirac mass pairs u_L with u_R^c, d_L with d_R^c, and e_L with e_R^c, with equal values across colours. At most 5 independent masses per generation remain (u, d, e and two neutrino masses), not 16.
- *Corollary 6.* On the theorem's own domain, the ratio m(100|10)/m(010|10) is fixed to 1 by unbroken colour symmetry. So the claim that no "mass ratio" can be fixed fails there. Mixing angles are claimed in the corollary but never defined in the theorem.

Parts (i) to (iii) remain formally true, but only because m appears in none of them.

*Fix:* add a Higgs doublet and state the result for arbitrary N_g×N_g Yukawa matrices. Their entries change no gauge charge or anomaly sum, and their singular values and relative rotations give free masses and mixings. State that this is a standard fact.

**P0-3. "S² conjugated" does not have ‖M‖² = 7.** `main.tex`, paragraph after Thm 7.

- S² = [[1,2],[0,1]] has squared norm 6 and σ_max = 1+√2. Table 3 lists exactly this matrix in the norm-6 row.
- Conjugating S² by g ∈ GL(2,ℤ[i]) with first column (p,q) gives squared norm 2 + 4(|p|²+|q|²)², which takes values 6, 18, 38 and so on. It is never 7.
- Conjugation over GL(2,ℂ) makes the statement vacuous, since all non-trivial unipotents are then conjugate.
- The intended matrix is probably SS† = [[2,1],[1,1]], with squared norm 7, determinant 1 and σ_max = φ².

*Fix:* replace it with SS†. The error is local and affects no numbered result. I grade it P0 because the rubric places mathematical errors there.

### P1

**P1-1. The generic claim about non-parity subsets is false.** Thm 3(c).

- The text says "non-parity 16-state subsets fail anomaly cancellation," then treats two examples.
- Counterexample: replace 000|00 with 111|11 in E₁₆. Both have Y = 0 and are colour and weak singlets. All four sums still vanish, the gauge content is still exactly one generation plus a sterile state, and the set is not a parity half.
- A second family is any union of eight complementary pairs {b, 1−b}.
- So these anomaly sums do not select the parity rule.

I grade this P1 because the proof and table treat only the two named subsets. *Fix:* write "the following two non-parity subsets fail," and state the counterexample.

**P1-2. The α/β = 2/3 claim is overstated outside the theorem.** Abstract; Sec. 4; Sec. 6 item 3.

- The abstract says perturbing the ratio "away from 2/3 … breaks cancellation," with no qualifier. Proposition 4 shows that every ratio cancels in the centred form, which is the first form written in the paper's own hypercharge equation.
- Section 6 says the switches "lock" 6Y ∈ ℤ and α/β = 2/3. That also needs the sterility condition, the linear ansatz and the normalization Y(e_R^c) = 1.

*Fix:* carry these conditions wherever the claim appears.

**P1-3. "The four anomaly equations alone select a two-parameter plane" is false without the linear ansatz.** Paragraph after Prop. 4.

- For free multiplet charges, the three linear conditions give u = −q+t, d = −q−t, l = −3q, e = 3q+s, n = 3q−s.
- The cubic condition then becomes 18q(s²−t²) = 0.
- The branch q = 0 lies outside the plane. For example, (Q,u^c,d^c,L,e^c,ν^c) = (0,1,−1,0,2,−2) satisfies all four sums.

*Fix:* write "within the count-linear family with offset," or present the full solution.

**P1-4. The anomaly criterion is incomplete.** Sec. 3 opening.

- "Precisely when four traces … vanish" omits SU(3)³. A single colour triplet with Y = 0 satisfies all four sums and is anomalous.
- The paper verifies SU(3)³ in the next paragraph, so the conclusion for E₁₆ stands.
- The code never checks SU(3)³.

*Fix:* list five conditions, and add the fifth to the engine and Table 2.

**P1-5. Most break-it perturbations are not gauge theories.** Thm 3(b),(c), Table 2.

- Deleting one colour component, swapping one slot, or taking w₂ = 0 (which keeps one member of each doublet) leaves a set that is not a representation of SU(3)×SU(2).
- The sums are then arithmetic residuals, not anomalies.

*Fix:* say so, and add deletions of whole multiplets, which are meaningful tests.

**P1-6. The provenance scheme is not applied as described.** Sec. 1 and throughout.

- The paper says every "numerical table and calculation carries an explicit" tag. The table in Theorem 1 has none, and neither do the running estimates "roughly 1%" and "less than 0.01%."
- `[Assumed]` is defined and then never used. The premises that need it are untagged: five switches, the 3+2 split, even parity, the linear hypercharge rule, sterility of 000|00, normalization, and the restriction to ℤ[i].

*Fix:* add a tagged list of premises.

**P1-7. The verification claims exceed the code.** Reproducing section; `check_paper.py`; `engine.py`; `test_adversarial.py`.

- *Not compared at all:* the Theorem 1 table; the Color/Weak and Multiplet columns and the sum row of Table 1; the witness column of Table 3; and in Table 4 the uncertainties, nearest rung, σ deviations and the PDG 2022 sensitivity row.
- *Partly compared:* the signs of the percentage gaps are removed with `abs()`. Several expected values in Table 2 (the intact row and five B−L entries) are typed into the checker rather than computed.
- *Presence only:* displayed equations are matched as fixed strings.
- *Not implemented:* the paper says the scripts verify "rational interval bounds on φⁿ." The engine uses 50-digit decimals and contains no rational intervals.
- *Vacuous test:* `verify_mass_wall_invariance` multiplies a zero by N_g, sets the doublet count to 4N_g and hard-codes `witten_su2_even: True`. The masses never enter, so the invariance conclusion cannot fail.
- *Docstring:* `test_adversarial.py` advertises tests of all single-bit flips and of the P ≥ 1/2 bound. Neither is in that suite, although the engine does check the flips and the low-norm counts.

*Fix:* implement these checks or narrow the wording.

**P1-8. Novelty and attribution.** Sec. 1 contribution list. The Spin(10) equivalence is credited properly, but the following are presented as contributions without prior sources. I give these citations from memory.

- The five-bit description of the 16, which I recall being explicit in the cited Baez and Huerta article and in Wilczek and Zee.
- Generation-wise anomaly cancellation (Bouchiat, Iliopoulos and Meyer; Gross and Jackiw).
- Hypercharge fixed by anomalies, and its loosening when ν_R is present (Geng and Marshak; Minahan, Ramond and Warner; Babu and Mohapatra).
- The Pati-Salam subgroup, which is used without a citation.
- The singular values φ and φ⁻¹ of the unit shear, which are elementary.

**P1-9. φ is not specific to ℤ[i].** Thm 7, abstract, Sec. 5.

- In ℤ, or in the integers of any imaginary quadratic field, squared moduli are non-negative integers. The same proof gives minimum non-unitary squared norm 3, attained by S, with σ_max = φ.
- Only the counts and the gap at P = 3 use ℤ[i] specifically.
- "Exact algebraic home" therefore overstates the result. The section also has no logical link to the five-switch material.

**P1-10. The surviving window N_g ∈ {3,4,5} is misleading.** End of Sec. 4.

- The argument uses observed CP violation but omits the measured Z invisible width and the Higgs-rate constraints on a fourth chiral generation.
- Asymptotic freedom of SU(2)_L is a chosen criterion, not an established requirement.

*Fix:* mention these constraints and label the criterion as optional.

### P2

- **Thm 7 proof:** norm patterns {2,0,0,0} and {2,1,0,0} are not excluded explicitly. Their determinants have squared modulus 0 or 2, so the result stands.
- **Prop. 4:** needs (α,β) ≠ (0,0) for the last sentence.
- **Prop. 10:** says δ ≤ 0.064, but the proof covers only 0 ≤ δ. Negative δ is trivial and should be mentioned.
- **Thm 9 proof:** the case n = 1 needs F₀ = 0. "Exact gaps" should read "rounded gaps."
- **Abstract:** "millions of standard deviations" should be "up to about 1.7 million." Only two of the three lepton ratios are independent.
- **Notation:** α denotes a switch weight, the fine-structure constant and, with a subscript, the strong coupling.
- **Numbering in code:** comments in `check_paper.py` and `test_adversarial.py` say "Proposition 9" for Proposition 10.
- **Production language:** "Lockstep audit," "Break-It," "shared by paper, web, and film," and `/tmp/p3_clean_out` read as internal wording.
- **φⁿ hypothesis:** no source is cited for anyone proposing it.

## 4. What is solid

I recomputed the following by hand from the definitions.

**Theorem 1 and Table 1.** All 16 indices, bit strings, charges and column totals are correct. Scope: arithmetic, given the assigned labels.

**Theorem 2.** The integer sums are 6−12+6−6+6 = 0; 6−192+24−54+216 = 0; 6−12+6 = 0; and 6−6 = 0. SU(3)³ also cancels.

**Theorem 3(a), reworked by a different route.**
- Direct summation over multiplets gives 8β³ + 30(β−α)³ − 24α³ + 2(β−3α)³ = 40β³ − 108αβ² + 144α²β − 108α³.
- Expanding (2β−3α)(36α² − 24αβ + 20β²) gives the same polynomial.
- The quadratic equals 36(α−β/3)² + 16β², which is positive away from the origin.
- The linear sums 16β−24α, 12β−18α and 8β−12α match the paper.
- Scope: zero offset, equal weights within each switch group.

**Theorem 3(b),(c) and Table 2.** All 12 rows are correct, including 5/18 for the low-weight half and 17/16 for α/β = 1/2.

**Theorem 5(i) to (iii).** Correct as statements about N_g copies of a finite set. There are 4N_g doublets, always an even number.

**Theorem 7.** The sum-of-squares identity holds for |det M| = 1. The bound P ≥ 1/2 and x = φ² follow.

**Table 3, reworked by norm patterns.**

| Squared norm | Contributing patterns | Count, \|det M\| = 1 | Count, det M = 1 |
|---|---|---|---|
| 2 | two units on one diagonal | 32 | 8 |
| 3 | {1,1,1,0} | 256 | 64 |
| 4 | {2,1,1,0}; {1,1,1,1} gives none | 256 | 64 |
| 5 | {2,1,1,1}, half of 1024 | 512 | 128 |
| 6 | {4,1,1,0}: 256, plus {2,2,1,1}: 128 | 384 | 96 |
| 7 | {5,1,1,0}: 512, plus {4,1,1,1}: 256 | 768 | 192 |
| 8 | none | 0 | 0 |

All counts agree with the paper. All listed witnesses have the stated norm and determinant 1.

**Proposition 8.** The case list is complete and each case is excluded correctly.

**Theorem 9 and Table 4.**
- The ratios 16.8176918 and 3477.36527, their uncertainties, and the deviations 1322.6σ, 1.6877×10⁶σ and 531.6σ are correct for the stated inputs.
- All six Fibonacci brackets are correct.
- δ = 0.06484 is correct.

**Running estimates.** My one-loop checks give about 1% for the QED effect and about 0.004% for the Yukawa effect, consistent with the text.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Slot count and charge table | 0.99 | Recomputed in full |
| 2. Equivalence to the 16 of Spin(10) | 0.99 | Standard, and the weights match |
| 3. Four sums vanish | 0.99 | Recomputed; the "precisely when" wording is separately wrong |
| 4. α/β = 2/3, as in Thm 3(a) and Prop 4 | 0.99 | Verified by two routes; the unqualified abstract version is false |
| 5. Deletions, swaps and the two named subsets | 0.99 | Recomputed; the generic subset sentence is false by counterexample |
| 6. Theorem 5, formal content | 0.99 | True because m is idle |
| 7. Corollary 6 as written | 0.10 | Right for N_g, wrong for some mass ratios once colour symmetry is a premise |
| 8. Gaussian-integer gap, φ, and the P = 3 gap | 0.99 | Proof and counts checked by hand |
| 9. Lepton ratios are not integer powers of φ | 0.99 | Arithmetic checked; the margins are enormous |
| 10. Proposition 10 as displayed | 0.01 | 16.831 is less than 16.83132 |
| 10b. Standard Model running cannot supply a 6.48% shift | 0.95 | One-loop estimates fall well short; no source is given |
| 11. The five switches are derived from exchange physics | 0.03 | No derivation appears in the room |
| 12. The checker compares every cell and inequality | 0.01 | Contradicted by its source |

**Work as a whole: 0.97.** This is the probability that the numbered mathematical results are correct after the P0 corrections and the narrowed wording above. It does not apply to the current text, which contains statements I have shown to be false. It says nothing about whether five binary switches describe nature.

## 6. What would change my mind

**Upward:**
- A derivation, from the two-account exchange rules, of five switches, the 3+2 split, even parity and the SU(3)×SU(2) action.
- A Mass Wall theorem stated for Yukawa matrices, covering masses and mixings with the correct pairings.
- A new observable consequence that differs from standard Spin(10) or Standard Model results.
- A checker that evaluates every inequality and table cell, with a passing run on a corrected manuscript.

**Downward:**
- An error in the finite enumeration, for example a matrix with squared norm 8 and |det M| = 1. I consider this very unlikely.
- Evidence that the PDG inputs are misquoted by enough to matter. Reaching a φⁿ rung would need a change of several percent.
- Retaining the Mass Wall wording as a claim about physical masses after the constraint above is pointed out.
- Release of the companion package with the claim that every inequality is checked, while the false Proposition 10 chain still passes.

## 7. Not checked

- **Code execution.** I ran nothing. Statements about the code come from reading it. A run log for the checker and the adversarial suite would settle the reported passes.
- **Missing files.** `generate_figures.py`, the two included figure PDFs, the LaTeX style file, the extracted PDF text, `LICENSE`, `SHA256SUMS` and `model/__init__.py` were not in the room. I could not check Figures 2 and 3, the compiled layout or the file hashes.
- **The foundation paper** (`ep1`). It was not supplied. I verified only the algebraic identities restated here, not its claims about Lorentz symmetry or causal order.
- **Experimental inputs.** The PDG values match my recollection, but I had no copy to compare.
- **References.** I could not verify DOIs, page numbers or the prior-literature attributions in P1-8.
- **Dependency versions.** I could not confirm that the pinned packages exist or work together.
- **Full running of lepton masses.** I made one-loop estimates only. A cited multi-loop calculation would be needed for a precise statement.
- **Blindness of this review.** The session was preloaded with the requester's general working instructions, which include statements about the author's wider research program. I used none of it as evidence, and every finding above rests on the supplied texts, my own calculations or, where I say so, general knowledge. The isolation was still not clean, and anyone citing this as a blind review should know that. A rerun in a session without that material would remove the concern.
