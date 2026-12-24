Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

# Independent Review: *What the Whole Knows*

## 1. Executive assessment

The manuscript establishes a correct, finite-dimensional quantum information result under its stated assumptions. I independently derived the implementation uniqueness, discrimination, recovery and pairwise indistinguishability results. I found no mathematical counterexample within the specified experiment.

The computational companion provides a useful exact reference implementation, a separate numerical implementation and substantial regression testing. Its strongest feature is the verification of linear maps through their input columns rather than reliance on sampled input states.

**No P0 or P1 problem was identified.** There are lesser issues concerning verification coverage, documentation precision and reproducibility of the complete publication.

The engineering verdict applies to the mathematical simulator and verification framework, not to a demonstrated physical device.

## 2. Independent mathematical derivation

### 2.1 Uniqueness of the acting operations

**Direct observation:** The manuscript requires a common pair operator across all spectator slices and exact implementation of the logical shift on the entire code.

**Independent derivation:** For each ordered pair, write its coordinates as \((u,w)\) and its spectator as \(t\). The encoded basis vector with logical label \(j\) has spectator slice

\[
\frac{1}{\sqrt3}|t+j,t-j\rangle.
\]

Consequently,

\[
H_p|t+j,t-j\rangle
=|t+j+1,t-j-1\rangle.
\]

The map

\[
(t,j)\longmapsto(t+j,t-j)
\]

has determinant \(-2=1\) modulo three and is therefore bijective. These constraints specify the images of all nine pair basis vectors.

Thus the implementations are uniquely determined on the full joint space:

| Actor | Forward displacement \((\Delta a,\Delta b,\Delta c)\) |
|---|---|
| AB | \((1,-1,0)\) |
| BC | \((0,1,-1)\) |
| CA | \((-1,0,1)\) |

This validates the manuscript's lemma. There is no unaccounted freedom in the off-code extension under the stated factor-support assumption.

### 2.2 Exact discrimination and recovery

An independent way to derive the decoder is to follow each encoded basis contribution.

Initially,

\[
E|j\rangle=\frac1{\sqrt3}\sum_r|r,r+j,r-j\rangle.
\]

After reversal and an acting displacement \(d=(d_a,d_b,d_c)\), each term becomes

\[
|-r+d_a,\ r+j+d_b,\ r-j+d_c\rangle.
\]

Define \(k=d_a+d_b\). The three actors give \(k=0,1,2\), respectively.

The first decoder operation produces

\[
|j+k,\ r+j+d_b,\ r-j+d_c\rangle.
\]

The second replaces the last coordinate by

\[
-2j+d_c-d_b-1=j,
\]

because every permitted displacement satisfies \(d_c-d_b=1\).

The final operation subtracts this recovered coordinate from the first, producing

\[
|k,\ r+j+d_b,\ j\rangle.
\]

Summing over \(r\) makes the middle register exactly the flat state, independently of \(j\). By linearity,

\[
\boxed{DG_pREv=|k_p\rangle_A|f\rangle_B|v\rangle_C.}
\]

This establishes exact recovery for arbitrary complex amplitudes, not merely for the computational basis or the numerical examples.

In particular, writing \(V_p=G_pRE\), the result implies

\[
V_p^\dagger V_r=\delta_{pr}I_3.
\]

The three possible output subspaces are mutually orthogonal. Perfect discrimination and preservation of the unknown logical state are therefore compatible.

**Assessment: correct.**

### 2.3 Pairwise indistinguishability

For the flat input, the resulting states are

\[
|\psi_k\rangle
=\frac13\sum_{a-b-c=k-1}|a,b,c\rangle.
\]

An independent proof uses the Fourier basis. Let

\[
\omega=e^{2\pi i/3},\qquad
|\chi_s\rangle=\frac1{\sqrt3}\sum_x\omega^{sx}|x\rangle.
\]

Then

\[
|\psi_k\rangle=
\frac1{\sqrt3}\sum_s
\omega^{s(1-k)}
|\chi_s\rangle_A
|\chi_{-s}\rangle_B
|\chi_{-s}\rangle_C.
\]

Tracing out any register removes the cross terms by Fourier-basis orthogonality. The remaining density operator is independent of \(k\).

This independently establishes the manuscript's blindness theorem and shows that it extends to arbitrary measurements confined to the selected pair, not just the two numerical readouts.

The reduced states are not maximally mixed on the nine-dimensional pair space: they have rank three. This explains why interference can change individual outcome probabilities without revealing the actor.

**Assessment: correct.**

## 3. Counterexample and assumption testing

### 3.1 Removing spectator independence

**Independent counterexample outside the stated assumptions.**

Consider operations that perform the specified displacement only on addresses satisfying

\[
a+b+c=0
\]

and act as the identity elsewhere.

These are valid joint permutations and implement the required logical shift exactly on the original code. However, they are not uniform pair-supported operations.

After reversal, only one-third of the state's probability lies on the original code plane. The remaining two-thirds is unchanged by all three alternatives. Indeed, the resulting states for distinct actors have inner product \(2/3\).

Perfect discrimination is then impossible.

**Conclusion:** Spectator independence is essential. The manuscript explicitly imposes it, so this is not a defect in the theorem.

### 3.2 Removing the exactly-once promise

Because reversal acts on A and the BC operation does not,

\[
G_{BC}RE=REX.
\]

Consequently,

\[
DREv=|1\rangle|f\rangle|X^{-1}v\rangle.
\]

No action can therefore produce the same actor register as a BC action. For the flat input, the entire resulting state is identical.

This independently confirms the companion's omission control. It also establishes a stronger limitation: with an unknown input, omission cannot generally be distinguished from BC acting on a different input.

The manuscript appropriately disclaims occurrence detection.

### 3.3 Non-flat input

From the recovered-address equations, the AB level-readout probability is

\[
P_k(a,b)=\frac13|v_{a+b-k}|^2.
\]

For \(v=|0\rangle\), the condition \(a+b=k\) identifies the actor perfectly.

For the companion's near-flat input, the probability gap at AB outcome \(00\) is

\[
\frac{1025^2-1024^2}
{3(1025^2+2\cdot1024^2)}
=\frac{683}{3147777}.
\]

Thus the sensitivity example is mathematically consistent.

Equal level probabilities alone are also insufficient for blindness. For the supplied phase input, the mixed AB probability at outcome \(00\) is

\[
\frac16|v_{-k}+v_{-k-1}|^2,
\]

giving \(0,1/9,1/9\), as stated.

These checks support the manuscript's carefully restricted blindness claim.

## 4. Computational companion assessment

### Direct observations

| Component | Assessment |
|---|---|
| `reference.py` | Reconstructs pair actions from encoded spectator slices and tracks exact linear-map columns. |
| `model.js` | Implements the forward permutations separately using complex numerical amplitudes. |
| `compare.py` | Compares full states, recovered amplitudes, marginals, pair readouts and permutation tags. |
| `check_paper.py` | Connects manuscript expressions, tables and diagram data to regenerated calculations. |
| `semantics.py` | Evaluates selected operator products, normalization factors, slice relations and readout expressions. |
| `tests/test_defects.py` | Includes meaningful mutation tests, including coordinated changes to formulas and notation templates. |
| `reproduce.py` | Provides a fresh-directory regeneration procedure with source inventory checks. |

### Independent assessment

The exact column representation is appropriate because all relevant transformations after encoding are permutations with a common amplitude factor. Checking all three logical input columns establishes the resulting linear identities for arbitrary complex inputs.

Likewise, comparing complete spectator slices under relabeling provides materially stronger evidence than checking a selection of measurement outcomes.

The numerical implementation is not simply comparing final probabilities. Its intermediate-state and complex-amplitude comparisons can detect phase errors that would be invisible in level statistics.

The verification is nevertheless **partially independent rather than fully independent**. Both implementations share the supplied mathematical specification, and the manuscript checker contains stored versions of the expected formulas. Agreement is valuable regression evidence, not a substitute for the mathematical proof.

The mathematical derivations above supply the independent check that software agreement alone cannot provide.

## 5. Problems and severity

Severity definitions:

- **P0:** Invalidates the central result.
- **P1:** Major correctness or reproducibility blocker.
- **P2:** Material but localized limitation.
- **P3:** Minor defect or documentation improvement.

### P0 — None identified

No contradiction was found in the implementation lemma, recovery identity or flat-input blindness theorem.

### P1 — None identified

Static inspection revealed no definite failure of the principal computational workflow or inconsistency between its mathematical model and the manuscript.

Successful execution remains unverified.

### P2 — Manuscript semantic checking is incomplete

**Observation:** `check_paper.evaluate()` separates decoder expressions using a regular expression that discards the written pair labels. It then compares the coordinate expressions against a separately constructed sequence of gates.

Similarly, the retained-state predicate \(m=k_p\) is enforced through a separately written condition rather than fully interpreted from the displayed indicator.

**Inference:** A coordinated change to both the manuscript and its notation template could leave certain incorrect physical-support annotations or predicates undetected by the semantic checks.

For example, changing the first decoder arrow's label from AB to BC in both places would leave the coordinate calculation unchanged, even though the written operation changes A and therefore cannot be supported on BC.

This does not invalidate the submitted formulas, which are correct. It limits the verification framework's ability to detect future synchronized errors.

**Recommendation:** Parse and validate gate-support labels and indicator predicates explicitly. Add corresponding paired mutation tests.

### P3 — README ambiguity about when blindness holds

**Observation:** The README says that changing the actor leaves every entry of the chosen readout unchanged for the reversed flat input. However, `readouts.csv` includes intermediate decoder stages as well as the initial state.

**Independent finding:** After the second decoder operation, the state is

\[
|f\rangle_B\otimes\sum_jv_j|k+j\rangle_A|j\rangle_C.
\]

At this stage, CA already determines the actor through \(a-c=k\).

**Recommendation:** Explicitly restrict the README's blindness and associated mixed-readout statements to step 0, immediately after the unknown action and before decoding.

### P3 — Inconsistent numerical API validation

**Observation:** `model.js` validates the observer index in `pair()` but not the register index in `marginal()`.

An invalid register index can therefore produce meaningless numerical output instead of rejection.

**Recommendation:** Validate register indices consistently and add invalid-index regression tests. This does not affect the supplied valid-input experiments.

### P3 — Publication build dependencies are absent

**Observation:** The manuscript references `recognitionphysics-paper` and `brand/recognition-physics-mark.pdf`. Neither is included in the supplied material.

The mathematical source remains reviewable, and the verification scripts do not require compilation.

**Recommendation:** Include the publication dependencies or provide a standalone compilation alternative.

## 6. Engineering utility and scientific scope

The companion is worth building on as:

- An exact finite-dimensional quantum information reference model.
- A teaching example of syndrome extraction and coherent recovery.
- A regression fixture for qutrit simulators.
- A demonstration of the distinction between subsystem observations and sequential operations accessing the full system.

The stated three decoder operations are pair permutations, not necessarily three elementary two-level gates or three native hardware operations. No gate-duration, fidelity or experimental resource claim follows from this construction.

The result also has a recognizable relationship to quantum error correction and generalized GHZ-type marginal indistinguishability. Its value is the explicit combination of these mechanisms in one small construction.

The submitted material does not establish novelty relative to all prior work, fundamental new physics, consciousness-related conclusions or practical fault tolerance. The manuscript generally avoids making those stronger claims.

## 7. What could not be verified

This review was restricted to the supplied text and static source inspection. I could not verify:

- Actual execution of the Python and Node.js programs.
- Successful completion or independence of every mutation test.
- SHA-256 correspondence with the distributed source bytes.
- Generated CSV contents, summary files or measured numerical errors.
- Compilation and rendering of the complete manuscript.
- Accuracy of external citations, historical priority or exhaustive novelty.
- Physical performance, noise sensitivity or experimental feasibility.

## 8. Final recommendation

**Accept the mathematical claims as stated.** The hypotheses are explicit and sufficient, the main identity is independently derivable, and the counterexamples outside the model demonstrate why its principal restrictions matter.

**Build on the computational companion** as an exact reference and regression framework, subject to execution confirmation and the localized improvements above. The most important improvement is strengthening the semantic connection between the manuscript's written physical-support conditions and the calculations that purport to verify them.