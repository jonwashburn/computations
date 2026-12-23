# Referee report — The Aperture Law, Conscious Binding, and Continuity

## Verdicts

**Theory / Claims Verdict — ACCEPT WITH NARROWED SCOPE**

**Engineering / Mathematical Utility Verdict — DIAGNOSTIC ONLY**

I would publish the finite mathematical results with the qualifications below. Part I organizes established quantum information results around a worked circuit. The strongest contribution is the analysis of how a particular history score and a support test succeed and fail on explicit constructions. The evidence supports neither experiential identification nor a physical continuity mechanism.

The published numerical examples reproduced. I found two blocking numerical errors outside those examples, including a wrong share for an exactly normalized rational state. Both affect reuse of the engine. Neither refutes the corresponding theorem. The source checker also accepts some changes in mathematical meaning.

Line references use the submitted files. Section filenames are relative to `paper/sections/`. Code references are relative to `companion_code/`, with “engine” denoting `aperture_binding_engine.py`.

## P0 — blocking faults

### P0.1 — Adaptive `share()` can return a wrong answer with exact input

Definition 3.1, `03_share.tex:13–20`. Engine lines 148–163, 307–329, 364–404. `README.md:37` and `tests/test_programs.py:150–163`.

Set \(x=9/(2\cdot10^{115})\), \(y=5/(2\cdot10^{115})\), \(r=x^2+y^2\). With Python `Fraction` amplitudes, in order \(R,A,O\), use

\[
\psi_{000}=(1-r)/(1+r),\qquad
\psi_{110}=2x/(1+r),\qquad
\psi_{101}=2y/(1+r).
\]

All other amplitudes vanish. I checked unit norm exactly. Write \(b=|\psi_{110}|^2,\ c=|\psi_{101}|^2\). The three single-account marginals are diagonal. Independent 650-digit binary entropies give

\[
\operatorname{share}(A)=\tfrac12+\frac{H(b)-H(c)}{2H(b+c)}
=0.76402245702227939819\ldots
\]

At default precision, `share(state,[0],[1])` and `share(state,[0],[2])` **both return 0.5**. The sum test passes. After the first retry, at 120 digits, the probability floor is about \(10^{-228}\). The engine retains \(b+c\simeq1.06\cdot10^{-228}\) but drops \(b\simeq8.1\cdot10^{-229}\) and \(c\simeq2.5\cdot10^{-229}\) separately. I observed entropies \(8.0428373\cdot10^{-226},0,0\). The precision decision uses these already truncated values and stops. Starting at 200 digits recovers the answer. Exponent 235 also fails. At exponent 45 the `mpf` copy returns 0.5 against \(0.76381899250318414156\ldots\).

Require an error budget for all three spectra relative to \(S(R)\), check stability at increased precision and refuse unresolved ratios. Include these cases alongside the successful product-state tests.

### P0.2 — Roundoff creates active participation

C4, `12_continuity.tex:37–41,144–154`. Engine lines 971–997, 1015–1044. `README.md:38` and `c_checks.tex:6`.

Use \(B=\{3,4,5\}\), `start={6:{0:1}}`. On ordered pair \((6,3)\) apply \(P,Q,Q^\top,P^\top\) in that order, then append `three(3,4,5,8)`. Use exact rational rotations \(\left(\begin{smallmatrix}c&-s\\s&c\end{smallmatrix}\right)\) with \((c,s)=(4/5,3/5),(15/17,8/17)\) respectively. The prefix is identity. The input is outside every scored internal ping.

`takes_part(...)[0]` correctly returns false. Changing only the coefficient `1` to `1.0` or `mp.mpf(1)` makes it **true**. The residual on account 3 is respectively \(-5.55\cdot10^{-17}\) or \(6.68\cdot10^{-52}\). The idle count falls from 15 to 0. This example has a single input and no mixed rows.

Require exact support arithmetic for a definitive C4 result, or return indeterminate when zero cannot be resolved. A fixed positive cutoff would change the predicate, as the arbitrarily weak example in §12 demonstrates.

## P1 — required repairs and scope

1. **Make the scope of the checker explicit.** Appendix C, `c_checks.tex:19`, `README.md:88`, `check_paper.py:389–449,575–581,658–663,792–839,855–878`. With the full map, each of these independent in-memory changes produced zero defects.
   - In `00_title.tex:18`, wrap the keyed signature in `-{\val{aperture.history.after_10.signature}{2.5804}}`.
   - In `02_setting.tex:17`, replace the row break in the first column vector by a literal semicolon. The matrix serializer uses the same character for a row boundary.
   - In `09_histories.tex:68,71`, separately replace the keyed \(1/8\) by \(>-1\), or the exact lockstep zero by \(\sqrt2-\sqrt2+1/10^{16}\) with the denominator written out. The first weakens the claim. The second exploits approximate closed-form comparison.

   Preserve grouping and typed matrix boundaries, bind the relation to each occurrence, and require exact treatment or a declared tolerance for expressions attached to exact leaves. Only six macro names are protected. Changing the sign in `\share` at `paper/preamble.tex:104` also passed. Describe the map as a source regression test with finite coverage.

2. **Supply the evidence for the schedule claims.** Theorem 8.2 and Remark 8.5, `08_coherence.tex:69,110–119`, Theorem 9.1, `09_histories.tex:43,54`, Appendix A, `a_streams.tex:44–71,74–104`, `build_fixtures.py:635–674`, `tests/test_independent.py:748–774`. The two cited three-order examples work. The general formula and the exclusion of all parity pairs need a derivation and a defined search domain. I supply both below. Specify which whole-round deletions were tried or remove “many positions.” The even-\(k\) extension needs one sentence. For even \(k\), the within-round and wraparound lags become 2 and 1 modulo 4, reversing the nonzero period-four correlation signs while preserving the absolute determinants.

3. **Retain hypotheses in summaries.** Theorem 5.1(c), `05_dial.tex:19–24,47,61,65`, `01_introduction.tex:14`, `build_fixtures.py:426`, `README.md:7`. For interior \(q\), necessity of an actual common optimizer uses attainment. Restricting the ten-exchange far readings to norm strictly below one preserves the suprema by scaling but removes the maximizer. A common maximizing sequence suffices in general. Say single-rail encoding *can* curve the share. An independent outside rail leaves it constant. In the multi-time extension of Theorem 6.3, `06_silence.tex:46–57`, evaluate isolated records at their writing cut, then use isolation. A later common read time can lie inside the cone.

4. **Harden the numerical input boundary.** Engine lines 29–42, 472–484, 1000–1012, 1062–1089, 1092–1153. With `three(3,4,5,8)` and `{3:{0:float("nan")}}`, containment and participation return true while both extrema reject. Reject nonfinite coefficients uniformly. `least_weight([3,3],[],{3:{0:1}})` returns 2. Canonicalize the account set once or reject duplicates. In Part I an identity `exchange` on the two amplitudes `Fraction(3,5), Fraction(4,5)` raises `TypeError` comparing a fraction to `TINY`. On the `mpf` copy of the rational pair \(((N^2-1)/(N^2+1),2N/(N^2+1))\) at \(N=10^{41}\), the same identity discards the second amplitude and makes an initially unit share undefined. Separate explicit approximation from unitary evolution.

5. **Preserve meaning in standalone data.** Theorems 4.4 and 5.4, `04_sides.tex:82–105`, `05_dial.tex:123–125`, engine lines 511–525, `build_fixtures.py:324–329,347–348,938–941`, `make_tables.py:87,107–109`, `README.md:39,53–61`. The history CSV's `score` uses fixed far readings, with values \(1.4142\ldots,1,1\) at steps 3, 6, 7. A global CHSH optimum allows constant readings and is at least 2. Name the column `fixed_far_score`. The actual axes are \(Z,-X\) in the listed basis, equivalent by outcome relabelling. The whole CSV correctly says `phi_above_theta [Calculated]`. Use that name in JSON too, state the threshold in the standalone export, and retain the experiential inference under `[Postulate]`.

6. **Qualify precise historical priority.** Proposition 3.4 and Remark 3.6, `03_share.tex:58,80`, `14_related.tex:6`, `paper/references.bib:110–135`. The separability and continuous trace-form arguments work independently. The cited page spans are the entire articles. Verify the exact hypotheses and priority before retaining “due to” and “main theorem,” or refer to the related results more cautiously. The supplied bibliography permits an internal credit audit only. I could not authenticate external texts, priority or DOI metadata within the requested boundary.

## P2 — polish

1. `06_silence.tex:100` gives “at most 0.85355.” Write the exact maximum \(1/2+\sqrt2/4\approx0.85355\). The rounded decimal is slightly below the attainable value. Likewise use \(2\sqrt2\approx2.8284\).
2. Engine lines 702–706 still describe a `TINY` tolerance for perspectives. The implementation uses strict dyadic ordering. In `12_continuity.tex:151` retain \(0<\varepsilon<1\) throughout.
3. `00_title.tex:14–22`, `08_coherence.tex:107–126`, `b_continuity_proofs.tex:46–52`. Shorten the dense abstract, separate the limitations into named examples, and put the self-loop counts into a before/after table. The distinction between a changed score and changed participation deserves visual prominence.

## Independent mathematical findings

**Three orders.** In Remark 8.5 write \(b_i=(+,+,-)_{i\bmod3}\) and abbreviate a key by its anchor and two leaves. For \(m=24q+16\), only \(012,345,032\) contribute. The first two streams are \(((-1)^i,b_i)\). The bridge starts with \((+,+)\) and continues with \((b_i,(-1)^{i+1})\). All have \(M=m/2,\ n=6q+2,\ L=6q+4\). Summing the periodic half-differences gives the following rows before division by \(n\).

| Keys | First row | Second row | Weight |
|---|---|---|---|
| \(012,345\) | \((n,-n)\) | \((-2q-1,-2q)\) | \(4(4q+1)/(6m)\) |
| \(032\) | \((-2q,-2q)\) | \((n,-n)\) | \(16q/(6m)\) |

The bridge is necessary and lighter. Thus \(\phi=q/(9q+6)>1/12\) exactly when \(q>2\). I checked \(q=1,\ldots,99,341\), including \(43/393\) and \(341/3075\).

**Two orders.** For the specified signs, fixed directed pings and detached fillers, I enumerated \(120^2=14{,}400\) ordered even/odd permutations per horizon, including equal orders. Recording each key's occurrences within even, even to odd, within odd and odd to even gave 828 distinct patterns. A reverse bridge excursion at 3 can only return via the next adjacent bridge and is flanked at 3 by an incoming and an outgoing bridge half, preventing a disjoint pair. Leaves cannot supply disjoint interiors. The maxima at \(m=1032,1048,8200\) were \(85/1548,43/786,341/6150\). This establishes the finite search result for those signs and horizons.

**A stronger bound for Theorem 8.2.** The unspecific search claim on line 69 can be replaced by a proof that **every finite weight is strictly below \(1/3\)**. For \(M\ge5\), use unnormalized row \((X,Y)=n(C_0,C_1)\). The early and late sample windows are disjoint since \(L\ge n+1\). Each row is separately affine in each sample, so linear bounds reduce to signs. For consecutive first-window signs \(a,b\) and second-window signs \(u,v,w\), put \(P(a,u,v)=\mathbf1_{a=u=-v}\). Directly on the 32 sign choices,

\[
 (b-a)(v-2u+w)/4\le1+P(a,u,v)-P(b,v,w).
\]

Summing telescopes. Negating one window and reversing both windows give \(|2X+Y|,|X+2Y|\le n+1\), alongside \(|X|,|Y|\le n\). The resulting polygon has vertices up to overall sign
\((n,-n),(n,1-n),(1-n,n),((n+1)/3,(n+1)/3)\).
Maximizing the absolute determinant over vertex pairs gives \(2n(n+1)/3\). Hence by Lemma A.1 and \(M\ge2n+3\),

\[
 W\le\frac{8(n+1)}{3\deg(a)}\le\frac{2(n+1)}{3M}<\frac13 .
\]

This is sharp as a supremum. Take \(n=3k-1,\ M=2n+3\) in a two-spoke signed star. Alternate the first coordinate, and for the second concatenate \(n+1\) signs repeating \((-,+,-)\) with \(n+2\) repeating \((-,+,+)\). The rows are \(\pm(n,-n)\) and \((k,k)\). The within-round key reaches the displayed finite bound. I checked the 32 transitions, vertex maxima through \(n=1000\), and the construction through selected \(M\) up to 6001. This refinement is my result for the referee audit.

## Verification ledger

I read `paper/main.tex`, its preamble, all 18 section files, `references.bib`, the companion README, engine, fixture builder, checker, reproduction and export scripts, and all six files in `tests/`. I used local inputs only. I left the supplied sources unchanged.

```text
python3 -B companion_code/reproduce.py --from-scratch <referee-tmp> --paper paper/main.tex
```

Exit 0, `EVERYTHING PASSED`, 16.5 seconds. Python 3.14.6, mpmath 1.3.0, Darwin arm64. Both builds passed 202 tests with zero failures. The separate suites passed 9 independent, 27 checker, 32 engine and 14 reproduction tests, with zero skipped. I rehashed all 20 distributed and 59 generated manifest entries. All matched. The three core files were byte-identical across `out`, `again` and `published`.

| Artifact | SHA-256 |
|---|---|
| `fixtures.json` | `f95669ca11f47414ecfb8297fbc86ffc3c8d86b0bafb3b9be88c9842fc6a86b8` |
| `TESTS.txt` | `28e0393040a13251bf91a38db9c3c68e5c896fb3de72c296c90e41f0387008eb` |
| `PAPER_KEYS.txt` | `3e90f0aa4f291dbc9d3b703db8a1c6d269127af5d69a34bd4d724adcf3a295d3` |
| Submitted `paper/main.tex` | `f80edd2c6a8d8a6fc8e6983120870f17968cac9a4e9507a83db9cfc9d9b40e55` |
| Expanded manuscript | `428b22edf197e150f57591876dd8965768f787b8d1c09e000adfab15df302f72` |
| Submitted `paper/main.pdf` | `68d4da620219fa9d29765fec8a715597ad9f252fe0444812236c87d28db4a894` |
| Rebuilt `main.pdf` | `3cf88f8e4a9bd57e05dcf6bb5fa29018ccad9619aab788b1c4e46a90437bafc3` |

- **Provenance and source.** 671 named numeric leaves comprise 521 calculated and 150 input/bound. The 6,495 numeric occurrences comprise 2,103 calculated and 4,392 input/bound. There were 485 keyed appearances, 357 distinct printed keys, 9 tables, 77 formulas and 44 statements. The map includes 9 snippets, 9 captions and 8 column-tag arrays. I parsed 30 CSVs with 563 data rows and 174 columns. There were 116 calculated headers, 34 input/bound headers and 24 descriptive columns with no untagged scalar numbers. All six SVGs parsed as XML.
- **Comparator.** `reproduce.py:127–170` rejected `98400.0` for integer `98400`, \(10^{-20}\) for integer zero, a \(1.01\cdot10^{-12}\) miss beside 8200 against floating zero, a nonzero relative miss of \(2\cdot10^{-12}\), and changed tolerance metadata. It accepted the exact \(10^{-12}\) floating-zero boundary and honored a tighter \(10^{-20}\) tolerance. Paired residuals are checked strictly below the literal bound before masking. The paper checker caught a final-digit change, \(1/8\to1/9\), reversed bound, altered postulate tag and row-to-column mutation.
- **TeX.** In `tex-audit` under the reproduction directory, the first build encountered an unwritable font cache. With `TEXMFCACHE` and `TEXMFVAR` set to the temporary cache, `latexmk -norc -g -lualatex -interaction=nonstopmode -halt-on-error main.tex` succeeded. The final log showed 65 pages, 577,759 bytes and no compilation or box warnings. All 45 distinct bibliography keys were cited and resolved. I used the supplied four PDF figures. I did not regenerate those composites or compare rendered pages visually. The PDFs differ at byte level.
- **Independent quantum calculation.** I wrote a 65-digit occupation-set simulator with partial traces, trace distance, inverse marking and conditional CHSH readout. Across \(V=0,0.28,1/\sqrt2,0.91,1\) and \(t=0,\pi/9,\pi/5,\pi/4,\pi/2\), the largest discrepancy for share, attained CHSH, far invariance, late silence and early bias was \(1.13\cdot10^{-64}\). At the worked point, swap and signed-turn biases after steps 5–10 agreed to displayed precision at \(0.24429938,0.17274575,0.24447962,0,0,0\).
- **Precision and ordering.** At every \(N=10^j,\ j=25,\ldots,30\), the product-pair shares in `tests/test_programs.py:150–157` agreed with \((1,1,0)\) within \(1.33\cdot10^{-77}\). For leakage rotations I also tested \(j=80,160,500\). The exact diagonal Gram minimum was \(((N^2-1)/(N^2+1))^2\), maximum 1, and containment failed as required. All four helpers rejected empty, all-zero and zero-only-column inputs. Across 64 ordered mixed rational, float and `mpf` pairs, `above`, `strictly_below` and two-edge bottlenecks matched exact dyadic comparisons. All 150 tested edge permutations passed, including rational ties and \(10^{-80}\) offsets.
- **Independent history calculation.** I wrote a direct next-contact walk, exact lag sums, a growing-component bottleneck calculation and signed-permutation support propagation. The supplied short reference scored \(1/8\) and all five decoys zero. I rebuilt reference and embedded schedules at \(k=1,2,3,4,6,8,21,257\) using swap bath gates for the bath-independent internal scores. At 8,200 rounds inserting the identity in round 2,050 changed \(683/4100\) to \(1/24600\), removed account 1 from the selected set and preserved the identity on all eight inputs.
- **Stress cases.** The eight-round fixed common sign scored \(3/16\) and passed C1–C4. The alternating triple scored \(1/8\) at 8, 16, 64 and 1,024 rounds and zero at 11 and 12. Shifted period-four pairs gave zero. Square defects gave within-round \(17025/88408\) and \(2560413/11201200\) at 1,032 and 8,200. Integer square roots gave irrational-rotation scores \(474601/2763530\) and \(4356/8419355\) at 4,074 and 4,105, with 127 of 201 horizons from 4,000 through 4,200 above threshold. The six-neighbor concatenation gave \(3/32\). Period-three alternatives gave \(4/45,16/189\) at six and seven spokes.
- **Continuity.** I evaluated all seven nonempty input support masks on each supplied case. In the order witness, dead wire, parked outside, parked inside, fetched back, sent off, swap empty, dead wire empty, double park, the C1–C4 strings were `1111 1000 1100 1110 1101 1001 0110 0000 0100`. Rebuilding Appendix B's self-loop example gave hub degree 176 and bottleneck \(1/11\) both times. For pure leaf 5, the triples (length, weight, idle count) for keys \(364,345,356\) changed from \((28,1/11,28),(29,12/143,1),(28,1/11,0)\) to \((27,2/11,27),(28,1/11,0),(28,1/11,0)\). Only the leaf-5 mask failed before insertion. All passed afterward.

## What survives

- **Results 3.2–3.5 and 4.1–4.4.** Purity, subadditivity and strong subadditivity give conservation, bounds and monotonicity. Local unitaries preserve spectra. The rank-15 example has product \(RO\) of ranks 3 and 5. A support isometry works, while two sufficiently large tensor factors cannot fit as factors of 16. The noisy Bell example has minimum partial-transpose eigenvalue \(-1/20\) and joint entropy above one bit. The two-mark formulas require their stated factorization. The CHSH argument handles constant readings and the two leading tensor singular values.
- **Results 5.1–6.4.** The flag entropy cancels. The Bell-pair optimum is \(\max(2,2\sqrt2 q)\). The ten-exchange sectors share optimal far axes and the local unmarking works. Proposition 5.5 requires separate number-incoherent ancillary resources. Partial trace proves silence. Fixed local schedules and the speed premise support the causal proof. The Helstrom bias and carrier inequality survive. Section 14 credits the standard quantum results, including the distinction between the dimension bound and asymptotic redistribution.
- **Sections 7–11 and Appendix A.** The non-entailments, overlapping-cut gluing and strict-superset laminarity hold. The anchor count, trace and phase invariances, post-extraction frame invariance, structural zeros, deterministic washout and matched formulas survive. Independent fair signs on a fixed coordinate give the stated second moment from adjacent difference covariance \(-1/4\). Sparse square defects affect only \(O(\sqrt m)\) summands. The degree ceiling applies to the specified uniform voices. Orientation, lift ambiguity and unrestricted merging are genuine obstructions. The finite whole criterion follows from the cuts. Ledger retention is definitional and window connectivity can aggregate disjoint times.
- **Section 12 and Appendix B.** Causal selection and the four predicates survive disjoint swaps under the stated partition into histories. C3 implies C2 and C4 implies C1. The nine cases exhaust the compatible truth assignments at \(1/12\). The self-loop, inactive side and arbitrarily weak examples correctly limit C4. It certifies support contact and supplies no positive norm floor or guarantee of transfer across every cut.
- **Interpretation.** `07_postulate.tex:9–26,32–45`, `09_histories.tex:98`, `12_continuity.tex:31–41,154–156` and `13_scope.tex:15–23,28,34–41` separate the two `[Postulate]` bridges from the calculations. The score, threshold and window are choices. A passing set still needs the strict-superset test. The results establish no unique measure of consciousness, clinical discrimination, cosmological subject, physical post-biological carrier or personal survival. The exact finite examples remain useful as regression cases within those limits.
