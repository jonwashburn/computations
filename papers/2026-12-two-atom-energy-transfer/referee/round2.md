# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes substantial exact results for two explicitly defined models, including the matched-line transfer law, the single-mirror law, the uniform weak-coupling approximation and the sharp-delay escape criterion. The most important limitation is that the exact settling criterion does not extend to the full Hamiltonian of Section 5. I find an admissible example with both red arms open and both transitions active in which a bound state prevents the receiver's upper level from emptying. Theorem 5 survives this example, as its actual conclusion allows small persistent components. The hydrogen calculation supports a specified polarization and mode geometry, and the numerical companion is useful for model development, subject to a significant defect in its treatment of source-side mirrors.

## 2. Claims

I read all twelve supplied source blocks, including the manifest, manuscript, extracted PDF text, documentation, numerical fixtures, implementation and tests. The computational assessments below are based on source inspection and independent mathematical calculations. I did not execute the programs.

For claims concerning the matched line, the common hypotheses are \(0<\Delta<E\), \(J>0\), integer \(N\ge1\), \(D=N+1\), the configuration space of Table 1, Hamiltonian (1), and initial state \(\ket0\). The physical model additionally imposes \(2J<E-\Delta\). The last inequality is unnecessary for the mathematical line evolution.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | A supported three-level atom can be modeled with matched contacts, two photon bands, excitation-conserving interactions and a protected intermediate level. | ASSUMED | §§2, 5, 7, 9 | Explicitly admitted. These assumptions create the isolated transfer channels and remove intrinsic losses. No physical realization is established. |
| 2 | The uniform open line has Bessel amplitudes, positive initial transfer, a persistent \(1/4\) floor after \(Jt=2(N+2)\), and limiting storage probability \(1/2\). | PROVED | Theorem 1, Lemma 2, §3 | Requires every \(c_n=1\), unlimited arms and the common hypotheses. The initial derivative signs require \(0<Jt\le1/2\). The proof is sound. |
| 3 | A single weakened link determines the limiting share through \(\kappa^2/(1+\kappa^2)\), independently of its position. Reflecting the geometry gives the complementary share. | PROVED | Theorem 3, §4 | Requires exactly one modified link, \(0\le\kappa\le1\), in either red arm, with every other link matched. For B the link index satisfies \(m\ge D\). The transmitted amplitude is position-independent where the observation position remains beyond the mirror. |
| 4 | Finite-dimensional unitary devices recur, and finite arms approximate the open line with an explicit norm error. | PROVED | Proposition 4, §4 | Recurrence requires a fixed finite-dimensional self-adjoint Hamiltonian. The error bound requires the uniform open line truncated after \(M\) red cells on each side and \(t\ge0\). Both arguments hold. |
| 5 | Including both transitions in each band gives uniform-in-time convergence to the matched evolution as \(J\to0\). | PROVED | Theorem 5, Corollary 6, §5 | Fix \(N,E,\Delta\), real continuous \(r_{cd}\) on a neighborhood of zero, \(r_{cc}(0)=1\), bounded by \(b\), and the open geometry or one fixed mirror with \(0\le\kappa<1\). Use (17)–(18) and initial \(\ket{A;0}\). The proof holds. The code implements only the B-side mirror version of the full host correctly. |
| 6 | In the sharp-delay model, an open B exit is equivalent to the upper level emptying while storage has a positive limit. | PROVED | Theorem 7, §6 | Requires the precise rotation and propagation rules (27)–(30), \(P,R>0\), \(2P+R\le1\), \(s=\sin\theta\ne0\), positive integer delays, unit-modulus phases, \(0\le\beta_i\le1\), empty initial paths and the stated atomic preparation. The stronger sealed-drain conclusion additionally requires \(Q>0\) or \(\beta_A<1\). Sound. |
| 7 | The particular sealed delay network retains probabilities \(1/25\) and \(1/50\) at B. | ARGUED | §6, “Without any outlet” | The standing vector and its projection are calculated correctly for \(s=1\). The manuscript omits the argument excluding other persistent contributions at B. I supply it below. |
| 8 | Both specified hydrogen current matrix elements are continuous and strictly positive throughout the stated parameter rectangle. | PROVED | Proposition 8, §7 | Requires the fixed Coulomb center, specified Dirac states and projections, \(\hat\epsilon=(\hat x+i\hat y)/\sqrt2\), the centered \(\cos kz\) profile, and \(0<\alpha,k\le0.01\) in the stated units. The proof and rational bounds hold. |
| 9 | Every axial circularly polarized hydrogen mode near either line drives both transitions. | ARGUED | Abstract, §1 | False without the polarization and spatial-profile qualification. Proposition 8 proves a narrower claim. |
| 10 | The calculated hydrogen currents determine the relative contact couplings of an engineered host. | IDENTIFIED | Equation (34), §7 | Conditional on the assumed dispersion, field normalization, effective volume and matching. Test by measuring frequency-resolved coupling strengths for both transitions in the same fabricated modes. |
| 11 | Independent decay of \(2s\) leaves an explicit finite interval of guaranteed transfer. | PROVED | Equation (38), §7 | Conditional on the matched line and the stipulated irreversible loss evolution \(H_0-i\Gamma\Pi/2\), with \(\Gamma\ge0\). The lower bound follows. Its quoted numerical endpoint needs more careful rounding. |
| 12 | Electron antisymmetrization preserves the stated site readings and evolution. | PROVED | Proposition 9, §8 | Requires orthogonal one-electron site spaces, exactly one electron per site, bounded self-adjoint site-preserving one-electron and photon operators, symmetric dynamics and bounded site-preserving observables. Correct within these restrictions. |

The identification of a configuration probability with retained atomic energy also requires the assigned atomic level energies and projectors in (2). A direct experimental test would measure the two atomic populations and outgoing red radiation without conditioning the atomic sample on successful photon detection.

## 3. Problems

### P0 — The abstract makes a false universal polarization claim

**Location:** `main.tex`, abstract and Section 1. Also present in the extracted PDF.

The abstract states:

> In hydrogen every axial, circularly polarized mode near either line drives both transitions.

The proved result uses

> circular polarization \(\hat\epsilon=(\hat x+\mathrm{i}\hat y)/\sqrt2\), in a standing wave \(\cos kz\) about the atom.

Section 7 explicitly acknowledges:

> The proposition does not speak about other polarizations or about an atom at a node of the wave.

The opposite circular polarization changes the spin operator in the calculation from \(\sigma_-\) to \(\sigma_+\). The displayed large-component contribution then vanishes. The axial angular-momentum selection rule also excludes the required transition for that opposite handedness.

There is an independent spatial counterexample. Replacing the centered cosine profile with \(\sin kz\) gives an odd angular integrand in the surviving contribution, and its integral vanishes.

**Fix:** Qualify the abstract and introduction with the selected handedness, magnetic sublevels and nonvanishing even standing-wave component. Retain Proposition 8 as written.

### P0 — The full-host implementation silently ignores mirrors in A's arm

**Location:** `model/engine.py`, `FullHost._hop` and `FullHost._edge`. Compare with equations (17)–(18) and Theorem 5 in `main.tex`.

The manuscript specifies

\[
e_{A,1}=-iJc_{-1}\ket{-1}.
\]

A sealed source contact therefore requires \(e_{A,1}=0\).

The implementation uses

```python
weight = self.kappa if (atom == "B" and side == 1
                        and self.m == self.D) else 1.0
```

For internal field links it uses

```python
return self.kappa if n == self.m and self.m > self.D else 1.0
```

Consequently, supplying `kappa=0, m=-1` constructs an open A contact. A weakened internal A-arm link is ignored as well. These inputs are accepted without warning.

This is a direct formula-to-code disagreement for a geometry explicitly covered by Theorem 5. The printed Table 4 uses open arms, so this defect does not invalidate that table. The matched-chain integrator separately supports negative link indices correctly.

**Fix:** Apply the link strength at either atomic red contact and at either internal red-arm link. Add full-host tests for \(m=-1\) and \(m<-1\), including recovery of the reflected matched solution when the wrong transitions vanish. At minimum, reject unsupported geometries explicitly.

### P1 — The exact escape criterion needs a sharper boundary around Section 5

**Location:** `main.tex`, Sections 1, 5 and 9.

The introduction states:

> The second atom settles in its lower excited level, with a lasting probability, exactly when its red light has a way out.

Section 5 correctly says:

> At fixed \(J>0\) small persistent oscillations are not excluded, and we do not claim an exact limit of one half.

The distinction is substantive. An admissible full Hamiltonian can have both exits open and a nondecaying upper-level component for arbitrarily small positive coupling. I derive an example in Section 4 of this report.

The exact criterion is established for the matched single-defect line and the specified delay network. Section 5 establishes a uniform approximation and lower bounds. Its hypotheses do not establish exact settling.

**Fix:** State this distinction alongside the introductory criterion and in the conclusion. Explicitly mention the possibility of discrete spectral components in the full host. Theorem 5 itself requires no correction.

### P1 — The standing-state example lacks the spectral argument needed for its limiting probabilities

**Location:** `main.tex`, Section 6, “Without any outlet.”

The manuscript establishes a standing vector, calculates its norm and projection, and then states:

> Nothing else remains at B, so \(\lvert e_B\rvert^2\to1/25\) and \(S_B\to1/50\).

The implication requires an additional argument. Finding one invariant vector does not exhaust the persistent subspace. In fact, this example has additional unit-modulus eigenvectors.

The claimed B limits survive because the initial state has no projection on the additional persistent mode localized at B. The required calculation is given below.

The heading is also imprecise. Even when \(Q=0\) and both red exits are sealed, the exterior blue outputs \(a_i+pz_i\) remain present. In this example the initial step emits exterior blue probability \(1/4\).

**Fix:** Supply the invariant-subspace calculation, set \(\theta=\pi/2\) explicitly, and describe the example as having sealed red paths and \(Q=0\).

### P1 — The claimed failure of uniformity over cuts is underdemonstrated

**Location:** `main.tex`, paragraph after Corollary 6. `tests/test_engine.py`, class `FarCuts`. `model/TESTS.txt`.

The manuscript claims that for \(N=1\) and \(r_{11}(y)=1+(y/\Delta)^2\), the flow sign can fail at a cut about \(x\Delta/J\) cells beyond B.

The test uses three coupling values, finite arms of length 24 and a Taylor polynomial ending at order 44. `Fraction` makes the polynomial arithmetic exact. The exponential evolution is still truncated, and no remainder bound is supplied.

Furthermore, three examples cannot establish the quantifier that arbitrarily small couplings fail to serve every cut. The other contact functions for this example should also be specified.

This does not damage Corollary 6(3), whose fixed-cut statement has a valid analytical proof.

**Fix:** Give an asymptotic argument for a sequence of cuts tending to infinity and couplings tending to zero, or present the claim as finite numerical evidence. Bound the Taylor and boundary errors if retaining the description of an exact sign check.

### P1 — Some numerical verification claims exceed their test coverage

**Location:** `README.md`, `model/TESTS.txt`, `check_paper.py`, `model/fixtures.py`, `tests/test_guards.py`.

Several specific limitations matter.

- `test_swapped_rows` changes two numerical values associated with fixed keys. It does not test moving complete key-value pairs into incorrect table rows. `examine()` does not independently associate each key with its expected row and column.
- `test_each_printed_number_is_read` tests `compare()` directly. It does not run the complete manuscript parser on each damaged source.
- The Table 4 assertion that the largest sampled distance occurs at \(t=\pi/\Delta\) is not recorded or checked. `full_row()` retains the maximum without its argument.
- The two hydrogen current evaluations share the radial states, normalization procedure and angular reduction. The quadrature route provides an independent radial integration check. Its docstring suggests a separate angular integration that it does not perform.
- The README's strong-coupling value of \(0.29\) has no corresponding fixture or reproducible calculation in the supplied sources. The strong-coupling test checks a different quantity.

The test suite is useful. Its strongest claims of independence and coverage need qualification.

**Fix:** Validate table schemas and labels, retain the extremum locations, add the missing strong-coupling calculation or remove the numerical assertion, and describe the shared analytical inputs accurately.

### P1 — The host normalization requires an additional physical specification

**Location:** `main.tex`, Sections 5.1 and 7, particularly equations (17) and (34).

Equation (17) makes the contact to a normalized photon eigenmode depend on its overlap with an endpoint cell. Equation (34) describes an effective-volume factor that is constant within a band.

These conventions are compatible if the constant volume describes a local cell normalization and the eigenmode profile is supplied separately by the endpoint overlap. If the effective volume refers directly to each normalized global mode at the atom, the claimed constant-volume premise generally does not produce the contact operator in (17).

For example, the normalized modes of a finite uniform guide have different endpoint amplitudes.

**Fix:** Define the volume convention explicitly and write the matrix element for a normalized guide eigenmode, including its endpoint overlap. A fabrication-level interpretation would require measured or calculated mode profiles.

### P1 — Provenance is incomplete for physical constants and some fixture parameters

**Location:** `README.md`, `model/fixtures.py`, `model/fixtures.json`, `check_paper.py`, Table 5.

The README says of the external numerical inputs:

> The paper gives the sources.

The manuscript supplies references for the hydrogen wavelengths and decay rates. I found no identified source for the particular inverse fine-structure constant, electron rest energy or proton-to-electron mass ratio used in the calculations. The latter is set to `1836.152673` in `check_paper.py`.

The fixture provenance also labels `"everything else"` as `[Calculated]`. This includes deliberately selected simulation parameters such as `N`, the loss rate `0.001` and probe coordinates. Those are inputs.

The basic distinction between assumptions, literature values and calculations is otherwise present throughout the paper.

**Fix:** Give explicit sources and precision conventions for the physical constants. Separate simulation settings from computed outputs in the fixture provenance.

### P1 — Important standard results deserve more precise attribution

**Location:** `main.tex`, Sections 3, 4 and 7.

The manuscript honestly identifies the Bessel identities, Coulomb states and elementary scattering calculation as standard material. I found no substantiated claim of improper appropriation.

However, the infinite uniform-chain propagator, single weak-bond scattering formula and free-space rate law proportional to \(\omega |C|^2\) deserve direct references or short derivations, particularly where the manuscript moves from the calculated axial current to an integrated free-space branching ratio.

**Fix:** Cite the corresponding standard results and distinguish them from the particular bounds and uniform approximation developed here.

### P2 — The decay-window endpoint is rounded in the wrong direction for a guaranteed bound

**Location:** `main.tex`, Section 7, equation (38). `model/fixtures.json`, `window.end_ms`.

The manuscript says the window closes

> no earlier than \(15.2\) ms after the start.

The supplied value is

\[
\frac{1000}{8(8.229)}=15.190181067\ \mathrm{ms}.
\]

Ordinary rounding gives \(15.2\) ms, but equation (38) alone certifies the floor only through the unrounded endpoint. The distinction is small, and the underlying norm estimate can be strengthened enough to support a longer interval.

**Fix:** Say “approximately \(15.2\) ms” or use a conservative displayed endpoint of \(15.19\) ms.

### P2 — Minor scope, notation and distribution issues

**Locations:** `main.tex`, Sections 4–6. `README.md`. `reproduce.py`.

- Equation (6) is undefined at \(\kappa=1\) and \(\sin k=0\). State the propagating-wave domain and the transparent-link convention. This does not affect the integral.
- The description “arbitrary coherent returns” should specify one fixed scalar return loop per atom. Arbitrary frequency-dependent or multiport feedback networks are outside Theorem 7.
- The Table 4 sampling grid excludes the left endpoint of each half-unit interval. Its caption does specify sampled extrema, but a precise grid formula would prevent confusion.
- The README refers to an independent automated referee and a `referee` directory. These are project-process references external to the scientific evidence supplied here.
- No proof-assistant references or identifiable AI service branding appeared in the manuscript. The house-style package and institutional name are visible. No list of forbidden brand strings was supplied.

## 4. What is solid

### 4.1 Independent rederivation of the open line and its late-time floor

Removing the common phase \(e^{-iEt}\) from (1) gives

\[
\frac{du_n}{dx}=u_{n-1}-u_{n+1}.
\]

The signs follow from the incoming matrix elements \(iJ\) and \(-iJ\). The Bessel derivative identity gives

\[
\frac{d}{dx}J_n(2x)=J_{n-1}(2x)-J_{n+1}(2x).
\]

The factor of two from differentiating the argument exactly cancels that in the derivative identity. The initial condition and normalization are correct.

The current across link \(n\) is

\[
F_n=2u_nu_{n+1}.
\]

Therefore

\[
(u_n^2)'=F_{n-1}-F_n,\qquad Q_n'=F_n.
\]

The alternating-series estimate used in the manuscript ensures \(u_n>0\) for \(n\ge0\) and \(0<x\le1/2\). For \(D\ge2\),

\[
\frac{u_{D+1}}{u_{D-1}}
\le
\frac{x^2}{D(D+1)(1-x^2/D)}<1.
\]

This yields the positive slope of B's upper population. Reflection gives \(F_{-1}=-F_0\), hence

\[
E_A'=-(2E-\Delta)F_0<0.
\]

The energy signs are correct. Conversion back to physical time multiplies the derivatives by positive \(J\).

For Lemma 2, set

\[
q_n=u_{n+1}^2-u_nu_{n+2},
\qquad b_n=u_0^2+2\sum_{k=1}^nu_k^2.
\]

The recurrence gives

\[
x(q_n-q_{n+1})=u_{n+1}u_{n+2}.
\]

It follows directly that

\[
f_n=xq_n+\frac{b_n+b_{n+1}}4
\]

satisfies

\[
f_{n+1}-f_n
=\frac12(u_{n+1}-u_{n+2})^2\ge0.
\]

At fixed \(x\), \(f_n\to1/2\). Eliminating \(u_{n+2}\) then gives

\[
\frac12\ge xq_n
\ge\left(x-\frac{n+1}{2}\right)
(u_n^2+u_{n+1}^2).
\]

For \(x\ge n+1\), this proves the claimed pair bound.

Finally,

\[
b_D=\sum_{n=0}^{D-1}(u_n^2+u_{n+1}^2)+u_D^2
\le\frac{D+1}{x},
\]

and symmetry gives \(Q_D=(1-b_D)/2\). Thus

\[
x\ge2(D+1)\quad\Longrightarrow\quad Q_D\ge\frac14.
\]

Every sign, index and factor in this proof checks out. The result concerns all subsequent times on the unlimited matched line.

### 4.2 Independent rederivation of the single-mirror share

Write \(q=\kappa^2<1\) and

\[
g_k=J_{k-1}(2x)+J_{k+1}(2x),\qquad
v_k=\sum_{j\ge0}(-q)^jg_{k+2j}.
\]

The geometric weights and bounded Bessel functions justify summation. Their derivatives are uniformly bounded as well, justifying termwise differentiation.

For \(k\ge2\),

\[
v_k'=v_{k-1}-v_{k+1}.
\]

The endpoint requires separate treatment:

\[
\begin{aligned}
v_1'
&=-g_2+\sum_{j\ge1}(-q)^j(g_{2j}-g_{2j+2})\\
&=-g_2-qv_2-(v_2-g_2)\\
&=-(1+q)v_2.
\end{aligned}
\]

Consequently,

\[
\begin{aligned}
\frac{d}{dx}
\left[v_1^2+(1+q)\sum_{k\ge2}v_k^2\right]
&=-2(1+q)v_1v_2\\
&\quad+2(1+q)v_1v_2\\
&=0.
\end{aligned}
\]

Its initial value is one. The amplitude beyond the weakened link is \(\kappa v_{n+1}\), so

\[
Q_m=
\frac{q}{1+q}(1-v_1^2)
-q\sum_{k=2}^{m+1}v_k^2.
\]

I checked the matching at \(m\) and \(m+1\), including the powers and signs in (11)–(13). The interior alternating sums cancel correctly.

Every fixed \(g_k\) decays, and dominated convergence applies to \(v_k\). Therefore

\[
\lim Q_m=\frac{q}{1+q}.
\]

The finitely many cells between B and the mirror empty. Reflection maps link \(m\) to link \(-m-1\), giving the complementary answer for A's mirror.

The independent scattering average agrees. For \(q<1\),

\[
\begin{aligned}
\overline{1-T}
&=\frac1\pi\int_0^\pi
\frac{(1-q)^2}{(1-q)^2+4q\sin^2 k}\,dk\\
&=\frac{1-q}{1+q}.
\end{aligned}
\]

Thus \(\rho\) is correctly normalized as the uniform reflected-probability average. Treating it as a frequency-independent reflected power would give a different physical interpretation.

### 4.3 The uniform approximation is a genuine all-time result

Theorem 5 contains the strongest analytical argument in the manuscript.

I checked the following steps independently.

1. The four upper-state columns of \(X\) have squared norms at most \(4b^2J^2\). Their possible cross overlaps contribute at most another \(2b^2J^2\) to the maximum absolute Gram-matrix row sum. This gives \(\|X\|\le\sqrt6\,bJ\).
2. Since emission and absorption are opposite off-diagonal blocks, \(\|X+X^\dagger\|=\|X\|\). There is no missing factor of two.
3. The denominator \((c-d)\Delta\) has the required sign. An emission changes the central energy by \((d-c)\Delta\), giving \([Z,R]=-(X_{\rm wr}+X_{\rm wr}^\dagger)\).
4. The early-time residual is bounded by
   \[
   2\delta J+
   \left(6+\frac52b\right)J\frac{2bJ}{\Delta}.
   \]
   Including the two endpoint errors yields precisely (23).
5. The late-time map \(F\) is well defined for \(\delta\le1/10\). Functional calculus makes the free photon evolution commute with the inverse contact factor. The separated red arms are essential to the exact cancellation of matched photon absorption.
6. The auxiliary open-line pulse cancels the nonintegrable leading tail. Summing the four-site recurrence gives
   \[
   |u_n-u_{n+4j}|\le(2nj+4j^2)x^{-3/2}.
   \]
   The resulting integrated bound is exactly
   \[
   16bL(D+2L)x_1^{-1/2}.
   \]

The choices of \(L\), then \(x_1\), then \(J_*\) have the correct logical order. No differentiability of the contact functions is needed.

The \(1/8\) probability floor follows from the stated projection estimate. Its validity does not require an exact late-time limit. The dependence of \(J_*\) on separation and geometry is indispensable to the result as proved.

### 4.4 Independent counterexample delimiting the full-host conclusion

Consider an allowed open host with \(N=1\), constant matched ratios \(r_{00}=r_{11}=1\), and constant wrong-transition ratios

\[
r_{01}=a,\qquad r_{10}=b,\qquad 0<a<b.
\]

The hydrogen ratios used in Table 4 satisfy this ordering.

Use energy units \(J\), subtract \(E\), and set \(L=\Delta/J\). A phase transformation makes the hopping real. For a semi-infinite unit-hopping arm, the endpoint resolvent is

\[
g(w)=\frac{w-\operatorname{sgn}(w)\sqrt{w^2-4}}2,
\qquad |w|>2.
\]

This follows from removing its first site, which gives \(g=1/(w-g)\), and selecting the solution asymptotic to \(1/w\).

For \(2<z<3\) and sufficiently large \(L\), eliminate the photon amplitudes. In the reflection-even sector the remaining upper-state equations have matrix

\[
M_+(z)=
\begin{pmatrix}
A&C\\ C&B
\end{pmatrix},
\]

where

\[
\begin{aligned}
A&=z-g(z)-b^2g(z+L)-\frac2z-\frac{a^2}{z-L},\\
B&=z-L-g(z-L)-b^2g(z)
-\frac1{z-L}-\frac{2a^2}{z-2L},\\
C&=-\frac a{z-L}.
\end{aligned}
\]

The factors of two arise from the two upper states coupling coherently to the single shared blue configuration at the corresponding central energy. The red-arm contributions are separate endpoint resolvents.

Since \(B=-L+O(1)\), the scalar eigenvalue condition becomes

\[
A-\frac{C^2}{B}
=z-g(z)-\frac2z+\frac{a^2-b^2}{L}+O(L^{-2}).
\]

At \(z=2^+\), the leading order-one expression vanishes and the correction is negative. At \(z=3\), the expression is positive for sufficiently large \(L\). Continuity gives a root above the central band.

The odd sector lacks the \(2/z\) term. Its corresponding expression is \(z-g(z)+O(L^{-1})\), which stays positive over this interval.

The resulting even bound state has nonzero amplitudes on both \(\ket{A;0}\) and \(\ket{B;0}\). Its spectral projection therefore gives a nonzero Fourier coefficient of the transition amplitude between these states. An amplitude tending to zero cannot have such a coefficient.

**Consequently, B's upper population need not tend to zero even for arbitrarily weak positive coupling and two open red arms.**

This result is consistent with Theorem 5. The weight of a bound component may tend to zero with coupling while remaining nonzero at each fixed coupling.

### 4.5 Sharp delay, including resonance

The contact normalization in (28) is correct. The two guide directions contribute \(2P\), so the bright-mode normalization is \(2P+R+Q=1\).

At first arrival,

\[
a_B=p\xi s,\qquad
j_B=P\xi s,\qquad
e_B'=-P\xi s^2,
\]

and

\[
y_B=r(c-1)P\xi s.
\]

Squaring gives both expressions in Theorem 7(1). The first stored probability is independent of the return fraction because its escaped and circulating parts sum to the full first outgoing red weight.

For the floor, the weighted functional has unit squared coefficient norm,

\[
\sum_{n\ge0}s^2c^{2n}=1.
\]

The identity

\[
s(z+j)=e-ce'
\]

telescopes with the stated weights. The two delay shifts generate exactly the factor \(c^{2D}\) on the round trip. Eliminating \(Y_A\) gives

\[
(G_AG_B-X^2c^{2D}\pi_A\pi_B)Y_B=-rX\pi_A.
\]

The modulus bounds and the escaped factor \(1-\beta_B^2\) produce (31), with all squares correctly placed.

At resonance the conserved quantity in the manuscript has the correct plus sign. Its initial value vanishes, and the final coefficient

\[
(1-c)r^2+(1+c)\ell
\]

is strictly positive under \(s\ne0\). The proof successfully excludes excitation of the resonant persistent mode at B from the specified empty initial condition.

For the separate standing-state example, the omitted argument is short. Set \(s=1\). A unit-modulus internal eigenvector with eigenvalue \(\lambda\) must have zero exterior output. Hence

\[
a_i=-pz_i,\qquad z_{\bar i}=-\lambda z_i,
\qquad (\lambda+1)b_i=-rz_i.
\]

If \(z_i\ne0\), then \(\lambda^2=1\), and the last equation excludes \(\lambda=-1\). The remaining \(\lambda=1\) solution is exactly the stated standing vector.

If \(z_i=0\), there are additional \(\lambda=-1\) modes with \(a_i=0\) and \(e_i=rb_i\), independently localized at A and B. The B-localized mode has zero overlap with the initial preparation. The A-localized mode contributes no B reading. The remaining finite-dimensional contraction decays off its unit-modulus subspace.

The standing-vector projection coefficient is

\[
\frac{1/2}{5/4}=\frac25.
\]

Thus B's limiting upper and stored probabilities are respectively

\[
\frac{(2/5)^2}{4}=\frac1{25},
\qquad
\frac{(2/5)^2}{8}=\frac1{50}.
\]

The example is correct after supplying this missing argument.

### 4.6 Hydrogen normalization and branching calculation

The spin and angular factors in (35) agree. The spin-lowering coefficient \(\sqrt2\) combines with the small-component coefficient \(\sqrt{2/3}\) to give \(2/\sqrt3\).

The window satisfies \(w(0)=1\), and its quadratic lower bound follows from

\[
\frac32\int_0^1(1-v^2)v^2\,dv=\frac15.
\]

This gives the coefficient \(1/10\) in the cosine bound. The signs used to bound the positive and negative polynomial terms separately in Proposition 8 are correct.

I also recalculated the nonrelativistic limits. At \(\alpha\to0\), the unnormalized large radial components become

\[
re^{-r},\qquad
r(4-2r)e^{-r/2},\qquad
r^2(12-2r)e^{-r/3}.
\]

Their squared norms are

\[
\frac14,\qquad32,\qquad\frac{3^9}{2}.
\]

For the first transition, the radial integral divided by \(\alpha\) tends in magnitude to

\[
\frac12\int_0^\infty
r^3(12-2r)e^{-4r/3}\,dr=\frac{729}{128}.
\]

For the second it tends to

\[
\int_0^\infty r^3(24-10r+r^2)e^{-5r/6}\,dr
=\frac{2^8 3^6}{5^5}.
\]

Including the squared angular prefactor \(4/3\) yields

\[
\frac{C_0^2}{\alpha^2}\to\frac9{512},
\qquad
\frac{C_1^2}{\alpha^2}\to\frac{147456}{9765625}.
\]

The branching calculation then gives

\[
\frac5{32}\frac{147456}{9765625}\frac{512}{9}
=\frac{2^{18}}{5^9}=0.134217728.
\]

The radial factors, signs after taking the magnitude, normalization and numerical fraction all check out. Applying this result to emission rates additionally uses the free-space dipole-rate law.

### 4.7 Numerical consistency of the supplied material

I found no demonstrated discrepancy between the printed table entries and their corresponding supplied fixture values.

Specific checks include the following.

| Quantity | Independent check | Printed result |
|---|---:|---:|
| Early probability at or beyond B | \(6.23789238003\times10^{-8}+4.40679886845\times10^{-10}\) | \(6.3\times10^{-8}\) |
| Table 2, \(Jt=12\), \(E_B/\Delta\) | \((32/27)(0.0263399114049)+0.420450830157\) | 0.4517 |
| Table 3, \(\rho=1/2\) | \(\kappa=1/\sqrt3\), limiting share \(1/4\) | 0.5774, 0.2500 |
| Open delay floor | \((1/64)/(1+1/16)^2=4/289\) | 0.0138 |
| Open-line truncation | Fixture bound \(2.65687665768\times10^{-13}\) | Below \(3\times10^{-13}\) |
| Loss-window coupling coefficient | \(16(8.229)=131.664\) | 132 |
| Hydrogen stored fraction | \(10.2043943852/12.0941238841\) | 0.8437 |

The Table 4 values deserve one clarification. The fixture for \(\Delta/J=20\) contains \(p^B_{2s}=0.420899379496\) at exactly \(Jt=12\), below the printed sampled minimum of \(0.4217\). This is explained by `full_row()`, which samples positive offsets from each interval boundary when accumulating extrema. The boundary value is retained in a separate diagnostic series. The caption's restriction to 640 readings makes the printed minimum defensible.

The matched-chain generator, full-host Hermitian conjugation, energy bookkeeping, delay equations and hydrogen ratios otherwise correspond to the displayed model for the tabulated cases.

## 5. Confidence

These probabilities concern the truth of the claims at the scopes stated in Section 2.

| # | Probability | Reason |
|---|---:|---|
| 1 | 100% | The physical premises are explicitly stipulated. This probability concerns their status as model assumptions. |
| 2 | 99.9% | The propagator, currents and decay lemma admit direct independent verification. |
| 3 | 99.8% | The amplitude matching, weighted conservation identity and scattering average agree. |
| 4 | 99.9% | Compactness and the integrated boundary-source estimate suffice. |
| 5 | 99% | The two-stage uniform comparison survives detailed checking, including the nonintegrable-tail issue. |
| 6 | 99.7% | The rotation, weighted sums and resonance invariant establish the stated implications. |
| 7 | 99.8% | The omitted invariant-subspace calculation confirms the claimed limits. |
| 8 | 99.5% | The angular reduction, radial normalization and positivity bounds agree independently. |
| 9 | 0.1% | The universal assertion has explicit polarization and node counterexamples. |
| 10 | 85% | The contact identification is reasonable under its premises, with an unresolved mode-normalization convention. |
| 11 | 99.8% | The contraction estimate proves the conditional loss bound. |
| 12 | 99.9% | Orthogonality and exchange symmetry give the isometry and expectation identities directly. |

**Overall confidence: 96%.** This is my probability that the central mathematical transfer results, interpreted with their precise model hypotheses, and the tabulated illustrations at their stated sampling scope survive independent verification. It excludes the universal polarization assertion, an extension of exact settling to the full host, and experimental feasibility.

## 6. What would change my mind

### Toward acceptance without qualification

- Correct the abstract's polarization claim and explicitly delimit the exact settling criterion.
- Incorporate the full-host bound-state example or an equivalent spectral analysis explaining the distinction between uniform approximation and exact settling.
- Correct and test source-side mirrors in `FullHost`.
- Complete the standing-state proof and substantiate the far-cut example.
- Supply a complete reproducible package with the claimed numerical comparisons, provenance and missing checks.
- Specify how normalized host modes produce equation (17).

### Toward rejection

- A counterexample to uniform convergence under the actual hypotheses of Theorem 5, with a discrepancy bounded away from zero as \(J\to0\).
- A failure of the single-mirror amplitude identities or the weighted conservation law under the stated single-defect assumptions.
- A sharp-delay configuration satisfying all of Theorem 7's hypotheses that violates its escaped-weight floor or resonance argument.
- Independent numerical reproduction showing material discrepancies in the printed tables or hydrogen normalization.

### Toward greater engineering utility

A calibrated host demonstrating the specified endpoint couplings, suppression of competing channels, adequate intermediate-level lifetime and reproducible unconditional B populations would change the engineering assessment substantially. The most informative experiment would vary the receiver-side reflection and source-side termination independently while measuring both atomic populations and escaped red radiation.

## 7. Not checked

- **Program execution.** No interpreter or execution facility was available. I could not confirm that the complete test suite passes, reproduce every floating-point value, or independently regenerate every plotted coordinate.
- **Distribution integrity.** The supplied room omits `SHA256SUMS`, `LICENSE` and `requirements.txt`, which `reproduce.py` requires. Its package reader also does not accept the room manifest and PDF extraction as ordinary package files. The advertised reproduction command cannot be verified from this collection alone. This does not establish that the external distribution is incomplete.
- **External references.** I checked internal citation keys and their correspondence with the supplied bibliography. I could not verify DOI destinations, quoted literature values, the precise contents of the referenced publications, or historical priority. These require the referenced sources.
- **PDF rendering.** The extracted text agrees with the manuscript on the substantive statements examined. Mathematical extraction artifacts prevent a complete assessment of typesetting, graphical rendering and clickable references. The original PDF would be required.
- **Numerical error certification.** The stored resonant-seal value below \(10^{-30}\), the sampled extremum locations and the higher-order numerical truncations require execution with convergence or precision checks for independent certification.
- **Physical realization.** No electromagnetic host design, measured coupling spectrum, environmental loss model, recoil analysis or experimental population data were supplied. The feasibility of protected, matched hydrogen transfer at an operationally useful separation and coupling remains unverified.
