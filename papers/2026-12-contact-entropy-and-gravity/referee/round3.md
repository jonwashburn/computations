<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:59:31.054570+00:00, input_sha256=65d1e038e4eced577c387e0613539d6807ae2e014a73e3ce9cf68f1bb836e145 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The entropy identity, positive tensor expansion, Lorentz-invariance classification, delay theorems and conditional return theorems withstand mathematical examination. The return argument in Appendix A is particularly substantial, and I find no invalid step in it. The manuscript establishes conditional results about a specified response and energy law, without establishing those laws from microscopic physics or establishing their applicability at arbitrarily short times. The most important problem is that the source model charges for changes **after** the initial signal has been established, while some of the surrounding prose suggests a finite-energy law covering the entire launch. The numerical companion reproduces the published examples to the precision I could check, but admits a concrete failure on exactly balanced inputs.

## 2. Claims

I inspected the manuscript, extracted PDF text, README, both reproduction and checking scripts, the model and results generators, both JSON files, the recorded test results, both test suites, the style file, requirements, licence and supplied manifests. This was a static examination with independent mathematical calculations. I did not execute the programs.

The following table gives the twelve central claims.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | The normalized squared sky response equals a difference of three Shannon entropies. Two-ray unitary mixing gives \(4m^2h(p)\). | PROVED | §§2–4, Lemmas 1–2, Proposition 3, Theorem 4, Corollary 5 | Correct for finite packets of positive-energy null momenta with identical total four-momentum \(P\), \(P^2=m^2>0\), the specified response (5), uniform sky measure and natural logarithms. The corollary additionally requires the displayed unitary mixing with \(p=|\beta|^2\). The physical response is an input. |
| 2 | The crossing probabilities describe energy-weighted encounters, and the response describes gravitational memory with the stated normalization. | IDENTIFIED | §§1–3, §7.1 | The encounter interpretation assumes equal number densities, cross sections and overlap regions, followed by energy weighting. The gravitational interpretation invokes cited linear-gravity formulas. The internal normalization is consistent. Neither physical identification is independently established by these sources. |
| 3 | The response has a positive tensor-power expansion, vanishes precisely for identical directional energy distributions and obeys the isolated-direction lower bound. | PROVED | §5, Theorem 6, Proposition 7, equations (13)–(15) | Correct for finite balanced changes. The bound additionally requires net energy \(\delta\) at \(\mathbf p\), with every other participating direction satisfying \(\mathbf p\cdot\mathbf q\le1-g\), \(0<g\le1\). The positivity and equality characterization follow without a further physical assumption. |
| 4 | Observer independence uniquely selects the logarithmic comparison within the specified class. | PROVED | §6, Theorem 8 | Correct for a single continuous real function \(F\) on \([0,1]\), ordered energy-weighted signed pairs including diagonals, all balanced great-circle configurations, and all perpendicular boosts of speed below light. The remaining freedom is an affine function and scale. This is a restricted classification of quadratic comparisons. |
| 5 | Exported energy is quadratic in the total signal rate, and every reversal is described by a translated negative copy of one profile. A common positive-frequency spectrum describes every delay. | ASSUMED | §§7.1–7.3, equations (21), (22), (24) | Explicit energy and spectral assumptions, with the translated-profile hypothesis stated in prose. The latter two impose substantial coherence and repeatability. They are stronger than conservation of energy. |
| 6 | Rapid changes require energy, separated reversals have constant exported energy, and the signed area below the plateau measures \(G\Gamma\). | PROVED | §7.1, Proposition 9, §7.2, Theorem 10, §9 | Correct for \(G>0\), an absolutely continuous Hilbert-space signal with square-integrable rate supported in an interval of positive length \(T\). Theorem 10 assumes continuous compactly supported \(f\) in the real sky Hilbert space and combined rate \(f(u)-f(u-s)\). Inferring \(G\) from the light alone requires \(\Gamma>0\) and zero residual apparatus signal. |
| 7 | The common number spectrum is unique, and the reversal count grows logarithmically exactly when the integrated change is nonzero. | PROVED | §7.3, Theorem 11, Proposition 12 | Correct under Theorem 10's hypotheses, \(\hbar>0\), positive-frequency measures, energy equality at every delay and one common \(\nu\) with finite first moment. The error estimate requires \(s_2>s_1>2T\). Proposition 12 separately requires positive \(\sigma\)-finite measures satisfying its cross relation for every pair of delays, with a uniform first-moment bound for its final inequality. |
| 8 | The mean number quantifies distinguishability from the absence of a trial. | IDENTIFIED | §7.3 | Valid for the stipulated ideal coherent state compared with vacuum, through the cited vacuum-overlap formula. A mean number alone is insufficient for arbitrary quantum states. The prose claim about the frequency scale supplying the increment is ARGUED and needs an asymptotic qualification. |
| 9 | An isolated point launch and return can be represented by the five source premises. | ASSUMED | §8.1, (R1)–(R5) | Explicitly admitted. These premises prescribe conservation, causal flux, a linear retarded signal, a finite energy budget and a particular initial signal trace. Their physical applicability is open. They do not define the launch through a limiting interior energy distribution. |
| 10 | Every atomic component of the initial angular energy measure must escape on its original null generator. The surviving energy is at most the initial non-atomic energy. | PROVED | Theorem 13, Appendix A, Corollary 14, Proposition 15 | Correct under the complete source hypotheses detailed below. The cap estimate and the finite local rate integral establish the matching of energies. The sharpness example satisfies the stated mathematical hypotheses. The result does not establish individual particle trajectories. |
| 11 | The tension source has the claimed signal, multipole energy functional and cone formula. Atomic axes give divergent cost, while a uniform distribution can return completely. | PROVED | §8.3, Proposition 16, equations (35)–(40) | Correct for the displayed source with \(M,D>0\), no escaping energy, final event \((D,0)\), and a probability measure over axes. The cone calculation uses uniform solid-angle measure and \(0<\alpha\le90^\circ\), with the zero-angle case understood by divergence. The nonuniform returning examples fail (R4), as the manuscript acknowledges. |
| 12 | Complete return forces a uniform launch and a vanishing signal. | PROVED | §8.4, Theorem 17 | Correct under (R1)–(R5) and \(\ell=0\). The zero energy budget forces a constant signal. Conservation forces its integral to vanish. The ring transform and the prescribed zeroth and first moments then determine the measure. |

### Exact scope of the source hypotheses

Claims 9–10 and 12 use the following common setting.

- The initial momentum is \(P=(M,0)\), the final event is \(x_{\mathrm f}=(D,\mathbf y)\), and \(|\mathbf y|<D\).
- The source is a finite symmetric tensor-valued measure on the causal diamond. Escapes form a finite positive measure on events and unit directions. The final momentum is future causal or zero. Conservation (30) holds for every constant covector and every \(C^1\) test function.
- For each unit viewing direction, contraction with \(\mathrm dt-\mathbf n\cdot\mathrm d\mathbf x\) gives a future causal vector measure.
- For almost every direction, the retarded-time pushforward of the contracted transverse stress has a density without point masses. The summed signal (31) has an absolutely continuous representative on the specified closed interval, jointly measurable with its derivative.
- The squared time derivative integrated over that interval and averaged over the sky, multiplied by \(G>0\), is bounded by the total escaping energy \(\ell<\infty\).
- The initial right-hand trace is given by (33) for a finite positive angular energy measure of mass \(M\) and zero first moment.

These are strong hypotheses. They do not contain the atomic matching conclusion. The zero-escape specialization of (R4) does carry much of the complete-return conclusion, although conservation and injectivity are still needed to obtain uniformity.

### Physical tests of the identifications

The encounter interpretation could be tested by measuring pair frequencies with controlled stream densities, interaction cross sections and overlap geometry. The memory identification could be tested by measuring the angular polarization pattern and its normalization against independently reconstructed incoming and outgoing energy distributions, including the apparatus. The spectral identification could be tested by measuring the frequency-resolved reversal record across delays, its energy-weighted integral and its vacuum overlap under controlled coherent preparation.

None of those observations is supplied.

## 3. Problems

### P0 — The numerical implementation can return exactly zero for a strictly positive, exactly balanced change

**Files:** `model/engine.py`, `gamma_from_pairs`, `gamma_entropy`, `shannon`; `README.md`, “Limits of the arithmetic”; `tests/test_model.py`.

The determinant calculation protects individual Lorentz products against catastrophic subtraction. The final subtraction of entropies remains vulnerable.

Consider the exactly representable binary inputs

\[
u=2^{20},\qquad v=2^{-20},
\]

\[
A=((u,v),(-v,u)),\qquad
B=((u,-v),(v,u)).
\]

Both packets have precisely the same total momentum, with

\[
m^2=(u^2+v^2)^2,\qquad
p=\frac{4u^2v^2}{(u^2+v^2)^2}=\frac4{m^2}.
\]

Corollary 5 therefore gives

\[
\Gamma=4m^2h(4/m^2)
\simeq16(1+78\ln2)
\simeq881.048.
\]

The two within-packet entropies are \(\ln2\). The mixed entropy exceeds them by approximately \(1.8\times10^{-22}\).

In `gamma_from_pairs`, the large squared determinants round to the same binary64 values. The mixed table's two large entries round to \(1/2\), while each small entry is approximately \(2^{-79}\). Their entropy contribution is far below the spacing of floating-point numbers around \(\ln2\). Even correctly rounded summation consequently returns the same entropy for all three tables. The implemented expression returns zero.

The inputs pass both balance checks. Each packet contains opposing rays, so the documented warning about packets concentrated near one direction does not cover this example.

This is a numerical failure of the general-purpose evaluator. It does not contradict the mathematical identity or demonstrate a mismatch in any published table.

**Fix:** Retain sufficient precision through normalization, logarithms and the final signed entropy combination. Alternatively, detect ill-conditioned results and return an explicit precision warning or failure. Add the example above and a family of rescaled small turns as regression tests.

### P1 — The all-scale energy language omits an initial-boundary qualification

**Files:** `main.tex`, abstract, §§8.1–8.2 and §9; corresponding `pdf_text`; `README.md`, “What is assumed”.

The abstract describes

> “finite outgoing energy under the same laws at every time scale.”

Section 8 introduces its argument with

> “We now show what this implies if (21) is taken at every time scale.”

The operative premise (32) is

\[
G\left\langle\int_0^{k_{\mathbf n}(x_{\mathrm f})}
|\partial_uX|^2\,\mathrm du\right\rangle\le\ell.
\]

Absolute continuity is required on this same interval. The initial value is prescribed as a right-hand limit.

Consequently, the model leaves the cost of establishing a nonzero initial trace outside the integral. Proposition 15 illustrates this directly. Its signal is constant and generally nonzero on the interval, and its price is zero.

If the source signal is extended by zero before launch, that example has a jump at launch. It has no globally absolutely continuous representative with square-integrable derivative. A continuous transition of duration \(\epsilon\) from zero to the prescribed trace would cost at least

\[
\frac{G}{\epsilon}\left\|X(0,\cdot)\right\|^2.
\]

This distinction matters for the interpretation of sharp launches and for the physical meaning of the sharpness example. Theorem 13 itself remains valid under the written one-sided assumptions.

**Fix:** State explicitly that (R4) prices the post-launch evolution from prescribed initial data. Specify the prehistory or a boundary contribution before claiming finite energy for the complete launch process. Explain how the physical absence of incoming radiation relates to that prehistory.

### P1 — The delayed-reversal protocol imposes a stronger geometric condition than the introductory description suggests

**Files:** `main.tex`, §§7.2–7.3, abstract; `README.md`.

Section 7 begins with

> “Suppose the light is turned, travels for a while, and is then turned back.”

The mathematical model subsequently specifies

> “The combined rate is \(f(u)-f(u-s)\).”

A reversal at a spatially displaced event generally has a viewing-direction-dependent retarded-time displacement. In the manuscript's conventions an event displacement \((s,\Delta\mathbf x)\) changes retarded time by

\[
s-\mathbf n\cdot\Delta\mathbf x.
\]

For multiple travelling rays, the displacements may differ even within one reversal. Apparatus stresses may also produce a different profile.

The exact plateau, area and logarithmic coefficient are proved for the common translated-profile protocol. An ordinary physical excursion does not automatically implement it.

**Fix:** Mark the identical translated total waveform as a separate physical assumption. Restrict the experimental interpretation to protocols satisfying that condition, or derive the angularly displaced version.

### P1 — The abstract's distinguishability wording exceeds the spectral theorem

**Files:** `main.tex`, abstract and §7.3; `pdf_text`.

The abstract says

> “the mean number of quanta that distinguishes the trial from no trial grows without bound.”

The relevant qualification in the body is

> “If the record is an ideal coherent state of the field with mean number \(N(s)\), then \(\mathrm e^{-N(s)}\) is the probability of finding it in the vacuum.”

Theorem 11 determines a mean number measure. It does not determine a quantum state. A state can have a very large mean occupation while remaining close to vacuum in operational distinguishability. For example, a mixture with vacuum probability \(1-1/n\) and \(n^2\) quanta with probability \(1/n\) has mean number \(n\), while its probability of being outside vacuum tends to zero.

The body recognizes the coherent-state qualification. The abstract should retain it.

**Fix:** State the unconditional result as logarithmic growth of the mean number under the common-spectrum assumptions. Introduce coherent-state distinguishability separately.

### P1 — Numerical accuracy near the spline-to-expansion transition needs independent coverage

**Files:** `model/engine.py`, `log_potential`, `distance`; `model/fixtures.json`, delay 19; `README.md`; `tests/test_model.py`.

The README states

> “The number of quanta is evaluated from an exact spline up to twenty pulse lengths and from an expansion beyond, with an error below \(10^{-12}\).”

The finite-difference formula for the spline is exact in real arithmetic. It subtracts large fourth-power logarithmic terms near the upper end of its evaluation range.

An independent expansion at \(s/T=19\), using the spline moments, gives approximately

\[
N(19)=3.053615363349
\]

in the listed normalized units. The fixture contains

\[
3.0536153634198056.
\]

The discrepancy is approximately \(7.1\times10^{-11}\). The omitted terms in the independent expansion are below \(3.1\times10^{-14}\) in these units.

This is consistent with cancellation in the finite-difference evaluation. It does not contradict the stated mathematical accuracy of the expansion **beyond** twenty pulse lengths, or affect the printed four-decimal table.

The frequency-integral tests stop at delay 10. The stored comparison tolerance also permits this discrepancy.

**Fix:** Switch to the asymptotic expansion earlier, increase its order as necessary, and compare against an independent high-precision reference across the transition. Distinguish truncation error from total floating-point error in the README.

### P1 — The manuscript checker provides narrower assurance than its summary suggests

**Files:** `check_paper.py`, `reproduce.py`, `README.md`, `tests/test_mutations.py`.

The README accurately acknowledges that most prose and equations are outside the checker. Within the checked material, further limitations matter.

- The formula checks search for literal TeX strings and evaluate separately handwritten Python transcriptions. They cannot establish mathematical equivalence between arbitrary TeX and Python.
- Several comparisons share substantial computational machinery. The cone-price formula check compares equivalent analytic logarithm expressions. Its genuinely independent multipole and quadrature checks occur elsewhere in the tests.
- The checker counts formula evaluations as part of its reported total of “printed values”.
- Some mutation tests demonstrate a numerical discrepancy directly without exercising manuscript rejection.
- `model/TESTS.txt` records a successful run. It is not independent evidence of the mathematical proofs.

The independent sky integrals, time integrals, source reconstruction and multipole comparisons remain valuable.

**Fix:** Report numerical cells, curve points, literal formula matches and independently evaluated identities separately. Add tests of near-zero entropy differences, the large-delay transition and non-unit scalings. Retain the explicit restriction on what the checker validates.

### P2 — The statement about necessary truncation degree is too strong

**Files:** `main.tex`, §5 following (14); `README.md`, arithmetic limits.

The manuscript says the first tail term is a good estimate

> “only once \(N\) is large compared with \(1/(1-t)\) for the closest pair of directions.”

Equation (14) supplies a sufficient suppression criterion. It does not establish necessity for each configuration.

For example, add an arbitrarily small balanced rotated copy of a well-separated configuration. The nearest separation can be made arbitrarily small while the extra off-diagonal tail contribution remains negligible because of its energy weights.

**Fix:** Describe the closest-pair scale as a conservative resolution criterion when the relevant energy products are appreciable. Use the actual weighted error bound for individual packets.

### P2 — Some mathematical transitions deserve explicit justification

**Files:** `main.tex`, Theorem 8, §7.4, Proposition 16, Theorem 17.

I found no fatal regularity gap in these passages. The following additions would remove avoidable ambiguity.

- In Theorem 8, the second family degenerates at \(x=\pm1\). Establish the identity for interior points and extend it by continuity.
- In §7.4, derive the logarithmic-potential representation for \(N(s)\), including treatment of the integrable logarithmic singularities.
- In Proposition 16, justify differentiation of the axis-averaged signal for arbitrary probability measures, including configurations whose squared rate integral diverges. The uniform bound
  \[
  \int_0^D|\partial_uX_{\mathbf p}|\,\mathrm du
  =\frac{4M}{1+|\mathbf n\cdot\mathbf p|}\le4M
  \]
  supplies the needed \(L^1\) control away from the exceptional aligned directions.
- In Theorem 17, specify distributional differentiation of (41). The resulting interior density accounts for the full mass \(M\), excluding endpoint atoms.

### P2 — The tensor-to-polarization normalization should be displayed explicitly

**Files:** `main.tex`, §§3 and 7.1.

The manuscript calls the components of \(X\) the two polarizations and writes the metric change as \((4G_{\mathrm N}/Rc^4)X\) “in the sense of” the cited formula.

In the transverse basis the actual tensor representation is

\[
\Delta h^{\mathrm{TT}}
=\frac{2G_{\mathrm N}}{Rc^4}
\begin{pmatrix}
\Re X&\Im X\\
\Im X&-\Re X
\end{pmatrix}.
\]

The manuscript's squared tensor norm and energy-flux factor agree with this expression. The shorthand can nevertheless invite a factor-of-two error when interpreted as conventional plus and cross amplitudes.

**Fix:** Include the matrix or the equivalent explicit polarization convention.

### P2 — Minor scope, provenance and citation issues

**Files:** `main.tex`, `README.md`, `model/results.py`, `model/results.json`, `recognitionphysics-paper.sty`.

- The README's general entropy statement omits \(m^2>0\). Parallel packets have a zero normalization denominator.
- “Only an even launch returns in full” is ambiguous because an antipodally even measure can be highly nonuniform. The theorem correctly requires uniformity.
- The claim that the net count increment comes from frequencies of order \(1/s\) is a reasonable asymptotic reading. The manuscript supplies no localization estimate. The signed difference of spectra has contributions at other frequencies.
- The introductory promise to mark each physical premise `[Assumed]` is followed imperfectly for the reversal geometry. The main energy and spectral assumptions and the laboratory and Planck-scale numbers otherwise have appropriate provenance tags.
- The cited Isaacson reference has a high-frequency scope in its supplied title. The manuscript should explain the justification for the integrated radiative flux convention used in the zero-frequency comparison, or supply an appropriate additional reference.
- The supplied texts contain “Exchange Physics”, “Recognition Physics”, the institute's package and command names, and “undressed linear-memory response”. The first two are explicit provenance or affiliation references. The last is unnecessary specialist wording in the calculation output. I found no Lean references, AI-generation commentary or unexplained proof-assistant artefacts. No forbidden-string list was supplied.
- The README references a `referee/` directory absent from the supplied manifest. Its availability in the external repository cannot be established here.

## 4. What is solid

### 4.1 Independent reconstruction of the angular kernel and entropy identity

I recalculated the central identity from equations (2), (5) and (6).

**Step 1. Null-vector normalization.**

Writing \(z=a\bar b\),

\[
|E\mathbf a|^2
=|a|^2|b|^2+\frac14(|a|^2-|b|^2)^2
=\frac14(|a|^2+|b|^2)^2=E^2.
\]

Expansion of the two-ray determinant gives

\[
|ab'-ba'|^2
=2EE'-2(E\mathbf a)\cdot(E'\mathbf a')
=2k\cdot k'.
\]

The minus sign in the imaginary component of (2) is consistent with this identity and with `momentum()`.

For packets with common \(P\),

\[
\sum_{ij}\pi_{ij}^{XY}
=\frac{P\cdot P}{m^2}=1,
\qquad
\sum_j\pi_{ij}^{XY}
=\frac{k_i\cdot P}{m^2}
=\frac{E_i^\circ}{m}.
\]

All factors agree.

**Step 2. Ring average.**

Set \(x=\mathbf p\cdot\mathbf a\), \(z=\mathbf p\cdot\mathbf n\), \(y=\mathbf n\cdot\mathbf a\). In the specified projected frame,

\[
\Re\kappa=
\frac{2(x-zy)^2}{(1-z^2)(1-y)}-(1+y).
\]

Using \(x-zy=(x-z)+z(1-y)\), averaging gives

\[
\mathcal R(z,x)=
\frac{2|x-z|+4z(x-z)+2z^2(1-zx)}
{1-z^2}-(1+zx).
\]

The apparent inverse-denominator singularity at \(x=z\) disappears before averaging because its coefficient vanishes. Substitution of

\[
|x-z|=2(x-z)_+-(x-z)
\]

gives precisely (8).

**Step 3. Sky normalization.**

Taking \(\mathbf p\) along the first ray, its response is real and equals \(1+z\) almost everywhere. Thus

\[
\Lambda(x)
=2\int_{-1}^x\frac{x-z}{1-z}\,\mathrm dz
-\frac12\int_{-1}^1(1-z)(1+2x+zx)\,\mathrm dz.
\]

The first unweighted integral evaluates to

\[
1+x+(1-x)\ln\frac{1-x}{2}.
\]

The second unweighted integral evaluates to \(2+10x/3\). Consequently,

\[
\Lambda(x)=
1+\frac{x}{3}+2(1-x)\ln\frac{1-x}{2}.
\]

The endpoint values are \(4/3\) and \(2/3\). At a right angle the value is \(1-2\ln2=-0.386294\ldots\), agreeing with Table 1 and the stored results.

**Step 4. Signed sum.**

The constant and linear parts cancel because

\[
\sum_{ij}e_ie_j=0,\qquad
\sum_{ij}e_ie_j\,\mathbf a_i\cdot\mathbf a_j=0.
\]

Writing \(e_i=\varepsilon_iE_i\) leaves

\[
\Gamma=2\sum_{ij}
\varepsilon_i\varepsilon_j(k_i\cdot k_j)
\ln\frac{1-x_{ij}}2.
\]

Replacing the logarithm by

\[
\ln\frac{k_i\cdot k_j}{m^2}
-\ln\frac{E_i}{m}
-\ln\frac{E_j}{m}-\ln2
\]

introduces only terms that cancel by signed four-momentum balance. Zero Lorentz products contribute zero by continuity.

Therefore,

\[
\Gamma=2m^2\sum_{ij}
\varepsilon_i\varepsilon_j\pi_{ij}\ln\pi_{ij}.
\]

The two diagonal blocks give negative entropies. Each mixed block gives a positive entropy, and they have identical values. Hence

\[
\boxed{\Gamma=2m^2[2S(A,B)-S(A,A)-S(B,B)]}.
\]

**Step 5. Two rays.**

The mixed probabilities are \(p/2,(1-p)/2,(1-p)/2,p/2\). The mixed entropy is \(\ln2+h(p)\), while both within-packet entropies equal \(\ln2\). It follows that

\[
\Gamma=4m^2h(p).
\]

For two unit-energy opposed pulses, \(m=2\) and a right-angle turn gives \(16\ln2=11.0903549\ldots\).

**Finding:** All signs, factors, block multiplicities and normalizations hold.

### 4.2 Positive expansion and uniqueness

The series identity

\[
(1-t)\ln(1-t)
=-t+\sum_{n=2}^\infty\frac{t^n}{n(n-1)}
\]

converges uniformly on \([0,1]\) by its summable coefficient bound. With \(t=(1+x)/2\), the affine pieces cancel, and the remaining pair sum is exactly the squared Euclidean tensor norm. Finite directional support makes the polynomial separation argument sufficient.

The tail estimate follows by separating identical directions and bounding \(t^n\le t^{N+1}\) for the remaining pairs. The isolated-direction bound gives

\[
8\delta^2\left(\frac1{2-g}-\frac12\right)
=\frac{4\delta^2g}{2-g}.
\]

I also checked the less conventional maximum argument in Theorem 8.

After affine subtraction, the function \(H\) obeys

\[
H(2x^2-1)=4xH(x).
\]

Oddness implies \(H(1/2)=0\). A point maximizing \(|H|\) must have \(|x_0|\le1/4\). Pairing it with \(1/2\) gives two arguments with absolute values at least

\[
\frac{\sqrt{45}-1}{8}>\frac35.
\]

The diagonal relation bounds each corresponding value by \(5\|H\|_\infty/12\). Their sum would have to attain \(\|H\|_\infty\), contradicting the bound \(5\|H\|_\infty/6\).

The resulting functional equation

\[
f(rt)=rf(t)+tf(r)
\]

reduces to a continuous additive function after dividing by \(rt\) and taking logarithmic coordinates. This establishes the stated family \(a+bt+Ct\ln t\). The conversion to \(Q_F=C\Gamma/4\) is correct.

**Finding:** The classification proof is sound within its stated restricted class. It establishes no uniqueness of a microscopic dynamics or of the coupling strength.

### 4.3 Independent reconstruction of the delay and logarithmic-growth results

Let \(f\) satisfy the compact-support assumptions of §7.2.

**Step 1. Energy and area.**

Bilinearity and translation invariance of the time integral give

\[
W(s)=2G[C(0)-C(s)].
\]

The supports do not overlap in positive measure when \(s\ge T\). Accordingly \(W_\infty=2GC(0)\).

Because \(C\) is even and absolutely integrable,

\[
\begin{aligned}
\int_0^\infty(W_\infty-W(s))\,\mathrm ds
&=2G\int_0^\infty C(s)\,\mathrm ds\\
&=G\int_{\mathbb R}C(s)\,\mathrm ds\\
&=G\left\|\int_{\mathbb R}f(u)\,\mathrm du\right\|^2\\
&=G\Gamma.
\end{aligned}
\]

Compact support and continuity justify Fubini. The area is signed, as stated.

**Step 2. Common spectrum.**

The positive-frequency Fourier convention implies

\[
C(s)=\frac1\pi\int_0^\infty
\|\hat f(\omega)\|^2\cos(\omega s)\,\mathrm d\omega.
\]

Define the finite signed measure

\[
\mathrm d\sigma=
\hbar\omega\,\mathrm d\nu-
\frac G\pi\|\hat f(\omega)\|^2\,\mathrm d\omega.
\]

The energy identity gives

\[
\int(1-\cos\omega s)\,\mathrm d\sigma=0
\]

for every delay. Its cosine transform is constant. Even extension and Fourier uniqueness imply that it could only be concentrated at zero. The positive-frequency domain excludes such an atom. Hence \(\sigma=0\) and equation (25) follows.

The exclusion of zero frequency and the finite first moment are genuinely used.

**Step 3. Growth.**

The resulting count is

\[
N(s)=\frac{2G}{\pi\hbar}
\int_0^\infty(1-\cos\omega s)
\frac{\|\hat f(\omega)\|^2}{\omega}\,\mathrm d\omega.
\]

It is finite at every finite delay. Near zero the integrand is \(O(\omega)\), since the transform is bounded. At high frequency Plancherel supplies integrability.

Differentiating is justified by the integrable majorant \(\|\hat f\|^2\). With an Abel regulator, the sine-cosine integral becomes

\[
\frac12\left[
\frac{s+v}{(s+v)^2+\epsilon^2}
+\frac{s-v}{(s-v)^2+\epsilon^2}
\right].
\]

For \(s>T\), the denominators stay separated from zero on the support of \(C\). Removing the regulator and using evenness gives

\[
N'(s)=\frac{2G}{\pi\hbar}
\int\frac{C(v)}{s-v}\,\mathrm dv.
\]

Symmetrizing the integrand gives

\[
\frac{s}{s^2-v^2}
=\frac1s+\frac{v^2}{s(s^2-v^2)}.
\]

For \(s>2T\), the remainder in the bracket is bounded by \(4c_2/(3s^3)\). Integrating between \(s_1\) and \(s_2\) gives the stronger bound

\[
\frac{4Gc_2}{3\pi\hbar}
\left(\frac1{s_1^2}-\frac1{s_2^2}\right),
\]

which implies (26).

**Finding:** All Fourier factors, differentiation steps, signs and numerical constants hold. The logarithmic coefficient is exactly \(2G\Gamma/(\pi\hbar)\) under the specified spectral premise.

The counterexample placing all energy at a fixed positive frequency correctly demonstrates that the energy law alone does not establish this conclusion.

### 4.4 Independent examination of the beam-return proof

The strongest mathematical result is Theorem 13. I checked all four steps of Appendix A.

**Conservation and transverse moment.** Applying (30) to \(q(k)g\) with \(g(0)=0\) produces exactly

\[
\int q(k)\Theta(\mathrm dg,b)=\int g\,\Phi_q(b).
\]

The sign of \(-q'\Theta(k,\cdot)\) is correct. Applying conservation to \(q(k)\) gives total flux \(q(0)P\). Symmetry yields

\[
\int t\,\Phi_q(k)=\int k\,\Phi_q(t).
\]

The geometric and causal bounds give

\[
r|\Phi_{q\perp}|
\le2\sqrt{t\Phi_q(k)}\sqrt{k\Phi_q(t)}.
\]

The arithmetic-geometric mean inequality and the moment identity give precisely \(2Tq(0)M\).

**Angular derivative.** The signs \(\partial_\theta k=-\xi_1\), \(j=-h'\) and \(\partial_\theta\xi_1=-Z\) produce (46). The mixed stress terms cancel by symmetry. The two contributions are bounded respectively by

\[
24M\sqrt{2DT},\qquad 8M\sqrt{2DT}.
\]

After division by \(T\), meridian integration and averaging over bearings, the stated constant \(128\) in (47) follows.

**Escape contribution.** The smoothed step function has weight

\[
\frac1T\int_{k_{\mathbf n}(x_*)}^T
4(1-u/T)^3\,\mathrm du
=(1-k_{\mathbf n}(x_*)/T)_+^4.
\]

The replacement of the moving weight by its value at the cap centre has the claimed error. Bounded convergence applies because the ring response is bounded by two and both measures are finite.

In the future cone the condition \(k_{\mathbf p}(x_*)=0\) forces \(\mathbf x_*=t\mathbf p\). Thus the limiting expression selects the original null generator and the correct outgoing direction.

**Contradiction.** A nonzero discrepancy \(\delta\) gives a cap of normalized area \(\eta T/(2D)\), with mean real-part discrepancy at least \(\delta\) in modulus. Jensen's inequality gives the lower bound proportional to \(T\).

Absolute continuity gives

\[
\left\langle|X(0)-X_T|^2\right\rangle
\le T\left\langle\int_0^T|\partial_uX|^2\,\mathrm du\right\rangle.
\]

The finite integral in (R4) implies that the bracket tends to zero. The resulting \(o(T)\) upper bound contradicts the lower bound.

**Finding:** I find no hidden continuity assumption in the cap argument, no unjustified differentiation of a singular angular measure and no missing factor in the contradiction. The proof needs only local finiteness of the averaged squared rate near launch for this particular conclusion. The stronger global budget has additional consequences elsewhere.

### 4.5 Tension source and complete return

The two front contributions to conservation produce the extra boundary terms proportional to \(Vb_0+\sigma b_p\). The strip has negative longitudinal pressure and produces their exact negatives. The vanishing front energy at the turning point eliminates a potential additional boundary impulse.

For one axis, the squared derivative integrated over time is

\[
\frac{16M^2}{D(1-z)(1+z)^2}.
\]

Its sky integral up to \(z=1-\epsilon\) gives

\[
\frac{4M^2}{D}\left[
\ln\frac{2-\epsilon}{\epsilon}
+\frac{2(1-\epsilon)}{2-\epsilon}
\right],
\]

agreeing with (40).

For the multipole calculation, the supplied spin-two orthogonality normalization and coefficient \(c_l(y)\) give the factor

\[
\frac{16M^2}{D}(2l+1)
\frac{(l-2)!}{(l+2)!}
\int_0^1P_l'(y)^2\,\mathrm dy
=
\frac{8M^2}{D}
\frac{2l+1}{(l-1)(l+2)}.
\]

The restriction to even degrees is correct. The limiting value of \(R_l\) along even degrees includes both coincident and antipodal atoms, which is precisely the squared-mass sum over unoriented axes.

I checked the cone solution's matching relation

\[
cQ'(c)-Q(c)=\frac1{1-c^2}.
\]

Substitution and integration yield

\[
\frac{M^2}{D}
\left[(1+c)^2\ln\frac{1+c}{1-c}-2c\right].
\]

At \(60^\circ\) this is \(2.25\ln3-1=1.47187765\ldots\), agreeing with Table 5.

The complete-return proof also works independently of the tension construction. Zero escape forces zero rate. Conservation against spatial linear test functions forces zero integrated transverse stress. The signal is consequently identically zero on almost every positive-length retarded-time interval.

For each fixed \(\mathbf p\), the second distributional derivative of

\[
\int(\mathbf p\cdot\mathbf v-z)_+\,\mathrm d\mu(\mathbf v)
=\frac M4(1-z)^2
\]

gives the projected measure \(M\,\mathrm dz/2\) on the open interval. Its total mass is already \(M\). Polynomial separation then determines the uniform spherical measure.

**Finding:** The tension calculation and complete-return theorem are sound within the source model. The static-body sharpness example establishes how weak the signal-based definition of launch can be. The averaged tension source supplies the stronger example in which energy actually moves outward and returns.

### 4.6 Numerical and documentary consistency

The following comparisons agree at the printed precision.

| Quantity | Independent calculation or supplied full-precision value | Manuscript |
|---|---:|---:|
| \(\Lambda(0)\) | \(-0.38629436\ldots\) | \(-0.38629\) |
| \(\Gamma/m^2\), \(p=1/2\) | \(4\ln2=2.77258872\ldots\) | \(2.7726\) |
| \(\Gamma/m^2\), \(p=16/25\) | \(2.61367278\ldots\) | \(2.6137\) |
| Balanced observer example | \(10.45469112\ldots\) | \(10.4547\) |
| Tent plateau | \(8/3\) | \(2.6667\) |
| Tent constant | \(25/12-\ln2/3=1.85228427\ldots\) | Consistent with Table 4 |
| Cone price, \(30^\circ\) | \(7.43937781\ldots\) | \(7.439\) |
| Cone price, \(60^\circ\) | \(1.47187765\ldots\) | \(1.472\) |
| Laboratory bound | \(3.05666\ldots\times10^{-31}\) J | \(3.06\times10^{-31}\) J |
| Planck energy | \(1.9560816\ldots\times10^9\) J | \(1.956\times10^9\) J |
| Right-angle slope factor | \(8\ln2/\pi=1.76508480\ldots\) | \(1.765\) |

The laboratory bound uses

\[
\frac{G_{\mathrm N}}{c^5}
\frac{4(2\times10^6)^2\ln2}{10^{-9}},
\]

with the constants supplied in `engine.py`. The dimensions are energy. The Planck-energy scaling is also dimensionally correct.

The metric contraction supplies the factor eight in the squared strain. Multiplying by the quoted flux prefactor and integrating over \(4\pi R^2\) gives \(G_{\mathrm N}/c^5\), as claimed.

I found no disagreement between the five manuscript tables and their stored result entries after rounding. The full-precision sky and power columns appropriately differ from the entropy column by numerical integration or truncation error.

The text distinguishes the established angular logarithm and soft-radiation sum from its proposed entropy reformulation and classification. It attributes the Shannon entropy, Hellings–Downs kernel, memory formula, infrared effect and spin harmonics. I found no demonstrated instance of passing a cited standard result off as new. Independent priority remains unchecked.

The supplied PDF extraction follows the manuscript's argument, numbering and tables. Some fractions, overbars and exponents are degraded by extraction. The TeX resolves those ambiguities.

## 5. Confidence

These probabilities concern each claim in the scope given in Section 2. For assumptions, the probability concerns their consistency and correct characterization as premises. The supplied material does not support numerical probabilities for their universal physical validity.

| # | Probability | Reason |
|---|---:|---|
| 1 | 99.99% | Independent derivation recovers the determinant, angular kernel, entropy signs and two-ray factor. |
| 2 | 96% | The idealized encounter interpretation and tensor normalization are consistent. The external physical formulas were unavailable for verification. |
| 3 | 99.99% | Uniform convergence, tensor positivity, separation and the isolated-direction bound all check directly. |
| 4 | 99.8% | The two balanced test families, maximum argument and continuous functional equation establish the restricted classification. |
| 5 | 99% | The assumed protocol and spectrum form a coherent mathematical model. Physical realization is unestablished. |
| 6 | 99.99% | Support separation, Cauchy–Schwarz and Fubini give the stated results with the correct constants. |
| 7 | 99.9% | Fourier uniqueness, the regulator argument and the integrated remainder bound withstand independent calculation. |
| 8 | 99% | The coherent-state interpretation is valid under its explicit qualification. The broader operational reading is unsupported. |
| 9 | 99% | The premises are mathematically compatible, as witnessed by explicit examples. The initial boundary remains physically underspecified. |
| 10 | 99.3% | All four steps of the cap argument check, including the measure-valued flux identities and limiting argument. |
| 11 | 99% | Conservation, the signed source signal, cutoff divergence, multipole coefficients and cone solution agree. The cited general spin-harmonic identity was not externally checked. |
| 12 | 99.9% | Conservation and the zero budget force a zero signal, and the projected-measure argument gives uniformity. |

**Overall confidence: 96%.**

This is my probability that the central mathematical results, under their explicitly restricted hypotheses, and the numerical quantities printed in the manuscript survive a full independent technical review without requiring a change to their principal formulas.

It excludes claims of historical priority, physical validity at arbitrarily short scales and unrestricted numerical reliability of the companion implementation.

## 6. What would change my mind

### Toward acceptance without qualification

- A precise prehistory and initial-boundary treatment showing which launch costs are included, together with correspondingly scoped abstract and conclusion.
- A physically specified reversal protocol deriving the common translated waveform, or a theorem covering the actual direction-dependent retardations.
- A clear separation between mean number, coherent-state overlap and experimentally accessible discrimination.
- A precision-aware entropy evaluator passing the balanced small-turn counterexample and independent high-precision tests near the delay-calculation transition.
- Verification of the quoted external formulas and conventions, particularly the gravitational flux and spin-harmonic identities.

### Toward rejection

- A finite symmetric source and positive escape measure satisfying every written source premise while violating the atomic matching identity.
- A continuous non-affine perturbation of the logarithmic kernel satisfying the full planar boost condition.
- A positive-frequency common spectrum with finite first moment satisfying the prescribed energies at every delay and differing from (25).
- A demonstrated error in the spin-two normalization that survives the independent single-axis and cone calculations.
- Evidence that the physical conclusions are intended to hold without the source, coherence or short-time assumptions on which the proofs depend.

The numerical counterexample already rules out reliance on the present entropy evaluator as an unrestricted test for vanishing memory. It gives no reason to reject the exact entropy theorem.

## 7. Not checked

- **Program execution.** I could not run `reproduce.py`, `check_paper.py`, either test suite or any quadrature. I would need an execution environment containing the supplied files. The recorded 54 passing tests remain a supplied assertion.
- **File integrity.** The digest strings in the two supplied inventories appear mutually consistent for their shared entries. I could not independently hash the original file bytes.
- **Every plotted coordinate.** I inspected the data blocks and generation formulas and checked representative values. I did not independently regenerate every coordinate or every numerical integration.
- **External references.** The cited papers and books were unavailable. I could not verify their equation numbers, DOI destinations, exact conventions, priority claims or coverage of the asserted physical identifications.
- **External repository and associated material.** The linked website, calculation repository, reports, interactive page and film were outside the supplied texts.
- **Typesetting.** I could compare the extracted text with the TeX source. I could not compile the portable style or inspect the original PDF visually.
- **Physical realization.** No observational data, microscopic source dynamics, explicit experimental reversal apparatus or derivation of the coupling was supplied. Establishing applicability to real gravitational sources, finite-width beams, strong fields or complete launch histories would require additional physical evidence or theory.
