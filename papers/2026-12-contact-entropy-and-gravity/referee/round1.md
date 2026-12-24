# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The principal mathematical results are sound within a specified linear signal model. The entropy identity, angular expansion, Lorentz-invariance classification, delayed-pulse asymptotics and conditional beam-escape theorem survive independent examination. The most important problem is the presentation of conclusions about physical light and gravitational radiation as consequences of substantially fewer assumptions than the proofs require. There are also incorrect statements about the normalization of the entropy measurement and the exact growth of the quantum count. The numerical implementation provides useful corroboration of examples, but its advertised verification coverage exceeds what the supplied code establishes.

## 2. Claims

I use the theorem and equation numbers in `pdf_text`, which correspond to the labels in `main.tex`.

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The mean squared normalized signal equals a difference of crossing-table entropies, reducing to \(4m^2h(p)\) for two rays. | PROVED | §§2–4, Lemmas 1–2, Proposition 3, Theorem 4, Corollary 5 | Correct for finite packets of future-directed nonzero null momenta, common total four-momentum \(P\) with \(P^2=m^2>0\), response (5), signed superposition (6), uniform sky measure and natural logarithms. The two-ray statement additionally assumes the unitary matrix displayed in Corollary 5 and \(p=|\beta|^2\). The angular interpretation of \(p\) is in the rest frame of \(P\). The physical response is an explicit premise. The entropy identity is genuinely derived. |
| C2 | The crossing probabilities describe the rate at which physical light streams meet. | IDENTIFIED | §2, following Lemma 1 | The invariant relative-flux factor supports the proposed weighting. The stated absolute crossing rate lacks an interaction area or equivalent sampling prescription. The detector interpretation is explicitly assumed. An angularly resolved coincidence experiment with specified acceptance, overlap and energy weighting would test it. |
| C3 | The signal has a positive tensor-power expansion, vanishes precisely for unchanged angular energy distributions and obeys a directional lower bound. | PROVED | §5, Theorem 6, Proposition 7 | Correct for finite balanced packets, the specified response, Euclidean tensor norms and \(v=(1,\mathbf a)/\sqrt2\). The directional bound requires a net energy \(\delta\) at \(\mathbf p\) and every distinct other direction satisfying \(\mathbf p\cdot\mathbf q\le1-g\), \(0<g\le1\). The tail is asymptotic for fixed packets. |
| C4 | Observer independence selects the logarithmic comparison up to affine terms and scale. | PROVED | §6, Theorem 8 | Correct for a single continuous real function \(F\) on \([0,1]\), used for every ordered pair in (16), with finite signed balanced configurations and invariance for all perpendicular subluminal boosts of configurations on a great circle. Nonnegativity is an additional condition implying \(C\ge0\). The prescribed pairwise form carries a substantial restriction. |
| C5 | The normalized signal represents linear gravitational memory, with energy-law gain \(G_{\mathrm N}/c^5\). | IDENTIFIED | §§1, 3, 7.1 | The transverse-traceless contraction and flux calculation are internally consistent. The identification imports a linear far-zone metric response and radiation flux law. It excludes nonlinear memory and strong-field effects. Measuring the angular strain and radiated spectrum of a known complete source would test the normalization. |
| C6 | The complete signal obeys the quadratic energy law, and delayed trials share a positive-frequency quantum spectrum with the prescribed interference factor. | ASSUMED | §§7.1–7.3, (21), (24) | Explicitly admitted. Requires \(G>0\), the rate of the complete source, positive-frequency measures, quantum energy \(\hbar\omega\), one common measure \(\nu\) with finite first moment, and identical translated reversals with opposite signs. The vacuum-overlap interpretation further requires a coherent state. These premises contain significant physical information. |
| C7 | A finite-duration change costs at least \(G\Gamma/T\), and an identical delayed reversal gives an exact energy plateau and signed area \(G\Gamma\). | PROVED | §7.1–7.2, Proposition 9, Theorem 10 | Correct when the change is the integral of its square-integrable rate over a duration \(T>0\). Theorem 10 assumes a continuous real-Hilbert-space-valued rate supported in an interval of length \(T\), the exact rate difference \(f(u)-f(u-s)\), and (21). The area need not be pointwise positive. |
| C8 | The positive-frequency spectrum is uniquely determined, and the mean count grows logarithmically precisely when \(\Gamma>0\). | PROVED | §7.3, Theorem 11, Proposition 12 | Correct under C6 and the compact-support hypotheses of Theorem 10. The error estimate requires \(s_2>s_1>2T\). Proposition 12 separately assumes positive \(\sigma\)-finite measures on \((0,\infty)\) satisfying the cross relation for every pair of delays. Its moment bound additionally requires a uniform \(K\). The distinct hypotheses are essential. |
| C9 | Every atomic component of the launch measure must escape on its original null ray, with final energy at most the diffuse launch energy. | PROVED | §8.1–8.2, Theorem 13, Corollary 14, Proposition 15, Appendix A | Correct under the full assumptions R1–R5, with the initial value interpreted as the absolutely continuous signal trace. These include a finite causal diamond with timelike-separated endpoints, symmetric conserved stress measure, positive escape measure, causal null contractions, specified projected signal and regularity, finite all-scale derivative energy, and prescribed zero-momentum launch measure. The sharpness example satisfies the signal condition without physically launching its diffuse component. |
| C10 | A tension-driven return has the stated single-axis waveform and multipole price, diverging for an atomic axis distribution and vanishing exactly for uniform symmetrization. | PROVED | §8.3, Proposition 16, (35)–(38) | Correct for \(M,D>0\), the specified null fronts, strip tension and energy density \(M/D\), linear superposition over a probability measure on directions, and the standard spin-two orthogonality and Legendre completeness identities invoked in the proof. The interchange argument deserves clarification. The result allows infinite price. |
| C11 | A genuinely outward-moving uniform launch can return in full under R1–R5. | ARGUED | §8.3, following (38) | The manuscript asserts conservation and admissibility without writing out the tensor-valued measure verification. I independently find that the described construction works. It requires an energy-bearing tension source. It establishes existence in the model. |
| C12 | The companion calculations independently verify every closed form and check every printed number digit by digit. | ARGUED | Reproducing the numbers, `README.md`, `engine.py`, `check_paper.py`, tests | False as advertised. There are meaningful independent computations for several central examples. Other checks share their defining formula, omit cases, test only consequences, or accept some incorrect printed digits. The supplied package also lacks files required by the advertised reproduction procedure. |

## 3. Problems

### P0 — Stop-ship

#### P0.1 — Incorrect entropy normalization in the physical interpretation and measurement instructions

**Location:** `main.tex`, §1, paragraph following (1), and §9, “The gain.” Corresponding passages in `pdf_text`.

The introduction says:

> “The entropy of that draw, less the entropy of the same draw inside each group, gives \(\Gamma\) for any number of rays.”

The proved identity is

\[
\Gamma=2m^2[2S(A,B)-S(A,A)-S(B,B)].
\]

The mixed entropy appears twice. The entire bracket is multiplied by \(2m^2\). At a right-angle two-ray turn, the literal single-mixed-entropy subtraction gives zero, whereas the actual answer is \(4m^2\ln2\).

The mistake matters again in §9:

> “record the exported energy against the delay, find the area above the curve, and divide by the entropy difference in (10).”

Equation (23) gives the required calibration

\[
G=
\frac{\displaystyle\int_0^\infty[W_\infty-W(s)]\,ds}
{2m^2[2S(A,B)-S(A,A)-S(B,B)]},
\qquad \Gamma>0.
\]

Dividing by a dimensionless entropy difference alone gives the wrong dimensions and normalization.

There is a second issue with this instruction. The measured area is signed. For example, take a nonzero nonnegative continuous pulse \(g\) of support width less than \(L\), a fixed unit vector \(v\) in the signal Hilbert space, and

\[
f(u)=[g(u)-\tfrac12g(u-L)]v.
\]

Then

\[
C(L)=-\tfrac12\int g^2<0,
\qquad W(L)>W_\infty,
\]

although \(\Gamma>0\). The “energy saved by not waiting” can be negative.

**Fix:** Print the complete calibration formula, require nonzero \(\Gamma\), specify the signed integral, and correct the introductory subtraction.

#### P0.2 — The quantum-count conclusion is overstated and an exact-growth assertion is false

**Location:** `main.tex`, abstract and §7.3 following Theorem 11.

The abstract states:

> “The mean number of quanta that distinguishes the trial from no trial grows as the logarithm of the delay without bound.”

The actual theorem says:

> “\(N\) is unbounded if and only if \(\Gamma>0\).”

The nonzero-change condition cannot be discarded. The paper itself supplies balanced examples with \(\Gamma=0\). A nonzero rate with zero integral supplies another example.

Moreover, the quadratic energy law alone does not imply logarithmic counting. For any fixed \(\omega_0>0\), the family

\[
\mu_s=\frac{W(s)}{\hbar\omega_0}\delta_{\omega_0}
\]

has precisely the prescribed energy and a bounded count after pulse separation. It fails the common-spectrum premise (24). That premise is doing indispensable work.

A further statement is quantitatively incorrect:

> “the mean number of quanta gains \(\frac{2G\Gamma}{\pi\hbar}\ln2\) with every doubling of the delay.”

Theorem 11 gives an asymptotic relation with an explicit remainder. Even the supplied tent data contradict exact equality. In the units of Table 4,

\[
N(2)-N(1)
=1.6136426118-1.1486316880
=0.4650109238,
\]

whereas

\[
\frac2\pi\ln2=0.4412712003.
\]

Also, the difference between two delayed spectra need not be a positive measure. Describing frequency-localized “added quanta” literally is unjustified.

**Fix:** State the common-spectrum assumption and \(\Gamma>0\) in the abstract. Replace the exact doubling statement with its asymptotic version and retain the error bound. Distinguish an ideal coherent-state vacuum-overlap measurement from a generic detector count.

#### P0.3 — The abstract and introduction overstate the physical scope of the memory and return results

**Location:** `main.tex`, abstract, §§1, 3, 7.1, 8–9. `README.md`, opening paragraph.

The opening statement is:

> “Light that changes direction leaves a permanent change in the gravitational signal far away.”

Theorem 6 supplies an immediate exception. A relabeling or swap can change each participant's direction while producing no change in the angular energy measure and no memory in this model.

More importantly, the introduction asks for the squared physical shift of freely floating bodies and answers with \(\Gamma\). Equation (6) actually defines a normalized signal with dimensions of energy squared. The manuscript's own §7.1 supplies the missing physical normalization:

\[
\left\langle\Delta h_{jk}\Delta h_{jk}\right\rangle
=\frac{8G_{\mathrm N}^2}{R^2c^8}\Gamma.
\]

A measured displacement additionally depends on the detector geometry and initial separation.

The abstract also says:

> “If the same energy law applies at every time scale, energy launched in sharp beams never returns.”

Theorem 13 specifies the stronger condition:

> “Under (R1) to (R5)”

The signal law, causal stress constraint, launch trace, absence of an incoming cancelling field, pointlike launch and finite all-scale energy are all material. Equation (21) alone does not establish the result. The proof provides an equality of angular escape measures. It does not track the identity of individual photons through arbitrary interactions.

The body of the paper acknowledges most of these limitations. The public-facing summary does not adequately preserve them.

**Fix:** Define \(\Gamma\) as a normalized linear-memory strength at first use. Qualify the permanent-memory statement by the change in angular energy distribution. State the full class of histories to which the escape theorem applies, including the distinction between atomic beams and finite-width beams.

### P1 — Important revision

#### P1.1 — The uniqueness claim needs its pairwise-kernel restriction

**Location:** `main.tex`, abstract and §6, Theorem 8.

The abstract claims:

> “every continuous quadratic comparison on which moving observers agree has this shape.”

The theorem begins by imposing

\[
Q_F(e)=\sum_{ij}e_ie_j
F\!\left(\frac{1-\mathbf a_i\cdot\mathbf a_j}{2}\right).
\]

This assumes one universal, angle-only kernel, independent of labels, packet membership, and other source data.

For example, if matched labels are allowed, the comparison

\[
\sum_i k_i^{A}\cdot k_i^{B}
\]

is continuous, quadratic and Lorentz invariant. It detects a two-ray label swap, for which \(\Gamma=0\). It lies outside (16).

Theorem 8 itself is correct.

**Fix:** State that uniqueness holds among continuous, isotropic, universal pairwise kernels of signed angular energy measures, modulo affine terms and an overall scale.

#### P1.2 — The physical crossing rate is underspecified

**Location:** `main.tex`, §2, paragraph after Lemma 1.

The text gives

> “Two uniform streams of light with number densities \(\rho,\rho'\) and directions \(\mathbf a,\mathbf a'\) cross at rate \(\rho\rho'(1-\mathbf a\cdot\mathbf a')\) per unit volume.”

With \(c=1\), that expression has dimensions \(L^{-6}\). An event rate per unit volume has dimensions \(L^{-4}\). An interaction cross section, effective sampling area or a rate explicitly defined per unit cross section supplies the missing dimensions.

The normalization in (4) is mathematically valid independently of this interpretation. Physical sampling also requires control of the relative densities and overlap geometry.

**Fix:** Define the expression as an invariant relative-flux weighting, specify the missing experimental factors, and state the conditions under which they cancel in normalized probabilities. Supply a standard reference for the flux interpretation.

#### P1.3 — The rate and launch-trace hypotheses need explicit formulation

**Location:** `main.tex`, §7.1, Proposition 9, and §8.1, R3–R5.

The proof of Proposition 9 uses \(X=\int f\). An almost-everywhere derivative by itself does not imply that equality. A singular continuous change can have a vanishing almost-everywhere derivative.

The later compact-support rate formulation avoids this problem. Proposition 9 should specify absolute continuity of the time-dependent signal or define the change directly as the integral of its rate.

In R3–R5, the phrase “has an absolutely continuous representative” must be tied explicitly to the initial value in (33). Changing a density at the singleton \(u=0\) leaves every measure integral and derivative integral unchanged. If R5 were allowed to specify that arbitrary value instead of the continuous trace, one could assign a false beam signal at the initial instant to a zero-interior-signal history.

The intended interpretation is clear from Appendix A, which uses absolute continuity between \(0\) and \(u\). The theorem should make it unambiguous.

**Fix:** Require the Bochner fundamental-theorem relation in §7.1 and explicitly define \(X(0,\mathbf n)\) in R5 as the trace of the representative in R3.

#### P1.4 — The uniform tension construction needs a conservation and admissibility calculation

**Location:** `main.tex`, §8.3, Proposition 16 and concluding paragraph.

The manuscript concludes that the uniform construction satisfies R1–R5. The displayed proof calculates the waveform and multipoles. It does not explicitly verify the distributional conservation of the moving endpoints and strip, or the causal flux condition.

These checks succeed, as demonstrated in Section 4 below. Publishing them would establish the construction without requiring the reader to reconstruct the source measure.

The statement that interior tension of any strength is allowed by R1 also needs context. R2 restricts tension relative to energy density. For a stationary uniaxial strip with energy density \(\epsilon\) and tension \(\tau\), the asserted causal flux requires \(|\tau|\le\epsilon\).

**Fix:** Give the explicit tensor measure and its boundary cancellations. Explain that the example saturates the causal stress bound and that energy is stored in the strip during the excursion.

#### P1.5 — The multipole proof compresses an infinite-series interchange too far

**Location:** `main.tex`, §8.3, proof of Proposition 16, “Many axes.”

The text says:

> “For \(y<1\) all integrands are bounded, so the exchange with \(\rho\) is allowed.”

Boundedness for each individual term does not generally license exchanging an infinite expansion with an arbitrary probability measure.

A short repair is available. For fixed \(y<1\), the truncated radial function belongs to \(L^2(-1,1)\). The norm of its spin-two expansion remainder is independent of the axis by rotational covariance. Integration of that remainder against \(\rho\) is bounded in sky \(L^2\) by the same remainder norm. It therefore tends to zero. Parseval applies before Tonelli is used on the nonnegative multipole powers.

The complex spin-two orthogonality formula should also specify a consistently oriented sky frame. Real signal powers are independent of that choice.

**Fix:** Include the \(L^2\) argument and specify the frame convention. Give precise references or a short derivation for the spin-two normalization and completeness used here.

#### P1.6 — Independent verification and digit-by-digit comparison are overstated

**Location:** `main.tex`, “Reproducing the numbers”; `README.md`; `engine.py`; `check_paper.py`; `test_model.py`; `test_mutations.py`.

The manuscript claims:

> “Each closed form is compared with a second calculation that does not use it.”

The README makes the corresponding claim:

> “Each closed form sits beside a second calculation that does not use it.”

Several counterexamples are visible in the supplied implementation.

- `pulse()` is never used to integrate the overlap independently. `work()` and the deficit-area calculation both depend on `overlap()`.
- `test_two_delays_fix_the_spectrum` constructs both numerator terms from the same chosen \(\nu\) and divides by their sum of coefficients. This tests an algebraic identity at four frequencies.
- `largest_survivor()` implements the corollary's subtraction. Its tests do not verify any source history or the escape theorem.
- `test_signal_against_the_source` compares absolute values, so a sign error in a waveform can survive this test.
- `test_tension_left_out` replaces the entire price function with a constant. It does not recompute the source with the tension removed.
- The direct cone-price integral is checked at only two angles. The sharpest finite cones in the paper are unchecked by that route.
- The moment-array comparison is performed at degree three. It does not independently validate a degree-400 tail approximation.

The digit-by-digit claim is also false. A concrete example occurs in the plotted count curve. At \(x=6\), `results.json` gives \(9.974427978883801\). The correct three-decimal label is \(9.974\). Changing it to \(9.975\) passes the check because the absolute discrepancy is approximately \(0.000572\), below the selected \(0.0006\) tolerance.

`check_paper.py` also uses `zip` without enforcing all column counts, leaves most mathematical equations unchecked, and does not check every unmarked numerical statement.

**Fix:** Describe the checks as selected numerical and mutation tests. Add independent overlap quadrature, signed source comparisons, actual omission of the strip, exact expected column counts, explicit rounding checks for plotted values, and mutations of central displayed formulas.

#### P1.7 — Numerical domains and approximation errors are inadequately controlled

**Location:** `engine.py`, `results.py`, `reproduce.py`.

There are four distinct issues.

1. **Nearly parallel rays.** Floating-point evaluation of \(P^2\) can lose the entire positive invariant mass. For example, the rows \((1,0),(1,10^{-9})\) have exact \(m^2=10^{-18}\) by (3). Ordinary binary floating-point evaluation of the displayed momentum components can yield a computed \(P^2=0\). `gamma_entropy()` then rejects a mathematically admissible packet.

2. **Moment tails.** The correction \(4\Sigma/N\) is an asymptotic expression. Its accuracy is not uniform in the angular configuration. For two opposing unit-energy rays mixed with \(p=10^{-6}\), the four distinct signed directions give \(\Sigma=4\). At \(N=400\) the correction alone is \(0.04\), while the exact answer is approximately \(0.000237\). The paper's five selected examples avoid this failure.

3. **Cone domain.** `turning_price()` returns zero for every angle at least \(90^\circ\). That is appropriate if its input is strictly the half-angle of an unoriented-axis cone restricted to \([0,90^\circ]\). For a directed spherical cap wider than a hemisphere, the manuscript's displayed multipole formula generally gives a positive answer. At \(120^\circ\), its \(l=2\) contribution alone is \(5/32\). The function should reject or explicitly define out-of-domain inputs.

4. **Frequency and comparison tolerances.** `distance_by_frequency()` silently caps the upper frequency at 400 even when the test requests 2000, and ignores `per_unit`. `reproduce.compare()` allows an absolute discrepancy of \(10^{-11}\) across every numerical scale. At that comparison layer it cannot distinguish the quoted laboratory export from zero.

**Fix:** Use stable invariant-mass calculations where spinors are available, document angular and precision limits, implement an angular-separation-dependent tail bound, validate cone arguments, honor numerical integration parameters, and use field-specific tolerances for dimensionful quantities.

I found no demonstrated incorrect printed table entry arising from these issues.

#### P1.8 — Provenance and physical calibration require more consistent treatment

**Location:** `main.tex`, §§3, 7.1, 7.3–7.4, 8; `results.py`; `results.json`; `README.md`.

The manuscript correctly labels the response, the quadratic law, the common spectrum and R1–R5 as assumptions. The JSON correctly puts laboratory constants and derived bounds under `[Model input / derived bound]`.

There are remaining inconsistencies.

- The laboratory and Planck-scale numerical sentences in the manuscript are not individually marked with their corresponding provenance.
- The laboratory sentence calls the result the “least outgoing energy.” It is a lower bound for a prescribed normalized change under the energy law. A complete apparatus realizing that change at constant rate is not constructed.
- The README's abbreviated assumptions omit the additional source, causal-flux and launch conditions essential to the return theorem.
- The standard gravitational flux law and the coherent-state vacuum-overlap formula deserve dedicated attribution. I cannot verify whether the existing cited sources cover those exact statements.

**Fix:** Apply the provenance labels at the numerical statements, call the laboratory value a model-dependent lower bound, list the extra return assumptions in the README, and cite the physical formulas at their point of use.

### P2 — Minor polish

- **`main.tex`, §3.** The equality \(|\kappa|=1+\mathbf n\cdot\mathbf a\) excludes the separately defined coincidence value \(\kappa(\mathbf n,\mathbf n)=0\). The global bound remains correct.
- **`main.tex`, §6.** “Balance makes \(e\) zero” for parallel rays should refer to the signed angular measure after coincident directions are combined. Individual signed entries can remain nonzero.
- **`main.tex`, §7.4.** Ratios involving \(C/\Gamma\) and the dimensionless count units require \(\Gamma>0\).
- **`main.tex`, §8.1.** Correct “at an final event.”
- **`main.tex`, Appendix A, Step 2.** The positive-part cubic is \(C^2\), which is sufficient here. Calling the integrand smooth without qualification is stronger than necessary.
- **`main.tex`, metadata and §2.** “Exchange Physics” and the `recognitionphysics-paper` package and associated macros remain visible. The former is introduced as background and cited. No supplied restriction identifies it as a forbidden brand. I found no Lean, proof-assistant or AI-generation references in the scientific argument.

## 4. What is solid

### 4.1 Independent derivation of the angular kernel and entropy normalization

For the frame used in Lemma 2, let

\[
x=\mathbf p\cdot\mathbf a,\qquad
z=\mathbf n\cdot\mathbf p,\qquad
y=\mathbf n\cdot\mathbf a.
\]

The projection of \(\mathbf p\) gives

\[
\operatorname{Re}\kappa
=\frac{2(x-zy)^2}{(1-z^2)(1-y)}-(1+y).
\]

Writing \(x-zy=(x-z)+z(1-y)\) gives the three terms

\[
\frac{(x-z)^2}{1-y},\quad
2z(x-z),\quad z^2(1-y).
\]

The ring averages of the first and last are \(|x-z|\) and \(z^2(1-zx)\). The apparent singularity at \(x=z\) disappears after cancellation. Substitution gives exactly (8).

For Proposition 3, the two required integrals are

\[
I_1=\int_{-1}^x\frac{x-z}{1-z}\,dz
=1+x+(1-x)\ln\frac{1-x}{2},
\]

\[
I_2=\int_{-1}^1(1-z)(1+2x+zx)\,dz
=2+\frac{10x}{3}.
\]

Therefore

\[
2I_1-\frac12I_2
=1+\frac{x}{3}+2(1-x)\ln\frac{1-x}{2}.
\]

The normalized sphere measure supplies the factor \(1/2\). The endpoint \(x=1\) gives \(4/3\) and the antipodal endpoint gives \(2/3\). Both agree with the manuscript, code and JSON.

For signed energies, balance removes the affine part:

\[
\sum_{ij}e_ie_j(1+x_{ij}/3)
=\left(\sum_i e_i\right)^2+
\frac13\left|\sum_i e_i\mathbf a_i\right|^2=0.
\]

Writing \(e_i=\varepsilon_iE_i\), each remaining product becomes

\[
e_ie_j(1-x_{ij})=\varepsilon_i\varepsilon_j k_i\cdot k_j.
\]

Every logarithm depending on one index drops out because

\[
\sum_j\varepsilon_j k_i\cdot k_j=0.
\]

The \(A,A\) and \(B,B\) blocks have positive sign before converting \(\pi\ln\pi\) into entropy. The two mixed blocks have negative sign before that conversion. Thus

\[
\Gamma
=2m^2[-S(A,A)-S(B,B)+2S(A,B)].
\]

For two rays the mixed determinant probabilities sum to \(p/2,(1-p)/2,(1-p)/2,p/2\). Their entropy is \(\ln2+h(p)\). Both self-entropies are \(\ln2\). Consequently

\[
\Gamma=4m^2h(p).
\]

I find every sign, multiplicity, normalization and limiting convention in this derivation correct.

### 4.2 Independent check of the three-ray example

The stated input triple has \(m^2=3\). Its self-table has six nonzero entries equal to \(1/6\).

Applying the displayed mixing matrix gives the rows

\[
\frac13(4,-1+2i),\qquad
\frac13(1,2-i),\qquad
\frac13(1,2+2i).
\]

Computing squared determinants directly, the mixed table is

\[
\pi^{AB}=\frac1{54}
\begin{pmatrix}
5&5&8\\
16&1&1\\
5&8&5
\end{pmatrix}.
\]

The three distinct off-diagonal entries of the symmetric outgoing self-table are \(13/54,13/54,1/54\). Substitution into (10) gives

\[
\frac{\Gamma}{m^2}
=\frac{2}{54}
\left[
54\ln9+52\ln13
-2(20\ln5+16\ln8+16\ln16)
\right]
\approx1.19944477.
\]

This agrees with `results.json` and rounds to the printed \(1.1994\). The direct sky quadrature in the JSON differs from the entropy result by approximately \(3.03\times10^{-5}\), consistent with the presented precision.

### 4.3 The power expansion and separation bound

The uniformly convergent expansion

\[
(1-t)\ln(1-t)=-t+\sum_{n=2}^\infty\frac{t^n}{n(n-1)}
\]

has the correct endpoint at \(t=1\). The tensor identity uses the Euclidean product of the four-component vectors. Its use is distinct from the Lorentz product of physical momenta and is consistent throughout the proof.

Finite-support polynomial interpolation proves the nullspace assertion. No infinite-dimensional moment-determinacy assumption is needed.

The directional bound also checks out:

\[
\frac12\int_{1-g}^1\frac{16\delta^2}{(1+z)^2}\,dz
=8\delta^2\left(\frac1{2-g}-\frac12\right)
=\frac{4\delta^2g}{2-g}.
\]

For the tail, a useful rigorous refinement follows by grouping the net energies at distinct directions. With \(t_{ab}=(1+\mathbf a\cdot\mathbf b)/2\),

\[
\left|R_N-\frac{4\Sigma}{N}\right|
\le
\frac4N\sum_{a\ne b}
|\delta_a\delta_b|\,t_{ab}^{N+1}.
\]

This proves the stated asymptotic and identifies precisely why the implementation can perform poorly for unresolved neighboring directions.

### 4.4 The Lorentz classification

I checked the nonstandard part of Theorem 8 independently.

Perpendicular boosts multiply energies by \(\gamma\) and map \(t\) to \(rt\), \(r=\gamma^{-2}\). The invariance defect is therefore \(rF(t)-F(rt)\), with the correct sign.

Polarization is legitimate because finite balanced configurations can be combined. The second family of test configurations has total signed scalar weight zero and signed vector weight

\[
(1+x)\mathbf a-(1-x)\mathbf a-2x\mathbf a=0.
\]

The endpoint cases follow by continuity. Subtracting the affine function matching the defect at \(\pm1\) produces the odd remainder \(H\). Pairing two test configurations gives (20). Its diagonal specialization yields

\[
H(2x^2-1)=4xH(x).
\]

At \(x=1/2\), oddness forces \(H(1/2)=0\). If \(\mu=\max|H|>0\), a maximizer satisfies \(|x_0|\le1/4\). Taking \(y=1/2\) yields two arguments of modulus greater than \(3/5\), so that each corresponding \(H\) value has modulus at most \(5\mu/12\). The resulting \(\mu\le5\mu/6\) is impossible.

The defect is affine. Subtracting the endpoint interpolation from \(F\) gives

\[
f(rt)=rf(t)+tf(r).
\]

Continuity reduces this to the ordinary continuous additive equation in logarithmic coordinates. Finally,

\[
\Lambda(1-2t)=\frac43-\frac23t+4t\ln t
\]

establishes the factor \(C/4\).

Every step holds under the stated kernel restriction. This is a substantive mathematical result.

### 4.5 Independent derivation of the delayed energy and logarithmic count

For the real Hilbert-space rate,

\[
\int\|f(u)-f(u-s)\|^2du=2C(0)-2C(s).
\]

Compact support gives \(C(s)=0\) for \(s\ge T\). Evenness and Fubini give

\[
\int_0^\infty(W_\infty-W(s))\,ds
=G\int_{\mathbb R}C(s)\,ds
=G\left\|\int f\right\|^2.
\]

The factors of two are correct.

Using the manuscript's Fourier convention,

\[
C(s)=\frac1\pi\int_0^\infty
\|\hat f(\omega)\|^2\cos(\omega s)\,d\omega.
\]

Combining the energy condition with (24) determines the cosine transform of the finite energy-weighted measure up to a constant. Its even extension can differ from the calculated measure only by a mass at zero. The positive-frequency domain excludes that mass. This establishes (25).

Differentiating the count integral is justified by the integrable Fourier power. With exponential regularization, the inner integral is

\[
\frac12\left[
\frac{s+v}{\epsilon^2+(s+v)^2}
+
\frac{s-v}{\epsilon^2+(s-v)^2}
\right].
\]

For \(s>T\) it converges uniformly on the support of \(C\). Evenness then gives

\[
N'(s)=\frac{2G}{\pi\hbar}
\int C(v)\frac{s}{s^2-v^2}\,dv.
\]

The exact decomposition

\[
\frac{s}{s^2-v^2}
=\frac1s+\frac{v^2}{s(s^2-v^2)}
\]

has a positive remainder coefficient. For \(s>2T\),

\[
\left|N'(s)-\frac{2G\Gamma}{\pi\hbar s}\right|
\le\frac{8Gc_2}{3\pi\hbar s^3}.
\]

Integrating produces the manuscript's bound

\[
\left|
N(s_2)-N(s_1)
-\frac{2G\Gamma}{\pi\hbar}\ln\frac{s_2}{s_1}
\right|
\le\frac{4Gc_2}{3\pi\hbar s_1^2}.
\]

All Fourier factors, signs and integration steps hold. The common-spectrum and positive-frequency assumptions are indispensable.

Proposition 12 also checks out. The irrational delay ratio prevents common positive-frequency zeros. The two Cesàro averages have combined limiting multiplier at least two, and Fatou's lemma gives the stated first-moment bound.

### 4.6 Tent waveform and gravitational calibration

For unit duration, the tent is a convolution of two uniform densities of width \(1/2\). Its Fourier power is

\[
\left(\frac{\sin(\omega/4)}{\omega/4}\right)^4.
\]

Direct integration gives \(C(0)/\Gamma=4/3\), hence \(W_\infty/(G\Gamma)=8/3\). The autocorrelation spline in `engine.overlap()` has the required normalization and support.

The finite-difference logarithmic potential used by `engine.py` gives

\[
\int C(v)\ln|v|\,dv
=\frac{\ln2}{3}-\frac{25}{12}
\]

for the normalized tent. The constant \(1.8522842731\) in `results.json` agrees.

For the gravitational calibration, the squared transverse-traceless contraction contributes \(1/2\). The squared metric prefactor contributes \(16G_{\mathrm N}^2/(R^2c^8)\). Multiplying by the flux coefficient and area gives

\[
\frac{c^3}{32\pi G_{\mathrm N}}
\frac{8G_{\mathrm N}^2}{R^2c^8}
4\pi R^2
=\frac{G_{\mathrm N}}{c^5}.
\]

The manuscript's flux normalization follows, conditional on the imported metric and energy-flux laws.

Using the supplied constants and laboratory inputs gives the reported \(3.06\times10^{-31}\,\mathrm J\), \(1.956\times10^9\,\mathrm J\) and \(8\ln2/\pi\approx1.765\). The interpretation is a model-dependent scale estimate.

### 4.7 Independent examination of the beam-escape proof

Appendix A is the most technically demanding proof. I find its main argument valid.

**Slab flux.** Inserting \(\psi=q(k)g\) in R1 gives the term \(-q'(k)\Theta(k,\cdot)\) with the correct sign. The escape contribution is positive. R2 makes the combined measure causal. Taking \(\psi=q(k)\) gives total time-component mass \(q(0)M\).

Symmetry of \(\Theta\) gives

\[
\int t\,\Phi_q(k)=\int k\,\Phi_q(t).
\]

The geometric and causal inequalities then yield

\[
r|\Phi_{q\perp}|
\le2\sqrt{t\Phi_q(k)}\sqrt{k\Phi_q(t)}
\le t\Phi_q(k)+k\Phi_q(t).
\]

Integration proves (41), including its factor two.

**Angular derivative.** The derivatives \(\partial_\theta k=-\xi_1\) and \(\partial_\theta\xi_1=-Z\) give the signs in the displayed derivative of \(I\). Subtracting the two slab identities with \(g=r^2/2\) and \(g=\xi_1\xi_2\) cancels the mixed stress exactly. The first coefficient vector in (42) has length at most \(r^2\).

Since \(j(0)=12/T\) and \(h(0)=4\), the two estimates are \(24M\sqrt{2DT}\) and \(8M\sqrt{2DT}\). Dividing by \(T\) and integrating over the polar angle yields the stated bound \(128M\sqrt{D(1-z)/T}\).

**Escape term.** Integrating the normalized weight from \(k_{\mathbf n}(x_*)\) to \(T\) gives precisely the fourth power defining \(\Omega_{\mathbf n}\). Its meridional derivative gives the stated \(32\ell\) estimate. The ring kernel is bounded by two, so bounded convergence applies to both finite measures. Inside the future cone, \(k_{\mathbf p}(x_*)=0\) indeed forces \(x_*=(t,t\mathbf p)\).

**Contradiction.** A nonzero mismatch \(\delta\) produces an order-\(T\) lower bound because the cap has normalized area \(\eta T/(2D)\). Jensen's inequality and absolute continuity give

\[
\langle|X(0)-X_T|^2\rangle
\le T\left\langle\int_0^T|\partial_uX|^2du\right\rangle.
\]

The all-scale finite-energy premise makes the right side \(o(T)\). The contradiction proves (34).

No circular use of the escape conclusion appears. The proof crucially exploits arbitrarily small retarded times. A high-frequency cutoff, a spatially extended launch, or independent incoming fields falls outside its scope.

### 4.8 Independent check of the tension source and price

Let

\[
r(t)=\min(t,D-t),\qquad V(t)=\dot r(t),\qquad
\kappa_0=M/D,\qquad E(t)=M/2-\kappa_0r(t).
\]

The two fronts follow \(\mathbf x=\sigma r(t)\mathbf p\), \(\sigma=\pm1\), with stress measures proportional to

\[
E(t)(1,\sigma V\mathbf p)^{\otimes2}\,dt.
\]

The strip has tensor density

\[
\kappa_0(e_0\otimes e_0-\tilde p\otimes\tilde p)
\,dt\,d\zeta,\qquad |\zeta|\le r(t),
\]

where \(\tilde p=(0,\mathbf p)\).

Integration by parts on the fronts produces the boundary terms

\[
\kappa_0\sum_{\sigma=\pm1}
\int(Vb_0+\sigma b_{\mathbf p})\psi_\sigma\,dt.
\]

Integration over the moving strip produces their negatives. The velocity jump at \(D/2\) carries zero endpoint energy. The remaining initial and final terms have momentum \((M,0)\). This verifies R1 with \(\lambda=0\).

The strip's null contraction is proportional to

\[
(1,(\mathbf n\cdot\mathbf p)\mathbf p),
\]

which is future causal. The front contractions are nonnegative multiples of future null vectors. Thus R2 holds. Uniform averaging over axes cancels the spin-two signal at every retarded time, satisfying R3–R5 with zero price.

For the single-axis price, the two active portions of the waveform have combined duration \(D(1-z)\). Squaring the slope gives

\[
\frac{16M^2}{D}\int_0^{1-\epsilon}
\frac{dz}{(1-z)(1+z)^2}.
\]

Using partial fractions gives exactly (38). The logarithmic divergence and numerical factor are correct.

There is also an independent way to check the cone table. Let \(c=\cos\alpha\) and define the even normalized density

\[
h(x)=\frac{\mathbf1_{\{|x|\ge c\}}}{1-c},
\qquad 0\le c<1.
\]

The Legendre operator

\[
Lv=-[(1-x^2)v']'-2v
\]

has eigenvalues \((l-1)(l+2)\). For the even regular solution of \(Lv=h\), symmetry and matching at \(x=c\) give, on \(x\ge0\),

\[
v(x)=
\begin{cases}
\frac{1+c}{2}(x\,\operatorname{artanh}x-1),&x\le c,\\[2mm]
-\frac1{2(1-c)}+
\left[\frac{1+c}{2}\operatorname{artanh}c+
\frac{c}{2(1-c)}\right]x,&x\ge c.
\end{cases}
\]

Removing the \(l=0\) term from the resulting quadratic form gives the dimensionless price

\[
8\left[\int_{-1}^{1}h(x)v(x)\frac{dx}{2}+\frac12\right]
=(1+c)^2\ln\frac{1+c}{1-c}-2c.
\]

This independently derived closed form agrees with the printed cone table, including \(7.439\) at \(30^\circ\), \(1.472\) at \(60^\circ\), zero at \(90^\circ\), and divergence at zero angle. It would provide a useful additional test of the numerical multipole sum.

### 4.9 Manuscript, PDF and companion consistency

I compared the supplied manuscript, extracted PDF text, Python sources and stored results.

- The numerical columns in Tables 1–5 agree with the supplied `results.json` at the printed precision.
- The observer speeds, boost axis, missing-ray factor, two-ray mixing parameters and three-ray matrix agree across the manuscript and calculation code.
- The tensor-power calculation uses degree 400 and adds the stated leading tail. The default sky grid contains \(120\times240=28{,}800\) directions as advertised.
- The model uses the \(+---\) Lorentz signature and the negative imaginary component convention in (2) consistently.
- The stored shape ratios, delay constant, plateau value and laboratory numbers agree with the corresponding printed statements.
- The manuscript explicitly attributes the angular correlation, soft-graviton logarithm, Shannon entropy, infrared behavior and spin-two harmonic machinery to prior literature. I found no internal evidence that those established results are being claimed as original.
- The extracted PDF text follows the source's theorem numbering and scientific content. Its flattened fractions and occasional missing overbars are consistent with extraction limitations.

I found no confirmed manuscript-versus-JSON numerical mismatch.

## 5. Confidence

These are subjective probabilities based on the supplied material. For physical assumptions, the probability concerns applicability in the stated idealized setting. It does not represent an empirical frequency measured by the authors.

| Claim | Probability | Reason |
|---|---:|---|
| C1 — Entropy identity and two-ray formula | 99.9% | Independent derivation confirms the kernel, determinant normalization and ordered-pair multiplicities. |
| C2 — Literal physical crossing rate as written | 5% | The relative-flux weighting is credible, but an absolute physical rate requires additional dimensional and sampling information. |
| C3 — Power expansion, nullspace and directional bound | 99.9% | Uniform convergence, finite interpolation and the elementary integral establish the results. |
| C4 — Restricted observer-invariance classification | 99.7% | The polarization, maximum argument and continuous functional equation all check out. |
| C5 — Linear gravitational calibration | 97% | The internal flux contraction is correct. External source conventions and applicability were not independently verified. |
| C6 — Energy and common-spectrum assumptions in the ideal linear coherent-field setting | 95% | Exact translated amplitude superposition gives the stipulated multiplier. No complete physical apparatus is supplied. |
| C7 — Energy plateau and signed-area theorem | 99.9% | Direct Hilbert-space algebra and Fubini prove both identities with the intended rate convention. |
| C8 — Spectral uniqueness and logarithmic asymptotics | 99.7% | The measure uniqueness argument, regularized integral and remainder estimate are sound. |
| C9 — Conditional escape theorem and sharp signal-level bound | 98% | The detailed slab and cap argument survives independent reconstruction, subject to the trace interpretation. |
| C10 — Tension waveform and multipole price | 99% | The source calculation, cutoff integral and independent cone-price formula agree. |
| C11 — Uniform returning history in the specified model | 98% | Explicit construction verifies conservation, causal flux and zero signal, with energy stored in tension. |
| C12 — Universal independent verification and digit-by-digit checking | 0.5% | Direct inspection supplies counterexamples to both advertised properties. |

**Work as a whole: 95%.** This is my probability that the central mathematical results hold jointly within the explicitly specified models, using the natural continuous-trace and integral-rate interpretations. It excludes unrestricted physical claims, priority claims, the erroneous explanatory sentences and the advertised completeness of software verification.

## 6. What would change my mind

### Toward acceptance without further qualification

- A revised abstract and introduction preserving the normalization, nonzero-change requirement, common-spectrum assumption, kernel restriction and full return-theorem scope.
- The corrected gain-measurement formula, including the signed area and \(2m^2\) factor.
- Explicit rate and trace hypotheses, together with the source-measure calculation for the tension history.
- A complete reproducible bundle with signed waveform tests, an independent tent-overlap calculation, stronger mutation coverage and error-controlled near-collinear and narrow-cone calculations.
- Precise attribution of the gravitational flux and coherent-state formulas, together with a verifiable comparison against the cited conventions.

For stronger physical conclusions, I would need a complete source model including the turning apparatus, its energy and momentum exchange, and the production and measurement of the outgoing record. Evidence for extending the response law to arbitrarily short times would materially strengthen the physical relevance of Theorem 13.

### Toward rejection

- A balanced finite configuration satisfying the stated kernel model that violates (10), (13) or the full functional-equation hypotheses of Theorem 8.
- A positive-frequency measure satisfying all of (21), (22) and (24) at every delay while violating (25) or (26).
- A finite symmetric stress measure satisfying R1–R5 with the continuous initial trace and a genuine mismatch in (34).
- An independent calculation demonstrating a normalization error in the spin-two projection, gravitational flux or multipole price that survives the explicit checks above.
- Evidence that the stored numerical outputs cannot be regenerated with the supplied algorithms at their claimed precision.

A finite-size launch or frequency-dependent gravitational response would weaken the proposed physical application. Such a finding would leave the conditional mathematical escape theorem intact.

## 7. Not checked

- I did not run Python, execute the tests, regenerate tables or curves, verify file hashes or compile LaTeX. The review was restricted to the inline texts and independent mathematical calculations.
- The supplied `MANIFEST.txt` is not the `SHA256SUMS` file required by `reproduce.py`. The inline material also omits `model/fixtures.json`, `model/TESTS.txt` and the style package required for typesetting. I cannot establish whether those files exist in the external distribution. The advertised from-scratch procedure cannot be verified from this room.
- I could inspect the fixture generator in `results.py`. I could not compare its outputs against the missing stored fixtures.
- I did not independently recompute every numerical quadrature, every plotted coordinate or every random-seed test. The reported agreement with the stored tables is a textual comparison supplemented by the specific independent calculations above.
- I could not inspect the actual rendered PDF, graphical alignment, font behavior, hyperlink targets or metadata beyond the extracted text and source.
- I could not retrieve the cited publications. The exact equation-number comparisons to Favata, Allen, Addazi–Bianchi–Veneziano, Alessio–Di Vecchia–Heissenberg and the others remain unverified. All cited bibliography keys appear to resolve internally.
- I could not establish literature priority for the entropy representation, tensor-power expansion or classification theorem. The authors' statement that they have not found these results elsewhere is insufficient to establish novelty.
- No list of forbidden brand strings was supplied. I could inspect literal terminology and visible software references only.
- No experimental measurements, detector model, high-frequency completion, nonlinear gravitational calculation or independent derivation of the coupling were supplied. The physical validity of the all-scale premise and the feasibility of the proposed light-return histories remain open.
