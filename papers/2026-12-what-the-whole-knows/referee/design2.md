Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

# Independent review: What the Whole Knows

**The mathematical demonstration is sound within its stated scope. The visual presentation is distinctive and substantially developed, but the central transformation is easier to read about than to understand by watching it.**

The exhibit is worth developing further. I would address the P1 issues before public exhibition.

**Evidence:** I reviewed the film sheets in reading order, then the exhibit screenshots, followed by the supplied HTML, JavaScript, CSS, transcript and captions. Observations below refer to those materials; interaction findings are based on code inspection, not a running browser.

## 1. What happened, and when could I tell?

### Film

**The acting pair was BC.** I could first identify it at approximately **01:00**, when A indicated 1 and the decoding key was visible. At **01:02**, the large `A = 1 → BC` announcement made the answer unmistakable.

| Time | Direct observation | My interpretation |
|---|---|---|
| 00:00–00:05 | Three colored flowers, A, B and C, appear beneath a theatrical title. Three possible pairs are listed. | I understand the question immediately, but have not witnessed an event. |
| 00:05–00:14 | The flowers acquire numbered dials. A separate dial demonstrates a cyclic advance. | I understand that there are three possible levels. The encoding itself remains abstract. |
| 00:14–00:19 | All three choices lead to the same state. | The original problem is deliberately impossible. This is an important conceptual turn. |
| 00:19–00:28 | A's 1 and 2 exchange positions. Curtains close around a question mark. | This is the first memorable intervention. An unknown pair subsequently acts. |
| 00:28–00:41 | AB, BC and CA each display nine equally likely outcomes. | None of these views identifies the actor. |
| 00:41–01:00 | Three directed exchanges occur, accompanied by arithmetic instructions. | I can follow the order of operations, but cannot visually derive the answer. |
| 01:00–01:05 | A indicates 1; BC is announced. | The mystery is resolved. |
| 01:05–01:17 | The returned state and a second input with different phases are illustrated. | The demonstration claims recovery of the input, not merely identification of the actor. |
| 01:17–01:24 | The three flowers return, with BC identified. | Clear closure and a useful restatement of the result. |

The important distinction is that **the answer was not available from the preceding pair views**. That is scientifically appropriate. The viewer should not be given an artificial clue that contradicts the demonstration.

### Exhibit

The screenshots make the interaction substantially clearer than the film makes the mechanism.

I see an initial AB probability grid, two decoding stages, and a BC result. Additional screenshots show a CA result with different phases, an unreversed experiment yielding no answer, a numerical comparison, and a static alternative.

These appear to be different configurations or rounds, not necessarily a single continuous session.

## 2. Visual presentation

### What works

- **Art direction:** The paper theatre, curtains, flowers, foliage and navy background form a recognizable visual identity. It looks designed for this particular experiment.
- **Hierarchy:** The exhibit's large typography, restrained editorial layout and prominent experiment distinguish it from a conventional academic landing page.
- **Contrast:** Both the cream and dark presentations are convincing. Important lettering generally contrasts well with its background.
- **Continuity:** The website and film belong to the same visual world without requiring identical illustrations.
- **Restraint:** The interface avoids unnecessary dashboards, competing navigation and decorative panels.

The desktop exhibit is especially successful as a composition. The asymmetry between the editorial title and illustrated stage feels intentional.

### Opening and engagement — P2

**Observation:** The film opens with a question and attractive flowers, rather than an observable action. The first five seconds largely consist of the title and changing flower poses.

**Inference:** The opening invites curiosity, but initially resembles a title sequence more than an experiment. The labels AB, BC and CA beneath individual flowers can also momentarily suggest incorrect associations.

The curtain sequence and the reversal of A are stronger dramatic material than the opening.

I would establish the central contradiction earlier:

> Two shares cannot tell you what happened. Can all three?

Then introduce the failed ordinary experiment and the reversal. Preserve the genuine impossibility of guessing the actor from the three restricted views.

## 3. P0 and P1 findings

### P0 — No demonstrated critical failure

I found no supplied evidence of a fundamentally incorrect result, fabricated numerical recovery, completely inaccessible primary workflow, or irreparable visual failure.

This is not a runtime certification.

### P1 — The physical mechanism is insufficiently visible

**Observation:** In the film, colored bands travel between the flowers during the exchanges. The flowers respond visually, but the changing mathematical relationship among their levels is not comparably visible.

In the exhibit, the numbered probability flowers become three upright folded shapes. The active participants are highlighted and the equation is printed below.

**Inference:** The viewer can identify which systems participate, but may reasonably conclude that the answer simply appears after three decorative transfers.

The film also does not clearly distinguish moving a level's contents from relabeling the dial. The distinction matters because the reversal is the intervention that makes identification possible.

**Recommendation:** Give the exchanges a persistent visual account of what is changing. For the reversed experiment, an explanatory representation could show:

1. A now contains the input level plus an unknown offset.
2. C now contains the original input level.
3. Subtracting C leaves only the unknown offset on A.

This can be represented symbolically without pretending that an intermediate quantum measurement occurred.

### P1 — The exhibit omits the third exchange as a visible stage

**Code observation:** `draw()` calls `exchange()` only while `step < 3`. The third advance immediately calls `recover(path[3])` and renders `result()`.

The model performs all three operations, but the interface explicitly stages only two.

The phone screenshots confirm the presentation: **“Finish with CA”** leads directly to the answer.

**Impact:** The decisive subtraction—the operation that isolates the actor—is the one visitors cannot inspect as a separate stage.

**Recommendation:** Show the CA exchange, including `A ← A − C`, before presenting a distinct **Read A** action. Preserve the mathematical distinction between completing the transformation and reading the outcome.

### P1 — The result graphic conflates probabilities with readings

**Observation:** The dark phone screenshot announcing CA shows a flower containing `1` above `2 CA`. Elsewhere the text correctly states that A reads 2.

The `1` inside the flower is a probability, not the measured level. The unreversed result similarly displays three `1/3` flowers under the heading **“THE READING ON A.”**

**Inference:** A visitor could interpret the successful CA example as A reading 1, or the unsuccessful example as a probability distribution over the identities of the actors.

**Recommendation:** Separate the two representations:

- **Reading:** `A = 2 → CA`
- **Probability of each A level:** `P(0)=0, P(1)=0, P(2)=1`

For the unreversed experiment, explicitly state that the reading is unrelated to who acted.

The existing mathematical data are sufficient. The problem is the visual semantics.

### P1 — Phone layout and programmatic focus can separate the action from the feedback

**Observation:** On the supplied 375-pixel-wide presentation, the primary action is near the bottom of an approximately 880-pixel-tall screenshot. The heading and stage consume most of the vertical space.

**Code observation:** `goTop()` scrolls the theatre to its beginning and subsequently focuses the advance button using `preventScroll:true`.

**Inference:** On shorter phones, zoomed layouts and some keyboard configurations, submitting a new input or returning from the film can put keyboard focus on a control below the visible viewport.

This is a credible accessibility and orientation problem, although I could not reproduce it in a browser.

**Recommendation:** Focus the updated experiment heading or summary when returning to the theatre, or ensure that the newly focused action is visible. Test at 320×568 and 375×667 as well as taller screens.

## 4. Visual honesty and scientific claims

### Independent mathematical check

The supplied model permits a direct algebraic check.

Write the original occupied coordinates, modulo three, as

\[
(a,b,c)=(t,t+j,t-j),
\]

where \(j\) is the input level and \(t\) indexes the three equally weighted encoding branches.

The three actor offsets in `model.js` are:

| Actor | Offset |
|---|---|
| AB | \((1,-1,0)\) |
| BC | \((0,1,-1)\) |
| CA | \((-1,0,1)\) |

Without reversal, each preserves the encoding constraint and advances \(j\) by one. The resulting encoded states coincide.

After reversing A, let the actor offset be \((\alpha,\beta,\gamma)\). The three decoding operations give:

\[
\begin{aligned}
A &\leftarrow j+\alpha+\beta,\\
C &\leftarrow j,\\
A &\leftarrow \alpha+\beta.
\end{aligned}
\]

Consequently, A ends at 0, 1 or 2 for AB, BC or CA respectively. B remains in an equal superposition and C retains the input amplitudes, including their relative phases.

The equal, in-phase example also supports the stronger pair-indistinguishability claim. Changing actors translates the constraint on the occupied coordinates; for any observed pair, the arrays indexed by the missing coordinate are permuted. Their reduced states therefore agree, not merely their displayed computational-basis probabilities.

**Conclusion:** The core claims are justified for the supplied construction.

This is not evidence that arbitrary inputs conceal the actor from every pair. The website appropriately provides a counterexample using the level-0 input.

### Scientific presentation — P2

Several features deserve credit:

- `recover()` derives the successful label from the final state and checks the factorization. It does not simply print the randomly chosen actor.
- The pair tables use the pre-decoding state.
- The mixing operation combines amplitudes before squaring.
- The explanation distinguishes predictions for separate preparations from successive destructive observations.
- The text explicitly limits what the example establishes about consciousness.

However, the separate-preparations warning is inside a collapsed section. The film's progression through several pair views and then decoding can otherwise suggest that the same specimen was measured repeatedly.

Move a short qualification into the principal experience:

> These are predicted probabilities, not measurements already made.

Also make the ordinary-input versus reversed-input distinction more prominent. The experiment is revealing differences outside the original encoded family, not distinguishing three identical output states.

## 5. Legibility and motion

| Severity | Finding |
|---|---|
| P2 | Film captions and small numerical labels compete with an elaborate stage at reduced sizes. The probability numerals and arithmetic deserve greater visual priority. |
| P2 | Three consecutive nine-flower views occupy roughly thirteen seconds. Their similarity correctly communicates equality but produces little dramatic development. |
| P2 | Coral, teal and gold represent the shares in some scenes and numerical levels or probability columns in others. Persistent labels would reduce semantic confusion. |
| P2 | Flower size is not a reliable quantitative scale. The radius calculation saturates at approximately 15.2% probability. Different higher probabilities can therefore look identical in size. The printed number must remain authoritative. |
| P2 | The phase-arrow comparison is attractive but depends on explanatory text outside the main result. Add level labels and an accessible input/output comparison at the point of recovery. |

The stepped folding and blooming animations described in CSS suit the paper aesthetic. The curtain sequence is particularly effective as a narrative device.

The film sheets establish changes in pose and composition, but cannot establish actual smoothness, timing quality or synchronization.

## 6. Interaction, accessibility and fallback

### Phone interaction — P2 refinements

The primary controls appear comfortably sized. The narrow dark screenshot shows that the design can accommodate wrapped button labels without obvious collision.

There are nevertheless several interaction issues:

- The mobile checkbox loses the word **“first”** below 389 pixels, weakening the explanation of when reversal occurs.
- Choosing another view during decoding returns to the beginning without explicitly announcing that transition.
- Changing the reversal setting selects a new random actor. This complicates a controlled comparison between reversed and unreversed experiments.
- A new round can look almost identical to its predecessor because the equal-input probabilities are intentionally unchanged.

A modest round indicator and clearer distinction between **viewing**, **preparing**, **decoding** and **reading** would improve orientation.

### Automatic motion — P2

The code starts the demonstration automatically on an ordinary visible, unanchored visit unless reduced motion is requested.

The default sequence reaches the first exchange after approximately 13.2 seconds and the result after approximately 20 seconds.

That is potentially too fast for visitors reading the opening explanation on a small phone. The supplied screenshots showing **Play** do not establish that initial autoplay is absent.

I would default to manual initiation or make the automatic demonstration more explicitly recognizable.

The implementation deserves credit for pausing on relevant focus changes, hidden pages, opening details and film playback, and for respecting reduced-motion preferences.

### Keyboard and assistive technology

**Positive code observations:**

- Native controls and disclosure elements.
- Visible focus styling, also evidenced in the phone screenshots.
- An accessible observer group with pressed states.
- A status region for changing explanatory text.
- Labeled amplitude inputs and an error announcement region.
- A skip link, semantic numerical tables and a transcript.
- No apparent dependence on dragging, hovering or pointer-only interaction.

**P2:** The illustrated stage is entirely hidden from assistive technology. This is reasonable only insofar as equivalent information is available elsewhere. The numerical comparison tables help, but the immediate summaries do not always expose all the information shown graphically.

**P3:** Separate a failed recovery check from the legitimate no-reversal outcome. Currently, a null recovery can enter the same presentation branch as the intentional impossibility result, potentially disguising a future numerical or implementation failure.

### Fallback behavior

The static alternative is unusually substantive. It explains the preparation, supplies the nine probabilities, gives an example result and retains the written decoding instructions.

The code also provides a sensible model-loading fallback: if `Whole` is unavailable, the interactive initialization returns and the static material remains.

The print rules restore the static presentation and remove interactive controls. Missing film-frame metadata appears intended to disable scene transfer without disabling the main experiment.

These are good engineering decisions.

## 7. What I could not verify

The following were not independently testable from the supplied material:

- Actual video playback, frame rate, audio, musical quality or synchronization.
- Mobile video rendering and the interaction between embedded text, native captions and playback controls.
- `film/frames.js`, including scene-transfer accuracy and premature answer disclosure.
- The complete paper, its broader arguments, or the reproduction instructions.
- Availability and correctness of referenced media, fonts, documents and other linked assets.
- Browser compatibility, performance, touch behavior, keyboard execution and screen-reader announcements.
- Behavior at different zoom levels and operating-system accessibility settings.
- Visitor comprehension, engagement or learning outcomes.
- Executed numerical regression tests or a physical quantum implementation.

## 8. Release recommendation

**Retain the artwork, mathematical model, responsive foundation and progressive enhancement.** They represent substantial usable work.

Prioritize:

1. Make all three decoding operations visibly intelligible.
2. Separate the measured level from its probability.
3. Explain the intervention and the separate-preparation assumption earlier.
4. Correct and test the compact-phone focus workflow.
5. Refine the opening, pacing and repeated probability views.

The strongest idea is the contrast between information unavailable to any pair and information recoverable through coordinated operations. The mathematics delivers that contrast. The next design iteration should make visitors experience **why** the answer becomes available, rather than merely watching it appear.