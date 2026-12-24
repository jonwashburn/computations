Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

# Independent review — *What the Whole Knows*

## Executive assessment

This is a distinctive, technically credible educational exhibit. The paper theatre gives an abstract quantum-information experiment a memorable visual identity, and the interactive version offers substantially more than a decorative accompaniment to the film.

**I could identify BC as the acting pair at approximately 01:00, when A landed on 1.** The film explicitly confirmed the answer at 01:02. Before that, I understood the intended investigation, but not consistently why its individual operations worked.

The principal weakness is explanatory, not mathematical. The production is better at showing a sequence of beautiful, orderly events than at making their causal relationship independently apparent.

**No P0 defect established. Two P1 presentation and interaction problems warrant attention before broad release.**

Throughout this report, observations refer to the supplied images, text and source code. Assessments of comprehension, behavior and usability are inferences unless otherwise stated.

## 1. Film: what happened, and when it became clear

Times are aligned to the supplied caption track and transcript, rather than independently measured playback.

| Time | Direct observation | Assessment |
|---|---|---|
| 00:00–00:05 | Curtains open onto three colored flowers, A, B and C. The audience is asked which two acted together. | An immediate, understandable mystery. I knew the question before I understood the apparatus. |
| 00:05–00:14 | The flowers acquire three-level dials. Three input arrows and a cyclic counter appear. | The three-level system becomes recognizable. The connection between one input and three physical shares remains abstract. |
| 00:14–00:19 | The ordinary encoding is shown with \(A+B+C=0\). The caption says all three moves produce the same state. | I understood that identification was initially impossible, principally because the caption told me. |
| 00:19–00:28 | Levels 1 and 2 exchange positions on A. The equation changes. The curtain closes and a table gives the three possible moves. | This is the first strong causal visual event. The intervention is distinguishable from the concealed action. |
| 00:28–00:41 | AB, BC and CA each display nine equally probable outcomes. | The repeated grids communicate the absence of an obvious clue. They do not by themselves establish indistinguishability under every possible measurement. |
| 00:41–00:45 | The expression \(A-B-C+1\) and the key 0→AB, 1→BC, 2→CA appear. | I now knew what result to look for, but the origin of the key needed more explanation. |
| 00:45–01:00 | Three exchanges connect the shares. Symbolic labels progress through \(j+k\), \(j\) and \(k\). | The cancellation becomes understandable by the third exchange, especially with the companion notation. |
| 01:00–01:05 | A lands on 1, followed by the explicit BC banner. | The answer becomes inferable at 01:00 and explicit at 01:02. This is an effective reveal. |
| 01:05–01:10 | One term follows \(211\to011\to012\to112\). | The most concrete demonstration of the arithmetic, although it arrives after the answer. |
| 01:10–01:17 | A different input with right-, up- and left-pointing arrows is compared with C. | The second achievement—preserving relative phases—becomes visible. |
| 01:17–01:24 | The original flowers return, with BC identified. | A coherent visual ending that resolves the opening question. |

I found no convincing actor-specific visual disclosure before the intended reading. The earlier appearance of a cyclic counter showing 1 is not sufficient evidence that BC acted.

## 2. Visual design and engagement

### Strengths

**Direct observations**

- The navy stage, warm curtains, paper foliage and coral/teal/gold flowers form a coherent visual system.
- A, B and C retain identifiable lettering rather than relying exclusively on color.
- The exchange sequences have clear directional connections and changing internal labels.
- The exhibit translates the film's aesthetic into cleaner vector illustrations rather than merely shrinking the film.
- The cream editorial layout, large typography and restrained navigation provide a useful contrast with the elaborate stage.

**Assessment**

The theatrical metaphor earns its place. The curtain actually conceals the unknown operation, rather than functioning only as decoration. The numbered flowers and folding exchanges make the production more approachable than a conventional circuit diagram.

The opening is attractive and unusually direct for a mathematical explanation. Its weakness is that the audience is initially invited to solve a mystery for which no evidence is supposed to be available. The subsequent explanation needs to make that impossibility feel like a discovery rather than an arbitrary delay.

### P1 — The central conceptual distinction is insufficiently dramatized

The film asks viewers to distinguish two substantially different situations:

1. Before reversal, all three possible **complete output states** are identical.
2. After reversal, the complete states are distinguishable, although every two-share observer remains unable to distinguish them for the chosen input.

The first result is predominantly asserted over a stationary diagram. The second is illustrated through repeated probability grids. The transition to the numerical key is comparatively abrupt.

**Inference:** A reasonable nonspecialist could leave believing that identical-looking probability grids somehow become different through clever arithmetic, rather than understanding that the distinguishing information was already present in three-share correlations.

**Recommended correction:** Make this contrast explicit in the film itself. Carry the equation from the reversal into the hidden-move table and visibly derive:

| Move | Change in \(A-B-C\) | After adding 1 |
|---|---:|---:|
| AB | 2 | 0 |
| BC | 0 | 1 |
| CA | 1 | 2 |

Then explain that the exchanges move this existing distinction onto A without reading the intermediate shares.

The website's written explanation already contains most of the necessary material.

### P2 — Visual density and repeated compositions

The decorative framing is attractive, but at film-sheet scale the small dial numerals, arithmetic, legends and captions compete for attention. The three successive probability scenes are also very similar.

The repetition serves a legitimate purpose, but the second and third views could emphasize what changed and what remained invariant more economically.

The hero flowers, hidden-operation table and final answer are considerably easier to apprehend than the middle mathematical sequences.

### P2 — Motion and physical correspondence

The sampled frames show curtain movement, opening flowers, rotating levels, traveling markers and folding transformations. The website deliberately uses stepped CSS animations consistent with the paper aesthetic.

The exchanges appear directed and intentional. However, traveling symbols can suggest literal transportation or duplication of information, particularly when \(j\) appears to travel from C while remaining on C.

The symbolic explanation mitigates this. A stronger visual treatment would distinguish a controlled arithmetic update from moving a physical token between containers.

I cannot assess actual motion smoothness, frame pacing, animation artifacts or soundtrack integration from contact sheets.

## 3. Scientific and visual honesty

### Mathematical check

The supplied model supports the central claims.

For input level \(j\), the encoded terms can be written, modulo three, as

\[
(a,\ a+j,\ a-j).
\]

Reversing A changes these to

\[
(-a,\ a+j,\ a-j).
\]

Applying one of the three specified moves and subsequently performing the decoder exchanges gives:

- First exchange: A becomes \(j+k\).
- Second exchange: C becomes \(j\).
- Third exchange: A becomes \(k\).

Here \(k=0,1,2\) identifies AB, BC and CA respectively. B ranges uniformly over its three levels. Consequently, the final state factors as

\[
|k\rangle_A\otimes|+\rangle_B\otimes|\psi\rangle_C.
\]

The film's worked example is also correct:

\[
211\rightarrow011\rightarrow012\rightarrow112.
\]

Without reversal, each move advances the ordinary encoded level by one and produces the same output state.

For the equal, in-phase preparation, changing the actor merely permutes the conditional amplitude arrays associated with the missing share. The reduced state available to a given pair therefore remains unchanged. This supports the stronger claim about arbitrary measurements, not merely the nine displayed probabilities.

### Important scope distinction

**Accepted:** The specified decoder recovers the actor and original quantum state for arbitrary input amplitudes under the stated ideal model.

**Not a general property:** Every two-share observer being unable to identify the actor. That depends on the preparation.

The exhibit correctly acknowledges this distinction. The supplied mixed-measurement screenshot, with probabilities including 0 and \(2/9\), is particularly valuable evidence that the interface is willing to demonstrate the failure of universal pairwise indistinguishability.

The written material also correctly avoids equating recoverable information with consciousness or subjective experience.

### P2 — Make the preparation restriction more conspicuous

The phase example at the end of the film demonstrates state recovery, but its placement could encourage viewers to carry the preceding secrecy conclusion into the new example.

A short clarification would help:

> The input still comes back intact. Whether two shares can identify the move depends on the input.

### Positive finding — No simulated measurement deception established

The implementation distinguishes probability predictions from individual physical trials. The comparison panel explicitly explains that reading a state can disturb it and that decoding uses the premeasurement state.

Likewise, the amplitude comparison explains that one reading cannot reveal an unknown quantum vector.

These are meaningful safeguards against misleading interpretations.

## 4. Interactive exhibit and phone experience

### Direct observations

The desktop layout is well balanced. The large headline, premise, observer switches, reversal control and primary action form a clear hierarchy.

The supplied phone sequence shows a practical progression:

1. Inspect a pair's probabilities.
2. Perform AB.
3. Continue with BC.
4. Continue with CA.
5. Read A.
6. Compare the recovered state or return to the views.

The alternative result screens show AB, BC and CA outcomes, as well as the no-reversal case. The latter is particularly effective: three equal chances and a prominent **No answer** make the experimental contrast concrete.

The dark phone presentation retains its hierarchy and visual identity.

### P1 — Automatic demonstration can consume the discovery before participation

The source automatically starts the demonstration when the stage passes its visibility test, provided reduced motion is not requested and other conditions permit.

The initial sequence is scheduled to reach the answer after approximately **31.3 seconds**, without requiring user input.

The visibility test concerns the illustrated stage, not the complete explanation, intervention controls or primary action. The supplied initial phone screenshot demonstrates that the stage can be visible while much of the interaction remains below the fold.

**Inference:** Some first-time phone visitors will watch a sequence begin before discovering how to participate. Others may reach the answer while reading the introduction.

This weakens the strongest interactive feature: the opportunity to investigate the mystery personally.

**Recommended correction:** Start in manual mode, or automatically demonstrate only the three observer views and stop before decoding. Retain the explicit Play demo control for visitors who prefer guided playback.

### P2 — Repeated pair names have three different meanings

AB, BC and CA designate:

- whose shares the visitor can inspect;
- which shares perform a decoder exchange;
- which unknown pair originally acted.

The interface changes headings and explanations appropriately, but the same vocabulary and controls create avoidable ambiguity.

Use persistent, explicit labels such as **Observed pair**, **Decoder operation** and **Original actor**.

### P2 — Phone film legibility

The phone video screenshots directly show native player controls obscuring lower-stage notation and captions when controls are visible. Small equations are difficult to inspect at portrait width.

The synchronized companion panel is an excellent mitigation. It provides substantially more readable mathematics, scene headings and caption text.

Nevertheless, the film should reserve a larger safe area for essential notation. The companion panel cannot be assumed to remain visible during native fullscreen playback or when the video is viewed separately.

### P2 — Numerical precision can contradict the visible comparison

The source tests distribution equality at approximately \(10^{-12}\), while displaying probabilities rounded to five decimal places and frequently showing whole percentages on flowers.

For example, by inspection of the arithmetic, an input proportional to \((1,1,1.000001)\) can produce genuinely different distributions whose displayed entries all round to `0.11111`, while the interface announces that the odds differ.

This is a presentation discrepancy rather than a failure of the underlying calculation.

Provide expandable precision or display an explicit notice that the difference is smaller than the current rounding resolution.

## 5. Source-code and interaction review

| Area | Finding | Severity |
|---|---|---|
| State model | The 27 complex amplitudes, modular permutations, normalization and probability calculations are coherent. | Positive |
| Actor selection | Random rounds select an actor independently. The film handoff intentionally selects BC. | Positive |
| Answer generation | Recovery examines the final joint state rather than merely displaying the stored actor selection. | Positive |
| Measurement simulation | Mixed outcomes combine amplitudes before squaring and sum over the untouched share. | Positive |
| Recovery checking | `recover()` checks the expected product structure. The separate input comparison checks numerical agreement. | Positive |
| Error handling | Invalid and zero input vectors are rejected. Recovery failure has an explicit presentation. | Positive |
| Automatic motion | Playback pauses on several visibility, focus and interaction events. Initial automatic playback remains problematic. | P1, as above |
| Small viewport behavior | `showAction()` prioritizes the action when the complete stage and controls cannot fit. Some context may consequently scroll out of view. | P2 |
| Recovery reporting | The main success message is not conditioned on the separate component-by-component comparison in `vectors()`. A future regression could produce inconsistent messages. | P2 robustness |

The model and presentation are sufficiently separated to support independent mathematical tests and future interface improvements. I would build on this implementation rather than replace it.

## 6. Keyboard, accessibility and fallback behavior

### Positive findings from source inspection

- Native buttons, checkboxes, numeric inputs and disclosure elements are used.
- Observer buttons expose `aria-pressed`.
- A skip link and visible focus styling are provided.
- The stage has a dynamically generated accessible description.
- The changing summary uses a status region.
- The primary action remains the same button as its meaning changes.
- Numerical tables provide alternatives to graphical representations.
- Motion is suppressed under reduced-motion preferences, including automatic startup.
- Manual playback pauses on relevant visibility and focus changes.
- Captions, transcript links and synchronized explanatory text are provided.
- Forced-color and print styles receive explicit consideration.

The visible red focus outlines in the phone screenshots are encouraging, although screenshots do not establish correct keyboard operation.

### P2 — Dynamic accessibility requires live testing

The changing stage description, status announcements, observer states and automatic transitions could produce either redundant announcements or incomplete context depending on assistive technology.

In particular, a change of observer can leave the visible probability summary substantially unchanged even though the selected perspective has changed.

Test announcement order, return focus, disclosure navigation and manual operation with actual keyboard and screen-reader combinations.

### Fallback assessment

The static fallback is unusually substantive. The supplied screenshot shows:

- the experiment premise;
- a conventional probability table;
- a worked BC conclusion;
- the distinction without reversal;
- access to the paper and explanation.

The HTML initially hides interactive elements and retains the static explanation until successful initialization. If the model is unavailable, the main script returns before replacing that explanation.

The video also has ordinary file and transcript links. Missing film-frame metadata should disable precise scene transfer rather than invalidate the entire mathematical demonstration.

This is good progressive enhancement, subject to runtime verification.

## 7. Verification limits

I reviewed only the supplied images, HTML, CSS, JavaScript, transcript and caption material. I did not execute the implementation.

I cannot verify:

- actual playback quality, sound, music, synchronization or frame continuity;
- the film-frame metadata and exact scene-transfer behavior, because `film/frames.js` was not supplied;
- availability or integrity of the referenced video files, fonts, PDF, verification package and other assets;
- touch behavior, orientation changes, browser-specific video controls or scrolling on physical devices;
- keyboard traversal and assistive-technology announcements in operation;
- performance, numerical regression coverage or cross-browser compatibility;
- the complete paper, its broader results, originality or independent experimental verification.

The theory verdict concerns the claims established by the submitted experiment and model, not an unseen publication.

## 8. Release priorities

| Priority | Action |
|---|---|
| **P0** | None established from the submitted material. |
| **P1** | Make the distinction between identical complete states and identical pairwise information visually explicit. |
| **P1** | Prevent unattended demonstration playback from resolving the mystery before meaningful participation, particularly on phones. |
| **P2** | Improve phone video safe areas, distinguish the three meanings of pair labels, clarify preparation dependence and expose numerical rounding limitations. |
| **P2** | Complete runtime keyboard, accessibility, scene-handoff and device testing. |
| **P3** | Refine decorative density, repetitive probability scenes and the physical clarity of exchange animations. |

**Final judgment:** Keep the identity, mathematical core, interactive architecture and fallback strategy. The project has a genuine explanatory idea and a credible implementation. Its next improvement should be clearer experimental storytelling and greater visitor control, not additional ornamentation.