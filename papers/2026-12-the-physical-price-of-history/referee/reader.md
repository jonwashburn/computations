# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: N/A (pure theory)

The central result holds: a reader that writes n contacts with exactly the right odds and returns r perfect copies needs exactly n + r copies. I rederived both directions. The accepted scope is narrow: one kind of quantum state, the contact rule used here, at least three sites and no error tolerance. The title's "physical price of history" is broader than that, and the page limits it only in its last paragraph. My strongest concern is the Undo state, which takes back a word already shown as a result and sits beside a sentence that can be read as a false version of the theorem. No device is proposed, so the practical use is teaching, where I see no safety issue.

## 2. Claims

Full arguments for the PROVED entries are in section 4.

| # | Claim | Location | Class and support | Assessment | Hypotheses needed |
|---|---|---|---|---|---|
| 1 | Writing n contacts and returning r copies takes at least n + r copies | "Why one less fails" | PROVED: two-source overlap argument | Sound | Same reader for A and B, exact odds, exact returns |
| 2 | n + r copies are enough | Last sentence of that section | PROVED in section 4; the page only asserts it | Sound but unexplained on the page | A copy is the ordered-pair state; names fix the mixing |
| 3 | Four copies allow three contacts and one return; other slider settings follow n + r | First screen; `limit()`, `price()` | PROVED: cases of 1 and 2 | All five settings are correct in the source | As for 1 and 2 |
| 4 | The word 01, 12, 21 has running chance 1/4, 1/32, 1/256 | "Why 12 can follow 01"; loop in reader.js | PROVED: direct calculation | Correct for B; zero for A | Source B and the rule in `turn()` |
| 5 | 12 cannot come first but can follow 01 | Same section; film cues at 0:14 and 0:19 | PROVED: direct calculation | Correct for B; never possible for A | Source B |
| 6 | Each shared contact contributes a factor 1/√2 | First equation in "Why one less fails" | PROVED: direct calculation | Correct | Words built only from 01 and 10 |
| 7 | 100 contacts and 10 returns need 110; at 109 the overlap is √2 too large | `#hundred`; last film cue | PROVED: case of 1 and 2 | Correct for a perfect reader | No error tolerance |
| 8 | Undoing before observation restores all four copies | `.aside`; film cues 0:35 to 0:54 | PROVED for the reader in section 4; the animation only illustrates it | Correct, but the condition is easy to miss | No part of the word has been read |
| 9 | At the minimum, every source that gives a word leaves the same unseen state | "What stays hidden?" | PROVED | Sound | All complex sources, m = n |
| 10 | With extra copies, the unseen inner products equal those of the extra copies | Same section | PROVED | Sound | All complex sources, m > n |
| 11 | A known probability table removes the price | Same section, last paragraph | ARGUED: a sampler can use the table directly | Correct | The table is given, not learned from copies |
| 12 | This count is "the physical price of history" | Title | IDENTIFIED: no bridge supplied | Broader than the result | A link from copy counts to real records, energy or memory |

## 3. Problems

Each finding is marked as an error, an unsupported inference or a preference. Limits of this review are in section 7.

**Ten-second reading.** A stranger sees four copies, three of them used to write 01, 12 and 21, and one left over. They can guess that each name costs a copy. They cannot tell what is being copied, what 01 means, or why more copies cannot be made.

**P0: none.**

**P1**

**1. The sentence beside Undo can be read as a false claim (error of wording).**
- Location: second paragraph of `.response`; `paint()` in reader.js; `chromium_tap_undo` and `chromium_sequence_6_0`.
- Evidence: After Undo the page says "The register is blank. All four copies are intact." It continues "Three contacts with that return require 4 copies." The number follows the slider, which is at 1, but "that return" points to the four copies just mentioned.
- Consequence: It appears to say that three contacts and four copies back need only four copies. The correct number is seven.
- Remedy: Print the request: "Three contacts and 1 copy back need 4 copies."

**2. Undo takes back a word that looks already read (unsupported inference from the picture).**
- Location: Undo, the register row and `.aside`; motion frames 3 to 6.
- Evidence: The screen shows one definite word and its chance, 1/256, as an observed result would look. Undo removes it and the chance climbs back to 1. The condition "before observation" is in the muted paragraph, below the edge of the 1440 px captures, and in the film cue at 0:35.
- Consequence: Once the word has been read, the theorem rules this out. A viewer may conclude that history can always be refunded.
- Remedy: Answer the opening question in full beside the control: "Keep the word and you get one copy back. Erase it unread and you get all four." A Read action that disables Undo would make the price visible.

**3. The first screen leaves out facts the claim depends on (error of omission).**
- Location: title, `.lead` and `#odds`; repeated in the film captions.
- Evidence:
  - "Quantum" appears nowhere in index.html or history.vtt.
  - "Reader" first sounds like a person. "Contact" is explained three sections later, and "site" never is.
  - The state is called unknown, yet the screen gives an exact chance. That 1/256 belongs to example source B. For source A the same word has chance zero.
- Consequence: The first objection, "why not copy it first?", has no answer. A stranger cannot say what the result is about.
- Remedy: "Give a device four copies of one unknown quantum state. Such a state cannot be duplicated. Ask it to record three contacts between numbered sites, with exactly the right odds." Label the number "Chance in this example".

**4. A careful reader cannot check the numbers from the page (unsupported on the page).**
- Location: second paragraph of `#calculation`; fourth and last paragraphs of `#proof`.
- Evidence:
  - The rule behind "mixes rows 0 and 1" exists only in `turn()` in reader.js.
  - The inner product 1/√2 follows two printed lists of rows. Multiplying those rows gives 1 + 1/√2 ≈ 1.71, or 0.76 after normalising. The correct figure uses the ordered-pair amplitudes, which are not listed.
  - "Using one for each contact achieves the minimum" comes with no reason.
- Consequence: The chance 1/8 and the value of c cannot be reproduced. Half of the equality rests on a paper I was not given.
- Remedy: Add the mixing rule, the two amplitude lists, and this sentence: "The names already written fix the mixing, so the reader can apply it to each fresh copy before writing the next name."

**5. On a phone the film's text is tiny, and captions cover the picture (error, visible).**
- Location: `#film` and `placeCues()`; the three `last_cue` captures and `chromium_cue_off`.
- Evidence: The picture is about 351 px wide, and its explanatory line is roughly 7 px type by my measurement. The dotted zero in "100" can pass for an 8. With captions on, the same two sentences appear again across the lenses in all three browsers.
- Consequence: The film is silent, so this text is its narration. Phone viewers must choose between text too small to read and captions over the subject. "Mobile film" does not say what it changes.
- Remedy: Serve the mobile cut at narrow widths if its type is larger. Place captions in the empty band under the picture and drop the repeated heading.

**6. Screen-reader users miss the headline number (error, accessibility).**
- Location: `#hundred .sum`; last caption cue; `.response` with `role="status"`; `motion()`.
- Evidence: The link's `aria-label`, "See the calculation on page four", replaces "100 + 10 = 110". The number 110 appears nowhere else in the page text or the captions. Autoplay also rewrites the status region ten times in the first 11.2 seconds.
- Consequence: The main example loses its answer, and up to ten unrequested announcements may interrupt the opening. Sighted readers get no sign that the large sum opens a PDF.
- Remedy: Make the sum a plain heading with a visible link below it. Keep the status region silent until the visitor uses a control.

**7. A colour seam frames the page (error, visible).**
- Location: `body` rule in story.css; the light captures, and the Firefox and WebKit dark ones.
- Evidence: A cream column sits between white side strips, and the headline, rules and logo start exactly on the colour edge. In dark mode the strips are a different dark. `container-type` on `body` stops its background from filling the window, and `html` has no background.
- Consequence: Text touches a visible edge on both sides from the first view, which looks like a cropping fault.
- Remedy: Add `html{background:var(--paper)}`, or pad the column if a panel is wanted.

**P2**

**8. The title's gold trace is not visible (error).** `h1 span:after` draws a gold line under "History", at full length when three contacts are written. I cannot see it in any frame. `z-index:-1` probably puts it behind the body background. `isolation:isolate` on the span should reveal it.

**9. The light arrives after the name (error, minor).** In writing frames 1, 2, 3, 7, 8 and 9 the newest lens is already gold and labelled while the beam is short of it. The lens switches at once and the beam takes 0.48 s. Switch the lens when the beam lands. Each step also changes lens, count, chance and sentence together for about a second, which is short for reading.

**10. Button states mislead (error, minor).**
- With reduced motion, the filled button says only "Toggle" and repeats Undo and Write.
- Write does nothing when the register is full. With four copies reserved, all three buttons do nothing, yet none is disabled.
- In both tap captures the hover fill stays on, so Undo or Write looks selected.
- Hide Toggle, disable inert buttons, and limit hover styles to devices that hover.

**11. The viewer cannot test the calculation (preference).** Word and source are fixed. Let the viewer choose the next contact from six live chances, so they open up 12 themselves.

**12. The reason has no picture (preference).** Nothing shows overlap shrinking. At 0:57 the film sets "100 + 10 = 110" over four blue lenses. Two bars comparing c^m with c^(n+r) beside the slider would connect the control to the proof.

**13. Key labels are small on phones (error, minor).** At 320 px the register is 10 px and "Intact" is about 8.5 px (`.register`, `.lens b`, `webkit_320_dark`). These are the parts that change, so enlarge both.

**14. The amplitude is badly set (error, minor).** i/(2√2) breaks after the slash in `firefox_nojs`. In the 375 px light view the slanted i almost merges with the slash. Keep it on one line with a thin space. Bold body lines also look artificially thickened, since `Book` is declared without a bold weight.

**15. The tab title leads with digits (preference).** At rest it is "01 · 12 · 21 | The Physical Price of History", and autoplay changes it ten times. Leave it fixed.

**16. Loose ends (minor errors and preferences).**
- Without scripts, a dead slider remains beside "Ask for 1 back".
- reader.js stores source B in `H`, while the page says the paper's H is A.
- "4K master", the unreadable nine-page strip and the second paragraph of "What stays hidden?" serve specialists or checkers more than newcomers.

## 4. What is solid

**Setup.** A source is a list of at least three rows in C². I take a copy to be the state whose amplitude on the ordered pair (p, q) is det(row p, row q)/√2. By the Cauchy–Binet formula its squared length is det(H†H), which is 1 for both A and B. In `turn()`, a contact replaces rows x and y with (x + iy)/√2 and (y + ix)/√2. That map is unitary with determinant 1, so lengths are kept and the determinant of the contacted pair does not change.

**The table (claims 4 and 5).** For B, det(row 0, row 1) = 1/√2, so 01 has amplitude 1/2 and chance 1/4. Afterwards row 1 is (i/2, 1/√2) and row 2 is still (0, 1). Their determinant is i/2, so 12 has amplitude i/(2√2) and chance 1/8. Contact 12 keeps that determinant and 21 reverses its sign, giving 1/8 again. The products are 1/4, 1/32 and 1/256. Under A, row 2 is zero and stays zero, so 12 never occurs.

**Lower bound (claims 1, 6 and 7).**
- A has amplitudes 1/√2 on 01 and −1/√2 on 10. B has 1/2 on 01 and 02, and −1/2 on 10 and 20. Their overlap is 2 · (1/√2)(1/2) = 1/√2 = c.
- Under A every word uses only 01 and 10, each with chance 1/2. Along such words B gives each a chance of 1/4, because the determinant of rows 0 and 1 is preserved.
- An exact reader turns m copies into a sum over words, each with its amplitude and an unseen state, times r returned copies. The overlap starts at c^m and can end no larger than c^r · (2√(½ · ¼))^n = c^(n+r).
- A linear, length-preserving map keeps overlaps. So c^m ≤ c^(n+r), which gives m ≥ n + r.
- Measurement and noise do not escape this, because whatever they discard can be counted in the unseen state.

**Enough copies (claims 2, 3 and 8).** Determinants are linear in each row, so mixing a source's rows by U is the same as applying U ⊗ U to its copy. The names already written fix U. The reader takes a fresh copy for each contact, applies the accumulated mixing, and uses that copy's pair of labels as the next name. This turns n copies into the exact superposition of words with nothing left over, and the other r are never touched. Every step is reversible. Running it backwards, last contact first, returns all the copies, provided nothing has been read.

**Unseen output (claims 9 and 10).** Let P_w(H) be the unnormalised unseen vector for word w, Φ(H) one copy, and e = m − n. After scaling, exactness says ‖P_w(H)‖² = |a_w(H)|² · ‖Φ(H)‖^(2e) for every source. Both sides are polynomials in the entries of H and their conjugates. Over all complex sources the identity therefore extends to pairs:

⟨P_w(H), P_w(K)⟩ = conj(a_w(H)) · a_w(K) · ⟨Φ(H), Φ(K)⟩^e

Dividing out the amplitudes gives 1 when e = 0, hence one fixed state. Otherwise it gives the inner product of e copies. Real sources alone would not suffice: (x² − y², 2xy) has the same length as x² + y² everywhere but is not a fixed vector times it.

**Counterexamples tried.**
- Refunding extra copies only on lucky words fails by the identity above.
- With two sites every source gives the same pair state, so the price vanishes. The page's "at least three sites" is needed.
- If the source were known to be one of several perpendicular states, one copy would identify it and the count would collapse. "Unknown" must allow overlapping sources such as A and B.
- Small errors are not covered. The overlaps at 109 and 110 are about 3.9 × 10⁻¹⁷ and 2.8 × 10⁻¹⁷, so this comparison separates only perfect readers.

**Viewer sequences.**
- Replay, 1440 px dark, nine frames: contacts run 1, 2, 3, 2, 1, 0, 1, 2, 3, and the chances match the table. Names leave in reverse order. The button reads Pause until the last frame, then Replay. The source timers total 11.2 seconds. The stills do not show smoothness or whether Pause works.
- Phone with reduced motion, two frames: the Undo capture shows a blank register, four intact copies and chance 1. The Write capture shows three names, one intact copy and 1/256.
- Slider, from source only: requests 0 to 4 give 3, 3, 2, 1, 0 contacts and a stated need of 3, 4, 5, 6, 7 copies. All agree with n + r.

**What works for a reader.**
- One lens per copy makes the accounting immediate. Count, chance and sentence agree in every supplied frame.
- The page says plainly that the glass is an illustration and that the gold lenses show one sequence among many.
- By my calculation from the CSS colours, muted text has contrast of about 7.8:1 in light mode and 9.9:1 in dark.
- A focus ring is visible on Pause. Reduced motion replaces the animation with end states. The source allows vertical swipes to start on the slider and buttons.
- No-script views keep the numbers and explain the tighter slider settings.
- Layout holds at 320, 375, 768 and 1440 px without visible overflow. Lines cut at the bottom of the 1440, 320 and scrollbar captures are screenshot edges, not faults.

**What a stranger would retell.** "You have four copies of something. Each thing you write down uses one up. Erase your notes in reverse and you get them all back." The count is right. The missing part is that the notes must be unread.

**What the parts contribute.** Removing the computation would cost the viewer nothing visible, because the HTML already prints every chance it computes. Removing the visuals would leave the proof intact but lose the accounting people will remember. The first screen shows the count without describing itself. "A silent journey through a glass sculpture" describes the artwork and could go. I found no sentence addressed to a grader.

## 5. Confidence

| Claims | Probability | Reason |
|---|---|---|
| 1 | 0.98 | The overlap bound and the unseen-output identity agree independently |
| 2 | 0.98 | Explicit construction, checked by hand |
| 3 | 0.97 | Follows from 1 and 2; slider values checked in source only |
| 4, 5, 6 | 0.99 each | Hand calculation matches the HTML and the script |
| 7 | 0.98 | A direct case of 1 and 2, for perfect readers only |
| 8 | 0.97 | The construction is reversible while unread |
| 9, 10 | 0.95 each | Rest on my own argument; the paper's proof was not supplied |
| 11 | 0.97 | A given table can be sampled without any copies |
| 12 | 0.10 in the broad sense | No bridge to energy, memory or real records, and the page disclaims the first two |

**Overall assessment:** the copy count is right for a perfect reader of this state, and no P0 problem appears in the supplied material. The page needs its P1 corrections before a stranger will reliably take away the right claim. Probability: 0.90.

## 6. What would change my mind

**Towards a stronger verdict**
- New readers of a revised first screen can say what is being copied and that reading the word ends the refund.
- A version of the bound tolerates small errors. Closer sources look promising: rows (cos θ, 0), (0, 1), (0, tan θ) overlap A by cos θ and lose the same factor per contact. This would justify more of the word "physical".
- The paper's proofs match those in section 4.

**Towards a weaker verdict**
- A fixed, exact reader handles both A and B with fewer than n + r copies.
- The paper defines a copy or the mixing rule differently from what I took from the page and script.
- A recording shows the slider, Undo or Pause failing, or the film contradicting its captions.

I would withdraw findings 7 and 8 if current browsers show no seam and a visible trace.

## 7. Not checked

- **Paper and companion.** Neither was supplied, so I cannot say whether their proofs or numbers match mine. Supplying the PDF and running the companion would settle this.
- **Links and files.** I did not confirm that any link, download or PDF page anchor resolves. Following them on the live server would.
- **The film.** I saw only its poster and the moment at 0:57. The rest, the mobile cut, the 4K file and the transcript need viewing.
- **Motion between stills.** Smoothness, easing and real reading pace need a screen recording at normal speed.
- **Interactions.** Only end states are pictured. No frame shows the slider away from 1, or the Resume state. A recorded run through all five settings and Pause would resolve this.
- **Real devices.** Touch scrolling, screen-reader speech, full keyboard travel and a real high-contrast theme need device tests. `chromium_contrast` looks like an emulated mode.
- **Causes of visual faults.** My explanations of the seam and the missing trace come from reading the CSS. Browser inspection would confirm them.
- **Comprehension.** The ten-second reading and the retelling are my judgement. A short test with new readers would check them.