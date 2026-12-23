# Referee Report: *The Aperture Law, Conscious Binding, and Continuity*

## (a) Verdicts

| Question | Verdict |
|---|---|
| Theory / Claims | **ACCEPT WITH MINOR REVISIONS** |
| Engineering / Mathematical Utility | **DIAGNOSTIC ONLY** |

**Theory.** I found no error in any theorem, proof, table or keyed number. The main fault is a misleading contrast inside the paper's own list of limitations, and correcting it makes φ look weaker.

**Engineering.** φ cannot serve as a detector. It passes some histories driven by a single common signal, collapses when one do-nothing event is inserted, and depends strongly on the horizon.

## (b) Findings

### P0 (blocking)
None.

### P1 (repairs needed)

**P1-1. The two-order versus three-order contrast is an artifact of the chosen horizons.**
- **Where:** Remark 8.5(1), `08_coherence.tex:114`; repeated at `13_scope.tex:34`, `c_checks.tex:19` and `README.md:80`.
- **Problem:** The text says that, "by contrast", the two-order (E,O) schedule stays at or below 1/12. My code and the companion engine agree on these scores:

| Rounds m | Three-order (E₀,E,O) | Two-order (E,O) |
|---|---|---|
| 1032 | 85/1548 (fails) | 85/1548 (fails) |
| 1048 | 43/393 (passes) | 43/786 (fails) |
| 8200 | 341/3075 (passes) | 341/6150 (fails) |
| **8201** | 910/8201 (passes) | **910/8201 ≈ 0.111 (passes)** |

- **Extent:** Over m = 1000–1071 each schedule passes at 18 of 72 horizons. The residues mod 24 are {4,5,6,16,17,18} for three-order and {5,6,7,17,18,19} for two-order.
- **Undefined domain:** "No pure two-order parity pair clears 1/12 in that domain" never defines the domain. It holds at m = 1032, 1048 and 8200 (all 1,296 order pairs), but some pair passes at 65 of the horizons 5–300.
- **Fix:** State both residue sets, and say that E₀ only shifts the passing window by one round.

**P1-2. Section 7 understates the false pass.** `07_postulate.tex:15` limits it to cases "when ping order alternates across rounds". Remark 8.5(1) (`08_coherence.tex:112`) shows it in fixed order too, at 3/16. Delete the qualifier.

**P1-3. The consequence for Postulate 2 is not stated.**
- **Problem:** Postulate 2 (`07_postulate.tex:19–26`) is applied with φ at `09_histories.tex:88` and `11_whole.tex:5`. But `08_coherence.tex:117` shows that an event changing no amplitude changes which sets are "perspectives". Read together, unified experience would depend on a physically null event.
- **Fix:** Say that Postulate 2 is not asserted for Φ = φ, and that with φ "perspective" means only the set condition in Eq. (7.1). The Part II title needs the same caution.

**P1-4. Several assertions have neither a proof nor a companion artifact.** All of them checked out, but the paper should supply the support.

| Location | Claim | My check |
|---|---|---|
| `08_coherence.tex:69` | "Exhaustive search" never reaches 1/3 | True for every stream length up to M = 84 |
| `08_coherence.tex:114` | φ = q/(9q+6) for all q ≥ 3 | True for q = 3–59, 100, 200, 341; companion tests only 43 and 341 |
| `08_coherence.tex:113` | Alternating web clears C1–C4; m = 11, 12 vanish | True (C1–C4 at m = 8, 16, 64) |
| `08_coherence.tex:117` | Dropping one whole round often collapses φ | True; dropping round 2050 gives 1/24597 |
| `09_histories.tex:43` | Closed forms hold for even k | True for k = 2–40; for even k, L ≡ 2 (mod 4) and the area is still ½ |
| `10_obstructions.tex:30` | g and its reversal both score 3/32 | True |
| `05_dial.tex:65` | Single-account encoding is nonlinear | True |

**P1-5. Some numbers bypass the paper's own checker.**
- **Problem:** "Four thousand seventy-four", "four thousand one hundred five", `24·43+16`, `2^{10}` and `2^{11}+1` are unkeyed (`08_coherence.tex:113,114,119`; `09_histories.tex:59,85`). The checker is advertised as flagging unkeyed integers ≥ 100.
- **Evidence:** I made 27 adversarial edits on copies, and 23 passed unnoticed. They included changed horizons, `q/(9q+5)`, and "This paper proves personal survival after biological death". All 6 control edits were caught.
- **In fairness:** `c_checks.tex:19` and `README.md:88` do disclose that unmapped prose is unchecked.
- **Fix:** Key these numbers, and lock the Remark 8.5 formulas and the scope disclaimers.

**P1-6. The engine silently accepts invalid input.** No printed number is affected.
- `share()` (`aperture_binding_engine.py:367`) returns 0.25 for an unnormalised state whose true share is 0. It also accepts overlapping thing and aperture sets.
- `signature(3/2)` (line 218) returns 3.61, above Tsirelson's bound.
- `phi` (line 686) accepts non-unitary matrices and returned about 8 × 10⁶.

### P2 (polish)
1. `06_silence.tex:102`: the rivals are not all rejected "by wide margins". `share = V` misses by only 0.0075, because V = 0.7071 sits beside V* = 0.6872, where that rival is exactly right. At V = 1/4 it misses by 0.27.
2. `08_coherence.tex:63`: φ < 1/2 follows quickly. Since |C₀+C₁| ≤ 1, the area is at most 1 and W ≤ n/M. The data suggest a sharp ceiling of 1/3.
3. `09_histories.tex:90`: the 3,756 "pairs" are ordered and include A = B and nested sets. Only 1,170 are non-trivial.
4. `12_continuity.tex:156`: "at least 2(|B|−1) internal ends" is very weak. Five observations already force 40.
5. `05_dial.tex:65`: "more than two percentage points" does not say which q is compared. The miss is 2.3 points against q = 0.9, but 18 against the actual transfer probability.
6. Engine line 704 promises a tolerance that the code does not apply.
7. `least_weight` (line 1136) can return an exact-looking `1` when the true minimum is 1 − 4×10⁻⁶⁰.
8. `bottleneck` (line 665) stops at 14 accounts. A union-find version agreed on every case I tried and needs no cap.
9. The tag "[Model input / derived bound]" merges two different kinds of provenance. `open_questions.csv` has no tag in its header.
10. `README.md:72`: the maximum shortfall 0.662994369 is correct, but the suite never outputs it.
11. The abstract is about 3,770 characters (arXiv allows 1,920), and many sentences exceed 60 words. `24^{-1}(8200−16)` should be plain arithmetic.
12. Optional credit: Grassl–Beth–Pellizzari for erasure coding, and a note that Theorem 6.3 is the standard causal cone of local circuits.

## (c) Verification ledger

**From-scratch run** (your exact command, exit 0, 16.6 s, Python 3.14.6, mpmath 1.3.0, macOS arm64):
- 202 tests passed in each of two runs, with 0 failures.
- The four adversarial and independent suites passed: 9, 27, 32 and 14 tests.
- 485 printed numbers (357 keys), 9 tables, and 121 formulas and statements matched. It wrote 30 CSVs and 6 SVGs.
- `fixtures.json`, `TESTS.txt` and `PAPER_KEYS.txt` are byte-identical to `published/`.

**TeX build in `/tmp`:** 0 warnings, 0 overfull boxes, 0 undefined references. It gives 65 pages against 61 shipped, because the fonts are not included; the text matches. All four figures regenerate with the same content.

**Integrity:** 49 files, 1,677,216 bytes, unchanged by my audit.

| File | SHA-256 |
|---|---|
| `paper/main.tex` | `f80edd2c6a8d8a6fc8e6983120870f17968cac9a4e9507a83db9cfc9d9b40e55` |
| `paper/main.pdf` | `68d4da620219fa9d29765fec8a715597ad9f252fe0444812236c87d28db4a894` |
| `sections/08_coherence.tex` | `73357ac3c98ff9f6eb7d309699812072bdf5c707f03e899e851ad3894bec926b` |
| `aperture_binding_engine.py` | `7150174dad1c4e1ba5926681b88f0792dbf3934d19dad97b9076679ba0118fed` |
| `published/fixtures.json` | `f95669ca11f47414ecfb8297fbc86ffc3c8d86b0bafb3b9be88c9842fc6a86b8` |

**Independent checks** (my own code; scripts are in `<referee-tmp>/`):

| Target | Result |
|---|---|
| Thms 3.2, 3.3 (400 random states) | Sum exact to 9×10⁻¹⁶, no violations |
| Rank-15 example | Shares 1 and 0; ranks 3, 15, 5 |
| Thms 4.1, 4.4, 5.1, 5.4; Prop 6.2 | Agree to 6×10⁻¹⁵ or better, including the rule-made readout |
| Bell-pair F(q) | No reading beat max(2, 2√2 q) |
| Thm 9.1, k = 1–41, 257, 2049 | Exact, 0 failures |
| Nested ladder | 6 of 502 subsets pass; no bath set passes for 100 other seeds |
| Remark 8.5 | Every printed score reproduced |
| Trace invariance (φ, Fut, C1–C4) | 250 random histories, 0 violations |
| Gluing and laminarity | 422,518 pairs, 0 violations |
| Table 8 and the three degeneracies | All rows and verdicts match |
| Engine versus my extractor | 106,897 random histories, 0 disagreements |
| `share()` for N = 10⁵ to 10⁹⁰⁰ | Relative error ≤ 1.5×10⁻⁷⁶; exact product states refused |
| Fixture comparator | 6,122 perturbations, all caught |
| `reproduce.py` refusals | All 6 worked |

**Not checked:** I judged attributions from memory, without literature access. I tested one platform only. I did not independently rebuild the end counts in O1–O4 or the 649-swap count.

## (d) What survives

- **Part I, in full, as standard quantum information theory.** This covers double entry, monotonicity, the two-sided share and signature formulas, the affine dial with its common-optimizer condition, the ten-exchange history, exact silence, the light-cone theorem under its stated premises, and the carrier bound. The paper correctly claims no new prediction.
- **Part II, as mathematics.** Ultrametric gluing, laminar nesting, the invariances, the structural zeros, the matched-history closed forms and all three obstructions hold. φ survives only as a periodic lag-area diagnostic.
- **Part III, as finite mathematics.** The spanning-cut classification, trace-invariant causal future, C1–C4 with exactly two universal implications, all nine truth assignments and the three degeneracies hold.
- **The postulate boundary.** No theorem derives felt experience, and the paper makes no clinical or survival claim. P1-3 is the one place this needs to be more explicit.
- **What does not survive:** the suggestion that two-order common-signal schedules fail where three-order ones pass.