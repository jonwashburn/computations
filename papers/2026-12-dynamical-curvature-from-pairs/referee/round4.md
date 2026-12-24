<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T04:59:46.045182+00:00, input_sha256=9da2d6578d088e85a64ef359d1f82313e3485a51dc30a89dd75bba442f7f7b11 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes three mathematically substantial conditional constructions, together with several useful algebraic and geometric restrictions. The principal numbered theorems survive my examination, and the numerical tables agree with the supplied fixtures. The most serious error is the claim that an anisotropic modification of the crossing-stream metric describes light accompanied by a gravitational wave. That modification generally introduces additional, unphysical transverse stresses. The companion also contains an incorrect general-purpose bound for negative angular velocities. The surviving results establish representations of special relativistic geometries under substantial explicit assumptions, without establishing a physical mechanism that produces gravity.

## 2. Claims

I use PROVED for the mathematical statements under their specified hypotheses. The supplied code provides additional finite checks for many of these statements. I have inspected the code without executing it.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Reversible complex pair changes, their specified price, and compatible participant histories form the underlying model. | ASSUMED | §2, P1–P3, A1 | Explicit premises. Equal inverse price implies unit determinant modulus in two complex dimensions. Compatible histories generate a partial order. Its physical causal interpretation requires additional justification. |
| 2 | Account readings represent ray separations, slopes, clock readings, physical scale, radiation powers and transverse areas. | IDENTIFIED | Table 1, A2–A7 | Explicitly stipulated. Mathematical consistency provides support for their use as model definitions. Independent measurements of separation, elapsed time, radiation flux, area and tidal acceleration would test the physical identifications. |
| 3 | Four specified encounters produce the three slope changes in exactly 4, 16 and 4 orders. A fixed linear sequence cannot make the strength depend quadratically on an unknown account. | PROVED | Theorem 1, Proposition 14 | Arbitrary complex initial accounts and common complex amplitude \(z\), with the specified conjugate coupling and each of the four labeled operations used once. Distinct outcomes require \(zq\ne0\). The impossibility result assumes fixed finite linear changes and independently variable inputs. Both proofs hold. |
| 4 | Free flight determines the one-dimensional clock. The two-dimensional cycle satisfies an exact quadratic null relation, and nine displacements determine its metric up to scale. | PROVED | Proposition 2, Theorems 3–4 | Real accounts, both zero boundary conditions, free-flight identity for every positive \(h\), additive two-axis reading, real symmetric \(K\), and the specified displacements. The constant-scale conclusion additionally requires a smooth nondegenerate metric on a connected region, the four affine null directions and the stated Brinkmann profile independent of \(v\). A3 supplies essential information. |
| 5 | The repeated rotating device converges to a vacuum plane wave, with bounded transverse motion precisely below the stated strength threshold. | PROVED | Theorems 5–6, Proposition 7, equations (9)–(14) | \(s>0\), real \(\omega\), prescribed opposite orders, \(\lvert z\rvert^2=hs^2\), rotation through \(-\omega h\). Convergence uses common initial data, \(0<h\le1\), \(nh\le T\), componentwise Lipschitz bounds on \(p,\dot p\) and a uniform absolute row-sum bound on \(K\). The smooth profile is \(C^2\). The boundedness result concerns all rays of the continuous system for \(s\ne0\). |
| 6 | A restricted elapsed-change semigroup must be a shear. The resulting conformal cosmology satisfies the specified Einstein equation exactly for aligned amplitudes. | PROVED | Theorems 8–9, equations (15)–(21) | Continuous price-reversible semigroup on nonnegative labels, identity at zero, fixed state \((1,0)\), strictly increasing price under every doubling. Subsequently \(b\ne0,\ c\ne0,\ d=cb,\ m>0\), A4 and the complete normalization of A5. The alignment obstruction survives arbitrary multiplicative rescaling of the source. |
| 7 | A chosen infinitesimal loop has the contraction of a null stream. A single conformal factor cannot support two simultaneous opposed streams of the specified form. | PROVED | Theorem 10, Proposition 11 | Four-dimensional Minkowski product, specified Hermitian representation and generator, real small loop parameter, fixed \(P\), null \(P\) for the stream interpretation. The obstruction assumes positive three-times-differentiable \(\Omega\) on a connected open Minkowski region and exactly the stated two-component stress. The loop result is pointwise algebra. |
| 8 | The arriving-pair intensity count obeys the stated recurrence and converges to a double integral. | PROVED | Proposition 12 | Positive tick length, a fresh \((0,z_i)\) participating in its arrival tick, common shear \(U(h)\), latest half gain, zero initial readings, and nonnegative sampled power. The quantitative bounds require Lipschitz power on a finite interval. Continuity suffices for uniform convergence there. |
| 9 | The additive-area metric supports two separately conserved null streams and leaves a curved Kasner vacuum after both cease. | PROVED | Theorem 13 and subsequent derivation, equations (28)–(33) | Continuous nonnegative powers depending on their respective labels, additive area with zero initial rates, \(A>0\), equal transverse scales, and the calibrated \(L=A^{-1/2}\). The vacuum conclusion requires both arrivals to have ceased with finite positive totals and a surviving positive-area region. The observer-independent tidal values apply to unit observers in the beam plane. A7 carries much of the geometric content. |
| 10 | Opposite anisotropic transverse stretches at unchanged area and lapse describe light accompanied by a gravitational wave. | ARGUED | §8, paragraph immediately preceding Theorem 13 | False in general. The quoted change in \(\operatorname{Ric}_{uu}\) is correct. Other Einstein tensor components invalidate the proposed source interpretation. |
| 11 | Alternating the two specified nonvacuum step matrices converges to the rays of their vacuum mean. | ARGUED | §9, final paragraph | Valid on fixed finite intervals. The stated two-step consistency observation needs a stability argument to become a complete convergence proof. The necessary estimate is readily available. |
| 12 | The companion regenerates the numerical examples and checks the numbered mathematical expressions against a reference model. | ARGUED | §10, README, companion distribution | Strong static evidence for the stated sample calculations. The stored numerical tables agree. The comparison uses fixed textual references and separately written evaluations. Exact reproduction of the complete distribution remains unverified here. |

## 3. Problems

### P0 — The anisotropic crossing-stream interpretation is false

**Location:** `main.tex`, §8, immediately after equation (29). Also `pdf_text.txt`, corresponding paragraph, and `tests/test_model.py`, `test_stretching_the_plane_changes_the_source`.

The manuscript states:

> Stretching them by \(e^{F(u)}\) and \(e^{-F(u)}\) would leave \(A\) and \(L\) alone and change \(\Ric_{uu}\) from \(\varphi/A\) to \(\varphi/A-2F'^2\), which describes light accompanied by a gravitational wave.

The proposed metric is
\[
g=2L\,du\,dv-Ae^{2F(u)}dx^2-Ae^{-2F(u)}dy^2.
\]

Put \(C_\pm=\tfrac12\ln A\pm F\). Direct calculation of the diagonal transverse Ricci components gives
\[
\Ric_{ii}=\frac{e^{2C_i}}{L}
\left(2C_{i,uv}
+\frac{A_u}{A}C_{i,v}
+\frac{A_v}{A}C_{i,u}\right).
\]

Consequently,
\[
\Ric_{xx}=\frac{e^{2F}}L(A_{uv}+A_vF'),
\qquad
\Ric_{yy}=\frac{e^{-2F}}L(A_{uv}-A_vF').
\]

The paper has \(A_{uv}=0\). The two extra transverse terms therefore survive whenever \(A_vF'\ne0\). Their scalar contractions cancel, so the scalar curvature remains zero and these are also components of the Einstein tensor.

The manuscript's two-stream stress has zero transverse components. Moreover, the new transverse components have opposite signs. One is negative on a spatial direction, which excludes an interpretation as a sum of ordinary positive-energy null dust stresses.

The supplied unit test already contains a counterexample. Its data are
\[
\sqrt A=\frac32,\quad A_v=-\frac13,\quad
F=0,\quad F'=\frac13,\quad L=\frac23.
\]
They give
\[
G_{xx}=-\frac16,\qquad G_{yy}=\frac16.
\]

The test checks only
```python
self.assertEqual(e.geometry(out)["Ric"][0][0],
                 phi / r ** 2 - 2 * f * f)
```
and consequently misses the failure.

Even in a region with \(A_v=0\), the modified null density \(\varphi/A-2F'^2\) can become negative.

**Fix:** Delete the physical interpretation or solve the full anisotropic field equations, including the transverse equations and matter positivity conditions. Extend the test to inspect the full Einstein tensor.

This error does not affect Theorem 13 for the isotropic transverse metric.

### P0 — The general angular-velocity bound can be negative

**Location:** `model/calculate.py`, `rate_bound`, and its supporting documentation.

The function describes a bound valid whenever \(\omega^2>\text{strength}\). It returns as its first component
```python
strength * (1 + omega * b / b2)
```

Take the admissible parameters
\[
s^2=1,\qquad \omega=-\frac54,\qquad
\beta^2=\frac9{16}.
\]

Ignoring the negligible outward rounding of the root, this gives
\[
1+\frac{\omega}{\beta}
=1-\frac53=-\frac23.
\]

The ray starts at \(q=(1,1)\), \(p=0\), so
\[
\dot p(0)=-K(0)q=(-1,1).
\]
A negative number cannot bound its absolute components.

The manuscript's printed numerical example uses positive \(\omega\), and its bound is correct. The error affects the documented domain of the companion function.

**Fix:** Use \(\lvert\omega\rvert\) in the first bound and add a regression test for both signs of angular velocity. Alternatively, explicitly restrict the helper to nonnegative angular velocities and enforce that restriction.

### P1 — The area calibration contains the essential cancellation in the field equation

**Location:** `main.tex`, Table 1 A7, §8 equations (28)–(30), and §9.

The manuscript appropriately acknowledges the trial and its extension as assumptions. It also states:

> In the limit the acceleration of \(D\) is the arriving power. It comes from counting the latest gain of every pair present, and no equation of motion is imposed.

This is correct for the discrete count. Its relation to the field equation deserves a more explicit account.

For a general positive differentiable \(L=L(A)\), with the same transverse metric, the longitudinal Ricci component is
\[
\Ric_{uu}
=-\frac{A_{uu}}A+
\left(\frac1{2A^2}+\frac{L_A}{AL}\right)A_u^2.
\]

Obtaining precisely the assumed source \(\varphi/A\) where \(A_u\ne0\) requires
\[
\frac{L_A}{L}=-\frac1{2A}.
\]
This is exactly the functional dependence supplied by the trial.

The count determines \(A_{uu}\). The calibration eliminates an independent nonlinear term. The additive hypothesis also sets \(A_{uv}=0\), another central field-equation condition.

There is no circular mathematical proof here. There is a substantial physical assumption whose role can be made much clearer.

**Fix:** Display the general-\(L\) Ricci formula and identify the cancellation explicitly. Specify that the calibration law is assumed over the entire positive-area range used in the construction, beyond any range actually traversed in a particular trial.

### P1 — The exact twelve-step comparison needs a more precise description

**Location:** `main.tex`, §10, README under “What is computed,” `model/engine.py` under `compare_trains`, and `model/calculate.py` under `wave`.

The manuscript says:

> It runs every encounter of the device of Theorem 5 and compares the result with the turning wave exactly for twelve steps with a rational turn.

The README similarly states:

> The turning device, run encounter by encounter, and the turning wave agree exactly for twelve steps with a rational turn.

The actual theorem states that the transformed device

> follows exactly the cycle (6) with \(K=K(nh)\) at step \(n\).

The code compares the encounter device with a **discrete** kick-and-drift implementation of the rotating profile. The comparison with the continuous ray solution is a separate floating-point calculation.

The distinction matters because the manuscript itself provides a correct counterexample to exact finite-step geodesic transport.

**Fix:** Say explicitly that the twelve-step check establishes equality of two discrete implementations. Reserve “exact solution” for the analytic continuous rays and explain the floating-point evaluation used in Table 2.

### P1 — The verification claims are broader than the implemented coverage

**Location:** `README.md`, `check_paper.py`, `model/TESTS.txt`, and `tests/test_paper.py`.

The README opens with:

> This companion reproduces every number in the preprint and compares its formulas with an explicit model.

The checker describes its actual limitation more accurately:

> The comparison does not judge the surrounding prose.

The checker has a fixed list of 33 equation bodies, removes whitespace, compares them with handwritten reference strings, and invokes separately written sample computations. This is useful regression testing.

There are material limits to what it certifies.

- The mathematical interpretation of an equation is supplied by the handwritten evaluation function.
- Changes to mathematical macro definitions can change the rendered mathematics while preserving a stored equation body.
- The assumption table is checked for seven rows and selected textual fragments. Its entire scientific content is not verified.
- The anisotropic example demonstrates that a correct sampled component can coexist with a false physical conclusion.
- Some numerical observations in the prose, such as the exceptional composite-price equality at \(\lvert z\rvert=2\), are outside the explicit numerical verification.

The mutation tests are valuable controls, but they primarily establish sensitivity to the particular alterations considered.

**Fix:** Restrict the reproducibility claim to the enumerated formulas, tables, figures, sampled identities and selected prose statements. Include a coverage list identifying which scientific conclusions receive full tensor checks and which receive only component checks.

### P1 — The alternating-profile convergence argument omits accumulation and stability

**Location:** `main.tex`, §9, final paragraph, and `tests/test_model.py`, `test_balance_on_average_gives_the_same_limit`.

The text asserts convergence

> because each two steps differ from two steps with the mean matrix by order \(h^2\).

The local statement is correct. The global conclusion needs control of the repeated products.

For either fixed matrix \(K\), the cycle matrix is
\[
S_K(h)=
\begin{pmatrix}
I-h^2K&hI\\
-hK&I
\end{pmatrix}.
\]
Writing \(A_K=\begin{pmatrix}0&I\\-K&0\end{pmatrix}\), one gets
\[
S_{K_2}(h)S_{K_1}(h)
=I+2hA_{\overline K}+O(h^2),
\quad \overline K=\frac{K_1+K_2}{2}.
\]

Both two-step maps have norm at most \(1+Ch\) for small \(h\). A telescoping sum over at most \(T/(2h)\) pairs then bounds the global discrepancy by \(O(he^{CT})\). One possible unpaired step contributes \(O(h)\).

**Fix:** Add this argument and specify convergence on fixed finite intervals. The sample test supports the example.

### P2 — The metric uniqueness statement could expose two implicit algebraic steps

**Location:** `main.tex`, Theorem 4.

The polynomial argument is correct for the intended metric. The proof passes quickly from vanishing of nine polynomial coefficients to independence of nine conditions on quadratic forms.

The missing explanatory observation is that the restricted coordinate functions span
\[
1,\quad w_1,\quad w_2,\quad |w|^2,
\]
and their pairwise products span exactly the nine displayed polynomial functions.

The affine-scale argument also uses \(\Gamma^u_{\mu\nu}=0\), which requires the Brinkmann coefficient to be independent of \(v\). This holds for the fixed \(K\) and the later \(K(u)\).

**Fix:** Add the span observation and state the permitted profile dependence explicitly in the regional assertion.

### P2 — Some physical shorthand obscures the conditional character of the results

**Location:** `main.tex`, abstract, §§4, 8 and 9.

Section 9 says:

> Theorem 1 turns an order into a tide.

Theorem 1 itself establishes
\[
p\mapsto p+\sigma|z|^2q.
\]
The tidal interpretation uses A2, A3, the cycle, the metric construction and its smooth curvature calculation.

Similarly, the sentence

> Neighboring particles draw together across the beams and separate along them.

describes relative acceleration. Arbitrary initially moving neighboring particles need not immediately change their separation in the indicated sense.

Finally, “a second null label” in §4 is appropriate in the free-flight geometry. In the general metric (8), \(g^{vv}=-q^{\mathsf T}Kq\), so \(dv\) need not be null, although \(\partial_v\) is null.

**Fix:** Identify the intermediate assumptions when referring to the tide, describe tidal acceleration explicitly, and clarify which coordinate vector or covector is null.

### P2 — The generated test record uses overly broad provenance language

**Location:** `model/calculate.py`, `Record.passed`, and `model/TESTS.txt`.

All generated entries receive `[Calculated]`. Some statements are worded as universal results, including

> every finite step is null

and

> rates of p and dp/du for the ray of Table 2 are below 5.42 for every u

The first is a sampled numerical check of a theorem. The second checks a rational enclosure derived from an analytic bound supplied separately.

The manuscript captions themselves distinguish the calculated columns from the derived bounds correctly. Table 1 is appropriately marked `[Assumed]`.

**Fix:** Have the generated record distinguish sampled evaluations from checks of analytic bound enclosures. State the number of evaluated cases wherever a universal theorem is being sampled.

## 4. What is solid

### 4.1. Pair price and the complete order count

For uniformly distributed complex unit inputs in dimension two,
\[
\mathbb E(vv^\dagger)=\frac12 I.
\]
Thus the mean output squared norm less one is
\[
\mathcal P(M)=\frac12\operatorname{tr}(M^\dagger M)-1.
\]

For an invertible two-by-two matrix,
\[
\|M^{-1}\|_F^2=\frac{\|M\|_F^2}{|\det M|^2},
\]
because the adjugate preserves the sum of squared entry magnitudes. Equality of forward and inverse price therefore gives precisely \(|\det M|=1\).

For the four encounters, let \(B\) denote the running count of \(b\) minus \(b^{-1}\). At every stage
\[
r=r_0+B\bar zq.
\]
The \(a\) and \(a^{-1}\) contributions to \(p\) sum to
\[
\Delta p
=z(r_0+B_a\bar zq)-z(r_0+B_{a^{-1}}\bar zq)
=(B_a-B_{a^{-1}})|z|^2q.
\]

Place \(a\) first by cyclic rotation. Four of the six remaining arrangements put \(a^{-1}\) second or last and have zero effect. In the two remaining arrangements the intervening operation is respectively \(b\) or \(b^{-1}\), giving signs \(-1\) and \(+1\). Each rotational orbit has four elements.

The counts are exactly \(4,16,4\). The signs agree with the fixture words `abAB` and `baBA`.

At \(z=1/2\), I obtain
\[
\mathcal P_{\rm each}=\frac18,\qquad
\mathcal P_{\rm sum}=\frac12,\qquad
\mathcal P_{\rm nonzero\ composite}=\frac1{32}.
\]

All factors and signs hold. This is an order-sensitive elementary-matrix calculation, appropriately acknowledged as such in §3.

### 4.2. The scalar clock and the finite null identity

For \(p\ne0\) and \(q/p>0\), choose \(h=q/p\) and start at zero separation. The free-flight identity gives
\[
V(q,p)=\frac{hp^2}{2}=\frac{qp}{2}.
\]

For \(q/p<0\), choose \(h=-q/p\) and end at zero separation. Then
\[
-V(q,p)=\frac{hp^2}{2}=-\frac{qp}{2}.
\]

The boundary conditions settle the remaining cases. No continuity or measurability hypothesis is needed. The requirement that the identity hold for every positive flight length is essential.

Under the two-axis addition rule,
\[
2\Delta V=q_+\cdot p_+-q\cdot p
=q\cdot(p_+-p)+h|p_+|^2.
\]
Substitution gives
\[
2h\Delta V=-h^2q^{\mathsf T}Kq+h^2|p_+|^2.
\]
Since \(\Delta q=hp_+\), equation (7) follows exactly.

The manuscript also correctly distinguishes this calculation from smooth null-geodesic transport. In its example the smooth boundary-value solution is
\[
x(u)=\cos u-\cot(1)\sin u.
\]
It has \(x(0)=1,\ x(1)=0\), and
\[
\Delta v=\left[\frac{xx'}2\right]_0^1
=\frac12\cot(1).
\]
The discrete update instead gives \(\Delta V=0\).

The nine-direction argument establishes the stated pointwise quadratic form under its hypotheses. The four selected affine tangents span the tangent space, so the conformal scale is constant on the connected region.

### 4.3. Rotating plane waves and convergence

The nonzero Christoffel symbols quoted in §5 give
\[
R(\partial_i,\partial_u)\partial_u
=\sum_j K_{ij}\partial_j,
\qquad
\Ric_{uu}=\operatorname{tr}K.
\]
The sign agrees with the stated curvature convention and the transverse equation \(q''=-Kq\).

The rotating-frame transformation correctly conjugates the fixed profile into
\[
K(u)=\mathcal R(\omega u)K_0\mathcal R(-\omega u).
\]
The double angle appears in its entries. The trace vanishes identically.

For convergence, starting a step on the exact solution yields the componentwise local defects
\[
|\delta p|\le\frac12\Lambda h^2,\qquad
|\delta q|\le\frac32\Lambda h^2.
\]
Here the bound on \(\dot p\) follows from the assumed Lipschitz bound on differentiable \(p\). The propagation inequality is
\[
e_{n+1}\le[1+h(1+B)]e_n+\frac32\Lambda h^2.
\]
Summing with \(e_0=0\) and \(nh\le T\) gives
\[
e_n\le\frac32\Lambda Th\,e^{(1+B)T}.
\]
The factor \(1/2\) in the clock cancels the two-component sum, giving the stated clock error \(\rho(2M+\rho)\).

For the boundedness threshold, direct expansion of the rotating-frame characteristic determinant gives
\[
\begin{aligned}
0&=(\lambda^2+s^2-\omega^2)
(\lambda^2-s^2-\omega^2)+4\omega^2\lambda^2\\
&=(\lambda^2+\omega^2)^2-s^4.
\end{aligned}
\]
The signs, multiplicities and threshold conclusions follow. At equality the double zero eigenvalue has only one eigenvector, producing linear growth.

For the printed positive-frequency example,
\[
\nu^2=\frac{41}{16},\qquad \beta^2=\frac9{16},
\]
and the second-derivative bound is approximately \(5.4102\), safely below \(5.42\). The first-derivative bound is \(8/3\).

The coefficient multiplying \(h\) in equation (11) for Table 2 is approximately \(90.9013\). Its five upward-rounded bounds agree with the manuscript.

As a separate numerical check, ten applications of the stated cycle give approximately
\[
p_y(1)=-0.18284,
\]
while the analytic rotating-frame solution gives approximately \(-0.30598\). The difference is \(0.12314\), agreeing with the reported largest error to the printed precision for this component and endpoint.

The twelve-step rational-turn fixture correctly distinguishes its angular rate from the Table 2 rate. Its first transformed step gives
\[
p_1=(-1/4,-5/24),\qquad q_1=(15/16,43/96),
\]
in agreement with the fixture.

### 4.4. Elapsed changes and the cosmological residual

Theorem 8 is sound. The fixed idle state forces triangular form. The remaining diagonal entry is a continuous unit-circle character, hence \(w(t)=e^{i\theta t}\). The strict doubling condition excludes every nonzero \(\theta\), since \(w=-1\) at a positive label would give \(z(2t)=0\). Continuous additivity then gives \(z(t)=ct\), with \(c\ne0\).

I independently reworked the cosmological calculation.

Let \(a_{\rm scale}=\sqrt m\) and \(f=a_{\rm scale}'/a_{\rm scale}\). From the account data,
\[
m'=2\ell,\qquad \ell'=E,\qquad
mE=\ell^2+J^2.
\]
It follows that
\[
f=\frac{\ell}{m},\qquad
f'=\frac{mE-2\ell^2}{m^2}
=\frac{J^2-\ell^2}{m^2}.
\]

For the stated conformal metric and curvature convention,
\[
\Ric_{tt}=-3f',\qquad
\Ric_{ii}=f'+2f^2,\qquad
R=-\frac6m(f'+f^2).
\]
Thus
\[
G_{tt}=3f^2,\qquad
G_{ii}=-2f'-f^2.
\]

Substitution gives
\[
G_{tt}=\frac{3E}m-\frac{3J^2}{m^2},
\qquad
G_{ii}=\frac Em-\frac{3J^2}{m^2}.
\]

For one opposite pair of streams along the \(i\)th axis, summing the two stresses cancels the mixed terms and gives
\[
\frac Em(dt^2+(dx^i)^2).
\]
Summing over three axes gives the stated \(T\).

Therefore
\[
G-T=-\frac{3J^2}{m^2}I_4,\qquad
R=-\frac{6J^2}{m^3}.
\]

All signs and factors agree. In particular, the common diagonal residual is in covariant coordinate components.

The null contraction is
\[
\Ric(N,N)=G(N,N)
=\frac{4\ell^2-2J^2}{m^2}.
\]
For the turned pair at \(t=1/2\),
\[
m=\frac54,\quad \ell=\frac12,\quad J=-1,
\]
so
\[
G_{aa}-T_{aa}=-\frac{48}{25},
\qquad \Ric(N,N)=-\frac{16}{25}.
\]
The remaining Table 3 rows also agree with direct substitution.

When \(J=0\), shifting the zero of the amplitude gives \(m=Et^2\). On the expanding branch,
\[
\tau=\frac{\sqrt E\,t^2}{2},
\qquad
\rho=\frac{3E}{m^2}=\frac{3}{4\tau^2}.
\]

The source normalization is indispensable for equality. The failure of proportionality for \(J\ne0\) is stronger and independent of that normalization.

### 4.5. The pointwise loop and conformal obstruction

The normalization of the Hermitian representation is consistent:
\[
\det H(X)=2X^uX^v-(X^x)^2-(X^y)^2.
\]

Polarizing the determinant yields the matrix identity used in Theorem 10. Substitution into the four terms of
\[
4(W_XH(V)+H(V)W_X^\dagger)
\]
cancels the triple products and leaves
\[
4\langle X,V\rangle H(P)-4\langle P,V\rangle H(X).
\]
The factor \(1/4\) is correct.

The trace of the commutator of the vector maps has coefficients \(1-4+1=-2\) multiplying \(\langle P,P\rangle\langle Y,Z\rangle\), and \(4-1-1=2\) multiplying \(\langle P,Y\rangle\langle P,Z\rangle\). Equation (24) follows.

The three nilpotent matrices sum to the general traceless generator and individually square to zero. Their determinant-one factors produce the required first-order expansion. The commutator sign in equation (25) is consistent with the written matrix product.

For Proposition 11, the conformal scalar curvature formula and its factor of six agree with the manuscript's convention. The vanishing mixed Hessian components force the auxiliary \(\mu\) to be constant. Differentiating the scalar constraint then gives
\[
\varpi_{uu}\varpi_v=0.
\]
Where \(\Phi\ne0\), continuity of \(\varpi_{uu}\) supplies a neighborhood on which \(\varpi_v=0\), hence \(\Psi=0\).

This proves the stated local obstruction. It does not establish a general obstruction to opposed null dust in arbitrary metrics or arbitrary conformal coordinate systems.

### 4.6. Area memory and its numerical example

After \(k\) previous shears, an incoming pair contributes the latest half gain
\[
\frac12[(k+1)^2-k^2]h^2E_i
=(k+\tfrac12)h^2E_i.
\]
Consequently,
\[
D_n=h^2\sum_{i=0}^{n-1}(n-i-\tfrac12)E_i.
\]
Taking consecutive differences reproduces equation (26), including the factor \(1/2\).

The left-sum error is bounded by \(\Lambda Th/2\). The bound on the double integral follows by accumulating the first-integral error and the local remainder \(\Lambda h^3/6\).

For \(\varphi(t)=t\), direct summation gives
\[
D_n=\frac{T^3}{6}-\frac{T^2h}{4}+\frac{Th^2}{12}.
\]
The leading-order sharpness assertion is correct. The continuity extension follows from uniform continuity on the compact interval.

For the worked taper,
\[
\mathcal D(2)=\int_0^1(2-s)(1-s)\,ds=\frac56.
\]
Each stream delivers total \(1/2\). Thus
\[
A(2,2)=\frac83-\frac{10}6=1.
\]

At resolutions for which \(1/h\) is integral, summing the discrete taper gives
\[
D_h(2)=\frac56+\frac34h-\frac1{12}h^2,
\]
hence
\[
A_h=1-\frac32h+\frac16h^2.
\]

All five printed areas, signed errors and upward-rounded bounds in Table 4 agree with this calculation and the fixture.

### 4.7. The isotropic crossing metric and its remaining vacuum

With \(r=\sqrt A\), direct differentiation gives
\[
r_{uu}=\frac{A_{uu}}{2r}-\frac{A_u^2}{4r^3},
\qquad
\frac{L_u}{L}=-\frac{A_u}{2A}.
\]
Therefore
\[
r_{uu}-\frac{L_u}{L}r_u
=\frac{A_{uu}}{2r},
\]
and
\[
\Ric_{uu}=-\frac{A_{uu}}A=\frac{\varphi}A.
\]
The \(vv\) component follows by interchange.

For \(A_{uv}=0\),
\[
-(\ln L)_{uv}=-\frac{A_uA_v}{2A^2},
\qquad
-\frac{2r_{uv}}r=\frac{A_uA_v}{2A^2}.
\]
They cancel exactly. The transverse Ricci components vanish, and so does the scalar curvature.

The transverse sectional curvature is
\[
\mathcal K=-\frac{2r_ur_v}{Lr^2}
=-\frac{A_uA_v}{2A^{3/2}}.
\]

For the first stream the volume-weighted mixed stress component is
\[
LA\,T^v{}_u=\varphi(u).
\]
Its \(v\)-derivative vanishes. The affine tangent has covector \(du\), so the remaining transport term also vanishes. The second stream obeys the corresponding identity. Continuity of the respective powers is adequate for the stated integral conservation law.

After both arrivals stop, \(dA=-\mathsf a\,du-\mathsf b\,dv\). With \(d\zeta=\mathsf a\,du-\mathsf b\,dv\),
\[
2A^{-1/2}du\,dv
=\frac{dA^2-d\zeta^2}{2\mathsf a\mathsf b\sqrt A}.
\]
Integration of the timelike part gives
\[
\tau=\frac{4A^{3/4}}{3\sqrt{2\mathsf a\mathsf b}}.
\]
The remaining curvature becomes
\[
\mathcal K=-\frac4{9\tau^2}.
\]

The Kasner exponents and tidal eigenvalues follow with the printed signs. For the worked crossing,
\[
\tau^2=\frac{32}{9},\qquad
\mathcal K=-\frac18,\qquad
\operatorname{spec}_{\rm spatial}
=\left(\frac1{16},\frac1{16},-\frac18\right).
\]

These results agree with the supplied fixture and the observer checks in `model/calculate.py`.

### 4.8. Companion implementation and attribution

The general curvature evaluator in `model/engine.py` implements the inverse-metric derivative, lowered Christoffel symbols, differentiated connection, Riemann tensor, Ricci contraction and Einstein tensor in the manuscript's index convention. Its construction is mathematically independent of the specialized curvature identities subsequently tested.

The flat-coordinate, sphere and tensor-symmetry controls are appropriate. Rational arithmetic is used for the principal algebraic identities and metric samples. The separate floating-point wave solver uses a constant-coefficient rotating-frame system and has an independently written closed-form comparison.

The exact polynomial interpolation for the loop is justified by the maximum degree twelve of the four three-factor products. The rational exponential enclosure uses a valid geometric bound on its Taylor remainder over its documented range.

I found no printed numerical-table discrepancy against `model/fixtures.json`. The supplied `model/TESTS.txt` records 35 model checks, consistent with the generating code's structure.

The manuscript acknowledges the elementary-matrix commutator, semi-implicit Euler integration, Brinkmann coordinates, homogeneous plane waves, radiation cosmology, Lorentz-spinor representation, conformal curvature formulas, gravitational trapping and Kasner vacuum. I found no clear instance of a standard result being claimed as an original discovery without acknowledgment.

The source and PDF extraction have corresponding numbered results and numerical tables. I found no dangling internal citation keys, proof-assistant references, AI-production language or obvious internal review instructions in the manuscript. The companion contains ordinary development and testing terminology appropriate to a computational distribution.

## 5. Confidence

These probabilities express my judgment from the supplied material. For stipulated model choices, the probability concerns the accuracy and consistency of their characterization as premises. There is no empirical dataset here from which to estimate the correctness of the physical identifications.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Underlying reversible-pair model | 99.9% | The premises are explicit and algebraically consistent. |
| 2. Physical readings as stipulated model identifications | 99% | The assignments can be made consistently in the three principal examples. Their applicability to independently observed systems remains unestablished. |
| 3. Order count and fixed-linear-sequence obstruction | 99.99% | Direct enumeration by rotational classes and linear homogeneity settle both statements. |
| 4. Clock, null identity and metric uniqueness | 99.8% | The functional equation, polynomial restriction and affine scaling arguments hold for the intended profile. |
| 5. Rotating wave, convergence and threshold | 99.8% | Independent characteristic-polynomial, curvature and error calculations agree. The companion's negative-frequency helper needs correction. |
| 6. Elapsed-change classification and alignment | 99.95% | The semigroup argument and independent Einstein-tensor calculation agree. |
| 7. Pointwise loop and conformal obstruction | 99.7% | The Hermitian normalization, contraction and differentiated scalar constraint check out. |
| 8. Area-memory recurrence and convergence | 99.99% | Exact finite sums and integral remainder estimates establish the result. |
| 9. Isotropic crossing solution and residual vacuum | 99.9% | Direct curvature calculation and independent Kasner transformation agree. |
| 10. Anisotropic interpretation as written | 0.01% | Its own test data yield nonzero transverse Einstein components of opposite signs. |
| 11. Alternating-profile limit | 99.9% | A uniform finite-interval stability estimate completes the argument. |
| 12. Reproduction of the specified numerical examples | 97% | The tables, fixtures and implementation agree on inspection. I could not execute the full distribution. |

**Work as a whole: 98%.** This is my probability that the three central conditional constructions, their principal numbered mathematical propositions and their reported numerical examples survive independent verification after removal of the erroneous anisotropic interpretation and correction of the companion bound.

It is not a probability that the exchange model describes the physical origin of gravity. The supplied material provides no independent empirical basis for such an estimate.

## 6. What would change my mind

### Toward stronger acceptance

- A corrected anisotropic calculation giving the full Einstein tensor, the associated matter conditions and suitable regression tests.
- A corrected angular-velocity enclosure with explicit domain checks and negative-frequency tests.
- An independently executed reproduction of the complete distribution, including the manuscript comparison, byte comparisons and unit tests.
- A derivation of the area calibration, stress normalizations or clock identifications from independently motivated principles that remove some of A2–A7.
- A law selecting encounter histories and strengths without supplying the desired geometric profile in advance.
- An independently measured physical quantity predicted from account data, with an operational account-measurement procedure and a competing prediction against which to test it.
- A construction relating the causal order generated by participant histories to the causal order of the resulting spacetime.

The first three would strengthen the present mathematical and computational paper. The remaining items would substantially change its scientific status.

### Toward rejection

- A counterexample to any principal numbered theorem satisfying all its actual hypotheses.
- An independent tensor computation contradicting the isotropic crossing solution, the alignment residual or the rotating-wave curvature.
- A failure of the distributed code to regenerate its advertised fixtures under its reference runtime.
- Evidence that the tables were obtained using different profiles, normalizations or initial data from those specified.
- A revision that treats the stipulated geometric identifications as consequences of P1–P3 without supplying the missing derivations.

The erroneous anisotropic extension is sufficiently isolated that it does not presently warrant rejection of the central constructions.

## 7. Not checked

- I could not execute `reproduce.py`, `check_paper.py`, the fixture generator or either unit-test file. The supplied pass record is evidence of reported checks, not an independently observed run.
- I could not recompute the file hashes or establish byte-for-byte reproducibility. The inline room deliberately omits `LICENSE`, which the distributed checksum list includes. A literal reconstruction of only the supplied inline files would therefore be insufficient for the production manifest check. The omission is disclosed in `NOTE.txt`.
- I did not independently regenerate every floating-point trajectory sample, every large rational numerator and denominator, or every maximum over every refinement grid. I checked the printed tables against their fixtures and independently recalculated selected values and analytic bounds.
- I could not inspect the original rendered PDF or compile `main.tex`. Some fraction bars, conjugation marks and index positions are ambiguous in the extracted PDF text. I used the TeX source to resolve them. The optional external style and the standalone compilation fallback would need a clean compilation test.
- I could not verify external DOI destinations, bibliographic accuracy, the cited equation and chapter locations, or priority claims against the literature. The cited predecessor paper was not supplied, so its claimed light-cone and history results could not be independently reviewed as published.
- I could not inspect the referenced public repository, web page, film or omitted referee folder. Their agreement with the supplied computation cannot be assessed.
- No list of forbidden brand strings was supplied. The visible institutional and project names can be identified from the source, but compliance with an unspecified exclusion list cannot be determined.
- No experimental observations, independent account definitions or measured stress and clock calibrations were supplied. The empirical validity of the physical identifications remains unchecked.
