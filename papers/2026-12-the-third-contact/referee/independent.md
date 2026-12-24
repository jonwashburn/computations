# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT
Engineering Utility Verdict: N/A (pure theory)

Theorem 2 is correct as stated: for a definite book with D > 0 and the one fixed turn, the exact tables through three contacts determine the book up to a common invertible change of basis, and so determine every later probability. I rebuilt the proof by hand, including the blocked and cancelling cases, and found no error in any displayed equation or number. The strongest concern is the phrase "sharp in general". Three is the best uniform bound, but for almost every complex book two tables already suffice. Practical usefulness is a separate question and is not established, because the result assumes exact probabilities and a postulated law and gives no error bounds. It also does not extend to randomly mixed preparations, which can agree through three contacts and differ at the fourth.

## 2. Claims

"§" refers to main.tex and "part" refers to this report.

| # | Claim | Location | Class and support | Assessment | Necessary hypotheses |
|---|---|---|---|---|---|
| 1 | Contacts follow the squared-area law with one fixed turn | §2, eqs. (1), (2) | ASSUMED. Tagged [Assumed]; no source or data | Consistent stipulation, not shown to describe any system | Finite labels, D > 0 |
| 2 | Ordered probabilities sum to one, and a contact preserves Q, D and its own area | §2 | PROVED. Squared areas over unordered pairs sum to D; U is unitary with determinant 1 | Sound | D > 0 |
| 3 | The two-pass condition and port symmetry fix the turn up to overall phase and the sign of i | §2.1 | PROVED. Zero retention forces t = ½ and a = e; b = c then gives b = ±ia | Sound; the paper says the phase, sign and uniform use are supplied separately | Unitary 2×2 map, full transfer in two passes, port symmetry |
| 4 | Preparations + and − agree through length two and split at three, with P(02,12,01) = (1−q)²/432 | §3, eq. (4), Table 1, Figure 1 | PROVED by exact calculation, redone in part 4 | All entries, totals and disk radii are right | The two stated books |
| 5 | The third table returns z = ±√2 for row 1 | §4, eq. (6) | PROVED. R = s·m₀₂·Re z = ±1/3, and z has squared modulus 2, so Im z = 0 | Sound; real entries are not presupposed | m₀₁ = 0, m₀₂ > 0 |
| 6 | Lemma 1: the tables give every product of two areas with a common endpoint | §5 | PROVED. Full argument in part 4 | Sound in every branch | Exact tables, definite book, D > 0, fixed turn |
| 7 | Theorem 2: agreement through three contacts, G = Hg, and agreement at all lengths are equivalent | §6 | PROVED. Full argument in part 4 | Sound for any finite label set | As claim 6, with the same labels for H and G |
| 8 | The bound three is "sharp in general" | §6, end of Theorem 2 | PROVED as a uniform bound, by claim 4 | Right as a worst case; typical complex books need only two (P1-1) | At least three labels |
| 9 | Knowing which histories are possible is not enough | §6.1 | PROVED. Each area is affine in x, so only countably many x are excluded; Theorem 2 then forces a difference | Sound | Books H_x of §6.1 |
| 10 | Summing over writings leaves law (2) | §7.1 | PROVED from an ASSUMED joint law. Each K sums to one, starting from the last step | Sound but conditional | Stated factorization; credit update independent of the writing |
| 11 | D is total rest mass squared, and the first table gives each subset's fraction | §2, §7.1 | IDENTIFIED. The fraction formula is Cauchy–Binet on the subset; the mass reading has no source | Formula sound; mass reading cannot be traced (P1-2) | A bridge from credits to mass |
| 12 | P(02,12,12,02,01) is 0 or 1/3888 | §8, eq. (9) | PROVED by exact calculation, redone in part 4 | Right | Claim 1 and the two recovered books |

## 3. Problems

**P0.** None.

Both P1 items are fixes to wording and citation. Neither affects a proof.

**P1-1. "Sharp in general" holds only as a worst-case statement.** Type: ambiguous scope.
- **Location:** last line of Theorem 2; the abstract's opening question; last paragraph of §5.
- **Evidence:** With A, B, C as in Lemma 1, put a = AB̄, b = BC̄, c = CĀ. Their product is positive, so their phases sum to zero.
  - If all three pairs can meet, two tables give the modulus and imaginary part of each. That leaves each phase φ known up to the swap φ → π − φ.
  - Suppose no imaginary part is zero. Swapping one phase breaks the sum, or does nothing if φ = ±π/2. Swapping all three shifts the sum by π. Swapping two keeps it only if the third phase is 0 or π, which is excluded.
  - Two tables then fix every product in chart (8), and so the book. The remaining books have a vanishing area or imaginary part and form a set of measure zero.
  - The paper's example lies in that set. There, two tables miss more than a sign: z = √2·e^{iθ} gives the same first two tables for every θ.
- **Consequence:** Readers will take the third table to be normally necessary. With exact probabilities it is redundant for almost every complex book. It does real work for special books, including real ones such as the example.
- **Remedy:** Write "sharp as a uniform bound for every n ≥ 3" (append zero rows to the example) and state the two-table result beside it.

**P1-2. Exchange Physics is never sourced.** Type: missing citation.
- **Location:** abstract; §2, first two paragraphs; §7.1, first paragraph; bibliography. The page and transcript repeat the rest-mass statement without a source.
- **Evidence:** None of the five references is given as a source for the framework. "Credit description", "one kind of exchange" and "writing table of determinant one" are used without definition. The units of a credit are also unstated; D = mass² implies mass^{1/2}.
- **Consequence:** A reader cannot separate inherited premises from new ones, or check the rest-mass identification. The theorem is unaffected, because §2 states everything the proof uses.
- **Remedy:** Cite the defining source with section numbers, or say that §2 is the whole definition. In §7.1, drop the conditions that the sum over writings never uses, or say where they matter.

**P2-1. The failure for mixtures is understated.** Type: incomplete scope statement. This is P2 because the definite-book condition is stated plainly.
- **Location:** §7.1, "Mixtures average probabilities across books"; the experimental requirements and last sentence of §8; index.html, "need separate arguments".
- **Evidence:** Let M be a fair mixture of the paper's two books, z = ±√2, and N a fair mixture of z = ±i√2. They agree on every sequence through length three. P(02,12,01,01) is 1/648 for M and 1/1296 for N (part 4).
- **Consequence:** Someone comparing repeatable but random preparations could pass every three-contact test and forecast wrongly at the fourth contact.
- **Remedy:** Say that the conclusion is false for mixtures, and list "the same book on every run" as a requirement. The three tables can test this themselves (part 4).

**P2-2. The companion code tests the example, not the theorem.** Type: limit of the supplied evidence.
- **Location:** `recover` in model.py; `read` in test_calculation.py; `SOURCE` in check_paper.py.
- **Evidence:** `recover` rejects any table where 01 can open, or where 02 or 12 cannot. `read` exercises the branches of Lemma 1, but only on three labels with rows 0 and 2 as the standard basis. No test covers four labels, the full chart (8) or §6.1. The string checks and SHA-256 lock detect edits; they do not show that the text is right. The paper's [Calculated] tags never point to the code.
- **Consequence:** A passing run would support Table 1, Figure 1 and equation (9). Theorem 2 rests on the written proof.
- **Remedy:** Add a general reconstruction routine tested on exact books with four or more labels. Add a sentence in the paper saying what the code covers.

**P2-3. A and B change meaning between the page and the paper.** Type: presentation.
- **Location:** index.html, the captions and the transcript call the preparations A and B. From §3 on, the paper uses A and B for areas and + and − for the preparations.
- **Evidence:** The transcript links directly to PDF page 3, which should be §3. The correspondence between A and q = +1 is stated only inside a collapsed panel on the page.
- **Consequence:** "They cancel in A and add in B" becomes confusing once the reader follows the link.
- **Remedy:** State the correspondence in §1 or §3 and at the top of the transcript.

**P2-4. Small clarifications.** Type: preference. None affects correctness.
- "Definite" appears in the abstract and Theorem 2 but is explained only in §7.1. Define it at first use.
- The length-three table already contains the shorter ones, by summing over the last contact. Saying so would simplify condition (i).
- Orientation carries no information, so the page's "32 of 216" is 4 of 27 unordered sequences.
- §6.1 could name an explicit witness, x = ±√3 (part 4).

**Unscored release check.** In index.html, both video sources and the three film links use the host `films.invalid`. That domain ending is reserved and does not resolve, so a page published with this text could not load the film. The exhibits do not show the published page.

## 4. What is solid

All of this was done by hand. Notation follows Lemma 1: A = d_ik, B = d_jk, C = d_ij, s = 1/√2, with overbars for complex conjugates.

**Lemma 1, for every zero pattern.** One identity drives the proof. If a contact replaces X by s(X + iY), the new squared modulus is ½(|X|² + |Y|²) + Im(XȲ). If A or B is zero the product is zero, so take both nonzero.

1. If C ≠ 0, contact ij sends A to s(A + iB) and yields Im(AB̄).
2. Contact jk sends A to s(A + iC) and yields Y = Im(AC̄).
3. Contact ik keeps A and gives B′ = s(B − iC) and C′ = s(C − iB). If B′ ≠ 0, a following jk yields Im(A·conj C′) = s(Y + Re(AB̄)).
4. If C = 0, contact ij becomes possible after ik, because C′ = −isB. It yields s·Im(AB̄).
5. If B′ = 0, then B = iC, so Re(AB̄) = Y with no further contact.

Cases 4 and 5 cannot occur together, because C = 0 gives B′ = sB ≠ 0. Every division is by the probability of a possible prefix of length at most two.

**Theorem 2.** With m_ab > 0, row i has coordinates d_ib/d_ab and d_ia/d_ba in the basis h_a, h_b. These are Lemma 1 products divided by m_ab. Equal tables therefore give equal coordinates X, and G = X·F_G = H·F_H⁻¹·F_G. Conversely, g acts on the right and turns act on the left. Every area scales by det g and D by |det g|², so all probabilities agree. This covers any finite label set, including zero rows.

**A book outside the paper.** Take rows (1, 0), (1+2i, 1−i), (0, 1), so A = 1, B = 1+2i, C = 1−i and D = 8. Weights below are multiplied by D.

| Prefix | m₀₂ | Average it is compared with | Result |
|---|---|---|---|
| 01 | 1 | (1 + 5)/2 = 3 | Im(AB̄) = −2 |
| 12 | 5/2 | (1 + 2)/2 = 3/2 | Y = 1 |
| 02, 12 | 15/4 + √2 | (1 + 13/2)/2 = 15/4 | Re(AB̄) = √2/s − Y = 1 |

The recovered value 1 − 2i equals AB̄ computed directly. Here Im(BC̄) = 3 and Im(CĀ) = −1 as well, so by P1-1 two tables already fix this book.

**A harder pair than the paper's.** The books with (A, B, C) = (1, 1, ±1 + i) have no blocked first contact, yet they agree through length two because AB̄ is real. They split after 02, 01, where D·m₀₂ is 7/4 ± 1/√2. Lemma 1 predicts exactly this.

**The example and the fifth contact.** With A = d₀₂ and A² = 1/3, the areas (d₀₂, d₁₂, d₀₁) run as follows.

- Start: (A, √2·qA, 0).
- After 02: (A, qA, −iqA).
- After 02, 12: (s(1+q)A, qA, is(1−q)A). This gives all six rows of Table 1 and equation (4).
- After 02, 12, 12: (qA, qA, iA).
- After 02, 12, 12, 02: d₀₁ = is(1−q)A. The five-contact probability is (1/6)⁴(1−q)²/12, which is 0 or 1/3888.

The disk radii 1.837 and 1.061 follow from 4.50·√(1/6) and 4.50·√(1/18). I also enumerated the third table. The sign q matters only for endings 01 and 02 after 02 then 12, and for endings 01 and 12 after 12 then 02. Counting orientations gives 32 entries, which confirms the page. The numbers in the captions, transcript and static page text agree with the paper.

**Mixtures.** For z = √2·e^{iθ}, the first two tables do not depend on θ, and every length-three entry is affine in cos θ and sin θ. Both averages vanish for M and for N, so their three tables match. Since P(02,12,01,01) = (1 − cos θ)²/1296, the two averages are 1/648 and 1/1296.

The definite-book hypothesis is nevertheless testable:

- Repeating a contact leaves its area fixed, so for a mixture P(e,e) = P(e)² forces m_e to be constant.
- P(e,f,f)·P(e) = P(e,f)² does the same one level down.
- Lemma 1 then returns the average of AB̄, whose modulus reaches √(m_ik·m_jk) only if AB̄ is constant.

So no mixture of inequivalent books can reproduce the three tables of a definite book.

**Possible histories (§6.1).** Products of turns have entries in Q(√2, i), so every isolated zero in x lies in that field. √3 does not, so x = ±√3 is an explicit pair. It splits at P(02,12,01) = 3(2 ∓ √3)/2744.

**Turn calibration (§2.1).** The retention formula follows from (W²)₂₁ = c(a + e) and |a+e|² + |a−e|² = 4t. Port symmetry is a needed premise. Without it, a = e = s with b = is·e^{iφ} and c = is·e^{−iφ} also transfers fully in two passes.

**Code, read but not run.** `turn`, `law` and `recover` match equations (1), (2) and (6) in exact arithmetic. `read` handles both exceptional cases of Lemma 1 from joint probabilities alone and is compared with direct determinants, so that test is not circular.

## 5. Confidence

| Claim | Probability | Reason |
|---|---|---|
| 1 | 0.99 as a consistent model; not rated as physics | The rules cohere; no exhibit bears on nature |
| 2 | 0.995 | Short identities, rederived |
| 3 | 0.99 | Rederived from the matrix square |
| 4 | 0.995 | Every weight recomputed |
| 5 | 0.99 | Checked directly and through Lemma 1 |
| 6 | 0.99 | Each branch rebuilt and tested on books outside the paper |
| 7 | 0.99 | Short algebra once claim 6 holds |
| 8 | 0.99 as a uniform bound; 0.02 that a typical complex book needs three | The example proves the first; the phase argument in P1-1 excludes the second |
| 9 | 0.99 | Argument checked and an explicit witness found |
| 10 | 0.99 given the assumed joint law | One summation |
| 11 | 0.99 for the formula; mass reading not rated | No source supplied |
| 12 | 0.995 | Recomputed step by step |

**Overall assessment:** Lemma 1, Theorem 2 and its worst-case sharpness are correct as scoped, and main.tex contains no materially wrong equation or number. Probability: 0.97. The remainder allows for a slip in my own hand calculation.

## 6. What would change my mind

**Toward a lower rating**
- Two definite books with D > 0 that share all three tables but are not related by a common g. The places to look are C = 0 and B = iC.
- An exact calculation on a book with four or more labels in which Lemma 1 returns a wrong product.
- A defining source for Exchange Physics that gives a different contact law or update from §2.

**Toward a higher rating**
- A machine-checked proof of Lemma 1 and Theorem 2.
- A general reconstruction routine that passes on exact random books, including blocked and cancelling cases.
- For practical use, error bounds on the recovered rows in terms of the rarest opening, plus data from an apparatus with a calibrated turn.

**On my own findings**
- P1-1 would fall if a book with no zero area and no zero imaginary product had an inequivalent partner with the same two tables.
- P1-2 would be resolved by one adequate reference.

## 7. Not checked

- **Execution.** I ran nothing. A clean run of reproduce.py under CPython 3.10.12, with its two JSON outputs, would resolve this.
- **File identity.** I did not compute the hash of main.tex to compare with `SOURCE`, and SHA256SUMS was not supplied. Computing both would settle whether the code locks this text.
- **The PDF.** The compiled paper and its style file were not supplied. Page count, layout and the page-numbered links need the PDF.
- **Interactive page.** page.js, data.js, captions.js and page.css were not supplied, so I cannot say that any control works. The value shown for 12, 02, 01 comes from a script; it should be 1/864 for A and 1/96 for B.
- **Film.** I read only the captions and transcript. I saw no frames and followed no links.
- **Cited papers.** The descriptions, theorem numbers and versions of the five references are unverified. Reading the cited passages would resolve this. I also cannot assess novelty.
- **Physics.** Whether Exchange Physics says what is attributed to it needs its source. Whether any system obeys the law needs observations.