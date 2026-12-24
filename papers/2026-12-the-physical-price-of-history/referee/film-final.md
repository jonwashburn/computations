# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: N/A (pure theory)

The central result is that a device which writes n contact labels with exactly the right joint probabilities, keeps them readable and returns r copies untouched needs n + r copies, and that n + r is enough. I checked both halves by hand, along with the second theorem about single words, and found no error. The theorems stand at the scope they state, but the title and the film need narrowing. The contact law is an assumption whose source model is not cited, and no frame tells the viewer it is assumed, so the word "Physical" is unsupported. The count also holds only for zero error: with three sites, I find that 109 copies can imitate the 110-copy result with fidelity 110/112, about 0.98, where 1 is exact. There is no device or code here to build on or to call unsafe, though the film would be a useful teaching aid once the P1 items are fixed.

## 2. Claims
Frames are numbered 1 to 20 in reading order, one per five-second card, so frame 6 is 0:25. The sign § refers to main.tex. "Reader" means the device, as in the paper, and "viewer" means a person.

| # | Claim | Class and support | Location | Assessment | Hypotheses needed |
|---|---|---|---|---|---|
| 1 | Contacts follow a determinant law, and each contact mixes two rows. | ASSUMED. Given as model input with no source. | §2; frames 3–7 | Consistent: chances sum to one after every prefix. Nothing supplied shows a real system obeys it. | Two-column complex matrix of rank two, finitely many sites |
| 2 | One fresh copy yields the next contact with the right conditional chance. | PROVED. Expanding both rows of each determinant gives `u_UH = (U⊗U) u_H` for unitary U. | §2, eq:move | Sound for any unitary update. | Claim 1 |
| 3 | n + r copies suffice, and the writing can be undone. | PROVED by induction on the labels; argument in section 4 below. | §3; frames 6–13 | Sound. Repeated-site labels were the awkward case; they get an identity gate and zero amplitude. | No label read or leaked before the undo |
| 4 | No exact reader can manage with fewer than n + r. | PROVED. Theorem 1, for d ≥ 3 and all n, r ≥ 0; argument in section 4 below. | §3–4; frames 16–20 | Sound. Collective readers, hidden environments, random seeds and word-dependent phases do not escape it. Two sites do, and are excluded. | Exact law, distinguishable labels, one linear device for every state, copies as the only information about the state |
| 5 | 100 kept labels and 10 returned copies take 110; 109 miss by a factor √2. | PROVED as the case n = 100, r = 10 of claims 3 and 4. | §4; frames 18–20 | Correct. Both overlaps are near 3 × 10⁻¹⁷, so the gap is a relative one. | As claim 4 |
| 6 | All copies can come back only if the history goes. | PROVED. Setting r = m in claim 4 forces n = 0, and claim 3 gives the undo. | §3–4; frames 10–13 | Sound. It also rules out restoring every copy after someone has read and kept the word. | As claims 3 and 4 |
| 7 | For one word, correct probabilities on all complex states fix every inner product between the outputs. | PROVED. Theorem 2, eq:gram; argument in section 4 below. | §6 | Sound. It fails if only real states are tested, so "complex" is essential. | One linear map, n ≥ 1, at least n copies |
| 8 | The branch for one word holds exactly what the r spare copies hold. | PROVED. Equal inner products on two families give one isometry between their spans. | §7 | Sound for the whole branch but not for a part of it, as the paper says. | Claim 7, nonzero word amplitude |
| 9 | The sample path has chances 1/4, 1/8, 1/8 and path chance 1/256. | PROVED by direct calculation. | §5; frames 4–9 | Correct. | The example G |
| 10 | Approximate readers may need fewer copies. | ARGUED. Stated without a quantity. | Frame 15; compare §8 | Correct; section 4 below gives a figure. | Some error allowed |
| 11 | This is the physical price of history. | IDENTIFIED. No bridge from the assumed law to a system or experiment. | Title; frame 1 | Unsupported as a statement about nature. The paper itself disclaims energy, time and memory. | A real system shown to follow claim 1 |
| 12 | The result extends known fidelity and measurement arguments in the stated ways. | ARGUED. | §9 | Plausible, and it credits precedent. I opened no source. | Accurate citations |

## 3. Problems

**First ten seconds (frames 1–2).** A stranger sees four matching blue spheres and a clear question: can they be used and still come back? The heading and picture work together. The viewer does not learn what was copied, what a history is, or that "the reader" is a machine that writes. In ordinary English the reader is the person looking at the card, and the machine is never drawn.

**Sequence A, watched straight through.** From 0:10 to 0:25 the viewer gets vectors and determinants. From 0:25 to 0:40 three lenses turn gold while arrows collect below. From 0:50 to 1:05 the lenses turn blue again in reverse order and the labels vanish. This is the best passage, because the count beneath it always adds to four. At 1:05 the hall gives way to black, the numbers jump from 4 to 100 and 10, and the remaining 35 seconds are text, bars and dots.

**Sequence B, captions on.** Under default rendering each caption begins 39% of the way down the frame. That puts it over the lenses and later the bars, repeating words already in the picture (problem 5).

**Sequence C, transcript only.** This person gets a better explanation than the viewer does. The transcript gives H's rows, the mixing rule and the statement that the law is assumed, none of which is on screen.

**What a stranger would retell.** "Writing the record uses one copy per entry. Run it backwards and the copies return, but the record is gone." That is the right idea and the film's main success. "Assumed rule" and "zero error" would probably drop out.

**What each layer carries.** Without the computation the first minute would survive, since the proof never uses 1/8, 1/32 or 1/256. The final 25 seconds would lose their point. Without the glass hall the proof would lose nothing, but without the bars in frames 18–19 it would lose its clearest step. With all text hidden, a viewer would see things used and restored but no history, because the history exists only as a line of type.

**Copy that addresses a grader.** "Three or more sites · copies only" (frame 14) and "Exact contact law · intact returns" (frame 15) are theorem hypotheses in shorthand. The paper's bracketed tags, such as "[Model input / derived bound]", have the same flavour.

**P0: none.** No theorem or number I checked is false, and the write-and-undo sequence can be followed.

**P1**

1. **"Physical" has no bridge, and the film does not say the law is assumed** (unsupported inference).
   - Where: frames 1, 4 and 15; the title, first sentence of §1 and bibliography of main.tex.
   - Evidence: The nearest on-screen hint is "Our rule" at 0:15, which becomes "Exact contact law" at 1:10. The words "assumed" and "the glass illustrates a mathematical reader" appear only in transcript.txt. The paper tags the law as assumed, but names an "Exchange Physics model" with no citation or motivation.
   - Consequence: A stranger will retell a model's bookkeeping as a law of nature, perhaps as an optics experiment.
   - Remedy: Put "An assumed contact law, illustrated in glass" on the first or last card. Cite the model or say it is introduced here. Consider "copy price", the paper's own name for Theorem 1, as the title. The vector `u_H` has the algebraic form of a two-fermion state and `L_c` that of a balanced beam splitter, which may offer a bridge, but the paper would have to make that case.

2. **The arrows look like hops between lenses** (visible flaw; the misreading is my inference, not observed behaviour).
   - Where: frames 3 and 6–8.
   - Evidence: Frame 3 prints sites 0, 1, 2 beneath a row of four lenses. "0→1" then appears as the beam reaches the first lens, and "1→2" as it reaches the second. The wrong reading fits twice before "2→1" breaks it at the third lens. Three sites against four lenses is a clue, but an easy one to miss.
   - Consequence: The lenses get taken for sites when they are copies, which hides the point that each label uses a whole copy.
   - Remedy: Call the sites A, B, C, draw all three inside each lens, and set each label under the lens that produced it. That would also give the history a visible form.

3. **The kept-history case is never shown for the four copies on screen** (omission).
   - Where: frames 10–14 and 20.
   - Evidence: Frame 13 answers the opening question: all four return and the history goes. Frame 14 asks what happens if the history must stay, then switches to 100 and 10 just as the hall disappears.
   - Consequence: The viewer must work out alone that 3 + 1 = 4 and 100 + 10 = 110 are the same rule.
   - Remedy: Add one card in the hall: "Keep these three labels and only one copy can return. Keeping them and returning all four would take seven."

4. **The proof cards omit what they rely on and move too fast** (omission).
   - Where: frames 6–8 and 16–17.
   - Evidence: The mixing rule behind 1/8 and the rows of H appear only in the transcript, at 0:25 and 1:15. "Overlap" and "linear isometry" are never explained. Every card lasts five seconds, and frame 16 holds about 178 characters, or 36 a second, roughly twice the usual ceiling for subtitles.
   - Consequence: The viewer cannot check 1/8 or H's 1/2, and has to take the failure of 109 copies on trust.
   - Remedy: Show H beside G as two small three-row tables, describe overlap as how alike two states are, and hold the proof cards longer. Cutting the 1/32 and 1/256 path chances would make room.

5. **The caption file and transcript do not fit the picture** (the missing lines are an error; the collision depends on a player I could not see).
   - Where: all 20 cues of history.vtt; transcript.txt at 1:05 and 1:10.
   - Evidence: Every cue is set to `line:39%`. In the stills the lenses fill about 35–60% of the frame height, and the bars sit near 41% and 56%. Every cue repeats words already burned in. "100 readable labels" and "10 untouched copies" (frames 14–15) are missing from both files at those times.
   - Consequence: Default captions would cover the lens colours and the bars. A transcript user first meets 100 and 10 at 1:25, after the question they illustrate.
   - Remedy: Leave the track off by default, move it clear of the graphics, and add the missing lines to both files.

**P2**

6. **Colours change meaning** (error against the film's own legend). Frame 6 says "Gold means in use". Gold is then state G in frames 16–17 and the output limit in frames 18–19, while G's rows were blue in frames 3–5. Neutral colours for H and G would fix this.

7. **The most important small print is the hardest to read** (preference). The count that carries the thesis, such as "3 in use + 1 intact = 4", ends the smallest line in frames 6–12. The main caveat, "Approximate readers may need fewer copies", is the faintest text in frame 15. The pale second lines in frames 1–13 also cross lit wall panels. Enlarge the count and the caveat.

8. **Some drawing choices are easy to over-read** (preference).
   - The gold ray looks equally bright as its path chance falls from 1/4 to 1/256.
   - The number of pale rays has no stated meaning.
   - The bars in frames 18–19 do not say they are drawn relative to the limit.
   - The "identical" lenses differ in apparent width by about a quarter in frames 4–5, apparently from perspective.

9. **Phone legibility** (estimate only). From the contact sheet, the smallest lines would be about 9 CSS pixels high on a 390-pixel portrait phone. Larger type or a portrait layout would help.

10. **Two undefined terms in the paper** (error). §5 uses "pulse" and "turn" for what §2 calls the amplitude and the gate. Use one set of words.

## 4. What is solid
I worked these by hand from the supplied formulas and ran no code.

**The law is consistent.** The squared minors over unordered pairs, divided by D, sum to one, and the factor 1/2 splits each between two orders. The gate is unitary with determinant one, so D is preserved. For G the minors on 01, 02, 12 are 1/√2, 1/√2, 0. After 0→1, row 1 is (i/2, 1/√2) and the 12 minor is i/2. This gives 1/4, 1/8, 1/8 and 1/256, as stated.

**n + r copies are enough.** Suppose the first t − 1 labels are written. Controlled on them, apply the accumulated row mixing U⊗U to the next copy. By claim 2 its amplitudes are the required conditional ones, and a swap moves them into the register. Induction puts amplitude `a_H(w)` on every word and leaves r copies untouched. Each step is unitary, so running them backwards restores every copy, provided no label has been read or copied elsewhere.

**Fewer are not enough.**
- Take H with rows (1,0), (0,1), (0,0) and the film's G. Their overlap is c = 2 × (1/√2) × (1/2) = 1/√2.
- Under H only 0→1 and 1→0 can ever occur, and the gate fixes that minor for both states. The 2ⁿ shared words therefore have probability 2⁻ⁿ under H and 4⁻ⁿ under G.
- An isometry preserves the input overlap cᵐ. Different words give no cross terms, so Cauchy–Schwarz bounds the output overlap by cʳ × 2ⁿ × √(2⁻ⁿ × 4⁻ⁿ) = cⁿ⁺ʳ. Since 0 < c < 1, m ≥ n + r.
- Noisy or measuring readers are covered too. Including the environment makes any of them an isometry, and a copy returned in a pure state cannot be correlated with anything else.

**Theorem 2 holds.** Multiply by powers of D so that both sides become polynomials in the entries of H. The squared norms then agree for every matrix, including rank-deficient ones, where both are zero. Put A = (H+G)/2 and B = i(H−G)/2, and pair the value at A + z̄B with the value at A + zB. The difference between the two sides is a polynomial in z that vanishes for real z, so it vanishes everywhere, and z = i gives the pair H, G.

**Three checks beyond the paper.** These are mine and are not claims of the exhibits.
- **The count binds word by word.** Suppose a reader is exact on only one possible word and returns r copies with it. Let `z_H` be the rest of that branch, whose norm is the size of `a_H`. The same polynomial argument gives `⟨u_H,u_G⟩^(n+r−m) ⟨z_H,z_G⟩ = conj(a_H) a_G`. If m < n + r, any two partly overlapping states that allow the word violate Cauchy–Schwarz. Returning more copies on lucky words is therefore no escape.
- **"Complex" is needed in Theorem 2.** Take three sites, the word 01 and one spare copy, and let x, y, v be the entries of `u_H` at 01, 02, 12. For real states x² + y² + v² = 1/2. The linear map sending u⊗u to √2 (x(y + iv) f₁ + x² f₂), with f₁ and f₂ orthonormal, has squared norm x², the correct probability. Its inner products between different states contain an extra imaginary term, so the identity fails.
- **Exactness is needed for the count.** With three sites the copies range over every unit vector of a three-dimensional space. The standard symmetric cloner turns 109 copies into an approximate 110 with joint fidelity (110 × 111)/(111 × 112) = 110/112, and the paper's reader preserves it. In the other direction, the two-state inequality excludes 109 copies only when the output vectors are within about 6 × 10⁻¹⁸ of exact.

**The film's numbers and scales are right.** Every value in the twenty frames agrees with the paper. In the stills the 109-copy bar is about 1.42 times the limit, against √2 ≈ 1.414, and the H bar is twice the G bar. The last card shows ten gold columns and one blue column of ten dots.

## 5. Confidence

| Claim | Probability | Reason |
|---|---|---|
| The assumed law is internally consistent (1) | 0.99 | Normalisation and gate checked directly. |
| n + r copies suffice and the undo works (2, 3) | 0.99 | Short induction with every step checked. |
| Fewer than n + r fail, including 109 copies and the erasure result (4–6) | 0.99 | Short inequality with each number recomputed. |
| Theorem 2 and its consequence (7, 8) | 0.98 | The argument is complete, and I tested the hypothesis that looked most removable. |
| Worked path and film arithmetic (9) | 0.99 | Recomputed directly. |
| Approximate readers can need fewer copies (10) | 0.97 | Explicit construction, done by hand. |
| The exhibits establish a physical price (11) | 0.03 | No bridge is supplied. This is not a probability that nature follows the law, on which I have no evidence. |
| The account of earlier work is fair (12) | 0.80 | It matches my general knowledge, but I opened no source. |
| Many first-time viewers will misread the arrows (problem 2) | 0.70 | Inferred from stills, with no viewer test. |

My overall assessment is that both theorems are correct under their stated hypotheses, the film reports them accurately, and the title and the five P1 points should be corrected before release. I give that 0.90.

## 6. What would change my mind

**Toward a stronger verdict**
- A cited derivation, or data, showing a real system that follows the contact law.
- A lower bound with an explicit error tolerance.
- A test in which first-time viewers can say what 0→1 names and why 109 copies fail. That would remove problem 2 and much of problem 4.
- Player captures showing captions clear of the graphics or off by default, which would remove part of problem 5.

**Toward a weaker verdict**
- A fixed isometry meeting eq:apparatus for the displayed H and G with m < n + r. One example would sink Theorem 1.
- A complex-linear map with the right norms for one word on every state but inner products that differ from eq:gram. That would sink Theorem 2.
- A moment between the stills where the film's numbers disagree with the paper.
- Viewers consistently taking the lenses for sites, which would raise problem 2 to P0.

## 7. Not checked
- **Motion.** I saw twenty stills and no playback. I cannot judge ray movement, ring rotation, camera speed, flicker, or whether the change at 1:05 is a cut or a fade. The transcript says rays advance at 0:20, but that still shows none; they may enter later in the card. The video file would settle this.
- **Framing.** The beam in frames 6–12 is cut at the left edge of each picture. I treated that as framing or a contact-sheet boundary, not a flaw.
- **Player and page.** No HTML, CSS, JavaScript or rendering code was supplied. Keyboard access, touch scrolling, reduced-motion behaviour, fallbacks and the default caption state are unknown. The page source with phone and desktop captures would resolve them.
- **Contrast and type size.** I judged both by eye from the contact sheet. Source colours and a full-size frame would allow measurement.
- **Compiled paper.** I did not see a PDF, and the style file `recognitionphysics-paper` was not supplied. The source forces eight page breaks, which may leave short pages.
- **Citations and novelty.** I opened no reference, tested no link and made no literature search. The quoted theorem and equation numbers need checking against the sources.
- **Independent verification.** No formal proof or numerical test was supplied. A short numerical check of eq:move, eq:common and eq:gram on random complex matrices would add assurance.