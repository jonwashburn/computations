<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:46:45.890921+00:00, input_sha256=36af4b63dbf00a3bd50a1bd0ffda700071e155198458fe7aaf0b743a4336ea16 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes its principal mathematical results for the specified response function, including the entropy identity, the classification of invariant quadratic comparisons, and the conditional results about delayed reversal and returning beams. I found no fatal error in the mathematical proofs, including the unusually consequential argument in Appendix A. The physical response, energy law, common quantum spectrum and hypotheses governing point launches remain independent inputs. The most important defect is in the companion software, whose numerical acceptance criteria can admit a negative value for a purported squared signal. The paper is publishable as conditional mathematics after revision, but the numerical package should not be released with its present accuracy guarantees.

## 2. Claims

I examined all 17 supplied source blocks, including the manifest, manuscript, extracted PDF text, numerical implementation, stored outputs, tests, reproduction machinery, style file and ancillary files.

The following hypothesis groups are used in the claim table.

- **D1.** The response is (5), with an oriented orthonormal transverse frame, the specified convention at coincident directions, coherent addition before squaring, and normalized spherical measure.
- **D2.** Packets are finite lists of positive-energy null momenta represented by (2). Their total four-momenta agree, with common squared mass \(m^2>0\). Zero-energy entries may be discarded.
- **D3.** The signal rate \(f\) is a continuous function into the real Hilbert space of square-integrable two-component sky fields, supported in an interval of length \(T>0\). The energy law is (21) with \(G>0\). The reversal has rate \(-f(u-s)\), including the contribution of the apparatus.
- **D4.** For every delay, the positive-frequency count measure satisfies \(\hbar\int\omega\,d\mu_s=W(s)\), with \(\hbar>0\), and \(\mu_s=2(1-\cos\omega s)\nu\) for a single positive measure on \((0,\infty)\) with finite first frequency moment.
- **R.** The return model has a point launch with \(P=(M,0)\), a final event \((D,\mathbf y)\) with \(D>|\mathbf y|\), and support in their causal diamond. It requires a finite symmetric stress tensor measure, finite positive escape measure, future-causal final momentum and the full conservation identity (R1). Every null contraction must be future causal under (R2). The projected interior measure must have a retarded-time density, and the total signal must obey (31) with a jointly measurable absolutely continuous representative and derivative as in (R3). The post-launch squared derivative integral multiplied by \(G>0\) must be bounded by the escaping energy \(\ell\) under (R4). The initial signal must be (33) for a positive angular energy measure of mass \(M\) and zero first moment under (R5). No independent incoming signal is allowed. The initial launch cost is excluded.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Crossing tables are probability distributions, and the squared sky response equals the stated entropy difference. Two-ray unitary mixing gives \(4m^2h(p)\). | PROVED | Lemmas 1–2, Proposition 3, Theorem 4, Corollary 5 | Complete under D1–D2. The two-ray specialization requires the displayed unitary, \(p=|\beta|^2\), and the rest frame for the angle interpretation. The ordered-pair normalization is correct. |
| 2 | The response admits a positive tensor-power expansion, detects exactly the net angular energy distribution, and obeys the isolated-ray lower bound. | PROVED | Theorem 6, Proposition 7, (13)–(15) | Complete under D1–D2. The isolated-ray bound additionally requires the stated directional gap \(0<g\le1\). The exact null criterion uses finite support. The tail estimate is mathematically sound. |
| 3 | The logarithmic comparison is unique up to scale and affine terms within the specified class. | PROVED | Theorem 8 | Complete for continuous \(F:[0,1]\to\mathbb R\), the ordered signed-energy quadratic form (16), every balanced configuration on a great circle and every perpendicular subluminal boost. Neither positive definiteness nor differentiability is smuggled into the proof. |
| 4 | The ray response represents linear gravitational memory, and the calibrated energy gain is \(G_{\mathrm N}/c^5\). The crossing table can represent encounter probabilities. | IDENTIFIED | §§2–3, §7.1 | The manuscript cites gravitational memory, radiation and relative-flux results. The normalization is internally consistent. The encounter interpretation additionally requires equal stream densities, common overlap and cross section, and energy weighting. Independent measurements of the angular metric response, total radiated flux and encounter frequencies would test these identifications. |
| 5 | The physical experiment obeys an exactly translated reversal, a quadratic energy law, and a common positive-frequency count spectrum. The return experiment obeys R. | ASSUMED | §§7.1–7.3, §8.1 | Explicitly admitted. These are substantial restrictions. In particular, energy conservation alone cannot establish the common spectrum, and finite energy alone cannot establish the full-return result. No empirical demonstration of either experiment is supplied. |
| 6 | A finite-duration change costs at least \(G\Gamma/T\). The delayed reversal has a plateau, with signed deficit area \(G\Gamma\). | PROVED | Proposition 9, Theorem 10 | Proposition 9 needs an integrable, square-integrable rate supported within the interval. Theorem 10 uses D3. The gain formula (42) further requires \(\Gamma>0\) and no lasting apparatus contribution. |
| 7 | The common spectrum is determined by the rate. The mean count grows logarithmically precisely when \(\Gamma>0\), with the explicit remainder bound. | PROVED | Theorem 11, (25)–(27) | Complete under D3–D4. The exclusion of zero frequency and availability of every delay are essential to the uniqueness argument. The coherent-state probability is a further conditional consequence. |
| 8 | Two incommensurable delay measurements recover the common spectrum under the cross relation. | PROVED | Proposition 12 | Requires positive \(\sigma\)-finite measures on \((0,\infty)\) for all positive delays satisfying the stated cross relation. The first-moment conclusion additionally requires a uniform bound \(K\). The exact reconstruction and Fatou argument hold. No numerical stability theorem follows. |
| 9 | Every atomic launch component must escape along its original null ray. At most \(M-a\) can remain, and the bound is attainable in the stated examples. | PROVED | Theorem 13, Appendix A, Corollary 14, Proposition 15 | Complete under R. The beam theorem uses the finiteness consequence of (R4). It equates energy measures without identifying individual particles. Sharpness is established for the particular two-beam plus uniform family, with \(a>0\), \(d\ge0\). |
| 10 | The tension source conserves energy-momentum, has the stated signal and multipole price, diverges for an atomic axis distribution, and permits a uniform full return. | PROVED | Proposition 16, (35)–(40), §8.3 | For the explicitly given source with \(M,D>0\), \(\lambda=0\), final event \((D,0)\), and probability measure over axes. The finite cone formula uses \(0<\alpha\le90^\circ\), with the zero-angle case interpreted by divergence. The anisotropic examples fail (R4). |
| 11 | Complete return forces an isotropic launch and a vanishing signal. | PROVED | Theorem 17 | Complete under R with \(\ell=0\). The nonnegative energy budget forces zero rate. Conservation and the launch transform then force a zero signal and uniform angular measure. No microscopic model of confinement follows. |
| 12 | The companion calculations have the advertised general numerical reliability, including the small-change guarantees. | ARGUED | README, `model/engine.py`, reproduction section | The stored example values are internally consistent. The universal accuracy claims are false as written. The software contains specific counterexamples discussed below. |

The ideal coherent-state interpretation in claim 7 deserves separate emphasis. The identification of \(e^{-N}\) with vacuum probability is attributed to coherent-state theory. Testing it would require a measurement of number statistics or vacuum probability in addition to a measurement of mean energy. The mathematical growth law alone establishes no detector performance.

## 3. Problems

### P0 — The four-momentum entropy routine can return a negative squared response

**Location:** `model/engine.py`, `gamma_entropy`, `entropy_difference`, `refuse_unresolved`. README, “Limits of the arithmetic.”

The README states that the two entropy routines

> “estimate the effect and refuse to answer when it could exceed a millionth of the result.”

The four-momentum implementation allows a relative total-momentum defect of \(10^{-9}\), but its subsequent uncertainty calculation estimates rounding in individual products. It does not account for the entropy terms produced by the admitted balance defect.

There is a concrete counterexample. Let
\[
q_+=(1,0,0,1),\qquad q_-=(1,0,0,-1),
\qquad \delta=2^{-29}.
\]
Use

\[
A=(q_+,q_-),
\]
and let \(B\) consist of sixteen copies of \(q_+/16\) and one copy of \((1+\delta)q_-\).

The total defect is \(\delta<2\times10^{-9}\), so the initial check accepts the input. The common normalization used by the routine is \(m_A^2=4\).

Directly evaluating its weighted logarithm expression gives
\[
\begin{aligned}
L_{AA}&=-4\ln2,\\
L_{AB}&=2(1+\delta)\ln((1+\delta)/2)+2\ln(1/32),\\
L_{BB}&=4(1+\delta)\ln((1+\delta)/32).
\end{aligned}
\]

Consequently the implemented answer is
\[
2(L_{AA}-2L_{AB}+L_{BB})
=-8\delta\ln16
\approx-4.13\times10^{-8}.
\]

The routine's `doubt` is approximately \(3.16\times10^{-14}\), below its rejection threshold of approximately \(4.13\times10^{-14}\). It therefore accepts the negative answer.

The actual sky response of these unbalanced packets is particularly simple. Splitting the positive-direction ray changes nothing, so the excess negative-direction ray gives
\[
\Gamma_{\rm sky}=\frac43\delta^2>0.
\]

This example lies outside Theorem 4. That is precisely the problem with the software accepting it as a reliable approximate application of the theorem.

**Fix.** Incorporate the measured balance defect into a justified error estimate, or reject inputs outside a carefully specified rounding model. Explicitly reject negative entropy-based squared responses. Add this example as a regression test, including the corresponding exactly balanced split.

### P0 — The exact-pair accuracy guarantee is false

**Location:** `model/engine.py`, `gamma_from_pairs`. README, “Limits of the arithmetic.”

The documentation says

> “When the totals agree exactly, its answer is right to double precision however small the change.”

The routine computes exact products and then evaluates

```python
math.log(float(max(x, y) / m2))
```

inside the uncertainty calculation. This conversion occurs even for exactly matching rows, for which the entire uncertainty contribution would be zero.

Take exactly representable binary amplitudes
\[
u=2^{50},\qquad v=2^{-500},
\]
and the packets
\[
A=((u,u),(u,-u),(v,0)),
\qquad
B=((u,iu),(u,-iu),(v,0)).
\]

These have exactly equal total momenta. The last ray is an unchanged spectator. The first two rays undergo a right-angle turn, so
\[
\Gamma=16u^4\ln2,
\]
a finite, comfortably representable result.

The spectator row sum is \(u^2v^2\), while
\[
m^2=4u^4+2u^2v^2.
\]
Their ratio is less than \(2^{-1102}\), which rounds to zero in binary64. The code attempts `math.log(0.0)` and raises an exception.

The arbitrary-precision entropy calculation is never reached.

**Fix.** Skip the logarithm for rows with \(x=y\). Compute logarithms of positive rational ratios without first converting the ratio to binary64. State representability and precision limits explicitly, and test extreme dynamic ranges alongside the existing small-angle tests.

These first two findings block release of the numerical reliability guarantees. They do not invalidate the corresponding mathematical identities or the supplied printed examples.

### P1 — Two advertised entropy calculations bypass the entropy formula

**Location:** `main.tex`, Table 2 and its caption. `model/results.py`, `example_table`. `model/engine.py`, `gamma_entropy`. `tests/test_model.py`, `test_same_sky_gives_zero`.

The caption says

> “The entropy column evaluates (10).”

The implementation contains

```python
if same_sky(A, B):
    return 0.0
```

before the entropy calculation. Both the complete swap and parallel-halves example take this shortcut.

The split example is particularly important because it illustrates cancellation among three different entropies. For the stated split, direct calculation gives
\[
S(A,A)=\ln2,\qquad S(A,B)=\ln4,\qquad S(B,B)=\ln8.
\]
Thus
\[
2\ln4-\ln2-\ln8=0.
\]

The printed answer is correct. Its claimed computational provenance is inaccurate.

**Fix.** Independently calculate and test the three entropies for these rows, retaining the shortcut only in a separate production path. Alternatively, identify the two analytic zeroes explicitly in the caption.

### P1 — The abstract should distinguish finite radiation from the stronger return budget

**Location:** `main.tex`, abstract, §8.1, Theorem 17. Corresponding `pdf_text`.

The abstract summarizes the return assumptions as including

> “finite outgoing energy under the same laws at every time scale after the launch.”

The actual hypothesis is
\[
G\left\langle\int|\partial_uX|^2\,du\right\rangle\le\ell.
\]

For the beam theorem, finiteness is sufficient. For complete return, the upper bound by escaping energy is indispensable.

The paper supplies its own demonstration. A nonuniform cone of half-angle \(60^\circ\) in the tension family returns all its source energy and has finite squared-rate integral
\[
\frac{M^2}{D}\left(\frac94\ln3-1\right)
\approx1.47188\,\frac{M^2}{D}.
\]
It fails (R4) because \(\ell=0\).

The body explains this distinction correctly. The abstract compresses away the hypothesis responsible for the stronger conclusion.

**Fix.** State explicitly in the abstract that all post-launch radiation must be paid for from the escaping energy.

### P1 — Launch energy is defined observationally more weakly than some physical wording suggests

**Location:** `main.tex`, abstract, (R5), Proposition 15, Figure 3 caption, §9.

The abstract describes light as

> “launched from a point and gathered again.”

The formal launch condition specifies the value of a signal transform and the zeroth and first moments of an angular measure. It imposes no separate condition equating that angular measure with the limiting outward matter flux of \(\Theta\).

Proposition 15 explicitly acknowledges the distinction:

> “The body in this proof is at rest from the start, and only its signal is that of a uniform launch.”

The actual-beam matching theorem remains a rigorous statement about the two measures in (34). The interpretation as a restriction on microscopic histories needs the launch identification. Figure 3's wording that the beams “must instead follow the solid outward rays” is stronger than the theorem's explicit disclaimer about particle tracking.

**Fix.** Distinguish a prescribed launch signal from a physically realized outward flux throughout the summary and captions. Retain the genuine traveling tension construction as the existence example. A stronger physical theorem would require an additional launch-flux hypothesis and its verification.

### P1 — The mixing parameter needs a more precise physical description

**Location:** `main.tex`, abstract, Corollary 5. README opening paragraph.

The abstract describes rays that

> “exchange a fraction \(p\) of their squared amplitudes.”

The theorem defines
\[
p=|\beta|^2
\]
for a unitary mixing of two complex spinors. For general input spinors, the new squared amplitudes contain interference terms.

For example, mix \((1,0)\) and \((1,1)\) with real \(\alpha=\beta=1/\sqrt2\). The first outgoing ray has energy \(5/4\). The corresponding weighted mean of the two incoming energies is \(3/4\).

The determinant calculation in Corollary 5 remains valid. The interpretation as a literal fractional exchange of energies is generally unavailable.

The README should also specify the rest frame when identifying \(p\) with the turning angle.

**Fix.** Describe \(p\) as the squared modulus of the off-diagonal mixing coefficient. State the rest-frame qualification wherever the angular formula appears.

### P1 — The stated high-precision comparison exceeds its documented test coverage

**Location:** `main.tex`, “Reproducing the numbers.” README arithmetic limits. `model/engine.py`, `log_potential`. `tests/test_model.py`, `test_number_against_ninety_digits`.

The manuscript says of the plotted count

> “It agrees with a calculation in 90 digits to better than \(10^{-13}\).”

The supplied test compares `log_potential` against the high-precision spline at 19 selected delays. The plotted count curve has 74 positions. The test does not compare every plotted position, and it compares the potential before the final subtraction and multiplication used to obtain the count.

The expansion and its rapidly decreasing remainder are credible. The documented comparison establishes accuracy at sampled points, with no executable evidence for the stronger entire-curve wording.

**Fix.** Compare the complete count calculation at every plotted delay against the 90-digit reference, record the maximum absolute difference, and distinguish sampled error measurements from uniform bounds.

### P1 — The numerical domain checks are inconsistent

**Location:** `model/engine.py`, `gamma_entropy`, `turning_price_direct`, `turning_price_multipoles`. `tests/test_model.py`.

`gamma_entropy` returns zero for identical skies before checking that the total momentum is timelike. Consequently, two identical single-ray packets produce zero through a routine documented as evaluating an entropy formula requiring \(m^2>0\). `gamma_from_pairs` rejects the same degenerate domain.

`turning_price_direct(0)` encounters a zero denominator in its zero-length first angular interval. Meanwhile the two other cone-price implementations return infinity at zero angle. At sufficiently small positive angles, `turning_price_multipoles` can also lose \(1-\cos\alpha\) completely in binary64.

The printed cone calculations do not depend on these problematic calls.

**Fix.** Perform domain validation before special-case returns, handle the limiting cone explicitly, and specify the usable angular range of each quadrature or series implementation. Include endpoint tests for all implementations.

### P2 — The signed spectral difference requires a plateau qualification

**Location:** `main.tex`, §7.3, following Theorem 11.

The text says

> “The difference \(\mu_{2s}-\mu_s\) takes both signs and carries no net energy.”

Its energy is exactly \(W(2s)-W(s)\). This vanishes for \(s\ge T\), but generally fails to vanish for shorter delays.

Table 4 gives a direct example. At \(s/T=0.25\), the energy difference in the tabulated units is \(2-0.75=1.25\).

The surrounding discussion concerns long delays, so this is a missing local qualification.

**Fix.** Begin the sentence with “For \(s\ge T\) and \(\Gamma>0\).”

### P2 — The coherent-state exclusivity wording is too strong

**Location:** README, “What is assumed.”

The README says

> “The mean fixes the chance of finding none only in an ideal coherent state.”

Other specified families of states can have vacuum probabilities determined by their mean. A phase-randomized Poisson mixture has the same vacuum probability \(e^{-N}\) without being a pure coherent state.

The manuscript's more careful statement about unrestricted states is sound.

**Fix.** Say that a coherent state guarantees the given vacuum formula, while the mean alone is insufficient for an unrestricted state.

### P2 — Reproduction coverage is described somewhat too broadly

**Location:** README, `reproduce.py`, `model/results.py`, `check_paper.py`.

The checksum routine verifies the listed files and checks for required entries. It does not establish that every file present in a directory was listed.

The checker compares marked portions of the manuscript and literal formula strings. It does not interpret the displayed mathematics, validate every numerical statement, or verify the extracted PDF.

The README mostly explains these limits well, although its broader statements about checking “every file” and generating every printed number should be tightened.

**Fix.** Describe coverage as the enumerated inputs, marked data and selected formula transcriptions. Keep the existing distinction between numerical tests and general proofs.

## 4. What is solid

### 4.1 Independent reconstruction of the angular kernel and entropy identity

I rederived the essential calculation in Lemma 2, Proposition 3 and Theorem 4.

Put
\[
x=\mathbf p\cdot\mathbf a,\qquad
z=\mathbf n\cdot\mathbf p,\qquad
y=\mathbf n\cdot\mathbf a.
\]

On a ring about \(\mathbf p\),
\[
y=zx+\sqrt{(1-z^2)(1-x^2)}\cos\phi.
\]

Taking the first polarization axis along the projection of \(\mathbf p\) gives
\[
\mathbf b\cdot\mathbf a=\frac{x-zy}{\sqrt{1-z^2}}.
\]
Therefore
\[
\Re\kappa=
\frac{2(x-zy)^2}{(1-z^2)(1-y)}-(1+y).
\]

Expand the numerator before averaging:
\[
\frac{(x-zy)^2}{1-y}
=\frac{(x-z)^2}{1-y}+2z(x-z)+z^2(1-y).
\]

For \(x\ne z\), the azimuthal average of \(1/(1-y)\) is \(1/|x-z|\). At equality the potentially singular term drops out before integration. Thus
\[
\mathcal R(z,x)=
\frac{2|x-z|-1-z^2+zx(3-z^2)}{1-z^2}.
\]
This is equivalent to (8).

The first ray's response in this frame is \(1+z\). Hence
\[
\begin{aligned}
\Lambda(x)
&=2\int_{-1}^{x}\frac{x-z}{1-z}\,dz
-\frac12\int_{-1}^{1}(1-z)(1+2x+zx)\,dz\\
&=2\left[1+x+(1-x)\ln\frac{1-x}{2}\right]
-\frac12\left(2+\frac{10x}{3}\right)\\
&=1+\frac{x}{3}+2(1-x)\ln\frac{1-x}{2}.
\end{aligned}
\]

The endpoint value is independently confirmed by
\[
\frac12\int_{-1}^{1}(1+z)^2\,dz=\frac43.
\]

For the entropy step, expand the squared response over **ordered** signed pairs:
\[
\Gamma=\sum_{ij}e_ie_j\Lambda(x_{ij}).
\]
The affine contribution vanishes because
\[
\left(\sum_i e_i\right)^2+
\frac13\left|\sum_i e_i\mathbf a_i\right|^2=0.
\]

Writing \(e_i=\varepsilon_iE_i\) gives
\[
\Gamma=2\sum_{ij}\varepsilon_i\varepsilon_j
(k_i\cdot k_j)\ln\frac{1-x_{ij}}2.
\]

After substituting the normalized crossing probability, all logarithms depending on just one index disappear by four-momentum balance.

The remaining two same-packet blocks each have positive sign multiplying \(\pi\ln\pi\). The two cross-packet blocks each have negative sign. Consequently
\[
\boxed{\Gamma=2m^2[2S(A,B)-S(A,A)-S(B,B)].}
\]

For two rays, the mixed table contains two entries \(p/2\) and two entries \((1-p)/2\). Its entropy is \(\ln2+h(p)\). Both same-packet entropies are \(\ln2\), giving
\[
\Gamma=4m^2h(p).
\]

**Result of the check.** Every sign, factor, endpoint limit and ordered-pair multiplicity holds. The signature convention in (2)–(4) agrees with `momentum`, `dot` and `exact_crossing`.

### 4.2 Independent check of the three-ray numerical example

The specified incoming complex spinors have three pairwise determinants of unit squared modulus. Thus \(m^2=3\), and the incoming self-table has six nonzero probabilities \(1/6\).

Applying the printed unitary matrix produces the rows
\[
\frac13(4,-1+2i),\qquad
\frac13(1,2-i),\qquad
\frac13(1,2+2i).
\]

The mixed crossing table is
\[
\pi^{AB}=\frac1{54}
\begin{pmatrix}
5&5&8\\
16&1&1\\
5&8&5
\end{pmatrix}.
\]
The outgoing self-table has off-diagonal numerators \(13,13,1\), each repeated twice, with the same denominator 54.

It follows that
\[
\frac{\Gamma}{m^2}
=2\left[
\ln9+
\frac{52\ln13-40\ln5-32\ln8-32\ln16}{54}
\right]
\approx1.19944477.
\]

This agrees with the stored entropy result and Table 2.

The stored sky quadrature gives approximately \(1.19941448\). The difference of approximately \(3.03\times10^{-5}\) is a real quadrature error. Both round to the printed \(1.1994\), as claimed.

### 4.3 Tensor expansion, null criterion and uniqueness

The expansion in Theorem 6 follows from
\[
(1-t)\ln(1-t)
=-t+\sum_{n=2}^{\infty}\frac{t^n}{n(n-1)}.
\]

The coefficient sum converges, so uniform convergence on \([0,1]\) follows immediately. The inclusion of the constant component in \(v=(1,\mathbf a)/\sqrt2\) is important. It permits the tensor components to recover monomials of every degree up to \(n\).

The finite-support interpolation argument is complete. The tail bound follows by separating equal-direction terms and bounding every off-diagonal \(t^n\) by \(t^{N+1}\).

For Proposition 7 I obtain
\[
\frac12\int_{1-g}^{1}\frac{16\delta^2}{(1+z)^2}\,dz
=8\delta^2\left(\frac1{2-g}-\frac12\right)
=\frac{4\delta^2g}{2-g}.
\]

Theorem 8 also survives detailed inspection. The polarization step is legitimate because the balanced changes used in the proof can be superposed. The two test families give the asserted functional equations.

In the maximum argument, a nonzero maximum of \(|H|\) would have to occur at \(|x_0|\le1/4\). For \(y=1/2\), both transformed arguments have modulus at least
\[
\frac{\sqrt{45}-1}{8}>\frac35.
\]
Each transformed value is therefore bounded by \(5\mu/12\). Their sum cannot attain \(\mu\).

The remaining multiplicative Cauchy equation yields the logarithm by continuity. No unannounced differentiability assumption is needed.

The classification has a precise scope. It does not select the absolute coupling, establish the physical response, or classify comparisons outside (16). The manuscript generally respects those limitations.

### 4.4 Independent reconstruction of the plateau and logarithmic count

For D3,
\[
\begin{aligned}
W(s)
&=G\int\|f(u)-f(u-s)\|^2\,du\\
&=2G[C(0)-C(s)].
\end{aligned}
\]
Disjoint supports imply \(C(s)=0\) for \(s\ge T\).

Fubini is justified by the compact support and bounded Hilbert norm. Therefore
\[
\int_{\mathbb R}C(s)\,ds
=\left\|\int f(u)\,du\right\|^2=\Gamma.
\]
Evenness gives
\[
\int_0^\infty[W_\infty-W(s)]\,ds=G\Gamma.
\]

For the spectral calculation, the even extension of the difference measure
\[
\hbar\omega\,d\nu
-\frac G\pi\|\hat f(\omega)\|^2\,d\omega
\]
has a constant Fourier transform. The measure is finite by D4 and Plancherel. Its support excludes a zero-frequency atom, forcing the difference measure to vanish.

Thus
\[
N(s)=\frac{2G}{\pi\hbar}
\int_0^\infty
\frac{1-\cos(\omega s)}{\omega}\|\hat f(\omega)\|^2\,d\omega.
\]

The low-frequency integral is finite for each finite \(s\), because \(1-\cos(\omega s)=O(\omega^2)\) and \(\hat f\) is bounded. The high-frequency part is controlled by Plancherel.

Differentiation is justified by the integrable function \(\|\hat f\|^2\). With the exponential regulator, the inner sine-cosine integral tends, for \(s>T\), to
\[
\frac12\left(\frac1{s+v}+\frac1{s-v}\right)
=\frac{s}{s^2-v^2}.
\]

Subtracting \(1/s\) gives
\[
\frac{s}{s^2-v^2}-\frac1s
=\frac{v^2}{s(s^2-v^2)}.
\]
Consequently, for \(s>2T\),
\[
\left|N'(s)-\frac{2G\Gamma}{\pi\hbar s}\right|
\le
\frac{2G}{\pi\hbar}\frac{4c_2}{3s^3}.
\]

Integrating gives precisely
\[
\boxed{
\left|N(s_2)-N(s_1)
-\frac{2G\Gamma}{\pi\hbar}\ln\frac{s_2}{s_1}\right|
\le\frac{4Gc_2}{3\pi\hbar s_1^2}.
}
\]

**Result of the check.** The Fourier normalization, positive-frequency factor, signs, derivative and integrated remainder all hold.

The estimate also implies that \(N(s)-(2G\Gamma/\pi\hbar)\ln s\) converges. This justifies the asymptotic proportionality claimed for the coherent-state vacuum probability.

The manuscript correctly supplies a countermodel showing why the energy law alone cannot force this result.

### 4.5 Tent profile and dimensional normalization

In units \(T=1\), the normalized pulse overlap is
\[
\frac{C(v)}{\Gamma}=
\begin{cases}
\frac43-8v^2+8|v|^3,& |v|\le1/2,\\
\frac83(1-|v|)^3,&1/2<|v|\le1,\\
0,&|v|>1.
\end{cases}
\]

Its integral is one and its zero-delay value is \(4/3\). This gives the plateau \(8G\Gamma/(3T)\).

Integrating the two cubic pieces against \(\ln|v|\), using
\[
\int_0^a v^j\ln v\,dv
=a^{j+1}\left(\frac{\ln a}{j+1}-\frac1{(j+1)^2}\right),
\]
gives
\[
\int\frac{C(v)}{\Gamma}\ln|v|\,dv
=\frac{\ln2}{3}-\frac{25}{12}.
\]
The sign of the additive count constant in (29) is correct.

For the gravitational calibration, contracting the displayed transverse-traceless matrix gives the factor eight. Sphere integration of the supplied flux formula gives
\[
4\pi R^2\frac{c^3}{32\pi G_{\mathrm N}}
\frac{8G_{\mathrm N}^2}{R^2c^8}
=\frac{G_{\mathrm N}}{c^5}.
\]

The dimensional conversion is correct. Using the constants printed in the code yields a laboratory lower bound of approximately \(3.06\times10^{-31}\) J, Planck energy approximately \(1.956\times10^9\) J, and coefficient \(8\ln2/\pi\approx1.7651\).

The manuscript labels these model-dependent quantities appropriately.

### 4.6 Independent audit of the beam theorem

Appendix A is the most important proof to scrutinize because its conclusion is much stronger physically than the finite-packet identities.

**Step 1.** Expanding \(d(q(k)g)\) in (R1) gives
\[
\int q(k)\Theta(dg,b)
=\int g\left[-q'(k)\Theta(k,b)
+q(k)b(1,\mathbf v)\lambda\right].
\]
The minus sign is correct. The terminal boundary contribution vanishes by the chosen support, and the initial term vanishes for \(g(0)=0\).

Taking \(g=1\) directly in the unsimplified identity gives the total flux \(q(0)P\).

Symmetry of \(\Theta\) then yields
\[
\int t\,\Phi_q(k)=\int k\,\Phi_q(t).
\]
The causal inequalities imply
\[
r|\Phi_{q\perp}|
\le 2\sqrt{t\Phi_q(k)}\sqrt{k\Phi_q(t)}.
\]
Applying the arithmetic-geometric mean inequality and integrating establishes
\[
\int r|\Phi_{q\perp}|\le2Tq(0)M.
\]

The measure-theoretic use of these inequalities is legitimate because the manuscript explicitly passes to densities with respect to a common measure.

**Step 2.** The derivative of the smoothed interior signal is
\[
T\partial_\theta I
=\int j(k)\xi_1(\Theta_{11}-\Theta_{22})
-2\int h(k)\Theta_{1Z}.
\]
Both signs follow from \(\partial_\theta k=-\xi_1\) and \(\partial_\theta\xi_1=-Z\).

Using the two quadratic test functions in (44) cancels the mixed tensor component exactly. The coefficient vector in (46) has norm bounded by \(r^2\). The two resulting contributions are bounded respectively by
\[
24M\sqrt{2DT},\qquad 8M\sqrt{2DT}.
\]

After division by \(T\), angular integration and the quarter-turn cancellation at the pole, I recover the stated constant \(128\) in (47).

Differentiation under the finite tensor measure is permissible for each fixed positive \(T\). No uniform derivative bound as \(T\downarrow0\) is assumed.

**Step 3.** The averaged escape indicator indeed produces
\[
\Omega_{\mathbf n}(x_*)=(1-k_{\mathbf n}(x_*)/T)_+^4.
\]
Its angular derivative bound leads to the stated \(32\ell\sqrt{D(1-z)/T}\) error.

The bounded ring kernel tends to two at the selected beam and zero at every other fixed direction. Bounded convergence applies to both finite measures, including the joint limit of the frozen escape weight.

The future-cone condition is essential to identifying \(k_{\mathbf p}(x_*)=0\) with \(x_*=(t,t\mathbf p)\). That identification is correct.

**Step 4.** A hypothesized discrepancy \(\delta>0\) produces a cap of fractional area \(\eta T/(2D)\). Jensen's inequality on each ring yields the lower bound
\[
\left\langle|X(0)-X_T|^2\right\rangle
\ge\frac{\delta^2\eta}{2D}T.
\]

Absolute continuity followed by Cauchy–Schwarz gives
\[
\left\langle|X(0)-X_T|^2\right\rangle
\le T\left\langle\int_0^T|\partial_uX|^2\,du\right\rangle.
\]
The last factor tends to zero by integrability under (R4).

The contradiction is valid. The argument applies separately to each fixed direction \(\mathbf p\), so it does not require a simultaneous exceptional-set argument over uncountably many axes.

**Result of the check.** The beam theorem is proved under R. I found no missing regularity assumption or incorrect scaling in the cap argument.

### 4.7 Tension source and complete return

For the tension source, the front energy is \(M/2-(M/D)r\). Its derivative on either half is \(-(M/D)V\). Integration by parts produces the bulk terms proportional to \(Vb_0+\sigma b_p\). Differentiating the strip's moving boundaries produces their negatives.

The front energy vanishes at the instantaneous velocity reversal. There is no missing impulse term there.

For \(z<1\), the first signal segment has slope
\[
-\frac{4M}{D(1-z^2)}.
\]
The last has the opposite slope, and the combined duration of these two segments is \(D(1-z)\). Thus the single-axis squared-rate integral is
\[
\frac{16M^2}{D(1-z)(1+z)^2}.
\]

Averaging over \(0\le z\le1-\epsilon\) gives
\[
\frac{4M^2}{D}
\left[\ln\frac{2-\epsilon}{\epsilon}
+\frac{2(1-\epsilon)}{2-\epsilon}\right].
\]
This independently confirms (40) and the logarithmic divergence.

For the multipole calculation, the stated spin-two orthogonality normalization and
\[
\int_0^1P_l'(y)^2\,dy=\frac12l(l+1)
\]
give the coefficient
\[
\frac{8M^2}{D}\frac{2l+1}{(l-1)(l+2)}.
\]
The interchange of the nonnegative series and the radial integral is justified.

I also checked the cone solution. Substituting the supplied piecewise function into the Legendre operator gives the required source on both sides of \(c\). Its matching conditions are correct. Integrating the exterior solution reduces the answer to
\[
\frac{M^2}{D}\left[(1+c)^2\ln\frac{1+c}{1-c}-2c\right].
\]

For complete return, \(\ell=0\) makes \(\lambda=0\) and forces \(\partial_uX=0\) almost everywhere. Conservation gives zero integrated transverse stress, so the constant signal must be zero.

The ring transform then satisfies
\[
\int(\mathbf p\cdot\mathbf v-z)_+\,d\mu
=\frac M4(1-z)^2.
\]
Its distributional second derivative gives density \(M/2\) for every projected direction on \((-1,1)\). This exhausts the mass and rules out endpoint atoms. The polynomial argument establishes uniformity.

The return theorem and the uniform tension construction therefore fit together consistently.

### 4.8 Stored numerical results, provenance and attribution

I found no numerical disagreement between the values printed in Tables 1–5 and the supplied `model/results.json` at their displayed precision.

Additional checks include the following.

| Quantity | Check |
|---|---|
| Perpendicular kernel | \(1-2\ln2=-0.38629436\ldots\) |
| Equal mixing | \(\Gamma/m^2=4\ln2=2.77258872\ldots\) |
| Mixing \(p=16/25\) | \(\Gamma/m^2=2.61367278\ldots\) |
| Balanced observer example | \(16h(16/25)=10.4546911\ldots\) |
| Missing-ray example at rest | \(0.95\Gamma+0.01(4/3)=9.9452899\ldots\) |
| Tent energies at delays \(1/4,1/2,1\) | \(0.75,\ 2,\ 8/3\) |
| Cone at \(60^\circ\) | \((9/4)\ln3-1=1.47187765\ldots\) |
| Hemisphere | Zero price, consistent with uniform symmetrization |

The crossing fixtures follow the intended two-ray identity \(\Gamma=4m^2h(p)\). Their `cross` field has the correct sign for the decomposition into two self-products minus twice the cross-product.

Static inspection of `check_paper.py` confirms the advertised counting scheme of 89 table entries, six marked sentence numbers, 185 plot coordinates, 13 formula strings and 29 transcribed formula evaluations. Several additional structural checks are performed without incrementing these counts.

The stored test list contains 60 named tests. The testing approach includes meaningful independent routes for the kernel, sky integration, pulse overlap, radiation spectrum, source conservation and cone calculation. The mutation tests provide useful protection against some accidental transcription errors.

The README is commendably explicit that the numerical examples do not verify Theorems 13 and 17.

The main provenance categories are used appropriately, subject to the Table 2 qualification above. In particular, the gravitational constants and laboratory estimates are separated from the purely mathematical examples.

The paper explicitly acknowledges the established logarithmic soft-radiation sum, Hellings–Downs kernel, gravitational memory law, Shannon entropy, coherent-state interpretation and spin-weighted harmonic machinery. I found no internal evidence that an established result is deliberately being passed off as original.

I found no unresolved citation key, missing bibliography entry, obvious proof-assistant reference, AI-generation residue or unrelated software-project terminology in the supplied scientific text. “Exchange Physics” and “Recognition Physics” occur explicitly in the stated motivation, affiliation and package names. No supplied rule identifies either as a forbidden string.

## 5. Confidence

These are subjective probabilities based exclusively on the supplied evidence. For mathematical claims they concern correctness under the stated hypotheses. For physical identifications they concern the indicated conventional or conditional interpretation. They do not measure experimental feasibility.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Crossing-table entropy identity | 99.9% | Independent kernel and ordered-pair derivations reproduce all coefficients. |
| 2. Tensor expansion and angular detection | 99.9% | Uniform convergence, interpolation and the explicit lower-bound integral are sound. |
| 3. Invariant comparison classification | 99.5% | The two balanced families and maximum argument close the functional equation without hidden smoothness. |
| 4. Linear-gravity and encounter identifications | 96% | The internal normalization and conditional encounter calculation hold. The external source equations could not be inspected. |
| 5. Physical premises as declared model inputs | 100% | The manuscript explicitly stipulates them. No probability of their universal physical validity can be responsibly inferred from these texts. |
| 6. Energy plateau and signed area | 99.9% | Direct Hilbert-space calculation verifies both identities. |
| 7. Spectral uniqueness and logarithmic growth | 99.7% | The finite-measure uniqueness argument and regulated derivative calculation verify the normalization and remainder. |
| 8. Two-delay reconstruction | 99.9% | Pointwise factorization, positivity of the denominator and the moment argument hold. |
| 9. Beam matching and survivor bound | 98% | Detailed reconstruction of the slab, angular estimate and shrinking-cap contradiction succeeds. |
| 10. Tension source and cone calculation | 98% | Conservation, signal, divergence and cone formula check independently. The harmonic identity is an externally attributed input. |
| 11. Complete return implies uniformity | 99.7% | The budget, conservation identity and projected-measure inversion give a complete argument. |
| 12. General numerical reliability as advertised | 0.1% | Explicit counterexamples defeat both the approximate-balance acceptance criterion and the unrestricted exact-pair guarantee. |

**Overall confidence: 96%.**

This number represents my confidence that the manuscript's principal conditional mathematical conclusions, including both return theorems and the worked analytic examples, are correct within their formal scope.

It excludes the unrestricted software accuracy claims, independent physical realization of the source model, priority claims, and the proposition that nature obeys the post-launch law at arbitrarily short scales.

## 6. What would change my mind

### Toward a stronger verdict

- Correcting the two P0 numerical defects and adding regression tests that exercise the actual failure mechanisms.
- Demonstrating independent evaluation of the split-packet entropy cancellation and extending the high-precision comparison to every plotted count.
- Revising the abstract to expose the escaping-energy budget and the observational definition of the launch measure.
- Providing an independently checkable derivation of the source-to-signal rule and energy accounting for the proposed class of sources.
- Supplying an explicit physical realization of a translated reversal that includes its apparatus, satisfies the required endpoint conditions and produces the assumed common spectrum.
- Establishing the beam theorem or a useful quantitative analogue for finite launch duration and finite source size. That would substantially improve the physical reach of the result.

### Toward a weaker verdict

- A counterexample satisfying all five return premises while retaining an atomic launch component.
- A conserved causal stress measure for which the smoothed angular estimate in Appendix A fails despite the stated finite-measure conditions.
- A continuous non-affine, non-logarithmic \(F\) satisfying every boost test in Theorem 8.
- A positive-frequency delay family satisfying D3–D4 but violating the derived spectrum or logarithmic remainder estimate.
- Evidence that the cited gravitational response or energy flux uses a materially different normalization from the one asserted.
- A reproducible disagreement between regenerated values and any published table or plotted coordinate.

Evidence that real sources violate the high-frequency response assumption would weaken the physical application of the return results. It would leave the conditional mathematical implications intact.

## 7. Not checked

- **Execution.** I could not run Python, regenerate outputs, execute the 60 tests, compile the TeX or inspect a rendered PDF. The software findings are based on source inspection and explicit mathematical evaluation.
- **File integrity.** I compared the supplied manifest and checksum entries textually. I could not recompute the hashes or verify byte lengths against original files.
- **Complete numerical reproduction.** I checked the stored tables, fixture relationships and selected independent calculations. I did not independently integrate every numerical quadrature or recompute all 185 plotted coordinates.
- **External citations.** The bibliography is internally connected. Verification of DOI targets, equation numbers, the cited conventions and the content of the referenced publications requires those publications or access to them.
- **Originality.** The supplied sources cannot establish priority for the entropy identity, tensor expansion, uniqueness result or return theorems. Assessing originality requires a literature search.
- **External companion materials.** The linked reports, responses, interactive page, film and original publication repository were unavailable. The portable style file explicitly describes a different reading-copy layout.
- **Physical validity.** No experimental data, source apparatus, independent coupling derivation, nonlinear gravitational solution or short-distance completion is supplied. Testing the physical interpretations requires evidence beyond this mathematical and numerical package.
