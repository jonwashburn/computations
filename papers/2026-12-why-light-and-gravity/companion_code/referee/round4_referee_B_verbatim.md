# Referee report: "Why Light and Gravity Are the Only Long-Range Forces"

## (a) Verdicts

- **Theory / Claims: `ACCEPT WITH MINOR REVISIONS`.** I found no fault in any theorem, proof or counterexample. The theorems need no narrowing, but the title and subtitle do. New content is modest, as the paper itself says.
- **Engineering / Mathematical Utility: `BUILD ON`.** The sewing signs, four-end classification and exact suite are reliable at four points. They are not evidence that gravity exists, that counts 0 and 3 are absent, or that a theory is consistent at all multiplicities.

## (b) Findings

Section files are under `paper/sections/`. Items marked † rest on my memory of the literature, because I had no network access. Check those against the source.

### P0 (blocking)
None.

### P1 (narrowing, attribution, exposition)

1. **The title and subtitle claim more than is proved** (`paper/main.tex:10-12`).
   - The introduction concedes this at `01_intro.tex:6`. Counts 0 and 3 and κ = 0 stay open (`10_literature_and_open.tex:24-25`).
   - PAIR is described as a "restatement" with no uniqueness theorem (`06_missing_axiom.tex:23`), so "the Missing Axiom" is too strong.
   - Fix: title the paper after the theorem, that only |n| ∈ {2,4} couple helicity-preservingly to spinning massless sources.
2. **The convention match is misstated†** (`02_demands.tex:34`, `06_missing_axiom.tex:75`, `10_literature_and_open.tex:12`).
   - Elvang–Huang amplitudes scale as t^(−2h) with outgoing labels. D1 scales as t^(+c) with incoming labels.
   - They agree only after h_out = −h_in. Say that, and rewrite the parenthetical in D1.
3. **The existence citation does not carry its load†** (`06_missing_axiom.tex:75`, `10_literature_and_open.tex:12`).
   - As I recall, Elvang–Huang Chapters 2–3 do not construct Einstein–Maxwell with charged matter at all multiplicities.
   - The logic survives, because Lagrangian tree-level perturbation theory supplies existence. Cite that instead.
4. **N ≤ 8 is credited to the wrong paper†** (`05_mirror_and_self.tex:199`, `10_literature_and_open.tex:10`).
   - Haag–Łopuszański–Sohnius classified the algebra. The massless-multiplet analysis and N ≤ 8 are usually credited to Nahm, Nucl. Phys. B135 (1978) 149, which is not cited.
5. **The electromagnetic memory conversion lacks a minus sign** (`08_soft_marks.tex:11`, with eq. 8.1).
   - My Liénard–Wiechert integration gives ∫E⊥dt = −(q₀/4πε₀r)**K**, with ratio −1.000000 in all three components.
   - Proposition 8.1 is unaffected, since it uses only normalized factors.
6. **The abstract is too dense for public release** (`paper/main.tex:22-25`).
   - It is one paragraph of about 350 words plus formulas, with 13 parentheticals. Cut it to the three main results and the open cases.
   - `05_mirror_and_self.tex:110`, `05_mirror_and_self.tex:199` and `06_missing_axiom.tex:111` need the same treatment.

### P2 (minor): paper

1. `04_faint_and_deflection.tex:145-154`: the printed soft sums need an unstated normalization, ℓ_q = (1, z_q) and λ̃_q = 2/(1+|z_q|²)·(1, z̄_q). With λ̃_q = (1, z̄_q) the count-2 value is −7518/21905 + (47964/21905)i.
2. `04_faint_and_deflection.tex:9`: "or equivalently assume" should be "or alternatively assume".
3. `04_faint_and_deflection.tex:22`: the left side should read E(q), because the hard legs are deformed (lines 28–37).
4. `04_faint_and_deflection.tex:200`: massive in/out couplings are identified by citing the massless mirror theorem. They are equal because g_a labels the species in Weinberg's formula.
5. `01_intro.tex:10`: write |n| ∈ {2,4} or "positive count n", matching the abstract.
6. `05_mirror_and_self.tex:100`: add one line showing the Hermitian basis is reached by a unitary change.
7. `05_mirror_and_self.tex:124-134`: Theorem 5.6(a) omits the second-branch relation Σ_e c_aed c̄_ceb = T_ab;cd used at line 145. All 20 census tables do satisfy it.
8. `06_missing_axiom.tex:102`: once h ≡ 0, F ≡ 0 and every coupling vanishes. The relabeling step is unnecessary.
9. `08_soft_marks.tex:11`: ΔL/L is a scalar set equal to a tensor. Contract with the separation direction.
10. `paper/preamble.tex:8`: the PDF metadata title differs from the printed subtitle.
11. The Libertinus fonts and logo are not shipped. The distributed PDF has 59 pages; the source rebuilds to 63.

### P2 (minor): code

1. `companion_code/tests/test_independent.py:551-554` swaps D_down and D_up relative to `counts_engine.py:899-904`. It passes only because the n = 3 relation is symmetric.
2. `companion_code/tests/test_independent.py:417` and `:435` reuse the engine's seeds (`build_fixtures.py:371`, `:389`). All 60 hard records in each batch are identical, so these samples are not independent.
3. `companion_code/README.md:36` says every leaf is recomputed from first principles. Some are typed constants (`tests/test_independent.py:673-675`, `:845`, `:967-968`).
4. Several [Calculated] fixtures store typed literals rather than the returned value (e.g. `build_fixtures.py:203-204`, `:241`, `:527-528`, `:570`, `:616`).
5. `companion_code/README.md:43` and `build_fixtures.py:683` say Einstein–Maxwell "c <= 2"; the paper says charged matter c ∈ {0,1}.
6. `check_paper.py` locks the math in theorem statements but not the words.
   - Changing "No reading act" to "A reading act" in Theorem 3.6 passed. So did dropping D5 from Theorem 6.6.
   - `README.md:44` discloses that prose is not audited, but the "116 formulas and statements checked" line reads stronger. Lock the statement text, abstract and bibliography.

## (c) Verification ledger

**Reproduction.** The requested command exited 0 with `EVERYTHING PASSED (5.6 s)` on Python 3.14.6, macOS arm64.
- 295 engine tests passed. Both builds were byte-identical to each other and to `published/`.
- 1,285 numeric components are tagged and 0 untagged (765 calculated, 520 input).
- Test suites, all passing: 12 second-route tests covering 341 leaves, 21 engine-mutation, 19 manuscript-mutation and 10 gate tests.
- The manuscript check covered 396 printed numbers, 325 keys, 10 tables, and 116 formulas and statements.
- All 20 package hashes verify. A copy with a corrupted D4 sign made the same command exit 1.

```
fixtures.json     b17159c678dad021d987d2fc3dbb8fca3f6f1c1958eeee98985f8a3c649920eb
TESTS.txt         f3314ae3efa9a9dbdb69738c143f7c3c47f74650500d4218f7e3ecbafd3e64d3
PAPER_KEYS.txt    75e5a84d55306a3d85d491b2f2ad1daf7a8de5af8a58abd069fe92078ff57d55
SHA256SUMS        23cbcaa84bc381dfbd3205ec3ce8f963c52c34f60ab5669c6453efc6ef53bd71
counts_engine.py  a3b28e8fb9e02e66597035e80288d4ce6d604486ca290c2e39c1355409ee6f31
paper/main.tex    2b07319acbcc60e9d2c057eac51eaf8de0e13416ac3a5feb93ee88241341604e
paper/main.pdf    eed2987d68a4dcf8a272defc6f1134e1d24c18a53d657eb9fad2bbad8ef6016c
```

**LaTeX.** LuaLaTeX and BibTeX compiled cleanly in `/tmp`, with no undefined references. The prose matches the distributed PDF.

**Checker probes.** Of my 26 manuscript mutations, 12 were caught. The 14 that passed were wording, inline proof, abstract and introduction math, cross-references, bibliography data and the title.

**My own checks.** These use exact rational arithmetic, import nothing from the companion, and apply D4, D5 and D8 literally to labelled species.

| Target | Check | Result |
|---|---|---|
| Lemma 3.2 sign | 240 (N, c) pairs | 0 failures |
| Thm 3.6, all channels including U | 780 (n, c, K) triples | 0 failures |
| Act census | Brute-force recount | 224 = 54 + 159 + 11 |
| Thm 4.1 | Five-graviton amplitude on all 20 two-particle branches, then its soft limit | D4 holds; sign +1; remainder one order softer |
| Thm 4.1(a), species-changing | Rotated so(3), so(4) and real so(5) gluon tables | 0 violations |
| Thm 4.2 | Ranks for r = 4–12; the proof's construction for 45 (r, m) pairs; Veronese r = 5, 6, 7, 8, 10 | All as stated |
| Prop 4.4 backscatter | Equal and unequal masses | (3,2,2) and (3,2,1) |
| Thm 5.5(a) | 81 (c, d) pairs on both branches; adjoint closure | 0 failures; diag(1, i) correctly excluded |
| Thm 5.6 | Six-branch residues, including complex-rotated tables | 0 failures |
| Ternary census | 19,682 tables | 20 = 2 compact + 18 split + 0 degenerate; all 20 map to a phase times ε |
| Thm 6.4 | Gravity c = 0–4 and light c = 0, 1 on six branches | 1,050 residues, 0 mismatches |
| Light at c = 2 | Six branches | Fails only on [f,q] = 0, value −1 as printed |
| Mixed scalar–photon | Both fn branches | −1 and −1 |
| Count-8 sectors | Six branches | 360 residues, 0 mismatches |
| Thm 6.6 | Shift exponents, both orientations | All as stated |
| Count-3 sum rule | 84 cases | Holds exactly when D_down + D_up = \|κ\|² |
| Section 7 | 300 Euclidean points, 200 charge families | 0 failures |
| Section 8 | **K**, H and special directions | Reproduced, except the P1-5 sign |

**Not checked:**
- the text of the cited papers
- the anomaly loop integrals
- experimental values, beyond my recollection
- all-multiplicity existence
- priority

**Housekeeping.** Nothing in the review directory was modified. My scripts and outputs remain in `/tmp/ref_*`. I ran `rm -rf <referee-tmp>/ref_tex_r4_B` before using that path, without first checking whether it existed.

## (d) What survives

**Proved from D1–D8, for finitely many massless species at tree level:**
- The pair bound c_i ≤ 2K and room bound c_i ≤ K + 2, with no regularity assumed at the double pinch.
- Helicity-preserving couplings to spinning sources only at |n| ∈ {2,4}. Reading acts only at (n, K) = (2,1), (3,2), (4,2), the last claim in the dimension-projected balanced sector.
- The soft factor with sign +1, its remainder order, and conservation of n/2 − 1 powers of momentum for diagonal couplings.
- Generic deflection nullities of 3, 1 and 0 at counts 2, 4 and ≥ 6 on four legs, and the Veronese exceptions from r = 5.
- The mirror sign (−1)^(n/2). No minimal cubic self-coupling for a lone photon, and equal self- and matter coupling for the graviton.
- Compact-type algebras at count 2 with independent flavors. At most one active graviton per connected component, if gravitons act diagonally.
- PAIR ⇔ count-4 coupling, as a local restatement for one spinning species.
- Strict one-sided shift decay, if imposed on gravity, forces κ = 0 on components containing |c| ≤ 2.
- The count-8 counterexamples, in the stated four-point sectors only.

**Conditional on cited inputs:**
- Massive-body universality, from Weinberg's soft factor.
- One-to-one electron–proton neutrality, from the anomaly conditions, family content and no charged ν_R.
- Soft memory, from the standard correspondence and with the P1-5 sign fixed.
- Superpartners for every species, if a count-3 reading exists alongside one universal graviton.

**Open, and honestly labelled so in the body:**
- why κ ≠ 0
- counts 0 and 3
- contact terms and non-reading vertices
- confinement
- macroscopic free fall
- all-multiplicity completion

The literal title claim, that light and gravity are the only long-range forces, does not survive as a theorem.
