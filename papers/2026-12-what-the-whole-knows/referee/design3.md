Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

# Independent review — What the Whole Knows

## Executive assessment

This is a distinctive, mathematically credible educational exhibit with a strong visual identity. The interactive version is more successful than the film at explaining the experiment. The film establishes a mystery, preserves the surprise and delivers an intelligible answer, but its most important physical transformation remains more narrated than demonstrated.

**No P0 defect was established.** There are P1 presentation and interaction problems worth resolving before a public release. The underlying simulation and responsive design are worth retaining.

This assessment distinguishes **observations** from the supplied images and source code, **inferences** about likely audience experience, and behavior that would require execution to verify.

## 1. Film — first viewing

I read the sheets in the requested order, before considering the exhibit screenshots. Times below are supported by the supplied captions and transcript.

| Time | What I observed | What I understood |
|---|---|---|
| 00:00–00:05 | Three paper flowers, A, B and C, with three candidate pairs. | Two acted together. I could identify the question immediately, but not the answer. |
| 00:05–00:14 | The flowers become numbered mechanisms. A separate circular dial demonstrates a cyclic step. | Each share has three levels; arithmetic wraps around. |
| 00:14–00:19 | The three mechanisms return with the original constraint. | The ordinary experiment cannot identify the actor, even from the whole output. This is stated rather than demonstrated visually. |
| 00:19–00:24 | A's lower numbered positions exchange places. The equation changes. | This is the clearest causal intervention in the film. Something genuinely different has been prepared. |
| 00:24–00:28 | The curtain closes and a table presents the three possible moves. | One move occurs out of sight. The table describes alternatives, not the answer. |
| 00:28–00:41 | AB, BC and CA successively reveal nine equally weighted flowers. | Every available pair view appears equally uninformative. |
| 00:41–00:45 | The global expression and numerical key appear. | I now know how a number would identify the pair, but not which number will result. |
| 00:45–01:00 | Three directional exchanges connect the mechanisms. | I understand that the shares cooperate to decode the answer. The precise cancellation still depends heavily on the words and equations. |
| **01:00** | A highlights level 1. | **This is when I could identify BC using the previously displayed key.** |
| **01:02** | The large `A = 1 → BC` answer appears. | The answer becomes explicit without requiring inference. |
| 01:05–01:17 | B and C's final roles are explained; a second preparation compares phase arrows. | The procedure returns the original quantum input as well as identifying the pair. |
| 01:17–01:24 | The original garden returns with BC identified. | Clear narrative closure. |

I found no reliable visual disclosure of BC before the intended reading in the supplied film sheets. That is not a frame-by-frame guarantee about the underlying video.

## 2. Visual design and engagement

### What works

**Observed:**

- The dark blue stage, red curtains, cut-paper foliage and three saturated flowers form a recognizable, coherent world.
- A, B and C have persistent identities supported by letters as well as color.
- The curtain has a legitimate narrative function: it conceals the operation rather than merely decorating a transition.
- The reversal is embodied in movement. The viewer sees two positions exchange rather than simply encountering another equation.
- The final numerical reveal is decisive and visually much larger than the preceding mathematical details.
- The exhibit's editorial typography and warm background complement the theatrical illustration without attempting to turn the entire website into scenery.

**Assessment:** The presentation has personality and an unusually consistent relationship between subject and visual metaphor. I would preserve the art direction.

### P1 — The opening promises a mystery more than it stages one

**Observation:** The opening presents three attractive characters and asks which two acted. Their movement establishes the garden, but there is no clearly perceptible event whose consequences the viewer is investigating.

**Inference:** A viewer may initially expect to spot two flowers doing something together. The actual challenge is fundamentally different: demonstrating why local evidence is insufficient and how collective processing creates a readable answer.

The opening question is good. Give it a stronger physical premise: establish that an operation has taken place behind the curtain and that only its output is available. Do not indicate the guilty pair.

### P1 — The decisive exchanges lack sufficient physical explanation

**Observation:** During the three exchanges, directional bands travel between flowers and the equations change. The mechanisms react, but the viewer cannot easily follow a particular set of levels through the calculation.

The first reversal communicates an operation much more successfully than the subsequent exchanges.

**Inference:** Many viewers will understand that information traveled, but not why subtracting C leaves the pair number on A. The animation risks looking like a decorative accompaniment to an algebraic assertion.

**Recommendation:** Retain the exchanges, but make the changing information visible. The exhibit already offers a useful vocabulary:

- A receives `j + k`.
- C receives `j`.
- A is left with `k`.

Carry these tokens visibly through the film. After the reveal, replay one concrete term from the transcript, such as:

`211 → 011 → 012 → 112`

That example demonstrates the cancellation without prematurely disclosing BC. Make clear that it illustrates one term of the coherent state, not an intermediate physical measurement.

### P2 — Repetition and pacing

The three pair windows occupy thirteen seconds and are extremely similar. Their repetition establishes the experimental symmetry, so removing them entirely would be a mistake. However, the global key and the more difficult explanation of collective decoding receive comparatively little visual breathing room.

I would shorten the repeated window treatment modestly and spend the recovered time demonstrating the cancellation.

The concluding garden is an appropriate bookend, although the sampled frames suggest a relatively long hold after the conclusion has already become clear.

## 3. Legibility and visual honesty

### P1 — Critical film information is too dependent on small lettering

**Observation:** The numbered outcomes, constraint equations, exchange labels and lower caption strip are substantially smaller than the headline and final reveal. They also compete with the high-detail garden.

The contact sheets are reduced representations, so they do not establish the actual video's minimum readable type size.

**Inference:** If the mobile film preserves this composition, several essential details will be difficult to read at ordinary portrait-phone width. The concern is especially significant because the transcript describes an instrumental film: the words carry the explanation.

Provide a genuinely recomposed mobile presentation, not merely a lower-resolution export. Enlarge the operative equation, limit simultaneous labels and reserve room for native controls and optional captions.

### P2 — Color and size change meaning

The film uses red, teal and gold primarily to identify A, B and C. The exhibit probability grid instead uses them to identify column levels 0, 1 and 2. The result screen subsequently uses colors for the three possible numerical answers.

The grid's axes and numerical labels prevent outright ambiguity, and the comparison panel explains the convention. Nevertheless, the same colors have different semantic jobs in adjacent representations.

There is also a small honesty inconsistency in `flower()`: the comparison explanation says flower size is decorative, while the code calculates its radius from the square root of probability, subject to a cap.

Either make the flowers genuinely equal-sized or explain that size is a qualitative cue and that the printed probability is authoritative.

### P2 — The general measurement claim deserves visual evidence

Nine identical computational-basis probabilities do not, by themselves, establish that **every** measurement on a pair is uninformative.

The supplied explanation and model support the stronger claim for the special preparation. The film, however, moves from the nine outcomes to that stronger conclusion without illustrating the distinction.

A short interference comparison would materially improve this section. The interactive exhibit already contains the necessary operation.

## 4. Scientific and numerical review

**The central mathematical claim checks out for the supplied model.**

Inspection of `verification/model.js` establishes that the initial encoding can be written, with arithmetic modulo three, as

\[
\frac{1}{\sqrt3}\sum_{j,t}v_j
|t,\ t+j,\ t-j\rangle.
\]

The three ordinary actions implement the same logical advance. Reversing A changes the relevant constraint before the unknown action.

For the post-action levels \(a,b,c\), the three decoding gates produce

\[
C'=c-b-1=j,
\]

and

\[
A'=a+b-C'=a-b-c+1=k,
\]

where \(k=0,1,2\) identifies AB, BC or CA respectively.

The resulting state factors into the pair label on A, a fixed equal superposition on B and the original input on C. The operations are computational-basis permutations, so the preservation of relative phases is consistent with the construction.

For the equal, in-phase preparation, changing the actor permutes the missing-share contributions to each pair's reduced state. This supports indistinguishability under arbitrary operations confined to that pair, not merely equality of the displayed nine probabilities.

### Particularly good scientific design decisions

- The ordinary and reversed preparations are distinguished.
- The no-reversal result does not manufacture an answer.
- The simulation distinguishes predictions from individual experimental readings.
- The phase comparison explicitly concerns a known preparation, not extraction of an unknown wavefunction from one copy.
- The custom-input panel acknowledges that pair blindness is special, whereas successful decoding is general.
- The explanation explicitly limits what the experiment establishes about knowledge or experience.

The interpretation remains valid **within the stated physical-share model**. It does not establish a general philosophical result about consciousness.

### P2 — The encoding itself remains unnecessarily mysterious

The explanatory page supplies the constraint \(a+b+c=0\), but the relationship identifying the logical input level, \(j=b-a\), is much easier to discover in the source code than in the public explanation.

Adding this relationship would make the recovery argument substantially more transparent to mathematically interested readers.

## 5. Interactive exhibit

### Desktop

**Observed:** The desktop composition has a strong hierarchy. The large title, short proposition, observer selection, reversal switch and primary action form a comprehensible sequence. The illustrated stage is large enough to function as the principal exhibit rather than an incidental illustration.

The disclosure panels provide meaningful depth without making the initial experience look like a scientific instrument console.

The design succeeds at separating the introductory experience from the more technical investigation.

### Phone

The supplied phone sequence is particularly useful evidence:

- The initial view presents the nine probabilities and a clear decode action.
- Exchange 1 places `j+k` on A.
- Exchange 2 preserves that token and places `j` on C.
- Exchange 3 leaves `k` on A.
- Reading A produces an unmistakable answer.
- Another screenshot demonstrates the no-reversal outcome.
- The dark-mode screenshot demonstrates a different recovered pair and differentiated phase arrows.

The mobile exchange sequence is **more explanatory than the corresponding film sequence**.

The primary buttons are substantial, the text remains reasonably sized, and controls generally preserve their positions as the demonstration advances. The visible focus outline is also encouraging.

### P1 — Automatic playback can outrun the visitor

**Code observation:** Unless reduced motion is requested, the document is hidden or the URL has a fragment, the exhibit automatically calls `play()`.

The initial automatic sequence is approximately:

| Elapsed time | State |
|---|---|
| 0 s | AB view |
| 7.4 s | BC view |
| 11.7 s | CA view |
| 16.0 s | First exchange |
| 21.1 s | Second exchange |
| 26.2 s | Third exchange |
| 31.3 s | Answer |

The automatic scheduler calls `draw()` but does not call `showAction()` or check whether the demonstration remains visible within the viewport.

**Inference:** A phone visitor can be reading the introduction, scrolling through the page or trying to understand the first diagram while the exhibit proceeds to reveal its answer. The relatively inconspicuous playback control makes this easier to miss.

**Recommendation:** Start in manual mode. Keep the prominent decode button and offer the automatic demonstration as an explicit alternative. At minimum, pause automatic progression when the exhibit leaves the viewport.

### P2 — Three different meanings of “pair” compete

The visitor encounters:

1. The pair allowed to observe.
2. The unknown pair that acted.
3. The pair performing each decoding exchange.

These are scientifically distinct. The interface partially distinguishes them through “Look at,” “Exchange” and “acted,” but the same AB/BC/CA labels recur throughout.

Consider explicitly naming **Observer**, **Decoder step** and **Acting pair**. This would also prevent the initial AB selection from being mistaken for a guess or a revealed answer.

### P2 — Changing reversal silently changes the experiment

`reverse.onchange` calls `restart()`, which prepares a newly selected actor. This is defensible: the reversal is part of preparation, not an intervention on an already measured state.

However, visitors comparing the two switch positions may believe they are examining the same hidden round. The fresh-trial explanation is currently inside a disclosure panel.

Place a short “Starts a new trial” indication beside the switch or announce it in the main status area.

## 6. Engineering, accessibility and fallback behavior

| Area | Source inspection | Assessment |
|---|---|---|
| Numerical model | Shared 27-amplitude representation; normalization, permutations, marginals and recovery checks. | Strong foundation. |
| Result integrity | `recover(path[3])` derives the label from the computed state rather than simply displaying the selected actor. | Good. |
| Intermediate views | Exchange diagrams use symbolic labels; probability views use the pre-decoding state. | Appropriate, provided the symbolic nature remains clear. |
| Random rounds | Selection uses rejection sampling when the browser random-value facility is available. Film-linked scenes intentionally select BC. | Appropriate distinction. |
| Keyboard | Native buttons, checkbox inputs, disclosure elements, skip link and visible focus treatment. | Sound implementation approach. |
| Assistive technology | Group labels, pressed states, atomic status updates, image descriptions and numerical tables. | Considerably better than an SVG-only experience. Actual announcements require testing. |
| Reduced motion | CSS animation and initial automatic playback respect the preference. Visibility loss, focus changes and other interactions pause the demonstration. | Good. |
| No JavaScript | Static explanation and probability table remain available; interactive elements begin hidden. | Useful fallback, corroborated by the screenshot. |
| Printing | Interactive presentation is intentionally replaced with the static account. | Sensible. |

### P2 — Mobile viewport management needs execution testing

`showAction()` attempts to keep the stage and action visible together. When they cannot fit, it prioritizes the action's lower edge.

That is a reasonable compromise, but short screens, landscape orientation and enlarged text may leave part of the diagram above the viewport. The supplied cropped phone views show that the main workflow can fit tightly; they do not establish reliability across these conditions.

### P2 — Film synchronization has an avoidable dependency

The read-along text is extracted from the embedded WebVTT, but `sync()` returns immediately when `FilmFrames` is unavailable.

Consequently, losing the frame metadata also disables the custom read-along, even though the caption timing information remains available. Native captions and transcript links are separate provisions.

Decouple ordinary read-along synchronization from frame-specific scene restoration. Let only the latter depend on `FilmFrames`.

### P2 — Small-screen secondary information

The mobile CSS permits 10–12 px stage metadata and table text at narrow widths. The phase comparison also relies on relatively small arrows, particularly for low-magnitude components.

The expanded numerical comparison is an important alternative and should remain. Increasing secondary type and improving the visibility of low-amplitude arrows would benefit the narrowest layouts.

## 7. Release priorities

| Severity | Action |
|---|---|
| **P0** | None established from the submitted material. |
| **P1** | Strengthen the opening's physical premise. |
| **P1** | Make the film's exchanges demonstrate the actual cancellation, not merely accompany it. |
| **P1** | Resolve the film's mobile legibility risk with a verified phone composition. |
| **P1** | Prevent automatic progression from bypassing the visitor's understanding and revealing the answer prematurely. |
| **P2** | Clarify pair roles, fresh trials, visual encodings and the logical input relationship. |
| **P2** | Improve read-along resilience, narrow-screen secondary typography and viewport behavior. |

## 8. What I cannot verify

The submitted material does not permit me to verify:

- Actual playback smoothness, frame pacing, soundtrack quality or synchronization.
- Whether the mobile video uses a materially different composition.
- Every intermediate animation frame or the absence of brief unintended answer cues.
- Browser execution, touch reliability, keyboard traversal, screen-reader announcements or zoom behavior.
- Native caption placement and potential overlap with lettering already in the film.
- The contents and correctness of the referenced `film/frames.js`, video binaries, font assets, full paper or external verification instructions.
- Empirical audience comprehension or engagement.

The mathematical assessment is based on direct inspection and derivation from the supplied model, not an executed test suite.

## Final judgment

**Build on this implementation.** The scientific mechanism is coherent, the result is genuinely computed, the fallback has substance, and the visual world is worth keeping.

The most valuable next revision is not greater decorative complexity. It is making the crucial transformation as physically understandable in the film as the `j+k → k` sequence already is in the interactive exhibit.