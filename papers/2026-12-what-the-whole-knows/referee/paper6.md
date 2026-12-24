Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

# Independent Review: *What the Whole Knows*

## 1. Executive assessment

The central mathematical result is correct under the explicitly stated assumptions. The manuscript establishes exact discrimination of three otherwise indistinguishable logical operations while preserving an arbitrary unknown qutrit. The pairwise indistinguishability result is also correct for the specified flat input.

The computational companion is unusually well aligned with the mathematical construction. Its exact finite representation provides substantive verification beyond numerical examples.

**No P0 or P1 problem was identified.** Two lower-severity issues concern numerical API documentation and manuscript build completeness.

The engineering verdict applies to the supplied computational model as a reference implementation and experimental foundation, not to a demonstrated physical quantum device.

## 2. Independent mathematical derivation

### 2.1 Uniqueness of the acting operators

**Independent deduction — confirmed.**

The encoded basis vectors are

\[
E|j\rangle=\frac1{\sqrt3}\sum_{x\in T}|x,x+j,x-j\rangle.
\]

For any cyclic ordering with spectator \(t\), the corresponding pair slice is proportional to

\[
|t+j,t-j\rangle.
\]

Exact implementation of the logical shift therefore requires

\[
H_p|t+j,t-j\rangle=|t+j+1,t-j-1\rangle.
\]

The map \((t,j)\mapsto(t+j,t-j)\) is bijective over \(T^2\). Consequently, these nine equations specify every column of the pair operator, including phases.

The resulting joint displacements are necessarily

| Actor | Displacement \((\alpha,\beta,\gamma)\) |
|---|---|
| AB | \((1,-1,0)\) |
| BC | \((0,1,-1)\) |
| CA | \((-1,0,1)\) |

This establishes both existence and uniqueness under the uniform-factor assumption. The manuscript does not improperly infer unrestricted off-code behavior from agreement on a small code subspace.

### 2.2 Discrimination and recovery

**Independent deduction — confirmed.**

After reversal and displacement, an encoded basis term becomes

\[
|-x+\alpha,\;x+j+\beta,\;x-j+\gamma\rangle.
\]

Writing its resulting address as \((a,b,c)\), observe that

\[
a+b=j+\alpha+\beta,
\]

and

\[
c-b=-2j+\gamma-\beta=j+1.
\]

For the three actors, respectively,

\[
\alpha+\beta=0,1,2=k_p.
\]

Hence the state immediately before decoding can independently be expressed as

\[
G_pREv=
\frac1{\sqrt3}\sum_{j,b}v_j
|k_p+j-b,\;b,\;b+j+1\rangle.
\]

The proposed decoder acts on every term as

\[
(k_p+j-b,b,b+j+1)
\longrightarrow(k_p+j,b,b+j+1)
\longrightarrow(k_p+j,b,j)
\longrightarrow(k_p,b,j).
\]

Therefore

\[
\boxed{DG_pREv=|k_p\rangle_A|f\rangle_B|v\rangle_C.}
\]

This is an exact complex-vector identity, not merely agreement of measurement probabilities. It preserves relative phases and, by linearity, also preserves entanglement between the input and an untouched external reference.

The three resulting input subspaces are mutually orthogonal. Defining \(W_p=G_pRE\), one obtains

\[
W_p^\dagger W_r=\delta_{pr}I_3.
\]

This independently establishes deterministic discrimination with recovery.

### 2.3 Pairwise indistinguishability

**Independent deduction — confirmed.**

For the flat input, the pre-decoding state is

\[
\psi_k(a,b,c)=\frac13\mathbf1_{\{a-b-c+1=k\}}.
\]

Tracing out the spectator gives a reduced density matrix for each observer of the form

\[
\rho_i(y,y')=\frac19
\mathbf1_{\{L_i(y)=L_i(y')\}},
\]

where

| Observer | \(L_i\) |
|---|---|
| AB | \(a-b\) |
| BC | \(-b-c\) |
| CA | \(a-c\) |

None of these expressions contains the actor label \(k\).

Thus the complete reduced density matrices agree across actors, not merely their diagonals. Each consists, after suitable reordering, of three constant \(3\times3\) blocks with entries \(1/9\).

This independently proves the manuscript's indistinguishability claim, including arbitrary permitted pair mixing. It also explains why interference can change individual probabilities without revealing the actor.

## 3. Counterexamples and assumption testing

The following are boundary tests, not defects in the stated theorems.

### Uniform factor support is essential

**Independent counterexample to a weaker formulation.**

Consider alternative operators that apply the stated displacement only on the plane \(a+b+c=0\) and act identically elsewhere.

These are unitary permutations and implement the required logical shift exactly on every encoded input. However, they are not uniform pair operators.

For input \(|0\rangle\), reversal produces

\[
\frac1{\sqrt3}(|000\rangle+|211\rangle+|122\rangle).
\]

Under these alternative implementations, only the first term changes. The resulting states for distinct actors have inner product \(2/3\), precluding perfect discrimination.

The manuscript correctly excludes this counterexample through its uniformity assumption.

### The occurrence of an action cannot be inferred

**Independent deduction — confirmed limitation.**

With no acting pair, the same decoder gives

\[
DREv=|1\rangle_A|f\rangle_B|X^{-1}v\rangle_C.
\]

The actor register therefore reports the BC label even when no action occurred. For \(v=f\), the entire output is identical to the BC-action output.

This confirms the importance of the exactly-once promise and supports the companion's omission control.

### Equal magnitudes do not imply pairwise blindness

**Independent deduction — confirmed limitation.**

For AB, mixing addresses \(00\) and \(11\) gives

\[
P_{AB}(00\mid k)=\frac16|v_{-k}+v_{2-k}|^2.
\]

For \(v=(1,i,-1)/\sqrt3\), this produces

\[
(0,\;1/9,\;1/9)
\]

across the three actors, despite identical direct level probabilities.

The companion correctly distinguishes equality of amplitudes from equality of their magnitudes. No unsupported input-independent blindness claim is made.

## 4. Manuscript–verification correspondence

### Direct observations from the submitted source

| Mathematical obligation | Computational evidence | Assessment |
|---|---|---|
| Encoding and normalization | `reference.encode`, `semantics.factors` | Strong |
| Forced actor permutations | `reference.representative` reconstructs all nine pair-basis images | Strong |
| Uniform spectator behavior | `semantics.uniform`, tagged addresses | Strong |
| Exact recovery for arbitrary inputs | Symbolic input-column tracking in `reference.derive` | Strong |
| Decoder locality and invertibility | Inverse reconstruction and exhaustive forward comparisons | Strong |
| Flat-input blindness | Complete spectator-slice comparisons | Strong |
| Complex phase preservation | Exact column maps and complex numerical fixtures | Strong |
| Manuscript correspondence | Fourteen displays, tables and diagram checked against model | Strong, dialect-specific |
| Implementation agreement | Separate JavaScript model compared against Python reference | Strong by inspection |
| Physical performance | No hardware or noise model | Not established |

### Why the exact representation matters

**Independent assessment.**

The most valuable component is `reference.py`, not the collection of numerical trials.

Every nonzero output amplitude is represented by its original input-column index with a common normalization factor. Because the physical transformations under consideration have been shown to be permutations, this representation is sufficient to establish the recovery identity for arbitrary complex inputs.

The eight numerical fixtures are supplementary checks. They are not being incorrectly substituted for a universal mathematical argument.

Likewise, the proof of blindness does not depend on testing only the two supplied readouts. The exact spectator-slice equality provides the general argument.

### Independence and limitations

**Direct observation.** The Python enumerator reconstructs actor permutations from encoded slices, whereas JavaScript specifies displacements directly. The Python decoder begins from inverse mappings, while JavaScript implements forward mappings.

**Inference.** These differences provide meaningful protection against direction, ordering and indexing mistakes. Nevertheless, both implementations share the same underlying mathematical conventions. Their agreement would not independently establish the appropriateness of the physical assumptions.

The TeX checker combines template matching with actual finite evaluation. The paired-mutation tests are particularly useful because they distinguish rejection of changed notation from rejection of mathematically incorrect expressions.

It remains a specialized consistency checker, not a general mathematical proof assistant.

## 5. Identified problems

### P2 — Numerical recovery contract is overstated

**Location:** `verification/README.md`, `verification/model.js`, function `recover`.

**Direct observation.** The README states that a valid state without the specified product form returns null fields. The implementation instead accepts componentwise discrepancies smaller than \(10^{-12}\), together with a marginal-probability tolerance.

**Independent counterexample.** Consider the normalized nonproduct state

\[
s_\epsilon=
\sqrt{1-\epsilon^2}|0\rangle|f\rangle|0\rangle
+\epsilon|1,0,1\rangle,
\qquad \epsilon=5\times10^{-13}.
\]

The supplied acceptance conditions admit this state as approximately recovered with label zero, although it does not have the exact required product form.

**Impact:** The numerical API is not an exact product-state certificate. This does not invalidate the exact mathematical theorem or the symbolic reference calculation.

**Recommendation:** Document approximate acceptance explicitly and add near-threshold positive and negative regression tests.

### P3 — Manuscript build dependencies are absent

**Location:** `paper/main.tex`.

**Direct observation.** The manuscript references:

- `recognitionphysics-paper`
- `brand/recognition-physics-mark.pdf`

Neither dependency appears in the supplied material.

**Impact:** A self-contained PDF build cannot be established from the submission. The computational companion reads the TeX source directly and is not evidently affected by these missing presentation dependencies.

**Recommendation:** Supply the style package and graphic, or provide a standalone manuscript build configuration.

## 6. Severity summary

| Severity | Count | Finding |
|---|---:|---|
| P0 — Fatal | 0 | No contradiction or invalidating mathematical defect identified |
| P1 — Major | 0 | No major theorem–implementation mismatch identified |
| P2 — Moderate | 1 | Numerical recovery contract overstates exact rejection |
| P3 — Minor | 1 | Missing manuscript build dependencies |

## 7. What cannot be verified

This review is based exclusively on the supplied material and static source inspection. I did not execute the programs or retrieve external sources.

Consequently, I cannot verify:

- Successful execution of the reproduction command or defect-test suite.
- Actual numerical error maxima, generated CSV contents or PASS status.
- Correctness of the distributed SHA-256 digests against original file bytes.
- Availability of the specified runtime versions.
- PDF compilation and rendered document fidelity.
- Accuracy of the external citations, historical novelty or priority.
- Hardware feasibility, calibration requirements, noise tolerance or experimental performance.

The mathematical derivations above do not depend on successful program execution.

## 8. Final assessment

The manuscript delivers a valid, precisely delimited finite-dimensional quantum-information result. Its strongest feature is the combination of forced off-code behavior, coherent actor discrimination, exact unknown-state recovery and a rigorously demonstrated pairwise indistinguishability example.

The computational companion is suitable to **build on as an exact reference model**, particularly because it tracks complete linear maps rather than relying solely on sampled states.

Acceptance does not require narrowing the central theoretical claims further: the manuscript already states the assumptions needed to exclude the relevant counterexamples. The lower-severity documentation and packaging issues should be corrected without delaying acceptance of the mathematical result.