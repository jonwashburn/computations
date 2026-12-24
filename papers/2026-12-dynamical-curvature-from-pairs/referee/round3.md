<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T04:46:23.259399+00:00, input_sha256=0be2671ebd0ee61748856a7388ed10cc13f26391b5b4fcf82f9686d2d7e5aaa3 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes three mathematically sound conditional constructions of familiar relativistic geometries, together with several useful algebraic results and obstructions. The order classification, rotating-wave limit, alignment criterion and crossing-stream curvature calculations withstand independent checking. The central physical identifications remain assumptions, and the work supplies neither a law selecting histories nor evidence that the account variables describe physical spacetime. The most important revision concerns the crossing construction, where the assumed area and clock do not by themselves determine the full metric used in the Einstein calculation. The computational companion is worth retaining as a reference implementation, subject to narrower claims about what its checks certify.

## 2. Claims

The classifications below distinguish mathematical consequences of stipulated rules from the physical interpretation of those rules. The theorem numbers are those in `pdf_text.txt`.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Reversible pair changes, their price, compatible participant lists and a chosen encounter sequence provide the underlying model. | ASSUMED | §2, P1–P3, A1 | Explicit premises. The determinant restriction follows from the price definition under isotropic averaging. Compatible lists generate a partial order. Its identification with physical causality remains open. |
| 2 | Particular account readings represent ray separations, slopes, clocks, metric scales, light powers and stresses. | IDENTIFIED | Table 1, A2–A7, §§4–8 | Explicitly introduced in considerable detail. The physical interpretations have no independent experimental support in the supplied material. The crossing metric requires an additional geometric choice discussed below. |
| 3 | Four specified shears produce exactly three net slope changes in the proportions 4, 16, 4. A fixed linear sequence cannot generate a continuously state-dependent strength of the specified cubic form. | PROVED | Theorem 1, Proposition 14 | Theorem 1 requires arbitrary complex initial entries, fixed \(z\), the conjugate amplitude in the second shear and each encounter and inverse once. Proposition 14 requires a fixed finite sequence of linear maps, unrestricted initial \(q,s\), and no prescribed nonlinear auxiliary encoding. Both proofs hold. |
| 4 | Free flight fixes the scalar clock, the cycles satisfy an exact null identity, and nine displacements determine a quadratic metric up to scale. | PROVED | Proposition 2, Theorems 3–4 | Requires real accounts, both vanishing conditions, the free-flight equation for every positive interval, the additive two-axis reading, real symmetric \(K\), the specified nine displacements and, for constant scale, a smooth nondegenerate metric on a connected region with the four specified affine null directions. The clock and affine hypotheses carry substantial geometric content. |
| 5 | A rotating device produces a trace-free plane-wave evolution, converges at first order on finite intervals and has the stated trapping threshold. | PROVED | §5, Theorems 5–6, Proposition 7 | Requires the prescribed opposite orders, equal strengths \(\lvert z\rvert^2=hs^2\), rotation by \(-\omega h\), and the indicated rotating frame. For the curvature calculation \(K=K(u)\) is \(C^2\). Convergence requires identical initial data, componentwise Lipschitz constants for \(p,\dot p\), bounded absolute row sums, \(0<h\le1\), \(nh\le T\). The all-time threshold requires \(s\ne0\) and concerns the smooth wave. |
| 6 | Alternating the two specified nonvacuum profiles gives the same limiting ray evolution as their trace-free average. | ARGUED | §9, `tests/test_model.py`, `test_balance_on_average_gives_the_same_limit` | Correct for fixed-time ray evolution under refinement. The text supplies no convergence argument for this separate, step-dependent profile. The matrices themselves do not converge pointwise to their average. |
| 7 | The elapsed-change assumptions force a shear. The conformal metric with the stipulated six streams satisfies Einstein's equation exactly for aligned amplitudes. | PROVED | Theorems 8–9, §§6, equations (14)–(20) | Requires a continuous price-reversible semigroup on \(t\ge0\), identity at zero, fixed \((1,0)\), strictly increasing price on every doubling, \(b\ne0\), consequent \(d=cb\ne0\), A4, A5 and \(m>0\). The stress normalization is essential to equality. Nonproportionality for \(J\ne0\) survives rescaling. |
| 8 | A prescribed pointwise generator admits a twelve-step reversible commutator with the claimed Ricci contraction. | PROVED | Theorem 10, equations (21)–(24) | Requires a real four-dimensional Minkowski vector space with the stated null-coordinate normalization, fixed \(P\), the particular \(W_X\) of A6 and small real \(t\). The contraction holds for arbitrary \(P\). A null \(P\) gives the algebraic form of a single light stream. There is no derived connection between points. |
| 9 | A single conformal factor cannot support simultaneous nonzero opposed streams of the specified coordinate form. | PROVED | Proposition 11 | Requires positive three-times-differentiable \(\Omega\) on a connected open Minkowski region, \(g=\Omega^2\eta\), and precisely \(G=\Phi\,du^2+\Psi\,dv^2\). The conclusion \(\Phi\Psi=0\) is pointwise. No positivity assumption on either coefficient is needed. |
| 10 | The latest half-gain of incoming accounts obeys the area recurrence and converges with the given error bounds. | PROVED | Proposition 12, equations (25)–(26) | Requires fresh pairs \((0,z_i)\), the same shear \(U(h)\) including the arriving pair, \(h>0\), zero initial readings, \(E_i=\lvert z_i\rvert^2=\varphi(ih)\), and nonnegative Lipschitz \(\varphi\) with constant \(\Lambda\) for the quantitative bounds. Constant and linear examples check. |
| 11 | The specified two-scale metric solves the two-stream equations and, after positive finite pulses, has the stated vacuum curvature and Kasner exponents. | PROVED | Theorem 13, equations (27)–(32) and subsequent derivation | Requires continuous nonnegative powers, the additive double-integral area with the stated zero initial rates, the full metric (28), \(A>0\) and the stress identification A7. The vacuum conclusions require cessation of both streams, positive totals and a remaining region with \(A>0\). The observer-independent tidal eigenvalues concern observers in the beam plane. |
| 12 | The companion regenerates the reported numerical results and provides separate finite checks for the numbered equations. | ARGUED | §10, `README.md`, `reproduce.py`, `check_paper.py`, model and tests | Strong static support and internally consistent supplied output. The complete reproduction command could not be executed here. The independence and coverage of some checks are narrower than the documentation suggests. |

For claim 2, the relevant physical tests would require independently measuring ray trajectories and affine intervals, comparing physical lengths and proper times with \(\sqrt m\), measuring the individual stress components corresponding to \(E\), and comparing transverse area, beam shear and clock calibration with the predictions from the arrival histories. Agreement between formulas calculated from the same account assignments cannot supply those tests.

## 3. Problems

I found **no P0 defect in the numbered mathematical results or the displayed numerical tables**. The following revisions matter for interpreting the results and for establishing exactly what the companion verifies.

### P1 — The crossing metric contains more information than Table 1 specifies

**Location:** `main.tex`, §§1–2, Table 1 A7, §8 preceding equation (28), and §9. Also `pdf_text.txt`, pp. 2–3 and 13.

The introduction promises “every added assumption written down.” A7 specifies additive area reduction, the two stresses, a calibration trial and the coefficient of \(2\,du\,dv\). The transition to the metric then says

> By the last part of A7 we use it at every \(u\) and \(v\), also where light arrives, which gives

\[
ds^2=2A^{-1/2}du\,dv-A(dx^2+dy^2).
\]

Area and longitudinal clock calibration leave the transverse shape undetermined. For example, consider the family

\[
ds_F^2=2A^{-1/2}du\,dv-
 A\left(e^{2F(u)}dx^2+e^{-2F(u)}dy^2\right).
\]

The transverse area density is still \(A\), the longitudinal coefficient is unchanged, and \(F\) can vanish throughout the calibration trial. The same coordinate null currents remain separately conserved.

Nevertheless, even with \(A\) satisfying (27), direct differentiation gives

\[
\operatorname{Ric}_{uu}(g_F)
=\frac{\varphi}{A}-2(F')^2.
\]

The omitted freedom affects the field equation.

Theorem 13 explicitly specifies metric (28), so this observation leaves its proof intact. It defeats an inference that additive area and clock calibration alone suffice to obtain that metric.

**Fix:** Add the block-diagonal, plane-symmetric, isotropic transverse metric to A7 explicitly. State the zero initial area rates and the conversion of the latest half-gain into area loss there as well. Distinguish the area-defined radius in the calibration trial from a general transverse shape measurement.

### P1 — The numerical certification of \(\Lambda=3.15\) has an unproved rounding premise

**Location:** `main.tex`, Table 2 caption, `README.md`, `model/calculate.py`, `ROUNDING` and `rate_cover`.

The mathematical convergence theorem is independent of this issue. The issue concerns the numerical value substituted into it.

The caption says

> A bound on the next derivative covers the gaps, and \(10^{-9}\) is allowed for rounding.

The code additionally states that double precision “errs by less than 1e-13” in evaluating the relevant closed form. I found no derivation or certified arithmetic check of that assertion.

The interpolation allowance is mathematically defensible. At the stated strength and turning rate, the code's bound on the relevant derivative is

\[
(4\omega^2+1+4|\omega|)\sqrt2 e
=12.25\sqrt2 e.
\]

The maximum distance from a grid point is \(1/16000\), giving an allowance about \(0.002943\). The reported grid value \(3.1404\) is consequently consistent with the recorded cover \(3.1434\) and the chosen \(3.15\).

The remaining numerical margin is substantial. Ordinary floating-point calculation makes the conclusion highly credible. The supplied reasoning does not certify the library evaluations and all intermediate rounding errors.

`calculate.up` also inflates a floating-point input by a fixed relative amount before rounding upward. This is an allowance, without a general proof that it encloses the underlying real expression.

**Fix:** Supply an interval or rational Taylor enclosure for the grid calculation and the exponential in the printed bounds, or describe these as numerical evaluations with a conservative rounding allowance. Retain the existing `[Model input / derived bound]` provenance.

### P1 — The alternating-profile limit needs its own argument and a specified sense of convergence

**Location:** `main.tex`, §9 final paragraph, and `tests/test_model.py`, `test_balance_on_average_gives_the_same_limit`.

The manuscript says

> steps with \(K=\diag(3,1)\) and \(K=\diag(-1,-3)\) in alternation have the limit \(K=\diag(1,-1)\).

Theorem 6 assumes a single underlying differential equation with the stated regularity. It does not directly establish this assertion for a rapidly alternating coefficient family.

The test compares two steps on one initial state at three resolutions. That is insufficient to establish convergence over a fixed interval.

The intended ray-evolution result follows readily. Write

\[
S_h(K)=I+hL(K)+O(h^2),\qquad
L(K)=
\begin{pmatrix}
0&I\\-K&0
\end{pmatrix}.
\]

For the two fixed matrices \(K_1,K_2\),

\[
S_h(K_2)S_h(K_1)
=I+2hL\left(\frac{K_1+K_2}{2}\right)+O(h^2).
\]

The local error relative to the averaged flow is \(O(h^2)\) per two-step block. The block norms are bounded by \(1+Ch\) for sufficiently small \(h\). Summing over \(O(1/h)\) blocks gives \(O(h)\) global error on a fixed interval, including an unmatched last step.

The coefficient matrices continue to alternate. They have no corresponding pointwise limit at the averaged value.

**Fix:** Include this argument and specify convergence of the ray propagators. If convergence of curvature fields is intended, formulate an appropriate weaker topology and establish that separate statement.

### P1 — Computational independence and formula coverage are overstated in places

**Location:** `README.md`, `main.tex` §10, `check_paper.py`, `model/calculate.py`, `model/engine.py`.

The README says

> The code does not use the curvature formulas of the paper.

This is accurate for the general tensor routine `geometry`. The distributed calculations also include the following.

- `engine.null_ricci` directly implements equation (20).
- The expansion table evaluates the residual directly as `-3 * st["J"] ** 2 / st["m"] ** 2`.
- The post-crossing `tail` uses the prescribed closed curvature formula.

Independent tensor calculations at selected states provide meaningful corroboration. They do not independently generate every tabulated curvature entry.

Similarly, §10 says

> The text of every numbered formula is compared in full with a reference copy, and each formula has its own evaluation on explicit data.

`check_paper.py` compares whitespace-stripped equation bodies with stored strings and calls separately written evaluators. Its design does not establish that the numerical evaluator implements every part of the corresponding mathematical expression. It also leaves macro definitions outside the equation-body comparison.

Concrete coverage limitations include the following.

- `curves` checks the four plotted functional expressions in Figure 2. It does not check the aligned residual's straight line or the plot domains.
- `figure` checks membership of the three slope labels in the manuscript. Their placement relative to the three histories is not checked.
- `tags` checks macro names in captions. Changing the rendered definition of a tag would leave that check satisfied.
- The twelve-step exact device comparison starts from `kick_drift` on both sides. It verifies frame conjugacy of the reduced device. It does not independently execute the complete four-encounter sequence for every axis at every step.

The source checksums address unauthorized changes relative to a fixed distribution. They do not establish mathematical independence of these evaluations.

**Fix:** Describe the package as a general curvature calculator plus sampled comparisons, direct formula evaluations and manuscript consistency checks. Generate the expansion table independently from `geometry` as an additional control. Add an end-to-end encounter-level device test and cover the omitted figure and macro properties.

### P1 — The continuous-power convergence statement slightly exceeds the proved regularity range

**Location:** `main.tex`, §1 and §8, Proposition 12 and the paragraph preceding (27).

The introduction states that “a finite count converges to the area that enters the metric.” Proposition 12 gives the convergence estimate for Lipschitz powers. The subsequent crossing construction admits continuous powers.

The extension is true. It needs one short argument.

For \(t=nh\), let \(\varphi_h(s)=\varphi(ih)\) on the \(i\)-th cell. The recurrence gives

\[
D_n=\int_0^t(t-s)\varphi_h(s)\,ds.
\]

Thus, on a compact interval,

\[
|D_n-\mathcal D(t)|
\leq \frac{t^2}{2}\,\omega_\varphi(h),
\]

where \(\omega_\varphi\) is the modulus of continuity. This tends to zero for continuous \(\varphi\). The corresponding velocity error is at most \(t\omega_\varphi(h)\).

**Fix:** Add these two estimates. Preserve the sharper stated quantitative bound for Lipschitz inputs.

### P1 — The introductory domain claim conflicts with the singular aligned solution

**Location:** `main.tex`, §1, §6 equations (16) and (18), Figure 2.

The introduction says

> In the expanding universe, the state of one pair gives the scale of a smooth metric at every label.

Equation (16) explicitly requires \(m>0\). Theorem 9 begins

> On the set where \(m>0\)

and the subsequent discussion correctly identifies the zero of \(m\) as the initial singularity.

For aligned amplitudes with \(d\ne0\), \(m\) vanishes at exactly one real label. The factor \(m(t)\) is smooth there, but the tensor \(m\eta\) is degenerate and has no inverse. In particular, an empty initial account ensures alignment while placing the initial label itself outside the metric domain.

**Fix:** Restrict the introductory sentence to the nondegenerate intervals. Make the exclusion of the aligned singular point explicit in the residual plot.

### P2 — Affine calibration and physical clock readings need clearer separation

**Location:** `main.tex`, Table 1 A7 and §8 calibration trial.

The trial introduces a “local clock” satisfying

\[
d\mathsf t=L(A)dA.
\]

Along a coordinate null generator of (28), proper time vanishes. In the prepared trial, where area is affine in the varying label, the proposed reading is proportional to an affine null parameter. That gives it a coherent mathematical interpretation.

An operational timelike clock with this reading would require a separate construction.

**Fix:** Identify the trial reading explicitly as a calibrated parameter along a null family, or specify the physical apparatus and worldline meant by a local clock.

### P2 — Some numerical test records use universal language for sampled checks

**Location:** `model/TESTS.txt`, `model/calculate.py`, `tests/test_model.py`.

Examples include the records

> from rest at (0,1): distance never above 5/3

and

> with any constant in the stress, here 3

The first test inspects 241 samples over its chosen interval with rounded output. The second uses a particular multiplier. The universal conclusions follow from the manuscript's mathematics.

The threshold test checks the signs of the squared frequencies. The closed-form helper expressly excludes the threshold, and the tests do not verify a growing threshold solution.

**Fix:** Report sampled outcomes as such. Add a direct test of the threshold solution \(\xi=(\omega u,1)\) for \(s^2=\omega^2\ne0\), with the corresponding transformed initial data.

### P2 — Exact-arithmetic and rational-point descriptions need qualification

**Location:** `model/engine.py` module documentation, `reading`, `rotating_wave`, `main.tex` §10.

The module says

> Floating point appears only in functions whose names end in _float.

For ordinary integer inputs, `reading` uses Python division by 2 and returns a float. Large integers can consequently lose exactness. The rational calls used for the principal identities avoid this problem.

The rotating-wave helper also correctly explains that a rational sine/cosine pair can select a label \(u\) that is not rational. Section 10's description “at rational points” obscures that distinction.

**Fix:** Enforce rational arithmetic in the exact reading function or specify its required input types. Describe the wave checks as using rational metric and derivative data at selected phases.

### P2 — Minor scope and notation issues

**Location:** `main.tex`, §§2, 4, 6, 7 and Figure 2.

- Specify the isotropic measure implicit in the mean over unit inputs in P2.
- The forward order gives a restoring slope increment. A sufficiently large finite step can overshoot the reference and increase absolute separation. Qualify the language about drawing rays together accordingly.
- Where the turned solution's “scale” has minimum \(J^2/E\), name the quantity \(m\). The metric's length scale \(\sqrt m\) has minimum \(|J|/\sqrt E\).
- The conformal obstruction concerns simultaneous streams of the particular coordinate form in Proposition 11. Preserve that restriction in the surrounding prose.
- In Figure 2, the leader for the aligned residual ends to the left of the plotted aligned line. Move it onto that line.

## 4. What is solid

### 4.1 Four encounters and the null clock

I independently reconstructed the order calculation.

Let \(A=a^{-1}\), \(B=b^{-1}\) temporarily, and count the signed number of second-pair moves before each first-pair move. Then

\[
r_{\mathrm{before}\ a}=r_0+\beta_a\bar zq,\qquad
r_{\mathrm{before}\ A}=r_0+\beta_A\bar zq.
\]

The total slope change is

\[
\begin{aligned}
\Delta p
&=z(r_0+\beta_a\bar zq)
-z(r_0+\beta_A\bar zq)\\
&=(\beta_a-\beta_A)|z|^2q.
\end{aligned}
\]

The initial \(r_0\) cancels exactly. The two \(r\)-updates cancel exactly. No move alters \(q\).

Fixing \(a\) first leaves six arrangements. Four have \(A\) second or last, giving zero. The remaining two are \(abAB\) with sign \(-1\) and \(aBAb\) with sign \(+1\). Cyclic shifts preserve the difference of the two counts. Each class has four rotations.

This gives exactly \(4,16,4\). The listed fixture rows agree with the sign classes and the three illustrated local participant lists.

At \(z=1/2\),

\[
\mathcal P(U(z))=\frac18,\qquad
\sum\mathcal P=\frac12,\qquad
\mathcal P(U(\pm|z|^2))=\frac1{32}.
\]

The manuscript and companion correctly distinguish individual prices, accumulated price and composite price.

The clock proof also works without any continuity assumption. For nonzero \(p\), the ability to choose every \(h>0\) connects \(q\) and zero in the appropriate direction of free flight. This fixes \(V(q,p)=qp/2\). The axis conditions supply the remaining cases.

For two axes, additivity is explicitly assumed. With that choice,

\[
\begin{aligned}
2\Delta V
&=q_+\cdot p_+-q\cdot p\\
&=q\cdot(p_+-p)+h|p_+|^2\\
&=-h q^\mathsf{T}Kq+h|p_+|^2.
\end{aligned}
\]

Multiplying by \(h\) and substituting \(\Delta q=hp_+\) gives (7) with the printed sign and factor.

The manuscript's finite-chord warning is correct. For the scalar focusing direction of its example, the smooth endpoint-matching solution is

\[
x(u)=\cos u-\cot(1)\sin u.
\]

Its change in \(xx'/2\) is \(\cot(1)/2\). The finite step gives zero. The distinction between a null displacement evaluated at the starting event and a smooth null-geodesic segment is handled honestly.

**Result:** Every sign and factor in this reconstruction holds.

### 4.2 Metric determination and rotating-wave dynamics

The nine-displacement argument has the right rank. On the prescribed displacement surface, the restriction of a general homogeneous quadratic form spans the nine polynomial types listed in the proof. Five points on the first axis determine the quartic restriction, three additional points determine the remaining pure second-axis terms, and \((1,1)\) determines the cross term.

The surviving one-dimensional kernel contains the displayed plane-wave form. The four selected null directions span the tangent space, so the affine hypothesis forces the conformal multiplier to be constant.

For the rotating device, conjugating the diagonal kick by the accumulated rotation gives

\[
R(\theta)
\begin{pmatrix}s^2&0\\0&-s^2\end{pmatrix}
R(-\theta)
=s^2
\begin{pmatrix}
\cos2\theta&\sin2\theta\\
\sin2\theta&-\cos2\theta
\end{pmatrix}.
\]

The rotation sign in `device_step` and the sign of the off-diagonal term in `tide` agree with this calculation.

The connection coefficients in §5 give

\[
R(\partial_i,\partial_u)\partial_u
=\sum_jK_{ij}\partial_j,
\qquad
\operatorname{Ric}_{uu}=\operatorname{tr}K.
\]

The potentially troublesome \(v\)-component cancels between the two derivatives of the connection. The geodesic equation has the restoring sign \(\ddot q=-Kq\).

For the convergence proof, the two componentwise local errors are bounded by

\[
\frac12\Lambda h^2,\qquad
\frac32\Lambda h^2.
\]

The latter uses \(|\dot p_i|\le\Lambda\), which follows from differentiability and the Lipschitz bound on \(p_i\). The one-step amplification estimate is valid for \(h\le1\). Iteration gives

\[
e_n\le
\frac32\Lambda h^2 n e^{(1+B)nh}
\le \frac32\Lambda T e^{(1+B)T}h.
\]

The two-axis factor \(1/2\) in the clock cancels the sum over the two componentwise product-error estimates. The printed clock bound is correct.

For the trapping threshold, the rotating-frame characteristic determinant is

\[
\begin{aligned}
&(\lambda^2+s^2-\omega^2)
(\lambda^2-s^2-\omega^2)
+4\omega^2\lambda^2\\
&\qquad=(\lambda^2+\omega^2)^2-s^4.
\end{aligned}
\]

Hence the two squared frequencies are \(\omega^2+s^2\) and \(\omega^2-s^2\). At equality the explicit growing solution \(\xi=(\omega u,1)\) confirms the defective zero mode.

The example frequencies \(41/16,9/16\) and \(-3/4\) check. For the escaping example the radius at \(u=6\) is

\[
\sqrt{1+\frac43\sinh^2(3\sqrt3)}
\approx104.26,
\]

consistent with the fixture value \(104.2573\).

A separate hand iteration of the ten-step example gives final \(p_y\) approximately \(-0.18284\). The smooth expression gives approximately \(-0.30598\). Their difference agrees with the printed \(0.12314\) to its displayed precision.

**Result:** The rotation, curvature sign, characteristic equation and first-order convergence proof hold. No all-time stability theorem for a fixed finite-\(h\) device follows from these results.

### 4.3 Elapsed change and the Einstein residual

The semigroup argument is sound. Fixing \((1,0)\) gives triangular matrices. Price reversibility makes the remaining diagonal entry unimodular. Continuity and composition give \(w(t)=e^{i\theta t}\). A nonzero \(\theta\) permits a positive label with \(w=-1\), contradicting strict price growth on doubling. Continuous additivity then gives \(z(t)=ct\), with \(c\ne0\).

The extra doubling condition is doing real work. The manuscript states it explicitly.

I recalculated the Einstein residual independently.

Write \(a_{\rm sc}=\sqrt m\) for the metric scale factor and \(f=a_{\rm sc}'/a_{\rm sc}\). Since

\[
m'=2\ell,\quad \ell'=E,\quad mE=\ell^2+J^2,
\]

one has

\[
f=\frac{\ell}{m},\qquad
f'=\frac{J^2-\ell^2}{m^2}.
\]

For the specified conformal metric and curvature convention,

\[
G_{tt}=3f^2,\qquad
G_{ii}=-2f'-f^2.
\]

Consequently,

\[
G_{tt}=\frac{3\ell^2}{m^2},\qquad
G_{ii}=\frac{\ell^2-2J^2}{m^2}.
\]

The two opposed streams on a single axis contribute

\[
\frac{E}{2m}
\left[(dt-dx^i)^2+(dt+dx^i)^2\right]
=\frac Em\left[dt^2+(dx^i)^2\right].
\]

Adding the three axes gives exactly \(T=(E/m)\diag(3,1,1,1)\). The factor of three in its time component is essential.

Subtracting yields

\[
G-T=-\frac{3J^2}{m^2}\diag(1,1,1,1).
\]

Taking the Lorentzian trace gives \(6J^2/m^3\). Because \(T\) is traceless and \(\operatorname{tr}_gG=-R\),

\[
R=-\frac{6J^2}{m^3}.
\]

For a null \(N=(1,\hat n)\),

\[
\operatorname{Ric}(N,N)
=G(N,N)
=\frac{4\ell^2-2J^2}{m^2}.
\]

The sign reversal occurs exactly when \(2\ell^2<J^2\), as claimed.

The stress conservation follows from the affine null tangent and

\[
\sqrt{|g|}\,\frac{E}{2m}k^a=\frac E2N^a.
\]

For \(J=0\), translating to the unique zero and taking \(t>0\) gives \(m=Et^2\), \(\tau=\sqrt E\,t^2/2\), and

\[
\rho=\frac{3E}{m^2}=\frac{3}{4\tau^2}.
\]

All six rows of Table 3 agree with these formulas and the supplied fixture. For example, at \(t=1/2\) the turned pair gives \(m=5/4\), residual \(-48/25\) and null Ricci value \(-16/25\).

**Result:** All signs, powers of \(m\), stress factors and trace operations hold. The exact equality uses the normalization in A5. With a different nonzero constant normalization, alignment still characterizes proportionality.

### 4.4 Pointwise loop and conformal obstruction

For the Hermitian representation,

\[
\det H(X)=2X^uX^v-(X^x)^2-(X^y)^2.
\]

Polarizing the adjugate identity gives the claimed factor of two. Substitution into the four terms of \(4(W_XH(V)+H(V)W_X^\dagger)\) leaves

\[
4\langle X,V\rangle H(P)-4\langle P,V\rangle H(X).
\]

Thus the factor \(1/4\) in the generator is correct.

Taking the trace of the expanded commutator in dimension four leaves

\[
2\langle P,Y\rangle\langle P,Z\rangle
-2\langle P,P\rangle\langle Y,Z\rangle.
\]

The nilpotent decomposition sums to the prescribed traceless matrix, each factor has determinant one, and the group commutator has the positive bracket sign printed in (24). `loop_coefficients` uses sufficient interpolation nodes for the polynomial degree it claims.

For Proposition 11, writing \(w=1/\Omega\) gives

\[
\Box_\eta w=4\mu,\qquad
2\mu w=2w_uw_v-w_x^2-w_y^2.
\]

The vanishing mixed Hessian entries make \(\mu\) constant. Differentiation in \(u\) cancels the two terms containing \(\mu w_u\), leaving \(w_{uu}w_v=0\). Wherever \(\Phi\ne0\), continuity makes \(w_{uu}\ne0\) on a neighborhood. Hence \(w_v=0\) there and \(w_{vv}=0\).

This is a valid local obstruction. It does not depend on a numerical example.

**Result:** The algebraic loop, its normalization and the conformal obstruction check. The generator remains a selected input.

### 4.5 Area recurrence, crossing curvature and vacuum tail

I independently reconstructed both the discrete and continuum calculations.

At tick \(n\), a pair introduced at tick \(i<n\) contributes

\[
\left(n-i-\frac12\right)h^2E_i
\]

to the latest half-gain. Therefore

\[
D_n=h^2\sum_{i=0}^{n-1}
\left(n-i-\frac12\right)E_i.
\]

Subtracting consecutive readings gives

\[
D_{n+1}-D_n=hV_n+\frac12h^2E_n.
\]

This confirms the timing convention in `area_history` and `area_recurrence`. It also explains why accumulating the whole history of \(D_n\) would give the wrong observable.

For \(\varphi(t)=t\), direct summation gives

\[
V_n=\frac{T^2}{2}-\frac{Th}{2},\qquad
D_n=\frac{T^3}{6}-\frac{T^2h}{4}
+\frac{Th^2}{12}
\]

at \(nh=T\). The leading error coefficients are attained as claimed.

For the continuum calculation put \(r=\sqrt A\), \(L=1/r\). Then

\[
r_u=\frac{A_u}{2r},\quad
r_{uu}=\frac{A_{uu}}{2r}-\frac{A_u^2}{4r^3},
\quad
\frac{L_u}{L}=-\frac{r_u}{r}.
\]

Hence

\[
r_{uu}-\frac{L_u}{L}r_u=\frac{A_{uu}}{2r},
\qquad
\operatorname{Ric}_{uu}=-\frac{A_{uu}}A
=\frac{\varphi}{A}.
\]

The corresponding \(vv\) component is \(\psi/A\). Since \(A_{uv}=0\),

\[
-(\ln L)_{uv}
=-\frac{A_uA_v}{2A^2},\qquad
-\frac{2r_{uv}}r
=\frac{A_uA_v}{2A^2}.
\]

They cancel exactly. The transverse Ricci components vanish, so the scalar curvature is zero.

The ambient sectional curvature of the transverse plane is

\[
-\frac{2r_ur_v}{Lr^2}
=-\frac{A_uA_v}{2A^{3/2}}.
\]

The negative sign follows from the spacelike transverse metric. This quantity is distinct from the intrinsic curvature of a fixed-\(u,v\) transverse surface, which is flat.

For the first stream the affine current satisfies

\[
\partial_v\left(LA\frac{\varphi}{A}L^{-1}\right)
=\partial_v\varphi(u)=0.
\]

The conservation argument remains valid in the stated flux sense for continuous powers. It does not differentiate \(\varphi\) in the direction where its regularity might be insufficient.

After both streams stop, write \(a_*,b_*>0\) for their totals. Then

\[
dA=-a_*du-b_*dv,\qquad
d\zeta=a_*du-b_*dv,
\]

and therefore

\[
2A^{-1/2}du\,dv
=\frac{dA^2-d\zeta^2}{2a_*b_*A^{1/2}}.
\]

Integrating the time term gives

\[
\tau=\frac{4A^{3/4}}{3\sqrt{2a_*b_*}},
\qquad
\mathcal K=-\frac4{9\tau^2}.
\]

The transverse tidal eigenvalues are \(-\mathcal K/2\) and the longitudinal eigenvalue is \(\mathcal K\). Their sum vanishes, as required in vacuum.

For the worked taper, each total is \(1/2\) and

\[
\mathcal D(2)=\int_0^1(2-t)(1-t)\,dt=\frac56.
\]

Thus \(A=8/3-2(5/6)=1\), \(\mathcal K=-1/8\), and the tidal eigenvalues are \(1/16,1/16,-1/8\). The proper-time square is \(32/9\).

For the listed refinements the finite sum simplifies to

\[
A_h=1-\frac32h+\frac16h^2.
\]

This expression reproduces every area and signed error in Table 4. The printed upper bounds also round in the correct direction.

**Result:** All signs, factors, powers and coordinate substitutions in these calculations hold for metric (28).

### 4.6 Companion consistency and attribution

I compared the manuscript, extracted PDF text, source formulas, fixture entries and supplied test record.

| Item | Finding |
|---|---|
| Numbered equations | 32 in the manuscript and corresponding reference entries in `check_paper.py`. No substantive transcription mismatch found. |
| Figure 1 | Order labels, slope signs, prices and fixture histories agree. |
| Table 2 | Five rows agree with the fixture. The reported bound sequence agrees with equation (11) at the stated rounding precision. |
| Table 3 | All rational entries independently checked. |
| Figure 2 | The four plotted functions agree algebraically with the supplied pair choices. |
| Figure 3 | The marked event and area normalization agree with the calculation. |
| Table 4 | All five rows independently checked from the finite-sum formula. |
| Provenance | All seven table and figure captions carry the intended tags. Both numerical bound columns have separate bound tags. |
| Test record | The 34 listed model checks are consistent with the structure of `calculate.py`. They are distinct from the unit-test suite. |
| Curvature implementation | The conventions in `geometry`, including the derivative of the inverse metric, Riemann index order, Ricci contraction and Einstein trace subtraction, agree with the manuscript. |

The general tensor calculator is a particularly useful component. Its separate controls for curved coordinates on flat space, the sphere factor and Riemann symmetries are appropriate.

The manuscript openly attributes elementary-matrix commutators, the semi-implicit Euler method, Brinkmann plane waves, homogeneous rotating waves, radiation cosmology, the Hermitian Lorentz representation, conformal curvature formulas, light-stream collisions and the Kasner vacuum. I found no clear instance in the supplied material of a standard result being represented as an original discovery.

All thirteen bibliography entries have corresponding citations. I found no unresolved internal references in the extracted text, no Lean or proof-assistant language, and no evident AI-generation instructions embedded in the manuscript. The custom style identifier and institutional name occur openly. No list of forbidden brand strings was supplied.

## 5. Confidence

These probabilities concern the claims at the scope specified in Section 2. For premises and identifications, the numbers refer to accurate characterization and internal consistency of the stated assignments. The supplied evidence does not support numerical probabilities for their empirical realization.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Underlying model | 1.000 | The premises are expressly stipulated, and the determinant and partial-order consequences are elementary. |
| 2. Physical reading prescriptions | 0.98 | The assignments are internally coherent on their specified domains. The crossing geometry needs an additional explicit restriction. |
| 3. Order classification and fixed-sequence obstruction | 0.9999 | Direct algebra, exhaustive finite fixture and homogeneity argument agree. |
| 4. Clock, null identity and metric determination | 0.999 | The functional equation, polynomial rank and affine-factor arguments withstand independent reconstruction. |
| 5. Rotating-wave dynamics and trapping | 0.998 | The frame transformation, error recurrence and characteristic polynomial check. The numerical Lipschitz certification has a minor unresolved premise. |
| 6. Alternating-profile evolution limit | 0.998 | The two-step product expansion establishes the intended fixed-time limit. |
| 7. Elapsed shear and alignment criterion | 0.9999 | Independent componentwise calculation reproduces the full residual and scalar curvature. |
| 8. Pointwise reversible loop | 0.999 | The adjugate identity, contraction and commutator expansion agree. |
| 9. Conformal obstruction | 0.999 | The mixed derivative argument and scalar-curvature constraint are sufficient. |
| 10. Area recurrence and convergence | 0.9999 | The explicit weighted sum independently establishes the recurrence and sharp leading terms. |
| 11. Crossing metric and vacuum tail | 0.999 | Independent curvature and coordinate calculations reproduce the printed formulas under the full metric assumption. |
| 12. Computational reproduction | 0.94 | Static inspection is strongly favorable. Execution, byte-level reproduction and platform behavior remain unverified. |

**Work as a whole: 0.98.**

This is my probability that the central conditional mathematical results and principal numerical examples are correct at their stated precision, with the geometric hypotheses made explicit as recommended. It measures neither the likelihood of the underlying physical program nor the originality of the constructions relative to all published literature.

## 6. What would change my mind

### Toward stronger acceptance

- An expanded assumption table that specifies the full crossing ansatz, together with a precise account of the calibration parameter and an explanation of what selects the absence of transverse shear.
- Certified numerical enclosures for the Table 2 Lipschitz constant and floating-point bound rounding.
- A successful independent execution of the complete distribution, including regenerated fixtures, test records and the entire unit-test suite.
- A demonstrated relation between participant-list order and spacetime causal order.
- A rule independently selecting encounter sequences and source strengths, with consequences that can be tested against measurements outside the account construction.

The first three would substantially strengthen the manuscript within its present mathematical scope. The last two would change the scientific status of the proposed physical model.

### Toward rejection

- A counterexample satisfying the actual hypotheses of a numbered theorem, particularly Theorems 4, 6, 9 or 13.
- An independently computed curvature tensor contradicting the displayed signs or contractions under the explicitly stated convention.
- A reproducible numerical mismatch in the convergence or crossing tables, or a failure of the advertised reproduction command on the complete release and reference runtime.
- Evidence that a claimed physical identification is being presented elsewhere as established by these calculations despite the absence of independent calibration.
- Evidence that the geometric freedom illustrated in Section 3 is being claimed to have been eliminated by the pair premises alone.

## 7. Not checked

I inspected all supplied inline sources, including `MANIFEST.txt`, `NOTE.txt`, `main.tex`, `pdf_text.txt`, `README.md`, `SHA256SUMS`, `requirements.txt`, `reproduce.py`, `check_paper.py`, both model source files, `model/fixtures.json`, `model/TESTS.txt` and both unit-test files.

The following matters could not be verified from those texts alone.

- **Execution and byte-level reproduction.** I did not run Python, regenerate the fixtures, execute the unit tests or recompute the checksums. This requires an execution environment and the original file bytes. The supplied note expressly omits the license and the release's referee directory.
- **Complete floating-point verification.** I did not independently enumerate all 8,001 derivative-grid values, every trajectory sample or all intermediate matrix-exponential values. Certified arithmetic or an independent numerical implementation would be required.
- **Compiled presentation.** The extracted PDF text permits comparison of mathematical content and references. It does not establish the visual rendering of every glyph, graphic, hyperlink or the fallback TeX configuration. The actual PDF and compilation environment would be needed.
- **External literature.** Neither the cited predecessor nor the cited books, papers and lecture notes were supplied. I could not verify the DOI destinations, exact equation references, completeness of attribution or priority of the claimed contributions.
- **Public release and ancillary material.** I could not inspect the linked repository, earlier referee reports, web page or film mentioned in the distribution.
- **Physical validity.** No independent measurements, prescribed physical implementation of the accounts or observational data were provided. Establishing those identifications requires evidence beyond internal consistency and numerical reproduction.
