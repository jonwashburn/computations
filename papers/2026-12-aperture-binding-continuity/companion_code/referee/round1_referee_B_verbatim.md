# Referee report: "The Aperture Law, Conscious Binding, and Continuity"

Section files are in `paper/sections/`. Theorem numbers follow the compiled PDF, which I viewed in full (49 pages).

## (a) Verdicts

- **Theory / Claims: `MAJOR REVISION`.** One theorem part, Eq. (5.2), is false, and it is repeated in the abstract, introduction and scope section. The repair is short and needs no new research. With it and the P1 list done, I would expect `ACCEPT WITH NARROWED SCOPE`.
- **Engineering / Mathematical Utility: `DIAGNOSTIC ONLY`.** The code is reproducible, and my own implementation matched every value I tested. But φ responds to a narrow kind of periodic pattern, so it is not a general detector of binding.

## (b) Findings

### P0 (blocking)

**P0-1. Theorem 5.1(c), Eq. (5.2), is false** (`05_dial.tex:19-22`, proof at `:45`). It is repeated at `00_title.tex:19`, `01_introduction.tex:5`, `:14`, `:31` and `13_scope.tex:8`.

- **The error:** the proof lets the aperture choose the best measurement in each sector. R's measurement must also be optimal in both sectors, and R cannot know which sector occurred. The argument proves only "≤".
- **Counterexample:** take (|0⟩|10⟩ + |1⟩|01⟩)/√2 with A₀ trivial. The true optimum is max(2, 2√2 sin²t). At t = 45° that is 2, while the paper claims 2.414.
- **Conflict with no-signalling:** at 45°, A and O hold identical states. The same R readings would then reach 2.414 with both, but no-signalling caps the sum of the two scores at 4.

| State (at sin²t = 1/2) | F(R,A₀) | F(R,A₀O_pair) | Claimed | Best found |
|---|---|---|---|---|
| Counterexample above | 2.0000 | 2.8284 | 2.4142 | 2.0000 (exact) |
| Nontrivial A₀, partly entangled (q = 0.9) | 2.3324 | 2.8284 | 2.5804 | 2.3324 |
| Amplitude damping | 2.2170 | 2.8000 | 2.5085 | 2.4942 |
| Control: the paper's ten-exchange state | 2.4495 | 2.8284 | 2.6390 | 2.6390 |

- **Repair:** F is convex in sin²t and never exceeds the claimed line. Equality holds for all t exactly when one choice of R readings is optimal at both ends.
- **What this leaves intact:** Theorem 5.2(d) is correct, but its proof cites 5.1(c). It needs one added sentence: the readings σz and σx are optimal for every V.
- **Why the code missed it:** `paper_map.json` stores Eq. (5.2) as text, so the false formula is counted among the "114 formulas and statements" that match.

### P1 (narrowing, attribution, exposition)

**P1-1. Undisclosed limits of φ** (`08_coherence.tex`, Eqs. 8.5–8.6). φ compares each stream only with itself, at a lag of about half the window.
- Two different voices, β_j and β_{j+1}, give φ = 0 exactly at m = 16 and m = 1032, although neither is an affine function of the other.
- The reference web with independent random signs gives a median φ of 0.00014 at m = 1032, against 0.16602 for the periodic voices.
- With the paper's voices, a hub with six or more spokes never exceeds θ = 1/12 at any horizon.
- The paper's own proof shows four of the five decoys vanish through missing directed crossings. Only lockstep tests the area formula.
- "Distinguish a genuinely bound web" (`01_introduction.tex:7`) must be narrowed. φ = 0 does not show splitting or lockstep.

**P1-2. False or incomplete steps whose conclusions survive**
- `05_dial.tex:50`, "Every condition … is necessary", is false. Two full receivers, or angles t and −t, also satisfy Eq. (5.1) to about 3e-16.
- `10_obstructions.tex:30`: a ping with s = −1 acts as diag(−1, +1), not diag(−1, −1).
- `10_obstructions.tex:30` also says uniform reversal "need not kill φ". Reversing h₃(16) alone takes φ from 3/16 to 0, so state both facts.
- `b_continuity_proofs.tex:52`, "every surviving stream … encounters the occupied leaf", is false. With input on account 4, stream (3,[5],[6]) is idle in 28 of 28 rounds.
- `06_silence.tex:11`, Theorem 6.1(b), needs "and no later exchange joins R to A". One such exchange changed ρ_A by 0.21.

**P1-3. Overstated independence**
- `00_title.tex:21` says the postulates are proved independent "of each other". Proposition 7.1 does not show this, and `07_postulate.tex:45` concedes the gap. The wording at `13_scope.tex:9` is right.
- `01_introduction.tex:24`, "four independent" properties, contradicts Table 9, where C4 implies C1 and C3 implies C2.
- Table 9 (`12_continuity.tex:99`) claims the "exact" structure but lists 7 of 12 ordered pairs. That C2 and C3 do not imply C1 needs a static archive, because all six histories pass C1.

**P1-4. Overstated verification and provenance**
- `c_checks.tex:3` says all numbers come from the suite. §12.4, Appendix B.3 and the typed cells at `12_continuity.tex:92-93` do not. `check_paper.py:511` silently skips fractions with both parts ≤ 12.
- `08_coherence.tex:88` says Theorem 8.3(a)–(d) are tested directly, but part (c) never is.
- `c_checks.tex:6` claims forty decimal places. The Bell-score comparisons use tolerances from 1e-24 to 2e-14.
- `01_introduction.tex:44` says every number carries a tag, but `\val` prints only the number (`preamble.tex:115`).
- The PDF figures come from a script outside the checked pipeline that reads an unshipped `model/fixtures.json`.
- C4 has no independent second route: `tests/test_independent.py:461` compares it with a typed literal.

**P1-5. A solved question is listed as open** (`12_continuity.tex:130`, `13_scope.tex:38`). Holevo's bound already limits one unit on |B_loc| accounts to log₂|B_loc| bits. The vectors 0, e_a, 2e_a are not distinct physical states.

**P1-6. Missing credit** (from memory; the author should verify).
- Quantum Darwinism (Blume-Kohout and Zurek) has the identity I(S:F) + I(S:rest) = 2H(S), the closest precedent for the "Aperture Law".
- CHSH monogamy (Toner; Toner and Verstraete) and Holevo (1973) should also be cited.

**P1-7. The list of inputs is incomplete** (`13_scope.tex:15-23`). It omits the C4 criterion, which the paper tags `[Postulate]` elsewhere. Theorem 11.2(b), "permanent ledger retention", is only a property of joining lists and should be labelled definitional.

**P1-8. Scope wording.** I found no EEG, clinical or carrier overclaim in the paper's main claims, and the disclaimers are explicit. These leftovers should go:
- "a biological input" (`12_continuity.tex:141`).
- Class III "non-local reading dynamics on the permanent ledger" (`:146`), which is undefined and in tension with Theorems 6.1 and 6.3.
- README line 78, "prove logical and dynamical possibility", which conflicts with the paper's "none is established dynamically".
- "Conscious Binding" in the title, which presents a postulate as a result.

**P1-9.** `06_silence.tex:100` makes an uncited universal claim about published Bell experiments. Cite it or soften it.

### P2 (polish)

- `05_dial.tex:138`: the Figure 1 caption says dashed and dotted, but the curves are dotted (9/10) and dash-dotted (99/100).
- `06_silence.tex:36` uses the opposite signs for o₀, o₁ from `05_dial.tex:101`.
- `05_dial.tex:64`: the third mark exchange is not the identity on every full-account branch.
- `05_dial.tex:105`: "looking whether (4,5) holds a unit" is not a single-account lookup. Unmark first, then look at account 4.
- `05_dial.tex:111`: move the proof's "empty or full ancillas" into the statement of Proposition 5.3.
- `09_histories.tex:88`: adding only 4 or only 5 gives φ = 0, because the key needs both.
- `09_histories.tex:56`: key (0,[3],[1]) has y = −x, not y = x. At `:59`, "honesty points" is informal.
- `03_share.tex:76` should say "nonzero eigenvalues". At `:37`, the splitting of A holds only on its support.
- `12_continuity.tex:24` should cite Theorem 8.4(b). At `:131`, add "distinct" to the no-cloning sentence.
- Theorem 6.3 should define the joint state of accounts evaluated at different times.
- `00_title.tex:21`: "gauge-invariant" needs the body's qualification (raw U(1), post-extraction U(2)).
- `14_related.tex:12`: "ad hoc exclusion rule" is tendentious. From memory, earth-mover distance applies only to IIT 3.0, and "explanatory gap" is Levine (1983).
- θ carries two tags, although README line 49 says tags do not overlap. `build_fixtures.py:771-777` tags open questions `[Calculated]`.
- Unexplained terms: K (`11_whole.tex:55`), and "head-lookup" and "unconstrained binding interface" (`07_postulate.tex:45`).
- Unused engine functions at `aperture_binding_engine.py:692`, `:696`, `:700`, `:746`.
- `a_streams.tex:37`: straight quotes print as a closing quote on p. 43.
- `recognitionphysics-paper.sty:28-29` has internal comments. `fonts/` and `brand/` are missing, so the source cannot be compiled from this tree.

## (c) Verification ledger

**Prescribed run:** `reproduce.py --from-scratch` exited 0 with "EVERYTHING PASSED (9.9 s)" on Python 3.14.6 and mpmath 1.3.0.
- 163/163 tests passed in each of two byte-identical runs.
- 6365 tagged numbers (2613 `[Calculated]`, 3752 `[Model input / derived bound]`), 29 CSV tables and 6 SVG figures were produced.
- 8 independent, 26 checker, 23 engine and 11 reproduce tests ran with 0 failures.
- 352 printed numbers (262 keys), 9 tables and 114 formulas or statements matched.
- All 20 entries in `SHA256SUMS` verified. The three regenerated files below are byte-identical to `published/`.

| File | SHA-256 |
|---|---|
| `paper/main.tex` | `f80edd2c6a8d8a6fc8e6983120870f17968cac9a4e9507a83db9cfc9d9b40e55` |
| `paper/main.pdf` | `3968d57a7431df02ab23330129b6bca7fd2a62d9b0b63a79628d9dee43dc7e5e` |
| `paper/references.bib` | `497f3fb109272e11aa66dbd8e112fe4cc81123217ddc4c4ea72eb352f7011626` |
| `05_dial.tex` | `162bcaa3006e361b1853b9f16b569d876bbf895d5e8e19eea3e24059e08d7363` |
| companion `SHA256SUMS` | `18764dcb224148ba25a7a8ed417dfaf4dbe3e5a645c6d6350277fc769d70f2ab` |
| `fixtures.json` | `92f99beb0e8ac4a1d607251fd03dd2d9f44448d05c62c9b081a12fc6c792cefb` |
| `TESTS.txt` | `9425594ce32b9f6f7712f18b7a44735c776367d94325159c5801396c83882e53` |
| `PAPER_KEYS.txt` | `108559828255eb7df5f17877f4216da0987ae3504b9dc05849c36fe7a496dcc7` |

**My own checks** (written from the paper's text, without importing the engine):

| Check | Result |
|---|---|
| Eq. (5.2), two separate optimisers | False (see P0-1) |
| Eq. (5.1) on random states | Holds to 2e-16 |
| Tables 2, 3, 5; Table 4 row 3; Prop. 6.2; Figure 2 bars | All match |
| Theorem 4.1 (200 random cases); Theorem 6.4 (300 random states) | No violation |
| Theorem 7.2 and Cor. 7.3 (250 random families, 413,000 pairs) | 0 violations |
| Theorem 8.3(c), 500 random loops | Holds to 8e-16 |
| Table 6 at k = 3, 257, 2049 | All match exactly |
| Nesting in a bath, 52 of my own seeds | Always 6 subsets and the same 2 perspectives |
| Table 8, all eight rows, including C4 and the typed cells | All match |
| §12.4(1)–(3) and Appendix B.3 | φ and C4 results confirmed |

**Limits of this audit:**
- Theorems 3.3, 6.3, 10.3, 12.2 and 12.3 were checked by hand only.
- Literature points are from memory.
- I did not rebuild the PDF, and did not read `make_tables.py` or the companion `make_figures.py` in full.
- I edited nothing in the audited folders. My check scripts were run inline and not saved.

## (d) What survives

- **Part I:** everything except Theorem 5.1(c), which survives only as an upper bound. That covers conservation, monotonicity, the two-sided and signature formulas, the linear share dial, the ten-exchange history, silence (with the added hypothesis), light-cone silence under its stated assumptions, and the carrier bound. All of it is standard quantum information, as the paper says.
- **Part II:** ultrametric gluing, laminar nesting, the bounds, invariances and zeros of φ, the closed forms in Table 6, and the three obstructions. These are correct mathematics about a chosen functional, not evidence that φ measures binding or consciousness.
- **Part III:** the spanning-cut classification, horizon-island vanishing, trace invariance of Fut and C4, the constructive witness, the separation of the six histories, and the three degeneracies.
- **Not established, as the paper mostly admits:** Postulates 1 and 2, uniqueness of φ, any clinical or EEG correspondence, any biological or post-biological carrier, and personal survival.