# Referee report
## 1. Verdict
Theory / Claims Verdict: ACCEPT
Engineering Utility Verdict: N/A (pure theory)

Theorem 1 says that a reader which writes n contacts with the exact law and returns r untouched copies needs n+r copies and no fewer. I rebuilt the circuit, the lower bound and Theorem 2 by hand and found all three correct at their stated scope. That scope is narrow: the contact rule is assumed, the reader learns about the source only through identical copies, and no error is allowed. The strongest concern is how much rests on zero error, because a reader that only had to handle the two inputs used in the proof could write 100 contacts and return 10 copies from 40 copies rather than 110, with trace-distance error below 5×10⁻⁷. The companion film also presents one example's probabilities as if they held for any unknown state. For practical use, the bound can rule out claims of exact output from fewer copies, but the exhibits offer no error tolerance, physical realisation or safety claim to assess.

## 2. Claims
Here § means a section of the paper, and equation numbers follow the order of the LaTeX source. Labels such as 4(b) point to the full argument in section 4 of this report.

| # | Claim | Location | Support and assessment | Class | Necessary hypotheses and scope |
|---|---|---|---|---|---|
| 1 | A copy is the unit vector u_H, and contact ij applies the gate L_ij to the rows. | §2, (1)–(3), (5) | Stipulated and tagged "Assumed". The rule is coherent, 4(a). | ASSUMED | H has two columns and rank two; d is finite. |
| 2 | u_UH = (U⊗U)u_H, so the word law is normalised. | §2, (4)–(5) | Minors are bilinear in their two rows, and D_H = det(H†H) is unchanged by U. Each conditional law is therefore the squared coordinates of a unit vector, 4(a). | PROVED | U unitary; any d ≥ 2. |
| 3 | All source information arrives as m copies, and one fixed linear isometry gives the exact law and exact return. | §3, (6) | Stipulated. It covers every quantum channel with exact output, because a returned pure state cannot be correlated with anything else. | ASSUMED | Zero error, no discarded trials, no description of the source. |
| 4 | n+r copies suffice, and the writing can be undone coherently. | §3, Theorem 1 | Induction over prefixes using controlled unitaries and swaps, 4(c). | PROVED | The undo needs every label still coherent and uncopied. |
| 5 | Fewer than n+r copies cannot work. | §4, (8)–(10) | The input overlap c^m cannot exceed c^(n+r), with 0 < c < 1, 4(b). | PROVED | d ≥ 3; exact law and return for both inputs in (8). |
| 6 | A reader that returns every copy cannot keep a word with the correct law. | Abstract; §4 | Put r = m in claim 5, which gives n = 0. | PROVED | As claim 5. A word with the wrong law is not excluded. |
| 7 | For n = 100 and r = 10 the minimum is 110, and 109 misses by √2. | §4; film 0:54; results.json | Substitution in claim 5: c^109/c^110 = 1/c = √2. | PROVED | Zero error only; see P1.1. |
| 8 | For G, the word 01,12,21 has amplitude 1/16 and probability 1/256. | §5; results.json; register.csv | Recomputed by hand, 4(e). | PROVED | The source G in (8) only. |
| 9 | If a linear T on n+r copies gives outputs y_H with ‖y_H‖² = P_H(w) for every complex H, then ⟨y_H,y_G⟩ = conj(a_H(w))·a_G(w)·⟨u_H,u_G⟩^r. | §6, Theorem 2, (11) | A polynomial identity extended from the real line to z = i, 4(d). | PROVED | T complex-linear; every complex rank-two H; the full output sector of w. |
| 10 | One isometry J_w sends r copies of u_H to y_H/a_H(w). For r = 0 the output is a fixed vector times a_H(w). | §7, (12) | Equal Gram matrices give equal norms for all finite combinations, so the map is well defined and norm-preserving. | PROVED | Division needs P_H(w) > 0; applies before anything is discarded. |
| 11 | The work relates to the cited results as §9 describes. | §9 | Reads plausibly, but no cited paper was supplied. | ARGUED | Needs checking against the cited theorems. |
| 12 | The copy count is a "physical price" of a "history" in "Exchange Physics". | Title; abstract; §1 | No source, named system or measurement connects the assumed rule to nature. | IDENTIFIED | Needs a physical system that obeys the contact rule. |

## 3. Problems

**P0.** None found.

**P1.1. The 110-copy example does not warn that it holds only at zero error.**
- *Kind:* limitation of the result. Theorem 1 itself is correct.
- *Location:* §4, the paragraph beginning "For n=100 and r=10"; §8, "An approximate distribution … also changes the problem".
- *Evidence:* For the printed pair, 109 copies have overlap 2^−54.5 ≈ 3.9×10⁻¹⁷, and the permitted output overlap is 2^−55 ≈ 2.8×10⁻¹⁷. The two inputs are almost perfectly distinguishable long before that. At 40 copies their overlap is 2^−20. Rotating the two ideal outputs towards each other by about 4.8×10⁻⁷ radians each gives them that overlap. An isometry therefore exists that handles both inputs with trace-distance error below 5×10⁻⁷.
- *Consequence:* "Exceed … by a factor √2" reads as a working margin. The printed proof puts no useful floor under the copy count of a slightly imperfect reader, so 110 cannot serve as a laboratory budget.
- *Remedy:* State the zero-error condition beside the number. A quantitative version is also within reach:
  - The preparation with rows (1,0), (0,c), (0,√(1−c²)) has overlap c with H and affinity c^n for every 0 < c < 1.
  - Suppose the output is within trace distance ε of the exact one for both inputs. The triangle inequality for arccos F, with F the root fidelity, gives 2·arccos(1−ε) ≥ arccos(c^(n+r)) − arccos(c^m).
  - At c = 109/110 and m = 109 this forces ε of at least about 1.6×10⁻⁶.
  - At m = 55 the best c forces only about 0.95%, so the price of an approximate reader stays open.

**P1.2. The film states one example's probabilities as if they held for any unknown state.**
- *Kind:* error of scope in the companion captions.
- *Location:* history.vtt cues at 0:04, 0:14, 0:19 and 0:25; transcript.txt at the same times.
- *Evidence:* The film introduces "one unknown state" with no description. It then says contact 12 "had zero chance" before 01 and 1 in 8 after it, and shows 1/4, 1/32 and 1/256. Those values belong to G in (8). For H in (8), 01 has probability 1/2 and 12 never occurs. For rows (0,0), (1,0), (0,1), contact 12 has probability 1/2 at the very first step. §1 of the paper says "in the example below", but the film has no such qualifier.
- *Consequence:* Someone who sees only the film learns a false general rule.
- *Remedy:* Change the 0:14 caption to, for example, "In this example, contact 12 had zero chance before 01", and label the register as an example source.

**P2.1. "Physical" and "Exchange Physics" have no supporting source.**
- *Kind:* unsupported identification.
- *Location:* title; first line of the abstract; §1, "In the Exchange Physics model studied here".
- *Evidence:* The contact rule is tagged "Assumed". No reference defines Exchange Physics, and no system is named that obeys the rule.
- *Consequence:* The theorems stand for the stipulated model, but the title suggests a finding about nature. §10 does disclaim energy, supply and experience.
- *Remedy:* Cite or define the model, and say in the abstract that the contact rule is assumed.

**P2.2. Two sentences are looser than the proofs.**
- *Kind:* imprecise wording.
- *Location:* §8, "a promise covering only selected preparations also changes the problem"; §10, "There are two possible uses".
- *Evidence:* The lower bound uses only the two inputs in (8), so a reader promised one of those two still needs n+r copies. In §10, a third use exists: read the first n−k labels, reverse the last k steps and recover k copies.
- *Consequence:* The first sentence suggests that a promise always lowers the price. The second hides the intermediate trade that Theorem 1 prices.
- *Remedy:* Write "may lower the price, though not for the pair in (8)" and "two extreme uses".

**P2.3. The code checks the worked example, not the theorems.**
- *Kind:* limitation of the supplied verification.
- *Location:* model.py, `budget` and `calculate`; independent.py, last assertion; check_paper.py; test_paper.py.
- *Evidence:* `budget(n,r)` returns n+r, so `"minimum": 110` and `"shortcut_allowed": false` restate Theorem 1. The cross-check in independent.py searches for s^m ≤ s^110, which already assumes the affinity. The enumeration covers two real three-row sources at n = 3. check_paper.py matches strings, a few exact values and a hash. Nothing tests (11), the returned copies or the undo.
- *Consequence:* Passing tests would support the §5 numbers and the n = 3 case of (9) only.
- *Remedy:* Rename the field to show that it is the theorem's value. Add tests of (11) and of the circuit inverse on random complex preparations with d = 3 and 4.

**P2.4. Symbols change meaning.**
- *Kind:* presentation.
- *Location:* (6) against Theorem 2; also §§2, 4 and 6.
- *Evidence:* In (6), y_H(w) is what remains after the returned copies are factored out, and r counts those copies. In Theorem 2, y_H is the whole sector and r counts surplus inputs. In addition, c is both a contact and an overlap, d is both a row count and a minor, and A and B are reused as matrices.
- *Consequence:* Putting the y_H(w) of (6) into (11) introduces a false factor ⟨u_H,u_G⟩^r.
- *Remedy:* Give the sector vector and the surplus count their own letters.

**P2.5. The table, drawing and tags need labels.**
- *Kind:* preference.
- *Location:* §5; tags throughout; transcript.txt.
- *Evidence:* The table and drawing have no number or caption, and the dashed line is unexplained. The circle for an intact copy contains the same dot that marks a blank slot. The tags "Assumed", "Calculated" and "Model input / derived bound" are never defined. The transcript calls used lenses amber at 0:14–0:25 and gold at 0:30, while gold is also the ray.
- *Consequence:* Readers must infer the key.
- *Remedy:* Add captions, a one-line key and a definition of the tags.

**P2.6. Three optional additions.**
- *Kind:* preference.
- *Location:* §§4, 6 and 9.
- At n = 0, (10) reads c^m ≤ c^r, the familiar overlap argument against copying. §9 could say so.
- Theorem 2 also holds at n = 0, so "n > 0" is unnecessary.
- One word already forces the price.
  - Suppose r copies come back with one possible word w, correct for every complex H, from m < n+r copies. Write y_H for what remains after those copies are factored out.
  - The method of Theorem 2 then gives ⟨u_H,u_G⟩^(n+r−m)·⟨y_H,y_G⟩ = conj(a_H(w))·a_G(w) at nonzero overlap.
  - For w = 01 repeated, take minors (s,s,0) and (cos φ, −sin φ, 0) with φ→π/4. The overlap tends to zero while both amplitudes approach 2^−n. This is impossible because ⟨y_H,y_G⟩ is bounded.

## 4. What is solid

**(a) The contact rule is coherent.** The block in (3) times its adjoint is s²·diag(2,2) = I, and its determinant is s²(1−i²) = 1. Each minor is bilinear in its rows, so A_ij(UH) = Σ U_ik U_jl A_kl(H). Since det(H†U†UH) = D_H, this is (4). Each unordered pair contributes 2s² = 1 times its squared normalised minor, so the ordered probabilities sum to one.

**(b) The lower bound holds.**
- *Overlap.* The minors (A01, A02, A12) are (1,0,0) for H and (s,s,0) for G, with D = 1 for both. So u_H has entries ±s on 01 and 10, and u_G has entries ±1/2 on 01, 10, 02 and 20. The overlap is 2·s·(1/2) = s = c.
- *Common words.* The gates for 01 and 10 are the same matrix. It fixes A01 and mixes A02 only with A12, and both of those are zero for H. H can therefore produce only the letters 01 and 10. That leaves 2^n common words, with probability 2^−n under H and 4^−n under G.
- *Conclusion.* The sum of √(P_H P_G) is 2^n·2^(−3n/2) = 2^(−n/2) = c^n. An isometry keeps the input overlap c^m, and the output overlap is at most c^r·c^n, so m ≥ n+r. The paper's circuit meets this with equality.
- *Counterexamples tried.* Collective operations, ancillas and discarded environments all fit inside the isometry, so they do not help. Orthogonal inputs, discarded trials and two-row preparations (which need no copies at all) do escape the bound. The hypotheses exclude each of them.

**(c) The construction holds.** After t−1 steps the registers hold the sum of a_H(v)|v⟩ over prefixes v, and copies t onward are untouched. In the sector of v, apply U⊗U with that prefix's U. By (4), copy t becomes u_UH, and the swap writes it into register t. The amplitude of v followed by contact c is a_H(v)·u_UH(c), which is (5). Each step is a block-diagonal unitary followed by a swap, so it can be inverted, and no step depends on H.

**(d) Theorem 2 holds.**
- *Proof rebuilt.* Put b_H = √D_H·u_H, whose entries are s times the minors. Then Y_H = T b_H^⊗(n+r) and Z_H = q_H b_H^⊗r are polynomials in the entries of H. Their norms agree for every H, and both vanish at rank below two. With A = (H+G)/2 and B = i(H−G)/2, the matrix A+zB equals G at z = i, and A+z̄B equals H. The difference of the two inner products is a polynomial in z that vanishes for real z, so it vanishes at z = i. Dividing by (D_H D_G)^((n+r)/2) gives (11).
- *Strongest counterexample tried.* I dropped the word "complex". Take d = 3, n = r = 1, w = 01 and real preparations with normalised minors (x,y,z). Let T(p⊗q) = √2·p(01)·(q(01), q(02)+i·q(12)).
  - The output is s·x·(x, y+iz), with squared norm x²/2 = P_H(01) for every real H.
  - For minors (s,s,0) and (s,0,s) the inner product is 1/8 + i/8, but (11) predicts 1/8.
  - This T fails the norm condition on complex inputs, so Theorem 2 survives. The hypothesis cannot be weakened to real preparations, and both sources used in the code are real.

**(e) The worked path is right for G.** The normalised minors start at (s,s,0). Contact 01 has pulse s·s = 1/2 and probability 1/4. Its gate sends d12 to s(0+i·s) = i/2. Contact 12 then has pulse i·s/2 and probability 1/8. Its gate leaves d12 fixed, so contact 21 has pulse −i·s/2 and probability 1/8. The product is (1/2)(s²/4) = 1/16, and the word probability is 1/256. This matches the paper, results.json, register.csv and the transcript.

**(f) The example code is sound on reading.** `Z.__mul__` is correct multiplication in Q(√2, i), and `pulse` and `turn` implement (2) and (3). independent.py reaches the amplitudes through (4) rather than row updates, so its comparison over 9³ = 729 words per source is not circular.

## 5. Confidence
Each number is my credence that the claim is correct at the scope given in section 2, unless the reason says otherwise.

| Claim | Probability | Reason |
|---|---|---|
| 1 | 0.99 | That the rule is coherent. I give no probability that it describes nature, because nothing supplied bears on that. |
| 2 | 0.99 | Short determinant identity, checked. |
| 3 | 0.97 | That (6) captures exact output in full quantum generality. The factorisation argument is standard. |
| 4 | 0.99 | Induction rebuilt; no step uses H. |
| 5 | 0.99 | Every factor recomputed, and the circuit meets the bound with equality. |
| 6 | 0.99 | Immediate from claim 5. |
| 7 | 0.99 | Arithmetic from claim 5. |
| 8 | 0.99 | The hand calculation agrees with every supplied listing. |
| 9 | 0.98 | Proof rebuilt, including singular matrices. My counterexample works only when the complex hypothesis is dropped. |
| 10 | 0.98 | Follows directly from claim 9. |
| 11 | 0.80 | Plausible wording; sources not seen. |
| 12 | 0.05 | That the exhibits establish it. No bridge is supplied. |

**Overall assessment:** both theorems are correct as stated, and the manuscript needs changes of scope and presentation only. Probability 0.96. The remaining doubt is mainly an undetected slip in my own hand checks.

## 6. What would change my mind

**Against the paper**
- An isometry satisfying (6) for both inputs in (8) with m < n+r would overturn Theorem 1.
- A complex-linear T that meets the norm condition for every complex H but violates (11) would overturn Theorem 2.
- An earlier paper stating the n+r price for an adaptive law would reduce the novelty, though not the truth, of the result.

**In favour of the paper**
- A machine-checked proof, or numerical tests of (11) and of the undo on random complex preparations, would raise my confidence in claims 4, 9 and 10.
- A lower bound on copies as a function of allowed error would remove my strongest concern and could change the engineering verdict.
- A source defining Exchange Physics, with a system whose measured contact probabilities follow (5), would support claim 12.

## 7. Not checked
- **Execution.** I ran no script. The test results, the hash seal, `max_absolute_error` and the SHA256SUMS file (not supplied) are unconfirmed. The test file appears here as test_paper.py, but reproduce.py expects tests/test_paper.py, so the package layout is also unconfirmed. Running reproduce.py with the stated interpreter and comparing outputs would settle this.
- **Typesetting and links.** I read the LaTeX but did not compile it, and no PDF was supplied. A clean build and a link check would resolve layout, fonts, logo and links.
- **Literature.** I did not compare the cited theorems, equation numbers or descriptions with their sources, and I cannot judge novelty. The ten references and a literature search would be needed.
- **Film.** I saw only the captions and transcript. Pictures, timing and legibility need a viewing.
- **My own numbers.** The error floors in P1.1, the strengthening in P2.6 and the counterexample in 4(d) are hand calculations. A short numerical check would confirm them.