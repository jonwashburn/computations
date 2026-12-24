<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:10:33.362046+00:00, input_sha256=6797e8a49c9a244e3299f9bd7906d0a9e3a705143b0d42c0c41f9fccb6518c5e -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes several correct conditional mathematical constructions connecting reversible linear changes, numerical ray propagation and familiar solutions of general relativity. I found no stop-ship mathematical error in the three principal constructions or discrepancy between the printed numerical tables and the supplied fixtures. The most important scientific limitation is that the geometric and source assumptions, especially A7, already supply essential parts of the gravitational dynamics. The work therefore establishes representations of selected geometries, without establishing a physical mechanism that selects those geometries. The companion is useful as a reference implementation, subject to corrections to its exact-arithmetic and verification claims.

## 2. Claims

I use the numbering in `pdf_text.txt`, which agrees with the theorem and equation ordering in `main.tex`.

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | Reversible complex pair changes and compatible encounter lists provide the underlying mathematical framework, leaving the history undetermined. | ASSUMED | §2, P1–P3, A1 | Explicit premises. The price formula and determinant condition follow algebraically. The previous paper's broader light-cone and causal-order conclusions are cited, with insufficient material supplied to referee that previous work. |
| C2 | Account values, intensities and powers can be read as physical ray coordinates, clocks, metric scales and light-stream stresses. | IDENTIFIED | Table 1, A2–A7 | Explicitly admitted. Mathematical consistency supports their use in these examples. Independent measurements of ray positions, affine intervals, lengths, stress and tidal accelerations would test physical applicability. No such measurements are supplied. |
| C3 | Four specified encounters produce exactly the claimed order-dependent shear, while a fixed linear sequence cannot obtain its strength from an arbitrary stored source amplitude. | PROVED | Theorem 1, Proposition 14 | For complex \(q,p,r,z\), the four labelled operations of (3), each used once, give the stated counts. Distinct effects require \(zq\ne0\). The impossibility result requires fixed, finite, state-independent linear operations and unrestricted input amplitudes. Both proofs hold. |
| C4 | Free-flight calibration fixes the one-axis clock, the two-axis cycle is exactly null at its starting event, and nine prescribed directions determine the metric up to scale. | PROVED | Proposition 2, Theorems 3–4 | Real accounts, both zero conditions, every positive free-flight interval, additive two-axis readings, real symmetric \(K\), and \(h>0\) are essential. The constant-scale conclusion additionally requires a smooth nondegenerate metric on a connected region, the four stated affine directions, and the prescribed Brinkmann profile independent of \(v\). The latter qualification should appear in the theorem statement. |
| C5 | The repeated device converges to a rotating vacuum plane wave, with the stated criterion for bounded rays. | PROVED | §5, Theorems 5–6, Proposition 7 | Fixed \(s>0\), real \(\omega\), \(|z|^2=hs^2\), opposite orders, prescribed drift and turn. The error theorem requires identical initial data, finite \(T\), \(0<h\le1\), \(nh\le T\), componentwise Lipschitz bounds on \(p,\dot p\), and bounded absolute row sums of \(K\). The clock estimate also requires the stated \(M,\rho\). The smooth curvature calculation assumes symmetric \(C^2\) profiles depending on \(u\). The boundedness threshold is for the smooth system with \(s\ne0\). All hold. |
| C6 | The elapsed-change hypotheses force a shear, and the resulting conformal metric satisfies the specified radiation equation exactly for aligned amplitudes. | PROVED | Theorems 8–9, (15)–(21) | A continuous price-reversible semigroup on \(t\ge0\), identity at zero, fixed state \((1,0)\), and strict price increase upon every positive doubling are required. Subsequently \(b,c\ne0\), \(d=cb\), \(t\in\mathbb R\), \(m>0\), and A4–A5 are required. The alignment criterion and residual are correct. Equality uses the chosen stress normalization. |
| C7 | A prescribed family of generators gives a twelve-change loop whose leading commutator has the claimed null-stream contraction. | PROVED | Theorem 10, (22)–(25) | Four-dimensional real Minkowski vectors, the stated Hermitian representation, fixed \(P\), prescribed \(W_X\), and small real \(t\). The null-stream specialization requires null \(P\). The calculation is correct at one point. A6 supplies the generator. |
| C8 | One conformal factor cannot support simultaneous opposed streams of the specified pure null form. | PROVED | Proposition 11 | Positive three-times differentiable \(\Omega\) on a connected open Minkowski domain and exactly \(G=\Phi\,du^2+\Psi\,dv^2\). The conclusion is pointwise \(\Phi\Psi=0\). The proof holds without assuming that either coefficient has a particular sign. |
| C9 | The latest half gains of arriving pairs give the stated recurrence and converge uniformly to a double integral. | PROVED | Proposition 12, (26)–(27) | Positive tick size, a fresh pair at every tick, the new pair included in that tick's shear, zero initial readings, and \(E_i=\varphi(ih)\ge0\). A Lipschitz bound on a finite interval gives the explicit rates. Continuity suffices for uniform convergence there. |
| C10 | Two additive area deficits and the calibrated longitudinal factor produce separately conserved null streams and a curved Kasner vacuum after both inputs cease. | PROVED | Theorem 13, (28)–(33), subsequent argument | Continuous nonnegative powers, zero initial rates, additive area, \(A>0\), equal transverse factors, \(L=A^{-1/2}\), and the stresses of A7. The vacuum conclusion requires both arrivals to have ceased, finite positive totals and a surviving positive-area region. The observer-independent tidal values apply to unit velocities in the beam plane. A7 carries the crucial geometric restrictions. |
| C11 | Alternating two individually nonvacuum profiles can converge to a vacuum ray evolution. | ARGUED | §9, final paragraph | Valid for the stated bounded constant matrices, equal alternating step sizes, fixed initial data and a fixed finite interval. The prose gives the essential consistency and stability estimates. It establishes a ray limit, without a curvature-convergence theorem for the alternating profiles. |
| C12 | The supplied computational distribution reproduces the numerical examples and makes finite checks of all 33 numbered equations. | ARGUED | §10, `README.md`, computational files | The implementation and fixtures provide substantial evidence. The calculations and comparison design are inspectable. Execution and byte-for-byte regeneration could not be independently established from the inline material. Some verification guarantees are broader than the implemented checks. |

## 3. Problems

### P0 — Stop-ship

**None established in the principal mathematical results or published numerical tables.**

The qualifications below matter for the scope of the conclusions and for reuse of the computational package.

### P1 — Important revisions

**P1.1 — The assumption inventory is incomplete as a summary of the selection hypotheses.**

**Location:** `main.tex`, §2 immediately before Table 1, §6 Theorem 8, §8 opening paragraphs, §9.

The manuscript says:

> “Table 1 lists what else we put in.”

Theorem 8 additionally assumes:

> “Suppose the state \((1,0)\), with an empty second account, never changes. Suppose also that doubling any elapsed label \(t>0\) strictly raises the price.”

Continuity and the semigroup law are additional requirements. These select a highly restricted family of allowed pair changes. The common arrival ticks and synchronized shears of disjoint pairs in §8 also require a prescribed schedule beyond the partial order supplied by P3.

These assumptions are visible locally. There is no concealed step in the proofs. The problem is that Table 1 presents itself as the comprehensive inventory, and the abstract and conclusion rely on that presentation.

**Fix:** Extend A1 or add a separate row listing the elapsed-change selection conditions and the synchronized arrival schedule. Distinguish the conditions needed to characterize the shear from those needed merely to choose it as an example.

---

**P1.2 — The global conclusion of Theorem 4 needs an explicit restriction on the profile.**

**Location:** `main.tex`, §4, Theorem 4.

The theorem concludes:

> “If a smooth metric has this property at every event of a connected region … the multiple is constant.”

The proof uses:

> “For (8), with \(K\) constant or a function of \(u\) alone, \(u\) is affine because \(\Gamma^u_{\mu\nu}=0\).”

That restriction is consistent with the manuscript's intended application. It matters if the theorem is read as allowing the quadratic coefficient to be selected independently at each event.

For example, on a domain excluding \(q=0\), allow the event-dependent matrix
\[
K=\frac{2cv}{|q|^2}I,\qquad c\ne0.
\]
Then \(H=q^{\mathsf T}Kq=2cv\). Write
\[
g_0=2\,du\,dv+H\,du^2-|dq|^2,
\qquad g=e^{cu}g_0.
\]
The nine null directions are unchanged. For \(g_0\),
\[
\Gamma^u_{uu}=-\frac12H_v=-c.
\]
The conformal transformation adds \(c\) to the \(u\)-geodesic coefficient along null tangents with \(du/ds=1\). Thus \(u\) is affine for \(g\) although the multiplier varies.

The example lies outside the fixed-profile construction in the paper. It identifies exactly why the qualification matters.

**Fix:** State \(K=K(u)\) in the global clause of Theorem 4. The weaker condition \(\partial_v H=0\) would also suffice for the argument.

---

**P1.3 — The exact-arithmetic guarantee is too broad for the public metric-jet interface.**

**Location:** `model/engine.py`, module description, `Jet.__init__`, `Jet.compose`, `geometry`.

The module claims:

> “Integer and rational input gives rational output wherever the paper states an identity.”

`Jet.__init__` converts the value to a `Fraction`, while supplied derivative arrays are retained directly:

```python
self.v = Q(v)
self.d = d or (Q(0),) * 4
self.h = h or tuple((Q(0),) * 4 for _ in range(4))
```

In `geometry`, the first-kind connection and its derivatives contain expressions of the form

```python
(g[k][i].d[j] + g[k][j].d[i] - g[i][j].d[k]) / 2
```

If all three entries are ordinary integers, Python evaluates this division in floating point. Subsequent multiplication by a `Fraction` does not restore exactness.

A concrete test case is the aligned conformal metric at an event with \(m=9,\dot m=6,\ddot m=2\). Supply all 16 components as explicit jets with integer derivative arrays, including integer zero arrays. Its exact \(G_{tt}\) is \(1/3\). The present arithmetic path can return a floating approximation.

The constructors used for the published tables appear to supply rational derivative data correctly. I found no resulting table error.

**Fix:** Convert every supplied first and second derivative to `Q` on construction. Add a test that supplies raw integer derivative arrays and verifies both the value and the type of a nonintegral Einstein component.

---

**P1.4 — The manuscript checker establishes a weaker form of textual equality than its documentation suggests.**

**Location:** `check_paper.py`, `compact`, `body`, `macros`, `check`; `README.md`, “What this does not show”; `main.tex`, §10.

The README says:

> “The text comparison confirms that formulas, macros and quoted values are unchanged.”

The actual normalization is:

```python
def compact(text):
    return "".join(text.split())
```

This removes whitespace that can delimit TeX control words. For example, the source expression `q\cdot p` and `q\cdotp` have the same compact representation, although their TeX tokens differ.

The equation inventory is obtained from labels matching `eq:...`. An additional unlabelled numbered equation would fall outside that inventory. The macro checks likewise cover a specified set of definitions and a limited list of prohibited definition commands.

The formula evaluations are separately written Python transcriptions. This is a sensible finite regression strategy, but the correspondence between a TeX expression and its Python evaluation is maintained manually.

**Fix:** Describe the comparison as whitespace-normalized source matching against manually transcribed evaluations. Preserve control-word boundaries in the comparison, count actual numbered equation environments, and add mutation tests covering those boundaries and unlabelled equations.

---

**P1.5 — A few reported checks assert stronger numerical facts than their actual predicates establish.**

**Location:** `model/calculate.py`, `wave`, `expansion`; `model/TESTS.txt`.

Examples:

- The record reports that the slow squared frequency is exactly \(-3/4\). The corresponding predicate checks only that it is negative.
- The record reports an idle-state price reduction from \(1/2\) to \(1/5\). Its predicate checks a strict reduction, without checking those two values.
- The record reports a sampled radius at most \(5/3\). The predicate checks a four-decimal rounded quantity against `1.6667`.

All three reported values are supported independently by the mathematics. The deficiency is in the specificity of the automated checks.

**Fix:** Compare the first two quantities directly with exact fractions. Compare the unrounded radius with \(5/3\) using a declared floating-point tolerance, then round for presentation.

### P2 — Minor polish

**P2.1 — Clarify the meaning of a finite null step.**

**Location:** `main.tex`, abstract, §§1 and 4.

The early wording,

> “each finite step satisfies the null relation of the metric exactly,”

is defensible because §4 explicitly says,

> “A finite step is therefore not in general the chord of a null geodesic of the smooth metric.”

The latter qualification is important enough to include at the first occurrence. The exact result concerns the quadratic form evaluated at the starting event.

**Fix:** Add “evaluated at its starting event” in §1.

**P2.2 — Clarify the physical scope of the area-counting statement.**

**Location:** `main.tex`, §8, following Proposition 12.

The statement

> “no equation of motion is imposed”

is accurate for the separate macroscopic variable \(D\). The microscopic shear evolution, arrival timing, latest-gain reading and subsequent area rule are imposed.

**Fix:** Say that no separate differential equation for \(D\) is imposed. This would agree with the later, accurate explanation that two parts of A7 perform work otherwise done by field equations.

**P2.3 — Distinguish ambient sectional curvature from the intrinsic curvature of a transverse surface.**

**Location:** `main.tex`, Theorem 13, (31).

The formula explicitly defines the correct spacetime sectional curvature. A surface of constant \(u,v\), equipped with its induced metric, is intrinsically flat. The phrase “curvature of the transverse plane” can be read either way.

**Fix:** Call \(\mathcal K\) the spacetime sectional curvature of the transverse tangent plane.

**P2.4 — State the mild differentiability assumptions for the supplementary metric variations.**

**Location:** `main.tex`, §8, stretched transverse metric and general \(L(A)\).

The displayed curvature comparisons require sufficient derivatives of \(F\) and \(L\). The ordinary classical calculation is justified by \(F\in C^2\) and positive \(L\in C^2\) on the relevant area range.

**Fix:** State these conditions when introducing the variations.

**P2.5 — Make the domain of the tabulated wave bound explicit in the reusable helper.**

**Location:** `model/calculate.py`, `train_bound`.

The function accepts a variable `strength` while always using the Lipschitz constant established for the particular Table 2 ray. Changing the strength need not preserve that constant.

**Fix:** Restrict the helper to the tabulated case or supply the Lipschitz constant as an explicit argument. The existing table calculation is valid.

**P2.6 — Clarify ancillary terminology and output coverage.**

**Location:** `README.md`, `model/engine.py`, `main.tex` §10.

The README mentions a web page and film that are outside the supplied distribution. The engine uses “ports” and “reports” where the paper generally uses accounts and Hermitian matrices. The Figure 2 checker verifies plot expressions, ranges and sample evaluations. It does not regenerate a rendered figure.

**Fix:** Mark the additional media as external, align the terminology, and describe the figure verification precisely.

### Attribution, provenance and editorial checks

I found no demonstrated appropriation of a standard result as an original discovery. The manuscript credits the elementary-matrix commutator, semi-implicit Euler integration, Brinkmann coordinates, homogeneous plane waves, related trapping results, radiation cosmology, the Hermitian Lorentz representation, conformal curvature formulas and the Kasner vacuum.

The actual scope of the cited publications remains unverified.

The seven table and figure captions have appropriate provenance tags in `main.tex` and `pdf_text.txt`. In particular, the numerical error columns and the derived bound columns are distinguished. A5 and A7 explicitly acknowledge their normalization and geometric inputs.

I found no Lean, proof-assistant or AI-generation references in the manuscript. The named institutional style file and affiliation are visible. No prohibited-brand list was supplied against which to classify them. All internal citation keys appear to have bibliography entries.

## 4. What is solid

### 4.1 Price reversibility and the order theorem

I independently reconstructed the calculation.

For uniformly distributed complex unit vectors \(v\),
\[
\mathbb E[vv^\dagger]=\frac12I.
\]
Consequently,
\[
\mathbb E\|Mv\|^2=\frac12\operatorname{tr}(M^\dagger M).
\]

For an invertible two-by-two matrix, the adjugate has the same squared Frobenius norm as the original matrix. Therefore
\[
\mathcal P(M^{-1})+1
=\frac{\mathcal P(M)+1}{|\det M|^2}.
\]
Since \(\mathcal P(M)+1>0\), equal prices are equivalent to \(|\det M|=1\).

For the four moves, write \(A=a^{-1}\), \(B=b^{-1}\) and let \(\beta\) be the running signed count of \(b,B\). Then
\[
r=r_0+\beta\bar zq
\]
and
\[
\begin{aligned}
\Delta p
&=z(r_0+\beta_a\bar zq)
-z(r_0+\beta_A\bar zq)\\
&=(\beta_a-\beta_A)|z|^2q.
\end{aligned}
\]

With \(a\) placed first, the six representatives give:

| Order | \(\sigma\) |
|---|---:|
| `abAB` | \(-1\) |
| `abBA` | \(0\) |
| `aAbB` | \(0\) |
| `aABb` | \(0\) |
| `aBbA` | \(0\) |
| `aBAb` | \(+1\) |

Each has four distinct cyclic rotations, preserving the signed level difference. The resulting counts are \(4,16,4\).

At \(z=1/2\), the individual price is \(1/8\), the four prices sum to \(1/2\), and the nonzero composite price is \(1/32\). These agree with the fixtures.

**Every sign and factor holds.**

Proposition 14 is also correct. The composition of fixed linear maps is linear, while \(|s|^2q\) scales cubically under common real rescaling of \(s,q\). The result leaves room for state-dependent selection rules or nonlinear prepared inputs.

### 4.2 Clock, metric and rotating wave

The one-direction clock proof requires no continuity hypothesis. For \(p\ne0\), a positive free-flight interval either connects the origin to \(q\) or connects \(q\) to the origin. Both cases force \(V=qp/2\). The two zero conditions handle the remaining cases.

The additional two-axis sum rule really is necessary. The manuscript's proposed invariant \((q_1p_2-q_2p_1)^2\) confirms this.

For the finite step,
\[
2\Delta V
=q\cdot(p_+-p)+(q_+-q)\cdot p_+
=-h q^{\mathsf T}Kq+h|p_+|^2.
\]
Multiplication by \(h\) yields (7), including the positive sign of the \(K\) term.

The finite-chord example is correct. A smooth trajectory satisfying \(x(0)=1,x(1)=0\) obeys
\[
x(u)=\cos u-\cot(1)\sin u.
\]
Its initial slope is \(-\cot1\), giving \(\Delta v=\cot(1)/2\).

The nine-direction calculation correctly leaves one dimension in the space of ten quadratic coefficients. Its polynomial argument eliminates five coefficients on the first axis, three on the second and the remaining cross coefficient at \((1,1)\).

For the smooth wave, putting \(H=q^{\mathsf T}Kq\) gives
\[
\Gamma^i_{uu}=\tfrac12H_i,\qquad
\Gamma^v_{ui}=\tfrac12H_i,\qquad
\Gamma^v_{uu}=\tfrac12H_u.
\]
The \(v\)-component derivative terms cancel in \(R(\partial_i,\partial_u)\partial_u\). The transverse components are \(K_{ij}\), so \(\operatorname{Ric}_{uu}=\operatorname{tr}K\). The sign convention agrees with `engine.geometry`.

The device conjugation gives the displayed double-angle matrix exactly. In the rotating coordinates the characteristic determinant is
\[
\begin{aligned}
&(\lambda^2+s^2-\omega^2)
(\lambda^2-s^2-\omega^2)+4\omega^2\lambda^2\\
&=(\lambda^2+\omega^2)^2-s^4.
\end{aligned}
\]
The distinct imaginary, defective zero and real-root regimes follow as claimed. At the threshold the explicit solution \(\xi=(\omega u,1)\) demonstrates linear growth.

The convergence proof is sound. The local slope error is bounded by \(\Lambda h^2/2\). The local position error is at most \(3\Lambda h^2/2\), since Lipschitz continuity of \(p\) bounds its derivative by \(\Lambda\). The maximum-component error obeys
\[
e_{n+1}\le[1+h(1+B)]e_n+\tfrac32\Lambda h^2.
\]
Iteration gives (11). The two-axis factor in the clock estimate is canceled by the clock's factor \(1/2\).

For Table 2,
\[
\nu=\frac{\sqrt{41}}4,\qquad \beta=\frac34,
\]
and the second-derivative amplitude bound is approximately \(5.4102<5.42\). The first-derivative bound is \(8/3\).

As a manual numerical check, the ten-step trajectory gives approximately \(p_y(1)=-0.18284\), while the closed form gives approximately \(-0.30598\). Their difference is \(0.12314\), consistent with the reported largest error.

The exact rational-turn run is correctly distinguished from the floating-point convergence experiment. Its turning rate is \(4\arctan(3/4)\), whereas Table 2 uses \(5/4\).

### 4.3 Independent reconstruction of the expanding-pair calculation

The elapsed-change proof is valid. The fixed state forces upper-triangular matrices with diagonal \(1,w(t)\), price reversibility gives \(|w|=1\), and continuity plus composition makes \(w\) a continuous unit-circle character. A nonconstant character reaches \(-1\) at a positive label, contradicting strict price growth on doubling. The remaining continuous additive off-diagonal entry is \(ct\).

For the subsequent metric calculation, define
\[
m=|a+td|^2,\quad E=|d|^2,\quad
\ell=\operatorname{Re}(\overline{a+td}\,d).
\]
Then
\[
m'=2\ell,\qquad \ell'=E,\qquad
mE=\ell^2+J^2.
\]

Set \(f=m'/(2m)\). For \(g=m\eta\) with the prescribed signature,
\[
\Gamma^t_{tt}=f,\qquad
\Gamma^t_{ii}=f,\qquad
\Gamma^i_{ti}=f.
\]
Direct contraction gives
\[
\operatorname{Ric}_{tt}=-3f',\qquad
\operatorname{Ric}_{ii}=f'+2f^2,
\]
hence
\[
R=-\frac6m(f'+f^2),\qquad
G_{tt}=3f^2,\qquad G_{ii}=-2f'-f^2.
\]

Substituting
\[
f=\frac{\ell}{m},\qquad
f'=\frac{J^2-\ell^2}{m^2}
\]
yields
\[
G_{tt}=\frac{3\ell^2}{m^2},\qquad
G_{ii}=\frac{\ell^2-2J^2}{m^2}.
\]

For each opposite pair of streams, the mixed time-space terms cancel. Each axis contributes \(E/m\) to the time component and \(E/m\) to its corresponding spatial component. Therefore
\[
T=\frac Em\operatorname{diag}(3,1,1,1).
\]
Subtracting gives
\[
G-T=-\frac{3J^2}{m^2}I_4,\qquad
R=-\frac{6J^2}{m^3}.
\]

For a null \(N=(1,\hat n)\),
\[
\operatorname{Ric}(N,N)
=G(N,N)
=\frac{4\ell^2-2J^2}{m^2}.
\]

The negative sign near the turned pair's minimum is correct. The covariant diagonal residual having four equal entries is also correct for this signature.

At \(a=i,d=1,t=1/2\),
\[
m=\frac54,\qquad J=-1,\qquad \ell=\frac12,
\]
so
\[
G_{ii}-T_{ii}=-\frac{48}{25},\qquad
\operatorname{Ric}(N,N)=-\frac{16}{25}.
\]
Both match Table 3.

For the aligned expanding branch, \(m=Et^2\) and \(\tau=\sqrt E\,t^2/2\), giving
\[
\rho=\frac{3E}{m^2}=\frac{3}{4\tau^2}.
\]

**Every sign, factor and normalization in this derivation holds under A4–A5.** The normalization is physically consequential. Replacing \(T\) by \(CT\) generally destroys equality even for aligned pairs, as the companion correctly tests.

One must exclude \(m=0\), including the label of an empty initial first account. The manuscript does so.

### 4.4 Loop and conformal obstruction

The Hermitian determinant has the correct factor of two in the null coordinates. Polarization gives
\[
AB^\sharp+BA^\sharp=2\langle A,B\rangle I.
\]
Applying this identity to the four matrix products in Theorem 10(i) cancels the cubic terms and gives precisely the factor \(1/4\) used in \(W_X\).

Expanding the commutator and tracing over four dimensions leaves
\[
2\langle P,Y\rangle\langle P,Z\rangle
-2\langle P,P\rangle\langle Y,Z\rangle.
\]
The sign and dimension-dependent coefficient are correct.

The three matrices in the nilpotent decomposition each square to zero and sum to \(W_X\). Their elementary factors have determinant one. The square-loop expansion follows by multiplying the ordinary commutator difference by the inverse factors.

This establishes an algebraic curvature contraction. It supplies no parallel transport law between neighboring points. The manuscript explicitly recognizes that limitation.

For Proposition 11, the conformal Hessian argument works. The vanishing mixed derivatives force \(\mu\) to be constant. Since \(\Box_\eta\varpi=4\mu\), vanishing scalar curvature gives
\[
2\mu\varpi
=2\varpi_u\varpi_v-\varpi_x^2-\varpi_y^2.
\]
Differentiation in \(u\) cancels the terms containing \(\mu\varpi_u\), leaving
\[
\varpi_{uu}\varpi_v=0.
\]
A nonzero \(\Phi\) consequently forces \(\varpi_v=0\) locally, and hence \(\Psi=0\) there. The regularity supplied suffices.

### 4.5 Independent reconstruction of the crossing-stream calculation

The half-gain reading after \(n\) ticks can be written directly as
\[
D_n=h^2\sum_{i=0}^{n-1}\left(n-i-\frac12\right)E_i.
\]
Subtracting successive expressions gives
\[
D_{n+1}-D_n=hV_n+\frac12h^2E_n.
\]

For Lipschitz power, comparison with its left-endpoint step approximation gives
\[
|V_n-I(nh)|\le\frac12\Lambda nh^2.
\]
Summation of the corresponding double-integral errors gives, in fact, the slightly stronger bound at \(t=nh\),
\[
|D_n-\mathcal D(t)|
\le\Lambda\left(\frac{t^2h}{4}-\frac{th^2}{12}\right).
\]
The published bound is therefore valid. For \(\varphi(t)=t\), the signed error is
\[
D_n-\mathcal D(t)
=-\frac{t^2h}{4}+\frac{th^2}{12},
\]
as printed. Uniform continuity proves the weaker convergence claim for continuous powers.

For the geometry, put \(r=\sqrt A\). The connection given in Theorem 13 yields
\[
\operatorname{Ric}_{uu}
=-\frac2r\left(r_{uu}-\frac{L_u}{L}r_u\right).
\]
Using \(L=1/r\),
\[
r_{uu}-\frac{L_u}{L}r_u
=r_{uu}+\frac{r_u^2}{r}
=\frac{A_{uu}}{2r}.
\]
Thus
\[
\operatorname{Ric}_{uu}=-\frac{A_{uu}}A=\frac{\varphi}{A}.
\]

With \(A_{uv}=0\),
\[
-(\ln L)_{uv}=-\frac{A_uA_v}{2A^2},
\qquad
-\frac{2r_{uv}}r=\frac{A_uA_v}{2A^2},
\]
so the mixed component cancels. The transverse Ricci components vanish because they equal \(A_{uv}/L\).

For the first stream the nonzero mixed stress component is
\[
T^v{}_u=\frac{\varphi}{AL}.
\]
The volume factor is \(LA\), so its densitized flux is simply \(\varphi(u)\). Its derivative along \(v\) vanishes, including in the weak sense for continuous power. The second stream follows by exchange.

The transverse sectional curvature is
\[
\mathcal K=-\frac{2r_ur_v}{Lr^2}
=-\frac{A_uA_v}{2A^{3/2}}.
\]
After the arrivals cease, writing the totals as \(\mathsf a,\mathsf b\),
\[
dA=-\mathsf a\,du-\mathsf b\,dv,\qquad
d\zeta=\mathsf a\,du-\mathsf b\,dv.
\]
It follows that
\[
2A^{-1/2}du\,dv
=\frac{dA^2-d\zeta^2}{2\mathsf a\mathsf b\sqrt A}.
\]
Integrating the time coefficient gives
\[
\tau=\frac{4A^{3/4}}{3\sqrt{2\mathsf a\mathsf b}},
\qquad
\mathcal K=-\frac4{9\tau^2}.
\]
The Kasner exponents and tidal values \((2,2,-4)/(9\tau^2)\) follow with the stated signs.

**Every sign and factor holds.**

The critical physical assumption can also be isolated exactly. For arbitrary positive \(L(A)\),
\[
\operatorname{Ric}_{uu}
=\frac{\varphi}{A}
+\left(\frac1{2A^2}+\frac{L'}{AL}\right)A_u^2.
\]
Eliminating the extra term for every area requires
\[
\frac{L'}L=-\frac1{2A}.
\]
This is precisely the calibrated law postulated for universal use in A7. The manuscript deserves credit for explicitly identifying this dependence.

### 4.6 Numerical tables and companion

For the worked crossing,
\[
\mathcal D(2)=\int_0^1(2-t)(1-t)\,dt=\frac56.
\]
The resulting area, curvature and tidal values are
\[
A=1,\qquad
\mathcal K=-\frac18,\qquad
(\chi_x,\chi_y,\chi_z)=
\left(\frac1{16},\frac1{16},-\frac18\right).
\]

For the tabulated grids, \(1/h\) is an integer. Exact summation gives
\[
A_h=1-\frac32h+\frac16h^2.
\]
This reproduces all five area and signed-error entries in Table 4. The upper bounds are rounded in the correct direction.

| Material | Finding |
|---|---|
| Table 2 | All five error and bound entries agree with `wave.convergence`. The analytic constants and a manual trajectory calculation support the table. |
| Table 3 | All entries agree with `expansion.table` and the closed-form calculation. |
| Table 4 | All entries agree with `crossing.refinement` and independent rational summation. |
| Figure 1 | Encounter order, slope signs and prices agree with the order fixtures. |
| Figure 2 | The four plotted expressions and aligned zero-residual line agree with the derived formulas. |
| Figure 3 | The marked event, area and post-arrival region agree with the worked example. |
| `model/TESTS.txt` | The 35 recorded checks correspond to the model-generation code. The record is distinct from the unit-test suite. |

The general curvature engine implements the inverse metric derivative, Christoffel symbols, differentiated Christoffel symbols, full curvature and contractions in an internally consistent index order. The flat-coordinate, sphere and curvature-symmetry controls are useful.

The rational square-root enclosure and exponential-tail enclosure are mathematically valid for their stated ranges. The sampled floating-point wave calculation is sensibly cross-checked against an independently expressed closed solution.

The computational evidence is strongest where curvature is obtained from metric derivatives and compared with independently written closed expressions. It is weakest where the checker simply evaluates a transcription of the same formula at a single convenient input.

## 5. Confidence

These are subjective probabilities based on the supplied material. For stipulated premises, the probability concerns their faithful and internally consistent use. For the physical identification, it concerns literal applicability to nature.

| Claim | Confidence | Reason |
|---|---:|---|
| C1 | 99.9% | The price and order framework is internally consistent, and its freedom of history selection is apparent. |
| C2 | 5% | The specific joint physical identification has no independent experimental support in the supplied material. This is a subjective prior. |
| C3 | 99.99% | Direct exhaustive algebra and linear homogeneity establish both results. |
| C4 | 99.8% | The clock, finite null identity and rank argument hold. The global scale statement needs the intended profile restriction. |
| C5 | 99.8% | Independent derivation confirms the matrix conjugation, characteristic polynomial, curvature and error estimates. |
| C6 | 99.95% | Direct conformal curvature calculation recovers the complete residual and radiation density. |
| C7 | 99.8% | The polarized determinant identity, contraction and nilpotent decomposition check out. |
| C8 | 99.8% | The conformal obstruction follows from local differential identities with sufficient regularity. |
| C9 | 99.99% | Exact weighted summation proves the recurrence and confirms the error bounds. |
| C10 | 99.9% | Independent calculation confirms the source, conservation, sectional curvature and Kasner transformation. |
| C11 | 99.5% | The two-step consistency argument and finite-interval stability estimate suffice. |
| C12 | 94% | Static inspection and numerical agreement are strong, but execution remains unverified and several general verification claims need qualification. |

**Confidence in the work as a whole: 97%.**

Here “the work as a whole” means the principal conditional mathematical results and the numerical examples of this edition, within the explicitly prescribed geometries and physical readings. It excludes empirical validity, derivation of general gravity, completeness of the external bibliography and unrestricted correctness of the software interface.

## 6. What would change my mind

### Toward a stronger verdict

- An independently specified encounter-selection law that produces the required orders, strengths and phase alignment without selecting them using the desired curvature.
- A derivation of the additive area rule, synchronized arrival schedule and universal longitudinal factor from more primitive encounter dynamics.
- A construction matching the participants' causal order to the causal order of the emergent metric.
- Independent physical measurements linking account readings to lengths, affine parameters, energy fluxes and tidal accelerations, with normalizations fixed before comparison.
- A successful independent reproduction from the complete distribution, together with the exact-arithmetic and checker revisions described above.

The strongest single scientific improvement would be a derivation of A7's essential geometric restrictions from a common microscopic law that also accounts for the wave and radiation constructions.

### Toward rejection

- A counterexample satisfying the actual fixed-profile, semigroup or positive-area hypotheses of a principal theorem.
- An independent symbolic curvature calculation contradicting one of the residual, null Ricci or sectional-curvature formulas under the stated convention.
- A reproducible disagreement between the distributed program and a published numerical table.
- Evidence that the physical assumptions were calibrated against the desired Einstein tensor while being presented as independently derived predictions.
- A demonstrated failure to distinguish the prescribed starting-event null relation from physical propagation along a smooth null geodesic.

The last two concerns are substantially mitigated by the qualifications already present in the manuscript.

## 7. Not checked

- **Execution and regeneration.** No interpreter or execution environment was supplied. I could not run `reproduce.py`, the model generator, the manuscript checker or the unit tests. I would need a complete filesystem distribution and a supported Python runtime.
- **File integrity.** The digest strings common to `MANIFEST.txt` and `SHA256SUMS` agree by inspection. I did not calculate any digest or verify actual byte lengths. The omitted license and referee directory prevent checking the complete release from these texts.
- **All floating-point samples.** I inspected the algorithms, analytical solutions, stored tracks and reported maxima. I did not independently recompute every sampled trajectory component, every matrix-exponential evaluation or every convergence maximum.
- **Typesetting.** I compared the supplied TeX and extracted PDF text. The binary PDF and optional institutional style file were absent. I could not inspect rendered mathematical accents, figure placement, visual clipping or fallback compilation. Apparent missing overbars in extracted text alone are insufficient evidence of a typesetting error.
- **Bibliography and priority.** The cited publications and predecessor preprint were unavailable. I could not authenticate DOI resolutions, verify equation-specific citations, establish novelty or determine whether an earlier publication contains the same detailed constructions.
- **External media and release claims.** The referenced repository, web page, film and earlier reports were outside the supplied material.
- **Physical validation.** No apparatus description, independent account measurement, observational dataset or prospective experimental prediction was supplied. The mathematical consistency of the identifications can be assessed. Their physical truth remains unverified.
