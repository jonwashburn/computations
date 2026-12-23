# Referee report: "Why Light and Gravity Are the Only Long-Range Forces"

The core mathematics holds: the pair bound, the room bound, the list of reading acts, universality at count 4, and the self-coupling split all survive. Four printed claims are false as worded, one of them in the abstract. Each has a short local repair, and no other theorem falls with them. The companion code reproduces exactly but catches none of the four.

## (a) Verdicts

- **Theory / Claims: `MAJOR REVISION`.** A displayed theorem equation, one consistency theorem, one uniqueness clause and one abstract-level claim are wrong as printed. With the P0 repairs and P1 items 1–4 made, I would expect `ACCEPT WITH NARROWED SCOPE`.
- **Engineering / Mathematical Utility: `DIAGNOSTIC ONLY`.** The package is safe for reproducing the printed numbers. It is not a certificate that a world satisfies D1–D6, because it reports "0 failures" on cases that fail.

## (b) Findings

Section files are in `paper/sections/`. Labels C1–C13 refer to my own checks in part (c).

### P0: blocking faults

**P0-1. Eq. (4.1) is on the wrong side** (Theorem 4.1(a), `04_faint_and_deflection.tex:10–15`, PDF p. 13).
- **Fault:** the soft quantum has count −n and ℓ_q → 0, so D1 requires weight −n in q. The printed formula has weight +n. It scales as ℓ_q^m, so at count 2 it does not depend on ℓ_q at all; the true leading term scales as ℓ_q^−(m+2).
- **Evidence:** on an explicit five-end amplitude, the true ratio grows from 6.8 to 6.8×10⁸ while the printed formula stays near 0.02 (C1).
- **Unproved step:** the asymptotic claim itself is never proved; line 43 shows only reference independence.
- **Repair:** swap the two bracket types: F ~ A(E) Σ g_a [q,a]^m/⟨q,a⟩ · (⟨a,x⟩/⟨q,x⟩)^(m+1), up to the overall sign the proof leaves open. The proof's own residue formula at line 35 gives exactly this.
- **Unaffected:** part (b) and the numbers at lines 133–141.

**P0-2. Theorem 6.4 fails in three ways** (`06_missing_axiom.tex:42–59`, PDF pp. 26–27; also the abstract's "satisfy every four-end condition").
1. **Sign of (6.3).** Under D4 and the reversal sign (A.1), the light weight is −1 times the product of its acts for c = 0, 1, 2. That is what a negative-norm state would give. The gravity weight (6.2) has the right sign (C3). *Repair:* add a factor (−1)^K to (A.1), which leaves (3.10)–(3.12) and (6.2) unchanged. Alternatively, flip (6.3) and the light row of Table 4.
2. **Light at c = 2.** At [f,q] = 0 the proof needs 4−c ≥ 1 for gravity, hence 2−c ≥ 1 for light. At c = 2 the residue is −|e|²/y, which needs an extra act (2,−2,2) (C2). "Exactly these acts and no others" is then false. *Repair:* restrict light to c ∈ {0,1}.
3. **Light plus gravity at c = 3.** In the record (a,a′,γ,γ′), graviton exchange needs a further pole that no listed act supplies, so κ = 0 (C7). By the paper's own (5.8) the photon would need a twin. *Repair:* restrict that sentence to c ≤ 2.

The "180 and 600 places, 0 failures" miss all three. `places` (`counts_engine.py:460–486`) visits four of the six pole branches, never applies (A.1), and never builds a four-account record. Table 10's "All four factorization channels" has the same gap.

**P0-3. The shift-clause headline is not true under any single reading** (`main.tex:25`; `01_intro.tex:33, 43`; `06_missing_axiom.tex:63, 75, 92`; Figure 4; `10_literature_and_open.tex:17, 24`).
- **If every weight must decay,** light fails too. The mirror account c = −1 grows as z^(+1) (C4), so Theorem 6.6 removes its coupling and Theorem 5.1 then removes the electron's.
- **If only positive-count accounts must decay,** gravity on c = 3 and 4 passes, as Table 4 shows. Gravity is then not excluded "altogether".
- **Repair:** require decay for at least one of the two shift orientations, giving exponent N−2−|c|. Conclude "on any connected web containing a species with |c| ≤ 2". Theorem 6.6 itself is correct.

**P0-4. Theorem 5.5(c), second clause, is false without gravity** (`05_mirror_and_self.tex:83, 91`).
- **Counterexample 1:** one species of count 8 with act (8,8,8), K = 12, and weight |g|²(⟨12⟩[34])⁸T²U²/S.
- **Counterexample 2:** a count-8 species plus a scalar, with act (8,8,0), K = 8.
- **Evidence:** both match D4 exactly on all six branches (C5). The paper's own census lists both acts among its 54 allowed ones.
- **Repair:** add "containing a count-4 quantum of nonzero strength".

### P1: narrowing, attribution, exposition

1. **D4 omits the exchange sign** (`02_demands.tex:37`; `03_four_ends.tex:167, 172`; `app_a_signs.tex:20`; `05_mirror_and_self.tex:158–162`).
   - As printed, the T and U channels carry the same sign for every n (C6). Count 3 would then be excluded outright, not "open", and (5.8) would not follow.
   - The odd-n step in Theorem 3.6 silently uses the sign −1, while line 172 says no such assumption is made.
   - The theorem holds for either sign. Put ε into D4 and treat both cases.
2. **Theorem 5.5(a), real charges, is not proved** (`05_mirror_and_self.tex:87`).
   - For one abelian quantum the relation used reads 0 = 0, and T = diag(1, i) satisfies it.
   - The record (a₁,a₁′,a₂,a₂′) does fix the phase (C7).
   - D8 (`02_demands.tex:41`) says "identical ends", but the proof needs any two ends of even count. The paper's own counterexample in Table 8 does not violate D8 as worded.
3. **Proposition 4.4(a) fails at 180°** (`04_faint_and_deflection.tex:184`). The dimensions there are (3,2,1), not (3,1,0) (C10). Restrict to θ ∈ (0,π). Count 6 is shown only by two examples, but a general proof is short: the xx−yy and tx components kill the outgoing strengths, then zz−yy and tz the incoming ones.
4. **Scope is overstated.** "Complete classification of tree-level interactions" covers only acts with 1 ≤ K ≤ n−1. The title says "the Only", yet count 0 is left open and gluon confinement is an input.
5. **"Reads" is used in more than one sense** (`03_four_ends.tex:83, 107, 130`). Corollary 6.3 also needs "containing a species with c ≠ 0"; its proof assumes one.
6. **PAIR is a reformulation.** Given N ∈ {2,4} and the mirror sign, it says "a couples to a count-4 quantum" in other words. State that plainly.
7. **Attribution.**
   - The shift (6.4) is a standard BCFW-type shift, but nothing on it is cited.
   - `10_literature_and_open.tex:10` calls the Haag–Łopuszański–Sohnius extension "spin-3/2"; its supercharges have spin 1/2.
   - Theorem 5.6(d) names Parke–Taylor and Kawai–Lewellen–Tye without citing them. Both entries sit unused at `references.bib:125, 134`.
   - Remark 2.4 relies on an uncited "narrower framework".
   - Check that [28] supports "count 6 can act at long range"; I recall a weaker result.
8. **Verification claims exceed the code.**
   - `README.md:46, 85` says every [Calculated] result is independently re-derived. The tests read 197 of 271 numeric entries. They skip the "universal" half of Table 2, the massive-body dimensions, both worlds and the no-weak-link case.
   - `app_b_checks.tex:6` claims "every positive theorem" is checked. The code uses the two bounds as input rules, and does not test (3.10)–(3.12), (5.5), (5.8) or Proposition 7.1.
   - Table 9 is tagged [Calculated], but no code computes it.
   - The "102 formulas and statements checked" are compared with a snapshot of the manuscript itself. That detects later edits, not errors.
   - Table 8's D3 row and its "Count-3 without gravity" entry have neither citation nor code.
9. **Neutrino input** (`07_atom_neutrality.tex:10, 70, 81`). "No right-handed neutrino" is an assumption and should be tagged [Assumed]. With one, both rings vanish identically and only Q_p + Q_e = 0 survives, with Q_n = −Q_ν free. The observed mixing the paper cites makes this worth stating.
10. **Proposition 7.1(b)** (`07_atom_neutrality.tex:53`) is a sketch and should be labelled as one.

### P2: polish

- `01_intro.tex:22`: W and Z are listed among massless quanta.
- `01_intro.tex:42`: straight quotes print as two closing quotes (PDF p. 3).
- `01_intro.tex:50`: [Model input] is defined as cited external data, but Tables 3 and 6 use it for chosen angles and directions.
- `02_demands.tex:77`: the projection weight is off by a factor of 2 in the exponent.
- `03_four_ends.tex:167`: absorbing the quantum lowers the count; the text says "upward".
- `04_faint_and_deflection.tex:64`: an abandoned first argument remains before "Even simpler".
- `04_faint_and_deflection.tex:113`: "no unequal assignment reduces the miss" needs a fixed norm of g.
- `04_faint_and_deflection.tex:167`: 180° is called "straight-ahead".
- `05_mirror_and_self.tex:54`: h± = 0 needs g± ≠ 0.
- `05_mirror_and_self.tex:79, 89`: (5.5) and part (b) use transposed index conventions.
- `05_mirror_and_self.tex:133`: only 2 of the 20 tables are so(3) as real algebras; the other 18 need a unitary redefinition (C9).
- `05_mirror_and_self.tex:136–142`: "three" counterexamples, "all verified", but four are listed and the fourth is untested.
- `05_mirror_and_self.tex:160`: κ² should be |κ|².
- `09_benchmarks_and_premises.tex:8`: rows 3–4 test Theorem 5.4(b) more directly than 5.6(c).
- `10_literature_and_open.tex:24`: a₀ is undefined.
- `references.bib:207`: the title is missing "S" before "matrices".
- Leftovers: `recognitionphysics-paper.sty:28`, `figures/make_figures.py:503`, and the label `rem:weblaw`.
- `build.sh`, `fonts/` and `brand/` are absent, so the PDF cannot be rebuilt.
- PDF pp. 12, 28 and 35 have large blank areas.

## (c) Verification ledger

**Package run** (Python 3.14.6, Darwin arm64): your exact command exited 0 with "EVERYTHING PASSED (2.7 s)".
- 20 of 20 files matched `SHA256SUMS`, before and after my work.
- 259 engine tests passed in each of two byte-identical runs.
- 1,142 numbers (806 [Calculated], 336 [Model input]) are identical to the published ones.
- 11 independent, 19 engine, 17 manuscript-checker and 10 gate tests all passed, with none skipped.
- 311 printed numbers with 266 keys agree; 25 CSV and 5 SVG files were written.

| File | SHA-256 |
|---|---|
| `paper/main.pdf` | f177f8159190b68da4148e5f3670f301877744008b1c77e8c490ba28b73545f6 |
| `paper/main.tex` | 0e12b9417acccdf670b1ffc4d83eb64b5b4cb2c54320c21e729220921bc65de9 |
| `counts_engine.py` | 54101cd87552b10b6f2ddf3bc607c791125d541b0f4f4fe230ec1e2093f3df01 |
| `paper_map.json` | ca6644fe3a89d57fccb8e625e803a39a6125d7f63d964906775f7ad2f5f2be9d |
| regenerated `fixtures.json` | 3c123fd30e1cb325ce8fa94982fab7335a1524d47671e0b58626f383340aec75 |
| regenerated `TESTS.txt` | c10ba8da4fc30d5ca4aa767fc5df0bf0da8374a9058a25d6cde23e5b6543d249 |
| regenerated `PAPER_KEYS.txt` | ceaf73ad495e282c95a1a89e3faa7343420d336de446d61df9bc7c8e532412a5 |

**My own checks** (my own exact arithmetic; the package was imported only for comparison):

| ID | Check | Result |
|---|---|---|
| C1 | Weight, limit and residues of (4.1), counts 2–8 | Printed form fails; swapped form matches |
| C2 | (6.2), (6.3) at [f,q] = 0 | Zero except light c = 2 and gravity c = 4 (harmless only if the account is the graviton) |
| C3 | (6.2), (6.3) on all six branches with (A.1) | Gravity passes for c ≤ 3; light is off by exactly −1 |
| C4 | Shift exponents, c = −N…N | N−2−c; light at c = −1 gives +1 |
| C5 | Count-8 webs, 72 random records | All residues match D4 |
| C6 | Channel signs from D4 | T and U equal in 152 of 152 cases; (3.11), (3.12), (5.5) confirmed |
| C7 | Two-account records (a₁,a₁′,a₂,a₂′) | Fixes relative phase; gravity with c = 3 beside c ≤ 2 is impossible without twins |
| C8 | Census of acts | 224 = 54 + 80 + 31 + 24 + 24 + 11 |
| C9 | Closed three-species tables | 20 of 19,682; 2 definite, 18 indefinite |
| C10 | Massive bodies | (3,1,0) at generic angles, (3,2,1) at 180° |
| C11 | Table 2, both halves (ranks mod 2⁶¹−1) | All entries agree |
| C12 | Soft marks at the printed direction, round trip, charges, hydrogen, pull ratio | All printed values agree |
| C13 | Lemma 3.2 (1,437 cases), Lemma 3.1, family (3.9) | 0 mismatches |

**Limits:**
- I had no literature access, so Table 7 and the citations were checked from memory only. I could not confirm reference [43].
- I did not check amplitudes beyond four ends (except the C1 example) or the loop integrals numerically.
- I read all 43 PDF pages and found no broken references.
- I changed nothing in either folder. A listing of `/tmp` showed another review's output folder, which I did not open.

## (d) What survives

**As stated** (proofs checked by hand, plus the machine checks above):
- Proposition 2.5, Theorem 2.6, Lemmas 3.1–3.3, and Theorems 3.4 and 3.5 for finitely many species under D1–D6.
- Theorem 4.1(b), Theorem 4.2 with Table 2, and Proposition 4.3.
- Theorem 5.1, Lemma 5.3, Theorem 5.4, 5.5(b), the uniqueness clause of 5.5(c), and Theorem 5.6.
- Theorem 6.2 (as a reformulation) and Theorem 6.6.
- Proposition 7.3 under its listed assumptions, and Proposition 8.1.

**After repair or narrowing:**
- Theorem 3.6, once odd n is treated for both exchange signs.
- Theorem 4.1(a), with the brackets swapped.
- Proposition 4.4, for θ ∈ (0,π).
- Theorem 5.5(a), using the four-account record for the phase.
- The cutoff at |c| ≥ 5, only on webs that contain gravity.
- Corollary 6.3, on webs containing a spinning species.
- Theorem 6.4: gravity for c ≤ 3 on the (a,Q,a′,Q′) record, and light for c ≤ 1 after the sign fix. Both worlds then hold for matter of count 0 or 1, with the remaining records cited rather than proved.
- The shift obstruction, for |c| ≤ 2 with the orientation stated.

**Not established, and mostly conceded by the paper:** that gravity must exist, that counts 0 and 3 are absent, or that light and gravity are the only possible long-range forces. The defensible headline is: *at tree level, with finitely many massless species in flat spacetime, a helicity-preserving quantum that reads a conserved quantity has count 2 or 4, and count 4 couples universally.*
