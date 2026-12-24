# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: BUILD ON

The film shows a linear reader recording three contacts from four copies of an unknown state, then undoing the record so that all four copies return. Its closing rule says that 100 contacts with 10 copies back needs at least 110 starting copies. That holds for an exact reader that works on every pure state, keeps the record, and reads contacts whose chances depend on the state. The strongest concern is that no supplied text says the record must be kept. The film has just shown three contacts and four copies back from a start of four, which breaks the rule as worded. As an explainer it is worth building on, because the forward and undo sequences are easy to follow, but it should not go out with the present closing card.

## 2. Claims
References such as master3 r5c4 mean sheet master3.jpg, row 5, column 4. The 120 tiles cover 60 seconds, so each stands for about half a second, and my times come from that spacing. Caption times refer to history.vtt.

| # | Claim | Class | Support and location | Assessment | Needed conditions |
|---|---|---|---|---|---|
| 1 | 100 contacts with 10 copies back needs at least 110 starting copies | ARGUED | One sentence about overlapping inputs: caption 0:54, master5 r3c1 to r5c4. `"minimum": 110` in timeline.json is a label, not a derivation | False as worded. True under the conditions at right, by the proof in section 4 | Record kept, exact chances, one reader for every pure state, chances that depend on the state |
| 2 | 110 copies are enough | ARGUED | Implied by "minimum". The picture shows the case 3 + 1 = 4, master3 r1c1 | Sound: spend one fresh copy per contact and leave ten alone | Each contact can be read exactly from one copy |
| 3 | Undoing every path before anyone reads the result returns all four copies | PROVED | Captions 0:35 to 0:54, master3 r4c4 to master4 r5c1. Full argument in section 4 | Sound | Length-preserving reader, all paths included, nothing leaked |
| 4 | The last name is undone first | ARGUED | Caption 0:40, master4 r1c1 to r4c4 | A valid order. Independent contacts could be undone in any order, but here 12 depends on 01 | Later readings depend on earlier names |
| 5 | No separate trace survives | PROVED for traces that depend on the state | Caption 0:48, master4 r5c1. Full argument in section 4 | Too broad as worded: a fixed "reader ran" mark could survive | All copies return exactly, for every state |
| 6 | The path chances are 1/4, 1/32 and 1/256 | ASSUMED | Status line, master1 r3c1 and r5c3, master2 r3c3 | The products are right. The factors 1/4, 1/8 and 1/8 have no source | A named state and contact rule |
| 7 | Contact 12 had zero chance before 01 | ASSUMED | Caption 0:14 | Plausible for a rule that depends on history, but the rule is not given | Same as 6 |
| 8 | After 01 and 12, contact 21 has chance 1/8 | ASSUMED | Caption 0:25 | Agrees with 1/256 ÷ 1/32. "Here" rightly limits it to this path | Same as 6 |
| 9 | The same linear reader gives every sequence its exact chance | ASSUMED | Caption 0:30 | A condition of claim 1, worded like a finding | It is itself a condition |
| 10 | Blue lenses are unused or returned copies, gold lenses are copies in use | IDENTIFIED | Blue: caption 0:04. Gold: transcript opening only | Reads well, but gold is never explained on screen | An on-screen key |
| 11 | The price is physical | IDENTIFIED | Title. The transcript calls the glass "a visual model" | A result about state spaces. No apparatus is shown | Real states and readers obey the linear model |
| 12 | Register and captions follow the declared schedule | ARGUED | timeline.json and all six sheets | All 120 tiles fit, to about half a second | Playback matches the stills |

## 3. Problems
**P0. The closing rule leaves out the condition that makes it true.** (Error)
- **Location:** master5 r3c1 to r5c4; caption 0:54; transcript 0:54.
- **Evidence:** The card reads "100 contacts and 10 copies back", "100 + 10 = 110" and "Minimum starting copies". It does not say that the 100 contacts stay on record. Between 0:09 and 0:54 the film makes three contacts and gets four copies back from four. The rule as worded would ask for seven.
- **Consequence:** An attentive viewer meets a contradiction. Others learn that making contact costs copies, when the cost comes from keeping the record. "Three contacts, one copy back" at 0:30 hints at the intended meaning, but the viewer has to work it out.
- **Remedy:** Write "Keep a record of 100 contacts and get 10 copies back." The sum is now all gold, so color "100" gold and "10" blue to match the lenses. In every earlier state, names held plus copies intact already equals four. Run that sum in the status line (1 + 3, 2 + 2, 3 + 1, 0 + 4) so the closing sum extends something the viewer has watched.

**P1. The undo is pictured as a single path, which is the case that fails.** (Error in the picture)
- **Location:** master3 r3c3 to master4 r4c4; transcript opening paragraph.
- **Evidence:** The caption says to reverse all paths "before anyone reads the result". The screen has been showing the audience one definite result, "01 → 12 → 21", and a single ray withdraws. No other path is ever drawn. Only the transcript explains that the ray is one component and that undo needs them all.
- **Consequence:** A viewer can conclude that you may read an answer, rewind, and get everything back. On the film's own numbers, reversing after that result has been read restores the original with probability 1/256 (section 4).
- **Remedy:** Draw several faint rays beside the bright one and withdraw them together. Label the register as one possible record. Put the transcript's sentence about all components on screen.

**P1. The closing claim has no picture, and its reason cannot be followed.** (Unsupported inference)
- **Location:** master5 r3c1 to r5c4.
- **Evidence:** Twelve tiles show four resting blue lenses under a claim about 110 copies. "Two overlapping inputs would move too far apart" introduces "inputs" and "overlapping" for the first time, and nothing on screen overlaps or separates. This card gets 6 seconds, while no lens changes from about 25 to 37.5 seconds (master2 r3c3 to master3 r4c3).
- **Consequence:** The film's only general result must be taken on trust, and "100 + 10 = 110" looks like plain addition.
- **Remedy:** Lead with "No exact reader can do it with 109." Show two similar states and how far apart each case would push them. Take the time from the static middle.

**P1. "Leave the last copy untouched" appears while the last copy is out of frame.** (Error)
- **Location:** master0 r4c4 to master1 r5c4, about 7.5 to 20 seconds; caption 0:09; transcript 0:09.
- **Evidence:** The fourth lens is absent from all 25 of these tiles. They are complete 16:9 frames with centered captions, so this is the film's framing and not a cropped screenshot. The transcript says "The far right lens stays blue", but the rightmost lens in view is the third.
- **Consequence:** A viewer may take the third lens for the protected copy, then watch it turn gold at about 24 seconds. "4 copies intact" cannot be checked against the picture either.
- **Remedy:** Keep all four lenses in frame until the first contact is complete, and point to the fourth when the line appears.

**P1. The contact rule is never shown, so its numbers and terms rest on trust.** (Unsupported inference)
- **Location:** captions 0:09, 0:14, 0:25 and 0:30.
- **Evidence:** "Each pair of digits names a contact" is on screen for five seconds while the register reads BLANK. Sites 0, 1 and 2 are never pictured, and "12" can be read as twelve. "Contact", "state", "linear reader" and the "history" of the title go unexplained. No reason is given for 1/4, 1/8 or the zero.
- **Consequence:** A stranger cannot see why 12 had to wait for 01. That dependence is also why the last name is undone first, so the undo loses its explanation.
- **Remedy:** Show three labeled sites and write contacts as 0–1, 1–2 and 2–1. State the rule in one sentence, and say that the list of contacts is the history.

**P1. The register count and the transcript disagree with the lenses at every change.** (Error)
- **Location:** master1 r2c3 to r2c4 and r5c1 to r5c2; master2 r3c1 to r3c2; master3 r5c4; master4 r2c4 and r4c4; transcript 0:14 to 0:48.
- **Evidence:** Each lens finishes changing before the register does. Master3 r5c4 shows two blue lenses above "1 copy intact", and master1 r2c4 shows a gold lens above "4 copies intact". The transcript places all six lens changes one cue late. At 0:40 it says the third lens turns blue, but the tiles from 0:40 to 0:44 show the second one turning. "Now 12 can happen" arrives when the register already shows 12.
- **Consequence:** A paused frame can show a wrong count, and someone following the transcript is told to expect the wrong lens. The order of events is right, and the register's delay is about a second or less.
- **Remedy:** Change the register as the lens settles, and correct the six transcript entries.

**P2. Optional polish and items to check**

| Type | Location | Evidence | Consequence | Remedy |
|---|---|---|---|---|
| Error | Caption file, throughout | The status line is missing, so "110", "Minimum starting copies" and the path chances never appear | Anyone relying on the track misses the answer | Add the status text, at least to the last cue |
| Error | Caption 0:48 | "No separate trace survives" rules out even a fixed mark that reveals nothing | Too strong as worded | "Nothing about the state is left behind" |
| Error | Transcript 0:00 and 0:54 | Headline and sentence run together: "History How much", "back With 109". Gold lenses are also called amber | The accessible version reads as broken | Add breaks and use one color word |
| Preference | master0 r1c1 to master1 r2c4 | "BLANK" is the most prominent status word for 14 seconds, but the register is not named until 0:48 | It can look like an unfilled placeholder | "Register: empty" |
| Preference | Caption 0:30 | "One copy back" describes a copy that was never handed over | Blurs untouched and returned | "One copy untouched" |
| Preference | Caption 0:04 | 103 characters in 5 seconds, about 21 per second, while the camera moves | Some viewers will miss part of it | Shorten or cut "No description comes with them" |
| Limitation | `line:59%` in the caption file | If this track is shown over this master, each sentence appears twice, the second time across the lower part of the lenses | Clutter over the main object | Check the player with captions on |
| Limitation | All tiles, 384 px wide | The second caption line is about 8 to 9 px at this size, which is close to the width of an upright phone | Too small if the wide version is served to phones | Check mobile.mp4 |

## 4. What is solid
**The minimum, with its conditions.** Take two possible pure states ψ and φ with overlap s, where 0 < |s| < 1. Suppose one fixed, linear, length-preserving reader turns N copies into a kept record h of m contacts, k exact copies and some leftover w:

```
ψ^⊗N  becomes  Σ_h |h⟩ ⊗ ψ^⊗k ⊗ w_h(ψ),  where ‖w_h(ψ)‖² = P_ψ(h), the chance of record h
```

- **Overlap condition:** The reader preserves overlaps, so `s^N = s^k Σ_h ⟨w_h(ψ)|w_h(φ)⟩`. That sum is at most `B = Σ_h √(P_ψ(h) P_φ(h))`, which gives `|s|^(N−k) ≤ B`.
- **Bound:** If every contact multiplies B by |s| for this pair, whatever came before, then B = |s|^m and N ≥ m + k. Reading each copy in a fixed basis does this for two states with non-negative amplitudes.
- **The 109 case:** With m = 100, k = 10 and N = 109, the outputs could overlap by at most |s|^110. That is below the |s|^109 the reader must preserve, which is the sense in which the inputs "would move too far apart".
- **Second route:** A degree count gives the same bound without a special pair. Output components are degree-N polynomials in the amplitudes, and k of those degrees go to the returned copies. A chance that is a product of m squared amplitudes needs m more.
- **Reaching the bound:** Spending one fresh copy per contact and leaving k alone achieves it.

**Strongest counterexamples.** The rule fails if any condition is dropped:
- Erase the record, and the film itself gets three contacts and four copies back from four.
- Use contacts that ignore the state, like coin flips, and ten copies are enough for the 100 + 10 case.
- Limit the state to perfectly distinguishable options, and one copy identifies it.
- Allow small errors, and 109 copies come close. For a two-level state, the best approximate cloner makes 110 from 109 with overall fidelity 110/111, about 0.991. I am recalling that standard result; it is not in the exhibits.

**The undo.** Call the reading V. It preserves length, so V†V = I, and applying V† returns ψ^⊗4 with a blank register. This needs every path and no leak. If someone first reads 01 → 12 → 21, only that term is left. Reversing it matches the original four copies and blank register with probability 1/256, the path's own chance.

**The trace.** If all N copies return exactly beside a leftover w, then `s^N = s^N ⟨w(ψ)|w(φ)⟩`, so w is identical for any two overlapping states. Any two states share a third that overlaps both, so w is the same for all and reveals nothing about the state. This also answers "Can it stay?" at 0:44: a name that depends on the state cannot.

**Arithmetic and schedule.** 1/4 × 1/8 = 1/32, and 1/32 × 1/8 = 1/256. Frames 336, 456, 600, 960, 1056 and 1152 at 24 per second fall at 14, 19, 25, 40, 44 and 48 seconds, all of which are cue starts. The 12 cues run from 0 to 60 seconds without gaps.

**First ten seconds (master0).** A stranger sees a title, a question, four glowing glass globes and the words "Four copies of one unknown state." They can grasp that the globes are copies and that something will use them and give some back. They cannot yet say what the state, the reader or BLANK is.

**Viewing 1, forward, 9 to 35 seconds.** A gold ray enters from the left. Each lens it reaches narrows from a round blue face to a gold edge, and the register then gains a name. The status line falls from 4 copies to 1. The viewer learns that each name uses up one lens, but not what a contact is.

**Viewing 2, undo and close, 35 to 60 seconds.** The ray backs out, the lenses return in reverse order, and the count climbs from 1 to 4. The camera pulls back until the lenses sit where they began, as the transcript says. This is the clearest stretch of the film. The closing sum then appears over the same four lenses with nothing to connect it to them.

**What a stranger would retell.** Probably this: "A gold beam used up three of four blue glass balls, then backed out and they were all fine. Then it said 100 + 10 = 110." The undo survives the retelling, but the price does not.

**Design strengths.** Shape and color both mark a used copy, so the change does not depend on color vision alone. Register text follows the same colors, blue for BLANK and gold for names. Headline, explanation and status keep fixed places and distinct weights. White text stands out clearly from the dark hall in tiles at full strength.

**What each part contributes.**
- **Without the computation:** The picture would not change, since the ray looks about as bright at 1/256 as at 1/4. The viewer would lose the only sign that the reader is exact, and the closing result.
- **Without the picture:** The undo would lose its order and its sense of return. The 110 claim would lose nothing, because it has no picture.
- **Without the captions:** A viewer would still see a process run forward and back, but would not know that the lenses are copies or that a record was erased.
- **Copy aimed at a grader:** I found none on screen. The caption at 0:30 does state a theorem's condition in terms a newcomer cannot use. The transcript's opening paragraph partly defends the model, yet it holds facts the film needs on screen.

## 5. Confidence

| Claim | Probability | Reason |
|---|---|---|
| 110 is the minimum under the conditions in section 2 (claim 1) | 0.97 | Proved above. The remaining doubt is whether the unstated contact rule meets them |
| The closing rule is true as worded on screen | 0.05 | The film's own undo is a counterexample |
| 110 copies are enough (claim 2) | 0.95 | Direct construction, if one copy serves one contact |
| All four copies return if every path is reversed unread (claim 3) | 0.99 | Follows from V†V = I |
| Last name first is a valid undo order (claim 4) | 0.99 | Reversing a chain of steps runs last to first |
| No trace about the state survives (claim 5) | 0.98 | Proved above |
| The stated chances, including the zero, come from one state and rule (claims 6 to 8) | 0.8 | They agree with each other, but no source is supplied |
| The rule limits real exact readers, not only the model (claim 11) | 0.9 | It needs only standard linear quantum evolution, though real devices are not exact |
| The film plays on the declared schedule (claim 12) | 0.9 | The tiles fit, but I did not see playback |

My overall assessment is that both verdicts in section 1 are right. The mathematics is correct once the closing rule states its conditions, and the film merits revision rather than replacement. Probability: 0.9.

## 6. What would change my mind
**Toward a stronger verdict**
- A formal statement that names the contact rule and proves 109 copies fail for it.
- A derivation of 1/4, 1/8, 1/8 and the zero from a named state.
- A closing card that says the record is kept.
- A cut in which the fourth lens is visible when the viewer is told to leave it untouched.
- Tests in which newcomers can explain why all four copies came back but the 100 + 10 case needs 110.

**Toward a weaker verdict**
- An exact reader for the film's contact rule that keeps 100 contacts and returns 10 copies from 109 or fewer.
- Evidence that the contact chances do not depend on the state, or that the three chances cannot come from one state.
- Tests showing that most newcomers believe a result can be read and then rewound.
- Playback in which the register or captions drift from the declared schedule.

## 7. Not checked

| Not verified | What would resolve it |
|---|---|
| Motion between tiles, including smoothness, flashes and fades. Lens changes span several tiles, which suggests gradual motion, but stills cannot confirm it | Watching the film at full rate |
| Whether any file plays, and whether the film is silent as described | Playback on target browsers and devices |
| history.mp4, mobile.mp4 and history.webm, which appear only as hashes | Frames from each version |
| Touch scrolling, keyboard access, motion preferences, loading and fallbacks. No page, player or renderer code was supplied, so I could inspect only the caption, transcript and timing files | The page source, plus tests on a phone, by keyboard and with reduced motion on |
| How the caption track looks over the picture | A player screenshot with captions on |
| The file hashes and the 0.00051 second timing figure | Recomputing both from the files |
| Exact contrast and type size | Full-resolution frames |
| The state, the contact rule and any formal proof behind the film | Supplying those documents |
| What real viewers understand. My account of a stranger is a judgment, not a test | A short test with newcomers |