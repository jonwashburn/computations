# Referee report: "Radiation Entropy and Message Recovery"

Manuscript by Jonathan Washburn, preprint dated 23 December 2026, with the relevant parts of the shared companion package.

## 1. Verdict

Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: N/A (pure theory)

I found no error in any stated result. There are no P0 or P1 findings, and no blocking objection remains. Section 6 lists six minor points, none of which changes a theorem, number or figure.

The manuscript builds a finite model in which two processes give a collector the same entropy curve for every pure product input. One process delivers the whole message and the other delivers none of it. The manuscript then shows how much residual amplitude can stay behind before recovery fails.

These results are proved under the stated assumptions. Nothing is established about real black holes, and the manuscript does not claim otherwise. The ingredients are standard, and the manuscript itself calls the logical point familiar. Its contribution is an explicit example that can be checked completely.

The engineering line is N/A because no device is proposed and the code only checks finite cases of the mathematics.

**Basis.** This report was prepared by Claude, an AI model, from the supplied text alone. I ran no code and consulted no outside sources. "MS §" refers to sections of the manuscript.

## 2. What is established, and under which hypotheses

These assumptions are common to all results (MS §2, marked [Assumed]):
- Packets are distinguishable, and each qubit is one excitation on one of two rails.
- Blank ports start in vacuum, and both rails use the same known contacts.
- The collector has coherent access to everything it has received.
- In the transfer process, no other system holds a record of the rail.

Each result below is proved in the manuscript and confirmed in Section 3.

| Result | Location | Further hypotheses |
|---|---|---|
| Exact recovery of the input and its correlations with any reference | Proposition 1 | Complete second contact; all 2n ports collected |
| Spectrum is 2^q copies of 2^−q, with q = min(k, 2n − k) | Theorem 2 | Pure product input; balanced first contact; complete second contact; all early ports before any late port |
| A second process has the same spectrum at every cut and sends no message | Theorem 2 | Pure product input; stored preparation pure with one excitation per packet (see 6.1) |
| Normalized curve lies within 1/n of 2 min(x, 1 − x) | After Theorem 2 | As for Theorem 2 |
| Entropy formula for entangled inputs; Bell values 3/2, 5/2, 3/2 | MS §3.1, Table 1 | Balanced first contact; complete second contact |
| I(R:O) = 2n for transfer, 0 for the hidden message | MS §4, Figure 3 | Each input qubit maximally entangled with the reference |
| An empty interior does not guarantee recovery | MS §4 | Hidden control traced out |
| One packet is recoverable exactly when r = 0; n packets exactly when n r_n → 0 | MS §5, Proposition 3 | Fresh empty ports; no return; inaccessible interior; no encoding. For n packets: independent, equal residuals, worst-case error over all inputs |

## 3. Independent derivations

### 3.1 Transfer map and decoder (Proposition 1)

On one rail, the amplitudes on (interior, early, late) go from (1, 0, 0) to (c, s, 0) and then to (0, s, c). This gives equation (1).

On the ordered ports (late, early) the emitted wave is (c, s). The decoder U(c,s)† has rows (c, s) and (−s, c), so it returns (c² + s², 0) = (1, 0). The same operation acts on both rails, so it never learns the rail value. Linearity over input strings then carries along any reference. The result holds for every first angle, not only the balanced one.

### 3.2 Product-input spectrum (Theorem 2, first part)

A split packet prepared in |ψ⟩ is in the state (|ψ⟩|v⟩ + |v⟩|ψ⟩)/√2. The first factor is the early port. The second is the interior before the second pass and the late port after it.

Since ψ is orthogonal to v, this is already a Schmidt decomposition with weights 1/2 and 1/2. Untouched and completed packets contribute no entropy. There are k split packets for k ≤ n and 2n − k for k ≥ n, which gives the stated spectrum.

The rounding bound holds because min(t, 2n − t) changes by at most the change in t, and |k − 2nx| < 1.

### 3.3 The process that hides the message (Theorem 2, second part)

The abstract calls this an exchange process, while the proof says only "swap". It does lie within the model. One complete transfer, U(0,1), moves the input into a blank memory. A second moves a stored preparation into the vacated interior. Each acts on an empty port, as MS §2 specifies, and the radiation then depends only on the stored preparation.

Two further checks support the paper's either/or:
- **One qubit.** Suppose every pure input gives pure final radiation. Then the images of |0⟩ and |1⟩ must share either their radiation factor or their hidden factor, since otherwise some superposition would be entangled. In the first case the channel is constant, and in the second it is an isometry. No third possibility exists.
- **Several qubits.** Transferring m qubits and hiding the rest leaves the product-input curve unchanged and gives I(R:O) = 2m. The same curve is therefore compatible with every even value from 0 to 2n.

### 3.4 Entangled inputs (MS §3.1)

Let X ⊆ D label the branch in which exactly the packets in X have their excitation outside. Every branch has weight 2^−|D|. Two different branches disagree about whether some packet in D is inside, so tracing the inside removes all cross terms. The branches are also orthogonal outside, so the state is a direct sum and the displayed formula follows. Purity of the input is never used, so the formula also holds for mixed inputs.

For the Bell pair I obtained the Table 1 values in two ways, and they agree.

| Arrivals | Formula | Spectrum from the eight basis terms | Entropy |
|---|---|---|---|
| 1 | 1 + (0 + 1)/2 | 1/2, 1/4, 1/4 | 3/2 |
| 2 | 2 + (0 + 1 + 1 + 0)/4 | 1/4, 1/4, and four of 1/8 | 5/2 |
| 3 | 1 + (1 + 0)/2 | 1/2, 1/4, 1/4 | 3/2 |

### 3.5 Reference test and dephasing (MS §4)

- **Transfer:** S(R) = n, S(O) = n and S(RO) = 0, so I(R:O) = 2n.
- **Hidden message:** S(R) = n, S(O) = 0 and S(RO) = n, so I(R:O) = 0.
- **Dephasing:** averaging ρ and ZρZ removes the off-diagonal terms, so |+⟩ and |−⟩ both become maximally mixed. The rail populations do not change, which is why an excitation count misses the loss.

### 3.6 Residual amplitude and the block criterion (MS §5, Proposition 3)

The sum Σ_j t_j ∏_{i<j}(1 − t_i) telescopes to 1 − r. Tracing the interior leaves (1 − r)ρ ⊕ r|v⟩⟨v|, because the interior is empty in one branch and occupied in the other. This is an erasure channel with a visible flag.

The manuscript places the best worst-case error between L/2 and L, where L = 1 − (1 − r)^n. Both bounds are valid, as is n r/(1 + n r) ≤ L ≤ n r. As a separate route, I computed the optimum with a reference exactly:

- **Lower bound.** Send n maximally entangled pairs. If m packets are erased, their reference partners are maximally mixed and uncorrelated with anything the decoder holds. The overlap of the decoded state with the target is then at most 4^−m. Averaging over independent erasures bounds the total overlap by (1 − 3r/4)^n. Since the target is pure, the trace distance is at least 1 − (1 − 3r/4)^n.
- **Attainment.** Replace each erased packet by a maximally mixed qubit. The resulting channel applies a nontrivial Pauli operator with probability 1 − (1 − 3r/4)^n, so no input has a larger error, with or without a reference.

The optimal error is therefore exactly 1 − (1 − 3r/4)^n. It lies between 3L/4 and L, inside the manuscript's interval, and it vanishes exactly when n r_n → 0. This confirms Proposition 3.

The two examples that follow the proposition are also correct:
- The product of (j+1)(j+3)/(j+2)² over j = 0, …, k−1 is (k+2)/(2(k+1)), which tends to 1/2.
- With one shared flag of probability 1/n, the per-packet loss gives n r_n = 1 while L = 1/n tends to zero. Independence is therefore a necessary hypothesis.

## 4. Attempts to break the claims

- **Entangled inputs.** Equality of the two curves fails outside product inputs. For a Bell pair the transfer gives 0, 3/2, 5/2, 3/2, 0, while the hidden-message process still gives 0, 1, 2, 1, 0. Theorem 2 is restricted to product inputs, so it stands, but the restriction is essential (see 6.2).
- **The third example.** The dephasing process does not share the curve for every product input, since |+⟩ ends with one bit of entropy. The manuscript does not claim that it does.
- **Encoding.** With a code across packets, a flagged erasure channel can be made reliable at a fixed r below 1/2, and the n r_n criterion would no longer apply. MS §5 excludes encoding explicitly.
- **Phase reference and double occupancy.** The decoder conserves excitation number on each rail. It needs only the relative phase between ports of the same packet, which is assumed. In the transfer process no mode pair ever holds two excitations, so the convention for that case has no effect.
- **Circularity.** Exact recovery relies on choosing a complete second transfer. The Figure 2 caption labels that choice as part of the model, and MS §5 works out what happens without it. The entropy curve is never used to infer recovery.
- **Physical identification.** I found no unsupported identification. MS §1 disclaims a geometric reading, MS §3 disclaims a physical time scale, and MS §6 lists the physics a gravitational application would have to supply.

## 5. Calculation audit

All calculations for this manuscript are in `radiation()` and its helper functions in `examples.py`.

| Manuscript item | What the code does | Assessment by inspection |
|---|---|---|
| Figure 1; Table 1, row 1 | Lists the four final basis terms and compares each cut with 2^q copies of 2^−q | Agrees |
| Same curve for the second process | Compares messages (0,1) and (0,0) | Agrees; the memory itself is not modelled |
| Table 1, row 2 | Repeats the calculation with each late port after its partner | Agrees |
| Table 1, row 3 | Repeats it for the eight Bell-pair terms | Agrees with both routes in 3.4 |
| Proposition 1 | Checks that the two-packet balanced rotation is orthogonal | Sufficient for that case, since its first column is the emitted wave |
| Figure 3 | Combines analytically entered entropies into 4 and 0 | Agrees; the README discloses the analytic input |
| r = (k+2)/(2(k+1)) and the bounds on L | Exact products for k = 1 to 8, with n = k | Agrees; n r ≥ 3/4 throughout, so the regime n r → 0 is not sampled |
| Dephasing | Evaluates x + (−x) = 0 | Tests nothing (see 6.4) |

The general statements rest on the proofs, not the code. These include arbitrary n, arbitrary product states, the subset formula and the error bounds in Proposition 3. The README does not claim otherwise.

**Method.** `spectrum` receives only the support of a state and assumes equal positive amplitudes. Under that assumption, a connected block filling a complete rectangle A × B is a product vector of weight |A||B|/N, where N is the number of basis terms. Different blocks share no row or column, so these weights are the Schmidt probabilities. The function rejects incomplete rectangles. The assumption holds here because every amplitude is a product of factors +1/√2.

**Numerical error.** There is none to propagate. Every quantity is an exact rational, and `entropy` accepts only reciprocal powers of two, so its logarithms are integers. No floating-point arithmetic, sampling or series truncation enters. The interval arithmetic in `angles.py` serves another submission and passes nothing to these tables.

**Transcription and tests.** `check_radiation` compares the Figure 1 coordinates, every cell of Table 1 and the Figure 3 values with computed results. Repeated values in the running text are guarded only by the file digest. I compared them by eye and they agree. As written, `test_rows` and `test_figure` should reject the altered table order and figure coordinate for the intended reasons.

**Coupling.** `calculate()` builds all fifteen tables before any file is written. A failure in another paper's section would therefore also stop this one. I did not audit those sections.

**Not verifiable by inspection:**
- whether the run completes and the tests pass
- the SHA-256 digest recorded for this manuscript
- items not supplied: `SHA256SUMS`, the CSV files, the other three TeX sources, the institute style file and the `referee/` folder
- the typeset output, the repository link and the content of the cited papers

## 6. Findings

**P0: none.**

**P1: none.**

The following minor points do not affect the verdict.

1. **Theorem 2, second paragraph of the proof (confirmed omission).** "A fixed product state" should read "a fixed pure product state with one excitation per packet". A maximally mixed memory would leave n bits of entropy in the final radiation, and a vacuum memory would give zero at every cut. MS §1 and the phrase "composition of isometries" make the intent clear. The theorem asserts existence, so it is unaffected.

2. **MS §3, "Entropy loses that distinction" (clarification).** This is true for the product inputs under discussion but not for all pure inputs, as the Bell comparison in Section 4 shows. A sentence beside Table 1 giving the second process's Bell-input values, 0, 1, 2, 1, 0, would show where the equality ends. No result is affected.

3. **MS §6, "Send half of an entangled pair" (clarification).** The test certifies the full message only if the reference is maximally entangled with the whole message space, as MS §4 specifies. Suppose one of two qubits is transferred and the other hidden. A single pair sent through the first qubit then passes the test although half the message is lost. Repeating the MS §4 condition would fix this. Only the closing recommendation is affected.

4. **`examples.py`, `radiation()`, loop labelled "dephasing" (confirmed, code only).** The assertion cannot fail. The manuscript's dephasing argument is correct and is not marked [Calculated], so no claim depends on the check. It should either apply (ρ + ZρZ)/2 to the two density matrices and compare them, or be removed.

5. **README, "independent comparison" (documentation wording).** `check_paper.py` reruns the same `calculate()` and `csv_bytes()` that wrote the files. It is a real check of the TeX transcription but not a second calculation. Inside the code, the product row has a second route through min(k, 4 − k). The Bell row has none, and the formula in MS §3.1 is never evaluated. Evaluating that formula for the Bell pair would close the gap. The hand calculation in 3.4 does so for this version.

6. **Wording (editorial).**
   - "Packet" means an arrival in "collect four packets" (MS §1) and "Each received packet" (MS §3.1), but an input qubit elsewhere.
   - MS §6 refers to "arrival times", although only the order enters.
   - "Exchange Physics" (MS §2) is neither defined nor cited, and nothing depends on it.
   - The README places the contact sequence "in the last proposition", but it appears in the text after Proposition 3.

## 7. Remaining objections

No blocking objection remains. The results hold as stated under their stated hypotheses, and by inspection the relevant code agrees with the manuscript. This verdict applies to the text supplied to me. I could not compute its digest or confirm that a run succeeds.