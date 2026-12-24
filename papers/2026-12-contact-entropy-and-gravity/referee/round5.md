<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T07:29:50.553007+00:00, input_sha256=dfaba38ca2c407c41495c74b3e38af124327b15a546577406907601b8e0a8fcb -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The entropy identity, positive tensor expansion, Lorentz-invariance classification, delay theorems and conditional return theorems survive my mathematical checks. The manuscript does not establish a new gravitational interaction, derive its coupling, or demonstrate that its source assumptions govern physically realizable launches. The most important defect is the incompatible presentation of escape and complete return in Figure 3, where a theorem is applied to a source that violates its hypotheses. The numerical examples agree with the supplied results at their printed precision, but the general-purpose numerical safeguards have demonstrable limitations. The mathematical results merit publication after correction of the physical interpretation and numerical claims.

## 2. Claims

I use the following hypothesis groups to state the scope of the results precisely.

- **P — Packet hypotheses.** Finite lists of nonzero complex pairs, with positive energies and future-null momenta defined by (2), equal total four-momentum \(P\), and \(m^2=P\cdot P>0\). The signal is exactly (5)–(6), with normalized solid-angle measure, coherent addition before squaring, and the specified value at coincidence. Logarithms are natural.
- **D — Delay hypotheses.** A continuous function \(f\) into the real Hilbert space of square-integrable two-component sky signals, supported in an interval of length \(T>0\). Its integral is \(X\), with \(\Gamma=\|X\|^2\). The quadratic energy law has constant \(G>0\). The total rate of the completed experiment is exactly \(f(u)-f(u-s)\).
- **Q — Counting hypotheses.** Positive frequency measures on \((0,\infty)\), quanta of energy \(\hbar\omega\) with \(\hbar>0\), equality of their mean energy to \(W(s)\) for every delay, and a single positive measure \(\nu\) of finite first frequency moment satisfying (24) for every delay.
- **R — Return hypotheses.** A point launch of rest-frame energy \(M\), a final event \((D,\mathbf y)\) with \(D>|\mathbf y|\), and a causal diamond between them. A finite symmetric tensor measure and finite positive escape measure obey (30) for every constant covector and \(C^1\) test function, with future-causal or zero final momentum. Every null contraction in (R2) is future causal. The retarded-time pushforward in (R3) has a density, and the total signal (31) has the stated absolutely continuous representative and joint measurability. Equation (32) holds with positive \(G\) and finite escaping energy. The initial trace is (33) for a positive angular energy measure of mass \(M\) and zero first moment. The launch cost is excluded.

The physical content of D, Q and R is explicitly **ASSUMED** in the manuscript. No empirical validation of those premises is supplied.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Crossing probabilities are normalized, and the sky product of two unit rays is the logarithmic kernel (9). | PROVED | §§2–3, Lemmas 1–2, Proposition 3 | The table requires P. The kernel calculation requires only unit directions, the specified response and sky measure. Both derivations hold. |
| 2 | The balanced squared signal equals the Shannon entropy difference, reducing to \(4m^2h(p)\) for two rays. | PROVED | §4, Theorem 4, Corollary 5 | P, and for the corollary the displayed two-by-two unitary with \(p=|\beta|^2\). A general two-dimensional unitary differs from this form by an irrelevant overall phase. No entropy inequality is assumed. |
| 3 | The positive tensor series detects precisely changes of angular energy distribution, with the stated tail and isolated-direction bounds. | PROVED | §5, Theorem 6, (14), Proposition 7 | P. The isolated-direction bound additionally requires net energy \(\delta\) at \(\mathbf p\) and all other directions satisfying \(\mathbf p\cdot\mathbf q\le1-g\), \(0<g\le1\). The finite-support qualification matters. |
| 4 | Lorentz invariance determines the continuous pair comparison up to scale and affine terms. | PROVED | §6, Theorem 8 | A single continuous real \(F\) on \([0,1]\), the ordered quadratic sum (16), and invariance for every balanced configuration on a common great circle under every perpendicular subluminal boost. The restricted starting class carries substantial content. Within that class the proof is complete. |
| 5 | The crossing table describes an encounter-weighted sampling experiment, and \(\Gamma\) calibrates gravitational memory with \(G=G_{\mathrm N}/c^5\). | IDENTIFIED | §§2–3, §7.1 | The sampling interpretation requires the stated common densities, cross sections and overlap, plus energy weighting. The gravitational interpretation imports the linear memory response and gravitational flux formula. Pair frequencies, angular strain and integrated radiated energy would test these identifications. |
| 6 | The outgoing energy reaches an exact plateau, and its signed deficit has area \(G\Gamma\). | PROVED | §7.1–7.2, Proposition 9, Theorem 10 | D. Proposition 9 alone needs an absolutely continuous change with square-integrable rate confined to an interval of length \(T\). Exact waveform repetition is essential to Theorem 10. |
| 7 | The spectrum is uniquely determined and the completed mean count grows logarithmically exactly when \(\Gamma>0\). | PROVED | §7.3, Theorem 11 | D and Q. The common spectrum and exclusion of zero frequency carry the physical burden. The stated quantitative error bound holds. |
| 8 | Two incommensurate delay measures determine the common spectrum. | PROVED | §7.3, Proposition 12 | All \(\mu_s\) must be positive and \(\sigma\)-finite on \((0,\infty)\), satisfying the cross relation for every \(s,t>0\). The moment bound additionally requires \(\sup_s\int\omega\,d\mu_s\le K\). The proof does not infer consistency of arbitrary data from two observations. |
| 9 | The vacuum probability decays as a power of delay. | IDENTIFIED | §7.3, abstract | D and Q, \(\Gamma>0\), and an ideal coherent state with vacuum probability \(e^{-N}\). The asymptotic implication is valid. The state identification needs a count-distribution or field-coherence measurement. Mean energy alone cannot establish it. |
| 10 | Every atomic component of the prescribed launch energy escapes along its original null ray, giving the sharp surviving-energy bound. | PROVED | §8.1–8.2, Theorem 13, Corollary 14, Proposition 15, Appendix A | R. The sharpness example takes two opposite beams of total energy \(a>0\) and a uniform component of energy \(d\ge0\). The proof does not assume the escape equality. It does assume finite post-launch derivative energy arbitrarily close to launch. |
| 11 | The tension source gives the stated signal, multipole sum and cone price, including divergent atomic price and zero uniform price. | PROVED | §8.3, Proposition 16 | The specific source (38), \(M,D>0\), no escape, final event \((D,0)\), and a probability measure over axes. The single-axis signal requires \(|\mathbf n\cdot\mathbf p|<1\). The cone expression is finite for \(0<\alpha\le90^\circ\), with the zero-angle case interpreted by a limit. Only the zero-price members satisfy R4. |
| 12 | Complete energy return requires uniform launch energy and zero signal. | PROVED | §8.4, Theorem 17 | R and \(\ell=0\). Conservation and the zero-price condition force a constant signal with zero time integral. Recovering the launch distribution then uses the ring transform and the specified zeroth and first moments. |

Two subsidiary arguments are **ARGUED** rather than developed as separate proofs. The displaced-reversal extension in §7.2–7.3 is valid with the stipulated direction-dependent delay and directional spectral assumptions. The diffuse infinite-price construction following Proposition 16 is also valid, although its inductive choice of cone widths deserves another sentence explaining how later cones preserve earlier coefficient bounds.

The numerical tests provide example-level support. They do not establish any of the general theorems.

## 3. Problems

### P0 — Figure 3 applies the beam theorem to an excluded source

**Location:** `main.tex`, §8.3, Figure 3 caption and Proposition 16, also `pdf_text`, pp. 14–16.

The subsection introduces the tension history with:

> The fronts lose energy to the strip as it stretches, reach zero at \(t=D/2\), turn, and return at \(t=D\) with all the energy. Nothing escapes.

The caption then says:

> By Theorem 13 an energy equal to that of each beam escapes along its original ray, drawn solid.

The source calculation states:

> This is (30) with \(\lambda=0\) and \(P'=P\).

The manuscript subsequently acknowledges:

> Every history in this family returns all the energy, so \(\ell=0\), and (32) admits it only if the price is zero. A single axis fails without limit.

These cannot describe one admissible history. For the illustrated single axis, the post-launch derivative energy diverges, violating R4. Theorem 13 therefore cannot establish actual escape for that source. Moreover, full return and escape of the original energy would violate conservation.

**Fix:** Separate the inadmissible tension-return construction from the escape requirement imposed on admissible histories. If both are drawn, identify them explicitly as mutually exclusive alternatives. Remove the implication that Proposition 16 constructs a history exhibiting both.

The contradiction is in the interpretation of the figure. It does not invalidate the proof of Theorem 13.

### P1 — The post-launch energy condition leaves the final boundary uncontrolled

**Location:** `main.tex`, abstract, §8.1, (31)–(32), §9.

The abstract says:

> All energy radiated afterwards, under the same law at every time scale, must be covered by the energy that escapes.

R4 actually integrates only over
\[
0\le u\le k_{\mathbf n}(x_{\mathrm f}).
\]

R3 requires absolute continuity on this same closed interval. Neither condition matches the final interior trace to a subsequent signal. A jump immediately after the interval is outside the stated integral.

There is a concrete example within the manuscript's source constructions. Superpose:

1. Two opposite beams of total energy \(a>0\) escaping at the origin.
2. A returning tension source of energy \(d>0\) distributed over a nonuniform cone with half-angle \(60^\circ\).

The interior has \(\lambda=0\) for the second component, and its price is
\[
\frac{d^2}{D}\left(\frac94\ln3-1\right).
\]
Choose \(D\) so that \(G\) times this quantity is at most \(a\). The combined history satisfies the stated interval price condition. The returning component has identical initial and terminal traces by (35), and this trace is nonzero on a set of positive sky measure. Beyond the final event, its interior density disappears. A continuation by a body at rest supplies no compensating transverse stress.

Consequently, the written assumptions permit an uncharged terminal discontinuity if interpreted as a complete outgoing history.

**Fix:** Specify that the energy accounting concerns only the modeled interval, or impose a continuation and finite derivative-energy condition through the final event. State whether the cost of gathering is included. The necessary return results remain valid under the stronger condition.

### P1 — The imbalance estimator can accept a catastrophically inaccurate sky strength

**Location:** `model/engine.py`, `imbalance_estimate`, `gamma_from_pairs`, `answer`; `README.md`, “Limits of the arithmetic”; `tests/test_model.py`.

The README honestly calls this a first-order estimate without a proven bound. Its failure can nevertheless be much larger than the random tests suggest.

Consider the exactly representable binary inputs
\[
u=2^{40},\quad v=2^{-40},\quad
h=(1+i)/2,\quad q=1+2^{-52},
\]
\[
A=((u,0),(0,v)),
\qquad
B=((qhu,qhv),(-\bar h u,\bar h v)).
\]

At \(q=1\) this is a balanced unitary mixing with \(m^2=1\) and \(\Gamma=4\ln2\). Write \(r=q^2\). For the perturbed input the tables of unnormalized products are
\[
AA=\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix},
\quad
AB=\frac14\begin{pmatrix}r&1\\r&1\end{pmatrix},
\quad
BB=\begin{pmatrix}0&r/2\\r/2&0\end{pmatrix}.
\]

The code's entropy expression gives \(2(1+r)\ln2\), approximately \(2.77\). Its imbalance estimate is approximately \(3.0\times10^{-15}\), easily passing the acceptance threshold.

But the extra energy on the first outgoing ray is
\[
\Delta E=(r-1)(u^2+v^2)/4\approx2^{27}.
\]
The triangle inequality for the actual sky signal gives
\[
\Gamma_{\rm actual}
\ge
\left(\sqrt{4/3}\,\Delta E-\sqrt{4\ln2}\right)^2
>2.4\times10^{16}.
\]

This calculation follows directly from the supplied formulas. I did not execute the example.

The entropy theorem is unaffected because the perturbed packet is unbalanced. The engineering problem is accepting the input as sufficiently balanced for a reliable answer. The estimator measures discrepancies of invariant products, whereas the unbalanced sky norm can be extremely frame-dependent.

**Fix:** Offer a strict exact-balance mode. For approximate inputs, incorporate a frame-sensitive energy-momentum discrepancy check or compute the full kernel expression at adequate precision. Add the above family to the refusal tests.

### P1 — Exactly balanced inputs can overflow an unnecessary intermediate conversion

**Location:** `model/engine.py`, `gamma_from_pairs`, `imbalance_estimate`; `README.md`.

The README states:

> When the totals agree exactly, only the last rounding is left.

The implementation ends `imbalance_estimate` with multiplication by `float(m2)`, even when every discrepancy vanishes.

Use the balanced family already present in `test_tiny_changes_with_exactly_equal_totals`, now with
\[
u=2^{300},\qquad v=2^{-300}.
\]
Its invariant square is approximately \(2^{1200}\), outside binary64 range. Its desired result is approximately
\[
16(1+1198\ln2),
\]
comfortably within range.

The unnecessary conversion of \(m^2\) prevents the advertised calculation from completing. The adaptive decimal stopping criterion also lacks a demonstrated correctly-rounded-output guarantee.

**Fix:** Return zero immediately for exact balance in the estimator, and avoid converting an unscaled invariant to binary64. Restrict the rounding claim to the accuracy actually demonstrated or supply an error analysis.

### P1 — The numerical coincidence convention depends on floating-point frame orthogonality

**Location:** `model/engine.py`, `ray_signal`; `tests/test_model.py`, `test_signal_next_to_the_ray`; `main.tex`, (5).

The manuscript sets \(\kappa(\mathbf n,\mathbf n)=0\). The code tests whether the numerically computed transverse squared length is zero. An approximately orthonormal floating-point frame can leave a nonzero residual transverse projection for identical input directions.

For example, take `a = n = (0.6, 0.8, 0.0)` and the frame constructed with
```
b = (0.8*0.8, -0.6*0.8, -0.6)
e = (-0.48, 0.36, -0.8)
```
The first transverse dot product has a rounding residual. Normalizing by its squared modulus can produce a response of modulus approximately two.

The existing coincidence test uses coordinate axes, where the residual vanishes exactly. This issue has measure zero in the analytic sky integral but can matter for pointwise evaluations.

**Fix:** Check identical direction vectors explicitly before computing the projection. Add oblique coincidence tests while preserving the nonzero near-coincidence limit.

### P1 — The launch identification must remain distinct from actual source flow

**Location:** `main.tex`, abstract, §8.1, §8.2, §9.

The manuscript explicitly states:

> We do not require separately that the flow of energy in \(\Theta\) near the origin has this distribution.

Its sharpness example then represents the uniform part by a stationary body. Nevertheless, the physical wording repeatedly describes \(\mu\) as energy actually launched in particular directions.

The mathematical result concerns atoms of the measure representing the initial signal, subject to its moment constraints. The stationary-body construction proves that this representation alone does not establish actual outward transport of the uniform component.

**Fix:** Retain the explicit qualification in the abstract and physical conclusions. If actual launch flux is intended, formulate an independent initial-flux condition and verify it for the source examples.

### P2 — Cone endpoint and observer geometry need explicit conventions

**Location:** `main.tex`, Proposition 16, (37), Table 3.

At \(\alpha=0\), expression (37) contains division by zero. The surrounding text and code correctly give the extended limit \(+\infty\). State the open lower endpoint for the finite formula.

Table 3 leaves a reflection ambiguity in the outgoing \(xz\)-plane geometry. The model uses the first outgoing direction \((0.96,0,-0.28)\). Its reflected alternative need not give the same missing-ray column for the specified observer axis.

**Fix:** Record both conventions explicitly.

### P2 — Verification and provenance descriptions could be more exact

**Location:** `README.md`, `check_paper.py`, `model/fixtures.json`, `main.tex`, “Reproducing the numbers.”

The 13 formula strings include two overlapping strings from (27). The 29 evaluations are evaluations of handwritten Python transcriptions. The README discloses this limitation correctly.

The 90-digit comparison checks the full computed count before the plotted coordinates are rounded to three decimal places. The printed coordinates themselves plainly cannot have \(10^{-13}\) accuracy.

The main results file separates calculated quantities, model-dependent laboratory quantities and assumptions correctly. The fixtures flatten that classification, including the laboratory values and surviving-energy limits.

**Fix:** Describe the comparison as one of unrounded computed values, and include units and provenance metadata in standalone fixtures.

## 4. What is solid

### 4.1 Independent calculation of the kernel and entropy identity

I rederived the central calculation from (5).

Choose the polar axis along the first ray. Its response in the projected frame is \(1+z\). For the second ray put \(x=\mathbf a\cdot\mathbf a'\) and
\[
y=zx+\sqrt{(1-z^2)(1-x^2)}\cos\phi.
\]
Then
\[
\Re\kappa
=\frac{2(x-zy)^2}{(1-z^2)(1-y)}-(1+y).
\]

Expanding \(x-zy=(x-z)+z(1-y)\) gives the ring mean
\[
\frac{2|x-z|+4z(x-z)+2z^2(1-zx)}{1-z^2}
-(1+zx).
\]
At \(x=z\) the potentially divergent reciprocal term has zero coefficient, so it must be removed before averaging. The proof handles this correctly.

After collecting terms, this is precisely (8). The remaining two integrals are
\[
I_1=\int_{-1}^x\frac{x-z}{1-z}\,dz
=1+x+(1-x)\ln\frac{1-x}{2},
\]
\[
I_2=\int_{-1}^1(1-z)(1+2x+zx)\,dz
=2+\frac{10x}{3}.
\]
Hence
\[
2I_1-\frac12I_2
=1+\frac{x}{3}+2(1-x)\ln\frac{1-x}{2}.
\]

The normalization \(d\Omega/(4\pi)\), factor two and sign of the logarithm all hold. At coincidence the result is \(4/3\), independently obtained by averaging \((1+z)^2\).

For the signed packet, the affine part contributes
\[
\left(\sum_i e_i\right)^2+
\frac13\left|\sum_i e_i\mathbf a_i\right|^2=0.
\]
Writing \(d_{ij}=k_i\cdot k_j\), the remaining expression is
\[
2\sum_{ij}\varepsilon_i\varepsilon_j d_{ij}
\left[
\ln\frac{d_{ij}}{m^2}
-\ln\frac{E_i}{m}
-\ln\frac{E_j}{m}
-\ln2
\right].
\]

Each single-index term vanishes because
\[
\sum_j\varepsilon_jd_{ij}=0.
\]
The two same-packet blocks have positive pair sign and the two mixed blocks negative pair sign. Since Shannon entropy includes its own minus sign, the result is
\[
\boxed{\Gamma=2m^2(2S_{AB}-S_{AA}-S_{BB})}.
\]

Both mixed blocks are necessary. The coefficient, signs, ordered-pair convention and treatment of \(0\ln0\) are correct.

For two rays, the mixed table entries are \(p/2,(1-p)/2,(1-p)/2,p/2\). Its entropy is \(\ln2+h(p)\), giving \(4m^2h(p)\) exactly.

I found no circularity in this argument.

### 4.2 Independent calculation of the three-ray example

The stated third-order mixing matrix is orthogonal. For its specified input spinors, \(m^2=3\).

The three probability tables have particularly simple integer numerators with common denominator 54:
\[
\pi^{AA}=\frac1{54}
\begin{pmatrix}
0&9&9\\9&0&9\\9&9&0
\end{pmatrix},
\]
\[
\pi^{AB}=\frac1{54}
\begin{pmatrix}
5&5&8\\16&1&1\\5&8&5
\end{pmatrix},
\quad
\pi^{BB}=\frac1{54}
\begin{pmatrix}
0&13&13\\13&0&1\\13&1&0
\end{pmatrix}.
\]

All sum to one. Substitution gives
\[
\frac{\Gamma}{m^2}
=2\ln9+
\frac{52\ln13-40\ln5-224\ln2}{27}
\approx1.19944477.
\]

This independently confirms the nontrivial Table 2 entropy entry, including its normalization.

### 4.3 The tensor expansion and uniqueness result

The series
\[
(1-t)\ln(1-t)=-t+\sum_{n\ge2}\frac{t^n}{n(n-1)}
\]
converges uniformly on the closed unit interval by the summable coefficient bound. The constant component of \(v=(1,\mathbf a)/\sqrt2\) supplies all smaller monomial degrees within the tensor of degree \(n\). Finite polynomial interpolation therefore establishes the claimed null space.

The diagonal contribution to the tail is exactly \(4\Sigma/N\). The off-diagonal contribution has the claimed bound because \(0\le t_{\mathbf q\mathbf q'}\le1\).

For Theorem 8, I checked the polarization step, both balanced comparison families, and the maximum argument. In particular,
\[
H(2x^2-1)=4xH(x)
\]
forces any nonzero absolute maximum into \(|x|\le1/4\). The substitution \(y=1/2\) then produces two arguments of modulus greater than \(3/5\), each contributing at most \(5\mu/12\). The contradiction is valid.

The resulting multiplicative Cauchy equation has the stated logarithmic solution under continuity. No differentiability assumption is missing.

This is a genuine classification within the specified class of quadratic comparisons. It leaves the scale undetermined.

### 4.4 Independent derivation of the plateau and logarithmic coefficient

Expanding the squared rate yields
\[
W(s)=2G[C(0)-C(s)].
\]
Compact support gives \(C(s)=0\) for \(|s|\ge T\). Absolute integrability permits Fubini, so
\[
\int_0^\infty(W_\infty-W(s))\,ds
=G\int_{\mathbb R}C(s)\,ds
=G\left\|\int f\right\|^2.
\]

The signed-area identity has the correct factor.

For the Fourier convention in (25), the real Hilbert-space signal gives the even spectral norm and
\[
C(s)=\frac1\pi\int_0^\infty
\|\hat f(\omega)\|^2\cos(\omega s)\,d\omega.
\]
The energy condition and (24) imply that the cosine transform of
\[
\hbar\omega\,d\nu-\frac G\pi\|\hat f(\omega)\|^2d\omega
\]
is constant. Both terms are finite measures. Even extension and Fourier uniqueness leave only a possible point mass at zero, explicitly excluded. Equation (25) follows.

The count satisfies
\[
N'(s)=\frac{2G}{\pi\hbar}
\int_0^\infty\sin(\omega s)\|\hat f(\omega)\|^2d\omega.
\]
The differentiation is justified by integrability of the spectral norm squared.

With exponential regularization, the sine-cosine integral for \(s>T\) tends to
\[
\frac12\left(\frac1{s+v}+\frac1{s-v}\right)
=\frac{s}{s^2-v^2}.
\]
Subtracting \(1/s\) gives exactly
\[
\frac{v^2}{s(s^2-v^2)}.
\]
For \(s>2T\), its integral against \(C\) is bounded in absolute value by \(4c_2/(3s^3)\). Thus
\[
\left|N(s_2)-N(s_1)
-\frac{2G\Gamma}{\pi\hbar}\ln\frac{s_2}{s_1}\right|
\le
\frac{4Gc_2}{3\pi\hbar}
\left(\frac1{s_1^2}-\frac1{s_2^2}\right).
\]

This is slightly stronger than the printed bound. Every sign and normalization holds.

It also proves convergence of \(N(s)-(2G\Gamma/\pi\hbar)\ln s\) to a finite constant in fixed time units. Thus the coherent-state power law has the claimed asymptotic proportionality.

The single-frequency counterexample in §7.3 correctly demonstrates the necessity of additional spectral assumptions.

### 4.5 The beam theorem withstands the measure-theoretic check

The appendix is the most technically consequential part of the manuscript.

I checked the following chain independently.

1. Substitution of \(q(k)g\) in (30) produces the minus sign on \(q'\) and the positive escape term in (43). The vanishing origin and final terms in (44) are justified.
2. Symmetry of \(\Theta\) gives the mixed moment identity. Combining the causal and geometric inequalities yields
   \[
   \int r\,|\Phi_{q\perp}|\le2Tq(0)M.
   \]
   The inequalities between densities can be taken with respect to a common dominating finite measure.
3. Differentiation along a meridian gives the positive \(j(k)\xi_1\) term and negative \(2h(k)\Theta(\xi_1,Z)\) term. Applying (44) to the two quadratic test functions cancels the mixed stresses.
4. The two derivative contributions are bounded by \(24M\sqrt{2DT}\) and \(8M\sqrt{2DT}\). The stated constant 128 in (47) follows.
5. The smoothed escape weight is exactly \((1-k/T)_+^4\). Its angular replacement error has the stated coefficient 32. Bounded convergence applies because the response modulus is at most two and both angular measures are finite.
6. The shrinking family of rings occupies sky fraction \(\eta T/(2D)\). A nonzero unmatched atom consequently produces a lower bound proportional to \(T\).
7. Absolute continuity and Jensen–Cauchy–Schwarz give the upper bound
   \[
   T\left\langle\int_0^T|\partial_uX|^2du\right\rangle=o(T).
   \]
   Finiteness in R4 is precisely what permits this last limit.

The contradiction is sound. Exceptional sightlines do not invalidate the ring argument, since the required statements hold for almost every ring and are integrated over positive-measure caps.

The theorem establishes an equality of energies. It provides no individual-particle tracking and no quantitative theorem for finite-width beams or finite-duration launches.

### 4.6 Tension and complete return

The front and strip contributions in (38) have the correct relative sign. The vanishing front energy at the turning time removes a possible integration-by-parts boundary term.

From (35), the derivative has magnitude
\[
\frac{4M}{D(1-z^2)}
\]
over a total time \(D(1-z)\). Its time-integrated square is consequently
\[
\frac{16M^2}{D(1-z)(1+z)^2}.
\]
Integration over \(0\le z\le1-\epsilon\) reproduces (40), including its rational correction and logarithmic divergence.

The multipole normalization also checks. The coefficient multiplication and subsequent integration contribute
\[
\frac{16M^2}{D}
(2l+1)\frac{(l-2)!}{(l+2)!}
\frac{l(l+1)}2
=
\frac{8M^2}{D}\frac{2l+1}{(l-1)(l+2)}.
\]
The cone solution matches at \(x=c\), and its final integral gives the stated \(-2c\) term.

For Theorem 17, conservation kills the integrated spatial stress when nothing escapes. R4 forces the signal to be constant in retarded time. R3 then makes that constant zero. The second distributional derivative of
\[
\frac M4(1-z)^2
\]
is \(M/2\), accounting for the entire projected mass and leaving no endpoint atoms. Polynomial density on the sphere completes the uniqueness argument.

The proof establishes necessity. The uniform tension construction separately establishes existence.

### 4.7 Numerical and documentary agreement

I compared the inline `main.tex`, extracted text, stored calculations, fixtures and implementation.

| Check | Finding |
|---|---|
| Table 1 | All five stored ring and kernel values round to the printed cells. |
| Table 2 | All stored entries agree at printed precision. The sky quadrature has visible unprinted errors, as expected. The three-ray difference is about \(3.03\times10^{-5}\) in normalized units. |
| Table 3 | Stored balanced and missing-ray data agree with the printed values and observer fixtures. |
| Table 4 | All supplied stored delay entries agree at printed precision. The tent plateau is independently \(8/3\). |
| Table 5 | Stored cone and multipole results round correctly. At \(60^\circ\), \(9\ln3/4-1=1.47187765\ldots\). |
| Shape factors | The supplied values round to \(0.6400,\ 1.2500,\ 2.1590\). |
| Laboratory and Planck scales | The formulas using the supplied constants give the stated \(3.06\times10^{-31}\) J, \(1.956\times10^9\) J and \(1.765\). |
| Verification accounting | The code accounts for 89 counted table entries, 6 sentence values, 185 plotted points, 13 formula strings and 29 formula evaluations. The supplied test record lists 65 passing tests. |

The gravitational normalization is internally consistent. The transverse-traceless matrix contraction gives \(8G_{\mathrm N}^2|X|^2/(R^2c^8)\). Multiplication by the stated flux coefficient and integration over the sphere gives \(G_{\mathrm N}/c^5\).

The manuscript explicitly credits the known memory response, Hellings–Downs kernel, soft logarithm, gravitational flux and coherent-state probability. I found no internally demonstrated appropriation of a standard result. Independent priority has not been established.

I found no Lean or proof-assistant remnants, AI-generation references, unresolved internal citation keys or unexplained development instructions in the manuscript. The named research framework, institution, style macros and repository link remain visible. No forbidden-brand list was supplied against which to classify them.

The extracted PDF text has flattened fractions and missing or displaced overbars in several equations. The corresponding TeX resolves the apparent sign and factor problems. I would not classify those extraction artifacts as mathematical errors in the manuscript.

## 5. Confidence

Probabilities refer to the claims at the scope specified in Section 2. For physical identifications, they concern the stated idealized interpretation, not the existence of a working experimental implementation.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Crossing normalization and angular kernel | 99.9% | Direct expansion and independent integration agree. |
| 2. Entropy identity and two-ray reduction | 99.9% | Exact ordered-block calculation and independent three-ray example. |
| 3. Tensor expansion and null space | 99.9% | Uniform convergence, tensor positivity and finite interpolation suffice. |
| 4. Uniqueness classification | 99.7% | The functional-equation proof closes without extra regularity. |
| 5. Crossing and gravitational identifications | 96% | Internally consistent normalization and explicit sampling conditions. External source formulas were unavailable for verification. |
| 6. Energy plateau and signed area | 99.9% | Exact autocorrelation calculation under D. |
| 7. Spectrum and logarithmic growth | 99.8% | Fourier uniqueness, regularization and quantitative remainder independently checked. |
| 8. Two-delay recovery | 99.9% | Positive denominator, measure algebra and Fatou argument hold. |
| 9. Coherent vacuum power law | 99.5% | Follows from the stipulated coherent-state rule and convergent logarithmic remainder. |
| 10. Atomic escape and surviving-energy bound | 98% | The appendix survives detailed checking. The conclusion remains sensitive to the precise trace and finite-energy premises. |
| 11. Tension source and price formulas | 98.5% | Conservation, single-axis integration, multipole factors and cone integral agree, subject to the standard harmonic identities used. |
| 12. Uniformity under complete return | 99.7% | Conservation and distributional inversion give a short, robust proof. |

**Work as a whole: 96%.** This means the probability that the principal mathematical results, interpreted strictly under their written hypotheses and with the erroneous figure application removed, are jointly correct. It does not assign a 96% probability to the physical applicability of R1–R5, universal numerical reliability or research priority.

## 6. What would change my mind

### Toward stronger acceptance

- A corrected Figure 3 distinguishing the excluded return history from the conditional escape theorem.
- Explicit treatment of the terminal signal and its possible radiation cost.
- An independent relation between actual outgoing source flux and the angular measure in R5.
- Successful numerical tests covering extremely boosted near-balanced packets, large intermediate invariants and oblique coincident directions.
- Independent derivation or measurement of the assumed response, gain and common-spectrum law for a specified realizable source.
- Independent confirmation of the literature comparison and the claimed scope of novelty.

### Toward rejection

- A history satisfying every written R hypothesis with a launch atom whose matching escape energy differs from that atom.
- A demonstrated violation of the angular derivative estimate (46)–(47), or a legitimate failure of its measure-theoretic differentiations.
- A continuous non-affine remainder satisfying both functional identities (18)–(20).
- A positive spectrum satisfying Q and the full delay-energy law while violating (25) or (26).
- Evidence that the known external formulas have incompatible normalization, or that a central claimed contribution is already published in substantially the same form without adequate acknowledgment.
- Persistent presentation of the conditional return theorem as an unconditional physical prohibition.

A finite-width beam returning in an experiment would not by itself contradict Theorem 13. The theorem expressly concerns atomic launch measures under an all-scale price assumption.

## 7. Not checked

- **Executable reproduction.** I inspected the supplied implementation and test sources without executing them. Independent confirmation requires a Python run of `reproduce.py` and inspection of the generated files and test output. The supplied `TESTS.txt` is a record of reported passes.
- **Every plotted coordinate and high-precision comparison.** I checked the generating expressions, counting logic and representative values. I did not independently recompute all 185 coordinates or the 82 high-precision delay comparisons.
- **Checksums.** The shared checksum strings in the supplied manifest and `SHA256SUMS` agree by inspection. I did not hash the original files. Exact byte streams and a digest computation are required.
- **Rendered PDF.** Only extracted text was available. Verification of visual fractions, overbars, diagram geometry, fonts and link behavior requires the rendered document.
- **External literature.** The cited papers and prior framework were unavailable. Their equation numbers, conventions, bibliographic accuracy, DOI resolution, attribution sufficiency and priority require the actual publications.
- **External materials.** The linked repository, interactive page, film and referee directory were outside the supplied sources.
- **Experimental validity.** No source measurements, apparatus design, gravitational observations or quantum-count records were supplied. Assessing whether the idealized response, common spectrum, coherent record and all-scale energy condition hold in nature requires independent physical evidence.
