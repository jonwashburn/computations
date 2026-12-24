# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The principal mathematical results are sound within the stated models. I find no P0 error in the open-line solution, the single-mirror law, the uniform weak-coupling comparison, or the sharp-delay criterion. The most important limitation is the gap between the calculated hydrogen matrix elements and the existence of a physical host satisfying all the required matching, mode, and lifetime assumptions simultaneously. The manuscript acknowledges much of this distinction, although the abstract and some concluding language deserve tightening. The numerical companion is substantial and useful, with several verification gaps and an incomplete reproduction package in the supplied material.

## 2. Claims

I inspected all thirteen supplied source files, including the extracted PDF text, the complete numerical fixture, both test files, and the reproduction and comparison scripts. References below use the theorem and equation numbers visible in the PDF extraction.

The classifications concern mathematical support in the manuscript. Agreement with the companion is assessed by source inspection and independent calculations. I did not execute the programs.

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | A fixed, matched, three-level, one-excitation system with a protected intermediate level is an admissible physical starting point. | ASSUMED | §§2, 5, 9 | Explicitly admitted. Fixed supports, restricted photon bands and polarization, absence of counter-rotating terms, matched contacts, and suppression of other decay channels are substantial premises. Their joint physical realization is unestablished. |
| C2 | The open line has the exact Bessel propagator, the specified initial transfer signs, a persistent \(1/4\) probability floor after the stated delay, and limiting storage probability \(1/2\) at either atom. | PROVED | Theorem 1, Lemma 2, Eqs. (1)–(5) | Complete for integer \(N\ge1\), \(D=N+1\), \(J>0\), \(0<\Delta<E\), unit links throughout the infinite line, and the initial state \(\lvert0\rangle\). Positive-frequency interpretation additionally uses \(2J<E-\Delta\). The initial signs require \(0<Jt\le1/2\). Matching supplies the uniform chain structure but does not assume the resulting probability bounds. |
| C3 | A single weakened red-arm link determines the final share independently of its position and the separation. Amplitudes at fixed positions beyond it are independent of its placement. | PROVED | Theorem 3, Eqs. (6)–(16) | Complete under C2's preparation and geometry, with exactly one defect of strength \(0\le\kappa\le1\), at \(m\ge D\) in B's arm or \(m\le-1\) in A's arm. The other links remain matched. The mirror parameter has a specific spectral meaning. No general result for arbitrary reflectors or multiple defects follows. |
| C4 | Finite closed devices recur, and sufficiently long finite arms approximate the open line over bounded intervals with the stated factorial error. | PROVED | Proposition 4 | Part 1 requires a fixed self-adjoint Hamiltonian on a finite-dimensional Hilbert space, with bounded readings of norm at most one for the expectation estimate. Part 2 requires C2's open-line preparation, nonnegative time, and truncation after \(M\) red cells on each side. The comparison is with the restricted infinite state. |
| C5 | Allowing every mode to drive both transitions preserves the matched evolution uniformly for all time at sufficiently small coupling. The stated probability, energy, and fixed-cut consequences follow. Uniformity over all cuts can fail. | PROVED | Theorem 5, Corollary 6, Eqs. (17)–(28) | Complete for fixed \(N,E,\Delta\), real continuous \(r_{cd}\) on a fixed detuning interval about zero, \(r_{cc}(0)=1\), bounded ratios, \(2J\le y_0\), and the stated one-excitation Hamiltonian from \(\lvert A;0\rangle\). Arms are open or contain one fixed mirror with \(\kappa<1\). The \(1/8\) floor and initial signs concern open arms. Sign convergence fixes the scaled time and cut. The moving-cut counterexample uses the particular quadratic contact of Eq. (28). |
| C6 | Small nonresonant couplings can produce a bound state above the matched band and prevent exact emptying of B's upper level. | ARGUED | §5.1, “A small bound part,” Eq. (21) | The eigenvalue construction is convincing and independently checkable for \(N=1\), open arms, constant \(r_{00}=r_{11}=1\), \(0<r_{01}<r_{10}\), and sufficiently large \(\Delta/J\). The inference about the persistent transition amplitude and its long-time average omits a short spectral argument. I supply it below. |
| C7 | In the sharp-delay model, positive limiting B storage together with upper-level emptying is equivalent to an open B red exit. The quantitative floor and resonant sealed-exit conclusions hold. | PROVED | Theorem 7, Eqs. (29)–(34) | Complete for \(P,R>0\), \(2P+R\le1\), real \(\theta\) with \(\sin\theta\ne0\), positive integer delays \(D,\ell_i\), unit-modulus phases, \(0\le\beta_i\le1\), empty histories, and initial upper amplitudes \((1,0)\). Part 3 additionally requires \(Q>0\) or \(\beta_A<1\). The sealed standing-state example correctly explains why the emptying requirement matters. |
| C8 | Both specified hydrogen transitions have nonzero axial standing-wave currents throughout the claimed parameter rectangle. | PROVED | Proposition 8, Eqs. (35), (37), (38) | Valid for a fixed Coulomb center, the displayed Dirac states and projections, the specified circular polarization and local cosine profile, \(0<\alpha\le0.01\), \(0<k\le0.01\). Both normalization and angular factors check out. The positivity proof is independent of the numerical quadrature. |
| C9 | The currents yield the quoted physical hydrogen contact ratios and the small-\(\alpha\) branching ratio. | IDENTIFIED | §7, Eqs. (36), (39), Table 5 | The mathematical limits and the arithmetic are correct. The contact identification assumes the stated mode normalization, dispersion, and effective volumes. The free-space branching calculation imports the dipole emission law. Tests would measure frequency-resolved couplings to both transitions and the partial spontaneous-emission rates. |
| C10 | A constant independent decay rate of the intermediate level gives the lower bound \(p^B_{2s}\ge1/4-\Gamma t\) and a finite guaranteed observation window. | PROVED | §7, Eq. (40) | Valid for the matched open line with independent, orthogonal, irreversible loss channels at rate \(\Gamma\ge0\), with no return. The finite upper endpoint requires \(\Gamma>0\). A nonempty closed interval requires \(J\ge16(N+2)\Gamma\). This is a separate loss model from Theorem 5. |
| C11 | Electron antisymmetrization leaves the specified site observables and evolution unchanged. | PROVED | Proposition 9 | Complete for orthogonal site spaces with one electron per site, bounded self-adjoint site-preserving one-electron-plus-field operators, a common field Hamiltonian, and bounded site-preserving observables. The result does not address orbital overlap or tunneling. |
| C12 | The numerical companion independently verifies the reported calculations and their correspondence with the paper. | ARGUED | Reproducibility subsection, README, companion source and tests | Substantial supporting evidence. The printed numerical tables agree with the supplied fixtures at their displayed precision. Independence and reproducibility are more limited than some descriptions suggest. The mandatory reproduction manifest is missing from the supplied package. |

## 3. Problems

### P1 — Physical realization of the mode and matching assumptions remains unresolved

**Location:** `main.tex`, abstract, §§2, 5, 7, 9, particularly Eq. (36).

The abstract says:

> “In hydrogen, standing waves along the axis with one fixed circular polarization and an antinode at each atom drive both transitions at either color.”

Proposition 8 establishes:

> “For every \(0<\alpha\le1/100\) and \(0<k\le1/100\), both \(C_0(k)\) and \(C_1(k)\) are strictly positive.”

This is a local current calculation. It does not establish a mode family satisfying the simultaneous spatial, spectral, and matching assumptions of the transfer Hamiltonian.

For example, if the intended profile is a single global standing wave with antinodes at two sites separated by physical distance \(L\), then \(kL\in\pi\mathbb Z\). A continuum of distinct wave numbers cannot all satisfy this condition at the same two positions. Locally engineered resonator fields could evade that particular restriction, but their construction and normalization require a separate argument.

The paper correctly admits that matching is a condition on the host. It should also distinguish explicitly between a local cosine approximation to each relevant contact field and a global standing-wave eigenmode.

**Fix:** State in the abstract that hydrogen supplies the nonzero *local transition matrix elements* required by the assumed host. Specify which mode profiles are local and which extend between the atoms. A claim of realizability would require an explicit electromagnetic construction or measurements of the resulting contact matrix.

### P1 — The bound-state argument needs the spectral step connecting existence to persistent transfer

**Location:** `main.tex`, §5.1, following Eq. (21). Also `model/engine.py`, `bound_part`.

The manuscript moves from existence of a symmetric eigenstate to the assertion:

> “B's \(3p\) amplitude contains a term that never decays.”

An eigenvector with nonzero overlap at both sites is generally insufficient by itself. Other vectors in the same eigenspace can cancel the corresponding off-diagonal spectral projection. The long-time average also involves projections onto entire eigenspaces.

Here the missing argument can be supplied. In the antisymmetric reflection sector the corresponding diagonal entries are

\[
a_-=a+\frac2w,\qquad
b_-=b+\frac{2r_{01}^2}{w-2L}.
\]

The off-diagonal entry changes sign. For sufficiently large \(L=\Delta/J\), uniformly on \(2<w\le3\),

\[
a_-=w-g(w)+O(L^{-1})>0,\qquad b_-=-L+O(1)<0.
\]

Thus the antisymmetric determinant is strictly negative. The symmetric kernel is one-dimensional because its second diagonal entry is nonzero. The bound eigenvalue therefore has the required nonzero spectral projection between the prepared state and B's upper sector.

For a normalized eigenvector with upper amplitude ratio \(v\) and weight \(W\) on \(\lvert A;0\rangle\), its contribution to the time-averaged B upper probability is indeed

\[
W^2(1+v^2).
\]

The fixture gives \(W=0.00509587870086\) and \(v=0.00270950938018\), yielding approximately \(2.5968\times10^{-5}\).

**Fix:** Include the opposite-parity calculation and the spectral time-average identity. State the nondegeneracy check for the numerical parameter choice as well. The conclusion survives this repair.

### P1 — The supplied package cannot perform its advertised complete reproduction

**Location:** `README.md`, “Run it,” `reproduce.py`, `read_package` and `verify`, `MANIFEST.txt`.

The README says:

> “The program verifies the files against [SHA256SUMS](SHA256SUMS), copies the sources, computes every number again ...”

`reproduce.py` unconditionally requires a file named `SHA256SUMS`. No such file appears in the supplied sources.

The supplied `MANIFEST.txt` is a different artifact with a different format and inventory. The reproduction script would also reject it as an unexpected package file if placed in the package root.

The README's `referee` directory is likewise unavailable in the supplied material, although that directory is optional to the script.

**Fix:** Supply the actual `SHA256SUMS` and the intended package tree, or provide a reproduction mode designed for the supplied source inventory. This finding concerns the material in this review. I cannot establish whether the external repository has the missing file.

### P1 — The verification documentation overstates independence and coverage

**Location:** `README.md`, `model/TESTS.txt`, `check_paper.py`, `model/fixtures.py`, `tests/test_engine.py`.

The README describes the computations as proceeding:

> “by routes that do not use the closed forms they are compared with.”

There are genuine independent comparisons, particularly the finite-chain Taylor integrator against the exact mirror solution. Several other checks have narrower scope.

- `line_rows()` and `curves()` both use `Line`, which implements the manuscript's exact amplitudes. The plots are compared against those same computed amplitudes.
- The direct amplitude comparison in `test_closed_form_against_integration` involves four selected configurations. It does not independently regenerate every plotted point or every open-line table row.
- The formula test named `delay` sums `A3p + blue + B3p`. The quantity bounded in the proof is \(b_D=p^A_{3p}+2(\text{blue}+p^B_{3p})\). The test checks a weaker inequality.
- `pulse_tail()` integrates the already asserted envelope constant and samples the actual pulse over a finite interval. It does not independently establish the infinite-tail estimate.
- The two hydrogen integrations share the radial functions, their normalization, and the angular reduction. The detailed README table candidly acknowledges this.

These are coverage limitations. They do not invalidate the mathematical proofs.

**Fix:** Describe precisely which outputs receive independent numerical evaluation. Correct the `delay` check to include both factors of two, add direct comparisons at the published open-line times, and test an independently evaluated angular integral and normalization.

### P1 — Some numerical guarantees exceed what the retained diagnostics establish

**Location:** `model/engine.py`, `FullHost.distance`, `model/fixtures.py`, `full_row` and `full_mirror`, `check_paper.py`, `tests/test_guards.py`.

The distance routine states:

> “In every use here it is negligible, and the callers check the weight near both ends of the arms.”

`full_row` checks the boundary weight at \(x=40\). It does not check it at every sampled time. `full_mirror` performs no comparable boundary check. Some other callers likewise lack such a check.

The reported energy drift is accumulated before rounding, whereas `fixtures.json` retains only twelve significant digits. For example, its stored total \(1.18518518519\) differs from \(32/27\) by about \(4.8\times10^{-12}\). This is consistent with rounding and does not contradict the claimed smaller internal drift, but the rounded totals cannot independently certify that drift.

The resonant-seal result below \(10^{-30}\) is a probability at an amplitude scale close to floating-point roundoff. The supplied data show that the specified implementation reaches this value. No higher-precision or numerical error analysis establishes the same finite-step ceiling for the exact recurrence.

**Fix:** Record maximum boundary weight over the entire sample set, retain sufficient digits for verification of the drift, and check the resonant example with higher precision or an independently bounded recurrence. Otherwise label the tiny residual explicitly as a floating-point result.

### P1 — The generality of the numerical delay-floor routine is restricted by floating-point evaluation

**Location:** `model/engine.py`, `circuit_floor`.

Theorem 7 allows every nonzero \(s=\sin\theta\). The routine rejects \(\lvert\sin\theta\rvert\le10^{-12}\), and small permitted angles can still lose the strictly positive factor \(1-\tau_A\) by cancellation.

For example, with \(\theta=10^{-9}\), \(\beta_A=1\), and \(\ell_A=1\), the exact expression has

\[
1-\tau_A=1-\cos\theta\approx5\times10^{-19}>0.
\]

Ordinary binary floating-point evaluation of \(\cos\theta\) at this scale rounds to one, producing a computed floor of zero.

The mathematical proof remains valid.

**Fix:** Document the numerical domain and use stable evaluation of \(1-\beta_A|\cos\theta|^{\ell_A}\), including a small-angle formulation and a stable power-difference calculation. Add tests near the singular contact limits.

### P2 — The final design language needs its model restriction maintained

**Location:** `main.tex`, §9, final paragraph, `README.md`, “How much room there is.”

The concluding sentence says:

> “The receiver's lasting share is set by how much of its red light gets away.”

For the delay network, the *integrated escaped red probability* does equal the eventual storage when B is open. The fraction escaping at each encounter does not alone determine that integrated probability. The supplied fixtures demonstrate this directly. With \(\beta_B=0\), the `open` and `a_sealed` examples give respectively \(0.0325398\) and \(0.0417829\).

The README's claim about two mirrors is supported by a test at \(x=70\) on a finite chain. That test demonstrates position dependence at the sampled time. It does not demonstrate position dependence of the infinite-time limit.

**Fix:** Keep the exact fractional law explicitly attached to the one-defect matched line. Describe the two-defect result as numerical finite-time evidence unless an asymptotic calculation is added.

### P2 — A few physical and provenance statements need refinement

**Location:** `main.tex`, §§1, 7, 9 and Table 5, `README.md`, `check_paper.py`.

- “A finite closed device does not settle at all” is too broad. A stationary reading can remain constant. Recurrence excludes convergence to a changed value for a reading that returns near its initial value.
- The intermediate level's lifetime window has upper endpoint \(1/(8\Gamma)\). Its guaranteed duration, when positive, is \(1/(8\Gamma)-2(N+2)/J\). The assertion that suppression lengthens the window “in proportion” is exact for the endpoint under scaling of the total decay rate.
- The electron mass \(1/\alpha\) in the chosen units is a consequence of the unit convention. Its `[Assumed]` mark would be better attached to the fixed-center relativistic model.
- Table 5's recoil-adjusted calculation also uses the proton-to-electron mass ratio and the energy-wavelength conversion constant. Both appear in the companion, while the caption's explicit input list gives only the inverse coupling and electron rest energy.
- The comparison script counts provenance marks globally. It does not verify that each mark is attached to the appropriate quantity. Its literature values are supplied as constants or permitted decimal strings.

**Fix:** Revise the wording, complete the input list, and distinguish externally quoted quantities from computed quantities in the comparison report.

### P2 — Editorial and project-specific remnants

**Location:** `main.tex` preamble and introduction, `README.md`, `model/fixtures.py`.

The optional `recognitionphysics-paper` style and `Recognition...` macros remain in the source, together with a fallback. The introductory reference to a separate exchange-physics program contributes no necessary premise to the proofs. The README explicitly mentions an “independent automated referee,” and the fixture generator refers to a “paper and page” without identifying the page.

I found no Lean or proof-assistant remnants, explicit model-generation instructions, or unresolved internal citation keys. No list of forbidden brand strings was supplied, so I cannot classify the institutional or software names as forbidden.

**Fix:** Remove publication-workflow language from the scientific companion where it has no reproducibility function. Keep the optional style dependency clearly documented.

## 4. What is solid

### 4.1 Independent reconstruction of the open-line result

Starting from Eq. (1), write

\[
\psi(t)=e^{-iEt}\sum_n u_n(Jt)|n\rangle.
\]

The coefficient of \(\lvert n\rangle\) in the hopping term is

\[
iJc_{n-1}u_{n-1}-iJc_nu_{n+1}.
\]

After cancelling the common central energy and dividing by \(iJ\),

\[
u_n'=c_{n-1}u_{n-1}-c_nu_{n+1}.
\]

For unit links, the Bessel derivative identity gives exactly

\[
\frac{d}{dx}\mathcal J_n(2x)
=\mathcal J_{n-1}(2x)-\mathcal J_{n+1}(2x).
\]

The argument \(2x\) supplies the required factor of two. The initial state and normalization follow from Eq. (3).

The probability current is

\[
F_n=2u_nu_{n+1},\qquad
(u_n^2)'=F_{n-1}-F_n.
\]

Consequently \(Q_n'=F_n\). At A, \(u_{-1}=-u_1\), so

\[
(p^A_{3p})'=-2F_0,\qquad
(p^A_{2s})'=F_0,\qquad
E_A'=-(2E-\Delta)F_0.
\]

At B,

\[
E_B'=E(F_{D-1}-F_D)+\Delta F_D.
\]

The alternating-series bounds in Eq. (5) imply positive amplitudes for all nonnegative orders in the specified early interval. The ratio bound on \(u_{D+1}/u_{D-1}\) is strictly below one for \(D\ge2\). All five initial signs follow. Restoring physical time multiplies the derivatives by \(J>0\).

I also reconstructed Lemma 2. With

\[
q_n=u_{n+1}^2-u_nu_{n+2},
\]

the two Bessel recurrences give

\[
x(q_n-q_{n+1})=u_{n+1}u_{n+2}.
\]

For \(b_n=u_0^2+2\sum_{k=1}^n u_k^2\), define

\[
f_n=xq_n+\frac{b_n+b_{n+1}}4.
\]

Then

\[
f_{n+1}-f_n
=\frac12(u_{n+1}-u_{n+2})^2\ge0.
\]

Since \(f_n\to1/2\), one obtains \(xq_n\le1/2\). Eliminating \(u_{n+2}\) gives

\[
q_n
=u_n^2+u_{n+1}^2-\frac{n+1}{x}u_nu_{n+1}
\ge\frac12(u_n^2+u_{n+1}^2)
\]

when \(x\ge n+1\).

Therefore

\[
b_D=\sum_{n=0}^{D-1}(u_n^2+u_{n+1}^2)+u_D^2
\le\frac{D+1}{x}.
\]

For \(x\ge2(D+1)\),

\[
p^B_{2s}=\frac{1-b_D}{2}\ge\frac14.
\]

For fixed \(D\), \(b_D\to0\), proving the limiting half share.

**Finding:** Every sign, factor, index, and limiting step holds. The result concerns the infinite matched line and the specified initial state.

### 4.2 Independent reconstruction of the mirror law

I checked the amplitudes by a Laplace-transform route separate from the manuscript's time-domain verification.

Let

\[
U_n(s)=\int_0^\infty e^{-sx}u_n(x)\,dx,\qquad
z=\frac{\sqrt{s^2+4}-s}{2},\qquad s>0.
\]

Then \(0<z<1\) and \(s=z^{-1}-z\). The transformed equation is

\[
sU_n-\delta_{n0}=c_{n-1}U_{n-1}-c_nU_{n+1}.
\]

For a defect at \(m\ge D\), the decaying solution to its right satisfies

\[
U_{m+j}=\kappa z^jU_m,\qquad j\ge1.
\]

On the left, the solution is the free Green function plus a reflected homogeneous solution. Put

\[
C=\frac{z}{1+z^2},\qquad q=\kappa^2.
\]

For \(0\le n\le m\),

\[
U_n=Cz^n+A(-z)^{m-n}.
\]

The equation at \(m\) requires

\[
(s+qz)(Cz^m+A)=Cz^{m-1}-zA.
\]

Solving,

\[
A=Cz^m\frac{(1-q)z^2}{1+qz^2},\qquad
U_m=\frac{z^{m+1}}{1+qz^2}.
\]

Hence

\[
U_n=\frac{\kappa z^{n+1}}{1+qz^2},\qquad n>m.
\]

This directly proves the independence from the mirror position for a fixed position beyond it. Since the Laplace transform of the manuscript's \(g_k\) is \(z^k\), expansion of the denominator recovers Eq. (11), including the alternating sign and the power \(\kappa^2\).

For the limiting probability, the auxiliary evolution obeys

\[
v_1'=-(1+q)v_2,\qquad
v_k'=v_{k-1}-v_{k+1}\quad(k\ge2).
\]

Thus

\[
\frac{d}{dx}\left[v_1^2+(1+q)\sum_{k\ge2}v_k^2\right]=0.
\]

The boundary contribution \(2(1+q)v_1v_2\) from the sum cancels the derivative of \(v_1^2\). The initial conserved value is one.

The probability beyond the mirror is consequently

\[
Q_m=\frac{q}{1+q}(1-v_1^2)-q\sum_{k=2}^{m+1}v_k^2.
\]

The manuscript's dominated-convergence argument applies for \(q<1\). The uniform-chain endpoint \(q=1\) is supplied separately by Theorem 1. All finitely many intervening sites empty, yielding

\[
\lim p^B_{2s}=\frac{q}{1+q}.
\]

The reflected spectral average also checks:

\[
\frac1\pi\int_0^\pi
\frac{(1-q)^2}{(1-q)^2+4q\sin^2k}\,dk
=\frac{1-q}{1+q}.
\]

It follows that \(q/(1+q)=(1-\rho)/2\). Reflection gives the complementary A-mirror result.

**Finding:** The single-defect law is correct, including both endpoint cases. The reflected fraction is the uniform-wave-number average defined in the paper. It is generally different from monochromatic reflected intensity.

### 4.3 Uniform weak-coupling control

This is the strongest technical contribution in the manuscript.

The full generator is bounded. The Gram-matrix channel counting gives the quoted emission norm bounds. The central-energy change of a wrong emission has sign \((d-c)\Delta\), so multiplying by \(1/((c-d)\Delta)\) gives

\[
[Z,R]=-(X_{\rm wr}+X_{\rm wr}^\dagger).
\]

The early-time estimate then follows with the correct coefficient

\[
(6+\tfrac52 b)\,2b=12b+5b^2.
\]

The late-time comparison is essential. An early-time perturbative estimate that grows linearly in time would not prove Theorem 5.

The inverse contact multiplier \(F\) cancels matched absorption exactly on \(\Sigma\). The photon sector contributes zero to the residual because of the specified arm separation and lower-level configurations. The remaining emission residual has the stated \(O(J)\) bound.

For the open line the four-step difference identity is correct. Its sum yields

\[
|u_n-u_{n+4j}|
\le(2nj+4j^2)x^{-3/2}.
\]

The resulting residual is integrable, and the tail coefficient \(16bL(D+2L)x_1^{-1/2}\) is correct. Choosing \(L\), then \(x_1\), then \(J_*\) closes the proof without an exchange of uncontrolled limits.

The moving-cut construction also checks. Its contact perturbation produces the negative term \(-\epsilon u_2''\) after two integrations by parts. The normalized leading correction is \(-n(n-1)/K^2\). The remainder estimate is sufficient at both \(K\) and \(K+1\).

The practical weakness of the constants is real. For example, taking \(\varepsilon=1/16\), \(N=4\), and the constant hydrogen ratios in Table 4, the manuscript's conservative choice requires \(L\ge16384\) in the averaging construction. Its displayed tail and early bounds then call for \(J/\Delta\) of order \(10^{-27}\) or smaller. This is a sufficient proof scale, with no claim that it is necessary.

**Finding:** The uniform theorem is mathematically sound. It provides no demonstrated practical coupling threshold and does not combine automatically with the independent decay-window calculation.

### 4.4 Sharp-delay criterion

I verified the local norm balance by decomposing the incoming channel vector into its unit bright direction and the orthogonal complement. The bright coordinate changes from \(j\) to \(j+z=se+cj\). Together with \(e'=ce-sj\), this is an orthogonal rotation extended to complex amplitudes.

At first arrival,

\[
a_B=p\xi s,\qquad
e_B'=-Ps^2\xi,\qquad
y_B=r(c-1)P\xi s.
\]

The two first-arrival probabilities therefore have exactly the stated powers of \(P\), \(R\), and \(s\).

For the floor, the weighted identity

\[
s(z+j)=e-ce'
\]

telescopes because \(|c|<1\). The return path to A contributes \(c^{2D}\), as required by the two traversals. Eliminating \(Y_A\) gives

\[
(G_AG_B-X^2c^{2D}\pi_A\pi_B)Y_B=-rX\pi_A.
\]

The numerator is bounded below by \(rP(1-\tau_A)\). The denominator is bounded above by \((1+P^2)(1+\tau_A)(1+\tau_B)\). Squaring and multiplying by the escaped fraction gives Eq. (33).

For the resonant sealed case, the alternating-variable conserved quantity has the correct sign. Its limiting coefficient is

\[
(1-c)R+(1+c)\ell>0.
\]

This excludes persistent excitation of the otherwise lossless B-local oscillation from the given empty initial history.

The fully sealed example also checks. Its squared norm is \(5/4\), its projection coefficient is \(2/5\), and its surviving B probabilities are \(1/25\) and \(1/50\).

**Finding:** The equivalence in Theorem 7 holds with its explicit definition of settling. The theorem allows arbitrary return phases and strengths within the specified discrete contact model.

### 4.5 Hydrogen currents and normalization

The surviving spin product has factor

\[
\sqrt2\sqrt{\frac23}=\frac2{\sqrt3}.
\]

The angular weight integrates to one at zero wave number, and its quadratic lower bound has coefficient

\[
\frac34\int_0^1(v^2-v^4)\,dv=\frac1{10}.
\]

The radial moment identities follow by direct integration. The decimal inequalities used to establish positivity have adequate margin. In particular, the lower bound for the \(2s\) integral remains strictly above \(4.7\).

I independently recovered the nonrelativistic limits. As \(\alpha\to0\), with \(k=O(\alpha)\), the three radial normalization integrals approach

\[
\mathcal N_{1s}=\frac14,\qquad
\mathcal N_{2s}=32,\qquad
\mathcal N_{3p}=\frac{19683}{2}.
\]

The magnitudes of the two unnormalized surviving integrals divided by \(\alpha\) approach

\[
I_0=\frac{729}{128},\qquad I_1=\frac{186624}{3125}.
\]

For example,

\[
I_1=\int_0^\infty r^3e^{-5r/6}(24-10r+r^2)\,dr.
\]

Combining these with the squared angular factor \(4/3\) gives

\[
\frac{C_0^2}{\alpha^2}\longrightarrow\frac9{512},
\qquad
\frac{C_1^2}{\alpha^2}\longrightarrow
\frac{147456}{9765625}.
\]

The frequency ratio \(5/32\) then gives

\[
\frac5{32}\frac{147456}{9765625}\frac{512}{9}
=\frac{2^{18}}{5^9}
=0.134217728.
\]

**Finding:** All normalization factors and the branching-ratio arithmetic hold. The physical interpretation of the last expression depends on the imported free-space dipole rate law.

### 4.6 Numerical and documentary cross-checks

The following comparisons agree with the supplied fixtures.

| Quantity | Fixture or independent evaluation | Printed value |
|---|---:|---:|
| Early B excitation, \(N=4,\ x=0.5\) | \(6.2819603687\times10^{-8}\) | \(6.3\times10^{-8}\) |
| Open-line \(p^B_{2s}\), \(x=12\) | 0.420450830157 | 0.4205 |
| Open-line \(E_B/\Delta\), \(x=12\) | 0.451668502933 | 0.4517 |
| Mirror, \(\rho=1/2,\ x=100\) | 0.250123409929 | 0.2501 |
| Mirror, \(\rho=1/2,\ x=2000\) | 0.250000002364 | 0.2500 |
| Finite-arm error bound | \(2.65687665768\times10^{-13}\) | \(<3\times10^{-13}\) |
| Full model, \(\Delta/J=20\), maximum sampled distance | 0.140939255666 | 0.1409 |
| Full model, \(\Delta/J=160\), minimum sampled storage | 0.420457725384 | 0.4205 |
| Open delay storage | 0.0325398233825 | 0.0325 |
| Open delay floor | \(4/289=0.01384083045\) | 0.0138 |
| Hydrogen \(r_{01}(0)\) | 0.926734228683 | 0.92673 |
| Hydrogen \(r_{10}(0)\) | 1.07898133315 | 1.07898 |
| Decay-window endpoint | 15.190181067 ms | 15.19 ms |
| Required \(J/(N+2)\) at the quoted loss rate | 131.664 per second | 132 per second |

I found no displayed numerical mismatch in Tables 2–5. The energy and exit plot series agree at the points I checked. The extracted PDF preserves the substantive equations, table values, and theorem numbering of the TeX source. Several flattened fractions in the extraction are text-extraction artifacts.

The bounded-operator Duhamel estimate in the loss calculation is correct. The antisymmetrization proof is also complete within its orthogonal-site assumptions.

The manuscript explicitly attributes the Bessel identities, uniform-chain propagator, elementary scattering calculation, Dirac solutions, dipole radiation law, and earlier branching-ratio result. I found no evidence in the supplied material of a standard result being passed off dishonestly as a new discovery. The originality of the remaining results requires a literature comparison.

## 5. Confidence

These probabilities are judgments based on the supplied texts and calculations. For physical assumptions, I distinguish confidence that the premise is stated correctly from confidence in an actual implementation.

| Claim | Probability | Reason |
|---|---:|---|
| C1 — Explicit idealized model premises | 100% | The premises are stated directly. Their simultaneous experimental realization cannot be assigned a defensible probability from this material. |
| C2 — Exact open-line theorem | 99.9% | The propagator, current signs, Bessel bound, and limiting argument independently reproduce. |
| C3 — Single-mirror law | 99.9% | The independent Laplace-transform solution and conserved auxiliary norm agree. |
| C4 — Recurrence and finite-arm bound | 99.9% | Both conclusions follow from elementary compactness and unitary evolution estimates. |
| C5 — Uniform control and fixed-cut qualification | 99% | The two-time-regime proof closes, including the integrable comparison pulse and moving-cut counterexample. |
| C6 — Persistent bound-state contribution | 98% | The reduced matrix is correct and the omitted opposite-parity argument supports the conclusion. |
| C7 — Sharp-delay criterion | 99.5% | The contact balance, weighted transform, resonant invariant, and sealed example all check. |
| C8 — Hydrogen current positivity | 99.5% | The angular reduction, radial enclosures, and independent limiting calculation agree. |
| C9 — Conditional hydrogen coupling and branching identification | 97% | The stated normalization and dipole premises lead to the quoted ratios. Actual host calibration remains open. |
| C10 — Independent-loss observation window | 99.9% | The contraction estimate and numerical conversion are straightforward and correct. |
| C11 — Orthogonal-site antisymmetrization | 99.9% | The isometry and intertwining follow directly from orthogonality and exchange symmetry. |
| C12 — Complete reproducibility and independent verification as supplied | 65% | The source and fixtures show strong internal consistency. The missing required manifest prevents complete reproduction, and several checks share implementations. |

**Overall confidence: 97%.**

This number represents my confidence that the central conditional mathematical conclusions, including the quantitative transfer bounds and the two exact open-escape criteria, survive independent detailed scrutiny without a substantive change to their theorem statements. It excludes claims of experimental feasibility, priority, and successful execution of the supplied reproduction package.

## 6. What would change my mind

### Toward stronger acceptance

- A complete, executable reproduction package with its required manifest, accompanied by an independent rerun that recovers the tables, plots, and tests.
- The short spectral-projection argument completing the bound-state discussion.
- Independent finite-chain checks at the published tabulation times, with truncation and numerical errors recorded throughout each comparison interval.
- A higher-precision check of the resonant sealed-output example.
- An explicit electromagnetic host construction demonstrating the required local polarization and profiles, effective volumes, contact strengths, and suppression of competing decay channels.
- A quantitative overlap between a sufficient weak-coupling regime and an experimentally relevant lifetime window.

The last two would materially strengthen the engineering interpretation.

### Toward rejection

- A counterexample to the late-time intertwining estimate under the stated continuous-contact hypotheses.
- A nonzero residual absorption channel from the matched photon subspace that invalidates Eq. (25).
- A genuine single-defect counterexample to the limiting law with all other links exactly matched.
- A delay-network trajectory satisfying Theorem 7's hypotheses with an open B exit and vanishing limiting storage, or a sealed B exit with both upper-level emptying and positive limiting storage.
- A failure of the displayed radial functions to satisfy Eq. (35), or a missing angular contribution that changes the calculated hydrogen currents.
- Reproduction showing a numerical discrepancy at the displayed precision that persists under controlled refinement.

Evidence that the idealized host cannot be constructed would substantially lower the engineering verdict while leaving the conditional mathematical results intact.

## 7. Not checked

- **Execution.** I could not run Python, the comparison script, or either test suite. A runnable environment and the missing package manifest would be needed for complete reproduction.
- **File integrity.** I could not independently calculate the supplied SHA-256 digests or establish the byte identity of the source files.
- **Every plotted coordinate.** I inspected the six series and checked selected values against the fixture. I did not independently regenerate and compare all 966 coordinates.
- **Numerical precision guarantees.** I could not determine actual platform-dependent roundoff, Chebyshev truncation error across every run, or the exact finite-step resonant residual.
- **Published references.** The internal citation keys and bibliography are consistent. DOI resolution, bibliographic details, specific cited equation numbers, and the quoted experimental constants and decay rates require access to the cited sources.
- **Scientific priority.** Establishing which of the transfer, scattering, comparison, and delay-network results are new requires an external literature search.
- **Physical feasibility.** No electromagnetic mode solution, fabricated host, calibrated coupling measurements, or measured lifetime under the proposed confinement conditions was supplied.
- **Editorial restrictions.** No external forbidden-string specification, optional house style, or linked referee archive was supplied. Their contents and compliance could not be verified.
