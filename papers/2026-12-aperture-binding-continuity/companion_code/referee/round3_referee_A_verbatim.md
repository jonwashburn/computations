# Referee report — The Aperture Law, Conscious Binding, and Continuity

**Theory / Claims Verdict — MAJOR REVISION**  
**Engineering / Mathematical Utility Verdict — BUILD ON**

The from-scratch run passed. The most consequential failure is in **which experiment was run**. At both long horizons the eight-account example in Remark 8.5(1) falls below threshold under the published schedule. The code reaches the published scores by changing that schedule. The qualitative warning about common signals survives, even with fixed order. I found no comparable failure in the main finite-history theorems. The exact rational machinery merits reuse with the restrictions below.

I read `paper/main.tex`, the preamble, all 18 included section and appendix files, `references.bib`, the companion README, engine, builder, checker, reproduction driver and tests including stubs. I checked the map, outputs and build as well. Section filenames below omit `paper/sections/` and `.tex`. Code references are relative to `companion_code/`. **Engine** means `aperture_binding_engine.py` and **builder** means `build_fixtures.py`. Line numbers refer to the submitted files. The report and `referee_checks.py` are separate review artifacts. I left both submitted trees unchanged.

## P0 — Blocking fault

**P0.1. The specified eight-account false pass fails at both horizons.** Remark 8.5(1), `08_coherence:107–110`, shipped PDF p. 30, repeated in `13_scope:33`, p. 47, and summarized in `README.md:8,80`. Compare `09_histories:7–26`, builder 632–660, 689–691 and `tests/test_independent.py:713–734`.

I interpreted alternating order as one fixed permutation per parity of the five directed §9 pings, each used once per round, with the two filler events on accounts 6 and 7. The text omits the permutations. Write `ab` for the ping from a to b and back. The code uses

- even `E = (02,35,03,01,34)` and odd `O = (02,01,35,34,03)`,
- a **third order** `E0 = (03,02,35,01,34)` in round zero at both horizons,
- even sign \((-1)^i\) in round \(2i\) at both horizons. For odd round \(2i+1\), let \(s=(+,+,-)\). At 8,200 rounds the sign is \(s_{i\bmod3}\) as printed. At 1,032 rounds it is \(s_{(i+\mathbf{1}_{i\ge257})\bmod3}\). The first changed sign is at round 515.

My exact results for \(M=\{0,\ldots,5\}\) follow. A pass requires \(\phi>1/12\).

| Rounds | Orders and signs | \(\phi(M)\) | Pass |
|---:|---|---:|:---:|
| 1,032 | E/O, printed signs | 85/1548 | No |
| 1,032 | E0 replaces first E | 85/1548 | No |
| 1,032 | Sign shift only added | 85/1548 | No |
| 1,032 | Both changes | 85/774 | Yes |
| 8,200 | E/O, printed signs | 341/6150 | No |
| 8,200 | E0 replaces first E | 341/3075 | Yes |

**No choice of the two missing orders rescues the printed construction** in this domain. Each of 120 permutations induces one of 36 pairs of local hub orders. Leaves have no additional choice and the filler is disjoint. I enumerated all \(36^2=1,296\) parity pairs using forward excursion tracking, rational lag products and a separate cut calculation. Growing a component by the heaviest crossing internal edge gives a connecting family, and the cut at the lightest accepted step certifies optimality. The signs and orders repeat every 12 rounds. I retained boundary pairs only when completed and checked the compressed calculation against full scans of all 1,296 cases at 1,032 rounds.

| Rounds | Exact score distribution, count × score |
|---:|---|
| 1,032 | 1,152 × 0, 144 × 85/1548 |
| 8,200 | 1,128 × 0, 144 × 341/6150, 24 × 17/2520270 |

The modified histories preserve length, unsigned ends, bridge and one sign per round. At 1,032 rounds both changes together give exactly one perspective, \(M\). At 8,200 the modified history also has two disjoint halves nested inside it. The independent suite repeats the implementation's exceptions. Its success cannot reconcile the prose with the inputs.

**Required repair.** Print both complete schedules including indexing, special first round and horizon-specific shift. Record these inputs in the fixture notes and test the literal periodic controls as negative cases. Update §13 and the README. This correction leaves Theorem 9.1 intact.

## P1 — Scope, methods and attribution

**P1.1. Fixed order alone offers no protection.** `08_coherence:93,107–115`, `09_histories:7–14,23,56–59`, `12_continuity:31–41,52–58`, `13_scope:33`. My smaller counterexample uses the swap handover and eight rounds of \(P(3,4;s_j)\) then \(P(3,5;s_j)\), always in that order, with common signs \((+,-,+,-,+,+,-,+)\). The within-round key vanishes. The wrap key \((3,[5],[4])\) sees \((s_j,s_{j+1})\), with \(M_{\rm stream}=7,n=2,L=3\). The lag rows are \((-1/2,-1/2)\) and \((1/2,-1)\). Its weight is \((8/32)(3/4)=3/16\). It spans every cut and touches every possible occupied leaf or hub in every pair. **All four criteria pass.** The published period-two decoy still vanishes because its wrap is anti-aligned. Describe that narrow success explicitly. The three-account alternating example works at 8, 16, 64 and 1,024 rounds. Replace `m = 8..1024` in `README.md:80` with those four tests, since 9 gives \(1/9\) and 11 and 12 give zero (builder 621–630).

**P1.2. Qualify the star and stochastic statements.** `08_coherence:111–113`, `a_streams:74–80,91–96,112`, `13_scope:33,37`, builder 675–686. The stated within-round equality \(k/[2d(k+1)]\) requires unlike adjacent voices. Equal neighbors give zero. Specify alternating spokes or state an upper bound. For the shorter wrap, \(L\equiv3\bmod4\) and the α and β lag rows are \((-1,1)\) and \((0,1/2)\), including a unit shift, so the ceiling survives. State independence for the signs of the **coordinate stream**. Here \(L\ge n+1\) separates even the underlying signs. The fixed-coordinate variance gives no uniform guarantee over selected keys. Supply the irrational example's rule, negative when the fractional part of \(j(1+\sqrt5)/2\) or \(j\sqrt3\), respectively, is at least \(1/2\).

**P1.3. Carry the hypotheses into the headline claims.** `00_title:18`, `01_introduction:5,14`, `03_share:63–75`, `05_dial:19–24,47,61`, `06_silence:43–57`, `13_scope:8,21,36`. Restrict internal invariance to lossless local operations. Use suprema for general linear payoffs or assume attainment throughout, as line 24 does for equality. Sector closure on A leaves the far class unrestricted. A far binary effect \(rI\), \(0<r<1\), with reward for that outcome in either sector, gives equal suprema of one and no optimizer. CHSH here has the required compactness. Specify common far settings for the monogamy aside. The light-cone argument needs a common fixed schedule, compatible cut and past-local rules. Keep measurement records isolated after writing and qualify the appointment-law extension at line 57 as conjectural unless matching schedules on the unreached region are proved.

**P1.4. C4 depends on how zeros are stored.** `12_continuity:37–41`, `b_continuity_proofs:46–52`, engine 839–882. On Appendix B's \(h_0\) with a single input on leaf 5 and \(B=\{3,4,5,6\}\), `takes_part` returns false for `{5:{0:1}}` and true for `{4:{0:0},5:{0:1}}`. These are the same isometry. Initial zeros survive copying and membership alone marks an exchange active. An empty input map also passes vacuously. Normalize initial rows, validate the nonempty input domain and test nonzero coefficients. Keep the rejection of mixed rows. The published sparse signed-permutation examples survive.

**P1.5. Limit the numerical API's guarantees.** Engine 34–84, 108–170, 224–230, 271–276, 325–330, 526–551, 885–974, `README.md:7,37–39`, `c_checks:6`.

- `least_weight([3,4],[],{3:{0:1j},4:{1:1}})` raises `TypeError` comparing a complex diagonal. Both extrema are one. Extract real Hermitian diagonals while preserving rational entries.
- For three edges with identical full support and weights in order \(1/8-10^{-80}\) exact, `mpf("0.125")`, \(1/8\) exact, `bottleneck` returns less than the maximum. Mixed comparisons round ties inconsistently. Compare the represented dyadic value exactly or adopt one ordering for the entire collection. All-rational ordering passed.
- At \(V=1/2,p=10^{-40}\), direct `share(relation(...),[0],[1])` gives 0.625 against 0.62384128 from the stable formula. At \(10^{-41}\) the direct route raises a false zero-entropy error. The absolute floor discards small eigenvalues. Adapt precision or report unresolved states. Likewise, after a 3/5–4/5 basis rotation, a non-diagonal \(N=10^{80}\) leakage case rounds minimum retention to one. This last approximation is disclosed. Use `all_norm_inside` for exact containment.

**P1.6. The checker misses changes to displayed values and provenance.** `c_checks:6–19`, `paper/preamble.tex:115–120`, `README.md:87`, `check_paper.py:186–211,570–579,634–668,687–783,799–839`, `paper_map.json:1310–1328`. Using the full plan, single in-memory substitutions passed with zero defects for each of the following.

- `\val{binding.theta}{\frac{1}12}` typesets 1 over 1 followed by 2. `<10^-13` superscripts only the minus. A minus immediately outside the first abstract `2.5804` value also passed.
- `\newcommand{\Calc}{{\small[Assumed]}\phantom{[Calculated]}}` changes the visible label. Changing individual fixture tags on `binding.theta`, `aperture.history.after_10.share` and `whole.rule` also escaped the manuscript check. The separate reproduction comparison caught those tag edits.
- Changing C4 from “every proper cut” to “some proper cut” or changing the odd-round signs passed. Prose semantics are expressly outside coverage, but these particular inputs deserve locked snippets. Wrong rounding to 2.5805, a reversed bound, changing the displayed share sum to subtraction and replacing Postulate 1 were rejected.

Require braced multi-token TeX arguments, lock macro bodies and relevant sign context, and check provenance by key and column instead of pooling tags. Reconcile the “settings” caption in `05_dial:139` with builder 342, where sine squared is an input and cosine squared is calculated. The published tag scheme otherwise separates numerical evaluations, chosen inputs, postulates and physical assumptions sensibly.

**P1.7. Specify the actual comparison tolerance.** `reproduce.py:127–163` and builder 1114–1119. Metadata describes an absolute error. The comparator uses a tolerance floor and scaling, including the largest numeric cell in a row. `differences([8200,1e-9],[8200,0])` returns `[]`. Compare per cell and document relative and absolute tolerances separately. Exact fraction strings are checked independently. The observed published outputs matched byte for byte.

**P1.8. Credit and historical limits.** `03_share:37,48–58,80`, `05_dial:50–61`, `06_silence:64–81`, `10_obstructions:36–59`, `14_related:6–12`, `paper/references.bib:110–135`. Credit for entropy duality, strong subadditivity, the Horodecki CHSH criterion, erasure, Helstrom discrimination, state redistribution, trace orders and single linkage is substantively appropriate. Keep the single-shot bound separate from the asymptotic rate. Request theorem or page references for the exact Chaundy–McLeod hypotheses and the 1994 Horodecki attribution. Both mathematical arguments can be checked locally. Describe the ordinary swap on truncated occupations precisely and avoid extrapolation to unrestricted bosonic dynamics. The supplied bibliography supports an internal attribution audit only. Under the directory restriction I could not verify originals, priority, DOI metadata or version-specific descriptions of IIT independently.

## P2 — Presentation and documentation

1. **Typesetting.** The fallback build reported overfull boxes of 3.10617 and 8.57703 pt at `09_histories:19,26` and 8.92194, 13.62538 and 33.11151 pt at `12_continuity:62,63,69`. Split the long mathematical runs, especially the witness. I found no unresolved references, missing citation keys or obvious internal drafting instructions.
2. **Terminology.** `08_coherence:108–113` uses “voices” before `09_histories:7–19` defines the two sign sequences. Define both sequences and the star order on first use. Label the two-rail carrier's \(d=2\) as the occupied code dimension in `06_silence:92`. At `05_dial:80` the marks with \(c=0,s=1\) differ by an overall sign and represent the same ray. Restrict physical distinguishability to \(cs\ne0\).
3. **Test descriptions.** `README.md:39,43`, builder 81–96, 216–224, 353–363, `tests/test_check_paper.py:5–7,279–295,356–389`, `tests/test_programs.py:5–6`, `tests/test_independent.py:12–20,517–526,561–625,713–751`. Say that EXPECTED precedes the comparison callback. Some values are already computed. The README test covers 11 selected numerical strings. Mutation coverage is finite, and independent extractors share some downstream logic. Document binary64 complex frame checks too.

## Verification ledger

I ran the requested command unchanged.

```sh
python3 -B companion_code/reproduce.py --from-scratch <referee-tmp> --paper paper/main.tex
```

**Exit 0, EVERYTHING PASSED, 10.3 s.** Python 3.14.6, mpmath 1.3.0, Darwin arm64. I independently checked 20 source and 59 reproduction manifest entries. Both clean runs and the published copies of the three principal outputs agreed byte for byte.

| Check | Observed |
|---|---|
| Builder | 196/196 twice |
| Additional suites | 9 independent, 27 checker, 30 engine, 12 reproduction, zero failures or skips |
| Fixtures | 662 named numeric leaves, 512 [Calculated] and 150 [Model input / derived bound] |
| Including tables | 6,486 tagged numeric occurrences, 2,094 calculated and 4,392 inputs or bounds |
| Manuscript | 467 occurrences, 348 distinct keys, 9 tables and captions, 76 displays and 44 statements, 4 locked snippets, 67 required keys |
| Exports | 30 CSVs, 563 data rows, 137 numeric columns checked for tags, 6 SVGs parsed as XML |

**Independent checks.** I ran `python3 -B referee_checks.py` with assertions enabled and additional inline `python3 -B` experiments. The saved script reproduces the key regressions, including the parity search, support masks, exact arithmetic and checker mutations. It reports the observed helper failures separately from its mathematical assertions.

- At 65-digit precision I tested five four-qubit states for duality, widening and carrier cost, 20 generic rail turns, 32 complex marker cases including 12 correlation singular-value checks, and 16 circuits including endpoints and inverse marks. Marker errors were below \(4.6\times10^{-65}\), circuit residuals below \(3\times10^{-65}\). Five Bell-erasure settings included the switch \(1/\sqrt2\), with a 10 × 10 far-setting grid including constants. The worked signature was 2.58040938834942. Step 5–10 interchange trace distances were 0.24429938448107, 0.17274575140626, 0.24447962340313, 0, 0, 0.
- I checked reference, triple and embedded internal streams at 8, 16, 24, 40, 1,032 and 8,200 rounds. The seeded nine-account searches had 502 candidate subsets, six passing and two perspectives at each long horizon. Square defects gave within-key weights 17025/88408 and 2560413/11201200, with latter bottleneck 7683199/33603600. Integer square roots gave the irrational result 474601/2763530 at 4,074. I checked all 448 α/β assignments at degrees 6–8 for 16 rounds, the alternate stars 4/45 and 16/189, nonuniform 3/32, and both lag variances exhaustively for lengths 5–14.
- Across 96 random five-account signed histories with seed 20261222, I checked 3,072 subsets, 74,976 ordered intersecting pairs, 5,152 disjoint swaps and causal futures against an independent event graph. No discrepancy arose.
- For \(N=10^j\), \(j=22,30,80,250,1000\), set \(x=(N^2-1)/(N^2+1)\), \(y=2N/(N^2+1)\). Minimum retention \(x^2\), maximum leakage \(y^2\), final return, failed continuous retention and strict score gap \(y^2/32\) all survived exactly. Stable scalar shares at \(p=10^{-j}\) and complements for \(j=39,40,41,46,51,52,60,120\) agreed with 210-digit arithmetic within \(2\times10^{-50}\).

**TeX.** I copied the sources and figures into `<referee-tmp>/tex`. The initial LuaLaTeX build lacked a writable cache. The successful command there was

```sh
TEXMFVAR=<referee-tmp>/tex/cache TEXMFCACHE=<referee-tmp>/tex/cache latexmk -g -norc -lualatex -interaction=nonstopmode -halt-on-error main.tex
```

Latexmk 4.88, LuaHBTeX 1.24.0, TeX Live 2026 and BibTeX 0.99e produced 61 pages, 565,273 bytes with Latin Modern fallback. The supplied PDF has 58 pages, 527,127 bytes and different typography. All 40 bibliography keys were cited. I checked logs and decoded PDF text in both versions, including the disputed passage. I did not inspect rendered pixels or regenerate the four composite PDF figures.

**SHA-256.** `run/` denotes `<referee-tmp>/`. Its manuscript source is expanded.

```text
f80edd2c6a8d8a6fc8e6983120870f17968cac9a4e9507a83db9cfc9d9b40e55  paper/main.tex
94700d408d3621271d012a5cc598b9465531d101e4418e6e7be1e7e0dc024c2d  paper/main.pdf
d5ddef78f0c00b133a7de0cfb564da0bf0bb25914575eea576b7cf286105fd6b  companion_code/SHA256SUMS
5da8be8bfd2cef10af32d9b4453aa43c5d48a018c0ad40c624089debab4a5cdf  run/SHA256SUMS
2212e788079a6b06680a9f97f6314e66b4a9afa84b075c2a9795355a7acbaf1a  run/paper/main.tex
e530bdc58531097b90f9016ec17661c3b9cab96be8215d4691e34707c18794fa  run/REPORT.txt
a36861bb88c710a8e0ddc101c69878177c640e0f13120c36f08c8638a329825a  run/out/fixtures.json
c337c6513a76c274505b67d16cca3140d70a73b9b91bd46722a04510800edcfc  run/out/TESTS.txt
2f2ba93ecf0be97ae45990c92ccfec3eab03d5e4b68907ee55be6c2a54adb93f  run/out/PAPER_KEYS.txt
c4a7b1634262641e4f8b84f9342aa97c5710a152cf1ba90d318ac0f190e905ee  run/tex/main.pdf
d1fb553d4912e7821b91810ce9fdbd02bd8afdd61fc6e4b8ddb4f7cc0ce6edfa  referee_checks.py
```

## What survives

**Part I.** `02_setting:7–28,62–76`, `03_share:13–83`, `04_sides:18–51,84–110`, `05_dial:7–65,90–136`, `06_silence:7–81`. With purity and \(S(R)>0\), cancellation of complementary entropies gives the sum, strong subadditivity gives widening, and the carrier gain times \(S(R)\) equals half a conditional mutual information bounded by \(\log_2 d\). The rank example has reduced ranks \((3,15,5)\) and product \(RO\). No factors of dimensions at least 3 and 5 have product dividing 16. Support purification is sufficient. The 2/5 Bell mixture has partial-transpose eigenvalue −0.05 and share 0.146996210344. The entropy characterization uses the extra trace-form and product assumptions.

Conditional product marks and orthogonal aperture marks give the stated two-sided share and CHSH formulas. The erasure flag cancels from the entropy difference. For CHSH, constant far readings permit 2, while two extremal traceless readings give zero erased contribution in the Bell example, yielding \(\max(2,2\sqrt2 q)\). The ten-exchange construction has common far axes and sector-dependent near readings. Its affine optimum and the number-incoherent single-account obstruction survive. Partial trace proves unconditional far and post-visit silence. The pre-visit trace distance is \(q\sqrt{1-V^2}\). Backward closure and the speed bound prove silence under the fixed-schedule hypotheses. These results give no empirical distinction from standard quantum mechanics.

**Part II.** `07_postulate:9–45,51–88`, `08_coherence:7–105`, `a_streams:5–113`, `09_histories:31–59,85–98`, `10_obstructions:9–78`. Same-key occurrences cannot share an excursion because the ordered interiors are disjoint. Thus \(4M\le d_a\) and the normalization bounds the determinant weight. Local lists preserve launches, extracted frames telescope and raw phases cancel as specified. Arbitrary raw \(U(2)\) changes have no such guarantee. Missing cuts, affine stream zeros, weak-route bounds and the shifted-β blind spot hold. Square flips affect only \(O(\sqrt m)\) summands, preserving the subsequence limit \(1/4\). For independent signs the diagonal and adjacent contributions give \((3n-1)/(8n^2)\).

The complete key enumeration gives \(k/[6(k+1)]\), \(k/[8(k+1)]\) and \(k/[4(k+1)]\) for reference, embedded and triple. Equality at eight reference rounds fails the strict test. Four decoys lack a directed crossing. The fifth tests a specific period-two signal. Every cut of an overlapping union splits a member, so gluing holds. A partial overlap contradicts strict drop on the union, even at different thresholds. The orientation, inequivalent lifts and unrestricted merging obstructions hold. Private endpoints can be merged back to reconstruct any history. The impossibility result requires split vanishing and unrestricted non-inflation, and its conclusion applies when at least two exchange occurrences touch the aperture.

**Part III.** `11_whole:5–55`, `12_continuity:9–75,103–120,131–155`, `b_continuity_proofs:5–52`. The whole is classified by finite spanning cuts. Silence isolates a singleton, and horizon separation kills the future score. Ledger retention follows from append-only bookkeeping. The strict future and C1–C4 survive disjoint swaps. The nine rows in C1–C4 order are `1111 1000 1100 1110 1101 1001 0110 0000 0100`. Only C3 ⇒ C2 and C4 ⇒ C1 hold universally. The terminal prefix gives the first implication and dropping the activity condition gives the second.

For the self-loop proof, the leaf-5 triples (length, weight, idle count) in key order 64, 45, 56 are \((28,1/11,28),(29,12/143,1),(28,1/11,0)\) before and \((27,2/11,27),(28,1/11,0),(28,1/11,0)\) after. The sole failing mask before insertion is the input supported on leaf 5 alone. All seven pass after. Signed permutations prevent cancellation. The bottleneck stays \(1/11\). Insertion changes next contacts and lies outside trace equivalence. The six obstruction families and the inactive-side and arbitrarily weak examples leave C4 a support test with no quantitative transmission guarantee.

**Foundational boundary.** `07_postulate:9–45`, `12_continuity:31–41,145–155`, `13_scope:15–40`, `c_checks:8–15`. Felt ends and identifying perspectives are explicit **[Postulate]** bridges. The independence examples show freedom in assigning predicates. Extensional uniqueness follows once the rule is stipulated. The recipe is chosen, the threshold is **[Model input / derived bound]**, evaluations are **[Calculated]**, and the physical locality and viewpoint readings are **[Assumed]**. C1 alone omits the strict-superset test. No result identifies a subject, validates a clinical classifier, establishes cosmological integration or demonstrates personal survival. The defensible contribution is a reproducible finite mathematical diagnostic and a collection of precise limits on its interpretation.
