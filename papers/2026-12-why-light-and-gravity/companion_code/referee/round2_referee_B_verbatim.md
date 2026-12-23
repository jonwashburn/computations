# Referee Report: "Why Light and Gravity Are the Only Long-Range Forces"

## (a) Verdicts

- **Theory / Claims: `ACCEPT WITH NARROWED SCOPE`**, conditional on fixing P0-1 and the P1 list. I could not break any main theorem. The faults are:
  - one false classification
  - wrong signs inside two proofs and one sign rule
  - one wrong threshold
  - a title that claims more than the paper proves
  - verification claims stronger than the tests behind them
- **Engineering / Mathematical Utility: `BUILD ON`**, for the exact-arithmetic core. Exclude `self_action.tables_of_three_kinds` until P0-1 is fixed. Do not treat `test_independent.py` as fully independent confirmation.

## (b) Findings

### P0: blocking

**P0-1. The "6 split + 12 degenerate solvable" classification is false.** It appears in the proof of Theorem 5.6(c), `paper/sections/05_mirror_and_self.tex:137`.

- **Error:** the code looks only at the *diagonal* of the Killing form. All 20 closing tables have det K = −8 and a three-dimensional derived algebra, so none is solvable.
- **Example:** [e₂,e₃] = −e₁, [e₃,e₁] = −e₃, [e₁,e₂] = −e₂ is labelled solvable. Its Killing form is ((2,0,0),(0,0,2),(0,2,0)).
- **Deeper problem:** S = T − U is unchanged by unitary rotations of the species. I rotated each of the 20 tables explicitly to a phase times ε_abc, so all 20 are compact so(3). Theorem 5.5(a) requires exactly this, so the paper currently contradicts itself.
- **Also affected:**
  - Fig. 3, which prints "(2 compact)" (`paper/figures/make_figures.py:345`)
  - `companion_code/counts_engine.py:657-690`
  - `companion_code/build_fixtures.py:474-478`
  - `companion_code/tests/test_independent.py:494-507`, which repeats the same wrong criterion
  - `companion_code/README.md:36,55` and `companion_code/paper_map.json:245`
- **Fix:** say that all 20 are so(3) up to a unitary change of basis. Read naively as real structure constants, 2 are so(3) and 18 are sl(2,ℝ). No theorem statement changes.

### P1: narrowing, proof repair, attribution

1. **The title overclaims** (`paper/main.tex:11`, `companion_code/README.md:1`). The paper itself leaves counts 0 and 3 open. The supported claim is that only counts 2 and 4 read a conserved quantity while preserving helicity.

2. **The undoing sign (A.1) is asserted, not derived** (`paper/sections/app_a_signs.tex:17-27`).
   - Conjugating the brackets already gives the full sign (−1)^{c_b}. The extra (−1)^K "slot reversal" has no source, because D1 identifies legs by label.
   - With (A.1), photon and graviton exchange between identically coupled bodies get the same sign. Physically they must be opposite: like charges repel, masses attract.
   - The factor is common within each sector, so no theorem fails. But (6.2) and (6.3) cannot be added as printed.
   - Theorem 5.6 uses +1 where (A.1) gives (−1)^h.
   - Fix: drop the factor and flip (6.3), or label it a per-sector convention.

3. **Sign error in the proof of Theorem 5.6** (`paper/sections/05_mirror_and_self.tex:122`). The printed ⟨e,1⟩[4,e] = −⟨1,e⟩[e,4] is false; the sign is +. As printed, the chain gives the wrong residue for odd h. The stated residue (−N²/t)^h is correct.

4. **Sign error in the proof of Theorem 6.4(b)** (`paper/sections/06_missing_axiom.tex:66`). The cleared residue should be +|e|²α^{2−c}/(x−y). At the paper's own witness the printed form gives +1, while the fixture and the next line give −1.

5. **Theorem 4.2(c) has the wrong threshold and an untrue evidence claim** (`paper/sections/04_faint_and_deflection.tex:66,75`).
   - Rank already drops at r = 5, not r = 6. Take ℓᵢ = (1,i), ℓ̃ᵢ = vᵢ(1,i), i = 0…4, v = (1,−1,−3,5,−2).
   - That record closes, has no parallel spinors and no vanishing partial determinant, yet dim V₁ = 2.
   - The fixtures store records only for r = 4–8, not 4–10 (`companion_code/build_fixtures.py:285-295`).
   - Non-emptiness for r ≥ 11 is not argued.

6. **Verification claims exceed the tests.**
   - Count-8 webs "on all 6 branches" (`companion_code/README.md:76`): one branch at one point is tested (`companion_code/counts_engine.py:548-568`). The claim is true by my own tests.
   - "Each checked in the companion engine" (`paper/sections/05_mirror_and_self.tex:143`): the scalar model is the literal `Fr(1,2)+Fr(3)` (`companion_code/build_fixtures.py:531`). The model does hold when evaluated.
   - Fig. 3 "exact spinor evaluations" at 60° and 90° (`paper/sections/05_mirror_and_self.tex:155`): these come from closed formulas (`companion_code/build_fixtures.py:498-500`).
   - "Independently re-computing every calculated numeric leaf" (`paper/sections/app_b_checks.tex:6`): 36 of 136 comparison calls use a typed-in constant or constant arithmetic.
   - The sixth pole branch is tested at one kinematic point (`companion_code/counts_engine.py:539-545`).

7. **"Every printed number carries a label" is not literally true** (`paper/sections/01_intro.tex:52`).
   - The checker skips integers below 100 and small fractions (`companion_code/check_paper.py:15-16,591`).
   - Unlabelled values include 6/5 and 6/√10 (`paper/sections/08_soft_marks.tex:32`), the numbers in Prop. 8.1(c) (`:23`), and the 180° row of Table 3.
   - "Nine hundred ninety-nine" is spelled out in Section 6 (`:105,109,129`), which hides it from the rule.
   - Table 9 carries none of the four tags.

8. **Attribution gaps** (from memory; I had no literature access).
   - The room bound appears to be McGady–Rodina's pole count, N_p = 2H+1−A ≤ 3. Say so at Theorem 3.5; only the proof is new.
   - Prop. 7.3(a) should cite Bouchiat–Iliopoulos–Meyer and Gross–Jackiw (1972).
   - Charge quantization should add Geng–Marshak and Minahan–Ramond–Warner.
   - Large-shift behavior should cite Arkani-Hamed–Kaplan and Cohen–Elvang–Kiermaier.
   - Equation (8.2) should cite Braginsky–Thorne.
   - "Building on" Cornwall–Levin–Tiktopoulos and Deser is overstated (`paper/sections/10_literature_and_open.tex:11`).
   - "Not yet detected" cites only theory papers (`paper/sections/08_soft_marks.tex:53`).

9. **Section 6 misdescribes its own clause.** "Boundedness rule" (`paper/sections/06_missing_axiom.tex:4`) must be *strict decay*, since boundedness would allow gravity at |c| = 2. "True of light" (`:71`) fails for charged scalars, which the clause forbids.

### P2: polish

- **Proof wording:**
  - The Theorem 6.6 proof must also set x = y for the (f,p) channel (`paper/sections/06_missing_axiom.tex:96`).
  - The proof of (5.6) needs one more line (`paper/sections/05_mirror_and_self.tex:87`).
  - For F_(d), the D4 sum must be restricted to K₁+K₂ = d+2 (`paper/sections/02_demands.tex:91`).
- **Conventions:**
  - g_a is normalized differently in Theorem 4.1 and (5.1), and X, Y are used before they are defined.
  - D8 omits the even–odd exchange sign.
  - K and c each carry several meanings.
- **Easy strengthening:** F ≡ 0 satisfies D1–D8, so "gravity is not forced" needs no citation. Only the interacting worlds do.
- **Leftover private vocabulary:**
  - "double-entry balance" (`paper/sections/06_missing_axiom.tex:78`)
  - "ledger" and "hands" (Section 5), "rings" (Section 7)
  - "preserve exact honesty" (`paper/sections/07_atom_neutrality.tex:64`)
  - the entropy-bound aside (`paper/sections/10_literature_and_open.tex:24`)
- **Figures:** labels cover curves or data in Figs. 3 and 5. The count-3 bar height in Fig. 1 means nothing.
- **Build:** `brand/`, `fonts/` and `build.sh` are missing, so the paper cannot be compiled from this tree. Author-machine paths remain (`paper/figures/make_figures.py:5,19,503`).
- **Layout:** double parentheses such as "((3.10))", a nearly blank p. 41, and a page-long abstract.

## (c) Verification ledger

**Mandated run:** exit 0, "EVERYTHING PASSED", Python 3.14.6, 3.1 s.
- 20 package files verified; 281 tests passed twice; output byte-identical to `published/`.
- 1258 numeric components tagged, 0 untagged (743 calculated, 515 input).
- 12 independent tests covering 319 leaves; 20 + 19 + 10 adversarial tests; 0 failures.
- 360 printed numbers, 300 keys, 10 tables, 105 formulas and statements matched.

**SHA-256:**
```
fixtures.json    b6ff9cabb088b85b58d18989849517b3d841b8639dd48cdb8ac768c64de3d52c
TESTS.txt        315501e9ef89203bc752ca63601fdd39ddf64e8ab02e4ec6fe5ca40a9ecdd7e1
PAPER_KEYS.txt   78e198dfbef72290bb7e1b85896c52668dc5040c9e73bf24b3a0815a1883fdf8
main.tex         d239bd089e1cef652926dfd891d3f6fbc872dad0897bdcdbfae6ea8a9ad157e9
main.pdf         4114350e15d7f06e69924a9ba37bec2cc779520d184308821943d3f2d6de054a
```

**My own checks** (separate code; exact fractions except the final rotation step):

| Target | Size | Result |
|---|---|---|
| Act census | 224 | 54 / 80 / 31 / 24 / 24 / 11 confirmed |
| Table 9 endpoint signs | 4896 | 0 mismatches |
| Lemma 5.3, m = 0–4 | 1300 | 0 failures |
| Theorem 6.4, all six branches, general spinors | 2160 | 0 failures |
| Light at c = 2 on [f,q] = 0 | 20 | nonzero at all 20, as claimed |
| Shift exponents, both orientations, ±c | 14 cases | N−2∓c confirmed |
| Soft-factor residues at +n | 362 | 0 failures; both printed fractions exact |
| Null spaces, r = 4–12, plus massive cases | fresh random records | all dimensions confirmed |
| Theorem 5.6 s-channel residue | 198 | final formula right, printed step wrong |
| Ternary tables | 19,682 | 20 close; all 20 are so(3) |
| Count-8 webs, all branches | 3600 | 0 failures |
| Memory tensors, round-trip control | 500 directions | 0 mismatches |
| Charges, hydrogen energy, force ratio | – | confirmed (2.2687×10³⁹) |
| Labels and citations | 111 labels, 48 references | none undefined, missing or uncited |

I also checked every proof by hand and viewed all 51 PDF pages. I changed nothing in the audited tree.

**Not checked:** literature claims against sources, including the Casini 2003 reference; the cited external inputs; and compilation of the PDF.

## (d) What survives

**From D1–D6, for finitely many massless species in flat space at tree level:**
- Every nonzero nondegenerate vertex obeys c_i ≤ 2K and c_i ≤ K+2.
- A helicity-preserving quantum on a spinning source has count 2 or 4 (0, 2 or 4 on a scalar).
- In the dimension-projected sector, the only reading acts are (n,K) = (2,1), (3,2), (4,2).
- The +n soft factor (4.3) holds with overall sign +1. It is reference-independent exactly when n/2−1 powers of momentum are conserved.
- Four deflected legs leave 3, 1 and 0 free strengths at counts 2, 4 and ≥ 6.

**Under each theorem's extra stated hypotheses:**
- The mirror sign (−1)^{n/2}, compact-type algebras at count 2, and at most one diagonal graviton per connected component.
- Closed self-interaction of a single integer helicity only at counts 2 and 4.
- |c| ≤ 4 only when gravity is active. The count-8 webs are genuine counterexamples without it.

**On gravity's existence:**
- D1–D8 allow κ = 0.
- PAIR is a local restatement of κ ≠ 0 for spinning species, not a derivation or a mechanism. The paper says this honestly.
- The one-sided strict-decay clause forces κ = 0 on any connected web containing a species with |c| ≤ 2.

**Conditional on the cited inputs:** massive-body universality, one-to-one electron–proton neutrality, and directional memory.

**Does not survive:**
- "Only long-range forces" as a title-level claim.
- The split/solvable classification.
- (A.1) as a derived rule.
- The r ≥ 6 threshold.
- The "all branches", "each checked" and "every number labelled" claims as worded.
