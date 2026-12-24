<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T08:11:12.560285+00:00, input_sha256=6191635c42cb980cfc1f254ddeda76ab434bde4c65406f4f6aac45e6d232626d -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes its principal mathematical results, including the entropy identity, the characterization of invariant comparisons, the logarithmic count law under the common-spectrum assumption, and the conditional return theorems. I found no fatal error in those proofs. The most important scientific limitation is that the all-scale radiation condition in (R4) is a physical premise whose applicability to point launches has not been established. The companion calculations support the printed examples, but the numerical implementation has a demonstrable failure at sufficiently short delays. I would accept the mathematical results as conditional theorems and retain the computational package as a reference implementation after correcting its numerical limitations.

## 2. Claims

The following assessment uses the theorem and equation numbering in `pdf_text`, checked against `main.tex`.

Three sets of hypotheses recur throughout the results.

- **Packet hypotheses.** Finite lists of nonzero complex pairs, positive energies and unit directions as in (2), future null momenta with signature \(+---\), common total four-momentum \(P\), \(m^2=P^2>0\), the prescribed response (5), coherent addition before squaring, normalized sky measure \(d\Omega/(4\pi)\), and natural logarithms with \(0\ln0=0\).
- **Delay hypotheses.** A real Hilbert space of two-component square-integrable sky signals, \(G>0\), the quadratic energy law (21), and, for Theorems 10–11, a continuous Hilbert-space-valued rate \(f\) supported in an interval of length \(T>0\), with the exact opposite translated rate for the reversal.
- **Return hypotheses.** A finite causal diamond from the origin to \((D,\mathbf y)\), \(D>|\mathbf y|\), initial momentum \((M,0)\), a finite symmetric tensor measure satisfying the weak conservation equation (30), a finite positive escape measure and future-causal final momentum (R1), future-causal contractions with every specified null covector (R2), the prescribed retarded-time density and escape signal with an absolutely continuous, jointly measurable representative and derivative (R3), the all-scale integrated energy inequality with \(G>0\) (R4), and a positive angular launch measure of mass \(M\), zero first spatial moment and prescribed initial signal (R5). The endpoint transition costs are excluded.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | The sky-averaged response is an entropy difference, reducing to \(4m^2h(p)\) for two-ray mixing. | PROVED | §§2–4, Lemmas 1–2, Proposition 3, Theorem 4, Corollary 5 | Complete under the packet hypotheses. The two-ray corollary additionally assumes the displayed unitary mixing with \(|\alpha|^2+|\beta|^2=1\). A common unitary phase is immaterial. |
| 2 | The positive tensor-power expansion determines exactly which balanced changes have zero response and gives quantitative lower and tail bounds. | PROVED | §5, Theorem 6, Proposition 7, (13)–(15) | Complete for finite packets. The isolated-direction bound additionally requires the stated angular gap \(0<g\le1\). No hidden separation hypothesis enters the zero-response characterization. |
| 3 | Lorentz invariance determines the continuous pairwise comparison kernel modulo affine terms and scale. | PROVED | §6, Theorem 8 | Complete for continuous real \(F\) on \([0,1]\), the specific ordered-pair quadratic form (16), every balanced great-circle configuration, and all perpendicular subluminal boosts. The restriction to this comparison class is essential and explicitly admitted. |
| 4 | The crossing tables describe weighted encounter probabilities, and the prescribed signal represents linear gravitational memory with the stated normalization. | IDENTIFIED | §§2–3, 7.1 | The flux interpretation requires equal stream densities, common cross section and overlap, and the specified energy weighting. The gravitational identification uses cited external physics. Tests would compare measured pair frequencies and far-zone polarization-resolved memory against the respective predictions. Neither identification follows from the spinor algebra. |
| 5 | The outgoing energy obeys a duration bound, reaches a plateau for separated pulses and has signed deficit area \(G\Gamma\). | PROVED | §7.1–7.2, Proposition 9, Theorem 10 | Proposition 9 requires an absolutely continuous change with square-integrable rate over a duration \(T\). Theorem 10 uses the delay hypotheses. The exact translated negative copy carries the experimental content of the area identity. |
| 6 | One positive-frequency spectrum describes every completed trial, with energy \(\hbar\omega\) per quantum. | ASSUMED | §7.3, (24) | Explicit. Requires positive measures on \((0,\infty)\), a common positive \(\nu\) with finite first frequency moment, and the measured energy identity for every delay. The manuscript correctly exhibits an alternative allowed by the energy law alone. |
| 7 | Those spectral assumptions determine \(\nu\) uniquely and imply logarithmically unbounded mean count exactly when \(\Gamma>0\). | PROVED | §7.3, Theorem 11, Proposition 12 | Complete under the delay hypotheses, Claim 6 and \(\hbar>0\). Proposition 12 separately assumes \(\sigma\)-finite positive measures satisfying every cross relation, with a uniform first-moment bound for its final assertion. |
| 8 | The vacuum probability decays as a power of delay in an ideal coherent record. | IDENTIFIED | §7.3 | The coherent-state vacuum formula is an external input. The exponent then follows from Theorem 11. A measurement of the vacuum fraction over repeated trials, together with the frequency-resolved count and controlled detection efficiency, would test this identification. |
| 9 | Every atom of the launch measure is matched by escape energy on its original null generator, giving the survivor bound. | PROVED | §8.1–8.2, Theorem 13, Corollary 14, Proposition 15, Appendix A | The return hypotheses suffice. The proof genuinely establishes atomic matching. The construction attaining the bound uses the freedom in the signal-based launch definition. No individual particle trajectory is determined. |
| 10 | The tension source obeys conservation and causal flux, has the stated signed signal, and yields the even-multipole and cone-price formulas. | PROVED | §8.3, Proposition 16 | Complete for the specified source with \(M,D>0\), a probability measure on axes and, for the cone expression, uniform angular filling with \(0<\alpha\le90^\circ\). Uses the stated standard spin-harmonic identity. A single axis violates (R4), as acknowledged. |
| 11 | Full return forces uniform launch and a vanishing signal. | PROVED | §8.4, Theorem 17 | Complete under the return hypotheses and \(\ell=0\). The zero-cost implication is supplied directly by (R4). Conservation and the ring inversion supply the remaining, substantive conclusions. |
| 12 | The numerical reproduction and comparison procedures substantiate the reported examples to the stated precision. | ARGUED | Reproducing the numbers, `README.md`, companion scripts, JSON and tests | The supplied outputs and static inspection support the displayed examples. Execution, checksum verification and independent confirmation of all accuracy claims remain outstanding. The implementation also has a short-delay numerical failure outside the tabulated range. |

## 3. Problems

### P0 — Short-delay numerical cancellation produces a false zero

**Files:** `model/engine.py`, functions `overlap`, `work`, `log_potential`, `distance`. Related coverage in `tests/test_model.py`, class `Delay`.

This is a defect in the companion implementation. It does not invalidate Theorems 10–11 or the printed delay table.

For the unit tent and \(0<s<1/2\), the code's own spline gives

\[
C(s)=\frac43-8s^2+8s^3,
\qquad
W(s)=16s^2(1-s).
\]

Take \(s=2^{-30}\). In `overlap`, \(x=2s=2^{-29}\), so \(x^2=2^{-58}\). This is smaller than half a binary64 spacing at \(2/3\). The subtraction rounds away, and the subsequent cubic term is even smaller.

Consequently the implementation evaluates

\[
\texttt{overlap}(s)=\texttt{overlap}(0)
\]

and returns zero from `work`, although the correct result is

\[
2^{-56}(1-2^{-30})>0.
\]

This is a representable positive result with a 100% relative error.

There is a related count problem. For sufficiently small positive \(s\), the expression `x + 2 - j` in `log_potential` produces exactly the same floating-point arguments as at zero. For example, this happens at \(s=2^{-54}\) and \(2^{-55}\). The calculated counts therefore coincide although the physical integral distinguishes these delays.

**Fix.** Evaluate the short-delay work polynomial directly. Introduce a stable small-\(s\) expansion or higher precision for the count, and test relative accuracy down to substantially smaller delays. Alternatively, explicitly refuse inputs below a documented accuracy threshold.

### P1 — The physical reach of the return theorem needs a sharper boundary

**File:** `main.tex`, §1, §8.1, §9. Corresponding passages in `pdf_text`.

The manuscript says:

> “General relativity supplies both at linear order, with \(G=G_{\mathrm N}/c^5\)”

The actual return theorem invokes the considerably stronger premise

\[
G\left\langle\int_0^{k_{\mathbf n}(x_{\mathrm f})}
|\partial_uX|^2\,du\right\rangle\le\ell
\]

at arbitrarily short retarded times, for a singular point-source model.

The far-zone calibration of the response and leading radiated energy does not establish the validity of this extrapolation. The weak-field calculation also distinguishes a metric perturbation linear in the source from an energy flux quadratic in the perturbation.

The abstract and §9 already state substantial qualifications. I therefore find a scope and interpretation problem here, without a mathematical gap in Theorem 13.

**Fix.** Distinguish explicitly the linear metric response, the leading quadratic flux and the separate all-scale point-source assumption. State that no derivation establishes (R4) for a physically realizable point launch.

### P1 — The manuscript checker accepts incorrect independent variables

**Files:** `check_paper.py`, functions `same` and `check`. `tests/test_mutations.py`.

The checker rounds expected values to the precision selected by the manuscript itself. This is appropriate for displayed dependent quantities. It can silently change the experiment described by an independent variable.

For example, replace the first-column entry `$0.5$` in the kernel table by `$0$`, leaving its other entries untouched. The checker rounds \(0.5\) to the integer \(0\) using `ROUND_HALF_EVEN` and accepts that particular comparison. The exact kernel expression is then checked against the original model row.

The result is a table with two rows labelled zero and different kernel values. The checker has no corresponding uniqueness check. The observer-speed column has a similar problem.

The README describes the checker as comparing marked numbers and documents its textual limitations, but the mutation tests leave this material weakness exposed.

**Fix.** Require exact numerical equality for the prescribed abscissae, angles and speeds. Test deliberate precision reduction and duplicate independent-variable labels.

### P1 — The crossing fixtures incompletely specify their energy convention

**Files:** `model/results.py`, `fixtures`, `pair_at`. `model/fixtures.json`, `about`.

The fixture description groups several datasets under:

> “[Calculated] unit-energy rays, energies in one unit, logarithms natural”

For `crossing`, the incoming rays have unit energy. The outgoing rays generally do not.

For example, at incoming cosine \(c=1/2\) and mixing \(p=1/2\), the construction produces outgoing energies

\[
1+\frac{\sqrt3}{2},\qquad 1-\frac{\sqrt3}{2}.
\]

The fixture's `out_out` value of approximately \(5\) is consistent with these unequal energies. Two unit-energy antipodal outgoing rays would instead give \(4\).

The numerical fixture is internally consistent. Its metadata can cause an independent implementation to reconstruct a different problem. Moreover, the `cross` field denotes a signal inner product and can be negative, making the distinction from crossing-table probabilities important.

**Fix.** Specify incoming unit energies, the actual spinors or mixing convention, the resulting outgoing energies, and the definition of `cross`.

### P1 — The physical reversal condition is stronger than spatial coincidence

**Files:** `main.tex`, §7.2. `README.md`, What is assumed.

The README describes the assumed reversal using the phrase:

> “as when it takes place where the change did.”

The calculation actually requires

\[
f_{\rm combined}(u)=f(u)-f(u-s).
\]

A colocated reversal following the original evolution in reverse temporal order can instead produce a reflected profile, such as \(-f(T-u+s)\). For an asymmetric pulse these profiles differ. The separated-pulse energy remains straightforward, but the positive-delay area need not equal \(G\Gamma\).

The manuscript's phrase “repeats its course in time” partly addresses this distinction. Equation (22) itself is unambiguous.

**Fix.** Require identical temporal waveform with reversed sign explicitly in the experimental description. State that identical location alone guarantees neither this waveform nor the area identity.

### P2 — The literal statement about unequal totals is too strong

**File:** `README.md`, Limits of the arithmetic.

The text says:

> “When the totals differ, by rounding or otherwise, the entropy formula and the sky average are different numbers.”

Unequal totals remove the guarantee of equality. Accidental equality remains possible.

For example, let \(A\) consist of two opposite unit-energy rays and let \(B=rA\), scaling their energies. With \(m_A^2=4\), the formal entropy expression evaluated by the code becomes

\[
16r(r-1)\ln r-8(r-1)^2\ln2,
\]

whereas the sky average is \(4(r-1)^2\). Their difference is negative as \(r\downarrow0\) and positive at \(r=1/2\). It therefore vanishes at some unequal-total configuration.

The formal entropy expression in this example has lost its probability interpretation.

**Fix.** Say that the two expressions generally differ and that the entropy theorem requires equal totals.

### P2 — Clarify the meaning of an escape event

**File:** `main.tex`, (R1), Proposition 15.

(R1) describes energy that “leaves \(\mathcal J\) for good at an event \(x_*\).” Proposition 15 assigns escape events to the origin itself. The emitted rays remain geometrically inside the causal diamond for a nonzero interval.

The equations consistently treat \(x_*\) as the event at which energy is assigned to a freely escaping ray and removed from the interior tensor accounting. The geometric wording is ambiguous.

**Fix.** Define \(x_*\) as the release event into the permanently escaping component. Distinguish it from crossing the boundary of the diamond.

### P2 — A few analytical and provenance details merit explicit qualification

**Files:** `main.tex`, §§7.3–8.3. `model/results.py`, `check_paper.py`.

- The strict positivity assertion following (27) requires a nonzero rate in addition to \(C\ge0\). The identically zero rate is the trivial exception.
- The coherent-state interpretation is explicitly conditional, but it lacks the local `[Assumed]` marker promised in §1. The README includes it with the assumptions.
- The \(0^\circ\) infinities in Table 5 are analytical endpoint results. The generator omits that angle from its ordinary cone table, and the checker verifies the printed infinity explicitly. The caption could distinguish these entries from numerical series summation.
- The quantities in (36)–(37) are integrated squared rates. Multiplication by \(G\) converts them to the energy appearing in (32). The stated units are correct, but the repeated use of “price” for both quantities can obscure this distinction.

**Fix.** Add the exceptional case and the missing qualification, and distinguish analytical endpoint entries and normalized costs in the captions.

## 4. What is solid

### 4.1 Independent calculation of the angular kernel and entropy identity

I reworked the main identity from the prescribed response.

Choose the first frame axis along the projection of the first ray. Its response is real and equals \(1+z\). For the second ray write

\[
y=zx+\sqrt{(1-z^2)(1-x^2)}\cos\phi.
\]

Then

\[
\Re\kappa=
\frac{2(x-zy)^2}{(1-z^2)(1-y)}-(1+y).
\]

Expanding \(x-zy=(x-z)+z(1-y)\) and using the elementary angular integral gives

\[
\overline{\Re\kappa}
=\frac{2|x-z|-1-z^2+zx(3-z^2)}{1-z^2}.
\]

At \(x=z\), cancellation must precede integration of the apparently singular term. The manuscript handles this correctly. The assigned response at the isolated coincidence point does not affect the integral.

Writing the absolute value using its positive part gives (8). The normalized sky integral is consequently

\[
\Lambda(x)=
2\int_{-1}^{x}\frac{x-z}{1-z}\,dz
-\frac12\int_{-1}^1(1-z)(1+2x+zx)\,dz.
\]

The two unweighted integrals are

\[
1+x+(1-x)\ln\frac{1-x}{2},
\qquad
2+\frac{10x}{3}.
\]

Combining them gives

\[
\boxed{\Lambda(x)=1+\frac{x}{3}
+2(1-x)\ln\frac{1-x}{2}}.
\]

The endpoint values \(4/3\) and \(2/3\) follow directly.

Now put \(e_i=\varepsilon_i E_i\). Balance eliminates the affine part because

\[
\sum_{ij}e_ie_j\left(1+\frac{x_{ij}}3\right)
=\left(\sum_i e_i\right)^2+
\frac13\left|\sum_i e_i\mathbf a_i\right|^2=0.
\]

For the logarithmic contribution,

\[
\Gamma=2\sum_{ij}\varepsilon_i\varepsilon_j
(k_i\cdot k_j)
\ln\frac{1-x_{ij}}2.
\]

The replacement of the logarithm by \(\ln[(k_i\cdot k_j)/m^2]\) introduces a constant and two single-index terms. Each vanishes since

\[
\sum_j\varepsilon_j k_i\cdot k_j=0.
\]

Zero Lorentz products contribute their continuous \(x\ln x\) limit. The two equal-sign blocks contribute negative entropies. The two opposite-sign blocks contribute two positive copies of the mixed entropy. Thus

\[
\boxed{\Gamma=2m^2[2S(A,B)-S(A,A)-S(B,B)]}.
\]

For two rays the mixed table entries are \(p/2,(1-p)/2,(1-p)/2,p/2\). Its entropy is \(\ln2+h(p)\), giving \(4m^2h(p)\).

**Finding:** Every sign, factor of two, block multiplicity and normalization in this calculation holds. The code's determinant and momentum conventions agree, including the minus sign on the imaginary part in (2).

### 4.2 Tensor powers and uniqueness

The power-series argument is complete. In particular, with \(t=(1+x)/2\),

\[
4(1-t)\ln(1-t)
=-4t+4\sum_{n\ge2}\frac{t^n}{n(n-1)}.
\]

The series is uniformly convergent on the closed interval by the summable coefficient bound. Balance removes the linear term. The tensor identity uses the ordinary Euclidean tensor inner product. Finite-support polynomial interpolation establishes the zero set without any assumption about minimum angular separation.

The tail formula follows by grouping identical directions before separating the diagonal and off-diagonal contributions. Its estimate correctly deteriorates for very close directions.

I also checked the restrictive part of Theorem 8. Polarization is legitimate because the union of two balanced configurations is balanced. After affine subtraction, the two test families imply

\[
H(2x^2-1)=4xH(x),\qquad H(1/2)=0.
\]

A nonzero maximum of \(|H|\) must occur at \(|x_0|\le1/4\). The two arguments generated by pairing \(x_0\) with \(1/2\) both have magnitude greater than \(3/5\). Their absolute values under \(H\) are therefore bounded by \(5\|H\|_\infty/12\). The resulting contradiction is valid.

The final multiplicative functional equation reduces to the continuous additive equation on \([0,\infty)\). Continuity supplies exactly the regularity needed here.

**Finding:** Theorem 8 establishes the claimed classification, with the affine ambiguity and free normalization retained.

### 4.3 Independent calculation of the plateau, spectrum and logarithmic coefficient

For the translated reversal, expansion of the quadratic norm gives

\[
W(s)=2G[C(0)-C(s)].
\]

The autocorrelation is even and supported on \([-T,T]\). Absolute integrability follows from compact support and continuity of \(f\). Hence

\[
\begin{aligned}
\int_0^\infty(W_\infty-W(s))\,ds
&=2G\int_0^\infty C(s)\,ds\\
&=G\int_{\mathbb R}C(s)\,ds\\
&=G\left\|\int_{\mathbb R}f(u)\,du\right\|^2\\
&=G\Gamma.
\end{aligned}
\]

This also confirms that the deficit area is signed.

Using the manuscript's Fourier convention, the real Hilbert-space rate has an even squared spectral norm. Therefore

\[
C(s)=\frac1\pi\int_0^\infty
\|\widehat f(\omega)\|^2\cos(\omega s)\,d\omega .
\]

Combining the energy identity with (24) shows that the cosine transform of

\[
\hbar\omega\,d\nu-
\frac G\pi\|\widehat f\|^2\,d\omega
\]

is constant. Its even extension is a finite signed measure. Fourier uniqueness confines such a measure to zero frequency. The stipulated exclusion of zero frequency removes that possibility.

The count is consequently

\[
N(s)=\frac{2G}{\pi\hbar}
\int_0^\infty(1-\cos\omega s)
\|\widehat f(\omega)\|^2\frac{d\omega}{\omega}.
\]

Differentiation is dominated by the integrable squared spectral norm. Exponential regularization of the sine transform gives, for \(s>T\),

\[
N'(s)=\frac{2G}{\pi\hbar}\int_{-T}^T
\frac{C(v)}{s-v}\,dv.
\]

Evenness replaces the kernel by \(s/(s^2-v^2)\). Subtracting \(1/s\) leaves

\[
\frac{v^2}{s(s^2-v^2)}.
\]

For \(s>2T\), this is bounded in absolute value by \(4v^2/(3s^3)\). The integrated error is at most

\[
\frac{2G}{\pi\hbar}\frac{4c_2}{3}
\int_{s_1}^{s_2}s^{-3}\,ds
\le\frac{4Gc_2}{3\pi\hbar s_1^2}.
\]

This reproduces (26), including its coefficient.

The bound also establishes convergence of \(N(s)-(2G\Gamma/\pi\hbar)\ln s\) to a finite constant. Consequently the coherent-state power-law statement follows with a finite positive multiplicative constant.

**Finding:** The Fourier factors, signs, differentiability argument and error estimate hold. The common-spectrum premise is indispensable.

### 4.4 Independent examination of the atomic escape proof

The proof in Appendix A is the most consequential mathematical argument in the manuscript. I checked its four steps separately.

1. Substituting \(\psi=q(k)g\) into conservation gives the stated flux \(\Phi_q\), including the negative sign on \(q'\). Its time mass is \(q(0)M\). Symmetry of \(\Theta\) yields
   \[
   \int t\,\Phi_q(k)=\int k\,\Phi_q(t).
   \]
   The two causal inequalities and \(2\sqrt{ab}\le a+b\) then give
   \[
   \int r|\Phi_{q\perp}|\le2Tq(0)M.
   \]

2. Differentiation along the meridian gives the positive \(j(k)\xi_1\) term and the negative \(2h(k)\Theta(\xi_1,Z)\) term. The mixed stress terms cancel in the two applications of the slab identity. The first integral in (46) is bounded by \(24M\sqrt{2DT}\), the second by \(8M\sqrt{2DT}\). Division by \(T\) and integration in angle reproduce the factor \(128\) in (47).

3. The normalized cubic smoothing weight integrates to one. Its integrated escape weight is exactly
   \[
   (1-k_{\mathbf n}(x_*)/T)_+^4.
   \]
   The frozen-weight error bound follows from the support restriction and causal geometry. Bounded convergence applies to the finite positive measures, including diffuse parts and countably many atoms. In the future cone, \(k_{\mathbf p}=0\) indeed selects the original null generator.

4. A hypothesized unmatched atomic energy \(\delta>0\) produces a lower bound proportional to \(T\) on a cap of sky fraction \(\eta T/(2D)\). Absolute continuity and Cauchy–Schwarz give the upper bound
   \[
   T\left\langle\int_0^T|\partial_uX|^2\,du\right\rangle=o(T).
   \]
   The last step follows from integrability under (R4), with the strictly positive common retarded-time interval guaranteed by \(D>|\mathbf y|\).

**Finding:** The contradiction is valid. I found no missing angular smoothness assumption on the unsmoothed interior field. The proof obtains the needed angular control through smoothing and conservation. For this theorem the essential contribution of (R4) is finiteness of the squared-rate integral arbitrarily close to launch.

### 4.5 Tension source and complete return

The front contribution to weak conservation has the residual

\[
\frac MD\sum_\sigma\int(Vb_0+\sigma b_p)\psi_\sigma\,dt.
\]

The moving strip supplies its negative. The vanishing front energy at the turnaround removes the possible internal boundary term. The stress sign is correct.

For the single axis, the two active retarded-time intervals have combined length \(D(1-z)\). The squared-rate integral is therefore

\[
\frac{16M^2}{D(1-z)(1+z)^2}.
\]

Its integral over \(0\le z\le1-\epsilon\) gives precisely (40). The logarithmic divergence is genuine.

For the multipole calculation, the factorial normalization and

\[
\int_0^1 P_l'(y)^2\,dy=\frac{l(l+1)}2
\]

reduce the coefficient in (39) to the one in (36). The even-degree restriction follows from axis symmetry. The piecewise solution of the cone differential equation matches in value and derivative at \(c\), and integrating it gives

\[
(1+c)^2\ln\frac{1+c}{1-c}-2c.
\]

At \(c=1/2\) this becomes \(2.25\ln3-1=1.4718776495\ldots\), in agreement with the stored result.

The complete-return proof also holds. Conservation forces the integrated spatial stress tensor to vanish. Zero escape in (R4) then forces the absolutely continuous signal to be constant, and its zero integral makes that constant zero. Twice differentiating (41) distributionally gives projected density \(M/2\) on \((-1,1)\). This already exhausts the mass, excluding endpoint atoms. Equality of every directional polynomial moment determines the uniform measure on the compact sphere.

The uniform tension construction demonstrates existence within the stated stress model. A physical material realizing the idealized tension source remains unspecified.

### 4.6 Numerical consistency, attribution and source hygiene

I compared the printed numerical tables with the supplied JSON outputs and inspected their generation paths.

| Check | Finding |
|---|---|
| Table 1 | All five kernel values and ring estimates agree at printed precision. |
| Table 2 | The three methods agree at printed precision. The three-ray entropy and sky values differ by approximately \(3.03\times10^{-5}\) before rounding, consistent with the displayed precision. |
| Table 3 | Balanced and missing-ray columns match `results.json`. At rest the missing-ray value also follows from \(0.95\Gamma+0.01(4/3)\). |
| Table 4 | All printed entries agree with the stored delay results. The tent normalization gives \(W_\infty=8G\Gamma/(3T)\). |
| Table 5 | The finite-angle entries agree with the supplied closed forms and multipole evaluations. The infinite single-axis result follows analytically. |
| Laboratory bound | The given constants and \(4m^2\ln2\) give about \(3.05666\times10^{-31}\) J. |
| Planck-energy example | The stated \(1.956\times10^9\) J and \(8\ln2/\pi=1.76508\ldots\) agree with the stored values. |
| Checker accounting | Static counting supports 89 table entries, 6 marked sentence numbers, 185 plotted points, 13 formula strings and 29 formula evaluations. |
| Test inventory | The supplied test list contains 66 passing entries, consistent with the test inventory. This is a recorded result. |

The code's unequal-total correction has the correct algebraic signs and factors. The use of exact binary fractions for determinant products addresses genuine cancellation problems. The tests include useful nontrivial cases involving splitting, extreme ratios, damaged totals, observer motion and deliberate manuscript perturbations.

The code and README appropriately distinguish numerical examples from proofs. In particular, `largest_survivor` performs the corollary's subtraction and explicitly disclaims computational verification of the general return theorem.

The source acknowledges the known logarithmic gravitational kernel, the soft-radiation connection, the memory response and the earlier Lorentz-symmetry approach. I found no internally demonstrable appropriation of a standard result. Claims of novelty beyond those acknowledgements require a literature search.

The title and abstract generally respect the mathematical scope. The abstract explicitly says:

> “The last part is conditional on a model of the source.”

It also identifies the exclusion of starting and ending costs. Those qualifications are material and accurate.

The manuscript and supplied package contain the named institutional and motivating-framework terminology, including “Recognition Physics” and “Exchange Physics.” I found no Lean references, proof-assistant residues, AI-generation disclosures masquerading as scientific arguments, or unexplained software-development instructions in the scientific prose. No list of forbidden brand strings was supplied.

The extracted PDF text substantially agrees with the TeX. Some overbars, fractions and superscripts are degraded in extraction. The TeX resolves the corresponding mathematical notation. I found no substantive discrepancy attributable to the manuscript itself.

## 5. Confidence

These probabilities concern the claims in Section 2 with their stated qualifications. For assumptions, I distinguish mathematical compatibility from evidence of physical realization.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Entropy identity and two-ray reduction | 99.9% | Independent derivation reproduces all normalizations and signs. |
| 2. Tensor expansion, zero set and bounds | 99.9% | Uniformly convergent elementary series and finite polynomial interpolation. |
| 3. Invariant-kernel classification | 99.7% | The test families, maximum argument and functional equation close correctly. |
| 4. Physical crossing and gravitational identifications under the specified idealizations | 95% | Internally consistent kinematics and normalization, with external physical formulas unavailable for direct checking. |
| 5. Duration, plateau and signed area laws | 99.99% | Direct Hilbert-space identities under the exact reversal condition. |
| 6. Common spectral premise as a mathematically consistent model | 99.9% | The constructed spectral density realizes the premise. The texts supply no experimental probability for its realization. |
| 7. Spectral uniqueness and logarithmic growth | 99.7% | Independent derivation verifies the transform argument and quantitative error bound. |
| 8. Coherent-record vacuum power law | 99% | Follows from the stipulated coherent-state formula and a convergent asymptotic remainder. |
| 9. Atomic matching and survivor bound | 98% | The four-step measure argument survives detailed checking, including the cap scaling and endpoint limits. |
| 10. Tension-source and multipole results | 98% | Source conservation, kernel normalization and cone calculation check out, with a standard harmonic identity taken as supplied. |
| 11. Complete-return rigidity | 99.7% | Conservation, zero derivative and the distributional ring inversion are sufficient. |
| 12. Reported numerical reproduction on the specified examples | 96% | Static consistency is strong. Full execution and independent high-precision verification were unavailable. |

**Overall confidence: 94%.**

This is my probability that the principal conditional mathematical results and the numerical values printed in the manuscript are jointly correct. It excludes unrestricted numerical reliability of the companion functions, historical priority, and physical applicability of the point-launch assumptions.

## 6. What would change my mind

### Toward a stronger verdict

- A derivation connecting an explicitly specified, conserved physical source model to (R3) and (R4), identifying the range of frequencies, distances and source strengths over which the connection is valid.
- A controlled finite-duration and finite-size replacement for the launch idealization, with quantitative bounds approaching the atomic matching theorem in a justified limit.
- An experimental or independently derived justification of the exact reversal waveform and common-spectrum condition.
- A corrected small-delay implementation, independent execution of the full reproduction procedure, additional precision-sensitive mutations and independent high-precision numerical comparisons.
- Verification of the cited equations and a literature comparison establishing the scope of the claimed mathematical novelty.

### Toward rejection

- A concrete balanced configuration violating the entropy identity or an admissible continuous kernel outside the classified family.
- A counterexample satisfying the full measure-theoretic return hypotheses, including the finite all-scale cost, with unmatched atomic energy or a nonuniform complete return.
- A demonstrated failure in the slab argument's use of symmetry, causal flux or the joint limiting procedure.
- Independent evidence that the stated gravitational normalization or spin-harmonic normalization differs by a material factor.
- A reproducible discrepancy between generated and printed results at the displayed precision.

Failure of a physical source to satisfy (R4) would weaken the physical application. It would leave the conditional mathematical theorem intact.

## 7. Not checked

- I did not execute `reproduce.py`, `check_paper.py` or either test suite. Verification would require an execution environment containing the supplied files and a compatible Python interpreter.
- I did not recompute the cryptographic file digests. The digest strings shared by `MANIFEST.txt` and `SHA256SUMS` appear consistent on inspection.
- I did not independently evaluate all 185 plotted points, repeat the 400 randomized comparisons or reproduce the asserted \(10^{-13}\) agreement at every designated delay.
- I could not inspect the rendered PDF or compile the TeX. The supplied text extraction is insufficient to establish the appearance of every mathematical accent, figure and reference.
- I could not verify the external bibliography, DOI resolution, cited equation numbers, exact historical normalization conventions or priority claims. The cited works themselves would be needed.
- I could not inspect the external website, interactive page, film, linked repository or `referee/` directory. None was supplied as source material for this review.
- I could not establish experimentally that the assumed crossing detector, exact reversal, coherent record, tension source or arbitrarily short-scale energy law exists in nature. That requires physical evidence or an independently validated source theory.
