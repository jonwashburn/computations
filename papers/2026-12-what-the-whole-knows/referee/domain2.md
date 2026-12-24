Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

# Independent scientific audit — *What the Whole Knows*

## 1. Executive assessment

The central mathematical result is correct. I independently recover the three acting permutations, the discrimination rule, the coherent decoder, the no-intervention control and the restricted-observer indistinguishability result.

**No P0 or P1 defect was identified in the submitted mathematical construction.** The computational companion is unusually well aligned with the manuscript. The exhibit and film communicate the main result accurately, subject to several correctable distinctions between basis-label arithmetic, quantum states and simulated probability distributions.

The result is a finite, exact quantum-information construction. It is not experimental evidence, a general theorem about collective knowledge, or evidence concerning consciousness. The manuscript appropriately limits its interpretation.

### Evidence classification

- **Direct observation:** Statements about the supplied source, equations, screenshots, film contact sheets, captions and transcript.
- **Independent derivation:** Mathematical conclusions obtained from the supplied definitions rather than accepted from the authors' calculations.
- **Inference:** Expected software behavior established by source inspection, without executing the software.
- **Unverified:** Matters requiring missing artifacts, execution, external references or physical experimentation.

---

## 2. Independent derivation

All arithmetic on addresses below is modulo three. Set \(q=1/\sqrt3\).

### 2.1 Encoding and normalization

The stated encoding is equivalently

\[
E|j\rangle
=q\sum_{a=0}^{2}|a,a+j,a-j\rangle.
\]

Each column has three distinct entries of magnitude \(q\). Different columns have disjoint supports because \(b-a=j\).

Consequently,

\[
E^\dagger E=I_3.
\]

Both the normalization and input-index convention are correct. The physical state space has dimension \(27\), the code has dimension \(3\), and each pair's space has dimension \(9\).

### 2.2 Why the acting permutations are forced

Fix a spectator value \(t\). For any of the cyclically ordered pairs \(AB,BC,CA\), the corresponding slice of \(E|j\rangle\) is

\[
q|t+j,t-j\rangle.
\]

The required logical shift demands

\[
H_p|t+j,t-j\rangle
=|t+j+1,t-j-1\rangle.
\]

The map

\[
(t,j)\longmapsto(t+j,t-j)
\]

is bijective, with inverse

\[
(u,w)\longmapsto(-u-w,w-u).
\]

Thus the nine constraints specify the image of every pair basis vector. There is no remaining freedom in the pair operator, including its action away from the original code.

The forced forward displacements are therefore:

| Actor | \(\Delta a\) | \(\Delta b\) | \(\Delta c\) | Decoder label |
|---|---:|---:|---:|---:|
| AB | +1 | −1 | 0 | 0 |
| BC | 0 | +1 | −1 | 1 |
| CA | −1 | 0 | +1 | 2 |

**Result:** The manuscript's table, signs, cyclic order and uniqueness lemma are correct.

Notably, each acting permutation itself factors into two individual cyclic shifts. The actor need not implement an entangling gate. The decoder, by contrast, uses controlled arithmetic between shares.

### 2.3 Intervention and recovered state

After reversing \(A\), the occupied addresses satisfy

\[
a-b-c=0.
\]

The original logical index on this plane is \(c-b\). Each of the three acting permutations increases \(c-b\) by one.

Define

\[
k=a-b-c+1,\qquad j=c-b-1.
\]

Solving for the physical addresses gives an especially useful independent expression for the post-action vector:

\[
\boxed{
|\psi_k(v)\rangle
=q\sum_{b,j}v_j
|k+j-b,\ b,\ b+j+1\rangle.
}
\]

The three actors occupy disjoint support planes indexed by \(k\). They are consequently mutually orthogonal for every normalized input.

Applying the three stated decoder operations gives:

| Stage | Basis address |
|---|---|
| After action | \((k+j-b,b,b+j+1)\) |
| \(A\leftarrow A+B\) | \((k+j,b,b+j+1)\) |
| \(C\leftarrow C-B-1\) | \((k+j,b,j)\) |
| \(A\leftarrow A-C\) | \((k,b,j)\) |

Hence

\[
\begin{aligned}
DG_pRE|v\rangle
&=q\sum_{b,j}v_j|k_p,b,j\rangle\\
&=|k_p\rangle_A\otimes|f\rangle_B
\otimes|v\rangle_C.
\end{aligned}
\]

This proves the claimed factorization, including relative phases. No complex conjugation, implicit renormalization or actor-dependent correction is required.

The result is stronger than successful recovery of computational-basis probabilities: it is an identity of linear maps. It therefore also preserves entanglement between the input and an untouched external reference.

### 2.4 No-reversal control

Without reversal, the common post-action vector can be parameterized as

\[
EX|v\rangle
=q\sum_{b,j}v_j|b-j-1,b,b+j+1\rangle.
\]

Passing this vector through the same decoder produces

\[
DEX|v\rangle
=q\sum_{b,j}v_j|j-b-1,b,j\rangle.
\]

Tracing out \(B,C\) yields

\[
\rho_A=I_3/3
\]

for every normalized input.

This independently verifies the exhibit's more specific claim that, without reversal, its final reading of \(A\) gives \(0,1,2\) with probability \(1/3\) each. The stronger impossibility result follows because the complete input to the decoder is already identical for all three actors.

---

## 3. Restricted-observer result

### 3.1 Equality of quantum marginal states

For the flat input,

\[
v_j=1/\sqrt3,
\]

the post-action amplitudes are

\[
\psi_k(a,b,c)=\frac13
\mathbf1_{\{a-b-c+1=k\}}.
\]

There are nine occupied addresses, each of probability \(1/9\).

Consider \(AB\). Eliminating the spectator gives the reduced density matrix

\[
\rho^{(k)}_{AB}(ab,a'b')
=
\frac13\,
\mathbf1_{\{a-b=a'-b'\}}
v_{a+b-k}\overline{v_{a'+b'-k}}.
\]

For the flat input this becomes

\[
\rho^{(k)}_{AB}(ab,a'b')
=
\frac19\mathbf1_{\{a-b=a'-b'\}},
\]

independent of \(k\).

The other two pairs follow by the corresponding spectator elimination.

**The paper proves a genuine quantum indistinguishability statement**, not merely equality of nine classical probabilities. Equal reduced density matrices imply equal outcome probabilities for every measurement confined to the selected pair, including more general measurements than those explicitly implemented in the companion.

The pair states are not maximally mixed on nine dimensions. They retain coherences and have rank three. This distinction is important, and the manuscript correctly preserves it.

### 3.2 Interference measurement

For the flat input, the two selected amplitudes in the relevant spectator slice are both \(1/3\). Their normalized sum and difference give

\[
\left|\frac{1/3+1/3}{\sqrt2}\right|^2
=\frac29,\qquad
\left|\frac{1/3-1/3}{\sqrt2}\right|^2
=0.
\]

The remaining seven probabilities are \(1/9\).

The selected addresses are correctly chosen:

- AB: \(00,11\)
- BC: \(00,12\)
- CA: \(00,11\)

In each case the two addresses share the required spectator value. The factor \(1/\sqrt2\), the order of operations and the distinction between coherent addition and incoherent marginalization are correct in both implementations.

### 3.3 Stronger characterization

Independent elimination gives the direct level probabilities

\[
\begin{aligned}
P_{AB}(a,b\mid k)&=\tfrac13|v_{a+b-k}|^2,\\
P_{BC}(b,c\mid k)&=\tfrac13|v_{c-b-1}|^2,\\
P_{CA}(c,a\mid k)&=\tfrac13|v_{k+1-c-a}|^2.
\end{aligned}
\]

Two consequences sharpen the manuscript:

1. **BC is blind to the actor for every input**, even at the full reduced-density-matrix level. Changing \(k\) simply translates its spectator \(A\).
2. Complete blindness of all three pairs holds when the input is an eigenvector of the cyclic shift, including the flat state and the other two Fourier eigenstates.

The manuscript establishes a sufficient example rather than claiming an exhaustive classification. Its stated theorem is therefore correct.

---

## 4. Attempts to falsify the claims

### 4.1 Change the input to a basis state

For \(v=|0\rangle\), the post-action support is

\[
c=b+1,\qquad a+b=k.
\]

Thus AB identifies the actor directly.

Independent enumeration gives:

| Actor | \(b=0\) | \(b=1\) | \(b=2\) |
|---|---|---|---|
| AB | 001 | 212 | 120 |
| BC | 101 | 012 | 220 |
| CA | 201 | 112 | 020 |

The paper's table is correct. Each occupied address has probability \(1/3\). The illustrated BC trajectory also correctly becomes \(100,110,120\) after the second gate and remains unchanged under the third.

This falsifies blanket pair blindness, but the paper explicitly makes and illustrates the required qualification.

### 4.2 Preserve magnitudes but change phases

Take

\[
v=(1,i,-1)/\sqrt3.
\]

Every direct pair-level table remains uniform. Nevertheless, the mixed AB probability at \(00\) is

\[
P^{\mathrm{mix}}_{AB}(00\mid k)
=\frac16|v_{-k}+v_{2-k}|^2.
\]

For actors AB, BC and CA respectively, this gives

\[
0,\quad\frac19,\quad\frac19.
\]

Thus equal magnitudes do not establish measurement-independent blindness.

The manuscript specifies equal positive amplitudes, the explanatory page specifies equal in-phase amplitudes, and the film uses the phase example to demonstrate recovery rather than renewed blindness. These distinctions survive this falsification test.

### 4.3 Relax uniform factor support

Suppose a purported actor preserves its spectator's basis value but is allowed to condition its pair operation on that value.

It can then implement the required cyclic permutation only on the plane \(a+b+c=0\), acting as identity elsewhere. This agrees exactly with the required action on every original encoded input.

After reversal, however, the three candidate output states share an unchanged component of squared norm \(2/3\). Their pairwise inner products are \(2/3\), rather than zero. Perfect one-use discrimination becomes impossible.

This is a concrete counterexample to the theorem under weaker support assumptions.

**The manuscript survives because it explicitly requires one common pair operator across all spectator slices.** That requirement is substantive, not cosmetic.

### 4.4 Relax exact coherent implementation

Matching only logical-basis output probabilities permits arbitrary input-dependent phases. Such phases can survive the decoder and change the returned quantum state.

Likewise, testing only the flat input cannot characterize the logical operation: the identity already agrees with the logical cycle on that particular input.

The full-code coherent-action requirement is therefore justified. An overall constant global phase would be physically harmless, although the manuscript adopts the stronger exact-vector convention.

### 4.5 Perturb the flat preparation

For the companion's input proportional to \((1025,1024,1024)\), the AB outcome-\(00\) probability gap between actors AB and BC is

\[
\frac{1025^2-1024^2}
{3(1025^2+2\cdot1024^2)}
=
\frac{683}{3147777}.
\]

It is positive, approximately \(2.17\times10^{-4}\).

The exact blindness property is therefore preparation-sensitive, as the README correctly reports. This does not undermine exact decoding for arbitrary inputs.

---

## 5. Computational companion

### 5.1 Source-level assessment

| Component | Assessment |
|---|---|
| `reference.py` | Correct exact column representation, permutation reconstruction and rational probability calculations. |
| `model.js` | Correct address ordering, modular arithmetic, complex normalization, forward propagation and readout rules. |
| `compare.py` | Meaningful comparison of full amplitudes, probabilities, permutations, types and shapes. |
| `observe.js` | Exercises the delivered JavaScript model, including malformed and extreme-scale inputs. |
| `check_paper.py` | Useful source-to-calculation consistency checker, with deliberately restricted TeX recognition. |
| `regenerate.py` | Coherent generation of eight CSV outputs and a summary. |
| `tests/test_defects.py` | Substantial mutation coverage of signs, labels, phases, table entries and comparisons. |
| `manifest.py`, `reproduce.py` | Sensible input inventory and fresh-directory reproduction design. |

**Direct observation:** The Python reference derives acting permutations from basis slices, whereas JavaScript directly encodes their displacements. The reference also constructs forward decoder permutations from inverse maps. These are useful differences in implementation strategy.

**Inference:** The specified comparison should exercise 192 complete state frames across eight inputs, three actors, two reversal settings and four stages. It compares complex amplitudes, not merely probabilities, which is essential for the recovery claim.

The numerical tolerance of \(10^{-12}\) is reasonable for these small permutation-based calculations. It is correctly described as software agreement tolerance rather than physical accuracy.

### 5.2 Limits of the verification

The verification is not a machine-checked formal proof. In particular:

- Display matching partly relies on expected literal formula templates.
- Some inline checks establish the presence of particular tokens rather than their meaning in context.
- The computational implementations share the same mathematical assumptions.
- The arbitrary-measurement conclusion follows from the mathematical proof, not numerical enumeration of all possible measurements.

The README substantially acknowledges these limits.

I found no source-level contradiction that would invalidate the principal computational results. I cannot certify a successful execution or the supplied file hashes.

---

## 6. Interactive exhibit and film

### 6.1 Numerical agreement

The desktop and mobile screenshots agree with the decoder:

- Reversal with BC acting produces \(A=1\).
- Reversal with CA acting produces \(A=2\).
- The no-reversal result displays \(1/3\) for each level.
- The flat direct readout displays nine probabilities of \(1/9\).

The supplied mixed BC screenshot also admits a nontrivial numerical check. For the companion's unequal input proportional to

\[
(3+4i,-2+i,-i),
\]

the squared input norm is \(31\). Mixing BC addresses \(00\) and \(12\) produces

\[
P(00)=\frac9{93}=0.096774\ldots,
\qquad
P(12)=\frac{17}{93}=0.182795\ldots.
\]

These reproduce the displayed values \(0.09677\) and \(0.1828\). The remaining entries agree with the direct probability formula.

### 6.2 Film

The supplied frames, captions and transcript consistently present the intended sequence:

1. Ordinary agreement.
2. Reversal before the unknown action.
3. Three hypothetical pair views.
4. Three coherent arithmetic operations.
5. Reading the actor on \(A\).
6. Recovery of the original state on \(C\).

The signs, ordering and BC example are correct. The phase arrows correspond to the stated input proportional to \((1,i,-1)\).

The transcript appropriately distinguishes predicted probabilities from observed samples and recovery from tomography.

---

## 7. Defect register

Severity convention: **P0** invalidating central result; **P1** major scientific or reproducibility failure; **P2** substantive but localized correction; **P3** minor clarification or quality improvement.

### P0 — None identified

No invalid normalization, impossible factorization, contradictory probability rule or false central mathematical claim was found.

### P1 — None identified

The principal theorem, pair-blindness theorem and computational model agree under the explicitly stated assumptions. No major implementation failure is established by the supplied evidence.

### P2-1 — Incorrect quantum-state wording for unchanged control registers

**Direct observation:** `page/theatre.js` says:

> B stays as it was.

The explanatory page similarly says that each step changes one share.

**Independent counterexample:** In the no-reversal flat case, before the first decoder gate,

\[
|Ef\rangle=\frac13\sum_{b,c}|-b-c,b,c\rangle,
\]

and \(B\) is maximally mixed. After the first gate,

\[
\frac13\sum_{b,c}|-c,b,c\rangle
=
|f\rangle_B\otimes
q\sum_c|-c\rangle_A|c\rangle_C.
\]

Now \(B\) is pure.

The gate preserves the basis label of \(B\), but not necessarily its reduced quantum state. This is a genuine distinction in a presentation teaching coherent operations.

**Correction:** Replace the statement with “B's level is unchanged in each basis term. No measurement is made.” Describe the operations as changing one coordinate of each basis label.

### P2-2 — Simulator supplies conditional distributions, not single-copy observations

**Direct observation:** The exhibit displays a complete probability distribution for the selected hidden actor alongside the three hypothetical distributions.

For a nonflat input, this may disclose the selected actor immediately by comparison, even when no individual pair measurement could determine it with certainty.

For example, with input proportional to \((2,1,1)\), every direct AB outcome has positive probability under every actor. A single outcome cannot identify the actor with certainty. The complete distribution nevertheless identifies which diagonal has the enhanced probabilities.

The exhibit does disclose that these are predictions for separate runs, which mitigates the problem. However, that qualification is located inside the expandable comparison section.

**Correction:** Label the main grid prominently as a simulated probability distribution, not a measurement of one specimen. Distinguish the simulator's access to the known model from the technician's restricted physical access.

This is a presentation issue, not a failure of the decoder theorem.

### P3-1 — Exact-equality language versus numerical thresholds

`theatre.js` classifies distributions as equal using a \(10^{-12}\) tolerance and uniform using \(10^{-13}\). Sufficiently small genuine deviations can consequently receive exact-sounding descriptions.

**Correction:** Use “uniform to numerical precision” for arbitrary numerical inputs, reserving exact claims for analytically established presets.

### P3-2 — Intermediate recovery language

At 00:50, the film states that the second exchange returns the original input level.

That is correct as basis-label arithmetic, but the state at this point is

\[
q\sum_{b,j}v_j|k+j,b,j\rangle.
\]

The reduced state of \(C\) is still generally dephased in the computational basis. The third operation is needed to recover the coherent input as an independent factor.

**Correction:** “C now carries the original level in each branch. One exchange remains to restore the superposition independently.”

### P3-3 — End-to-end verification coverage

The supplied verification covers the manuscript source and computational model, but not the exhibit controller, rendered graphics, film synchronization or distributed media.

The scope is largely documented correctly. Extending automated consistency checks to these presentation layers would improve release confidence.

---

## 8. Attribution, novelty and scientific scope

### Direct observations

The manuscript attributes:

- The encoding to Cleve, Gottesman and Lo.
- Redundant logical representations to Almheiri, Dong and Harlow.
- Syndrome-based recovery to Knill and Laflamme.
- Unitary discrimination context to Acín.
- Related marginal-state results to Walck and Lyons.

It explicitly distinguishes the qubit marginal classification from its qutrit construction and disclaims priority for individual ingredients and minimality of the gate count.

These are appropriate attribution categories for the result presented.

### Independent assessment

The construction is naturally understood as coherent error-syndrome extraction on a modified code preparation. The physical intervention changes a family of mutually agreeing logical representatives into distinguishable transformations of a different input subspace.

The flat-input marginal phenomenon also has a recognizable generalized GHZ-type structure. It does not establish a new general principle of quantum mechanics.

The three-operation decoder is a valid construction, not an established optimum. Indeed, under the manuscript's unrestricted pair-permutation model, two pair operations suffice:

\[
BC:\quad(b,c)\mapsto(b+c-1,c-b-1),
\]

followed by

\[
AB:\quad a\mapsto a-b
\]

using the updated \(b\). The first map is invertible modulo three. Together they produce the same actor label, flat intermediate register and recovered input.

This does not contradict the manuscript, which correctly avoids a minimality claim. It is a potentially useful engineering simplification.

### Attribution limits

I cannot verify the cited articles' exact equation numbers, bibliographic identifiers, quoted scope, historical priority or completeness of the literature review from the supplied material alone. The references themselves were not included.

No unsupported priority claim is apparent in the manuscript.

---

## 9. What cannot be verified

This review did not execute software or retrieve external material. In particular, I cannot establish:

- Whether `SHA256SUMS` matches the original distributed file bytes.
- Whether the prescribed reproduction command completes successfully.
- Actual test counts, measured numerical discrepancies or generated CSV contents from a real run.
- Successful compilation of the manuscript or correspondence between the TeX and final PDF.
- Runtime behavior across browsers, including accessibility and film synchronization.
- The contents of the referenced but unsupplied `film/frames.js` or complete video and audio files.
- Accuracy of the external bibliographic references.
- Physical performance under noise, calibration error, leakage, imperfect gates or unintended spectator coupling.

The supplied materials provide no experimental validation, and the manuscript does not require such validation for its exact mathematical theorem.

---

## 10. Final assessment

The work establishes a valid and instructive result:

**Three factor-supported operations that agree exactly on an encoded qutrit can be distinguished in one use after a fixed local intervention, while coherently returning an arbitrary unknown input. For the specified flat input, every isolated pair remains unable to distinguish the actors.**

The proof is correct, the numerical design supports the proof, and the visual materials substantially preserve its meaning.

The recommended disposition is to retain the mathematics and computational architecture, correct the localized quantum-state wording, make the simulation-versus-measurement distinction more conspicuous, and complete an independently witnessed reproduction run before distributing the package as verified software.