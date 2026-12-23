# Referee report

**The Aperture Law, Conscious Binding, and Continuity** · Jonathan Washburn · 22 December 2026

| Decision | Verdict |
|---|---|
| Theory / Claims Verdict | **MAJOR REVISION** |
| Engineering / Mathematical Utility Verdict | **BUILD ON** |

The core finite constructions are reproducible. I recovered the ten-exchange trajectory, the reference-versus-decoy separation, both embedded clusters, and all nine continuity rows. I found **four blocking faults** in the submitted claims and their support. A purification example admits the factorization it purports to exclude. Aperiodicity does not imply lag washout. A rational minimum can be reported as exactly one despite leakage. The proof of the self-loop counterexample assigns the failure to the wrong streams. None requires abandoning the main finite examples.

The engineering verdict applies to the finite circuit examples, rational return-stream extraction, and small-hypergraph calculations. I would reuse these with regression tests. I would withhold certification of general norm extrema, arbitrary-input participation, and semantic manuscript consistency. The results provide no empirical test of consciousness, clinical status, cosmology or survival.

I read the supplied source and code, including all 18 section files, bibliography, four test modules and both test stubs. I used only the submitted materials and the requested reproduction output. Literature judgments below concern mathematical attribution and the supplied bibliographic record. I did not consult external articles, check DOI destinations or establish publication priority.

Citations use file-local, one-based lines. Section filenames are under `paper/sections/`. Code filenames are under `companion_code/`. **Engine**, **Builder** and **Checker** abbreviate `aperture_binding_engine.py`, `build_fixtures.py` and `check_paper.py`. The referee's calculations and transcript are in `referee_checks.py` and `referee_checks.txt` at the workspace root.

## P0 · Blocking faults

### P0.1 · The full-space purification counterexample fails

**§3.1, immediately after Theorem 3.2, `03_share.tex` lines 37–41, PDF p. 8.** The support-isometry argument is correct. The sentence denying any product of integers at least 3 and 2 dividing 8 is false. Take \(A=\mathbb C^4\otimes\mathbb C^2\) and identify \(|2i+j\rangle=|i\rangle|j\rangle\) for all four values of \(i\). The displayed state already factors as

\[
\left(3^{-1/2}\sum_{i=0}^{2}|i\rangle_R|i\rangle_{A_R}\right)
\otimes
\left(2^{-1/2}\sum_{j=0}^{1}|j\rangle_O|j\rangle_{A_O}\right).
\]

The fourth basis vector of the first factor is unused. A six-dimensional support need not fill the ambient product.

**Repair.** Keep the isometry on the support. For a counterexample within qubit-register dimensions take \((\dim R,\dim A,\dim O)=(4,16,8)\) and the normalized sum over \(0\le i<3,0\le j<5\) with aperture label \(5i+j\). The product marginal has ranks 3 and 5. Embedding both purifiers as tensor factors of the entire register would require dimensions at least 3 and 5 with product dividing 16. No such pair exists. An isometry from the rank-15 support still works. Also change “attained whenever” at line 11 to “attainable when”. A sufficiently large aperture can still be uncorrelated with R if O purifies R.

### P0.2 · Aperiodic signs need not wash out

**§8, Remark 8.5(2), `08_coherence.tex` lines 107–114, especially 111. Compare §13.4, `13_scope.tex` lines 33 and 37, and README line 77.** The deterministic implication in Theorem 8.4(c) is fine. The asserted behavior of arbitrary aperiodic sequences is false.

In the standalone two-spoke construction of `09_histories.tex` lines 7–14 and 29, put \(d_j=-1\) at positive perfect squares and \(+1\) otherwise. Use \(x_j=d_j\alpha_j\) and \(y_j=d_j\beta_j\). Both sequences are nonperiodic even after any finite prefix. Otherwise dividing by their periodic base would make the square indicator eventually periodic despite its unbounded gaps.

Through round \(m\), each coordinate differs from the periodic one at \(O(\sqrt m)\) places. Each flip changes at most two half-differences, each entering at most two summands per lag. All terms are bounded. Thus each lag average changes by \(O(m^{-1/2})\). Along \(m=8(r+1)\) the two lag vectors converge to \((1,-1)\) and \((1/2,0)\). The within-round key alone spans every triple cut and has weight tending to \(1/4\). I obtained **0.1925730703, 0.2285838124, 0.2423159000** for that key at 1,032, 8,200 and 65,536 rounds. Those weights are lower bounds on the triple score.

**Repair.** Delete the general aperiodicity claim. Specify the sign law, fixed schedule, growing streams and mode of convergence for any stochastic replacement. For a fixed coordinate of i.i.d. fair signs the separated products have zero mean and a bounded number of dependent neighbors per summand, giving variance \(O(1/n)\). Extending this to a growing family of keys requires control of the maximum. The finite star and shift tests in `tests/test_independent.py` lines 673–683 and `tests/test_programs.py` lines 113–127 supply no such result.

### P0.3 · Exact rational Gram extrema can silently lose a real leakage

**Engine lines 840–880, specifically 862, 872 and 880. Appendix C, `c_checks.tex` line 6, README lines 37 and 87. See also `tests/test_programs.py` lines 87–111.** The diagonal entries are stored exactly, but `min` and `max` compare them through `key=high` at 50 decimal digits. The same loss occurs across prefixes.

Start three orthonormal inputs on accounts 3, 4, 5. Let \(B=\{3,4,5\}\), \(N=10^{30}\), \(s=(N^2-1)/(N^2+1)\), \(d=2N/(N^2+1)\). Rotate accounts 4 and 6 by the rational orthogonal matrix \(\left(\begin{smallmatrix}s&-d\\d&s\end{smallmatrix}\right)\). The terminal compressed Gram matrix is exactly \(\operatorname{diag}(1,s^2,1)\). The minimum must be \(1-d^2<1\), a loss of about \(4\times10^{-60}\). I observed `_gram_extrema == (1,1)` and `least_weight == 1`. The basis state on 4 directly gives \(s^2\). The inverse rotation also defeats the prefix maximum. Both errors recur at \(N=10^{80}\).

**Impact and repair.** A caller testing C3 by equality to 1 gets a false positive. The published signed-permutation rows use only zero and one for these extrema and survive. Use native comparisons whenever all candidates are integers or fractions, at both reduction levels. For exact C2/C3, checking the complementary transfer matrix for zero at the required prefixes avoids any spectral tolerance. Label general eigensolver output approximate and add the two leakage regressions. The rational bottleneck and strict-superset order tests exercise different code and passed.

### P0.4 · The self-loop proof names the wrong failing key

**§12.4, `12_continuity.tex` line 148. Appendix B.3, `b_continuity_proofs.tex` lines 46–52, especially 52, PDF p. 52. Builder lines 831–841 and `tests/test_independent.py` lines 701–706.** The example's final verdict is correct. The stated mechanism cannot occur. The prefix order is 6, 4, 5 around hub 3. The self-exchange at 3 breaks the transition from 5 to the next 6. There is no prefix pair 5→6, and deleting the excursion through 4 cannot delete such a pair.

For an input placed only on leaf 5, the independent trace gives the following values. Each pair of leaf numbers denotes the two one-leaf interiors at anchor 3. “Idle” counts observations flagged \((1,1)\).

| Key | Before, length | Weight | Idle | After, length | Weight | Idle |
|---|---:|---:|---:|---:|---:|---:|
| 6,4 | 28 | 1/11 | 28 | 27 | 2/11 | 27 |
| 4,5 | 29 | 12/143 | 1 | 28 | 1/11 | 0 |
| 5,6 | 28 | 1/11 | 0 | 28 | 1/11 | 0 |

**Correct proof.** The initial 6-ping sees no amplitude, then the swap 5↔6 hides the input from both the 4- and 5-pings. The failing prefix observations belong to **6,4 and 4,5**. Before insertion only 5,6 is active throughout, leaving the cut isolating 4 uncovered. After insertion 4,5 and 5,6 together span every cut for this input. The key 6,4 remains completely idle for it. For any occupied leaf after insertion, both incident keys have only ordinary periodic observations and collectively cover all vertices. The signed-permutation action prevents cancellation. All seven nonempty support masks pass. The bottleneck stays 1/11, and the total end count changes from 354 to 356. Test the stream lengths, weights and flags in addition to the aggregate verdict.

## P1 · Required scope, attribution and exposition repairs

1. **State the measurement class in Theorem 5.1(c).** `05_dial.tex` lines 19–24 and 47, `00_title.tex` line 19, `01_introduction.tex` line 14. The proof needs an ordinary linear functional of outcome probabilities and admissible aperture measurements closed under compression and independent block sums. Unrestricted finite POVMs and the specified CHSH contractions qualify. Linearity in the state alone is insufficient if “any” includes constrained instruments. For example take a dual-rail Schmidt pair with probabilities 3/4 and 1/4, trivial \(A_0\), \(Y=\pm Z\) and restrict \(M\) to a single sign times \((+1)\oplus(-Z)\). For payoff \(\langle Y M\rangle\), either far sign permits sector optima 1/2 and 1 separately. At \(q=1/2\) their interpolation is 3/4, while the linked sign gives only 1/4. Keep the common-optimizer iff for attained optima and interior \(q\) in the unrestricted class. At the endpoints equality is automatic.

2. **Correct two no-signalling proof steps.** Theorems 6.1 and 6.3, `06_silence.tex` lines 11–16 and 46–57. A late \(R\)-act need not commute with other late \(R\)-acts. Group the entire ordered \(R\)-only subsequence, commute it past the disjoint subsequence and trace it out. For the light-cone argument truncate the circuit at the evaluation cut first. A post-cut swap touching \(A\) can change its later state and does not cancel under a trace over the complement. Only pre-cut gates outside the backward cone may be removed that way. Include the final trajectory segment to each output in the distance inequality. Use the same timed schedule, treatment of ties and local decision rule in both histories outside the intervention. The conclusion at the cut survives. A general dynamically scheduled extension would require a specified scheduling rule.

3. **Correct the key enumeration narrative.** Proposition A.4, `a_streams.tex` lines 98–108 versus `09_histories.tex` lines 15–29 and 54. Hub 3 sees its 4- and 5-pings **before** the incoming 0→3 and outgoing 3→0 bridge in each reference round. The proof gives the opposite order at line 104. After 3→0 the next 0-ping repeats interior vertex 0 before a return to 3, or the word ends. In the embedded history a bath ping follows the bridge. Write its two independent matrices explicitly, since \(P(a,b;s)\) is already defined to start with \(X\). The signed determinant changes sign under coordinate exchange, its absolute area is invariant (line 101). All four internal keys and the resulting formulas survive.

4. **Restrict the degree and threshold summaries.** Remark 8.5(3), `08_coherence.tex` line 112, `13_scope.tex` lines 19 and 33, README lines 71 and 77. Specify equal spoke use, fixed order and voices, the stated horizons, and handle the shorter wraparound stream separately. Proposition A.3 alone evaluates one particular full-length key. A general degree-six vertex gives no such veto. Concatenate \(h_3(0,1,2;16)\), \(h_3(3,0,4;16)\), \(h_3(5,0,6;16)\). Vertex 0 has six neighbors, and the whole scores 3/32, above 1/12. This example lies outside the uniform star. For the matched family with odd \(k\ge3\) every \(0\le\theta<1/8\) separates the six. At \(k=1\), the chosen strict threshold 1/12 excludes the reference itself. State the horizon when saying the classification is unchanged.

5. **Adjust claims about general numerical use.** Engine lines 29–38, 92–125, 179–214, 226–231, 341–376, 488–506 and 809–864. At \(p=10^{-51},V=1/2\) I got `share_uneven = 1`, against **0.624089089746441511006** at 125 digits using both entropy terms. At \(10^{-52}\) I observed a division by zero. Compute the small eigenvalue by rationalization, use stable logarithms and adaptive precision, or reject unresolved regimes. The printed 42-point grid is unaffected. Document the 14-account cut-enumeration limit and the restriction of `takes_part` to at most one input coefficient per occupied account before each event. It rejects mixed rows, appropriately. The fixture builder's basis extrema at lines 773–777 are justified for these histories. General C4 quantifies over superpositions. For scalability, connected components of internal hyperedges at successive weight levels suffice for the bottleneck.

6. **Repair epistemic provenance.** §7, `07_postulate.tex` lines 9–26, §12, `12_continuity.tex` lines 31–41, §13, `13_scope.tex` lines 15–22, Appendix C lines 8–15, README lines 49–59. The two bridges are explicitly **[Postulate]** in the paper. Builder line 758 also labels the mathematical continuity rule **[Postulate]** in `published/fixtures.json` lines 6032–6036 and `published/PAPER_KEYS.txt` line 597. The prose explicitly withholds this third bridge. Replace it with the quantified mathematical C4 definition, describe it as chosen and tag its evaluation **[Calculated]**. Keep the whole's conditional rule distinct from its computed threshold truth value (Builder lines 750–753). Describe the rule for case counts consistently, e.g. Builder lines 580 and 620 tag 502 as calculated and 3,756 as input. The five macros exist at `paper/preamble.tex` lines 115–120. **[Estimated]** is unused and **[Assumed]** covers physical premises. The assertion of explicit labeling on every quantitative block in `01_introduction.tex` line 44 and Appendix C line 9 overstates coverage, e.g. `06_silence.tex` lines 19–25 and 39. A keyed value renders only its second argument.

7. **Narrow the checker guarantee and add regressions.** Appendix C line 19, README line 81, Checker lines 360–403, 556–565, 604–639, 662–719 and 735–769, `paper_map.json` lines 207 and 232–240. Each of the following isolated in-memory mutations passed the full supplied map with zero defects.

   | Changed item | Source | Reason |
   |---|---|---|
   | Replace the identity macro by `\def\val#1#2{-#2}` | preamble line 115 | The checker validates matched declarations without requiring their presence |
   | Change “if and only if” to “only if” | Postulate 2, `07_postulate.tex` line 20 | Locked header and math omit the connective |
   | Swap input and calculation tags in the caption | Table 2, `04_sides.tex` line 56 | Presence of both tags passes without checking their association |
   | Replace the first `<10^{-13}` by `-(1/10000000000000)` | Remark 5.3, `05_dial.tex` line 65 | The closed-form path accepts an absolute discrepancy of \(2\times10^{-13}\) before enforcing the inequality or sign |

   As a positive control, changing the first 0.69956 to 0.69957 was caught. Require the bound relation before parsing alternative expressions, enforce the sign, lock the full biconditional, require unique macro definitions in a documented TeX subset and associate tags with columns. Also compare tolerance metadata literally. `reproduce.py` lines 127–155 accepted a change from `tol=1e-12` to `2e-12` in my minimal test. This weakness had no effect on the byte-identical run.

8. **Describe the actual validation routes and precision.** Appendix C lines 3–6 and 19, README lines 37–47 and 93–95. Builder lines 91–96 print only two significant digits of residuals, lines 108–125 snap tiny exports to zero, and lines 935–936 omit the meta keys from the index. `tests/test_independent.py` lines 401–443 use binary64 for the angular sweep and local unmarking, despite the blanket 50-digit statement. The engine's `signature_of` optimizes the near side at two fixed far axes. The theorem supplies global optimality here. The Bell-pair fixture at Builder lines 356–375 substitutes the analytic optimum, and the independent test sweeps a reduced one-angle problem. The 99 late acts cover real rotations only (Builder lines 397–408). The engine-free suite reads generated fixtures, compares two independent extractors with a shared scoring routine at lines 499–512, and directly reconstructs the large reference only at \(k=257\) at lines 545–564. The other suites include engine imports. The README test samples 11 numerical strings (`tests/test_check_paper.py` lines 5–7 and 363–381). Preserve these useful checks and state their scope.

9. **Make the public LaTeX source buildable.** `paper/main.tex` lines 2–6, `paper/recognitionphysics-paper.sty` lines 6–9, `00_title.tex` line 3, `paper/figures/make_figures.py` lines 1–3, 22–36 and 352–361. The directory lacks all nine font files referenced by local path and the requested brand PDF. The four composite figure PDFs and the finished paper PDF are present. Supply the assets or working fallbacks and a reproducible figure recipe. The generator mentions an absent model directory and actually falls back to the published companion fixture. README line 19 correctly excludes PDF compilation from the numerical run.

10. **Tighten attribution and operational language.** §2 Table 1, `02_setting.tex` lines 45–53, §4, `04_sides.tex` lines 51–53, 82 and 108–110, §14, `14_related.tex` lines 6–12. The local classical CHSH bound requires local responses and independent settings, as correctly stated in §6 line 100. A shared quantum past can exceed 2. Outside overlap equals joint fringe visibility in the specified balanced recombination experiment. Separate meetings alone do not ensure independent product markers. A side-changing operation can still happen to produce the displayed state family. Replace categorical exclusions by sufficient hypotheses. Describe IIT exclusion among overlapping candidates, allowing spatially disjoint complexes, and avoid suggesting a single complex for an entire universe. Cite precise theorem locations for the separability and trace-form characterizations (`references.bib` lines 110–135), and distinguish the hypergraph extension from the standard single-linkage references (lines 317–335). Give direct credit for the number-superselection setting and the fermionic-swap example or identify these as elementary derivations here.

## P2 · Minor polish

1. **Remove review shorthand.** README line 95 and `tests/test_independent.py` lines 492 and 519 retain internal issue identifiers such as “P0-3” and “P1.9”. Name the cases by the behavior under test. The comment at line 408 points to Theorem 5.2(d). The ten-exchange statement is Theorem 5.4(d) (`05_dial.tex` lines 90–105). Example 5.2 is the Bell-pair counterexample.

2. **Align the glossary with the definitions.** `02_setting.tex` lines 45 and 53 should give the universal normalization \(2S(R)\) and the threshold as well as the superset test. At `03_share.tex` line 73 specify a local channel with an initially independent dilation ancilla. An initially correlated outside register may import correlations. At `a_streams.tex` line 37 give the last contact a null successor fixed by the permutation.

3. **Qualify short descriptions of the dial.** `01_introduction.tex` line 31 and README line 7 should retain the one-excitation encoding, empty receivers and equal-angle setting from §5.1. Specify the particular early interchange when quoting the positive bias. The identity act has zero bias at any time. At `05_dial.tex` line 80 the conditional states coincide when \(s=0\), including the outside mark at \(V=1\). At line 125 “zero disturbance” applies to the reduced block state and subsequent statistics. Reading the flag dephases a global coherent superposition if the outcome is discarded.

4. **Use exact inequality language.** `06_silence.tex` line 61 should say “bounded above”. Line 66 permits equality, attained at lines 90–91. Line 102 should stipulate the balanced, orthogonal-aperture family and a rival whose range contains the observed value. Monotonicity with given endpoint bounds need not exclude jumps. The example \(\sqrt2(1+V)\) also takes values below 2. At `12_continuity.tex` line 139 C2 implies injectivity and is stronger. A projected map \(\delta\mapsto\delta/2\) is injective and fails C2.

5. **Make figure descriptions literal.** The rival in the caption at `05_dial.tex` line 158 is “dash-dot-dot”. The recipe at `paper/figures/make_figures.py` lines 92–93 uses one dash and one dot per cycle, also the pattern type of the black curve. Use a second dot or edit the caption. README line 90 and `companion_code/make_figures.py` lines 1–8 say the SVG curves come entirely from CSVs. Lines 151–157 and 168–177 calculate the early bias and hard-code the zero and threshold lines. Record these analytic overlays in the description.

## Verification ledger

### Submitted verification

I ran the requested command from the workspace root.

```sh
python3 -B companion_code/reproduce.py --from-scratch <referee-tmp> --paper paper/main.tex
```

Exit status **0**. The runner reported **EVERYTHING PASSED** in **9.5 s** with Python **3.14.6**, mpmath **1.3.0**, Darwin arm64, single-threaded. The following results separate the runner's checks from my additional comparisons.

| Check | Observed result |
|---|---|
| Package manifest | 20/20 files verified. I also recomputed every digest in both manifests, 20 package entries and 59 run entries. |
| Internal engine tests | Two builds, each 178 passed, 0 failed. These repeat the same tests. |
| Output identity | Both builds produced identical bytes for `fixtures.json`, `TESTS.txt`, `PAPER_KEYS.txt`. The runner compared regenerated fixtures to publication. I byte-compared all three to `published/` as well. |
| Named numeric leaves | 626 total, 479 **[Calculated]**, 147 **[Model input / derived bound]** |
| Numeric occurrences including tables | 6,450 total, 2,061 **[Calculated]**, 4,389 **[Model input / derived bound]**. This counts repeated fields and numeric labels. |
| Additional test suites | 9 independent, 27 manuscript/README, 28 adversarial engine, 11 runner refusal/diff. All 75 passed, 0 left out. |
| Manuscript map | 424 keyed occurrences, 317 distinct keys, 9 tables, 75 displayed formula records and 44 statement records. The reported 119 combines the last two categories. Also 5 exact snippets, 55 required keys and 0 allowlisted unkeyed numbers. |
| Derived files | 30 CSVs with 563 data rows. I checked row widths and parsed the 6 SVGs as XML. The paper uses 4 separately generated composite PDFs. |

### SHA-256 record

The `run/` prefix below denotes `<referee-tmp>/`. Its `paper/main.tex` is the expanded TeX used by the checker. The original entry file has a different digest. The output manifest and report hashes identify this particular run, including timing.

```text
f80edd2c6a8d8a6fc8e6983120870f17968cac9a4e9507a83db9cfc9d9b40e55 paper/main.tex
074eb0c0228e0db918863d915f2f7aeb2bdce92823499fffc45d311852272e39 paper/main.pdf
e0062f36b42ea1f8ce1c0df727713460dafbfa6d9299498c498a41b4c3cf49b4 paper/references.bib
38d7110608c6fac376bdbdce1b572ba70c204b7bfb5633df097b98363e6bf382 companion_code/SHA256SUMS
f0e27150e4758f50366429fbce8d045d71f9cf4ca1f42c88d540f004ab87679e companion_code/paper_map.json
3fab4055c41a6281d2969be8c8546052c4e311deb907d22d9dd3b9e683534bf7 companion_code/aperture_binding_engine.py
01251600ee23cc5aaa64e171573ba11ce83c174821447636cace216c9eba25a4 companion_code/build_fixtures.py
4ecb5c38fb2d864bf2e0c8c1788bd26e9a55a2f095166960ca236ebcd81e0e44 companion_code/check_paper.py
c2e011106907f9da5d5134e5e2c568c273e4640c0a26512e70169404ac4e8f0c companion_code/reproduce.py
9abc4025718d8dd59abf4ec99faf3ad089a7292d98dab2f121eb7369284ef0ab run/paper/main.tex
151613a8fd767a5c1ea3d6ed5c9c3029ccce53d3ce7c64e20ead46338d67799f run/out/fixtures.json
26b58ff665d85a6c1430c6c82dd3b67420e66dbd0db278eb279e5172e7024998 run/out/TESTS.txt
3d4e4c308f578cf8a86789eb4111503ba1905104ea5f8961e64c6a723eab44de run/out/PAPER_KEYS.txt
f4f31ab980a57f1b5066811bb8d7155c3f1f1711555316083164bf5fc18b14b0 run/REPORT.txt
35fc686799a1147b39549d0c811a80ed920aa1a5758303ee16d4624680b879cf run/SHA256SUMS
6dd450bbc126983b5d16b9e098a1bfc1876bc3c268b07552eb574340e42c7514 referee_checks.py
5e1bf5b8544d180d55641a3e4d5cb31ded18be23b7464242b2ef36137749949d referee_checks.txt
```

### Independent checks

I ran the following commands after writing the supplemental tests. The second execution reproduced the saved transcript byte for byte. The script imports the submitted engine, checker and runner for comparison and adversarial calls. Its circuit simulation, forward scan, lag and connectivity calculation, bath generation and support propagation are separate implementations. It records observed defects as well as successful assertions. An exit status of zero for this diagnostic script means it completed.

```sh
python3 -B referee_checks.py > referee_checks.txt
python3 -B referee_checks.py | cmp - referee_checks.txt
```

| Referee script lines | Test and result |
|---|---|
| 21–68, 384–407 | Independent section-level extraction of 424 keyed entries yielded 302 integers/fractions, 94 decimals within half a printed unit, 18 text entries and 10 upper bounds. All agreed. I also compared 315 exact leaves and 318 exact numeric cells with exported values at float precision. Four undetected mutations, one detected positive control and the tolerance probe are detailed in P1.7. |
| 71–145 | Bit-mask simulation of the eight accounts at 70 decimal digits, direct partial traces, conditional unmarking and four CHSH correlators. Four \((V,q)\) cases included \((0,1),(1,0),(0.321,0.82)\) and the worked point. Tested both interchanges at each step 5–10 and unequal turns. Twelve additional complex inputs with an entangled environment, seed 731, gave maximum affine-share discrepancy \(1.35835\times10^{-70}\). Checked conservation and the carrier bound there as well. |
| 409–437, 532–544 | For 24 weight, overlap and phase combinations I computed the Pauli tensor, its spectrum and an attaining choice of axes. Maximum discrepancy \(5.34553\times10^{-51}\). Sampled 201 angles at each of 6 erasure settings on the reduced Bell problem. Also checked the restricted sign example, a single rail, tiny probabilities and four triple horizons. |
| 149–265 | I scanned active paths forward, retained only hyperedges fully inside each candidate set, expanded these to weighted cliques, and used maximum bottleneck paths. At any positive level the graph is connected exactly when every cut is spanned at that level. This tests the engine's explicit cut enumeration using a different algorithm. Rebuilt 6 histories at each of 4 horizons, checked all end counts and scores, and compared every one of the \(6\times256=1,536\) subset scores at \(k=3\). |
| 250–266, 496–529 | First replaced the bath by swaps to check the exact internal scores. Separately regenerated the full bath using seed 271828, the grid and rejection rule in Engine lines 628–651. All six keys agreed at each long horizon. Maximum absolute weight differences were \(9.494\times10^{-54}\) and \(2.716\times10^{-54}\) or smaller. Compared all 512 subsets at each horizon to within \(10^{-45}\). |
| 267–324 | 200 signed histories on five accounts, seed 816, included self-contacts and longer paths. Compared stream lengths, exact weights and whole scores, then checked the engine's streams and future streams after disjoint commutations. Also tested reversals and joins, shifted voices, square defects, degree six, separated windows, strict superset ties, rational score gaps near \(1.25\times10^{-61}\) and \(1.25\times10^{-161}\), Gram extrema and extreme imbalance. Exact score ordering survived both gaps. |
| 327–381 | Enumerated all seven nonempty input supports per three-input history, compared all nine rows with the published fixtures, checked the witness at 8, 24 and 1,032 rounds and the dead wire at 1,032. Reconstructed interior parking, weak participation for strictly positive split coefficients, the inactive cut and both versions of the self-loop example. |
| 21–34, 439–494 | Found 130 distinct TeX labels, 379 references to 103 labels and 81 citation uses of 39 distinct bibliography keys. No missing, duplicate or uncited bibliography key. In the supplied 55-page PDF all 506 parsed named internal links resolved and I found no “??” in the decoded page text. This was a targeted object and text inspection. I did not rebuild the PDF or perform a raster-level visual inspection. |

**Bath arithmetic.** For the generated matrix with off-diagonal numerator \(c+id\) and squared normalization \(N\), the exact transfer is \((d^2-c^2+2icd)/N\). I multiplied integer complex numerators and denominators before taking the real part, then rounded each response downward to a multiple of \(10^{-65}\). All subsequent lag and graph operations used integers and rational fractions. A per-response error \(\delta\) gives a half-difference error at most \(\delta\), a lag error at most \(2\delta\), an area error at most \(8\delta\) and a weight error at most \(4\delta\). Min and max preserve the error bound. The distances from threshold exceeded this bound. The comparison therefore resolves this finite classification without treating the random bath as an exact symbolic spectrum.

## What survives the audit

### Part I · Exact quantum information within the stated model

**The setup and the Aperture Law.** `02_setting.tex` lines 7–28 and 62–76, `03_share.tex` lines 7–37 and 43–77. Lemma 2.3 follows from disjoint tensor factors or disjoint amplitude coordinates. For finite pure \(RAO\) with \(S(R)>0\), complementary entropies cancel in \(I(R:A)+I(R:O)=2S(R)\). Nonnegativity bounds both shares. Widening gains conditional mutual information divided by \(2S(R)\), giving monotonicity by strong subadditivity and the disjoint bound by complementation. Local unitaries leave the relevant spectra unchanged. Theorems 3.2, 3.3 and 3.5 survive. For a mixed input, purify into the complement before claiming equality. An independent mixed \(R\) tensored with blank \(A,O\) would give sum zero. At \(S(R)=0\) the ratio is undefined. At share one, \(I(R:O)=0\) gives a product, and a Schmidt decomposition across \(A:RO\) yields the support isometry of P0.1.

**Entanglement, entropy and interpretation.** Proposition 3.4 and Remarks 3.6–3.7, `03_share.tex` lines 53–59 and 79–85. Concavity of conditional entropy proves the separability criterion. The example has spectrum \((0.55,0.15,0.15,0.15)\), partial-transpose minimum \(-0.05\), share \(0.14699621034\). Both counterexamples about alternative spectral functionals check out. Dimensional weighting gives sum \(1/2\), and linear entropy gives the claimed strong-subadditivity violation \(1>3/4\). The two GHZ basis choices distinguish equal information amounts from usefulness for a fixed task.

The trace-form uniqueness claim can be checked internally. For fixed distribution \(q\), put \(f(x)=\sum_jg(xq_j)-g(x)\). Its sum over any distribution is constant by product additivity. Comparing a part \(x+y\) with the two parts \(x,y\) makes \(f\) additive on the unit interval. Continuity yields \(f(x)=x\sum_jg(q_j)\). Now \(g(xy)-xg(y)\) sums over every distribution in \(y\) to \(g(x)\), giving \(g(xy)=xg(y)+yg(x)\) by the same argument. Dividing by \(xy>0\) gives the continuous logarithmic equation. Thus \(g(x)=-cx\log x\) with nonzero scale, extended by continuity. This uses all finite product distributions. Conservation alone leaves the functional undetermined.

**Two marks and the CHSH optimum.** Theorems 4.1 and 4.4, Corollaries 4.2–4.3, `04_sides.tex` lines 5–48 and 78–110. The rank-two marginal determinant is \(p(1-p)(1-V^2)\) on the two-state span, with a zero eigenvalue allowed. In the product-marker family the three entropies use overlaps \(V_A,V_O,V_AV_O\). The monotonic branches, endpoints and loss of normalization at \(V_AV_O=1\) follow. For orthogonal aperture records, phase absorption gives singular values \(1,\kappa,\kappa\) with \(\kappa=2\sqrt{p(1-p)}V\). Compression preserves contractions. A constant extremal reading bounds CHSH by 2, and the Pauli case gives \(2\sqrt{1+\kappa^2}\), attained at far axes \(Z,X\). The equivalence between share above half and CHSH violation is specific to this family.

**Dial versus the ten exchanges.** Theorem 5.1, Example 5.2, Remark 5.3, Theorem 5.4 and Proposition 5.5, `05_dial.tex` lines 7–65 and 76–135. The two flags are orthogonal on each side of the transfer and leave the same reference marginal. The binary mixing entropies cancel between \(S(A)\) and \(S(RA)\), giving the affine share for every allowed input. Under the measurement conditions in P1.1, conditioning the near settings on the flag is legitimate. The far settings must be common. In the interior, a weighted sum of the two nonnegative optimality deficits vanishes exactly when both vanish.

For the bare Bell pair the maximum is \(\max(2,2\sqrt2 q)\). Constant settings can achieve 2. Two traceless far settings erase the entire erased-sector contribution, with orthogonal settings attaining the transmitted-sector maximum. At \(q=1/2\) the affine upper bound exceeds the true optimum by \(\sqrt2-1\). In the ten exchanges the erased sector retains the original aperture record. Both blocks optimize at \(Z,X\), so the bound is attained. The inverse conditional mark clears account 5 and exposes the flag on 4. The single-occupation lookup and conditional rotations implement the required readout. The first two turns leave a product across the three parts. The step-5 correlation, step-8 reduction and step-10 recovery yield shares \(1,0.69956,0.80336\) and signatures \(2.8284,2.4495,2.5804\) at the worked settings. The single-account obstruction follows because local number-conserving measurements with separate number-incoherent ancillas induce diagonal effects.

Angle sign reversal changes only a sector phase, and full receivers implement the corresponding hole encoding. Unequal probabilities \(0.1,0.9\) gave share \(0.9475033454\), missing the two corresponding single-angle predictions by \(0.21789756\) and \(0.02245285\). With a single outside rail in a Bell state and a vacuum receiver, the reduced receiver and remaining outside excitation probabilities are \(q/2\) and \((1-q)/2\). At \(q=1/4\) this yields \((1+H(1/8)-H(3/8))/2=0.2945652201\), excluding the proposed linear extension.

**Silence and cost.** Theorems 6.1, 6.3, 6.4 and Proposition 6.2, `06_silence.tex` lines 7–57, 63–81 and 98–116. With P1.2's proof corrections the silence conclusions follow for the fixed circuit and compatible cut. For the specified pre-visit interchange the trace distance is \(q\sqrt{1-V^2}\) and the optimal success probability is half of one plus this distance. I recovered the bias 0.2442993845 after step 5 for both interchanges and zero after each of 8, 9 and 10. Neither orthogonal records nor accumulated correlations provide an acausal channel. The carrier inequality follows from subadditivity and Araki–Lieb, giving \(I(R:C\mid A)/2\le S(C)\le\log_2 d\). The separate many-copy interpretation requires its stated resources. The game conversion and numerical rival rejections concern the given model. A single fitted Bell value supplies no independent validation.

### Part II · Finite history results and the two postulates

**Logical boundary.** `07_postulate.tex` lines 9–45 and `13_scope.tex` lines 15–27. Proposition 7.1 proves the modest claims advertised in its body. A constant false predicate respects end symmetry, and equality and the universal relation give two distinct flat partitions on at least two ends. The biconditional uniquely fixes the perspective predicate once the functional, threshold and universe are fixed. These arguments leave both bridge postulates as choices. No calculation observes feeling or identifies a subject. The hierarchy has no supplied equivalence relation implementing coexperience.

**Gluing and nesting.** Theorem 7.2 and Corollary 7.3, `07_postulate.tex` lines 49–88. An overlapping pair of internally connected sets at the lower of their two positive levels has connected union at that level, since the same internal hyperedges survive enlargement. A strict drop for both sets at their union would contradict that bound. This works across different thresholds for the same weighted family. Proper nesting gives strict decrease. At level \(s=\Phi(B)>0\), the strict-superset test says precisely that \(B\) is a full component of the hypergraph of weights at least \(s\). Restricting to internal hyperedges before expanding to pairwise edges matters when scoring arbitrary subsets. Changing weights by recomputing them after deleting outside events would invalidate this proof.

**The functional.** Theorems 8.2–8.4, Remark 8.5, `08_coherence.tex` lines 7–114 and `a_streams.tex` lines 5–72. The diagonal response is the real part of the product of the transfer factors. For a fixed key, launches one or three anchor positions later are incoming, and a launch two positions later has a different first interior vertex. Thus \(4M\le d_a\), the lag indices are legal and \(4n/d_a<1/2\) for positive-length scored streams. Area is at most 2, so in fact every finite score is strictly below 1. Supports have at least three vertices. Relabelling and disjoint commutation preserve the lists needed by the scan. Post-extraction frame changes telescope to unitary conjugation. Raw account phases telescope around the loop and event phases cancel in each transfer product. This gives no invariance under arbitrary raw basis changes and no invariance of physical interference under all event phases.

Affine coordinates give proportional lag vectors even with offset. A missing directed cut forbids an internal spanning return. Suppressing both lags of one coordinate per crossing key bounds each area by \(2\varepsilon\) and the cut by \(\varepsilon\). Shifted period-four signs have the disclosed non-affine zero at the stated horizons. Equally spaced six-spoke examples gave \(1/16\) and \(257/3096\). P0.2 and P1.4 limit extrapolation.

**Matched histories.** Theorem 9.1, `09_histories.tex` lines 31–59 and 85–98, Propositions A.3–A.4, `a_streams.tex` lines 44–109. For odd \(k\), the full stream has \(n=2k,L=2k+2\), area \(1/2\), weight \(4k/d_a\). The triple's wraparound stream has \(L=2k+1\) and the same area. The reference wraparound is affine and vanishes. The resulting counts and cut values survive P1.3. Each of the six matched histories has \(12m\) events and end vector \(m(6,2,2,6,2,2,2,2)\).

| \(k\) | Rounds | Reference and each detached half | Each of five whole decoys on M | Embedded M | Standalone triple |
|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 1/12 | 0 | 1/16 | 1/8 |
| 3 | 16 | 1/8 | 0 | 3/32 | 3/16 |
| 257 | 1,032 | 257/1548 | 0 | 257/2064 | 257/1032 |
| 2,049 | 8,200 | 683/4100 | 0 | 2049/16400 | 2049/8200 |

Four decoys fail on directed connectivity alone. Only lockstep directly tests the determinant. Diagonal outside kicks carry zero amplitude across the split. A unit basis amplitude can cross mid-bridge in the reference and return at the end of the ping. At both long horizons six of 502 nonsingleton candidates pass. Only \(\{0,1,2,3\}\) and \(M=\{0,1,2,3,4,5\}\) survive the strict-superset test. The inner score equals the reference column. The largest bath-containing scores were approximately 0.000178212603 and 0.000137458761. These are two determinate examples, with no general typicality conclusion.

**Obstructions.** Propositions 10.1–10.2 and Theorem 10.3, `10_obstructions.tex` lines 9–30, 36–59 and 65–78. Reversing endpoints and conjugating by \(X\) preserves every amplitude update. Reorienting all edges upward kills the score despite identical dynamics. Uniform reversal of the triple also scored zero, and the two concatenation orders each gave \(1/16\) at 8 rounds and \(3/32\) at 16. The signed ping acts by \(\operatorname{diag}(s,1)\), explaining the identity over four complete rounds. The two lifts agree for determinant one. For a swap and mixed receiver the extra full-full sign dephases transverse components, leaving transfer matrices \(I_3\) and \(\operatorname{diag}(0,0,1)\). Finally, private pairs per occurrence split the inverse image once two occurrences touch the target. This proves the stated unrestricted coarse-graining obstruction. It leaves physically restricted maps open.

### Part III · Finite worlds and continuity predicates

**Whole-universe classification.** Theorems 11.1–11.2, `11_whole.tex` lines 5–28 and 46–55. For a finite universe with at least two accounts, the strict threshold test is equivalent to an above-threshold internal key crossing every proper cut. Smaller sets fail by convention. A silent account forces zero, as does a missing directed cut in the relevant window. The superset test is vacuous for the whole. The append-only list retains its past end count by definition. None of this gives a physical retrieval procedure. In the five-account example, two separate zero-score windows give \(1/8\) when joined. Adding either missing account alone to the first triple scores zero, and adding both restores the tie. This tests the full superset quantifier and shows that a high window score can coexist with separated periods of activity. The exponential inequality at line 55 supplies no derivation of a missing exchange cut or a cosmological prediction.

**Causal future, handover and participation.** Proposition 12.2 and Theorems 12.3–12.4, `12_continuity.tex` lines 9–50 and 58–120, `b_continuity_proofs.tex` lines 5–41. The two reachability scans commute with swaps of disjoint events. Each swapped gate also encounters the same pre-event endpoint amplitudes, proving invariance of the C4 flags. Reachability can include concurrent branches and diagonal contacts. It does not establish physical transmission or global cessation. Silence plus a positive successor score excludes every old account and hence ownership of any old end.

C1 tests the score only. C2 says the compressed terminal map is an isometry, by norm preservation on all inputs and polarization. The columns can be extended to a basis to implement the proposed decoder inside the target. C3 requires the same norm at every prefix, including time zero. C4 requires, for each nonzero input and each cut, some heavy key with at least one active exchange in **every** observation. The key can depend on the input and cut. A maximum met norm alone cannot decide it. For these signed permutations, a nonzero coordinate cannot be cancelled by another input. The seven support masks exhaust the possibilities, including superpositions. For general coherent mixers, a basis test can miss cancellations.

| History at \(\theta=1/12\) | Score | New ends | C1 | C2 | C3 | C4 |
|---|---:|---:|:---:|:---:|:---:|:---:|
| Active witness, 16 rounds | 3/16 | 128 | Y | Y | Y | Y |
| Dead wire | 3/16 | 128 | Y | N | N | N |
| Parked outside | 2/11 | 134 | Y | Y | N | N |
| Parked inside | 12/97 | 390 | Y | Y | Y | N |
| Fetched back first | 2/11 | 134 | Y | Y | N | Y |
| Sent off at the end | 12/65 | 129 | Y | N | N | Y |
| Swap, empty | 0 | 0 | N | Y | Y | N |
| Dead wire, empty | 0 | 0 | N | N | N | N |
| Swap, double park | 0 | 6 | N | Y | N | N |

**Exactly two nontrivial pairwise implications hold universally.** C3 implies C2 at the final prefix. C4 implies C1 by fixing any nonzero input, available by the nonempty input assumption. The nine rows realize every compatible pattern at one threshold and refute the other ten ordered pairs as universal laws. This does not guarantee all patterns at every fixed threshold. The witness extends to \(m=8(r+1)\) by the swap handover, the internal signed pings, \(8m\) ends, and score \((2r+1)/(4(2r+2))\ge1/8\). Each within-round key meets every occupied input support.

**O1–O6 and the limits of C4.** `12_continuity.tex` lines 131–155 and Appendix B.3, lines 44–52. Empty, outside-only, self-only, one-way and one-account schedules lack the requisite internal returns. The spinor observation is an analogy. Finite labels obey the pigeonhole bound. A single excitation over \(n\) modes has accessible classical information at most \(\log_2 n\) bits in the stated ensemble model. Distinct multiples of one vector do not give distinct normalized rays. Norm conservation forbids two simultaneous disjoint majorities, and preservation of inner products forbids cloning distinct nonorthogonal rays.

The self-loop conclusion survives with P0.4's proof. The inactive second cycle gives score \(1/8\) with all four tests true despite no active crossing into its three private leaves. The split-copy handover is isometric because the three columns are orthogonal and the two halves of the middle coordinate add to its proper weight. After the first 16 rounds the middle swaps leave only the small components in the second active block, with the split component on 9 available throughout. Every nonzero input hits the necessary keys for \(0<\varepsilon<1\), while the participating squared norm can be as small as \(\varepsilon^2\) for unit inputs. At zero the parked example fails C4. Thus even joint success establishes only the specified finite support and recoverability properties.

### Credit, scientific significance and decision boundary

The main credit assignments in `14_related.tex` lines 5–12 agree with the mathematical reductions above. Pure-state duality, strong subadditivity and weak monotonicity do the work in the share law. The Bell argument uses CHSH, the Horodecki correlation-tensor maximum and the Tsirelson endpoint. The dial is a flagged erasure channel, early discrimination uses Helstrom, and the capacity observations use Holevo and no-cloning. The manuscript correctly separates the carrier entropy inequality from the entanglement-assisted asymptotic redistribution theorem. The erasure example's strict gap follows directly from incompatible optimal settings. Calling that gap a consequence of a monogamy theorem would require an explicit reduction. The overlapping-set proof uses a weighted hypergraph version of connectivity. The trace-monoid references are apt for disjoint commutations. The component and IIT comparisons require P1.10's qualifications. Citation-key closure is internal evidence only. The package contains no cited full texts against which to establish exact historical priority.

The defensible contribution is a worked circuit with a common optimizing readout, an explicitly chosen finite-history statistic with computable examples and failures, and an exhaustive separation of four chosen mathematical predicates. The numerical threshold, time window, primitive orientation, and rule connecting strict drops to perspectives are consequential choices. The disclaimers in `00_title.tex` lines 19–23, `09_histories.tex` line 98, `12_continuity.tex` lines 153–155 and `13_scope.tex` lines 15–40 should remain. There is no biological validation, clinical discrimination, endogenous schedule, empirical theory of subject identity, or demonstration of post-biological survival in these results.

**Recommendation.** Require the four P0 corrections and the P1 qualifications before acceptance. Keep the finite data and the conditional theorems with their hypotheses. Reuse the independent arithmetic and counterexamples as regression cases. The two submitted directories were left unchanged.
