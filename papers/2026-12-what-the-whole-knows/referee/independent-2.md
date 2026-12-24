# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The central result is correct. Swapping levels 1 and 2 on A before the step makes the three possible outputs mutually orthogonal, and three fixed pair operations then leave the actor's label on A and the input state, phases included, on C. I rederived Lemma 1, Theorems 1 and 2, both tables and the worked diagram by direct calculation and found no mathematical error. The scope is exactly one step by exactly one pair, with each pair confined to its two systems, exact action on the code, and ideal gates and readout. The strongest concern is that if no pair acts, A still reads 1, the label for BC, with certainty, and both the paper and the film use BC as their worked example. As a practical detector the scheme therefore needs separate evidence that one step happened, though the one-share swap, Lemma 1 and the exact finite checker are reusable.

## 2. Claims

Terms used below:
- "The swap" is the paper's reversal R.
- "The step" is the pair's action.
- "The flat input" has three equal amplitudes.
- "The promise" is that exactly one pair acts exactly once.

I cite equations by source label because I did not see the typeset numbers. All arithmetic on levels is modulo 3.

| # | Claim | Location | Class and support | Assessment | Necessary hypotheses |
|---|---|---|---|---|---|
| 1 | The encoding E preserves inner products | Section 2, eq:code | PROVED, argument 1 | Sound | q = 1/√3 |
| 2 | Each pair can perform the logical shift, and doing so fixes its map on the whole joint space | Section 3, Lemma 1 | PROVED, argument 2 | Sound; fails if the map may depend on the third system | Same map on every spectator slice; exact on every encoded vector |
| 3 | The unused system alone cannot perform the shift | Section 3, after Lemma 1 | PROVED, argument 3 | Sound | Operation confined to that system |
| 4 | Without the swap, all three outputs are the same vector | Section 3, eq:quiet | PROVED, argument 4 | Sound, even if the input is entangled with a reference | Same as claim 2 |
| 5 | Swap, step and three fixed pair operations leave label k_p on A, the flat state on B and v on C | Section 4, Theorem 1 | PROVED, argument 5 | Sound | Same as claim 2, plus the promise |
| 6 | Reading A names the actor with certainty and leaves v on C | Section 4, after the proof | PROVED, argument 6 | Sound under the promise, unreliable without it (P1.1) | Claim 5, ideal readout |
| 7 | For the flat input, no test of one pair distinguishes the actors | Section 5, Theorem 2 | PROVED, argument 7 | Sound, and true more widely than stated | Flat input; observer holds only that pair |
| 8 | For input level 0, AB alone can name the actor | Section 5.1, eq:impulse | PROVED, argument 8 | Sound; CA can too | Input known to be level 0 |
| 9 | A pair acts as one fixed map on its two systems, and readout sums squared magnitudes over the third | Section 2 "Physical access", Section 5 "Readout" | ASSUMED, and labelled so | Standard ideal model with no noise | Ideal three-level systems; no outside record |
| 10 | The label on A means "this pair acted", and in that sense the whole "knows" | Title, Sections 1 and 6.1, film 01:02 | IDENTIFIED; the bridge is that only three maps are allowed and each belongs to one pair | Holds only when the promise is assured by other means | The promise; factor support |
| 11 | The code and its pairwise agreement come from the cited work, and the result fits the error-syndrome picture | Sections 2 and 7 | ARGUED, by citation | The syndrome structure follows from claim 5; the attributions are unchecked | The sources say what is attributed to them |
| 12 | "The three exchanges made the answer readable" | Film 01:17 | ARGUED | Overstated (P2.1) | The answer must be read from A alone |

**Complete arguments for the PROVED rows**

1. For fixed j, the addresses with a+b+c = 0 and b−a = j are (a, a+j, a−j). There are three of them, and different j give disjoint sets. Each carries `q v_j`, and 3q² = 1, so norms and inner products are preserved.
2. Write a joint address as a spectator t and an ordered pair (u, w).
   - In encoded basis state j, the slice at t is q times the single pair state (t+j, t−j). Exactness forces the pair map to send it to (t+j+1, t−j−1) for every t and j.
   - These nine inputs are all the pair states, because r = −u−w and j = w−u invert u = r+j and w = r−j. The map is therefore "add 1 to u, subtract 1 from w" everywhere.
   - That permutation is a product of transpositions and satisfies the identity, so an implementation exists.
3. Fix the pair at (u, w) with w−u = j+1. Encoded state j is zero there for every value of the unused system, and encoded state j+1 is not. A linear map on the unused system cannot turn zero into a nonzero vector.
4. Each output equals EXv by the definition of an implementation.
5. After the swap, the amplitude is `q v_{c−b}` on a−b−c = 0.
   - Every row of Table 1 adds 1 to c−b and k_p−1 to a−b−c. With m = a−b−c+1, the state is `q v_{c−b−1}` on m = k_p and zero elsewhere.
   - The three gates send (a, b, c) to (m, b, c−b−1). Each changes one coordinate by a function of one other, so each is an invertible operation on one pair.
   - The amplitude at (m, b, j) is `q v_j` on m = k_p and does not depend on b. This is the stated product.
6. The three values of k_p differ and the state is a product, so reading A returns k_p and leaves C unchanged.
7. For the flat input the amplitude is 1/3 on m = k_p. Changing the actor from p to r changes the required m by d = k_r−k_p. Shifting the spectator compensates for this: a by d for observers of BC, b by −d for CA, c by −d for AB. The pair therefore sees the same three slice vectors in another order, and sums over the spectator do not change.
8. Input level 0 requires c = b+1. Then m = a−2b = a+b, so a+b = k_p.

## 3. Problems

**P0: none.**

**P1.1. A missed step is reported as BC, and the worked examples use BC.** This is not an error in a theorem. The inference from "A reads 1" to "BC acted" rests entirely on the promise, and neither example says so.

- **Location:** Section 4, the paragraph after the proof of Theorem 1; Section 6, the diagram; film 00:45 to 01:05.
- **Evidence:**
  - Suppose pair p acts n times. Each step adds k_p−1 to a−b−c and 1 to c−b. The final label on A is therefore 1+n(k_p−1), and C holds v shifted by n−1 steps.
  - With n = 0, A reads 1 for every input. With n = 2, AB reads as CA and CA reads as AB.
  - For the flat input, the BC step leaves the swapped state exactly unchanged. The film's featured run would end identically if nothing had acted.
  - The paper says the reading "does not establish that a step occurred", but not that a missed step is always named BC. The package already computes this case for the flat input (`controls()` in `reference.py`, written to `omission.csv`).
- **Consequence:** A missed or repeated step can produce a definite wrong name with no warning. The only actor traced through the decoder is the one whose reading also appears when nothing happens.
- **Remedy:**
  - State the no-step outcome in Section 4.
  - Use AB or CA for the worked example and the film.
  - Note that no other one-share intervention avoids the ambiguity (item 3 in the next section).
  - Suggest checking the promise with a known basis input j, for which C reads j+n−1.

**P2: optional improvements.**

- **P2.1. The film's closing line credits the wrong operation** (unsupported inference).
  - Location: captions and transcript at 01:17.
  - Evidence: Section 4 of the paper notes that reading all three systems right after the step and computing a−b−c+1 already names the actor. The swap before the step creates the difference.
  - Consequence: viewers may think the exchanges are needed to identify the actor. They are needed to put the label on one share without disturbing the input.
  - Remedy: for example, "The early swap left a trace. The three exchanges put it on A and kept the input intact."
- **P2.2. Two decoding operations are enough** (preference, since Section 7 disclaims minimality).
  - Location: abstract, Theorem 1, film from 00:45.
  - Evidence: item 4 in the next section.
  - Consequence: the circuit uses one more two-system gate than necessary.
  - Remedy: adopt or mention the shorter decoder.
- **P2.3. Section 7 does not say what the code adds** (incomplete comparison).
  - Location: Section 7, "Our probe has to work for an entire unknown qutrit and the decoder has to return that qutrit."
  - Evidence: put v on A and level 0 on B and C, with no encoding. By Table 1, (B, C) then reads (2,0) for AB, (1,2) for BC, (0,1) for CA and (0,0) if nothing acted. A holds v shifted by a known amount. This meets both demands, detects a missed step and needs no entangling gate.
  - Consequence: the stated demands do not distinguish this construction from a much simpler one.
  - Remedy: state the actual gains. The intervention touches only one share of an already encoded state, and for the flat input no pair alone can tell.
- **P2.4. Theorem 2 is stated more narrowly than its proof allows** (preference).
  - Location: Sections 5 and 5.1.
  - Evidence: item 5 in the next section.
  - Consequence: Section 5.1 leaves the status of BC and CA open. The film's "changing how you measure" is also broader than the theorem's "apply K, then read levels", although it is true.
  - Remedy: add the sharper statement.
- **P2.5. The preparation does not use the paper's own access model** (incomplete argument; no theorem depends on it).
  - Location: Section 2, "Preparation".
  - Evidence: its rotations mix addresses such as 000 and 111, which the next paragraph treats as a different resource from pair access. It also starts from amplitudes `v_j` on (j, −j, 0), not from one unknown qutrit.
  - Consequence: the route from an unknown input to Ev is not fully shown.
  - Remedy: start with level 0 on A, the flat state on B and v on C. Apply `a ← a+b` on AB, then `(b,c) ← (b+c, b−c)` on BC. The result is exactly Ev.
- **P2.6. Two words carry two meanings** (ambiguity).
  - Location: Section 1, first paragraph; film 00:14 and 01:10.
  - Evidence: "Its step takes level 0 to 1" follows "Each has three levels", but it describes the encoded level. Physically, one system goes up and the other goes down. In the film, "three moves" means the alternative pair actions at 00:14 and the decoding exchanges at 01:10.
  - Consequence: a new reader may picture both systems rising, or all three pairs acting in turn.
  - Remedy: write "encoded level" and "three exchanges".
- **P2.7. The tags are unexplained and the checks are not mentioned** (omission).
  - Location: "[Assumed]" and "[Calculated]" in Sections 2, 3, 5 and 6.
  - Evidence: `main.tex` neither defines the tags nor points to the verification package.
  - Consequence: readers cannot tell what was calculated or how to repeat it.
  - Remedy: add one sentence for each.
- **P2.8. The remark on first-person experience bears on no result** (preference).
  - Location: Section 6.1, last paragraph.
  - Evidence: nothing in the lemma or theorems refers to experience.
  - Consequence: it raises a topic only to set it aside.
  - Remedy: cut it or reduce it to a clause.

## 4. What is solid

These calculations are my own, done without running code.

1. **Theorem 1 by direct substitution.** Let b and c be the levels just before the step, and let j = c−b. After the swap, each term is (b+c, b, c) with amplitude `q v_j`.

   | Actor | After the step | A after `a ← a+b` | C after `c ← c−b−1` | A after `a ← a−c` |
   |---|---|---|---|---|
   | AB | (b+c+1, b−1, c) | j | j | 0 |
   | BC | (b+c, b+1, c−1) | j+1 | j | 1 |
   | CA | (b+c−1, b, c+1) | j+2 | j | 2 |

   For fixed j, B takes each level once with the same amplitude. This gives eq:both for every v, without using the paper's marker m.

2. **Lemma 1 needs the pair restriction, as the paper says.**
   - Follow the AB step with "add 1 to all three levels whenever a+b+c is not 0". The combination is exact on every encoded input, but it changes C.
   - On the swapped input, A then reads 2 with probability 2/3 and 0 with probability 1/3. Exactness on the code alone would not make the label meaningful.
   - The lemma does survive private ancillas. If the pair and an ancilla reproduce EXv exactly for every v, the same slice argument forces the Table 1 map and leaves the ancilla in a fixed state.

3. **The missed-step ambiguity is unavoidable for one-share interventions.** Any operation U on A commutes with the BC step. For the flat input f, the BC step gives UEXf = UEf, which is the state with no step at all. No later test can separate the two. The same holds for the other shares and their complementary pairs.

4. **A two-operation decoder.**
   - Apply `(b,c) ← (1−b−c, c−b−1)` on BC, which is invertible modulo 3. The state becomes q times the sum over x of `|k_p−x⟩_A |x⟩_B`, with v already on C as a separate factor. Then `a ← a+b` on AB gives eq:both exactly.
   - One operation cannot put the label on a single system for every input. Some pair could then name the actor for the flat input, contradicting Theorem 2. Two is therefore the minimum.
   - If a classical sum is acceptable, A and B can be read separately after the first operation.

5. **Theorem 2, sharpened.**
   - In the BC case, shifting a leaves `v_{c−b−1}` unchanged. BC therefore cannot distinguish the actors for any input.
   - For AB, the amplitude at (a, b) is `q v_{a+b−k_p}`, with c fixed by a−b and k_p. AB sees v shifted by k_p, so the tie holds exactly when shifting v changes it only by a phase. CA behaves the same way.
   - All three pairs are therefore blind for exactly three inputs, up to scale: (1,1,1), (1,ω,ω²) and (1,ω²,ω), with ω = e^(2πi/3).
   - Because whole slices match, the equality covers every measurement on the pair, including those with ancillas.

6. **Small imperfections do not break the label abruptly.**
   - Suppose the actual pair operation is a unitary whose encoded output misses EXv by at most ε in norm for every normalized v. Let Δ be its difference from the Table 1 map.
   - Each encoded basis state spreads equally over three pair states, so the squared norms of Δ on the nine pair states sum to at most 9ε².
   - On the swapped input, the reduced state of any pair has largest eigenvalue 1/3. The probability of a wrong label is therefore at most 3ε², assuming a perfect swap, decoder and readout.

7. **Numbers.** Every entry in Tables 1 and 2 and in the BC diagram is correct. In the transcript, the changes 2, 0 and 1 are right, as is the path (2,1,1), (0,1,1), (0,1,2), (1,1,2). The value 1/9 is right for every pair reading of the flat input.

8. **Verification code, read but not run.**
   - The Python model builds each pair map from the encoded slices, not from Table 1. It tracks which input coefficient sits at each address, so its identity checks cover every v. Its slice comparison covers every K in Theorem 2.
   - The JavaScript model is written separately and compared on eight inputs.
   - Some mutation tests change the paper text and its template together, so displayed equations are checked for meaning as well as wording. I found no circular step.
   - There are gaps. The no-step case is tested only for the flat input, repeated steps are not tested, the gate-by-gate preparation is not simulated, and most inline formulas are only matched as text.

## 5. Confidence

| Claim | Probability | Reason |
|---|---|---|
| 1, 3 and 4 | 0.99 | Each follows in a line or two from the definitions |
| 2 (Lemma 1) | 0.99 | The nine forced values cover the whole pair space |
| 5 and 6 (Theorem 1 and its reading) | 0.99 under the promise | The paper's argument and my substitution agree for all three actors |
| 7 (Theorem 2) | 0.99 | Slice matching and a separate amplitude calculation agree |
| 8 | 0.99 | Checked against all nine addresses in Table 2 |
| 9 | 0.99 that the model is self-consistent; no estimate for a real device | No device evidence was supplied |
| 10 | 0.97 under the promise | The three maps are distinct and each belongs to one pair; "knows" remains a metaphor |
| 11 | 0.85 | The citations are specific and fit the mathematics, but I opened no source |
| 12 | 0.2 as a statement about identifying the actor; 0.99 about reading A alone | The paper itself identifies the actor without the exchanges |
| P1.1 (missed-step reading) | 0.99 | The general formula agrees with the package's own flat-input control |

**Overall assessment:** Lemma 1 and both theorems are true under their stated hypotheses, and none needs a changed statement. Probability 0.98. The remaining doubt is a possible misreading on my part, not a specific suspicion.

## 6. What would change my mind

**Toward rejecting the claims**
- One address among the 27 that the gates in eq:decoder do not send to (a−b−c+1, b, c−b−1).
- A pair map that meets both conditions in Section 2 and differs from Table 1 on some pair state.
- A measurement on one pair that gives different probabilities for different actors on the flat input.

**Toward more confidence**
- A clean run of `reproduce.py` from the full package. I calculate 683/3147777 for the gap it prints for the "near" input, so a different value would expose a mistake in the code or in my calculation.
- Source pages confirming eq:code and the cited equation numbers.

**Toward a better engineering verdict**
- A version that reports a missed step, or a stated procedure for checking the promise with known inputs.
- An error analysis covering the swap, decoder and readout.
- A real setting where only one share can be reached before the step. That is where this method has an advantage over the unencoded probe in P2.3.

**Toward a worse engineering verdict**
- A proposed use in which steps can be missed or repeated without notice.

**Toward withdrawing P1.1**
- Text in the paper or film, not supplied to me, that states the no-step reading.

## 7. Not checked

- **Code execution.** I ran nothing. Running `python3 reproduce.py --from-scratch NEWDIR` in the full package and inspecting `summary.json` would resolve this.
- **Missing files.** `SHA256SUMS`, `README.md`, `LICENSE`, the style file and the logo were not supplied. I cannot assess the inventory check or whether the paper compiles without the complete package.
- **Sources and links.** I opened no reference, DOI or arXiv link. All five attributions need checking against the cited sections and equations.
- **Novelty.** The paper claims no priority for its ingredients. Whether the combination has appeared before needs a literature search.
- **The film.** I had only captions and a transcript. Picture, sound, timing and legibility need a viewing.
- **Interactive use of `model.js`.** Any page that loads it was not supplied and would need testing in a browser.
- **Typeset paper.** Layout, equation numbering and the diagram's appearance need the PDF.
- **Physical realization.** No hardware, noise or leakage evidence was supplied. Device data or an explicit error model would be needed.
- **My own additions.** Items 2 to 6 in section 4 have had no second check. Items 2 to 5 are largely finite and could be added to `reference.py` as exact tests; item 6 needs a separate reading of the inequality.