# Referee report — The Aperture Law, Conscious Binding, and Continuity

**Manuscript dated 22 December 2026**

| Decision | Verdict |
|---|---|
| Theory / Claims Verdict | **ACCEPT WITH MINOR REVISIONS** |
| Engineering / Mathematical Utility Verdict | **DIAGNOSTIC ONLY** |

The numbered theorems survive under their stated hypotheses. I found one blocking numerical failure in the general share evaluator, outside the published examples. The submitted fixtures reproduce exactly. I would accept the paper as finite quantum information and a mathematical study of a chosen history statistic. The most informative results are the limits on optimized dial scores and the explicit failures of the proposed binding and continuity tests. The paper supplies no empirical evidence for identifying those tests with experience.

I read `paper/main.tex`, all 18 section files, the preamble, style, bibliography and figure source, and the companion README, engine, builder, reproduction and export scripts, checker and tests including the stubs. Below, section filenames are relative to `paper/sections/` and code paths to `companion_code/`. Line numbers refer to the supplied sources. I used only the supplied materials and requested local runs. Literature review is limited to internal attribution, mathematical fit and bibliographic consistency. I could not independently verify priority, original wording or DOI metadata against external publications.

The full report is saved in [REFEREE_REPORT.md](./REFEREE_REPORT.md).

## P0 — Blocking faults

**P0.1 — The general evaluator can reverse monotonicity and violate conservation.** Engineering blocker for unrestricted use. See `aperture_binding_engine.py:147–162,306–341`, `README.md:7,37,94`, `c_checks.tex:6` and Theorems 3.2–3.3, `03_share.tex:22–48`.

I ran this exact-input test from the workspace root.

```python
import sys
sys.path.insert(0,"companion_code")
import aperture_binding_engine as a
from fractions import Fraction as F
from mpmath import mp
for N in [10**25,10**27,10**30]:
    v = (F(N*N-1,N*N+1), F(2*N,N*N+1))
    s = {(i,1-i,j,1-j): x*y for i,x in enumerate(v)
         for j,y in enumerate((F(3,5),F(4,5)))}
    assert sum(z*z for z in s.values()) == 1
    for p in (50,160):
        with mp.workdps(p):
            print(N,p,mp.nstr(a.entropy_of(s,[0]),10),
                  [mp.nstr(a.share(s,[0],b),18) for b in ([1],[1,2],[3])])
```

This is a normalized two-unit state, a product of pure pairs on 01 and 23. Account 1 purifies 0. Adding 2 cannot change the share, and 3 is independent of 0. The exact answers are **(1, 1, 0)**.

| N | Share of 1 at 50 digits | Share of 1,2 | Share of 3 |
|---|---:|---:|---:|
| 10²⁵ | 1 | 1.00013271321122842 | −0.000100911382626499 |
| 10²⁷ | 1 | 1.8682634036646722 | 0 |
| 10³⁰ | 1 | 0 | 0 |

For the last row, S(R) ≈ 7.950335229 × 10⁻⁵⁸ bits. The code resolves this entropy but loses the mutual information when combining order-one entropies at ordinary working precision. Doubling precision only inside the SVD leaves input conversion and subtraction exposed. At 160 digits both unit shares print as 1 to 18 significant digits and the largest absolute error on the independent share is below 2 × 10⁻¹⁰⁴.

Recompute from the original inputs with adaptive precision through the final subtraction and division. Refuse an unresolved ratio and add these regression cases. Clamping would preserve the false zero. The analytic identities and the specialized uneven-side formula survive.

## P1 — Required scope, proof and verification repairs

1. **Preserve the dial hypotheses in summaries.** Theorem 5.1 and Example 5.2, `05_dial.tex:5,19–24,47,52–61` and `01_introduction.tex:14`. With unattained suprema, interior equality requires a common *maximizing sequence*. Take a Bell pair on R and A₀, an independent fixed outsider and restrict the far side to nonorthogonal pairs of Pauli axes. Both sector suprema and the mixture supremum are 2√2, approached as the axes become perpendicular. No optimizer exists. Remove the unrestricted “failing otherwise.” Also qualify the direct O–A exchange requirement as applying to the proposed coupling with R left alone. Three swaps R–A, R–O, R–A exchange A and O through R, restoring R, without a direct O–A event. This can move a Bell partner from O into A.

2. **Tighten the causal and inference statements.** Theorem 6.3, `06_silence.tex:43–57,102` and `13_scope.tex:28`. A record written outside the cone can be inside it by a common final time. Apply the theorem on the compatible cut of isolated records at their writing points, then use isolation. Specify local measurement dilations and causal controls for that extension. The fixed-schedule proof itself works. Restore the condition that a fitted rival's range contain the observed Bell value. The monotone rival 2 + V/10 cannot fit 2.45 on [0,1].

3. **Supply the missing general calculation and define the search domain.** Remark 8.5, `08_coherence.tex:112–117` and `build_fixtures.py:635–674`. The builder tests two positive horizons and two literal controls. I recover the general three-order formula as follows. For m = 24q + 16, the only positive keys have stream length m/2, n = 6q + 2, L = 6q + 4 and degree 6m. In the table each row pair gives the two coordinates' lag sums before division by n.

   | Key | nC(x) | nC(y) | Weight |
   |---|---|---|---|
   | (0,[3],[2]) | (−2q,−2q) | (n,−n) | 16q/(6m) |
   | (0,[1],[2]) and (3,[4],[5]) | (n,−n) | (−2q−1,−2q) | 4(4q+1)/(6m) |

   The latter streams pair the alternating even signs with the period-three odd signs. The bridge pairs an initial + followed by the odd signs with the even signs. Counting products over complete triples and the two remaining terms gives the displayed sums. Other keys have equal coordinates. The bridge is necessary and weakest, giving q/(9q+6), strictly above 1/12 for q ≥ 3. I checked q = 3 through 99 and 341.

   For the stated signs I enumerated the 36 ordered pairs of local permutations per hub. The two local orders can be interleaved around the shared bridge. The maxima on M at m = 1032, 1048 and 8200 are 85/1548, 43/786 and 341/6150. Yet the literal E,O schedule at **8201** gives **910/8201 > 1/12**, also confirmed by full event extraction. Define “in that domain” by signs, allowed orders and horizons. Give evidence for the whole-round deletion claim at line 117 or remove it. Likewise specify the “exhaustive search” in Theorem 8.2 at line 69. My own binary-stream search over lengths 5–17 at degree 4M attained a maximum of 4/13 at M = 13. The proven bound needs no search.

4. **Repair ordinary TeX false negatives.** `check_paper.py:5–18,186–198,506–526,649–653,845–865`, `README.md:88` and `c_checks.tex:19`. On the expanded real source with the real map and fixtures, each of these changes returned zero defects.

   - At `00_title.tex:18`, prefix the keyed 0.80336 by `-\,`, or change its value argument to `+-0.80336`.
   - Change the keyed reference fraction to `+-683/4100` throughout, including `09_histories.tex:68`.
   - At `05_dial.tex:10`, replace the matrix row separator `\\` with `&`. A 2×2 unitary becomes a 1×4 row.
   - Insert `$.98765$` before `paper/main.tex:29`.

   Keep matrix cell and row boundaries, recognize leading-dot decimals, reject repeated signs and normalize TeX spacing before unary-sign checks. Direct changes to 0.90336, 680/4100, the sine sign, an upper-bound direction, a table tag, both postulate tags and the felt-interiority wording were caught. The checker is useful for regression testing. Its advertised coverage exceeds what it enforces.

5. **Make exact integer comparison literal.** `reproduce.py:127–169`, `build_fixtures.py:1169` and `README.md:28`. In copies of the real JSON, changing `binding.k2049.exchanges.value` from 98400 to 98400.00000005 or `histories.lists.reference[0][0]` from 0 to 1e−13 returned no differences. An integer reference falls through to floating tolerance when the candidate is a float. Branch on the reference type first. Remove or document the 1e−13 tolerance floor, which accepted 1e−14 against zero at requested tolerance 1e−20. The actual comparison is per cell. A 1e−11 error against floating zero beside 8200 was caught. Bound and tolerance metadata are checked literally. Paired `worst_miss` values are checked against the bound, then masked for comparison. Document that exception.

6. **Align input domains and exactness claims.** `aperture_binding_engine.py:45–81,602–643,908–968,1016–1076`, `README.md:8,38` and `12_continuity.tex:31–41`. For B = {3,4,5}, `three(3,4,5,8)` and `{3:{0:1}}`, participation, retention and minimum weight give (true,true,1). Adding a zero-only input label as `{3:{0:1,1:0}}` gives (true,false,0). Participation strips it while the norm routines infer inputs from the original keys. A zero column cannot represent an isometric handover. Define the domain once or reject malformed maps consistently. Also reject successor sets smaller than two. A singleton with empty history passed `takes_part` vacuously.

   Mixed bottleneck sorting works. Mixed perspective selection uses a different rule. With x = 1/8 + 10⁻⁸⁰ exact and y = `mp.mpf('.125')`, `above(x,y)` is true but `strictly_below(y,x)` is false, suppressing a strict inner drop. Floating containment also accepted leakage amplitude 10⁻⁵⁰. Explicitly distinguish exact rational containment, exact dyadic sorting and tolerance-based decisions.

7. **Keep the bridge premise visible in standalone exports.** `07_postulate.tex:9–26`, `11_whole.tex:32–41`, `c_checks.tex:9–15` and `build_fixtures.py:760,936–941,1171–1172`. The manuscript marks both postulates correctly. In `whole_kinds.csv` the heading `one_perspective [Calculated]` loses the JSON qualification. Rename the column `phi_above_theta` or carry the conditional premise into the export. The computed Boolean is a threshold test. The experiential reading requires Postulate 2.

## P2 — Minor repairs

- **Attribution and normalization.** `03_share.tex:53–59,79–81`, `14_related.tex:6` and `paper/references.bib:110–135`. Give precise theorem or equation locators for the Horodecki–Horodecki and Chaundy–McLeod attributions. The cited page ranges cover entire articles. The arguments stand independently. State that the entropy characterization is up to a nonzero scale, with positivity requiring the appropriate sign. Add the partial-transpose eigenvalue −1/20 and spectrum (11,3,3,3)/20 to finish the separability counterexample explicitly.
- **Numerical wording.** `06_silence.tex:39,84–94`. After exchange 8 the bias is zero and the success probability is 1/2. Label the table's “Cost” as half the conditional mutual information, a lower bound on log₂ d for the specified gain. In `05_dial.tex:65` specify that the unequal-angle miss uses either individual transmission probability, as in `build_fixtures.py:434–438`.
- **Public presentation.** `00_title.tex:14–23` and `08_coherence.tex:107–126`. Shorten the abstract and move the longer control schedules into a table or appendix. At `09_histories.tex:62` explicitly include schedule lengths among the tagged inputs. At `README.md:72` report 0.329760021 as the minimum shortfall across six states. I replayed `build_fixtures.py:158–171` and found a maximum of 0.662994369.
- **Testing language.** `tests/test_check_paper.py:5–7,368–401` checks 11 selected numerical strings in the README. `tests/test_programs.py:5–6` overstates finite mutation coverage. Mirror `README.md:39` in those headers and `build_fixtures.py:1185`. Expected values precede comparison callbacks, while some results are computed earlier, e.g. lines 216–224 and 970–975. The 1,530 comparisons at `tests/test_independent.py:518–531` reuse one scoring function after equality of the two weight maps is asserted. Add a second connectivity algorithm.

## Verification ledger

I ran the requested command unchanged.

```sh
python3 -B companion_code/reproduce.py --from-scratch <referee-tmp> --paper paper/main.tex
```

- Exit 0, `EVERYTHING PASSED` in 17.5 s. Python 3.14.6, mpmath 1.3.0, Darwin arm64. The runner verified 20 package files. I independently rechecked all 59 generated manifest entries.
- Both builds passed 202/202. The three generated files matched each other and their published copies byte for byte. The four additional suites passed 9 independent, 27 manuscript/README, 31 engine and 13 reproduction tests, 80 total with zero skipped.
- The checker reported 485 printed occurrences, 357 distinct keys, 9 tables and 121 formula/statement entries. The map has 77 display entries, 44 statement entries, 9 locked snippets and 76 required keys. I ran the P1 mutations in memory.
- I independently counted 671 named numerical leaves, 521 calculated and 150 input/bound, and 6,495 numerical occurrences including arrays, 2,103 calculated and 4,392 input/bound. I checked named exact fractions against stored values. All 2,725 parseable numerical CSV cells had tagged headers, 1,969 calculated and 756 input/bound. The run generated 30 CSVs and 6 SVGs.
- I compiled a copy of `paper/` under the requested temporary directory. The initial LuaLaTeX attempt failed on cache permissions. With both `TEXMFCACHE` and `TEXMFVAR` set to the temporary `tex/cache` directory, I ran `lualatex -interaction=nonstopmode -halt-on-error main.tex`, `bibtex main` and three further LuaLaTeX passes. All 45 bibliography entries resolved. The final log had no warnings, missing characters or box overflows. The 65-page, 577,759-byte build used the Latin Modern fallback in `paper/recognitionphysics-paper.sty:6–16`. The supplied PDF has 61 pages and different fonts. I reused the four composite figure PDFs and did no page-by-page visual comparison. Compilation establishes buildability only.

**SHA-256** — Generated paths below are relative to `<referee-tmp>/` except where marked supplied.

```text
f80edd2c6a8d8a6fc8e6983120870f17968cac9a4e9507a83db9cfc9d9b40e55  supplied paper/main.tex
7efdf8e46aea8dbb8e34bba1831eb9a7e4142afc96774d375b1560e214cc6fa7  supplied paper/references.bib
68d4da620219fa9d29765fec8a715597ad9f252fe0444812236c87d28db4a894  supplied paper/main.pdf
c88778d5ed90d7cf4823489cf93aa897df85b08543fe8b7f654d835872f69a0b  supplied companion_code/SHA256SUMS
1ba79952dded7353a4a43a722261789f2ef7b10dd20df695b02d0e89f24d5158  supplied companion_code/paper_map.json
428b22edf197e150f57591876dd8965768f787b8d1c09e000adfab15df302f72  paper/main.tex (expanded)
f95669ca11f47414ecfb8297fbc86ffc3c8d86b0bafb3b9be88c9842fc6a86b8  out/fixtures.json
f6d841160f79b8c30e3aca0f138ccb71a6ff56d9e5ec64316b712c1ed9b4cfa8  out/TESTS.txt
3e90f0aa4f291dbc9d3b703db8a1c6d269127af5d69a34bd4d724adcf3a295d3  out/PAPER_KEYS.txt
261672dc25f747b78f0f4cf6d9b331113b8efdf450e2f08a638b07f0c85443ca  REPORT.txt
da47e1060351578ff8719574eea606b72c11dade8df99aef655c49ff35a05ff7  SHA256SUMS
48fffe8a318ba52bf5556a130707b50aecde6f6223666b49470f431d76c2522d  tex/main.pdf
```

## Independent checks and what survives

### Part I — Quantum information

**Definitions 2.1–2.2, Lemma 2.3 and §§3–4** (`02_setting.tex:7–28,62–76`, `03_share.tex:7–85`, `04_sides.tex:5–53,84–110`). Disjoint exchanges commute. The joint rule restricts correctly to one unit. Entropy duality gives conservation for pure RAO with S(R)>0. Strong subadditivity gives widening and, with purification, the disjoint bound. Local unitaries preserve the entropies. The rank-15 example has ranks (3,15,5) and product RO. The support splits as 3×5, while no pair of dimensions at least 3 and 5 has product dividing 16. The padding, linear-entropy and question-dependence counterexamples work. The conditional product assumption gives overlap product VₐVₒ. With orthogonal aperture marks the CHSH tensor has singular values 1, κ, κ with κ = 2√(p(1−p))V. Constant extreme readings cannot exceed 2. The visibility interpretation requires the stated balanced joint recombination.

I checked the uneven formula at V = 1/2 against a 240-digit large-root calculation for p = 10⁻⁴⁰, 10⁻⁴¹, 10⁻⁵¹, 10⁻⁵², 1−10⁻⁶⁰ and 10⁻⁸⁰. Both the formula error and its discrepancy from the specialized relation-state calculation were below 1.4 × 10⁻⁵¹.

**Theorems 5.1, 5.4, Proposition 5.5 and §§6.1–6.4** (`05_dial.tex:7–136` and `06_silence.tex:7–81,98–124`). Orthogonal flags cancel the binary mixing entropy. Independent aperture blocks still share one far-side choice. The bare Bell example gives max(2, 2√2 q), hence 2 at q = 1/2. The ten exchanges have common Z,X axes and the inverse local mark permits flag readout. Number-incoherent independent ancillas give the stated one-account obstruction.

I wrote a separate 77-digit simulator on all 56 three-unit basis states, formed reduced matrices and evaluated the four readout correlations after unmarking. For V in {0,1/3,1/√2,1} and t in {π/5,π/7}, conservation, interpolation, CHSH and the tested silence identities agreed within 10⁻⁶⁹. At the paper's point the three shares were 1, 0.699561981653572 and 0.803360764114097, with final CHSH 2.58040938834942. Literal swaps after steps 5–10 gave biases 0.244299384481, 0.172745751406, 0.244479623403, 0, 0, 0. The first gives Helstrom success 0.62214969224. Partial-trace cancellation, backward closure of the fixed causal schedule and the bound I(R:C|A) ≤ 2S(C) all hold.

The credit in `14_related.tex:6,9,12` is broadly appropriate, including pure-state conservation in Quantum Darwinism, Lieb–Ruskai, Bell/CHSH, Tsirelson, the Horodecki tensor criterion, erasure, Helstrom and the distinction from asymptotic redistribution. See `paper/references.bib:61–109,137–274,337–375`. The trace-order, single-linkage and IIT comparisons are useful context. The one-shot inequality establishes no coding achievability theorem.

### Part II — Finite history statistic

**Proposition 7.1 through Corollary 7.3, Theorems 8.2–8.4** (`07_postulate.tex:9–88`, `08_coherence.tex:7–105`, `a_streams.tex:5–42`). The predicate countermodels establish the two one-way non-entailments. Extensional uniqueness follows from the biconditional. Gluing uses fixed history-wide weights and internal hyperedges. The drop on every strict superset forces laminarity even across differing thresholds. Same-key launches cannot reuse any of four anchor contacts, proving 4M ≤ degree and strict finite W < 1. Trace invariance, telescoping after transfer extraction, raw local U(1), central phases, affine zeros, missing directed cuts and deterministic weak-route bounds hold. Raw arbitrary U(2) invariance would fail.

**Remark 8.5 and Theorem 9.1** (`08_coherence.tex:107–126`, `09_histories.tex:15–90`, `a_streams.tex:44–113`). I wrote a forward scanner tracking unfinished excursions, computed integer half-difference products and exact rational weights, and used max–min path closure on internal hyperedges. All 1,530 nonempty subsets of the six 16-round histories agreed with the engine. At m = 8, 12, 16, 20, 1032, 8200 the reference gave 1/12, 1/9, 1/8, 2/15, 257/1548, 683/4100. All five decoys gave zero. Four lose a directed crossing. Only the period-two lockstep comparison tests the determinant. For even k the relevant lag changes sign in the period-four products, preserving absolute area.

- The fixed common-sign wraparound rows (−1/2,−1/2) and (1/2,−1) give 3/16 and all four criteria pass. The alternating triple gave 1/8 at 8,16,64,1024 and zero at 11,12. The three-order web gave 43/393 and 341/3075.
- One identity insertion at zero-based index 24601 leaves the unitary unchanged, reduces the (0,[1],[2]) stream to 8199 observations and drops the score to 1/24600. The selected set shrinks to {0,2,3,4,5}.
- Shifted period-four voices give equal lag rows without affine synchrony. Square defects change only O(√m) products. I obtained within-round weights 17025/88408 and 2560413/11201200, with full score 7683199/33603600 at 8200. Integer square roots for the two irrational signs gave 474601/2763530 at 4074 and 4356/8419355 at 4105. The fixed-coordinate variance (3n−1)/(8n²) follows from half-difference variance 1/2 and adjacent covariance −1/4. It supplies no uniform guarantee over selected keys.
- The degree ceiling uses uniform alternating period-two/period-four spokes. I obtained 3/32 on the concatenation with six distinct neighbors {1,2,3,5,7,9}, and 4/45 and 16/189 on the period-three variants.
- Using engine-generated bath edges and independent component merging on all 502 eligible sets at each horizon, I found six passing sets and two selected sets, {0,1,2,3} inside {0,…,5}. The outer scores were 257/2064 and 2049/16400. The internal formulas are seed-independent. The enumeration concerns the supplied bath.

**Propositions 10.1–10.2 and Theorem 10.3** (`10_obstructions.tex:9–78`). Reversing endpoints with XUX preserves every prefix while the directed score can fall from 1/8 to zero. Four-round net identity is consistent with positive scores. The extra full-pair phase changes the transfer spectrum from (1,1,1) to (1,0,0). Private endpoints prove the coarse-graining obstruction for unrestricted maps and the stated two-occurrence hypothesis.

### Part III — Whole and continuity

**Theorems 11.1–11.2 and §12** (`11_whole.tex:5–55`, `12_continuity.tex:9–124,132–156`, `b_continuity_proofs.tex:5–52`). The whole criterion is finite threshold connectivity. The missing direction kills the future-window score. Retention is append-only bookkeeping. The overlapping five-account windows establish both noncontemporaneous aggregation and the need for all strict supersets. Forward reachability minus backward reachability respects disjoint swaps and may include concurrent branches. Silence separately forces disjoint ownership.

I propagated all seven nonempty input supports through the signed-permutation examples. In table order I obtained C1–C4 vectors **1111, 1000, 1100, 1110, 1101, 1001, 0110, 0000, 0100**. The six active scores were 3/16, 3/16, 2/11, 12/97, 2/11, 12/65, followed by three zeros. Only C4 ⇒ C1 and C3 ⇒ C2 hold universally among distinct criteria. The all-prefix argument survives disjoint swaps. The six obstructions respect the distinction between formal vectors and accessible classical information.

For the self-loop proof, in key order (6,4), (4,5), (5,6) at hub 3, my triples (length, weight, idle count for leaf 5) were (28,1/11,28), (29,12/143,1), (28,1/11,0) before insertion and (27,2/11,27), (28,1/11,0), (28,1/11,0) after. Only pure leaf 5 failed initially. All supports then passed. Ends rose from 354 to 356 at unchanged φ = 1/11. The inactive-side and arbitrarily weak examples also pass. C4 guarantees neither a norm floor nor active transmission across every cut.

For `aperture_binding_engine.py:937–1076` I tested rational rotations with sine 2N/(N²+1) for N = 10³⁰, 10⁸⁰, 10³⁰⁰, 10¹⁰⁰⁰. Diagonal Gram minima retained the exact squared leakage. Inversion restored maximum 1 and terminal containment while prefix containment stayed false. Empty, zero-only and mixed pre-event inputs were rejected by `takes_part`. All 24 orderings of a rational 1/8, its float and mpf equivalents and 1/8 − 10⁻⁹⁵ returned the exact rational bottleneck. General nondiagonal spectra remain approximate.

**Bottom line.** The reproducible contribution is a finite construction with unusually informative counterexamples. The strict threshold, window, orientation and support tests are choices. Postulates 1 and 2 remain explicit. As acknowledged in `13_scope.tex:13–41`, the results establish no new quantum prediction, clinical classifier, cosmological integration, physical survival mechanism or personal identity criterion. Reuse the exact finite examples as diagnostics. Resolve P0.1 before relying on the general numerical engine.