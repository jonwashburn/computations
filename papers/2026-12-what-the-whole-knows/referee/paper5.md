Theory / Claims Verdict: ACCEPT
Engineering Utility Verdict: BUILD ON

# Independent Review Report

## 1. Executive assessment

The manuscript establishes a correct finite-dimensional quantum-information result under its explicitly stated assumptions. The central construction simultaneously identifies the acting pair and recovers the unknown logical qutrit, including its relative phases.

The apparently surprising combination of perfect global discrimination and complete pairwise indistinguishability for the flat input is mathematically consistent.

The computational companion provides substantial, relevant verification infrastructure. Its exact enumeration is particularly valuable because the problem admits exhaustive verification without numerical approximation.

**No P0 or P1 problem was identified in the submitted mathematical argument or in the intended computational workflow by static inspection.** Execution and artifact integrity remain unverified.

| Area | Assessment |
|---|---|
| Mathematical correctness | Pass |
| Main theorem | Independently derived |
| Pairwise indistinguishability | Independently derived |
| Scope of claims | Appropriately restricted |
| Computational methodology | Strong |
| Manuscript-to-code correspondence | Strong, with limitations |
| Runtime reproducibility | Not independently verified |
| Physical implementation | Not demonstrated |
| Scientific novelty | Not independently established |

## 2. Independent derivation

The following results are independent deductions from the supplied definitions, rather than reliance on the computational companion.

### 2.1 Encoding and uniqueness of implementations

Write the encoded basis states as

\[
E|j\rangle=\frac1{\sqrt3}
\sum_{t\in T}|t,t+j,t-j\rangle.
\]

Their supports are disjoint for different \(j\), and every column has unit norm. Therefore \(E^\dagger E=I\).

For any cyclically ordered acting pair, fixing spectator level \(t\) produces the pair basis vector

\[
\frac1{\sqrt3}|t+j,t-j\rangle.
\]

The transformation

\[
(t,j)\longmapsto(t+j,t-j)
\]

has determinant \(-2=1\pmod3\), hence is bijective.

Consequently, the requirement of exact logical action determines the pair operator on all nine basis vectors:

\[
H_p|u,w\rangle=|u+1,w-1\rangle.
\]

There is no remaining freedom in its off-code action under the uniform-factor assumption.

The resulting displacement vectors are exactly those reported in the manuscript.

**Finding:** The uniqueness lemma is valid. Its conclusion follows from full coverage of the pair basis, not merely from agreement on three logical basis states.

### 2.2 Independent recovery calculation

Let the displacement of actor \(p\) be \((\alpha,\beta,\gamma)\). After preparation, reversal and action, a logical basis input becomes

\[
G_pRE|j\rangle=
\frac1{\sqrt3}\sum_t
|-t+\alpha,t+j+\beta,t-j+\gamma\rangle.
\]

The proposed decoder implements the address transformation

\[
D(a,b,c)=(a-b-c+1,b,c-b-1).
\]

Substituting the displaced addresses gives

\[
D G_pRE|j\rangle=
\frac1{\sqrt3}\sum_t
|1+\alpha-\beta-\gamma,\,
t+j+\beta,\,
-2j+\gamma-\beta-1\rangle.
\]

For every permitted actor,

\[
\gamma-\beta=1,\qquad -2=1\pmod3.
\]

Thus the third coordinate is \(j\), while the first coordinate is the actor label:

| Actor | Recovered label |
|---|---:|
| AB | 0 |
| BC | 1 |
| CA | 2 |

The middle coordinate ranges uniformly over all three levels. Therefore

\[
D G_pRE|j\rangle=|k_p\rangle|f\rangle|j\rangle.
\]

Linearity immediately yields

\[
\boxed{D G_pREv=|k_p\rangle|f\rangle|v\rangle.}
\]

This proves recovery for arbitrary complex amplitudes, not merely the examples tested computationally.

The factorization also establishes that measuring the actor register does not disturb the returned logical state.

**Finding:** The main theorem is correct.

### 2.3 Independent proof of pairwise indistinguishability

For the flat input,

\[
\psi_k(a,b,c)=\frac13
\mathbf1_{\{a-b-c+1=k\}}.
\]

For any chosen observer pair, denote its address by \(y\) and the spectator by \(t\). Write the support condition as

\[
\ell(y)+\epsilon t+1=k,
\qquad \epsilon\in\{1,-1\}.
\]

The reduced density matrix of the observed pair is

\[
\begin{aligned}
\rho_k(y,y')
&=\sum_t\psi_k(y,t)\overline{\psi_k(y',t)}\\
&=\frac19\mathbf1_{\{\ell(y)=\ell(y')\}}.
\end{aligned}
\]

The final expression contains no dependence on \(k\).

Consequently, all three actors produce identical reduced density matrices on every pair. This establishes equality of statistics even for arbitrary pair-local quantum measurements, a somewhat stronger formulation than the specified unitary-followed-by-readout model.

Importantly, these reduced states are not maximally mixed on the nine-dimensional pair space. They have rank three, with three nonzero eigenvalues of \(1/3\). Their coherences are real and observable; they simply carry no actor dependence.

**Finding:** The pairwise indistinguishability theorem is correct.

## 3. Counterexamples and assumption testing

### 3.1 Removing uniform factor support

**Severity: P1 if omitted; not a defect in the submitted theorem.**

Consider an alternative implementation that performs the prescribed pair displacement only on addresses satisfying

\[
a+b+c=0
\]

and acts identically elsewhere.

This is a valid joint permutation, preserves the spectator coordinate, and implements the required logical transformation exactly. However, its pair operation depends on the spectator.

For the reversed input \(|0\rangle\), the occupied addresses are

\[
000,\quad211,\quad122.
\]

Only \(000\) belongs to the original code-support plane. Consequently, the three alternative implementations leave two of the three occupied addresses unchanged.

Their pairwise state overlaps are \(2/3\), preventing perfect discrimination.

**Inference:** Exact agreement on the code and preservation of the spectator coordinate are insufficient. The common spectator-independent pair operator is essential.

The manuscript explicitly imposes this stronger condition, so the counterexample does not invalidate its theorem.

### 3.2 Removing the exactly-once promise

**Severity: P1 for an unrestricted event detector; correctly excluded here.**

Without an action,

\[
DREv=|1\rangle|f\rangle X^{-1}|v\rangle.
\]

Equivalently,

\[
REv=G_{BC}REX^{-1}v.
\]

Thus, with an unknown logical input, a no-action experiment can always be interpreted as an appropriately chosen BC-action experiment.

For the flat input, even the same input produces identical states in the two experiments.

The companion's omission control is therefore correct, and the limitation is more general than that individual example.

### 3.3 Extending blindness to arbitrary inputs

**Severity: P1 if generalized; correctly excluded here.**

For a general normalized input, direct AB readout gives

\[
P_{AB}(00\mid k)=\frac13|v_{-k}|^2.
\]

For \(v=|0\rangle\), the three probabilities are respectively

\[
\frac13,\quad0,\quad0.
\]

Indeed, the full AB measurement determines the actor through \(a+b=k\).

Equal amplitude magnitudes alone are also insufficient for blindness. The mixed AB readout satisfies

\[
P^{\mathrm{mix}}_{AB}(00\mid k)
=\frac16|v_{-k}+v_{-k-1}|^2.
\]

For the companion's phase input, this produces exactly

\[
0,\quad\frac19,\quad\frac19.
\]

**Finding:** The manuscript correctly restricts its blindness theorem to the specified preparation. The companion's phase example is mathematically justified.

### 3.4 Exactness versus robustness

**Severity: P2 — applicability limitation.**

For the near-flat input specified in `reference.py`, the predicted probability gap is

\[
\frac{1025^2-1024^2}
{3(1025^2+2\cdot1024^2)}
=
\frac{683}{3147777}
\approx2.17\times10^{-4}.
\]

This confirms the stated sensitivity example independently.

However, no quantitative guarantee is established for imperfect implementations, preparation errors, leakage, decoherence or measurement noise.

The manuscript does not claim such guarantees. They would be necessary before drawing engineering conclusions about experimental reliability.

## 4. Computational companion assessment

### 4.1 Exact reference calculation

**Direct observation:** `reference.py` constructs the encoding, reconstructs the acting permutations from spectator slices, derives decoder permutations from inverse maps, and propagates symbolic input-column labels through complete address maps.

This is an appropriate verification strategy.

The symbolic representation establishes substantially more than testing a collection of numerical states. Because the modeled operations are permutations and the nonzero coefficients share a common normalization, checking all input columns establishes the complete linear transformation.

The exact equality of spectator slices under relabeling is especially important. It supports the universal readout theorem without attempting to enumerate infinitely many possible measurement unitaries.

**Assessment:** Strong and directly relevant evidence.

### 4.2 Separate JavaScript implementation

**Direct observation:** `model.js` implements forward state-vector transformations independently of the Python column representation.

`compare.py` and `observe.js` are structured to compare:

- All seven address permutations.
- All 27 joint addresses.
- Eight specified input cases.
- Three actors and both reversal settings.
- Four frames per trial.
- Complex amplitudes, marginal probabilities and pair readouts.
- Recovered labels and relative phases.

This corresponds to 192 modeled trial frames, excluding the additional omission controls.

The comparison checks individual real and imaginary components rather than relying solely on output probabilities.

**Inference:** This is a meaningful cross-implementation check against transcription mistakes, coordinate-order errors and lost phases.

It is not independent experimental evidence. Both implementations ultimately encode the same submitted mathematical model.

### 4.3 Manuscript-to-verification correspondence

| Manuscript claim | Companion coverage | Assessment |
|---|---|---|
| Encoding and normalization | Exact column construction and scalar checks | Strong |
| Forced pair action | Reconstruction from nine slices | Strong |
| Unperturbed agreement | Complete symbolic paths | Strong |
| Decoder transformation | Exhaustive address and inverse-map checks | Strong |
| Recovery for arbitrary inputs | Exact input-column propagation | Strong |
| Flat-state blindness | Complete spectator-slice comparison | Strong |
| Measurement examples | Rational probability calculations | Strong |
| Tables and diagram | Regenerated addresses and token comparisons | Strong |
| Physical assumptions | Supplied as model premises | Not independently verified |
| All explanatory prose | Partial notation and structural checks | Limited |

I independently obtain the reported example table:

| Actor | \(b=0\) | \(b=1\) | \(b=2\) |
|---|---|---|---|
| AB | 001 | 212 | 120 |
| BC | 101 | 012 | 220 |
| CA | 201 | 112 | 020 |

The BC diagram also follows correctly:

\[
\begin{array}{ccc}
101&012&220\\
101&112&120\\
100&110&120\\
100&110&120
\end{array}
\]

No discrepancy was identified between these manuscript results and the submitted computational definitions.

### 4.4 Defect testing

**Direct observation:** `tests/test_defects.py` includes both ordinary manuscript mutations and paired mutations that alter the manuscript and stored notation templates together.

The latter are valuable because they distinguish rejection caused by textual mismatch from rejection caused by mathematical inconsistency.

The tests also address missing results, nonfinite values, relative-phase corruption, colliding permutations and incorrect measurement distinctions.

**Limitation:** Some model defect tests operate on synthetic JSON fixtures derived from the expected Python output. These test comparator behavior rather than independently exercising JavaScript execution. The separate Node comparison addresses much of this limitation.

## 5. Identified problems

### P0 — Critical

**None identified.**

### P1 — Major

**None identified within the stated scope.**

The principal potential failure modes concern assumptions that the manuscript already states explicitly.

### P2 — Moderate

#### P2-1. Incomplete validation of exported simulator functions

**Direct observation:** `model.js` validates the logical input in `normalize`, but functions such as `recover` do not independently establish that their argument is a complete 27-component joint state.

For example, static evaluation indicates that

```javascript
W.recover([[1, 0]])
```

can report a successful recovery with a one-component output vector rather than reject the malformed state.

**Impact:** The exported API is less reliable when used independently of the supplied `run` pipeline.

**Recommendation:** Validate joint-state dimensions, component structure, finiteness and normalization at public API boundaries.

This does not invalidate the normal verification path, which constructs full joint vectors internally.

#### P2-2. No experimentally meaningful error budget

The numerical tolerance of \(10^{-12}\) is a software-comparison tolerance, not a physical performance guarantee.

**Recommendation:** For experimental development, establish discrimination-error and recovery-fidelity bounds under specified preparation, gate and measurement errors.

### P3 — Minor

#### P3-1. Gate-count terminology

The manuscript sometimes calls the decoder three gates, while its elementary-gate definition describes two-address unitaries.

Each decoder arrow is a composite pair permutation, not generally one elementary gate under that definition.

**Recommendation:** Consistently use “three pair operations” and distinguish this from elementary-gate count.

#### P3-2. Restricted manuscript checker

`check_paper.py` deliberately supports a narrow TeX dialect. Inline expression counting cannot establish that every expression occurs in the correct explanatory context.

The README acknowledges this limitation.

**Recommendation:** Retain the checker as a regression system rather than describing it as comprehensive formal verification.

#### P3-3. Incomplete publication-build materials

The supplied manuscript references `recognitionphysics-paper` and a branded PDF asset that were not included in the submitted material.

This prevents establishing standalone typesetting reproducibility, although the computational checker reads the TeX source directly and does not require those assets.

## 6. What cannot be verified

The following remain unverified from the supplied material alone:

- Whether the reproduction command completes successfully.
- Whether every supplied SHA-256 digest matches the actual distributed bytes.
- Actual unit-test results and maximum numerical error.
- Generated CSV files and `summary.json`, which were not supplied.
- Compatibility with the stated runtime versions in an actual environment.
- Successful compilation and rendering of the manuscript.
- Accuracy of external citations and historical priority.
- Experimental feasibility, noise tolerance and hardware resource requirements.

The absence of runtime verification is an evidence limitation, not an observed execution failure.

## 7. Final judgment

The manuscript presents a valid construction that changes the discrimination problem by intervening before the unknown operation. The recovery theorem, implementation-uniqueness lemma and flat-state indistinguishability theorem all withstand independent derivation.

The work does not establish unrestricted event detection, arbitrary-input pairwise blindness, experimental robustness or a general principle concerning consciousness. It appropriately avoids those conclusions.

The computational companion is worth building on as an exact finite-model reference, educational simulator and manuscript regression framework. Its strongest component is the exhaustive symbolic verification, not the floating-point examples.

**Recommendation:** Accept the mathematical claims as written. Retain the computational companion, complete an independently witnessed reproduction run, and address the moderate engineering limitations before extending it into an experimental or general-purpose implementation.