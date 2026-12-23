# Referee Report: Radiation Entropy and Message Recovery

## 1. Verdicts and summary

Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: N/A (pure theory)

The manuscript's results are correct as stated. I rederived both propositions, the theorem and the worked examples, and found no P0 or P1 defect. The central claim holds. Two explicit finite processes give the same radiation entropy after every arrival, for every pure product input, yet one delivers the whole message and the other delivers none of it.

The claims are already confined to the model, so they need no narrowing. The engineering verdict is N/A because the paper proposes no device or software component. Its code illustrates the proofs.

This report was prepared by Claude, an AI model, from the supplied text alone. I executed no code, typeset nothing and consulted none of the cited works. All checks below were done by hand.

## 2. Submission, scope and missing input

**Title.** *Radiation Entropy and Message Recovery*, Jonathan Washburn, Recognition Physics Research Institute, preprint dated 23 December 2026.

**Abstract.** It makes four claims, each with a matching argument in the text:
- Two exchange processes share one entropy curve for every pure product input (Theorem 2).
- One transfers the entire message, including correlations with a reference, and the other hides it (Proposition 1, Theorem 2).
- A third example empties the emitting modes but loses phase information (Section 4).
- For independent, unencoded transfers, a residual probability controls recovery (Section 5, Proposition 3).

**Section 1.** It poses the question with two qubits and four outputs, with entropies 0, 1, 2, 1, 0 bits for a pure product input. It acknowledges that the limits of such curves are already known. It does not identify the emitter with a black hole.

**Figures and table.** Judged from their source, all four agree with the text:
- Figure 1 plots the five entropies.
- Figure 2 is a schematic of the two contacts, with final amplitude 1/√2 on each path.
- Table 1 gives entropies for two arrival orders and for a Bell input.
- Figure 3 gives mutual information of 4 bits for transfer and 0 for the hidden process.

**Missing input.** None of these gaps affects the mathematical verdict:
- `SHA256SUMS` is absent. `reproduce.py` stops without it.
- The three companion manuscripts are separate submissions, but `check_paper.py` reads all four TeX files. Its comparison cannot run on this manuscript alone.
- No generated CSV files, `RESULTS.sha256` or run log were supplied.
- The `referee/` directory linked from the README was not supplied.
- No typeset PDF or `recognitionphysics-paper.sty` was supplied. The TeX has a fallback for the style file.
- The cited *Exchange Physics* preprint was not supplied. The proofs do not depend on it, because Section 2 defines the contact explicitly.

## 3. What is established, and under which hypotheses

| Result | Location | Hypotheses | Finding |
| --- | --- | --- | --- |
| Exact recovery of any input, including correlations with a reference | Proposition 1 | Same known angles on both rails, complete second transfer, ports initially empty, coherent access, no record elsewhere | Correct; a balanced split is not needed |
| After k arrivals, 2^q equal eigenvalues with q = min(k, 2n − k) | Theorem 2 | Pure product input, balanced first contact, all early ports before all late ports | Correct |
| A second process gives the same spectra and sends no information | Theorem 2 | As above, plus a memory the collector cannot reach | Correct |
| Normalized entropy within 1/n of 2 min(x, 1 − x) | Section 3 | As for Theorem 2 | Correct |
| Entropy formula for correlated packets | Section 3.1 | Pure input, balanced first contact, each early port before its partner | Correct; also holds for mixed inputs |
| I(R:O) equals 2n for transfer and 0 for the hidden process | Section 4 | Each input qubit maximally entangled with a reference, all radiation collected | Correct |
| Empty emitting modes do not guarantee recovery | Section 4 | Hidden control applies the identity or Z with equal weight | Correct |
| Partial transfer is an erasure channel with r = ∏(1 − t_j) | Section 5 | Fresh empty ports, no return, same known contacts on both rails, no hidden record | Correct |
| Uniform recovery is possible exactly when n·r_n → 0 | Proposition 3 | Independent packets, equal residuals, no encoding, worst-case error, n → ∞ | Correct |

## 4. Independent derivations

**Transfer and decoding (Proposition 1).** On (interior, early, late), an occupied rail evolves as (1, 0, 0) → (c, s, 0) → (0, s, c). Applying U(c,s)† to (late, early) = (c, s) gives (c² + s², −sc + cs) = (1, 0). Both rails end with the same empty modes, so nothing left behind depends on the message. This is what extends the result to superpositions and to a reference.

**Entropy at each cut (Theorem 2).** On (early, late), a split packet in state ψ is s|ψ⟩|v⟩ + c|v⟩|ψ⟩, which is already a Schmidt decomposition.
- Its entropy is the binary entropy of s², which is one bit only for a balanced split.
- Completed and untouched packets contribute nothing, so the entropy counts split packets.
- Operations on modes that have not arrived cannot change the collected state, so the timing of the second pass is irrelevant.
- The scaling bound follows because rounding shifts the argument of a slope-one function by less than one.

**The hidden process (Theorem 2).** The proof invokes a swap, while the abstract calls both constructions exchange processes. I checked that the manuscript's own contact suffices. Start the memory in |0⟩ and apply U(0,1) between input and memory on each rail. An input α|0⟩ + β|1⟩ leaves the emitter in |0⟩ and the memory in α|0⟩ − β|1⟩. The emitter then holds a fixed preparation uncorrelated with the message. This step uses the stated rule that a doubly occupied pair is unchanged.

**Correlated packets (Section 3.1).** Each subset X of split packets found outside has probability 2^(−|D|). Orthogonal vacuum patterns mark it on both sides of the cut. The radiation is therefore a direct sum of reduced inputs on C ∪ X, which gives the stated formula. For a pure input, the same formula applied to the uncollected modes gives an equal value, as purity requires. A Bell pair gives 0, 3/2, 5/2, 3/2, 0.

**Reference test and phase loss (Section 4).** The entropies of R, O and RO are (n, n, 0) for transfer and (n, 0, n) for the hidden process, giving 2n and 0. Averaging with Z removes off-diagonal elements, so both equal superpositions become maximally mixed.

**Residual amplitude (Section 5).** The outgoing weight Σ_j t_j ∏_{i<j}(1 − t_i) telescopes to 1 − r. Tracing the interior leaves (1 − r)ρ ⊕ r|v⟩⟨v|, an erasure channel flagged by the vacuum.

**Block recovery (Proposition 3).**
- *Upper bound.* With probability 1 − L nothing is lost and decoding is exact. Otherwise the trace distance is at most one.
- *Lower bound.* The best average error on random basis strings is exactly 1 − (1 − r/2)^n, which is at least L/2.
- *Single packet.* The optimal worst-case error is r/2 without a reference and 3r/4 with one. Both lie within the stated interval from L/2 to L.
- *Equivalence.* The bounds n·r/(1 + n·r) ≤ L ≤ n·r are correct and give the stated equivalence.

**Contact sequence (after Proposition 3).** The factors (j+1)(j+3)/(j+2)² telescope to (k+2)/(2(k+1)), which tends to 1/2.

## 5. Counterexamples, hidden assumptions and physical identification

- **Product inputs are essential.** On a Bell input the interior entropies are 3/2, 5/2, 3/2 for transfer and 1, 2, 1 for the hidden process. The manuscript says this and restricts its claim accordingly.
- **The main claim has a stronger form.** Transfer m packets and hide the other n − m. Product inputs still give the same spectra, while I(R:O) = 2m. The curve is therefore compatible with every even value from 0 to 2n. This is a remark, not a requested change.
- **Independence is essential in Proposition 3.** The shared-flag example is valid: L = 1/n vanishes while n·r_n = 1.
- **I found no circularity.** The falling half of the curve follows from the chosen complete second transfer and arrival order. The manuscript labels both as assumptions.
- **The two processes use different resources.** The hidden process starts with n extra excitations and leaves n in the memory. The claim concerns only what the radiation reveals, so it is unaffected.
- **No unsupported physical identification is made.** "Evaporation" names a finite model. Section 6 lists the contact fractions, hidden records, energy source and mode access as things a gravitational calculation must still justify. The manuscript uses no data and makes no empirical claim.
- **The Section 6 test is sound for exact restoration, but an approximate version needs care.** Suppose a process delivers every basis string except b\*, which it sends as another string b₁ while a hidden memory records the change. With d = 2^n, the maximally entangled test has fidelity (1 − 1/d)², which tends to one. Yet b\* and b₁ produce the same radiation, so every decoder has error at least 1/2 on one of them. The manuscript states no approximate version, so this is a limit on use and not an error.

## 6. Audit of the calculation sources

The relevant code is the radiation part of `examples.py`, `check_radiation` with its shared helpers in `check_paper.py`, and the matching tests. `angles.py` supplies only the `require` helper to these functions, although `calculate()` runs all four papers' calculations together. I did not audit code belonging to the other submissions.

| Source | Result of hand check | Limit |
| --- | --- | --- |
| `outputs`, `spectrum`, `entropy` | The method is valid: a constant block of m × l entries out of N terms has one squared Schmidt coefficient, ml/N. It reproduces all 15 entries of Table 1 and the points of Figure 1. | Only basis inputs 01 and 00 and a Bell pair are tried. The function sees supports, not amplitudes, so equal positive weights are the caller's responsibility. They hold here. |
| `bell_cut` | Gives 0, 3/2, 5/2, 3/2, 0 by the Section 3.1 formula, a separate route to the same row. | Bell pair only |
| `temporal` in `radiation` | The matrix is orthonormal. Its first column is the actual vector of path amplitudes, so the balanced decoder identity is included. | Not applied to rail states or to a reference |
| `mi` in `radiation` | Gives 4 and 0, matching Figure 3. | The three entropies are entered from the analytical argument, not simulated. The README discloses this. |
| `dephase` | Both phase states become maximally mixed. | None affecting the claim |
| `survival`, `tails` | r runs from 3/4 at k = 1 to 5/9 at k = 8, and both bounds on L hold. | k·r exceeds 1 for k ≥ 2, so the upper bound is automatic there. The regime n·r_n → 0 is not sampled. |
| `check_radiation` | The expected strings for Figure 1, Table 1 and Figure 3 are present in the supplied TeX. | Figure 2 and the Section 5 formulas are protected only by the file digest. |

I also applied the `spectrum` method by hand to the superposed product input (|0⟩ + |1⟩)|0⟩/√2, which the package does not test. It gives the spectra required by Theorem 2 at all five cuts.

**Error analysis.** Every quantity in these functions is an integer or an exact rational. There is no floating point, truncation, sampling or fitting, so there is no numerical error to bound. `entropy` rejects any spectrum whose entries are not reciprocals of powers of two, so it cannot silently return an approximation.

**What inspection cannot settle.** I cannot confirm the following:
- the SHA-256 digests
- that the package runs to completion
- the contents of the CSV files
- the rendered figures
- the external links and citations

A matching digest would show only that the text is unchanged, as the README acknowledges.

## 7. Findings and blocking status

P0 means a release-blocking defect. P1 means a significant lesser concern.

- **P0:** none.
- **P1:** none.
- **Confirmed errors:** none.
- **Open questions bearing on a claim:** none.

The following suggestions are optional. They concern wording or test coverage, and none changes a result.

1. **Figure 1 caption.** "The two protocols below give identical entropy at every cut" should add "for pure product inputs". The preceding paragraph supplies the condition, but the caption read alone conflicts with the Bell input discussed in Section 3.1.
2. **Section 6, final paragraph.** Say that exact restoration is meant, or explain how an approximate result converts to a uniform error. The general conversion can cost a factor of up to 2^n.
3. **Theorem 2, proof of the second process.** One sentence could note that U(0,1) on each rail performs the swap, up to a sign on the memory. This would directly support the abstract's phrase "exchange processes".
4. **`loss` table in `radiation()`.** Add rows with n·r_n below one, such as r = 1/n², so that both bounds are exercised in the regime Proposition 3 addresses.
5. **Product-input check in `radiation()`.** Add a superposed product input such as `outputs([(0,0),(1,0)])`, which the existing method already handles.

No blocking objection remains.