<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T07:47:23.543984+00:00, input_sha256=38e9437107e602ae1e4b10284ad7bbf2990d6e098fe579f99e5f08300637e44b -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several substantial results about coherent radiation, autonomous finite clocks, semibounded generators, scheduled Bell circuits, and analytic obstructions to signal localization. The most important mathematical defect is a reversed Fourier-probe sign in Theorem 2(c), which makes its stated approximation theorem false even at the initial instant. The abstract also omits an essential hypothesis of the exponential-tail theorem, and the supplied verification package contains a deterministic contradiction between its manuscript checker and its recorded passing tests. The Bell scores are correct conditional quantum-circuit calculations, with no demonstrated physical realization of a local relativistic carrier. Most of the mathematics is recoverable through identifiable corrections.

## 2. Claims

| No. | Central claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Prescribed charged trajectories admit an exact coherent radiation solution, positive finite ray cubature, and explicit radiation and coherence bounds. | PROVED | Theorems 1 and 2(a–b), §2 | Valid for finitely many charges, real charges with total magnitude bounded by \(Q\), continuous prescribed velocities of norm at most one, finite duration, photon vacuum, positive ray frequencies, nonnegative weights, orthonormal transverse polarizations, and the specified reciprocal transfers. Packet results require normalized smooth compact offsets. Cubature requires a finite family of reunited alternatives, positive smoothing, and the stated continuum measure. It matches central exponents and two moments, without establishing equality of arbitrary packet averages. |
| 2 | A finite momentum and occupation box approximates the prescribed dynamics, spatial Fourier probes, reunited overlaps, and light costs to arbitrary accuracy. | ARGUED — attempted proof fails | Theorem 2(c), §2 | False as written. For a fixed guarded ray list, finite probes, nonnegative weights of bounded sum, arbitrary positive tolerance, and the specified convolution and taper, the spatial probe has the opposite phase from the claimed one. The residual and light-cost arguments are substantially sound after correction. |
| 3 | Finite Fourier clocks generate autonomous approximations to returning motion, with exact free-pointer error and bare launch energy. | PROVED | Theorem 3, §3 | Valid for \(T>0\), initially localized hands, the stated energy ladder and Fourier convention, and \(n\ge2\) for the exact MSE formula. The rotor identity uses \(T=2r>0\). Coupled convergence requires a fixed finite page box, continuous pointer couplings reproducing the prescribed velocities, and aligned branch controls. It is an \(n\to\infty\) result. |
| 4 | A normalized in-span massive current is unique, converges to the affine current, and permits ray-independent spectral and positive-observable energy bounds. | PROVED | Theorem 4, §3 | Valid for \(m>0\), equal positive mass shells, time component one, the stated span and conservation requirements, and the specified dial shift with \(\|v\|\le1\). Matrix convergence fixes the page box and dial size first. Form bounds require injective page labels, matched reciprocal edges, positive clock and light energies, and the guard moment for the ray-independent constant. The numerical budget additionally requires the four-charge benchmark, at most two active charges per branch, speed at most \(1/2\), vacuum, zero initial rotor velocity, and initial kinetic expectation below \(K\). |
| 5 | A clipped affine single-line model can match the target fringe visibility at every separation while violating free-picture spacelike commutation. | PROVED | Proposition 5 and Theorem 6, §4 | Valid for the unrestricted affine momentum family with unequal velocities, followed by the specified clipped dispersion and invariant transverse band. Calibration requires the four charges, \(q=1/512\), \(T=4\pi\), unit-frequency normal line, \(0\le G\le2\), \(B=1\), symmetric normalized packet in the stated aperture, and the particular resonant branch drives. The target interval is supplied as a premise. Strict commutator positivity requires \(G>0\), \(L>T+1\), and the specified pair of pulse times. |
| 6 | The scheduled source, relay, relative-coordinate flight, and measurement circuit gives the claimed noisy all-trials CHSH violations and reversal of station order. | PROVED | §5.1 and Theorem 7 | Valid for the specified reflection and XOR matrices, blank auxiliary registers, balanced normalized source branches, \(64\) relative cells, \(d=\pi/2\), the prescribed station coordinates and schedule, \(v=\pm3/5\), disjoint wing operations, independent fair settings, the stated real analyzer axes, independent detection and flip channels, and misses assigned \(+1\). Numerical margins additionally use \(t_B=2/5,\eta=0.9,\delta=0.01\) and the stated visibility bounds. Physical covariance requires further justification. |
| 7 | The launched carrier alone is maximally mixed, and its relative coordinate exhibits everywhere-positive half-tick leakage. | PROVED | Proposition 8, §5 | Valid for the equal-amplitude momentum-correlated state with orthogonal reference labels, unitary free phases, the given dispersion, and the Fourier-dual relative-site measurement. The leakage formula concerns the relative coordinate. The partial trace concerns the carrier alone. |
| 8 | The optical ring has an energy-dependent, mode-count-independent discrepancy floor, an exact single-mode witness, and conditional asymptotic energy divergence. | PROVED | Theorem 9 and Proposition 10, §6 | The polynomial theorem requires finite \(X,Y\) of norm at most one, the stated positive integer mode frequencies, \(|P(1)|\ge\eta>0\), emitted energy at most \(E\), \(0<T<1\), and the prescribed delay coverage. The stronger bound requires unit calibration. The single-mode calculation requires the specified pulse Hamiltonians, durations, initial state, and population-preserving intermediate dephasing. Divergence requires fixed calibration and reversal slack and a uniform vanishing device-error bound. |
| 9 | The continuum visibility interval and Chebyshev device-level bounds apply to the intended models. | ASSUMED | Theorem 6(a), Proposition 10(b), §8 | Explicitly disclosed as imported inputs or conditional bounds. Neither underlying derivation is supplied. The Chebyshev arithmetic is verifiable independently of its device interpretation. |
| 10 | Relative-coordinate circuit events and reversed optical-ring pulse orderings describe physical comparisons between boosted observers. | IDENTIFIED | §§5–6 and §8 | Supported by an assigned spacetime schedule, kinematic transformations, and an explicitly assumed chart rule. No transformation law for the complete apparatus is derived. A physical test would require independently localized reception and agreement of joint detector records for a common apparatus described in different frames. |
| 11 | Finite generators forbid delayed exact signals, positive-energy states have early-count floors, finite matched power moments permit early-information hiding, and exponential tails obstruct such hiding. | PROVED | Theorems 11–13, §7 | Valid with a fixed finite Hermitian generator and fixed detector for analyticity. The count bound additionally requires \(A\ge0,\|x\|\le1,\langle A\rangle\le W,\|P\|\le1\), positive late probability and a nonempty early window. Hiding requires a real normalized smooth compact pulse, the stated support/arrival separation, a zero-energy reference, finite moment order and positive tolerance. The tail theorem requires finite Hermitian \(H\), a contraction detector, positive window width, \(t\ge a\), positive contrast, and an exponential cap on **both** inputs. |
| 12 | The companion package reproduces the supplied manuscript and passes its recorded verification suite. | ARGUED — contradicted by supplied code | Appendix A, README, `check_paper.py`, `model/TESTS.txt` | A literal occurrence-count check fails on the supplied manuscript. Consequently, the clean-manuscript test and recorded all-passing report cannot both be correct for these inputs. |

## 3. Problems

### P0 — Theorem 2(c) has the wrong Fourier-probe sign

**Location:** `main.tex`, Theorem 2(c) and its proof, corresponding to extracted PDF pp. 6–7.

The theorem defines

\[
(T_q\psi)(p,m)=\psi(p-q,m)\mathbf1_S(p-q,m)
\]

and claims approximation to

> \(\exp(-\mathrm i\sum_i q_i\cdot X_i(t))\).

But equation (1) uses the character

\[
\Psi(p,m;t)=e^{-ip\cdot X(t)-i\Phi(t)}c_m(t).
\]

Consequently,

\[
\Psi(p-q,m;t)=e^{+iq\cdot X(t)}\Psi(p,m;t).
\]

The inner-product convention is unambiguous from the manuscript's coherent-state overlap and explicit optical-ring sums.

For the actual box state, direct substitution gives

\[
\begin{aligned}
\langle\Psi_{\rm box},T_q\Psi_{\rm box}\rangle
&=e^{+iq\cdot X(t)}
\sum_p\sqrt{f(p)f(p-q)}
\sum_m h(m)^2|c_m(t)|^2\\
&=e^{+iq\cdot X(t)}A_q B(t),
\end{aligned}
\]

where \(A_q,B(t)\) are real and nonnegative.

At the initial instant, \(B(0)=1\) and the stepped state is exactly the box state. Choose an allowed probe and initial position satisfying \(q\cdot X(0)=\pi/2\). Then the claimed error is

\[
|iA_q-(-i)|=1+A_q\ge1.
\]

No progression length, occupation cutoff, or time mesh can attain a tolerance below one.

The proof repeats the erroneous sign when invoking the progression estimate. That estimate controls the real autocorrelation factor and cannot reverse the complex phase.

**Fix:** Replace both target phases by \(e^{+iq\cdot X(t)}\), or redefine the shift as \(\psi(p+q,m)\). Add a direct complex-valued probe test at a nonzero position. Recheck downstream references to the spatial-probe conclusion.

The overlap and light-energy estimates do not depend on this sign.

### P0 — The recorded verification suite cannot pass the supplied manuscript

**Location:** `check_paper.py`, section 6; `main.tex`, Figure 2 caption and Theorem 7(a); `tests/test_mutations.py`; `model/TESTS.txt`; README; Appendix A.

The checker calls

```python
require_once("-1008 d^2 < 0", "spacelike interval bound")
```

Its implementation uses `tex.count(needle)` and reports an error unless the count is exactly one.

The supplied manuscript contains the literal substring in both:

- Figure 2 caption, `\Delta s^2 \le -1008 d^2 < 0`
- Theorem 7(a), `(4d)^2 - (32d)^2 = -1008 d^2 < 0`

The count is two. The separately typeset TikZ annotation uses `\,` and is unnecessary to establish the failure.

The checker must produce a nonempty error list. This contradicts the recorded result

> `test_mutations.test_clean_manuscript_passes ... ok`

and consequently the assertion

> `24 tests passed`

for the supplied source combination.

`reproduce.py` also invokes the checker with `check=True`, so its advertised reproduction procedure would terminate at that step if it reached it.

Most mutation tests merely require some error to be returned. An existing unrelated error can satisfy these tests without demonstrating that their intended mutations were detected.

**Fix:** Check the figure caption and theorem independently, or parse their expected occurrences explicitly. Require mutation tests to verify the specific expected diagnostic. Regenerate the results, test report, and manifests from the corrected source combination.

This finding follows from literal source inspection and does not require executing Python.

### P0 — The abstract drops one of the two necessary exponential-tail hypotheses

**Location:** `main.tex`, abstract and Theorem 13, equations (27)–(29).

The abstract claims that

> “an exponential energy-tail bound \(B_{8w}(x)\le R\) forces early visibility”

The theorem requires

> “\(B_{8w}(x), B_{8w}(y)\le R\)”.

The omitted second cap is essential to the general result.

A counterexample can even preserve any chosen finite list of matched power moments, using the manuscript's own Theorem 12.

1. Take its quadrature pulse states \(\psi_N\) with characteristic functions \(C_N\) whose real parts converge uniformly to zero on the early delays and satisfy \(C_N(0)=1\).
2. Set \(y_N=(r+\psi_N)/\sqrt2\), with \(r\) the stationary reference.
3. Place a fixed member of the same moment-matched family, called \(x\), in an orthogonal spectator block. Its exponential norm is uniformly bounded because this block is fixed and finite. Its prescribed power moments agree with those of \(y_N\).
4. Write \(\phi_N=U_N(t)\psi_N\) and choose the detector effect
   \[
   P_N^\dagger P_N=
   \frac12\left(I+|r\rangle\langle\phi_N|
                    +|\phi_N\rangle\langle r|\right).
   \]
   Its eigenvalues belong to \(\{0,1/2,1\}\), so a contraction \(P_N\) exists.

The resulting probabilities are

\[
p_x(s)=\frac12,\qquad
p_{y_N}(s)=\frac12+\frac12\operatorname{Re}C_N(t-s).
\]

The early contrast tends uniformly to zero. The late contrast is always \(1/2\). Only the first state's exponential tail has been capped.

The actual theorem avoids this counterexample because it assumes both caps. For the particular symmetric plus/minus construction of Theorem 12, their exponential norms are equal, which also explains why one cap suffices within that narrower family.

**Fix:** State the two-input hypothesis explicitly in the abstract. Preserve the narrower observation about equal spectral distributions as a separate corollary.

### P1 — Circuit order independence is established more fully than relativistic covariance

**Location:** `main.tex`, title, abstract, Theorem 7(b), §8.

The abstract promises

> “identical reunited notebooks across boosts”.

The supporting proof invokes

> “disjoint tensor-factor commutation, invariance of \(E_k\Delta t-p_k\Delta X\), and basis-aligned XOR copying at the hub.”

These facts suffice to compare two orderings of the same scheduled gates. They do not supply a transformation law for the entire finite carrier-reference Hilbert space, the moving site basis, the hub reference, or the station interactions.

In particular, invariance of the plane-wave spacetime phase does not by itself imply equality of the time-evolution operators \(e^{-iH\Delta t}\) in two frame descriptions. A transformation of the spatial basis and the operational definition of the gates would also be needed.

Proposition 8 and §8 disclose much of this limitation honestly. The title and abstract should make the narrower interpretation equally clear.

**Fix:** Describe the result as a scheduled relative-coordinate Bell circuit with frame-dependent event ordering and order-independent statistics. Supply a complete transformation law before claiming physical apparatus covariance.

### P1 — Unit optical calibration is inaccessible to the stated purely off-diagonal rectangular pulse model

**Location:** `main.tex`, §6 opening construction and Theorem 9(b); `model/engine.py`, `ring_unit_calibrated_polynomial_check`.

The abstract polynomial result is correct. Its physical attainability needs qualification.

For the described sender control that couples only the sender hand to the modes, write the final state after the rectangular pulse as

\[
h|h_L\rangle+X.
\]

Conservation during the pulse gives

\[
0=E_{\rm em}
 +2\operatorname{Re}\left(\bar h\langle h_L|C_{\rm send}|X\rangle\right).
\]

Unit calibration forces \(\|X\|=1\), hence \(h=0\). The control expectation then vanishes, implying \(E_{\rm em}=0\). All mode energies are at least one, so \(E_{\rm em}\ge1\). This is a contradiction.

The companion code constructs algebraically unit-calibrated vectors by choosing the receiver phases to enforce equality. It does not construct the corresponding physical rectangular controls.

**Fix:** Explicitly identify Theorem 9(b) as an abstract extremal polynomial result outside the attainable exact-calibration regime of the stated off-diagonal pulse model. If other control terms are intended, define them and revisit the conservation argument.

### P1 — The finite-box approximation and smooth-packet constructions need a clearer interface

**Location:** `main.tex`, Theorem 1(b), Theorem 2(c), and the guarded autonomous margin-transfer remark in §3.

The smooth offset packet is an \(L^2\) state obtained by integrating the generalized momentum character. The finite-page target is instead

\[
\sqrt{f(p)}h(m)\Psi(p,m;t),
\]

built from an individual character on a discrete set of momenta.

Theorem 2(c) does not construct an approximation of an arbitrary specified smooth packet in its original Hilbert space. Its residual argument controls a different comparison vector and selected observables.

The guarded existence conclusion can survive this distinction because the radiation and coherence estimates hold uniformly in the offsets, including the central character. The manuscript should explicitly take that route.

**Fix:** Specify the central-character preparation used in the sequential approximation, distinguish its claims from smooth-packet convergence, and state exactly which observables are transferred. If arbitrary smooth-packet approximation is intended, supply the missing comparison construction.

### P1 — Several domain and continuity hypotheses need to be made explicit

**Location:** `main.tex`, Theorem 3(c), Theorem 4(d), Proposition 5(a), and §6.

- **Theorem 3(c).** The notation \(v_i(x(d_i))\) reuses a function previously defined on the time interval. For general prescribed continuous trajectories, the required lift is
  \[
  \widetilde v_i(x)=v_i\left(\frac{T}{\pi}\arccos x\right).
  \]
  This supplies the compactness argument directly. The continuous charged evolution used here should also be distinguished from the frozen-mesh evolution of Theorem 2(c).
- **Theorem 4(d).** State the guarded moment conditions and initial zero dial velocity directly in the theorem. Both enter its numerical proof. The scalar bound \(m/3\) must apply to every allowed joint dial configuration.
- **Proposition 5(a).** A single exact momentum page is a valid basis vector in a counting-measure page model. It is a generalized state in the continuous \(L^2\) representation. For the latter, use normalized translated momentum packets in the relative-momentum fiber to establish unboundedness.
- **Optical ring.** The receiver vector is defined with duration \(s\), although the chart-slack condition uses \(s+r\). Use \(r\) in the receiver exponential or explicitly assume equal durations. Clarify the operational meaning of negative free lag in the sequential comparison.

These corrections do not appear to require new central mathematical ideas.

### P1 — “Sharp” overstates the established optimality of several obstructions

**Location:** Abstract, Table 1, Figure 3 caption, §§6–7.

The abstract says

> “prove four sharp structural obstructions”.

Some results are exact, including the free-clock supremum, the carrier marginal, and the single-mode witness. The manuscript does not establish optimality of the quantitative optical-ring or early-count floors.

For example, in Theorem 9(a), the multiplier is chosen using \(\log(4/\eta)\). The contradiction only requires the multiplier at \(\rho\) to exceed \(2/\eta\). Choosing \(3/\eta\) instead already improves its numerical floor by the same argument.

The half-tick floor \(1/n^2\) is also strictly below the true minimum for even \(n\), including the advertised \(n=64\) case.

**Fix:** Replace the general optimality language with “explicit structural obstructions” and identify the particular equalities or optimal constants individually.

### P1 — The manuscript checker provides substantially less coverage than advertised

**Location:** Appendix A, README, `check_paper.py`, and `tests/test_mutations.py`.

The README describes

> “strict relative tolerances on all nonzero entries, checking Tables 1 to 4, schedule windows, provenance tags, and headline inequalities”.

The actual checker combines numerical parsing with fixed substring searches. Important limitations include the following.

- Table 1 is checked through selected literal strings and a row count. It does not verify every mathematical statement or association between rows and provenance tags.
- Table 3 uses a hardcoded schedule in the checker. The engine calculates station windows, without implementing the entire scheduled circuit.
- The provenance check largely verifies that certain tag strings occur somewhere in the document.
- The checker does not test the spatial-probe sign, the two-input tail hypothesis, or the dynamical phase against an independently evolved oscillator.
- Ward residuals are checked with relative tolerance as large as \(6\%\). This is compatible with their abbreviated printed precision, though it differs materially from the regeneration tolerance advertised elsewhere.
- `results.json` and `fixtures.json` originate from the same `build_all()` computations. Agreement between them supplies limited independent evidence.

The manuscript does disclose several analytical exclusions, particularly the missing full finite-page simulation. That disclosure should be retained.

**Fix:** Publish a field-by-field inventory, distinguish source-presence checks from numerical comparisons, and add independent regression tests for the signs, hypotheses, and state evolution central to the claims.

### P1 — Numerical readiness and portability are overstated

**Location:** `reproduce.py`, `model/engine.py`, README, and Table 4.

`compare_tree` applies relative tolerance \(10^{-9}\) to every stored nonzero numerical result. This includes residuals around \(10^{-16}\) and supposedly vanishing off-site probabilities around \(10^{-30}\).

Such quantities arise from floating-point cancellation. Different standard-library implementations, summation behavior, and elementary-function rounding can change their relative values substantially while preserving the underlying mathematics.

The engine also calls its floating-point Chebyshev polynomial evaluation “Exact”. Its stored argument is actually `2.0000000000000004`. This does not affect the reported benchmark precision.

The discrete bump interpolation estimates are legitimate mathematical constructions evaluated numerically. Ordinary floating-point evaluation supplies no validated enclosure of rounding error. The manuscript acknowledges the absence of interval arithmetic, although the field name `certified_interval_bound` suggests a stronger guarantee.

**Fix:** Compare theoretically zero residuals against explicit absolute accuracy budgets, use integer recurrence for the integer Chebyshev benchmark, and describe the interpolation calculations as floating-point estimates of analytical upper bounds. Specify the tested interpreter and numerical environment.

### P1 — Some public engine functions return benchmark-specific assertions outside their valid parameter domains

**Location:** `model/engine.py`, `normal_line_bounds`.

The function accepts arbitrary positive `q` and `G_hi`, but returns the constant `lipschitz_bound = 9.0 / 200.0` and labels results as \(G=2\) quantities even when the upper endpoint has been changed.

For example, at \(q=0.1\), the derivative at zero satisfies

\[
|K'(0)|
=\frac{\pi^2q^2}{8}\mathbb E|S_+-S_-|^2
\ge \frac{49\pi^2q^2}{32}
>0.15.
\]

The returned \(0.045\) bound is false for that permitted input.

The distributed benchmark uses the correct small charge, so its reported result is unaffected.

**Fix:** Restrict this function to its documented benchmark or compute the parameter-dependent derivative bound and label the upper coupling consistently.

### P1 — Imported physical inputs and calculated results need more precise provenance

**Location:** Table 1, Theorem 6, Proposition 10(b), §8, and `model/results.py`.

The manuscript correctly identifies the continuum visibility interval and the Chebyshev prefactors as inputs. However:

- No derivation or precise source location for the continuum visibility endpoint is supplied.
- The exact device-error quantity controlled by the imported Chebyshev bound should be specified. The divergence argument requires an upper bound covering the relevant reversal delays for the same calibrated device family.
- Optical-ring chart identification is explicitly `[Assumed]` in the body, although the corresponding summary row reports only `[Calculated]` and `[Model input / derived bound]`.
- The result files place some mathematical scope distinctions and proved facts under `[Assumed]`, including the separation of the two models and the maximally mixed marginal.

**Fix:** Separate calculated polynomial values, imported device inequalities, selected parameters, mathematical scope boundaries, and physical chart assumptions at the point where each is used.

### P2 — A numerical upper bound is rounded in the unsafe direction

**Location:** `main.tex`, guarded autonomous margin-transfer remark after Theorem 4.

The remark writes

\[
\mathbb E[H_{\rm light}(T)]\le0.049087.
\]

The cited displayed bound evaluates to

\[
\frac{\pi}{64}=0.04908738521234052\ldots,
\]

as recorded in both JSON files. The displayed decimal is rounded downward.

The underlying strict margin remains valid. The polarization estimate in the preceding proof can even support a stronger bound. The stated decimal nevertheless does not follow from rounding the cited expression.

**Fix:** Retain \(\pi/64\) or round upward to \(0.049088\).

### P2 — Carrier uniformity and disjoint-cell commutation need more precise wording

**Location:** Proposition 8.

For a general momentum-correlated state \(\sum_k c_k|k,-k\rangle\), the reduced carrier density matrix is diagonal in momentum. Every Fourier-site measurement therefore still gives

\[
\langle\ell|\rho_C|\ell\rangle
=\frac1n\sum_k|c_k|^2=\frac1n.
\]

Equal amplitudes are necessary for the maximally mixed density matrix. They are unnecessary for uniformity of this particular site measurement.

Also, operators supported on orthogonal cell subspaces commute at equal times by elementary block structure. The specific integer-tick result is that free evolution preserves exact translated cell support.

**Fix:** Distinguish the two notions of uniformity and state the support-translation result explicitly.

### P2 — Presentation and distribution issues

**Location:** `main.tex`, `extracted_pdf.txt`, README.

- The README calls `main.tex` standalone, but the required `recognitionphysics-paper` style is absent from the supplied file inventory.
- The extracted appendix shows `reproduce.py ^--from-scratch`, whereas the LaTeX and README give `--from-scratch`. This may be an extraction artifact.
- “Pages,” “accounts,” “pace,” and “guarded” are manuscript-specific terminology. Definitions are mostly recoverable, but conventional mathematical terminology would clarify several arguments.
- The extracted text loses some complex conjugation bars and mathematical layout. The LaTeX resolves the relevant ambiguities.

I found no identifiable Lean references, proof-assistant remnants, AI-system attribution, or unexplained software-project instructions in the scientific argument. No list of forbidden brands was supplied, so compliance with an unspecified blacklist cannot be certified.

## 4. What is solid

### 4.1. Independent rederivation of the coherent radiation phase

Suppress the mode index and consider

\[
c_m=e^{-|\alpha|^2/2}\frac{\alpha^m}{\sqrt{m!}}.
\]

Differentiation gives

\[
i\dot c_m
=-\frac i2\frac{d|\alpha|^2}{dt}c_m
+e^{-|\alpha|^2/2}
\frac{m\alpha^{m-1}}{\sqrt{m!}}i\dot\alpha.
\]

The creation contribution from the recoiling incoming momentum page carries the factor \(e^{-i\sigma\kappa n\cdot X}\). The incoming occupation coefficient simplifies according to

\[
\frac{\sqrt m}{\sqrt{(m-1)!}}
=\frac{m}{\sqrt{m!}}.
\]

Thus the creation term and free photon energy require

\[
i\dot\alpha=\kappa\alpha+D.
\]

The annihilation term carries the conjugate recoil phase and contributes \(\alpha\bar D c_m\).

Next,

\[
\frac{d|\alpha|^2}{dt}
=2\operatorname{Re}[-i\bar\alpha(\kappa\alpha+D)]
=-2\operatorname{Im}(\alpha\bar D).
\]

Hence

\[
-\frac i2\frac{d|\alpha|^2}{dt}
=i\operatorname{Im}(\alpha\bar D).
\]

The remaining scalar term from \(e^{-i\Phi}\) is \(+\dot\Phi\). Consequently,

\[
\dot\Phi=U_{\rm pair}+\sum_k\operatorname{Re}(\alpha_k\bar D_k).
\]

All signs and occupation factors hold. Direct polynomial differentiation handles zeros of \(\alpha\).

The coherent-state overlap becomes

\[
e^{i(\Phi_0-\Phi_1)}
\exp\left[-\frac{\|\alpha\|^2+\|\beta\|^2}{2}
+\langle\alpha,\beta\rangle\right],
\]

whose modulus is precisely \(e^{-\|\alpha-\beta\|^2/2}\).

For the smooth offset packet, the inverse Fourier representation is a translated compact envelope multiplying a normalized coherent vector at each offset. Summing the occupation probabilities and applying Plancherel preserves normalization and rigid translation.

**Finding:** Theorem 1 is sound within its prescribed-trajectory and finite-ray setting.

### 4.2. Positive cubature and guarded resource estimates

The supplied radial measure integrates angularly to

\[
d^4u=\pi^2\kappa\,d\kappa.
\]

It follows that

\[
\int e^{-\varepsilon\|u\|^2/2}\,d^4u
=\pi^2\int_0^\infty \kappa e^{-\varepsilon\kappa/2}\,d\kappa
=\frac{4\pi^2}{\varepsilon^2},
\]

and

\[
\int\frac{e^{-\varepsilon\|u\|^2}}{\|u\|^2}\,d^4u
=\frac{\pi^2}{\varepsilon}.
\]

Both normalizations are correct.

The binary overlap has one independent complex off-diagonal exponent. Including two smoothing moments gives four real components, so a five-node positive representation is a valid dimension bound under the invoked cubature result.

For \(Q=1/128,T=4\pi,\varepsilon=1\),

\[
\begin{aligned}
\frac{8Q^2T^2}{\pi}&=\frac{\pi}{128},\\
\frac{16Q^2T^2}{\pi}&=\frac{\pi}{64},\\
\frac{Q^2}{\pi}&=\frac1{16384\pi},\\
2Q^2\left(\frac T\pi+\frac{8T^2}\pi\right)
&=\frac1{2048}+\frac{\pi}{64}.
\end{aligned}
\]

These agree with the stored results. The visibility lower bound is approximately \(0.95042433\). The phase contribution has been included conservatively.

The finite-page residual strategy also has a valid foundation. The progression estimate follows from

\[
(\sqrt a-\sqrt b)^2\le|a-b|,
\]

and the occupation taper gives a residual controlled by first photon moments. Applying the square root of the light-cost operator before the triangle inequality correctly produces an \(O(\sqrt{\varepsilon_{\rm cut}})\) error. These calculations survive correction of the spatial-probe sign.

### 4.3. Independent rederivation of the clock identity

Set \(\theta=\pi t/T\) and \(\phi_d=2\pi d/n\). The geometric series yields

\[
|\psi_d|^2=
\frac{\sin^2(n\theta/2)}
{n^2\sin^2((\phi_d-\theta)/2)}.
\]

The squared pointer error is

\[
(\cos\phi_d-\cos\theta)^2
=4\sin^2((\phi_d+\theta)/2)
\sin^2((\phi_d-\theta)/2).
\]

Multiplying and summing cancels the denominator:

\[
\mathrm{MSE}=
\frac{4\sin^2(n\theta/2)}{n^2}
\sum_{d=0}^{n-1}\sin^2((\phi_d+\theta)/2).
\]

For \(n\ge2\), the sum is \(n/2\), since the first Fourier harmonic sums to zero. Therefore

\[
\boxed{\mathrm{MSE}=\frac2n\sin^2(n\theta/2)}.
\]

The singular cases follow by continuity. At \(t=T/n\), the expression attains \(2/n\).

The launch energy independently follows from

\[
\frac1n\sum_{k=0}^{n-1}\frac{\pi k}{T}
=\frac{\pi(n-1)}{2T}.
\]

For the returning rotor, the active portion reduces to

\[
2\cos\theta\sin\theta(2\cos^2\theta-1)
=\tfrac12\sin4\theta.
\]

Every sign, normalization, and factor holds.

The coupled convergence proof is also valid on a fixed finite page box with the continuous pointer lift specified above. An elementary uniform-continuity estimate makes the expected squared residual tend to zero. Unitarity then controls the norm error uniformly over the fixed duration.

The reported clock errors \(0.1820,0.1316,0.0827\) agree with the stored numerical outputs. They concern one momentum block at one interior probe time.

### 4.4. Massive current and energy budget

Writing \(E_p=E_m(p)\), the conservation identity follows directly from

\[
(p-q)\cdot\frac{p+q}{E_p+E_q}
=\frac{E_p^2-E_q^2}{E_p+E_q}
=E_p-E_q.
\]

For distinct momenta, the mass-shell difference is strictly spacelike. Conservation within the span forces equal coefficients of the two four-momenta. Time normalization then fixes their common value. At equal momenta, the span is one-dimensional and normalization is sufficient.

The large-mass rescaling in Theorem 4(b) also works at \(\|v\|=1\). The rescaled energy limit is one.

For the transverse form bound, each mode gives

\[
|\langle W_k\rangle|
\le \frac12\kappa_\ell\langle m_k\rangle
+\frac{2S_k^2}{\kappa_\ell}\|u\|^2,
\qquad
S_k^2=\frac{g_\ell Q^2}{2\kappa_\ell}.
\]

Summing the four polarization-sign combinations yields

\[
C=4Q^2\sum_\ell\frac{g_\ell}{\kappa_\ell^2}.
\]

The longitudinal transfer is a sum of Gram-form squares when the self terms are included as specified. Its positivity and upper bound are justified.

For two active charges,

\[
P\le 2m(2/\sqrt3-1)<m/3.
\]

Combining the conserved Hamiltonian expectation with the initial pair contribution gives

\[
C+C/4=\frac5{16384\pi}.
\]

The numerical evaluations at \(m=12,n=32,K=0.01\) are

\[
H\ge-4.000077712\ldots,
\qquad
\text{upper budget}=19.510097140\ldots.
\]

These agree with Table 2 and both numerical files.

The energy bounds do not establish a uniformly bounded-energy approximation as \(m,n\to\infty\). Their dependence on both resources is explicit.

### 4.5. Independent rederivation of single-line calibration and the commutator

For pulse time \(\tau\in[0,2\pi]\), put

\[
D(\tau)=\sqrt{G/2}\,qS\,\frac{\sin\tau}{2}.
\]

The oscillator solution gives

\[
\operatorname{Re}(\alpha\bar D)
=-\frac{Gq^2|S|^2}{8}\sin\tau
\int_0^\tau\sin(\tau-u)\sin u\,du.
\]

The convolution integral is

\[
\frac12(\sin\tau-\tau\cos\tau).
\]

Furthermore,

\[
\int_0^{2\pi}\sin^2\tau\,d\tau=\pi,\qquad
\int_0^{2\pi}\tau\sin\tau\cos\tau\,d\tau=-\frac\pi2.
\]

The phase per propagation sign is therefore

\[
-\frac{Gq^2|S|^2}{16}\frac{3\pi}{2}
=-\frac{3\pi Gq^2|S|^2}{32}.
\]

Summing both signs gives the claimed coefficient \(-3\pi/16\).

At the pulse end,

\[
\int_0^{2\pi}e^{iu}\sin u\,du=i\pi,
\]

so the final amplitude per sign is \(\sqrt{G/2}\,q(\pi/2)S\). The two signs give the stated coherent-overlap exponent. Their complex cross-overlap contributions cancel in the imaginary part, and charge-label symmetry removes the sine of the dynamical phase difference after averaging.

The aperture estimate gives

\[
|S_+-S_-|\ge4\cos(1/2)>7/2.
\]

Thus

\[
K(2)\le e^{-49\pi^2q^2/16}
<e^{-8\pi q^2},
\]

which proves existence of a calibration coupling by continuity.

For the commutator, the vacuum two-interaction amplitude is

\[
2a(s)a(t)\cos(z_A-z_B)e^{i(t-s)}.
\]

Subtracting the reversed product doubles its imaginary part. At the specified pulse times the result is

\[
\frac{Gq^2}{4}\cos(z_A-z_B)>0.
\]

Every sign and factor checks. The center and edge values in the numerical files agree with this formula.

This is a genuine counterexample to inferring free-picture microcausality from separation-independent completed fringe visibility in the stated shared-mode model.

### 4.6. Bell circuit and all-trials CHSH arithmetic

The five-turn source matrices give the advertised state. In particular,

\[
U_0U_1=
\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad U_1^2=I.
\]

These identities produce the required relative sign correction in the source and the conditional flip in the relay.

For the balanced branch state, the relevant real correlations are

\[
\langle ZZ\rangle=1,\qquad
\langle XX\rangle=V,\qquad
\langle ZX\rangle=\langle XZ\rangle=0.
\]

The individual ideal means vanish. With real reflection analyzers and fair independent settings, equation (18) has the correct normalization \(1/16\).

For a true outcome \(a\in\{-1,+1\}\),

\[
\mathbb E[\widetilde a\mid a]
=(1-\eta)+\eta(1-2\delta)a.
\]

Independent reporting channels consequently give

\[
\widetilde E_{st}
=(1-\eta)^2+\eta^2(1-2\delta)^2E_{st}.
\]

The CHSH coefficient sum is \(1+1+1-1=2\), accounting for the factor \(2(1-\eta)^2\).

At the benchmark,

\[
S_{\rm obs}=0.02+0.777924\,\frac{42+40V}{29}.
\]

| Visibility | Recalculated \(S_{\rm obs}\) | Manuscript claim |
|---|---:|---:|
| \(0.91\) | 2.12307730 | \(\ge2.1230\) |
| \(15/16\) | 2.15258476 | \(\ge2.1525\) |
| \(e^{-8\pi q^2}\) | 2.21954430 | \(\ge2.2195\) |
| \(0\) | 1.14664855 | \(\approx1.1466\) |

The downward-rounded headline margins are correct. The critical-efficiency calculation also gives approximately \(0.84827\) at the calibrated target.

The supplied 16-row table has the expected normalization, conditional correlations, and no-signaling marginals. The reported probability for outcome zero on either wing is \(0.55\), independently of the distant setting.

The interval calculation is likewise correct:

\[
4^2-32^2=-1008,
\]

and the two boosted station windows are \([8d,13d]\) and \([32d,37d]\), with gap \(19d\).

### 4.7. Carrier partial trace and half-tick leakage

Orthogonality of the reference labels removes all off-diagonal carrier terms. The equal-amplitude carrier marginal is exactly \(I_C/n\) at every real time.

At a half-tick, \(z^n=-1\), giving

\[
P_n(\ell,t)
=\frac4{n^2|1-z|^2}
=\frac1{n^2\sin^2\!\left(\pi(\ell-\sigma t/d)/n\right)}
\ge\frac1{n^2}.
\]

For even \(n\), the actual minimum is

\[
\frac1{n^2\cos^2(\pi/(2n))}.
\]

At \(n=64\), this evaluates to approximately \(0.00024428775\), matching the fixtures and the printed approximation.

### 4.8. Optical-ring bounds and single-mode witness

For Theorem 9(a), Cauchy–Schwarz and

\[
(1-\rho^{j+1})^2\le(j+1)(1-\rho)
\]

give the claimed radial-continuation estimate. The disk multiplier has the correct boundary arc and sign. The mesh transfer follows from

\[
|e^{-ia}-e^{-ib}|^2\le2|a-b|.
\]

The unit-calibration polynomial reduction also has the correct parity cancellation and derivative \(Q'(1)=E_{\rm em}-1\). Its physical attainability is subject to the issue in Section 3.

For the single-mode Hamiltonian, eigenvalues \(2,-1\) yield the mode amplitude

\[
\frac{\sqrt2}{3}(e^{-2i\pi/3}-e^{i\pi/3})
=-\frac{2\sqrt2}{3}e^{i\pi/3}.
\]

The probability is \(8/9\). The receiver encounters a unique transmitting intermediate mode, so the sequential probability is

\[
(8/9)^2=64/81.
\]

The opposite ordering produces zero. Intermediate dephasing in the stated energy basis leaves the transmitting population unchanged.

The reporting gap is

\[
0.89(0.80)(64/81)=0.562567901\ldots.
\]

The benchmark Chebyshev recurrence independently gives

\[
T_{30}(2)=72\,010\,600\,134\,783\,751,
\]

and therefore

\[
\frac{4(4000\cdot30)^2}{T_{30}(2)}
\approx7.99882238\times10^{-7}.
\]

The weaker elementary estimate also lies below \(1/2000\).

The conditional divergence argument is valid. Any bounded-energy subsequence with fixed positive calibration and fixed reversal arc would contradict a discrepancy upper bound tending uniformly to zero. Conservation then forces the sender control norm to diverge as well.

The numerical usefulness of the general discrepancy floor is limited. The stored example with \(T=0.25,E=2,\eta=0.9\) gives a probability floor around \(5.25\times10^{-142}\). Its mathematical positivity provides little practical experimental sensitivity.

### 4.9. Analyticity, information hiding, and finite differences

The finite-generator identity-theorem argument is valid. The half-plane multiplier in Theorem 11(b) has the correct damping sign, and the estimate

\[
\|(I-e^{-yA})x\|^2\le yW
\]

follows eigenvalue by eigenvalue for \(A\ge0\). The result concerns absolute click probabilities.

Theorem 12 correctly distinguishes those probabilities from differences between messages. For real \(f\), the even spectral density gives

\[
\operatorname{Re}C(u)=\int f(x+u)f(x)\,dx.
\]

Disjoint support makes this vanish on the stipulated early interval. The reference-state interference and its normalization give

\[
p_+(s)-p_-(s)=\operatorname{Re}C(t-s).
\]

Positive finite quadrature with the stated finite moment constraints is justified by the same integrable-vector cubature principle invoked earlier. Matching the first moment supplies a common Lipschitz constant. The advertised frequency count is a valid upper bound.

The noisy near-arrival contrast calculation is correct:

\[
(0.90-0.01)(0.98)(0.90)=0.78498.
\]

For Theorem 13, each difference introduces two sesquilinear terms and a factor \(1/16\). With \(h=w/(2n)\), the required spectral weight increases by \(16nh=8w\). Consequently,

\[
|\Delta_h^nf|\le 2R^2(1/8)^n.
\]

The induction in equation (28) has the correct coefficients. At \(j=2n,k=0\), the second factor reduces to

\[
2^{-n}(5/4)^{2n}=(25/32)^n.
\]

Thus equation (29) follows exactly. Each backward step moves the candidate time earlier by at least \(w/2\), so the iterative construction terminates after finitely many steps. Taking the minimum of the finitely many resulting positive thresholds supplies a dimension-independent preset test.

For the displayed example, \(C=8,n=15\) gives

\[
d=\frac{0.5}{2\cdot9^{15}}
=1.2142339374\times10^{-15},
\]

in agreement with the JSON data and Table 4.

The 48-mode bump interpolation calculation is internally consistent:

\[
4.87359464\times10^{-5}
+\frac{2(1.34689404)}{40000}
=1.16080649\times10^{-4}.
\]

The manuscript appropriately states that these truncations do not implement the exact moment-matched quadrature theorem.

### 4.10. Attribution and source consistency

The manuscript attributes the coherent-state framework, finite quantum clocks, Bell inequalities, detector inefficiency analysis, cubature results, harmonic-measure methods, and positive-energy localization background. I found no clear instance in which the supplied text improperly claims ownership of an identifiable standard theorem.

The numerical entries inspected in Tables 2 and 4, the Bell margins, single-line calibration values, and optical-ring quotations agree with the supplied numerical files at their displayed precision, subject to the rounding and verification issues already identified.

## 5. Confidence

These probabilities express my assessment of the precise claim in each row of Section 2. For imported and physical premises, they express confidence in applicability based solely on the supplied evidence.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Coherent radiation, cubature, and guarded bounds | 99% | The oscillator equation, measure normalization, and resource estimates check independently. |
| 2. Finite-page theorem as printed | 0% | An explicit initial-state counterexample disproves the probe conclusion. |
| 3. Autonomous finite Fourier clocks | 99% | Exact trigonometric calculation and credible fixed-box convergence proof. |
| 4. Massive current and energy accounting | 98% | Algebraic identities and quadratic-form constants check under the operative preparation hypotheses. |
| 5. Single-line calibration and commutator | 99% | Independent pulse integration confirms the phase, overlap exponent, and commutator factors. |
| 6. Scheduled Bell circuit calculation | 99% | Source matrices, conditional correlations, independent reporting law, numerical margins, and kinematics agree. |
| 7. Carrier marginal and leakage | 99.9% | Direct partial trace and finite geometric-series identities. |
| 8. Optical-ring mathematical results | 98% | Polynomial arguments and single-mode calculation check, with conditional divergence correctly dependent on the upper-bound premise. |
| 9. Applicability of imported bounds | 50% | The underlying device and continuum derivations are absent. This is a neutral evidentiary assessment. |
| 10. Physical boosted-apparatus identification | 10% | No operational carrier localization or complete transformation law is supplied. |
| 11. Analyticity, matched-moment hiding, and two-input tail obstruction | 98% | The analytical proofs and finite-difference recurrence check. The abstract's unrestricted one-input version is false. |
| 12. Supplied reproduction and all-passing test claim | 0% | The clean manuscript deterministically violates a literal checker requirement. |

**Work as a whole: 0%.** This is the probability that all advertised mathematical and reproduction claims hold simultaneously for the manuscript and companion sources exactly as supplied. The explicit counterexamples determine that assessment. It should not be interpreted as the fraction of useful mathematics in the manuscript.

## 6. What would change my mind

### Toward acceptance

1. Correct the Fourier-probe sign throughout Theorem 2(c) and provide a numerical regression test that distinguishes the two complex conjugate answers.
2. Restore both exponential-tail hypotheses in the abstract and every general summary.
3. Repair the manuscript checker, regenerate the verification inventory, and demonstrate a passing clean-source reproduction with mutation-specific diagnostics.
4. Clarify the finite-character versus smooth-packet comparison and the order of limits in the autonomous preparation.
5. State the unattainability or additional control requirements for exact optical unit calibration.
6. Restrict the relativistic claim to the demonstrated scheduled circuit comparison, unless an operationally local, frame-consistent carrier and detector construction is provided.

Those changes would make acceptance with narrowed scope a realistic outcome. Independent implementation of a small coupled recoil, photon, and clock box would materially strengthen engineering confidence.

### Toward a stronger physical verdict

I would require a common experimental specification with independently localized station operations, a transformation law for the apparatus and its records, quantitative control of between-tick propagation, and an experimentally identifiable energy and noise calibration. A physical Bell claim would additionally require observed all-trials statistics and a justified treatment of setting independence and finite-sample uncertainty.

### Toward a more negative verdict

Evidence that the guard moments cannot be realized with the required overlap exponents, failure of the corrected finite-page residual estimate, or a counterexample to the two-input exponential-tail theorem would undermine the surviving mathematical core. Failure of the imported device bounds under their intended hypotheses would remove the corresponding engineering tradeoff claim.

## 7. Not checked

- I inspected the supplied `MANIFEST.txt`, `main.tex`, `extracted_pdf.txt`, README, license, requirements, checksum list, reproduction script, manuscript checker, both model Python files, both JSON files, stored test report, and both test modules.
- I could not execute Python, regenerate numerical quadratures, run the matrix exponentials, execute the test suite, or recompute file digests. The checker contradiction was established by static inspection.
- I could not confirm that the hexadecimal digests correspond to the inline file contents or that the stored test report was generated from these exact inputs.
- I could not inspect the original rendered PDF or compile the manuscript with its missing house style. Extraction artifacts were assessed against the supplied LaTeX.
- I could not verify the contents or availability of the cited external preprints, the imported visibility endpoint, the Chebyshev device prefactors, or the exact bibliographic accuracy of every reference. The supplied citation keys and bibliography appear internally connected.
- I could not independently validate the continuum numerical integrals, quadrature error enclosures, or convergence of the particular fixed spectral sampling prescription to continuum moments.
- I could not check laboratory feasibility, physical current identification, detector performance, realization of the assumed chart rules, or empirical relativistic locality.
- I could not certify compliance with any external forbidden-brand list or unpublished editorial requirements because none was supplied.
