# Referee report: *The Aperture Law, Conscious Binding, and Continuity* (v3)

No numbered theorem, proposition, corollary or lemma failed. Two statements in Remark 8.5 are wrong as printed. I also found an undisclosed weakness: one do-nothing event changes which accounts count as the unified perspective.

## (a) Verdicts

| | Verdict |
|---|---|
| **Theory / Claims** | **ACCEPT WITH NARROWED SCOPE**, conditional on fixing P0-1, P0-2, P1-1 and P1-2 |
| **Engineering / Mathematical Utility** | **DIAGNOSTIC ONLY** |

- **Theory:** the proofs hold, standard results are credited, and the postulates are kept apart from the theorems. The narrowing concerns φ, which identifies perspectives only for exact, gap-free histories over a chosen window.
- **Utility:** φ flips on a single missed or added event, depends on the window, and passes some common-signal histories. The exact-arithmetic engine and the gluing and nesting theorems are sound to reuse.

## (b) Findings

### P0: wrong as printed

**P0-1. The eight-account lockstep recipe does not give the printed numbers.** Remark 8.5(1), `08_coherence.tex:110`, p. 30; repeated in `13_scope.tex:33` and README lines 8 and 80.
- **Hidden steps:** the code (`build_fixtures.py:632–656`) uses a different ping order in round 0. At m=1032 it also shifts the (+,+,−) pattern by one step from i=257. The paper and README state neither.
- **Without them:** the code's own even and odd orders give 85/1548 ≈ 0.0549 at m=1032 and 341/6150 ≈ 0.0554 at m=8200. Both are below θ=1/12.
- **No ordering rescues the text:** all 1,296 inequivalent order choices stay at or below 1/12 at m=1032, at m=8200, and at every m=8, 16, …, 200.
- **What survives:** the conclusion does. The code's histories keep one sign per round, and my own code reproduces 85/774 and 341/3075 from them. The three-account example is fully specified and correct.
- **Repair:** print all three orders and drop the shift.
  - Round 0: (0,3),(0,2),(3,5),(0,1),(3,4).
  - Later even rounds: (0,2),(3,5),(0,3),(0,1),(3,4).
  - Odd rounds: (0,2),(0,1),(3,5),(3,4),(0,3).
  - At m=24q+16 this gives φ(M)=q/(9q+6), above 1/12 exactly when q≥3. I checked the formula for q=1–80 and q=341 (m=8200) but did not prove it.

**P0-2. "Gives vertex 0 six neighbors" is false.** Remark 8.5(4), `08_coherence.tex:113`, p. 30; also called degree-6 in README lines 8 and 82 and in test 11.62.
- Vertex 0 meets only accounts 1, 2, 3 and 5. The value φ=3/32 is correct.
- **Repair:** h₃(0,1,2;16)‖h₃(3,0,4;8)‖h₃(5,0,6;8)‖h₃(7,0,8;8)‖h₃(9,0,10;8) has six neighbors of 0 and also gives exactly 3/32.
- The conclusion also stands on the 4/45 six-spoke star.

### P1: narrowing, attribution, exposition

**P1-1. One do-nothing event changes the perspective.** Postulate 2 (`07_postulate.tex:19`), contact rule (`08_coherence.tex:36`), §12.4(1) (`12_continuity.tex:148`).

| History, m=8200 | φ(M) | Perspective |
|---|---|---|
| h_ref | 683/4100 ≈ 0.16659 | {0,1,2,3,4,5} |
| Same, plus one (1→1;X) inside round 2050's ping 0→1→0 | 1/24600 ≈ 0.00004 | {0,2,3,4,5} |

- Final amplitudes are identical for all eight basis inputs, and the paper's own engine gives the same φ values.
- Dropping one whole round does the same kind of damage: φ(M) falls to θ or below at 16 of 32 evenly spaced positions.
- §12.4(1) says insertions fall outside trace equivalence, but its example leaves φ unchanged. A reader would wrongly infer that φ is stable.
- **Repair:** put this example in Remark 8.5 and list robustness as open in §13.4.

**P1-2. The history window is an unlisted input.** §13.2 (`13_scope.tex:15–23`) lists six inputs. φ also depends on where the history starts and stops, as `11_whole.tex:52` itself shows. Add it as a seventh. "Across tested horizons" in Remark 8.5(1) should say multiples of 8, since φ is 0 at m=11, 12, 19 and 20.

**P1-3. The irrational-rotation value is unspecified and favorable.** `08_coherence.tex:112` prints 0.17174 without angles or horizon. At the 401 horizons from 3900 to 4300, φ is at or below θ at 124, with a minimum of 0.0005 at m=4105. State the parameters and the spread, or rely on the square-defect example alone.

**P1-4. Checker coverage is overstated.** `c_checks.tex:19`.
- It says `\val` is verified as "defined uniquely and unaltered", but a redefinition through `\csname` passes.
- Changing "six" to "nine", altering a triple or a sign pattern, or changing the printed variance also passes.
- The "independent" tests copy the same hidden shift and the same degree-6 label (`test_independent.py:713–734`, `test_programs.py:160`), so they could not catch either P0.

**P1-5. "[by hand]" labels are not credible.** `TESTS.txt:5` defines the label as "worked out on paper". Lines 559, 563 and 567 apply it to values such as 7683199/33603600. The values are correct, but the label should name their real source. `build_fixtures.py:689–691` also stores typed constants as `[Calculated]`.

**P1-6. Missing literature.** `14_related.tex:11–12`. From memory, so check before citing:
- the combination problem (Postulate 1);
- the unfolding argument against causal-structure theories (Proposition 10.1);
- earlier quantum versions of integrated information (Zanardi et al. 2018; Kleiner and Tull; Albantakis, Prentner and Durham 2023).

### P2: polish

- **`05_dial.tex:80`:** "distinct whenever s≠0" fails at c=0, where the states agree up to sign. It needs cs≠0. No printed value is affected.
- **`08_coherence.tex:69`:** the ceiling of 1 is loose at every length I checked, not only on short streams. Exhaustive search to M=264 never reaches 1/3 (largest 86/259).
- **`08_coherence.tex:112`:** L≥n does not by itself separate the windows. L≥n+1 does, and it always holds here. The variance formula is right.
- **`06_silence.tex:57`:** "changes immediately" should be "can change immediately".
- **`09_histories.tex:62`:** the exchange counts in Table 6's caption do not apply to the embedded (16m) and three-account (4m) rows.
- **`09_histories.tex:32`:** the closed forms also hold for even k (checked k=1–40).
- **`00_title.tex:18`:** L, p, V and q are undefined in the abstract.
- **`references.bib:66`:** I recall Adami–Cerf ending at page 3483, not 3485. Please check.
- **Branding:** house names remain in `recognitionphysics-paper.sty`, its `\Recognition…` macros, and `paper/figures/make_figures.py:23`. The logo file it looks for is not shipped.
- **Layout:** inline halves touch the line above on pp. 11, 22 and 28–29. Table 8 splits the statement of Theorem 12.4(b) across pp. 41–42.
- I found no broken references, TODOs or referee leftovers.

## (c) Verification ledger

**Reproduction:** `reproduce.py --from-scratch` exited 0 in 10.3 s with "EVERYTHING PASSED".
- Both builds passed 196 of 196 tests and were byte-identical to each other. The regenerated numbers match `published/fixtures.json` byte for byte.
- 662 named numbers: 512 `[Calculated]` and 150 `[Model input / derived bound]`.
- 467 printed numbers under 348 keys, 9 tables, and 120 formulas and statements matched.
- Further suites: 9 independent, 27 checker, 30 engine and 12 reproduce tests, with no failures.

```
main.tex        f80edd2c6a8d8a6fc8e6983120870f17968cac9a4e9507a83db9cfc9d9b40e55
main.pdf        94700d408d3621271d012a5cc598b9465531d101e4418e6e7be1e7e0dc024c2d
engine          e5d34c47ca0bdcd09a08cd997bd8e7ca104f76fe5795b07057c1a51e10352825
build_fixtures  e438c6bc164a38f153be252d8b797b69fdde0062d8600e20fe7330e119926a53
check_paper     f3d2030f1a33aed134865b5bb68d45c3b75fa2f77af3730d8d215a7cbc6b0132
fixtures.json   a36861bb88c710a8e0ddc101c69878177c640e0f13120c36f08c8638a329825a
TESTS.txt       c337c6513a76c274505b67d16cca3140d70a73b9b91bd46722a04510800edcfc
run REPORT.txt  e530bdc58531097b90f9016ec17661c3b9cab96be8215d4691e34707c18794fa
```

**Independent checks, in my own code:**

| Target | Check | Result |
|---|---|---|
| Aperture Law, Thms 3.2, 3.3, 6.4 | 300–400 random states each | errors ≤ 4.4e-16 on Thm 3.2; no violation of the inequalities |
| Rank-15 example | direct calculation | share 1; no factor pair |
| Share and CHSH formulas, Thms 4.1, 4.4 | 400 and 25 random cases | errors ≤ 1.0e-14 |
| Dial and ten-exchange history, Thms 5.1, 5.4 | simulation plus global CHSH search | errors ≤ 2.7e-15 |
| Pre-visit detection, Prop 6.2 | 40 random cases | error ≤ 6.7e-16 |
| Light-cone silence, Thm 6.3 | 1,497 random timed circuits, 792 with accounts outside the cone | largest outside change 6.7e-16 |
| φ against the engine | 18,099 random histories | 0 mismatches |
| Gluing and nesting | 25,892,805 pairs of passing sets; 4,393 pairs of perspectives | 0 violations |
| Trace invariance | 641,277 disjoint swaps | φ unchanged |
| Matched histories, Thm 9.1 | k=1, 3, 257, 2049, exact fractions | all match |
| Aperiodic, 4/45 and 16/189 examples | exact recomputation | all match |
| Obstructions, Props 10.1, 10.2 | exact, plus 200 random unitaries | all match |
| Whole-universe examples, Table 7 | exact recomputation | all match |
| C1–C4, Tables 8 and 9 | all 11 rows; 84 reorderings | all match; 0 changes |
| Self-loop example, App. B | every length, idle count and weight | all match |
| Extreme N | exact fractions at 10²², 10³⁰, 10⁸⁰ | gaps and Gram minima exact |

**Limits and disclosures:**
- I read every proof and tested the results numerically, but nothing was formally verified.
- I viewed all 58 PDF pages. I did not recompile the LaTeX, redraw the PDF figures, or check references online.
- For rotated inputs, the engine's `least_weight` can return 1 when the true minimum is smaller. The paper discloses this, and the C2 and C3 verdicts stay correct.
- My first command cleared `<referee-tmp>` without checking whether it already held anything. If you had files there, they are gone.
- Nothing in `paper/` or `companion_code/` was changed.

## (d) What survives

1. **All of Part I**, as standard quantum information theory. That covers the conservation law, share and CHSH formulas, dial bound with its Bell-pair counterexample, ten-exchange construction, no-signalling, light-cone silence and carrier bound. The paper correctly claims no new prediction.
2. **The structure of φ:** its bounds, invariances, structural zeros, ultrametric gluing, and laminar nesting under Postulate 2.
3. **The matched-history separation**, exactly as stated: 683/4100 against 0 on five fixed-order decoys. It is a result about those six histories, not a general detector.
4. **All four limitations in Remark 8.5** as conclusions, once the two constructions are repaired.
5. **Part III:** the whole-universe classification, trace invariance of C1–C4, all nine truth assignments, the twelve implications and the three degeneracies.
6. **The boundary between proof and postulate:** feeling and perspective remain postulates, and no clinical, empirical or survival claim is made.

**What does not survive** is any reading of φ>θ as a stable or general sign of a unified subject.