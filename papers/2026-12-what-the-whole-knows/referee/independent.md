# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT
Engineering Utility Verdict: N/A (pure theory)

The central result is correct. If levels 1 and 2 of share A are interchanged first, and exactly one pair then performs the encoded shift once, three fixed pair gates put the actor's label on A and return the unknown input on C. I rederived Lemma 1, both theorems, both tables and the worked trial by hand and found no error. The result holds in an ideal model where each pair's action ignores the third share and matches the shift exactly on the whole code, and Theorem 2 covers one input only. My strongest concern is that the protocol fails silently if no step occurs: A still reads 1, which names BC, and C holds the input shifted back by one, while the paper warns only about the label. The paper makes no hardware, noise or performance claim, so I give no engineering rating, but anyone adapting the circuit would need a separate check that a step took place.

## 2. Claims
Equation numbers follow the order of the numbered displays in `main.tex`.

| # | Claim | Location | Class and support | Hypotheses and scope | Assessment |
|---|---|---|---|---|---|
| 1 | The encoding E preserves inner products and can be prepared reversibly. | Sec. 2, eq. (1) | PROVED. Input label j occupies the three addresses (a, a+j, a−j). These sets are disjoint for different j, and 3q² = 1. Each set can be rotated onto (j, −j, 0) separately and the steps reversed. | Ideal two-level gates on the 27 addresses, not a circuit of pair gates. | Sound. |
| 2 | Lemma 1: each pair can perform the shift, and this fixes its action on all 27 addresses. | Sec. 3 | PROVED. With the third share at t, label j appears on the pair as (t+j, t−j). Over all t and j these are all nine pair addresses, so eq. (3) fixes the one linear map H_p: first coordinate up one, second down one. That permutation does satisfy eq. (3). | One linear map for every value of the third share, and an exact match for every v. | Sound. |
| 3 | One share alone cannot perform the shift. | Sec. 3, after Lemma 1 | PROVED. Where w−u = j+1, the state with label j is zero for every value of the third share. Acting on that share keeps it zero, but the shifted state is nonzero there. | Any linear map on one share that must work for every v. | Sound. |
| 4 | Without the reversal, all three outputs are the same vector. | Sec. 3, eq. (5) | PROVED. Eq. (3) gives EXv for each pair. | No record outside A, B and C. Covers every joint measurement, with v known or unknown. | Sound, and immediate from the definition. |
| 5 | After the reversal, actor p leaves amplitude q times entry c−b−1 of v where m = k_p, and zero elsewhere. | Sec. 4, eqs. (7) and (8) | PROVED. The reversed code lies on a = b+c with index c−b. Every action adds 1 to c−b and k_p − 1 to a−b−c. | Claims 1 and 2. | Sound. |
| 6 | Theorem 1: three fixed pair gates leave k_p on A, the flat state on B and v on C, so reading A names the actor. | Sec. 4, eqs. (6) and (9) | PROVED. The gates are invertible pair permutations that take (a, b, c) to (m, b, j). Eq. (8) then has amplitude q·v_j at A = k_p for every b, which is a product state. | Exactly one pair acts exactly once, under Lemma 1's conditions. Ideal gates and reading. | Sound. |
| 7 | Theorem 2: for three equal amplitudes, no pair examined alone can tell the actors apart. | Sec. 5, eqs. (10) and (11) | PROVED. The state is 1/3 wherever m = k_p. Moving the third share by ±(k_r − k_p) turns the slices for actor p into those for actor r, so the sums in eq. (10) agree for every K and y. | v = f, one pair, the same test for every actor, no side record. | Sound, and can be strengthened (problem 5). |
| 8 | For v = (1, 0, 0), AB alone can name the actor from a+b. | Sec. 5.1, eq. (12) | PROVED. A nonzero amplitude needs c = b+1, and then m = a − 2b = a+b. | The observer knows v. | Sound. |
| 9 | The reading does not establish that a step occurred. | Sec. 4, after Theorem 1 | ARGUED. Stated without a calculation. | Matters whenever the one-step promise is not guaranteed. | Correct but incomplete (problem 1). |
| 10 | The shares obey the model: exact pair actions that ignore the third share, and squared-magnitude readout. | Secs. 2 and 5, tagged [Assumed] | ASSUMED. Supported by declaration only. | Claims 2 to 8 depend on it. | Openly declared. No physical evidence is offered. |
| 11 | The construction relates to earlier work as described. | Sec. 7 | ARGUED, by citation. | The five sources say what is attributed to them. | Not checked. Three of the five are cited without an equation or section number. |
| 12 | "Knowing" means that a permitted operation can reveal which pair acted while returning the input. | Title, Sec. 6.1 | IDENTIFIED. Theorem 1 supplies the ability, and the word is an interpretation of it. | The word is used only in this operational sense. | Suitably limited. The text draws no conclusion about experience. |

## 3. Problems
**P0: none. P1: none.** The seven items below are P2, and none affects a theorem. Items 3 and 4 are wording errors, items 1, 2 and 7 are omissions, and items 5 and 6 are preferences. Limits of this review are in section 7.

1. **A missed step also changes the returned input.**
   - Location: Sec. 4, "The reading alone does not establish that a step occurred"; `controls()` in `reference.py`; `test_outside_promise_and_phase` in `test_defects.py`.
   - Evidence: with no step, the decoder leaves 1 on A and X⁻¹v on C. For v = |0⟩, A reads 1 and C holds |2⟩. The package tests this case only on the flat input, where X⁻¹v = v hides the change.
   - Consequence: a reader may think only the label is in doubt.
   - Remedy: state the result in Sec. 4 and add v = |0⟩ to `controls()`.

2. **The restriction that gives the task its interest is not stated.**
   - Location: Sec. 1, and Sec. 7 ("Our probe has to work for an entire unknown qutrit").
   - Evidence: a technician with access to all three shares beforehand and one spare qutrit could store v and send |000⟩ through instead. By Lemma 1 the levels would then read 120, 012 or 201 for AB, BC or CA, and 000 for no step.
   - Consequence: the reader cannot see what the protocol gains over this simpler one.
   - Remedy: say what the technician may do before the step. The protocol needs only a one-share operation beforehand and no spare system, and saying so would show its value.

3. **Two film lines blur which action did what.**
   - Location: captions and transcript at 01:10 and 01:17.
   - Evidence: "The three moves return the phases, too" refers to the exchanges. At 00:14, "All three moves" means the three alternative steps, which the transcript says are "never three moves on the same input". The closing line, "The three exchanges made the answer readable", omits the swap on A. Without the swap the exchanges reveal nothing (eq. (5)). With it, the actor can be read from the three levels before any exchange (Sec. 4).
   - Consequence: a viewer may credit the exchanges with what the swap did.
   - Remedy: "The three exchanges return the phases, too." and "Swapping levels on A made the answer available. The exchanges put it on A and returned the input."

4. **"Level" means two things in the opening.**
   - Location: Sec. 1, "Its step takes level 0 to 1, 1 to 2 and 2 back to 0".
   - Evidence: the paragraph has just introduced the levels of the physical shares. In Table 1 one acting share goes up and the other goes down, so the sentence is true only of the encoded level.
   - Consequence: the first description of the step suggests the wrong physical action.
   - Remedy: write "the encoded level", as the film does.

5. **The scope of Theorem 2 can be given exactly.**
   - Location: Secs. 5 and 5.1.
   - Evidence: BC cannot identify the actor for any input. For AB and CA the tie holds exactly when Xv equals v up to a phase. Equal magnitudes are not enough. For v = (1, i, −1)/√3, every direct pair reading has probability 1/9, yet an AB test that mixes |00⟩ and |11⟩ gives outcome 00 with probability 0 if AB acted and 1/9 if BC or CA did. For v = |0⟩, CA can also name the actor, from a+c−1.
   - Consequence: a reader may extend the tie to all inputs of equal magnitude, or think that only AB can break it.
   - Remedy: add these statements. `controls()` in `reference.py` already computes the (1, i, −1) case.

6. **Three gates are more than the task needs.**
   - Location: abstract, eq. (9), and Sec. 7, which disclaims minimality.
   - Evidence: the BC gate (b, c) → (b+c, c−b−1) followed by the AB gate (a, b) → (a−b+1, b) also gives eq. (6). One gate cannot, because the untouched share starts maximally mixed and eq. (6) needs it pure. After the BC gate alone, C already holds v, and separate readings of A and the new B give k_p = a−b+1.
   - Consequence: a reader may conclude that gates on all three pairs are essential.
   - Remedy: say that two suffice, and that each of the three gates shown changes only one coordinate.

7. **The paper does not explain its tags or mention its checks.**
   - Location: [Assumed] and [Calculated] in Secs. 2, 3, 5 and 6.
   - Evidence: `main.tex` defines neither tag and never mentions the verification package. No supplied script reads the captions or transcript.
   - Consequence: someone with only the paper cannot tell what was calculated, how, or where to find it.
   - Remedy: define the tags, cite the package and say how the film's numbers were checked.

## 4. What is solid
These are my own hand calculations from the supplied text, except the last paragraph, which reports a reading of the code.

**Lemma 1, case by case.** With C held fixed, the label 0 terms 000, 111 and 222 must become 120, 201 and 012. So AB sends 00→12, 11→20 and 22→01. Labels 1 and 2 give 12→21, 20→02, 01→10, 21→00, 02→11 and 10→22. In all nine cases A goes up one and B goes down one. BC and CA follow by cyclic symmetry of the code.

**Theorem 1 by a second route.** The forced actions are translations of the address: AB is (1, −1, 0), BC is (0, 1, −1) and CA is (−1, 0, 1).
- Modulo three, AB is BC plus (1, 1, 1), and CA is BC minus (1, 1, 1).
- Each encoded basis state is an equal sum along the direction (1, 1, 1), so that difference is invisible on the code. This is eq. (5).
- After the reversal, adding (1, 1, 1) lowers a−b−c by one. BC leaves a−b−c at 0, so m = a−b−c+1 is 0 for AB, 1 for BC and 2 for CA.
- All three actions raise c−b by one, so c−b−1 returns each input label with its complex coefficient.

This confirms eqs. (6) to (9) for every v and, by linearity, for an input entangled with an outside system. In coding terms, the reversal turns an undetectable stabilizer into a syndrome. That would be a useful sentence for Sec. 7.

**Theorem 2 by a second route.** Let F be the three-level Fourier transform and ω = e^(2πi/3). Eq. (11) is F applied to each share of `(1/√3) Σ_x ω^((1−k_p)x) |x, −x, −x⟩`. The actor appears only in the relative phases. Ignoring any one share removes those phases, so each pair has the same reduced state for all three actors. This covers every K in eq. (10) and also general measurements that use an ancilla.

**Exact scope of Theorem 2.** Sort the AB state by r = a−b. Each r gives one vector, with entry q times v at index r−k_p−b, so changing the actor shifts v by one step. The tie therefore holds for AB exactly when Xv equals v up to a phase. CA behaves the same way when sorted by a−c. For BC, sorted by b+c, the index c−b−1 does not involve k_p, so BC is blind for every input.

**Table 2, the diagram and the film's numbers.** All nine entries in Table 2 satisfy a+b = k_p and c = b+1. The BC row runs 101, 012, 220, then 101, 112, 120, then 100, 110, 120, and the last gate changes nothing. The transcript's path (2,1,1), (0,1,1), (0,1,2), (1,1,2) is right, and so are its changes of 2, 0 and 1 in A−B−C.

**Counterexamples tried.**

| Target | Strongest case tried | Outcome |
|---|---|---|
| Lemma 1 | AB takes its step only at addresses with a+b+c = 0 and does nothing elsewhere. This satisfies eq. (3) but depends on C. | The decoder reads 0 with probability 1/3 and 1 with probability 2/3. Uniformity is essential, and the paper assumes it explicitly. |
| One share is not enough | The flat input, which the shift leaves unchanged. | Doing nothing succeeds on that input. Excluded because eq. (3) must hold for every v. |
| Eq. (5) | The acting pair leaves a trace in some other system. | The trace could name the actor, but A, B and C still could not. Excluded by the definition of a pair action. |
| Theorem 1 | No step occurs. | A reads 1 and C holds X⁻¹v. Excluded by "exactly one pair acts exactly once". |
| Theorem 2 | v = (1, i, −1)/√3. | A mixed test on AB separates AB from the other two. Excluded by v = f. |
| Eq. (12) | v is unknown. | a+b equals k_p plus the input label, so it no longer names the actor. Excluded because v is given. |

**Missed step.** No other intervention on A alone would fix this. BC's action commutes with anything done to A, so for a completely unknown input "BC" and "no step" cannot be told apart. A gate on A and B before the step can fix it. For example, such a gate can turn the encoded label j into `(1/√3) Σ_a ω^(−ja) |a, −j, a+j⟩`. I checked all the inner products. AB, BC, CA and no step then lead to four mutually orthogonal copies of the input space, so all four can be told apart and the input returned.

**Tolerance to small errors.** The paper requires an exact match, and by my calculation this is not fragile. Suppose a pair's unitary action still ignores the third share but misses eq. (3) by at most δ in vector norm for every unit input. Then the decoded state is within √3·δ of eq. (6), and a wrong label appears with probability at most 3δ². Each pair basis state carries weight 1/3 in the code, which bounds the total squared error of H_p by 9δ². The reversed input's reduced state on any pair has largest eigenvalue 1/3, which gives 3δ².

**Verification code, read but not run.**
- `reference.py` derives each action from the encoded slices, while `model.js` has the shifts written in, so comparing them is an independent check of the shifts.
- The universal statements are tested structurally, not by sampling. Columns cover every v, the basis test covers every H_p and the matched slices cover every K.
- Displayed formulas are first matched to stored copies, which alone would be circular. They are then evaluated, and the tests alter paper and copy together to confirm that the evaluation catches errors.
- Both programs use the paper's own form of the code, so they cannot detect a misquoted source.
- The preparation gates of Sec. 2 and imperfect actions are not tested.
- The paper's numbers are exact, so rounding does not affect them.

## 5. Confidence

| Claim | Probability | Reason |
|---|---|---|
| 1, E preserves inner products | 0.99 | Direct count of disjoint addresses |
| 2, Lemma 1 | 0.99 | All nine AB cases checked |
| 3, one share is not enough | 0.99 | One-step support argument |
| 4, eq. (5) | 0.99 | Follows from the definition |
| 5 and 6, eq. (8) and Theorem 1 | 0.99 | Two derivations and a worked trial agree |
| 7, Theorem 2 | 0.99 | Slice matching and the Fourier form agree |
| 8, eq. (12) | 0.99 | Substitution and all nine table entries agree |
| 9, the reading does not prove a step | 0.99 | Explicit counterexample |
| 10, the model as an exact description of hardware | Below 0.01 | Real operations have errors. This limits application, not the theorems. |
| 11, the account of earlier work | 0.85 | Nothing supplied conflicts with it, but I had no source to check |
| 12, "knowing" in the stated sense | 0.97 | Follows from Theorem 1 once the definition is accepted |

I define the overall assessment as: claims 1 to 9 are correct as stated under the hypotheses in section 2. **Probability 0.98.** The remaining risk is a misreading or arithmetic slip shared by my separate derivations. I know of no weak step.

Separately, I give 0.9 that the verification package passes when run as described. I traced its formula matching and inline-expression counts against `main.tex` and found no mismatch, but I ran nothing.

## 6. What would change my mind
Evidence that would lower my assessment:
- A single map H_p that ignores the third share, satisfies eq. (3) for every v and differs from Table 1 at any address.
- A sequence K and outcome y for which eq. (10) differs between two actors at v = f.
- An address at which the gates in eq. (9) do not give (m, b, j).
- Cited equations that define a different code, or that lack the pair operators attributed to them. This would change claim 11, not the theorems.

Evidence that would raise it:
- A stated limit on what the technician may do before the step, with a comparison to storing the input.
- A version of Theorem 1 that also detects a missed step, for example one built on the two-share gate in section 4.
- An error analysis or laboratory data, which could support a rated engineering verdict.
- A complete run record whose file hashes match the supplied sources.

## 7. Not checked
- **Code execution.** I ran nothing, and no output was supplied. `README.md`, `LICENSE`, `SHA256SUMS`, the style file and the logo were also missing. `reproduce.py` first checks the whole file inventory against `SHA256SUMS`, so it could not run from these exhibits alone. A full run with its `summary.json` would settle this.
- **The typeset paper.** I saw only the LaTeX source. The PDF would show whether layout, numbering and links are right.
- **The film and any interactive page.** I saw only the captions and transcript. `model.js` can serve a web page, but none was supplied. Viewing both would settle picture, sound, timing and interaction.
- **The references.** I opened none, so the bibliographic details, equation numbers, links and attributed content are unconfirmed. Reading the five sources would settle this.
- **Originality.** The paper claims no priority for its ingredients. Whether the combined construction has appeared before needs a literature search.
- **Physical performance.** Nothing supplied shows how closely real three-level systems meet the assumptions. A noise model or an experiment would settle this.