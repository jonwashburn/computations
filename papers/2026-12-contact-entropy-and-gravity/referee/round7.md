<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T08:56:37.005767+00:00, input_sha256=38f32b116268f0da4e4d2cc4c5f98fd21c8b1dbc20d5f25cb168a99b75abecd8 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes the contact-entropy identity, the positive moment expansion, the Lorentz-invariance classification, and the conditional delay and return theorems. I found no fatal error in their mathematical proofs and no discrepancy between the printed numerical tables and the supplied results. The most important limitation is the physical status of (R4), which imposes an energy constraint at arbitrarily short times after a point launch. The manuscript acknowledges this limitation, and its return theorem should retain that qualification wherever it is reported. The companion is useful as a numerical reference implementation, subject to several corrections to its arithmetic guarantees and input handling.

## 2. Claims

I use the theorem numbering in `pdf_text`, which agrees with the ordering in `main.tex`.

For the packet results, the standing hypotheses are finite lists of nonzero complex pairs representing future-directed null momenta, positive ray energies, the \(+---\) Lorentz signature, equal incoming and outgoing total four-momenta \(P\), and \(m^2=P\cdot P>0\). Zero pairs may be discarded. The sky measure is normalized to \(d\Omega/(4\pi)\), logarithms are natural, and the signal is exactly (5).

For the return results, the standing hypotheses are all five of (R1)–(R5).

- **R1.** A finite symmetric tensor measure on the causal diamond from the origin to \((D,\mathbf y)\), with \(|\mathbf y|<D\), a finite positive escape measure, initial momentum \((M,0)\), future-causal or zero final momentum, and the weak conservation identity (30) for every stated test function and covector.
- **R2.** Future-causal flux upon contraction with every specified null covector.
- **R3.** An absolutely continuous retarded-time pushforward of the transverse stress for almost every sightline, the specified additive escape signal, and a jointly measurable absolutely continuous representative of the total signal with measurable derivative.
- **R4.** Positive gain and finite integrated squared signal rate between the launch and final cuts, bounded after multiplication by \(G\) by the escaped energy.
- **R5.** A finite positive angular launch energy measure of mass \(M\), zero first spatial moment, and the prescribed initial signal.

These are explicit assumptions. In particular, R5 prescribes the initial signal without independently prescribing the directional energy flow of the interior source.

| Claim | Support | Location | Assessment |
|---|---|---|---|
| **C1.** The crossing tables are probability distributions, and the sky average equals \(2m^2[2S(A,B)-S(A,A)-S(B,B)]\). For two unitarily mixed rays it equals \(4m^2h(p)\). | **PROVED** | Lemmas 1–2, Proposition 3, Theorem 4, Corollary 5, equations (2)–(11) | Complete under the packet hypotheses. The two-ray specialization uses the displayed unitary matrix with \(|\alpha|^2+|\beta|^2=1\). An overall unitary phase has no effect. The code agrees. |
| **C2.** The positive tensor-moment expansion detects precisely the net directional energy distribution. An isolated residual beam obeys the stated lower bound. | **PROVED** | Theorem 6, Proposition 7, equations (12)–(15) | Complete for finite balanced packets. The additional bound requires residual energy \(\delta\) at \(\mathbf p\) and every other involved direction satisfying \(\mathbf p\cdot\mathbf q\le1-g\), \(0<g\le1\). The tail estimate is correct. |
| **C3.** The logarithmic kernel is unique modulo affine terms and scale within the specified class of observer-independent quadratic comparisons. | **PROVED** | Theorem 8, equations (16)–(20) | Complete. Requires a single continuous real \(F\) on \([0,1]\), ordered-pair signed-energy weighting, every balanced configuration on a great circle, and every subluminal perpendicular boost. It does not classify arbitrary Lorentz-invariant observables. |
| **C4.** Crossing probabilities can represent physically sampled encounters between streams. | **IDENTIFIED** | Section 2 following Lemma 1 | The stream-flux formula is attributed to [14]. Equal densities, common overlap and cross section, and weighting by both energies are essential. A controlled measurement of weighted pair frequencies against (4) would test this identification. Actual detector sampling is explicitly assumed. |
| **C5.** The specified signal represents linear gravitational memory, with squared metric normalization \(8G_N^2/(R^2c^8)\) and energy gain \(G_N/c^5\). | **IDENTIFIED** | Sections 1, 3, 7.1 | Supported by the cited linear-memory and radiation-flux results and consistent internal algebra. Restricted to weak sources, the far radiation field, and omission of the waves' own additional memory. Angularly resolved memory and radiated energy from a calibrated source would test it. |
| **C6.** A finite-duration signal costs at least \(G\Gamma/T\). A delayed sign-reversed replica has an energy plateau and signed deficit area \(G\Gamma\). | **PROVED** | Proposition 9, Theorem 10, equations (21)–(23) | The bound requires absolute continuity and a rate confined to an interval of positive length \(T\). The plateau theorem assumes a continuous, compactly supported rate in the real two-component sky Hilbert space, \(G>0\), the quadratic law, and precisely the translated negative rate at every sightline. The physical law and replication are explicit premises. |
| **C7.** The common spectrum is uniquely determined, and the mean count grows logarithmically exactly when \(\Gamma>0\). Two suitable delays determine a compatible common spectrum. | **PROVED** | Theorem 11 and Proposition 12, equations (24)–(28) | Theorem 11 additionally requires positive-frequency positive measures, energy \(\hbar\omega\) per quantum, the energy identity at every delay, and one common \(\nu\) with finite first moment. Proposition 12 separately requires sigma-finiteness and the cross relation for every positive pair of delays. Its moment bound requires a uniform bound \(K\). All these conditions are substantive and explicit. |
| **C8.** The vacuum probability of the completed record falls as a power of delay. | **ASSUMED** | Section 7.3 surrounding Theorem 11 | Ideal coherence is explicitly assumed. Given the cited coherent-state vacuum law and C7 with \(\Gamma>0\), the power law follows. A measurement of the full count distribution and vacuum fraction versus delay would test the state assumption. No physical source is shown to prepare this state. |
| **C9.** The tent pulse has plateau \(8G\Gamma/(3T)\) and logarithmic constant \(25/12-\ln2/3\). | **ARGUED** | Section 7.4, equation (29), Table 4 | Valid. Requires the specified unit-area tent, \(\Gamma>0\), and the preceding delay and spectrum hypotheses. The manuscript states the crucial logarithmic moment without evaluating it explicitly. I independently obtained the stated value. |
| **C10.** Every angular atom of the launch measure is matched by equal escaping energy on its original null ray. At most \(M-a\) remains. | **PROVED** | Theorem 13, Corollary 14, Appendix A | Complete under R1–R5. The mathematical argument actually needs only the finiteness consequence of R4 for the atom-matching step. It establishes equality of energies on specified sets. It does not establish the identity or trajectories of individual quanta. |
| **C11.** Complete return forces a uniform launch measure and zero signal. The surviving-energy bound is attainable for an opposite pair of beams plus a uniform component. | **PROVED** | Proposition 15, Theorem 17, equation (41) | Complete under R1–R5. The necessity result further assumes \(\ell=0\). The sharpness construction uses \(a>0,\ d\ge0\), immediate escape of both opposite beams, and a stationary interior body. The distinction between signal and actual launch flow is expressly acknowledged. |
| **C12.** The specified tension history has the claimed signal, multipole price, divergent atomic price and closed cone formula. A uniform superposition returns all its energy. | **PROVED** | Proposition 16, equations (35)–(40), Section 8.3 | Correct for the displayed source with positive \(M,D\), zero escape, final event \((D,0)\), and a probability measure on axes. The single-axis formula excludes \(|\mathbf n\cdot\mathbf p|=1\). The cone formula requires \(0<\alpha\le90^\circ\). The proof invokes standard spin-harmonic and Legendre results. Only the zero-price members of this family satisfy R4. |

## 3. Problems

### P0 — No demonstrated stop-ship error in the manuscript's numbered results

I found no false numbered theorem, broken central proof, incorrect printed numerical table, or incorrect normalization in the supplied manuscript.

The following issues concern the strength of the numerical assurances, the companion's reusable interfaces, and several statements of scope.

### P1 — The arithmetic guarantee for extremely small answers is too strong

**Location:** `README.md`, “Limits of the arithmetic”; `model/engine.py`, `answer`, `gamma_from_pairs`.

The README says:

> A result outside the range of double precision is refused.

The actual test is:

```python
if not 0 < float(value) < math.inf:
    raise ValueError(...)
```

This checks the result of rounding. A positive value below the smallest positive binary64 number can round upward to that number and pass.

There is a concrete balanced example. Put \(u=2^{-269}\), \(h=(1+i)/2\), and take

\[
A=((u,0),(0,u)),\qquad
B=((hu,hu),(-\bar h u,\bar h u)).
\]

This is an exact unitary mixing with \(p=1/2\). Its totals agree exactly, and therefore the frame correction is zero. Its true answer is

\[
\Gamma=4u^4\ln2=2^{-1074}\ln2.
\]

Under ordinary binary64 rounding, conversion returns \(2^{-1074}\). The relative error is approximately \(44.27\%\). The displayed acceptance test permits it.

This does not affect the published examples. It defeats an advertised protection of the high-precision interface.

**Fix.** Check the conversion error against the high-precision result before accepting the float, or expose a Decimal-returning interface. Add a regression test using the example above. State the precision guarantee separately from the balance-defect tolerance.

### P1 — Cone accuracy claims exceed the supplied error analysis and tests

**Location:** `README.md`, “Limits of the arithmetic”; `model/engine.py`, `turning_price`, `turning_price_multipoles`, `turning_price_direct`; `tests/test_model.py`, `Tension`.

The README says:

> The closed form has all its digits throughout, also near 90 degrees

and describes the multipole and direct calculations as accurate to \(10^{-6}M^2/D\) and one percent, respectively, over their stated ranges.

The stable reformulation near \(90^\circ\) in `turning_price` is good. The assertion covering the entire numerical domain is excessive. For instance, a positive binary64 half-angle of \(2^{-1074}\) degrees rounds to zero in the conversion to radians. The positive-angle branch subsequently evaluates the logarithm of zero, although the mathematical price is finite.

There is also a coverage discrepancy.

- The multipole tests use five-decimal-place `assertAlmostEqual` comparisons, which permit errors approaching \(5\times10^{-6}\).
- The direct relative comparison is tested at \(5,15,30,60,80\) degrees. The advertised lower endpoint is one degree.
- At exactly \(90^\circ\) the comparison price is zero, so a relative percentage guarantee needs a separate endpoint convention. The direct quadrature uses `cos(radians(alpha_degrees))` rather than the endpoint-preserving helper.

I found no disagreement in the displayed cone table. The issue is the broader accuracy contract.

**Fix.** Supply error bounds or describe the accuracy as observed at specified test points. Test the actual advertised tolerance and the endpoints. Evaluate the small-angle logarithm without first forming an underflowing radian argument, or declare an explicit minimum supported angle.

### P1 — The surviving-energy helper silently mishandles one-shot iterables

**Location:** `model/engine.py`, `largest_survivor`; `tests/test_model.py`, `test_subtraction_in_the_corollary`.

The function traverses `beam_energies` twice:

```python
a = math.fsum(beam_energies)
...
return max(0.0, math.fsum([total_energy, *(-b for b in beam_energies)]))
```

Consequently,

```python
largest_survivor(1.0, iter([0.5, 0.5]))
```

returns \(1\) because the first sum consumes the iterator. The correct bound is zero. The function also validates the sum without rejecting individual negative beam energies.

All supplied calls use reusable lists, so the stored fixtures avoid the defect.

**Fix.** Materialize the energies once, check that every energy is finite and nonnegative, and use that same collection for validation and subtraction. Alternatively, explicitly restrict and enforce the input type. Add iterator and invalid-energy tests.

### P1 — The physical interpretation of the return theorem has a decisive unverified premise

**Location:** `main.tex`, abstract, Sections 8.1 and 9, equation (32).

The physical limitation deserves to be stated precisely. The proof uses finite integrated squared rate all the way down to arbitrarily small positive retarded times. Neither conservation nor causal stress supplies that estimate.

The manuscript explicitly says:

> We know of no derivation of (R4) for a launch that a physical source could perform.

This is an honest admission. It prevents the broader conclusion that physically realizable sharply directed light must necessarily escape a confining system.

The distinction is particularly important because the single-axis tension history satisfies conservation and causal flux, returns all its energy, and violates R4. The manuscript supplies its own counterexample to an attempted deduction from conservation and causal flux alone.

**Fix.** Preserve the conditional wording in the abstract and conclusions. In any experimental or engineering interpretation, distinguish a finite-resolution model from the ideal point-launch limit. A derivation or independent validation of the energy law at those scales would support a stronger physical conclusion.

I do not count this as a gap in Theorem 13.

### P2 — “The change is not zero” is ambiguous

**Location:** `main.tex`, abstract; Theorem 11; Section 5.

The abstract says:

> If one spectrum also serves every delay and the change is not zero, the mean number of quanta sent out grows without bound

The theorem says:

> \(N\) is unbounded if and only if \(\Gamma>0\).

A nonzero rate, a change of labels, and a change in the list of rays can all have \(\Gamma=0\). The manuscript itself establishes these distinctions.

**Fix.** Say “if the net integrated signal has \(\Gamma>0\).”

### P2 — The exact-setting guarantee in the manuscript checker has exceptions

**Location:** `README.md`; `check_paper.py`, `check`.

The README says:

> The angles, speeds and delays they are calculated for must be printed exactly.

Angles and speeds have dedicated Decimal comparisons. Decimal delays are instead converted to binary floats. Replacing the first delay by `0.25000000000000001` would pass the comparison with `0.25`.

The same limitation applies to the float-based comparison of horizontal plot positions.

**Fix.** Compare the decimal tokens to exact expected Decimal values, including powers of ten. Add a mutation that differs below binary64 resolution.

### P2 — Crossing-table marginal coverage is incomplete

**Location:** `tests/test_model.py`, `test_table_is_a_distribution`; `model/engine.py`, `contact_table`.

The test checks nonnegativity after the implementation has already clipped negative products to zero. It checks the total sum and omits the specific row and column identities proved in Lemma 1.

**Fix.** Test each marginal against \(k_i\cdot P/m^2\), including boosted and unequal-energy packets. Separately check raw Lorentz products before clipping, with a scale-aware floating-point allowance.

### P2 — A few statements merit tighter mathematical wording

**Location:** `main.tex`, Sections 6, 7.3, 7.4 and 8.1.

- Equation (6) initially defines \(\Gamma\) for balanced changes. Table 3 uses its natural extension to unbalanced lists. Explicitly introduce that extension before the table.
- For displaced reversals, the directionwise delay bound uses the effective delay \(s(1-\mathbf n\cdot\mathbf d)\). A sufficient uniform condition for the large-delay estimate is \(s_1(1-|\mathbf d|)>2T\). The leading coefficient is correct.
- Equation (29) would benefit from one line evaluating the logarithmic moment, as given in Section 4 below.
- R3 would be clearer if written explicitly as \((k_{\mathbf n})_\#\Theta(w,w)=X_{\rm in}(u,\mathbf n)\,du\). This is the interpretation the proofs use.

### Attribution, provenance and source hygiene

The manuscript attributes the Hellings–Downs kernel, soft-radiation logarithm, classical memory formula, radiation energy law, coherent-state vacuum probability and spin-harmonic machinery. I found no clear attempt to present any of those as a newly discovered standard result.

The originality claims concerning the entropy interpretation, tensor expansion and classification remain literature claims that I could not independently establish.

The `[Calculated]`, `[Assumed]` and `[Model input / derived bound]` distinctions are substantially consistent across the manuscript, README and stored results. In particular, the laboratory and Planck-scale figures are correctly identified as depending on imported constants and physical normalization.

I found no Lean or proof-assistant references, AI references, or unexplained software-development terminology in the scientific argument. The institutional identifiers and the reference to “Exchange Physics” are explicit contextual material. No list of forbidden brand strings was supplied.

All internal citation keys appear to resolve to bibliography entries. I found no unresolved numbered reference in the extracted PDF text.

## 4. What is solid

### 4.1 Independent reconstruction of the angular kernel and entropy identity

Choose the first transverse axis along the projection of \(\mathbf p\). Write \(z=\mathbf n\cdot\mathbf p\), \(x=\mathbf p\cdot\mathbf a\), and \(y=\mathbf n\cdot\mathbf a\). Then

\[
\Re\kappa
=\frac{2(x-zy)^2}{(1-z^2)(1-y)}-(1+y).
\]

Expanding \(x-zy=x-z+z(1-y)\) gives the ring mean

\[
\frac{2}{1-z^2}
\left[|x-z|+2z(x-z)+z^2(1-zx)\right]-(1+zx).
\]

Here the reciprocal average is \(1/|x-z|\) for \(x\ne z\). At \(x=z\) its coefficient vanishes before integration, so the apparent singularity is harmless.

Simplifying gives exactly

\[
\mathcal R(z,x)=
\frac{4(x-z)_+}{1-z^2}
-\frac{(1-z)[1+(2+z)x]}{1+z}.
\]

Take \(\mathbf p\) to be the first ray. Its response is the real number \(1+z\). The normalized angular average is therefore

\[
\begin{aligned}
\Lambda(x)
&=2\int_{-1}^x\frac{x-z}{1-z}\,dz
-\frac12\int_{-1}^1(1-z)(1+2x+zx)\,dz\\
&=2\left[1+x+(1-x)\ln\frac{1-x}{2}\right]
-\frac12\left[2+\frac{10x}{3}\right]\\
&=1+\frac{x}{3}+2(1-x)\ln\frac{1-x}{2}.
\end{aligned}
\]

The limiting value at \(x=1\) is \(4/3\).

For signed energies \(e_i=\varepsilon_i E_i\), balance eliminates the affine part because

\[
\sum_{ij}e_ie_j(1+x_{ij}/3)
=\left(\sum_i e_i\right)^2+
\frac13\left|\sum_i e_i\mathbf a_i\right|^2=0.
\]

Set \(d_{ij}=k_i\cdot k_j\). For positive products,

\[
\ln\frac{1-x_{ij}}2
=\ln\frac{d_{ij}}{m^2}
-\ln\frac{E_i}{m}
-\ln\frac{E_j}{m}
-\ln2.
\]

Every term depending on one index disappears through

\[
\sum_j\varepsilon_jd_{ij}
=k_i\cdot(P_B-P_A)=0.
\]

The zero products contribute zero by continuity. The remaining ordered-pair sum gives

\[
\Gamma
=2m^2[-S(A,A)-S(B,B)+2S(A,B)].
\]

The mixed blocks have negative signed-energy products and negative entropy sums. Their total contribution is consequently positive, with coefficient \(4m^2\).

For two rays, \(|\det(r_1,r_2)|^2=m^2\), and the mixed probabilities are \(p/2,(1-p)/2,(1-p)/2,p/2\). This yields

\[
\Gamma=4m^2h(p).
\]

For opposite rays of individual energy \(e\), \(m=2e\), giving \(16e^2h(p)\).

**Result:** Every sign, factor of two, endpoint convention and sky normalization holds.

### 4.2 Moment expansion, null space and observer classification

With \(t=(1+x)/2\),

\[
(1-t)\ln(1-t)=-t+\sum_{n=2}^{\infty}\frac{t^n}{n(n-1)}.
\]

The series is uniformly convergent on the closed interval by comparison with the telescoping summable coefficients. Its affine part vanishes by balance. The tensor-product identity converts each remaining quadratic form to a squared Euclidean tensor norm.

The finite-support null-space argument is complete. The time component of \(v=(1,\mathbf a)/\sqrt2\) supplies the lower-degree monomials. One explicit polynomial isolating a direction \(\mathbf q\) is

\[
f_{\mathbf q}(\mathbf a)=
\prod_{\mathbf r\ne\mathbf q}
\frac{1-\mathbf a\cdot\mathbf r}
{1-\mathbf q\cdot\mathbf r}.
\]

The isolated-direction bound also checks:

\[
\frac12\int_{1-g}^1
\frac{16\delta^2}{(1+z)^2}\,dz
=\frac{4\delta^2g}{2-g}.
\]

For Theorem 8, the perpendicular boost multiplies the energies by \(\gamma\) and the angular arguments by \(r=\gamma^{-2}\). The scaling equation therefore has exactly the stated factor \(r\).

I checked the polarized four-direction construction in (19). After removing the affine interpolant it gives

\[
H(u)+H(u')=2xH(y)+2yH(x).
\]

The diagonal relation is \(H(2x^2-1)=4xH(x)\). At any nonzero absolute maximum, \(|x_0|\le1/4\), and \(H(1/2)=0\). Taking \(y=1/2\) places both transformed arguments at absolute value greater than \(3/5\), where the diagonal relation bounds each value by \(5\|H\|_\infty/12\). The contradiction is valid.

The remaining relation \(f(rt)=rf(t)+tf(r)\) reduces to the continuous additive equation after dividing by \(rt\) and changing variables logarithmically.

**Result:** The classification is rigorous within its stated class. Continuity is sufficient. No differentiability assumption is concealed.

### 4.3 Independent reconstruction of the delay spectrum and logarithmic coefficient

Expansion of the squared rate directly gives

\[
W(s)=2G[C(0)-C(s)].
\]

Compact support gives \(C(s)=0\) for \(|s|\ge T\). Fubini is justified by the integrability of the compactly supported rate, and

\[
\int_{\mathbb R}C(s)\,ds
=\left\|\int f(u)\,du\right\|^2=\Gamma.
\]

Evenness gives the signed area \(G\Gamma\), with no remaining factor of two.

Write \(F(\omega)=\|\hat f(\omega)\|^2\). For the real Hilbert-space signal, \(F\) is even. With the manuscript's Fourier convention,

\[
C(s)=\frac1\pi\int_0^\infty F(\omega)\cos(\omega s)\,d\omega.
\]

The energy identity and common spectrum imply that the cosine transform of the finite signed measure

\[
d\sigma=\hbar\omega\,d\nu-\frac G\pi F(\omega)\,d\omega
\]

is constant. Its even extension can consequently have support only at zero. Since it has no atom there, it vanishes. Thus (25) follows.

Differentiating the resulting count is justified by \(F\in L^1\). Exponential regularization gives, for \(s>T\),

\[
\begin{aligned}
N'(s)
&=\frac{2G}{\pi\hbar}
\int\frac{C(v)}{s-v}\,dv\\
&=\frac{2G}{\pi\hbar}
\left[\frac{\Gamma}{s}
+\int\frac{v^2C(v)}{s(s^2-v^2)}\,dv\right].
\end{aligned}
\]

The second equality follows by evenness. For \(s>2T\),

\[
\left|N'(s)-\frac{2G\Gamma}{\pi\hbar s}\right|
\le \frac{8Gc_2}{3\pi\hbar s^3}.
\]

Integrating gives

\[
\frac{4Gc_2}{3\pi\hbar}
\left(s_1^{-2}-s_2^{-2}\right),
\]

which is slightly stronger than the printed bound.

The remainder estimate also establishes convergence of \(N(s)-(2G\Gamma/\pi\hbar)\ln s\) to a finite constant. This justifies the claimed asymptotic proportionality of the coherent vacuum probability.

Proposition 12's use of incommensurate delays correctly removes common positive-frequency zeros. Its Fatou argument supplies the claimed first-moment bound.

**Result:** The Fourier normalization, derivative sign, prefactors, error bound and infrared qualification all hold. The common-spectrum assumption is indispensable.

### 4.4 Independent calculation of the tent constant

Set \(T=\Gamma=1\). Direct integration of two unit-area tents gives the even autocorrelation

\[
C(v)=\frac83\left[(1-|v|)_+^3
-4(1/2-|v|)_+^3\right].
\]

Thus \(C(0)=4/3\) and \(W_\infty/G=8/3\).

For \(q>-1\), integration of the two cubic pieces yields

\[
A(q)=\int C(v)|v|^q\,dv
=\frac{32(1-2^{-q-2})}
{(q+1)(q+2)(q+3)(q+4)}.
\]

Since \(A(0)=1\),

\[
A'(0)=\frac{\ln2}{3}
-\left(1+\frac12+\frac13+\frac14\right)
=\frac{\ln2}{3}-\frac{25}{12}.
\]

The logarithmic moment therefore has precisely the value used in (29). The evenness of \(C\) eliminates the first inverse-delay correction, leaving an \(O(T^2/s^2)\) term.

The displayed overlap function and `overlap_moment` implement these same formulas.

**Result:** The tent plateau and logarithmic constant are correct.

### 4.5 Independent audit of the beam escape proof

This is the manuscript's most consequential mathematical argument.

**Step 1.** Testing conservation with \(q(k)g\), where \(g(0)=0\), moves the differentiated \(q\) term to the right with a minus sign. This gives

\[
\Phi_q=-q'(k)\Theta(k,\cdot)+q(k)(1,\mathbf v)\lambda.
\]

Both terms are future causal. Testing with \(q(k)\) gives the correct total \(q(0)P\). Symmetry supplies

\[
\int t\,\Phi_q(k)=\int k\,\Phi_q(t).
\]

Combining the causal-cone inequality \(r^2\le2tk\) with the transverse causal-flux inequality gives

\[
\int r|\Phi_{q\perp}|
\le2\int k\Phi_q(t)\le2Tq(0)M.
\]

The use of densities with respect to a common dominating measure is legitimate.

**Step 2.** The smearing functions satisfy \(h(0)=4\), \(j(0)=12/T\), and have the required differentiability. Differentiating the transverse frame generates the stated \(-2\Theta(\xi_1,Z)\) term. The two quadratic test functions eliminate the mixed stress terms by symmetry.

The resulting contributions are bounded respectively by \(24M\sqrt{2DT}\) and \(8M\sqrt{2DT}\). Division by \(T\) and integration in polar angle give the printed bound

\[
128M\sqrt{D(1-z)/T}.
\]

No angular regularity of the original source density is silently required. Differentiation occurs against the finite tensor measure with smooth angular test coefficients.

**Step 3.** The escape smearing factor is exactly

\[
\frac1T\int_{k}^{T}4(1-u/T)^3du
=(1-k/T)_+^4.
\]

Its frozen-direction replacement has the stated error bound. Bounded convergence applies to both finite measures because the ring kernel is bounded by two. The simultaneous limit isolates precisely the escape events satisfying \(\mathbf v=\mathbf p\) and \(k_{\mathbf p}(x_*)=0\). The latter condition places the event on the original null ray.

**Step 4.** A mismatch of magnitude \(\delta>0\) produces a cap of normalized area \(\eta T/(2D)\). Squaring its ring-mean lower bound yields

\[
\langle|X(0)-X_T|^2\rangle
\ge\frac{\delta^2\eta T}{2D}.
\]

Absolute continuity and Cauchy–Schwarz give the competing estimate

\[
\langle|X(0)-X_T|^2\rangle
\le T\left\langle\int_0^T|\partial_uX|^2du\right\rangle=o(T).
\]

The final little-\(o\) follows from integrability under R4. The contradiction is complete.

The almost-everywhere sightline qualifications suffice. One may fix an arbitrary \(\mathbf p\) and apply spherical disintegration for that direction. A single exceptional set working simultaneously for every possible axis is unnecessary.

**Result:** All four steps, including the signs and constants, hold under R1–R5. The proof establishes a genuine conditional restriction beyond the conservation identity.

### 4.6 Uniform return and the tension construction

For \(\ell=0\), positivity gives \(\lambda=0\), conservation gives \(P'=P\), and R4 forces a constant signal along almost every sightline. The spatial linear test functions make its retarded-time integral vanish. Positive interval length then forces that constant to be zero.

The ring inversion gives

\[
\int(\mathbf p\cdot\mathbf v-z)_+\,d\mu
=\frac M4(1-z)^2.
\]

Twice differentiating distributionally yields projected density \(M/2\) on \((-1,1)\). This exhausts the positive measure's total mass and rules out endpoint atoms. The ensuing polynomial argument correctly identifies the uniform measure.

For the tension history, the front integration-by-parts terms cancel the moving-boundary terms of the strip with the required negative stress sign. The strip flux is causal. The switched front denominators give the signed signal (35).

An independent check of its single-axis integrated price gives

\[
\int_0^D|\partial_uX|^2du
=\frac{16M^2}{D(1-z)(1+z)^2}.
\]

Integrating in \(z\) from zero to \(1-\epsilon\) recovers (40), including its rational term.

For the multipole calculation, the squared normalization of the order-two associated Legendre functions and

\[
\int_0^1P_l'(y)^2dy=\frac{l(l+1)}2
\]

reduce the coefficient to

\[
\frac{8M^2}{D}\frac{2l+1}{(l-1)(l+2)}.
\]

The positive-series interchange is justified. The even-degree limit detects atoms on unoriented axes, including the combined mass of antipodal directions.

Finally, integrating the stated outer solution for \(v\) in the cone calculation gives (37). At \(c=1/2\) the dimensionless price is

\[
\frac94\ln3-1=1.4718776495\ldots,
\]

matching Table 5 and both stored numerical routes to their displayed precision.

**Result:** The tension construction, divergence, cone formula and uniform-return example are internally sound.

### 4.7 Numerical and documentary consistency

I compared the five typeset tables with `model/results.json` and inspected their generating functions.

| Quantity | Independent or stored comparison | Finding |
|---|---:|---|
| \(\Lambda(0)\) | \(1-2\ln2=-0.3862943611\ldots\) | Correct |
| \(\Gamma/m^2\), \(p=1/2\) | \(4\ln2=2.7725887222\ldots\) | Correct |
| \(\Gamma/m^2\), \(p=16/25\) | \(2.6136727792\ldots\) | Correct |
| Three-ray example | Entropy \(1.1994447712\), sky \(1.1994144820\) | Both round to \(1.1994\) |
| Balanced observer example | \(10.4546911167\ldots\) | Correct |
| Tent plateau | \(8/3\) | Correct |
| Tent logarithmic constant | \(1.8522842731\ldots\) | Correct |
| Laboratory lower bound | \(3.0566636527\times10^{-31}\,\mathrm J\) | Correct under supplied constants |
| Planck energy | \(1.9560816361\times10^9\,\mathrm J\) | Correct under supplied constants |
| Count slope at that energy | \(8\ln2/\pi=1.7650848012\ldots\) | Correct |

The metric contraction contributes a factor of two from the norm of the traceless polarization matrix. Combining the resulting \(8G_N^2/(R^2c^8)\) with \(c^3/(32\pi G_N)\) and the sphere area \(4\pi R^2\) gives \(G_N/c^5\), as stated.

The checker counts are consistent with the source structure. There are 89 counted table entries, six counted sentence values, 185 plotted points, 13 formula strings and 29 formula evaluations. The plotted-point count decomposes as \(74+74+37\).

The fixture conventions distinguish the signed signal cross product from a probability. The examples of parallel splitting, full swaps, nonorthogonal incoming directions, and unequal outgoing energies are consistent with the relevant formulas.

The tests include useful independent calculations and mutation checks. The README appropriately acknowledges that numerical experiments do not establish Theorems 13 and 17.

## 5. Confidence

The probabilities below concern the claims under their stated mathematical or physical-model conditions. They do not assign empirical probabilities to the existence of an unspecified experimental realization.

| Claim | Probability true as scoped | Reason |
|---|---:|---|
| C1 | 99.99% | Direct reconstruction of the kernel, entropy cancellation and two-ray factors. |
| C2 | 99.99% | Uniformly convergent positive series and explicit finite-support interpolation. |
| C3 | 99.9% | The functional-equation and maximum arguments close without extra regularity. |
| C4 | 97% | Correct conditional sampling calculation, with the underlying external flux citation unverified. |
| C5 | 97% | Internally consistent polarization and flux normalization, conditional on the imported gravitational formulas. |
| C6 | 99.99% | Direct Hilbert-space calculation with sufficient integrability. |
| C7 | 99.9% | Fourier uniqueness, regularization, moment control and error coefficient all check. |
| C8 | 99% | Correct conditional consequence of the stated ideal coherent-state rule. Physical coherence remains unestablished. |
| C9 | 99.99% | Independently evaluated the overlap and logarithmic moment. |
| C10 | 99% | The measure-valued proof survives detailed reconstruction, including the shrinking-cap argument. |
| C11 | 99.9% | Conservation, zero-price rigidity and projected-measure inversion are complete. |
| C12 | 99% | Source conservation, signal, multipole normalization and cone solution agree. The external harmonic reference remains unchecked. |

**Confidence in the work as a whole: 96%.**

Here “the work as a whole” means that the principal mathematical results hold under the expressly stated assumptions and that the printed example values represent those results to the displayed precision. It excludes priority claims, universal software accuracy assurances, and the empirical applicability of the point-launch model.

## 6. What would change my mind

### Toward stronger acceptance

- An independent derivation of R3 and R4 from a specified dynamical source theory, including a consistent accounting of escaping energy and the launch and gathering transients.
- A controlled finite-size and finite-duration launch analysis showing how the atomic escape conclusion changes as the idealized limit is approached.
- Independent verification of the cited memory, soft-spectrum and spin-harmonic normalizations against their original publications.
- Demonstrated physical preparation of the translated negative signal and common spectral record, followed by measurements of the plateau, signed area, logarithmic count and vacuum fraction.
- A clean independent numerical reproduction with corrected arithmetic contracts and explicit tests at the supported domain boundaries.

### Toward rejection

- A finite balanced packet violating the entropy identity under exactly the stated sky convention, or a continuous non-affine, nonlogarithmic kernel satisfying all the specified invariances.
- A counterexample to the spectrum uniqueness or growth theorem satisfying the common positive-frequency measure and all-delay energy conditions.
- A finite measure-valued source satisfying every one of R1–R5 with a mismatched launch atom, or with \(\ell=0\) and a nonuniform launch measure.
- Failure of the spin-two harmonic identity with the normalization used in Proposition 16, or a demonstrable missing boundary contribution in the tension-source calculation.
- A reproducible discrepancy between a printed result and the stated generating calculation beyond the displayed rounding tolerance.

A source that violates R4 while returning beams would limit the physical application of the theorem. Such a source is already present in the manuscript and does not refute its conditional mathematics.

## 7. Not checked

I read the supplied manifest, manuscript, extracted PDF text, README, reproduction and checking scripts, numerical engine, result-generation code, both JSON files, recorded test list, both test modules, portable style file, requirements, license and checksum list.

The following could not be independently verified from the supplied room.

- **Execution.** I did not run Python, regenerate the JSON files, execute the 69 recorded tests, or repeat the mutation suite. The test list records reported successes. Independent confirmation requires an execution environment.
- **High-precision numerical claims.** I inspected the algorithms and reference comparisons but did not recompute every plotted point, all 400 random trials, or every high-precision comparison.
- **File integrity.** I did not compute cryptographic digests or independently confirm the byte-level identities asserted by the manifest and checksum file.
- **Typesetting.** I compared the extracted text with the TeX source. I could not inspect the original rendered PDF, verify graphical placement, distinguish every extraction artifact from a typesetting issue, or compile the portable reading copy.
- **External literature.** The cited publications were not supplied. Their equation numbers, exact attribution, numerical conventions, bibliographic accuracy, and the asserted absence of earlier equivalent results require the original sources and a literature search.
- **External artifacts.** The linked interactive page, film, calculation repository, and `referee/` collection were unavailable. Their existence and consistency were not established.
- **Physical realization.** No experimental measurements or independent dynamical derivation of the all-scale source-energy premise were supplied. The applicability of that premise to realizable light sources remains open.
