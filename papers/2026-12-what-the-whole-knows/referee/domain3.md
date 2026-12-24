Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

# Independent scientific review — *What the Whole Knows*

## 1. Executive assessment

The principal mathematical result is correct under the stated assumptions. The intervention, discrimination procedure, recovery of the unknown quantum state and indistinguishability result for the specified flat input all survive independent derivation.

The most important distinction is between two claims:

- **Recovery and identification work for every input.**
- **Indistinguishability to every isolated pair is established for a particular input, not every input.**

The manuscript maintains this distinction, and the computational companion provides meaningful counterexamples to the stronger, false claim.

I found **no P0 or P1 scientific defect**. I found two P2 presentation issues and a minor numerical classification issue. The engineering verdict applies to the educational simulator and ideal quantum-circuit construction, not to an experimentally validated device.

**Evidence boundary:** I inspected the supplied source, screenshots, film contact sheets, transcript and captions. I independently derived the mathematical results. I did not execute the software, retrieve references, compile the manuscript or play the original video files.

---

## 2. Independent derivation

All arithmetic below is modulo three. Set \(q=1/\sqrt3\).

### 2.1 Encoding and normalization

The proposed encoding is equivalently

\[
E|j\rangle=q\sum_{a=0}^2|a,a+j,a-j\rangle.
\]

The three basis vectors in each sum are distinct, and the supports for different \(j\) are disjoint. Consequently,

\[
E^\dagger E=3q^2I=I.
\]

The normalization is correct.

The encoded basis addresses satisfy

\[
a+b+c=0,\qquad b-a=c-b=a-c=j.
\]

These identities establish the indexing convention used throughout the manuscript.

### 2.2 Is the acting operator really forced off the code?

Yes. This is the essential lemma, and it deserves particular scrutiny.

For any of the ordered pairs, write \(t\) for the spectator and \((u,w)\) for the pair coordinates. A slice of \(E|j\rangle\) is

\[
q|t+j,t-j\rangle.
\]

Exact implementation of the logical shift therefore requires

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
t=-u-w,\qquad j=w-u.
\]

This uses \(-2=1\pmod3\). The nine required input vectors constitute the entire pair basis.

Thus the pair operator is uniquely fixed everywhere, not merely on the original code. Independently, I obtain:

| Actor | \(\Delta a\) | \(\Delta b\) | \(\Delta c\) |
|---|---:|---:|---:|
| AB | \(+1\) | \(-1\) | \(0\) |
| BC | \(0\) | \(+1\) | \(-1\) |
| CA | \(-1\) | \(0\) | \(+1\) |

These agree with the manuscript, simulator and film.

The lemma depends critically on a **single spectator-independent pair operator** and exact action over the entire logical input space. It is not a general statement that agreement on a subspace determines an arbitrary unitary extension.

### 2.3 Reversal and actor identification

After reversing A, a convenient parametrization of the state is

\[
REv=q\sum_{b,j}v_j|j-b,b,b+j\rangle.
\]

Applying each of the three actor permutations gives the following common expression, where \(k=0,1,2\) denotes AB, BC, CA respectively:

\[
\boxed{
\psi_k=q\sum_{b,j}v_j
|j+k-b,b,b+j+1\rangle.
}
\]

It follows immediately that

\[
a+b=j+k,\qquad c-b-1=j.
\]

Subtracting the second equation from the first gives

\[
k=a-b-c+1.
\]

This independently confirms the manuscript’s marker, including its signs and additive constant.

The three actor-dependent output subspaces are mutually orthogonal because every occupied address has exactly one value of \(k\). This holds for arbitrary input amplitudes.

### 2.4 Decoder and coherent recovery

Applying the prescribed operations to each term gives

\[
\begin{aligned}
(j+k-b,b,b+j+1)
&\longrightarrow(j+k,b,b+j+1)\\
&\longrightarrow(j+k,b,j)\\
&\longrightarrow(k,b,j).
\end{aligned}
\]

Therefore

\[
\boxed{
DG_pRE|v\rangle
=|k_p\rangle_A
\otimes\left(q\sum_b|b\rangle_B\right)
\otimes|v\rangle_C.
}
\]

All three operations are reversible pair permutations. No intermediate measurement is necessary.

The result preserves complex amplitudes, not merely their magnitudes. Indeed, the identity is linear and consequently also preserves entanglement between the logical input and an independent reference system.

There is no cloning: the input is recovered on C, not duplicated.

**Finding:** The main theorem is correct, including its universal input quantifier.

---

## 3. Independent examination of pair blindness

### 3.1 Full reduced states

Equal computational-basis probabilities would not suffice to establish the manuscript’s stronger claim. The off-diagonal density-matrix elements must also agree.

For example, tracing out C gives

\[
\begin{aligned}
\langle a,b|\rho^{AB}_k|a',b'\rangle
={}&\frac13\,
\mathbf1_{a-b=a'-b'}\\
&{}\times v_{a+b-k}\overline{v_{a'+b'-k}}.
\end{aligned}
\]

For \(v=f=(1,1,1)/\sqrt3\), this becomes

\[
\langle a,b|\rho^{AB}_k|a',b'\rangle
=\frac19\mathbf1_{a-b=a'-b'},
\]

independently of the actor.

The corresponding expressions for the other pairs reduce to

\[
\begin{aligned}
\rho^{BC}_{bc,b'c'}&=\tfrac19\mathbf1_{b+c=b'+c'},\\
\rho^{CA}_{ca,c'a'}&=\tfrac19\mathbf1_{a-c=a'-c'}.
\end{aligned}
\]

All three are actor-independent.

This establishes indistinguishability even for arbitrary measurements confined to the chosen pair, not just for the two readout examples implemented in the simulator.

Importantly, these reduced states are **not maximally mixed**. Each has three nonzero eigenvalues of \(1/3\). The nine uniform level probabilities conceal substantial coherence.

The manuscript correctly distinguishes equal probabilities across actors from uniform probabilities under every measurement.

### 3.2 A useful stronger observation

The BC marginal is actually actor-independent for **every** input. This follows because the three post-intervention states differ only by translations of A in the expression derived above.

For AB and CA, complete actor-independence holds for the flat state and, more generally, logical cyclic-shift eigenstates.

These are additional deductions, not corrections required to rescue the manuscript.

---

## 4. Falsification attempts and boundary cases

| Test | Independent result | Assessment |
|---|---|---|
| No reversal | All three output vectors equal \(EXv\) | Pass |
| Basis input \(|0\rangle\) | AB identifies the actor using \(a+b=k\) | Pass; disproves blanket blindness |
| Equal magnitudes with different phases | Direct probabilities can remain uniform while interference reveals information | Pass |
| Omitted action | Can produce the same reported actor label as BC | Pass; occurrence promise necessary |
| Slight amplitude inequality | Exact pair blindness can fail | Pass |
| Spectator-dependent implementation | Uniqueness need not hold | Outside stated assumptions |
| Agreement merely on basis-state rays | Relative phases need not be recovered | Outside stated assumptions |

### 4.1 Phase counterexample

For AB, mixing addresses \(00\) and \(11\) gives the sum-port probability

\[
P_+(k)=\frac16|v_{-k}+v_{2-k}|^2.
\]

For the phase input

\[
v=(1,i,-1)/\sqrt3,
\]

the probabilities are

| Actor | Direct \(00\) | Mixed Sum | Mixed Diff |
|---|---:|---:|---:|
| AB | \(1/9\) | \(0\) | \(2/9\) |
| BC | \(1/9\) | \(1/9\) | \(1/9\) |
| CA | \(1/9\) | \(1/9\) | \(1/9\) |

These agree with the supplied exhibit screenshot and computational documentation.

This is a particularly valuable test because a simulator that tracked only classical level probabilities would fail it.

### 4.2 Sensitivity

For the normalized input proportional to \((1025,1024,1024)\), the absolute AB-\(00\) probability difference between actors AB and BC is

\[
\frac{1025^2-1024^2}
{3(1025^2+2\cdot1024^2)}
=\frac{683}{3147777}
\approx2.17\times10^{-4}.
\]

Thus exact blindness is sensitive to preparation errors. The README appropriately avoids presenting this finite example as a general robustness guarantee.

### 4.3 Omission control

Independent calculation gives

\[
DRE|v\rangle=|1\rangle_A|f\rangle_BX^{-1}|v\rangle_C.
\]

For the flat input, \(X^{-1}f=f\), making omission indistinguishable from BC acting, even with the entire output available.

The reading of A is therefore not an action-occurrence detector. The manuscript explicitly acknowledges this limitation.

### 4.4 Weakening the implementation condition

Consider multiplying the BC implementation, before its shift, by the pair-supported phase

\[
|b,c\rangle\mapsto
\omega^{c-b}|b,c\rangle,\qquad
\omega=e^{2\pi i/3}.
\]

Each encoded basis state would still advance to the correct basis-state ray. Nevertheless, an arbitrary superposition would acquire logical relative phases, defeating the claimed exact recovery.

This counterexample does not invalidate the theorem. It demonstrates why the exact-vector hypothesis matters.

---

## 5. Assumptions and physical interpretation

**Direct observation:** The paper explicitly specifies factor support, spectator independence, the exact logical action, the one-action promise and the absence of external records.

**Assessment:** These assumptions are sufficient for the claimed result.

The construction should be understood as an ideal quantum-information protocol. It does not establish:

- Identification of arbitrary physical implementations producing approximately the same logical behavior.
- Identification of an internal gate history.
- Robustness against noise, leakage or calibration errors.
- A need for an irreducible three-body interaction.
- Any proposition about consciousness or first-person experience.

The actor operations themselves are products of local cyclic shifts. The distinctive resource in the decoder is coherent sequential access to overlapping pairs.

The manuscript’s discussion of these limits is substantially accurate. Its consciousness disclaimer is appropriate.

---

## 6. Computational companion

### Direct source observations

The companion contains several credible, complementary verification mechanisms:

- `reference.py` reconstructs the acting permutations from encoded slices rather than copying the JavaScript displacement table.
- Exact input-column tracking tests the linear maps independently of particular numerical amplitudes.
- Gaussian-integer numerators and rational probabilities permit exact example calculations.
- `model.js` propagates complex amplitudes through forward permutations.
- `compare.py` compares joint amplitudes, recovered vectors and measurement probabilities, not merely final labels.
- The defect tests include wrong signs, incorrect prefactors, phase conjugation, altered spectator conditions and corrupted manuscript tables.

The decoder permutations, address ordering, spectator selection and normalization factors inspected in these files agree with the independent derivation.

In particular, the mixed readout combines amplitudes **within each spectator slice**, divides by \(\sqrt2\), squares, and only then sums over the spectator. That is the correct physical instrument.

### Evidential limits

The manuscript checker is a restricted-format regression and semantic consistency checker, not a general mathematical proof verifier. The README accurately describes this limitation.

The JavaScript recovery routine examines the simulated joint vector to confirm factorization. That is legitimate simulator instrumentation. It would not by itself constitute a physical measurement protocol for reconstructing an unknown wavefunction. The paper and exhibit distinguish these operations appropriately.

I cannot certify successful execution, numerical residuals, test counts, manifest integrity or reproducibility from source inspection alone.

**Engineering assessment:** The exact enumerator, complex-amplitude model and mutation tests are suitable foundations for further development.

---

## 7. Interactive exhibit and film

### Instrument-to-equation correspondence

| Feature | Assessment |
|---|---|
| Nine flowers with probability \(1/9\) | Correct for the flat input and direct reading |
| Switch between AB, BC and CA | Correct observer ordering |
| Mixed Sum/Diff readout | Correct interference convention |
| A reversal | Correct permutation \(1\leftrightarrow2\) |
| Three exchanges | Correct order and signs |
| Final actor labels | Correct: AB 0, BC 1, CA 2 |
| No-reversal control | Correct identical outputs and uniform final A probabilities |
| Phase arrows | Consistent with the supplied complex examples |

The paper’s worked BC example is also correct:

\[
012\to112\to110\to110.
\]

The different example in the film transcript is independently consistent:

\[
211\to011\to012\to112.
\]

The film explicitly distinguishes separate prediction trials from the uninterrupted decoding sequence. Its assertion that changing how a pair is measured leaves the candidates tied is correct for the initially displayed flat preparation.

The supplied mobile and desktop screenshots are consistent with the documented ideal model.

---

## 8. Defects and recommended corrections

Severity scale: **P0** invalidates the central result; **P1** materially undermines scientific validity or primary functionality; **P2** is a consequential but localized ambiguity or defect; **P3** is minor.

### P2 — Level-zero identification instructions omit the measurement setting

**Direct observation:** The exhibit advises users to select level zero and add the two AB readings. The mixed-readout checkbox can remain enabled when the input is changed.

**Derived consequence:** With mixing enabled, the stated identification rule no longer applies to every displayed outcome.

For level zero, actor AB has amplitude at AB address \(00\), while actor CA has amplitude at \(11\). Mixing these addresses gives both actors probability \(1/6\) at each of the Sum and Diff ports. Those outcomes cannot distinguish them.

The underlying theorem is unaffected; the exhibit’s instructions require an explicit measurement qualification.

**Correction:** Say:

> Select AB, turn off “Mix two outcomes,” and add the two level readings modulo three.

Alternatively, reset mixing when activating this demonstration.

### P2 — README ambiguity about when pair blindness holds

**Direct observation:** The opening README description says that changing the actor leaves every entry of the chosen readout unchanged for the reversed flat input. However, `readouts.csv` contains every decoder step.

**Derived consequence:** That statement is false if interpreted as covering the complete CSV trajectory. After the second exchange, CA already satisfies \(a-c=k\). After the third exchange, A itself contains \(k\).

The paper and exhibit correctly restrict isolated-pair blindness to the state before decoding.

**Correction:** Explicitly qualify the README statement with `step = 0`, immediately after the unknown action and before the decoder.

### P3 — Numerical tie classification can depend on the selected actor

**Direct observation:** `theatre.js` determines a tie by comparing every candidate distribution with the distribution of the current round using an absolute tolerance.

**Derived consequence:** Approximate equality is not transitive. Three candidate values can each be sufficiently close to the middle value even though the extremes differ by more than the tolerance. Consequently, the displayed tie classification can depend on which actor was selected.

This does not affect the exact flat-state result.

**Correction:** Compare the maximum and minimum candidate probabilities separately at each outcome, independently of the current actor.

### P3 — Film normalization could be clearer

The film’s phase example visually labels components \(1,i,-1\). The transcript correctly says the input is proportional to these values.

Adding an explicit common normalization factor \(1/\sqrt3\) would make the standalone visual more precise.

---

## 9. Attribution and sources

**Direct observation:** The manuscript credits Cleve, Gottesman and Lo for the code; Almheiri, Dong and Harlow for logical representation on multiple supports; and earlier work on error syndromes, unitary discrimination and reduced-state ambiguity.

The manuscript appropriately avoids claiming priority for the encoding, the general syndrome mechanism or gate-count minimality.

The mathematical contribution presented here is a concrete synthesis: a specified intervention converts otherwise equivalent logical implementations into distinguishable orthogonal syndrome sectors while preserving the logical input.

The construction is sufficiently self-contained that its mathematical validity does not depend on trusting the bibliography.

**Cannot verify:** The cited papers themselves were not supplied. I therefore cannot authenticate the bibliographic identifiers, equation references, claimed correspondence with the originals, historical priority or completeness of the literature discussion. No finding of scientific novelty should be inferred from this review.

---

## 10. Outstanding verification limits

The following remain unverified:

- Actual execution of the Python and Node.js verification suite.
- The SHA-256 inventory against original file bytes.
- Successful typesetting and correspondence of the distributed PDF to `main.tex`.
- The complete `film/frames.js` mapping used for scene-to-simulator synchronization.
- Original video playback, frame timing, soundtrack, caption synchronization and downloadable media.
- Browser behavior beyond deductions from the supplied code and screenshots.
- Experimental feasibility, fidelity and noise performance on physical qutrit hardware.

These are evidence limitations, not demonstrated failures.

## 11. Final recommendation

**Accept the mathematical claims as presently scoped.** Correct the two P2 documentation and exhibit issues before publication.

The central result is an exact finite-dimensional quantum-information construction. Its interest lies in the distinction between agreement on a code, discrimination after intervention, and information available through different physical access arrangements. The supplied computational and visual materials communicate that distinction unusually well, subject to the corrections above.