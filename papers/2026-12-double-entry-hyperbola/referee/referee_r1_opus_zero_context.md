# Referee report

**Manuscript:** *The Double-Entry Hyperbola: Exchange Cost and Perspective Skew in Kinematics, Scattering, and Clocks* (J. Washburn, 22 December 2026)

**Version reviewed (SHA-256):** `paper/main.tex` `1ca6d8b0…`, `paper/main.pdf` `a1971c73…`, `paper/references.bib` `dc3d0acc…`, `companion_code/SHA256SUMS` `b93a6e9e…`

Line numbers written "l." refer to `paper/main.tex` unless another file is named.

## 1. Verdicts

**Overall Verdict: `REVISE`**

**Engineering / Reproducibility Verdict: `PASS`**

**Correctness.** I re-derived every theorem, proposition, lemma and corollary by hand. I found no false statement, no wrong sign or factor, and no broken proof. All 353 printed numbers that the package tracks agree with the code. The paper does not claim to derive gravity or to fix G or α.

**Why revision.** The problem is attribution and stated novelty.
- One proposition listed under "What is added" was, to my knowledge, published in 2002 and is not cited.
- Another belongs to an established literature that is not cited.
- Most of the other items are textbook results in new variables, and the paper does not say so.

All required changes are to the text. No result has to be withdrawn.

**Significance.** The only statement the author suggests may be new is the Schwarzian one, and the paper's own Theorem 6.4 reduces it to a degree count. Even after revision, an editor applying the usual novelty standard of PRD or CMP could fairly decline the paper. It would fit better in a journal that publishes structural or pedagogical syntheses. This is a judgment about fit, not correctness.

## 2. P0 findings (blocking)

**None.** I looked specifically for the following:
- **Errors:** none in the theorems, proofs, signs or factors.
- **Paper-versus-code numbers:** no printed number is mismatched.
- **Overclaims:** l.172–174, l.691, l.703 and l.993–1001 disclaim a derivation of general relativity, a value of G or α, hidden dynamics, and any statement about high energy.
- **Attribution of the classics:** given for Joukowski, Milne–Bondi, Borel–Thomas–Wigner, Weyl, KLT/BGK and Schwarzschild (l.161, 563, 593, 710–714, 850).
- **Citations:** all 64 bibliography entries are cited, no key is missing, and none looks fabricated or mismatched. I checked these from memory, not online.

## 3. P1 findings (required changes)

**P1-1. The paper does not say which "added" results are known** (l.163–172, and l.128).
- Six items are listed as added. l.172 suggests possible novelty only for the Schwarzian statement and never says that the other five are known.
- Items 1–3 are the geometry of the Joukowski map, the monodromy of arccosh, and the laws of cosines with the Wigner rotation.
- The first two parts of item 5 are textbook Schwarzschild. The classical part of item 6 is the standard comparison of relative entropy with χ².
- l.128 says a statement can be tested by whether it is true "including places where nobody put it in". In each place the premise already contains the pair: 1+J is cos θ, γ or R/μ−1, and p·J(p/q) is half the χ² integrand. The statements cannot fail there.
- *Required:* label each item "known", "known, in new variables" or "believed new", and reword l.128.

**P1-2. Proposition 7.4 is a published result without a citation** (l.809–824, Eq. (7.10); item 5 at l.169).
- The family N = A + (1−A)√(1−2μ/R) over Schwarzschild's spatial geometry is the general solution of the same two conditions in Dadhich, Kar, Mukherji and Visser, Phys. Rev. D 65, 064004 (2002). Their κ and λ are A and 1−A.
- It is also the second metric of Casadio, Fabbri and Mazzacurati, Phys. Rev. D 65, 084040 (2002). They write it in terms of γ with A = 1−1/γ, which is the paper's γ = 1/(1−A) at l.824.
- I cite both papers from memory; the author should verify them.
- *Required:* cite them, and limit the claim to the parity reading (A = 0 means N is odd under z → 1/z).

**P1-3. Proposition 9.2 lacks its literature** (l.971–986, Eq. (9.6); item 6 at l.170).
- Twice J̄ is the Bogoliubov–Kubo–Mori version of the quantum χ² divergence. Its role as the second derivative of relative entropy is standard. Upper bounds on relative entropy by quantum χ² divergences are, to my knowledge, also known.
- Starting points, from memory: Lesniewski and Ruskai, J. Math. Phys. 40, 5702 (1999); Temme et al., J. Math. Phys. 51, 122201 (2010).
- *Required:* cite the literature and state what is new.
- *Suggested:* say whether the sharper bound of Theorem 9.1(d) extends. For σ = diag(0.9, 0.1) and ρ = |+⟩⟨+| I find S = 1.204, 2J̄ = 3.151 and ln(1+2J̄) = 1.423, so it holds in that example.

**P1-4. The "because" in the abstract is stronger than what is proved** (l.108, l.168, Theorem 6.4(c) at l.678–691).
- The theorem is a degree count: F·J(J+2) is a polynomial in J that stays bounded at infinity, so it is constant.
- l.691 verifies the premises (simple poles, t⁻² fall-off) by reading them off Eq. (6.4), the formula they are meant to explain.
- *Required:* take the poles and fall-off from an independent source, such as factorization and the known large-momentum behavior of tree gravity amplitudes. Otherwise, phrase the result as uniqueness only.
- *Required:* state that, with the naming of s, t, u fixed, premise and conclusion both fail for the other two helicity patterns of remark (ii) (l.617), where the amplitude grows with t.
- The framing is otherwise honest. The paper presents pole uniqueness, "not evidence of a hidden dynamics" (l.691), and denies any equivalence with two-dimensional gravity (l.703).

## 4. P2 findings (minor)

### Paper versus package

**P2-1. The caption of Table 15 is wrong for two rows** (l.1090). It says "None" means no failure "in exact arithmetic".
- The 625-point row (l.1097) is decided at 1e-45 in 50-digit floating point (`build_fixtures.py` l.312–313, 318).
- The 2000-pair row (l.1106) computes D with 50 digits and a slack of 1e-40 (`build_fixtures.py` l.919, 924).
- `published/fixtures.json` l.20510–20519 records "D with 50 digits" beside the limit "exactly".
- "Exact fractions were used wherever the inputs are fractions" (l.1086) needs the same correction.

**P2-2. Two provenance tags disagree.** The same caption marks numbers of cases as [Model input]. `checks.laps.cases` and `checks.triangle.cases` (l.1098, 1100) are tagged [Calculated] in `fixtures.json` l.20394–20399 and l.20409–20414. The cause is the default tag in `build_fixtures.py` l.111. `check_paper.py` l.692–701 misses it because it only asks that each tag in use appear somewhere in the table.

**P2-3. The package contradicts Theorem 5.2(b).** `build_fixtures.py` l.470–471 (published at `fixtures.json` l.6078) and `yinyang_engine.py` l.235 restrict the cosine law to skews that are both real or both imaginary. The paper's general statement is right, and `tests/test_formulas.py` l.359–375 confirms it. The package's loop angle for a turn is offset by 90° from the paper's.

**P2-4. The number check is overstated.** "A script compares every number printed" (l.1086) and `README.md` l.138–139 claim too much. Unkeyed numbers are flagged only if they are decimals, powers of ten, integers above 99, or fractions with a number above 12 (`check_paper.py` l.13–14). The whole-number landmarks at l.169 and l.761 are not compared.

**P2-5. The formula check is overstated.** "83 formulas and statements: all agree with the programs" (`check_paper.py` l.795) means agreement with a stored copy of their own LaTeX (`paper_map.json` l.150–236; `check_paper.py` l.667–679). The link to a mathematical test is by label only (`tests/test_formulas.py` l.1053–1058). The wording of theorems is not compared.

**P2-6. One "largest miss" describes something else.** For the closed walk (l.1100), the figure is only the residual from a pure rotation (`build_fixtures.py` l.446–447, 460). The three routes named in the row are compared separately at 1e-40, 1e-40 and 1e-25 (l.443–445). The printed bound is still true.

**P2-7. Two claims cannot be checked from the package:** limits "set before the runs" (l.1086), and values "found before by a separate program" (`build_fixtures.py` l.1104).

### Package only

**P2-8.** Many values tagged [Calculated] are fractions typed by hand and stored after a test has compared them with a computed value (`build_fixtures.py` l.196–221, 432–453, 681–690, 851–856). None is wrong. `README.md` l.69 should say this.

**P2-9. Two tests are vacuous.**
- `build_fixtures.py` l.404–411 sets two running totals to their expected values and then compares them. The printed 1 and 0 (l.375 of the paper) are confirmed separately by a winding count (`tests/test_formulas.py` l.946–948).
- The radar-echo comparison in `build_fixtures.py` l.829–836 sets γ = 1 and compares a number with itself. It is not printed in the paper.

**P2-10.** Run in place, `tests/test_check_paper.py` skips three tests on the real manuscript (l.365), and `tests/test_formulas.py` checks table numbers only (l.872, 1020). Both look for `companion_code/paper/main.tex`. Inside `reproduce.py` nothing is skipped.

**P2-11.** `reproduce.py` compares only `fixtures.json` with the published copy (l.226–235). The paper's six figures come from `paper/figures/make_figures.py` and are neither regenerated nor covered by a checksum.

**P2-12.** The URL in Appendix C (l.1086) points to a moving branch. Give an archived DOI or a commit hash.

### Paper text

**P2-13.** In Theorem 5.2(b) (l.442–445, 458), ζ_j is fixed only up to sign. Changing ζ₁ to −ζ₁ sends W₁ to −W₁ and φ to φ+π. Only the product W₁W₂ cos φ is well defined, so state the convention.

**P2-14.** "Blind to the names of the particles" (l.693) holds for {J,z} at fixed z. The amplitude is not blind: each helicity pattern selects the invariant of its like-helicity pair and has its own z.

**P2-15.** Eq. (9.5) (l.959–969) is marked [Assumed], and the section itself argues that the assumption fails for the whole field. A numbered formula for horizon entropy invites quotation without its premise. I recommend reducing it to a remark in Section 10.

**P2-16.** "Only the vacuum is unchanged by boosts" (l.969) needs "among normal states" and a source.

**P2-17. Sources or names are missing** for:
- the force at infinity (l.752);
- the static vacuum equations (l.803–807);
- the scaling invariance in Lemma 5.1 (l.414–418), known in control theory as Bristol's relative gain (1966, from memory);
- the "scalar field" law (l.841, 1051), a conformally flat theory of Nordström type. Other scalar theories do bend light.

**P2-18.** Theorem 4.1(d) gives only one pair of examples. The general rule is short. Loops round 0 act as α and loops round −2 as β, in order and in either direction. The winding numbers then fix k only modulo 2, with k ≡ n₀.

**P2-19.** Symbols are overloaded. A is a function, a table, an amplitude and a constant. D, S and R each have two or three meanings. β has five (l.370, 652, 701, 817, 860).

**P2-20.** "Yin/yang", "trade", "price", the title of Section 6, and the emphatic "one times" (l.108, 965) are unusual for this journal and hinder reading.

## 5. Verification of the key identities

I checked these by hand derivation and hand arithmetic.

- **Hyperbola and real lines** (Eqs. (1.2), (2.2), (3.1)): correct. Im J = sinh u · sin θ vanishes only for |z| = 1 or real z, which gives turns, boosts and trades. The swap z → 1/z keeps J and reverses W.
- **Loops** (Theorem 4.1): correct.
  - Round both branch points, J and W return and ∮dJ/W = ±2πi.
  - Round J = 0 alone, W → −W, and from z = 2 the integral is −2 ln 2.
  - For |z*| > 1, going round 0 and then −2 gives k = −1; the reverse order gives k = +1.
- **Composition** (Eqs. (5.3), (5.4)): correct for all tables with no zero entry.
- **Wigner rotation** (Eqs. (5.9), (5.12)): correct, including orientation.
  - For z = 2 and 3 at 60°, both formulas give sin ω = 0.2618.
  - For two legs with z = 4, ω = 39.60°, equal to the triangle's area.
- **Gluons** (Eq. (6.3)): correct and correctly assigned. A(1⁻2⁻4⁺3⁺) has size |s/t| = 2/|J_t|, and A(1⁻2⁻3⁺4⁺) has size |s/u| = 2/|J_u|.
- **Gravitons** (Eq. (6.4)): correct. 4κ²|s|/|W|² = κ²|s|³/|tu| with κ² = 8πG. This agrees with the BGK form and with the forward limit 8πGs²/|t|.
- **Schwarzian** (Eqs. (6.7), (6.8)): correct. {J,z} = −6/(z²−1)², z²{J,z} = −3/(2W²), and the factor is 8/3.
- **Schwarzschild** (Eqs. (7.3)–(7.8)): correct.
  - N = J/W and R = (GM/c²)(2+J), with landmarks at J = 0, 1, 2, 4.
  - The interior is J from 0 to −2, with maximal proper time πGM/c³.
  - dR/dl = N and c²dN/dl = GM/R².
- **Solar system** (Table 11): correct. Weak-field formulas reproduce the first row. The comparison laws have (β, γ) = (½, 0), (½, −1) and (0, 1), giving Mercury factors ½, −1/6 and 4/3, as printed.
- **Mass shell** (Eq. (8.1)): correct.
- **Dissipation** (Eqs. (9.2)–(9.4)): correct, including D ≤ 2E_P[J], the sharpness of the factor 2, D ≤ ln(1+2E_P[J]), and the remainder ε/(3(1−ε)²).
- **Quantum states** (Proposition 9.2): the proof is correct.

## 6. Engineering and reproducibility

Environment: Python 3.14.6, mpmath 1.3.0, macOS arm64, without `-O`.

| Command | Observed |
|---|---|
| `python3 companion_code/reproduce.py --from-scratch /tmp/ref_yy_opus_out` | `EVERYTHING PASSED (22 s)`, full output below |
| `python3 companion_code/check_paper.py` | 353 printed numbers with 340 different keys, 16 tables, 83 formulas and statements: all agree with the programs |
| `python3 companion_code/tests/test_formulas.py` | 29 tests, 0 failed, 0 left out |
| `python3 companion_code/tests/test_check_paper.py` | 63 tests, 0 failed, 3 left out (P2-10) |
| `python3 companion_code/tests/test_programs.py` | 72 tests, 0 failed, 0 left out |
| `python3 companion_code/tests/test_reproduce.py` | 12 tests, 0 failed, 0 left out |
| `shasum -a 256` on the 20 listed package files, after all runs | all 20 match `SHA256SUMS` |
| `shasum -a 256` on the regenerated `out/fixtures.json` and `out/TESTS.txt` | `5e742266…` and `9ca6a625…`, both identical to the published files |

```
The Double-Entry Hyperbola: everything computed again from the programs
Python 3.14.6 with mpmath 1.3.0 on Darwin arm64, one thread; 20 files of the package agree with SHA256SUMS
PASS  tests and numbers: 496 tests passed, 0 failed
PASS  the same a second time: 496 tests passed, 0 failed
PASS  both runs give the same bytes: 3 files
PASS  the new numbers are the published ones: 7474 numbers, 7198 [Calculated], 276 [Model input]; the two files are the same byte for byte
PASS  tables: 48 CSV files
PASS  formulas on random numbers, and every printed number a second time: 29 tests, 0 failed, 0 left out
PASS  a damaged manuscript is noticed: 63 tests, 0 failed, 0 left out
PASS  bad input and wrong rules are noticed: 72 tests, 0 failed, 0 left out
PASS  runs that must be refused are refused: 12 tests, 0 failed, 0 left out
PASS  the manuscript against the new numbers: 353 printed numbers with 340 different keys, 16 tables, 83 formulas and statements: all agree with the programs
PASS  figures: 7 figures
EVERYTHING PASSED  (22 s)
```

**Is any number hardcoded, cached, circular or mismatched?**
- **Cached:** no. `reproduce.py` copies programs, tests and the manuscript, never `published/`.
- **Hardcoded:** many exact values are typed in, each gated by a test (P2-8).
- **Circular:** two vacuous tests. The one behind printed values is backed by an independent check (P2-9).
- **Mismatched:** no printed number. Three descriptions are wrong (P2-1 to P2-3).

The second routes in `test_formulas.py` do not use the engine. This is stronger verification than most submissions offer.

## 7. What is proved, standard, new and open

| Statement | Status |
|---|---|
| Props. 2.2–2.4, Thm. 3.1 | Proved. Standard properties of the Joukowski map. |
| Prop. 3.2 | Proved. Standard massless two-body kinematics in the variable 2t/s. |
| Thm. 4.1 | Proved. Monodromy of arccosh; part (d) is a useful explicit statement. |
| Lemma 5.1, Thm. 5.2, Cor. 5.3 | Proved. Laws of cosines and d'Alembert's equation, well packaged. |
| Thm. 5.4, Cor. 5.5 | Proved. Borel–Thomas–Wigner rotation, credited. |
| Thm. 6.1 | Proved from Parke–Taylor and KLT. Restated. |
| Prop. 6.2, Cor. 6.3, Thm. 6.4 | Proved and elementary. The pairing with the amplitude is the one item that may be new. |
| Thm. 7.1, Cor. 7.2, Prop. 7.3 | Proved from Schwarzschild's metric. Textbook content. |
| Prop. 7.4 | Proved. Already published (P1-2). |
| Thm. 8.1 | Proved. Special relativity, credited to Milne and Bondi. |
| Thm. 9.1 | Proved. Standard χ² bounds; part (e) gives an explicit constant. |
| Prop. 9.2 | Proved. Known territory, not credited (P1-3). |
| Eq. (9.5) | Not proved. Conditional on an assumption that fails for the whole field. |

**Novel synthesis or structural reading.** One variable lines up three triples: the scattering channels; outside, inside and negative mass; and free, bound and negative energy. The swap z → 1/z gives a clean parity reading of the clock law. The Schwarzian pairing belongs here too. I know of no earlier statement of it, but I did not search. The reading is correct and modest, and it predicts no new number.

**Open.** The paper lists its open problems honestly (l.991–1008): more than four gravitons, Kerr, and quantum fields on horizons. It supplies no dynamical principle, no value or sign of G, no value of α, and nothing on gravity at high energy. I would add the logarithmic bound for non-commuting states (P1-3).

## 8. Limits of this review

- The review environment allowed only the package's own scripts to run, so no independent code of mine was executed. My independent checks are by hand.
- I had no network access. DOIs, the literature I cite and the GitHub link were not looked up.
- I did not rebuild the PDF or the paper's figures, because those scripts write into `paper/`. I read all 34 pages of the PDF against the source and checked the figures by eye.
- I did not test the README's claim of byte-identical results on Linux.