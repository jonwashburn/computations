<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:20:13.255221+00:00, input_sha256=c6dbfad67044462ee751a0f7b4209dbf1789dbad31e879c719ef57d1d4b8e126 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes several correct mathematical constructions connecting selected sequences of linear transformations with particular solutions of general relativity. The order calculation, wave convergence theorem, alignment criterion, and crossing-stream curvature calculation withstand independent examination. I found no P0 mathematical error or numerical discrepancy in the supplied material. The most important limitation is that the geometric and stress identifications supply much of the gravitational content, particularly in A7, where an assumed function cancels an otherwise unwanted curvature term. The work merits acceptance as a collection of conditional mathematical realizations of known geometries, with the computational companion useful as a reference implementation. It supplies no independent evidence that physical encounters obey these rules.

## 2. Claims

The classifications below distinguish mathematical results from the physical interpretation assigned to them. All references are to `main.tex` unless otherwise indicated.

| No. | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| C1 | Elementary encounters follow the linear, price-reversible rules, participants retain compatible local orders, and a particular history is chosen. | ASSUMED | §2, P1–P3, A1 | Explicit premises. The determinant restriction follows from the price rule. Compatibility supplies a partial order. The interpretation of that order as physical causality remains unverified. |
| C2 | Account readings represent optical separations, slopes, clocks, metric scales, radiation powers, and local curvature generators. | IDENTIFIED | Table 1, A2–A7 | Explicit identifications. Their mathematical consistency is tested conditionally. Independent measurements of the assigned quantities are absent. |
| C3 | Four specified encounters produce the three signed slope changes in the proportions 4/16/4. A fixed linear sequence cannot use an arbitrary stored amplitude to generate the proposed cubic change. | PROVED | Theorem 1, Proposition 14 | For arbitrary complex initial entries and fixed complex \(z\), with each specified encounter used once. Distinct observed changes require \(zq\ne0\). The impossibility result concerns fixed linear maps with independently specified input accounts. |
| C4 | Free flight fixes a one-axis clock, the two-axis cycle satisfies an exact starting-event null relation, and nine specified displacements determine the metric up to scale. | PROVED | Proposition 2, Theorems 3–4 | Requires real \(q,p\), the two boundary conditions for the clock, every \(h>0\), the additive two-axis reading, and real symmetric \(K\). Metric uniqueness is within quadratic forms. Global constancy of the multiplier additionally requires a smooth nondegenerate metric, a connected region, constant or smoothly \(u\)-dependent \(K\), and affine \(u\) on the four specified null directions at every event. |
| C5 | A repeated sequence realizes the rotating discrete tide, converges to the smooth vacuum wave, and the smooth rays have the stated trapping threshold. | PROVED | Theorems 5–6, Proposition 7 | The device has \(s>0\), fixed real \(\omega\), \(|z|^2=hs^2\), opposite orders and the prescribed rotation. The error theorem requires identical initial data, \(0<h\le1\), \(nh\le T\), componentwise Lipschitz bounds on \(p,\dot p\), and bounded absolute row sums of \(K\). The trapping result assumes nonzero strength and concerns the smooth system. |
| C6 | The specified continuous elapsed-change law forces a linear shear \(U(ct)\). | PROVED | Theorem 8 | Continuous price-reversible semigroup on \(t\ge0\), identity at zero, fixed vector \((1,0)\), strictly increasing price under doubling at every positive \(t\). These are substantial explicit restrictions. |
| C7 | The expanding metric satisfies the stipulated Einstein equation exactly for aligned amplitudes, and misalignment produces the stated residual and scalar curvature. | PROVED | Theorem 9, equations (15)–(21) | Requires the elapsed shear with \(c\ne0\), \(b\ne0\), \(d=cb\), \(m>0\), A4, and the normalization of A5. Proportionality to the six-stream tensor forces alignment independently of its nonzero overall normalization. |
| C8 | The chosen pointwise generators admit reversible factorizations whose commutator has the stated Ricci contraction. | PROVED | Theorem 10 | Real four-dimensional Minkowski vectors, the specified Hermitian representation, fixed \(P\), generators (23), and small real loop parameter. The null-stream interpretation requires null \(P\). This establishes a local algebraic representation. |
| C9 | A single conformal factor multiplying the specified flat metric cannot support simultaneous opposed null streams of the stated form. | PROVED | Proposition 11 | Positive three-times-differentiable conformal factor on a connected open set, fixed flat null coordinates, and an Einstein tensor consisting exclusively of the two specified null squares. The conclusion is pointwise \(\Phi\Psi=0\). |
| C10 | Latest half gains obey the area recurrence and converge to the double integral of arriving power with the stated error bounds. | PROVED | Proposition 12 | Fresh pairs \((0,z_i)\), common positive tick \(h\), shear at the arrival tick and every subsequent tick, zero initial readings, \(E_i=|z_i|^2=\varphi(ih)\). The quantitative bounds require nonnegative Lipschitz input on a fixed compact interval. Continuity suffices for uniform convergence. |
| C11 | The calibrated crossing metric solves the two-stream equation and leaves a curved vacuum of plane-symmetric Kasner type behind two completed streams. | PROVED | Theorem 13, equations (28)–(33) | Continuous nonnegative powers, additive area with zero initial rates, \(A>0\), equal transverse scales, \(L=A^{-1/2}\), and the stresses specified in A7. The vacuum result additionally requires completed arrivals with positive finite totals and a surviving positive-area region. |
| C12 | Alternating the two specified nonvacuum tides produces the mean vacuum tide in the shrinking-step limit. | ARGUED | §9, final paragraph | The two-step consistency and stability argument is valid for fixed initial data on a fixed finite interval. It is a short convergence argument, with numerical illustrations in `tests/test_model.py`. |

C2 encompasses several physically distinct proposals. The appropriate tests would also be distinct.

- For A2–A3, independently measure optical separation, slope and affine propagation, then compare the measured change in \(v\) with the account reading.
- For A4–A5, measure proper time, spatial scale and the radiation stress independently of the pair amplitudes. The normalization must be fixed before testing other states.
- For A6, measure directional parallel transport or tidal response and compare it with the assigned generator and loop contraction.
- For A7, measure transverse area, affine propagation and both radiation fluxes independently, including trials with different initial areas and different pulse profiles.

The manuscript explicitly acknowledges the absence of such observations.

## 3. Problems

### P0 — Stop-ship

**None established from the supplied sources.**

I found no failed central proof, incorrect curvature sign, erroneous numerical table entry, or materially false claim of a general derivation of gravity.

### P1 — Important revisions

**P1.1 — The physical calibration of the expanding source needs a sharper statement.**

`main.tex`, §6, immediately before Theorem 9.

The manuscript says:

> Conservation and equal sharing would also allow a constant factor \(C\) in (18). Such a factor can be absorbed in the unit of mass, which we do not determine.

The first sentence is correct. The second needs qualification. With the metric and the numerical convention \(G=T\) fixed, an independent multiplier in the source changes whether the equation holds.

For an aligned pair, write \(T_0\) for equation (18). Then

\[
G=T_0,\qquad G-CT_0=(1-C)T_0.
\]

Equality requires \(C=1\). The companion explicitly recognizes this in `tests/test_model.py`, `test_normalization_of_the_streams_is_an_input`, which expects equality to fail at \(C=1/2\) and \(C=2\).

An unspecified conversion between account power and physical energy can incorporate this constant before calibration. A change of units cannot repair a measured disagreement after the coupling and conversion have been fixed.

**Fix.** Identify \(C\) as an undetermined conversion or coupling normalization. Explicitly separate the equality criterion with A5 from the proportionality criterion independent of that normalization. Also specify the affine tangent normalization \(k=N/m\) directly in A5, since affine tangents admit constant rescalings.

Theorem 9 itself is correct.

**P1.2 — The opening description of light-cone geometry and causal order exceeds what is established within this manuscript.**

`main.tex`, abstract and §1.

The abstract says:

> The first gives a light cone and the second a causal order.

Section 1 attributes these statements to the preceding paper. The present manuscript supplies the determinant representation in equation (22), and compatible participant lists generate an abstract partial order. These facts support the mathematical terminology.

The stronger physical reading is unresolved, as the manuscript subsequently acknowledges:

> We do not show that the order of a history is the causal order of the resulting spacetime.

The source containing the original argument is unavailable here. Moreover, the finite sequence calculations use an externally chosen ordering. They do not require a demonstrated equivalence between the participant order and the metric causal order.

**Fix.** Describe the inherited results as a Lorentz-cone representation and a compatible partial order of encounters. State the unresolved relationship between them in the abstract. A brief derivation of the determinant-preserving action would make the present paper more self-contained.

**P1.3 — The manuscript checker can equate distinct TeX token sequences.**

`check_paper.py`, `compact()`, `body()`, and the reference strings for `lam` and `screen`.

The README says:

> The text comparison removes ignorable space and requires each numbered formula, the macros and the quoted values to match a stored copy.

The implementation removes some spaces that TeX treats as meaningful control symbols. A concrete example occurs in equation (31). The manuscript contains

```tex
\partial_x,\ Y=A^{-1/2}\partial_y
```

The reference fragment contains

```tex
\partial_x,\Y=A^{-1/2}\partial_y
```

The former contains a control-space followed by the letter \(Y\). The latter contains the control word `\Y`. The checker normalizes both to the same string.

Equation (13) has a related issue involving `,\ \omega` and the compacted reference `,\\omega`.

The current manuscript displays the intended mathematics. The defect concerns the claimed sensitivity of the verification procedure. The existing joined-control-word test covers a different case.

**Fix.** Preserve control-space tokens during normalization, retain the actual reference TeX, and add mutation tests for these two concrete cases. Alternatively, describe the procedure more narrowly as comparison under a particular lossy normalization.

**P1.4 — Some computational tests establish substantially less than their names suggest.**

`tests/test_model.py`, `test_four_streams_do_not_suffice`, `test_conjugate_is_needed_for_a_real_tide`, and `test_two_opposed_streams_exclude_one_scale`.

The four-stream test checks missing contributions in the prescribed opposite-axis arrangement. Four suitably directed streams can produce an isotropic radiation stress. For unit vectors toward the vertices of a regular tetrahedron,

\[
\sum_{a=1}^4 n_a=0,\qquad
\sum_{a=1}^4 n_an_a^{\mathsf T}=\frac43 I.
\]

Assigning each stream coefficient \(3E/(4m)\) gives precisely equation (18). The test name therefore overstates its scope.

Likewise, conjugation is forced by equal prices **and a positive real product** for nonzero amplitudes. A negative real product is obtained with \(w=-\bar z\). The relevant manuscript passage states the stronger hypothesis correctly.

The opposed-stream test illustrates one conformal factor at selected events. The general exclusion comes from Proposition 11.

**Fix.** Rename these tests to reflect their actual hypotheses and add the tetrahedral example as a control. This would prevent readers from interpreting a particular source decomposition as unique.

### P2 — Minor revisions

**P2.1 — The abstract should exclude the degenerate order example.**

`main.tex`, abstract and §3.

The abstract assigns negative, zero and positive coefficients to the three classes without stating \(z\ne0\). At \(z=0\) every physical coefficient vanishes. At \(q=0\) the three slope changes coincide even with nonzero \(z\).

Section 3 already supplies the correct qualification:

> For \(z\ne0\) and \(q\ne0\) the three classes give three different slopes.

**Fix.** Include the nondegeneracy condition in the abstract, or describe the counts as counts of the formal sign \(\sigma\).

**P2.2 — The heading of Theorem 4 omits its scale freedom.**

`main.tex`, §4.

> Nine steps fix the metric

The conclusion is:

> Then it is a multiple of (8).

Even the additional affine condition leaves one constant multiplier.

**Fix.** Use “Nine steps determine the metric up to scale.”

**P2.3 — The crossing diagram includes a zero-power endpoint in its description of stream presence.**

`main.tex`, Figure 3 caption.

The caption says a stream is present for \(0\le u\le1\). Its specified power is zero at \(u=1\). The distinction is immaterial to the integrated area.

**Fix.** Use \(0\le u<1\) for positive power, or refer to the closed support. Mark the zero-area endpoint of the illustrated region if the outer boundary is intended to represent included events.

**P2.4 — The case of precomputed auxiliary inputs should be excluded explicitly in Proposition 14.**

`main.tex`, §9.

The scaling proof is valid for the stated linear computation on independently specified initial accounts. A nonlinear initialization of an auxiliary account could supply the desired product in advance.

**Fix.** State that auxiliary accounts are independent inputs or are initialized by fixed linear maps of the inputs. The proposition then has precisely the scope established by its proof.

**P2.5 — Some reference-model input domains could be enforced more consistently.**

`model/engine.py`, `crossing_metric()`, `rotating_wave()`, and `geometry()`.

The crossing metric expects a positive square root of area but does not enforce positivity. The rotating-wave routine accepts arbitrary unit-circle phase data even at \(\omega=0\), where the stated profile permits only \((1,0)\). The general geometry routine checks symmetry of the metric values without checking corresponding derivative symmetry.

The distributed calculations use admissible inputs.

**Fix.** Enforce these domains or document them as caller obligations, and add negative tests if these routines are intended for reuse.

### Attribution, provenance and editorial checks

The elementary-matrix commutator, semi-implicit Euler method, Brinkmann metric, homogeneous plane wave, radiation cosmology, Hermitian representation, conformal transformation formulas and Kasner vacuum are all attributed. The paper openly describes the three geometries as known solutions. I found no clear instance of a standard result being passed off as an original discovery.

The `[Assumed]`, `[Calculated]`, and `[Model input / derived bound]` caption tags are consistently allocated in the manuscript and extracted PDF text. The numerical bounds are distinguished from the observed errors.

I found no unresolved internal citation marker, Lean reference, proof-assistant claim, AI instruction, or internal software-development discussion in the manuscript. The institutional and program names are visible throughout the supplied material. No list of forbidden strings was supplied against which to assess those names.

## 4. What is solid

### 4.1 Price reversibility and the four-order calculation

For a uniformly distributed complex unit vector \(v\in\mathbb C^2\),

\[
\mathbb E[vv^\dagger]=\frac12I.
\]

Consequently,

\[
\mathbb E\|Mv\|^2-1
=\frac12\operatorname{tr}(M^\dagger M)-1.
\]

Let the positive singular values be \(s_1,s_2\). Equal price for the inverse requires

\[
s_1^2+s_2^2
=s_1^{-2}+s_2^{-2}
=\frac{s_1^2+s_2^2}{s_1^2s_2^2}.
\]

Since the numerator is positive,

\[
s_1s_2=1=|\det M|.
\]

The shear price is therefore \(|z|^2/2\), as stated.

I independently obtain the order classification by fixing \(a\) first, writing \(A=a^{-1}\), \(B=b^{-1}\), and recording the accumulated coefficient of \(\bar zq\) in \(r\).

| Representative | Coefficient at \(a\) | Coefficient at \(A\) | \(\sigma\) |
|---|---:|---:|---:|
| \(abAB\) | 0 | 1 | −1 |
| \(abBA\) | 0 | 0 | 0 |
| \(aAbB\) | 0 | 0 | 0 |
| \(aABb\) | 0 | 0 | 0 |
| \(aBbA\) | 0 | 0 | 0 |
| \(aBAb\) | 0 | −1 | +1 |

Indeed,

\[
\Delta p=z(r_0+\beta_a\bar zq)
-z(r_0+\beta_A\bar zq)
=(\beta_a-\beta_A)|z|^2q.
\]

The two \(r\)-increments cancel, and \(q\) is unchanged. Every representative has four distinct cyclic rotations preserving the coefficient difference.

The result is exactly \(4,16,4\). The fixture's 24 signed orders agree with these classes.

For \(z=1/2\), the encounter price is \(1/8\), the sum is \(1/2\), and the nontrivial composite price is \(1/32\). These agree with Figure 1 and the fixtures. Every sign and factor in this calculation holds.

### 4.2 Free-flight clock, null relation and metric uniqueness

For fixed nonzero \(p\), the free-flight equation relates any point \(q\) to zero by a positive step in one of the two possible directions along the line. The boundary condition fixes the integration constant. No continuity or measurability assumption is needed.

For two directions, calculate directly:

\[
\begin{aligned}
2\Delta V
&=(q+hp_+)\cdot p_+-q\cdot p\\
&=q\cdot(p_+-p)+h|p_+|^2\\
&=-h q^{\mathsf T}Kq+h|p_+|^2.
\end{aligned}
\]

Multiplication by \(h\), together with \(\Delta q=hp_+\), gives precisely equation (7). The sign of the \(du^2\) term is correct for the stated signature.

The nine-direction interpolation proof works. The five points on the first axis remove the quartic restriction there. The three additional nonzero points on the second axis remove the remaining pure second-axis terms. The mixed point removes the final cross term. The resulting one-dimensional kernel contains the displayed metric.

The four affine directions span the tangent space. The conformal reparameterization argument therefore forces the multiplier to be constant on the connected region.

The distinction between a starting-event null displacement and a smooth null geodesic chord is particularly important here. The manuscript makes it correctly. In the example with \(h=1\), the smooth transverse boundary-value solution is

\[
x(u)=\cos u-\cot(1)\sin u.
\]

Hence

\[
\Delta v=\frac12[x x']_0^1
=\frac12\cot(1),
\]

whereas the discrete reading gives zero.

### 4.3 Rotating wave, convergence and trapping

With \(H=q^{\mathsf T}Kq\), the nontrivial inverse longitudinal metric components are

\[
g^{uv}=1,\qquad g^{vv}=-H,\qquad g^{uu}=0.
\]

The transverse inverse is \(-I\). The connection calculation gives

\[
\Gamma^i_{uu}=\frac12\partial_iH=(Kq)_i,
\quad
\Gamma^v_{ui}=(Kq)_i,
\quad
\Gamma^v_{uu}=\frac12\partial_uH.
\]

In \(R(\partial_i,\partial_u)\partial_u\), the two \(K'\)-dependent longitudinal contributions cancel. Its transverse component is \(K_{ji}\), giving

\[
\operatorname{Ric}_{uu}=\operatorname{tr}K.
\]

Thus the stated trace-free rotating profile is an exact vacuum solution.

For the convergence proof, the local momentum defect is bounded by \(\Lambda h^2/2\). The position defect is bounded by the sum of \(\Lambda h^2/2\) from the integral approximation and \(\Lambda h^2\) from the updated slope. The latter follows because differentiable Lipschitz \(p_i\) has \(|\dot p_i|\le\Lambda\).

The amplification estimate gives

\[
e_{n+1}\le[1+(1+B)h]e_n+\frac32\Lambda h^2.
\]

With zero initial error,

\[
e_n\le\frac32\Lambda nh^2e^{(1+B)nh}
\le\frac32\Lambda Th e^{(1+B)T}.
\]

For the clock, the factor \(1/2\) cancels the sum over two components in the stated estimate. No factor is missing.

For the trapping criterion, the rotating-frame characteristic determinant is

\[
\begin{aligned}
&(\lambda^2+s^2-\omega^2)
(\lambda^2-s^2-\omega^2)
+4\omega^2\lambda^2\\
&=(\lambda^2+\omega^2)^2-s^4.
\end{aligned}
\]

The distinct imaginary roots, defective zero root at threshold, and positive real root above threshold give the three claimed behaviors. This establishes bounded transverse positions and slopes for the smooth system under the stated condition.

At the parameters of Table 2,

\[
\nu=\frac{\sqrt{41}}4,\qquad \beta=\frac34,
\]

and the second-derivative bound is

\[
\frac{33}{2\sqrt{41}}+\frac{17}{6}
\approx5.4102<5.42.
\]

The first-derivative bound is \(8/3\). The tabulated rounded-up error bounds agree with these constants.

As a separate numerical spot check, iterating the ten-step recurrence gives approximately \(p_y(1)=-0.18284\). The supplied closed-form solution gives approximately \(-0.30598\). Their difference reproduces the reported \(0.12314\) to the displayed precision.

The rational-turn device demonstration and the floating-point convergence experiment use different turning rates. The manuscript, README and fixture disclose that distinction correctly.

### 4.4 Elapsed changes and the alignment criterion

The semigroup argument is valid. Fixing \((1,0)\) makes the matrices upper triangular with diagonal entries \(1,w(t)\). Price reversibility gives \(|w(t)|=1\). Continuity and composition give \(w(t)=e^{i\theta t}\). If \(\theta\ne0\), the positive value \(t=\pi/|\theta|\) gives \(w(t)=-1\), forcing \(z(2t)=0\), contrary to strict price growth. The remaining continuous additive function is linear.

I reworked the curvature calculation independently. Put \(a_{\rm sc}=\sqrt m\) and \(f=a_{\rm sc}'/a_{\rm sc}\). The conformal metric gives

\[
\Gamma^0_{00}=f,\qquad
\Gamma^0_{ij}=f\delta_{ij},\qquad
\Gamma^i_{0j}=f\delta^i_j.
\]

Direct contraction yields

\[
\operatorname{Ric}_{00}=-3f',
\qquad
\operatorname{Ric}_{ii}=f'+2f^2,
\qquad
R=-\frac6m(f'+f^2).
\]

Therefore,

\[
G_{00}=3f^2,\qquad G_{ii}=-2f'-f^2.
\]

Using \(m'=2\ell\), \(\ell'=E\), and \(mE=\ell^2+J^2\),

\[
f=\frac{\ell}{m},
\qquad
f'=\frac{J^2-\ell^2}{m^2}.
\]

Consequently,

\[
G_{00}=\frac{3\ell^2}{m^2},
\qquad
G_{ii}=\frac{\ell^2-2J^2}{m^2}.
\]

The opposite streams cancel their mixed components. Each axis contributes \(E/m\) to the time component and \(E/m\) to its own spatial component. Summing gives equation (18).

Subtracting produces

\[
G-T=-\frac{3J^2}{m^2}\operatorname{diag}(1,1,1,1).
\]

Taking the Lorentzian trace gives \(6J^2/m^3\) for the residual trace and hence

\[
R=-\frac{6J^2}{m^3}.
\]

The null contraction is

\[
\operatorname{Ric}(N,N)
=-2f'+2f^2
=\frac{4\ell^2-2J^2}{m^2}.
\]

All signs, powers of \(m\), and factors agree.

For the turned example \(a=i,d=1\), the convention gives \(J=-1\), exactly as recorded in the fixture. At \(t=1/2\),

\[
m=\frac54,\quad
G_{ii}-T_{ii}=-\frac{48}{25},\quad
\operatorname{Ric}(N,N)=-\frac{16}{25}.
\]

I checked the remaining entries of Table 3 against the same closed expressions. They agree.

The aligned radiation result also follows correctly from \(m=Et^2\) and \(\tau=\sqrt E\,t^2/2\). The empty initial account is a singular metric label. The theorem expressly excludes that label through \(m>0\).

### 4.5 Pointwise loop and conformal obstruction

The Hermitian determinant is exactly \(2X^uX^v-(X^x)^2-(X^y)^2\). The polarized adjugate identity produces the stated infinitesimal action with coefficient \(1/4\).

The trace calculation in four dimensions gives

\[
2\bigl(
\langle P,Y\rangle\langle P,Z\rangle
-\langle P,P\rangle\langle Y,Z\rangle
\bigr).
\]

The three nilpotent matrices in Theorem 10 sum to the required generator, and each corresponding elementary factor has determinant one. The commutator has the stated second-order coefficient. The polynomial interpolation in `engine.py` is appropriate because the product has degree at most twelve.

For Proposition 11, writing \(\varpi=1/\Omega\), the mixed derivative constraints force the common Hessian coefficient \(\mu\) to be constant. The scalar equation reduces to

\[
2\mu\varpi=2\varpi_u\varpi_v-\varpi_x^2-\varpi_y^2.
\]

Differentiation in \(u\) cancels the \(\mu\varpi_u\) terms and gives \(\varpi_{uu}\varpi_v=0\). Wherever \(\Phi\ne0\), continuity gives a neighborhood with \(\varpi_{uu}\ne0\). Thus \(\varpi_v=0\) throughout that neighborhood and \(\Psi=0\) there.

The regularity hypothesis suffices. The proof correctly uses a neighborhood. A pointwise test of second-order metric data alone could not establish this obstruction.

### 4.6 Area recurrence, crossing curvature and remaining vacuum

The discrete area calculation can be evaluated directly:

\[
D_n=h^2\sum_{i=0}^{n-1}
\left(n-i-\frac12\right)E_i.
\]

Subtracting consecutive expressions gives

\[
D_{n+1}-D_n=hV_n+\frac12h^2E_n,
\qquad
V_{n+1}-V_n=hE_n.
\]

This confirms the interpretation as the latest half gain. The growing total of all past half gains would give a different result.

For Lipschitz power, summing the local double-integration error bound gives

\[
|D_n-\mathcal D(nh)|
\le
\frac{\Lambda h^3n(n-1)}4
+\frac{\Lambda h^3n}{6}.
\]

The manuscript's upper bound follows. Its leading coefficient is attained by the linear example as claimed. The continuous-input extension follows from uniform continuity on compact intervals.

For the crossing curvature, let \(r=\sqrt A\). Substitution into the longitudinal Ricci component gives

\[
\begin{aligned}
\operatorname{Ric}_{uu}
&=-\frac2r\left(r_{uu}-\frac{L_u}{L}r_u\right)\\
&=-\frac{A_{uu}}A+
\left(\frac1{2A^2}+\frac{L'(A)}{A L(A)}\right)A_u^2.
\end{aligned}
\]

The unwanted term vanishes identically exactly when

\[
\frac{L'}{L}=-\frac1{2A},
\qquad L=C A^{-1/2}.
\]

The trial normalization fixes \(C=1\). This calculation explains the considerable mathematical work done by A7.

Next,

\[
r_{uv}=-\frac{A_uA_v}{4A^{3/2}},
\qquad
(\log L)_{uv}=\frac{A_uA_v}{2A^2},
\]

using \(A_{uv}=0\). Hence

\[
\operatorname{Ric}_{uv}
=-(\log L)_{uv}-\frac{2r_{uv}}r=0.
\]

The transverse Ricci components vanish through \((r^2)_{uv}=0\). The remaining components are precisely \(\varphi/A\) and \(\psi/A\). The scalar curvature vanishes.

The first conserved affine current has density

\[
\sqrt{|g|}\,\frac{\varphi}{A}k^v
=LA\,\frac{\varphi}{A}\frac1L
=\varphi(u).
\]

Its longitudinal derivative is zero even for continuous input. This supports the stated flux formulation.

The transverse sectional curvature is

\[
-\frac{2r_ur_v}{Lr^2}
=-\frac{A_uA_v}{2A^{3/2}}.
\]

After both arrivals, \(A_u=-\mathsf a\) and \(A_v=-\mathsf b\), giving a negative sectional curvature. The transformation satisfies

\[
dA^2-d\zeta^2=4\mathsf a\mathsf b\,du\,dv,
\]

and

\[
d\tau=\frac{A^{-1/4}}{\sqrt{2\mathsf a\mathsf b}}\,dA.
\]

These factors reproduce the displayed Kasner metric and

\[
\mathcal K=-\frac4{9\tau^2}.
\]

The three tidal eigenvalues sum to zero and have the correct signs for the stated curvature convention.

For the worked taper,

\[
\mathcal D(2)
=\int_0^1(2-t)(1-t)\,dt
=\frac56.
\]

Thus \(A=8/3-2(5/6)=1\), each delivered total is \(1/2\), and

\[
\mathcal K=-\frac18,\qquad
(\chi_x,\chi_y,\chi_z)
=\left(\frac1{16},\frac1{16},-\frac18\right).
\]

For the five tabulated resolutions, \(1/h\) is an integer. Direct summation gives

\[
D_n=\frac56+\frac34h-\frac1{12}h^2,
\]

so

\[
A_h=1-\frac32h+\frac16h^2.
\]

All five areas, signed errors, and upward-rounded bounds in Table 4 agree with this calculation and the fixtures.

No sign or factor error was found in the crossing construction.

### 4.7 Computational companion

The strongest computational feature is `model/engine.py`'s use of second-order metric data to compute connection, Riemann, Ricci, scalar and Einstein tensors independently of the specialized curvature expressions.

Its index convention,

\[
R[l][i][j][k]=(R(e_i,e_j)e_k)^l,
\]

agrees with the manuscript. The inverse-metric derivative, connection derivative, and Ricci contraction have the correct index order.

Other useful features include:

- Direct encounter simulation with exact complex rational arithmetic.
- Independent calculation of the discrete sign from the encounter ordering.
- Separation of exact discrete device checks from floating-point smooth-wave comparisons.
- Rational upper enclosures for roots and the exponential in the convergence bounds.
- Explicit controls for metric degeneracy, incorrect normalization, altered signs, and incorrect rotations.
- Curvature controls on flat space in nontrivial coordinates and on a sphere.

The three numerical tables agree with the supplied fixture entries, including displayed rounding. The figure data and plotted mathematical expressions also agree with their respective model formulas.

The `35 checks passed` statement in `model/TESTS.txt` concerns the generated check record. The unit-test suites are separate, as the README correctly explains.

## 5. Confidence

These are subjective probabilities for the stated claims, conditional on their explicit mathematical hypotheses. For premises and identifications, I distinguish their use as definitions from their applicability to nature.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 100% | These rules are explicitly stipulated, and their elementary mathematical consequences follow. |
| C2 | 5% | My prior assessment of the complete proposed dictionary applying to independently identifiable physical encounters. No independent calibration or observation is supplied. Its use as a model definition is certain. |
| C3 | 99.99% | Direct enumeration, cancellation and linear scaling establish both results. |
| C4 | 99.9% | The clock argument, polynomial rank calculation and conformal rescaling argument all check. |
| C5 | 99.7% | The connection, rotation covariance, stability estimate and characteristic polynomial agree independently. |
| C6 | 99.99% | The continuous semigroup and strict doubling condition exclude every nonconstant diagonal phase. |
| C7 | 99.99% | Independent calculation reproduces every residual component, the trace and null contraction. |
| C8 | 99.9% | The adjugate identity, contraction and nilpotent factorization hold with the displayed factors. |
| C9 | 99.8% | The mixed-derivative integrability argument and scalar equation establish the local obstruction. |
| C10 | 99.99% | Direct weighted summation gives the recurrence, convergence and leading-order errors. |
| C11 | 99.8% | Independent curvature and coordinate calculations reproduce the field equation and surviving tides. |
| C12 | 99.8% | The two-step first-order terms agree and the finite-interval stability argument controls accumulation. |

**Work as a whole: 98%.**

This is my probability that the central conditional mathematical constructions are correct as a collection, including the numerical results at their stated precision. It excludes independent physical applicability, novelty relative to unavailable literature, and successful execution of every distributed software test.

## 6. What would change my mind

### Toward stronger acceptance

- An independently specified law of succession that determines encounter strengths and orders, with results compared against the same constructions without selecting the successful histories afterward.
- A derivation of the account-to-metric and account-to-stress conversions from a common physical principle, including an independently fixed normalization.
- A demonstration connecting the partial order generated by participant histories to the causal structure of the limiting metric.
- Independent measurements that determine the account variables and then successfully predict optical, cosmological or crossing-stream observables.
- A successful independent reproduction of the entire computational release, including the manuscript checker and mutation tests.

The last item would increase confidence in the computational distribution. The first four would substantially strengthen the physical claims.

### Toward rejection

- A counterexample satisfying the actual hypotheses of any central theorem, especially the metric uniqueness, conformal obstruction or alignment results.
- An independent curvature calculation yielding a different residual, sectional curvature or tidal sign under the explicitly stated convention.
- A demonstrated disagreement between the regenerated numerical tables and the manuscript that survives examination of precision, starting conditions and frame conventions.
- Evidence that the apparent successful physical identifications require incompatible calibrations across the three constructions.
- A stronger claim that the present premises alone imply Einstein's equations, given the demonstrated dependence on A4, A5 and A7.

The last two would primarily affect the physical interpretation. The explicit algebraic results would still require evaluation on their own merits.

## 7. Not checked

- **Execution.** I inspected the supplied Python sources, tests, fixtures and generated check record. I did not execute them. Independent confirmation requires a Python runtime and the actual distribution.
- **Distribution integrity.** The overlapping checksum strings in `MANIFEST.txt` and `SHA256SUMS` agree on inspection. I could not recompute file digests. The omitted `LICENSE` and separately described release contents prevent treating the inline collection as the exact runnable release inventory.
- **Complete floating-point regeneration.** I checked selected wave calculations and the numerical consistency of the published tables. I did not independently regenerate every trajectory coordinate, every sampled maximum or every large rational numerator and denominator.
- **PDF production.** I compared the supplied extracted text with the manuscript. Extraction loses some mathematical formatting, including the placement of conjugation bars and fractions. Confirming typography, graphics and compilation requires the rendered PDF and a TeX environment.
- **External literature.** The preceding manuscript and the cited papers and books were unavailable. I could check internal citation consistency and the stated mathematical derivations. I could not verify DOI destinations, exact cited equation numbers, priority or comprehensive novelty.
- **Physical interpretation.** No independently observed encounter history, calibrated account readings, stress measurements or optical measurements were supplied. Those would be necessary to assess the proposed ontology and its empirical predictive power.
