<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T04:35:04.025443+00:00, input_sha256=fff5653b4114c7b4d0544211385211f229e65419214d633b83a284c844fded71 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes several correct conditional results connecting reversible linear operations, discrete ray dynamics, and particular metrics of general relativity. I found no incorrect central curvature formula, failed principal theorem, or discrepancy between a published numerical table and its supplied fixture. The most important limitation is that the physical interpretation of the accounts, the geometric forms, and the source normalizations supply much of the structure responsible for the gravitational results. The manuscript acknowledges this substantially, although some introductory and concluding claims exceed the demonstrated scope. The companion contains a useful exact-arithmetic curvature engine, but its claims about comprehensive manuscript verification and reproducibility require revision.

## 2. Claims

| No. | Claim | Support | Location and assessment |
|---|---|---|---|
| C1 | Reversible pair operations and participant histories provide the starting algebraic and ordering structure. | ASSUMED | §§1–2, P1–P3 and A1. Explicit premises. The price formula uses the isotropic mean over unit inputs. Its inverse-price condition gives determinant modulus one in two dimensions. The previous paper's claims about light cones and causal histories cannot be independently established from the supplied manuscript. |
| C2 | Account values, intensities, powers, and encounter histories have the stated physical interpretations. | IDENTIFIED | Table 1, A2–A7. Explicitly admitted. The interpretations produce internally consistent examples. Independent measurements of separation, affine parameter, clock rate, transverse area, energy flux, and stress would test them. No such measurements are supplied. |
| C3 | Four prescribed shears produce the 4/16/4 distribution of slope changes. Fixed linear operations cannot implement the same strength from an arbitrary unknown account amplitude. | PROVED | Theorem 1 and Proposition 14. The first requires complex \(q,p,r,z\), conjugate shear coefficients, and each of the four labeled operations exactly once. The second requires a fixed finite sequence of linear maps with independently variable initial accounts and no nonlinear preprocessing. Both proofs hold. |
| C4 | Free flight determines a one-dimensional clock, the resulting discrete steps obey a null quadratic relation, and nine displacements determine the quadratic form up to scale. | PROVED | Proposition 2 and Theorems 3–4. The clock requires both stated vanishing conditions and the free-flight identity for every real \(q,p\) and every \(h>0\). Two dimensions require the additional sum rule. The null identity uses real two-component states and symmetric real \(K\). Constant scale requires a smooth nondegenerate metric on a connected region and affine \(u\) along the four specified families. These additional assumptions carry genuine content. |
| C5 | Repeating the prescribed device gives a rotating vacuum plane wave in the continuum limit, with a definite boundedness threshold. | PROVED | Theorems 5–6 and Proposition 7. The device requires \(s>0\), real \(\omega\), prescribed strengths \(hs^2\), opposite orders, and rotation \(-\omega h\). The convergence bound requires identical initial data, componentwise Lipschitz bounds on \(p,\dot p\), absolute row sums bounded by \(B\), \(0<h\le1\), and \(nh\le T\). The curvature calculation takes symmetric \(C^2\) profiles. The stability result requires \(s\ne0\) and concerns the continuous equation. |
| C6 | The elapsed-change assumptions force a shear, and the resulting conformal metric satisfies the prescribed radiation equation precisely for aligned amplitudes. | PROVED | Theorems 8–9. The semigroup must be continuous on nonnegative labels, start at identity, preserve inverse price, fix \((1,0)\), and strictly increase price under every positive doubling. Subsequently \(b,c\ne0\), \(d=cb\), \(m>0\), and A4–A5 are indispensable. The residual and scalar curvature formulas are correct with the chosen stress normalization. |
| C7 | A prescribed family of infinitesimal generators gives an algebraic curvature contraction of null-stream form. | PROVED | Theorem 10. In four-dimensional Minkowski space with the specified Hermitian representation, the identities hold for arbitrary real vectors \(P,X,Y,Z,V\), using A6 and small real loop parameter. The null-stream specialization requires null \(P\). This is a pointwise algebraic construction. |
| C8 | A single conformal factor cannot support simultaneous nonzero opposed streams of the specified form. | PROVED | Proposition 11. Requires positive three-times differentiable \(\Omega\) on a connected open Minkowski region and precisely \(G=\Phi\,du^2+\Psi\,dv^2\) in the fixed null coordinates. The proof establishes \(\Phi\Psi=0\) pointwise. |
| C9 | A latest-tick intensity reading obeys an exact recurrence and converges to the double integral of the arrival power. | PROVED | Proposition 12, except that the final sharpness statement lacks its explicit calculation. Requires fresh pairs sheared on their arrival tick, \(h>0\), zero initial readings, \(E_i=\varphi(ih)\), nonnegative Lipschitz \(\varphi\), and \(nh\le T\). The recurrence and error estimates hold. |
| C10 | The additive-area metric has two separately conserved null stresses and a curved vacuum region after both positive pulses. | PROVED | Theorem 13 and the following derivation. Requires A7, continuous nonnegative profiles, the double-integral area with \(A_{uv}=0\), and \(A>0\). The vacuum result additionally requires finite completed pulses with positive totals and a remaining positive-area region. Classical conservation needs a minor regularity clarification. The curvature and tidal eigenvalues check out. |
| C11 | Any successful succession law must enforce the proposed alignment and opposite-order conditions. | ARGUED | §9. Valid within the prescribed source model and for exact nonzero vacuum profiles at each step. Excessively general as a necessary condition on every possible law producing the same continuum geometry. |
| C12 | The companion regenerates the numerical results and independently checks every numbered formula. | ARGUED | §10, `README.md`, `check_paper.py`. Substantial finite checks exist, and the numerical tables agree with the fixtures. Separate evaluation of every formula is overstated. The complete reproduction command also has a distribution inconsistency. |

## 3. Problems

### P0 — Stop-ship

I found no P0 defect in the central mathematical results under their stated physical assumptions. In particular, the apparently unusual signs in the scalar curvature and the transverse sectional curvature survive independent calculation.

### P1 — Important revision

**P1.1 — The relationship between causal order and geometric causality remains incomplete.**  
`main.tex`, abstract, §§1–2 and §9.

The abstract says:

> “The first gives a light cone and the second a causal order. We connect them in explicit cases.”

Section 1 goes further:

> “Here we give such a relation in three worked settings.”

The actual construction chooses a sequence under A1, assigns geometric readings under A2–A7, and calculates properties of those readings. It does not establish an embedding of the participant-history order into the causal order of any resulting spacetime, or even formulate and verify an order-preservation condition.

There is also an ambiguity in P3:

> “Exchanges on disjoint pairs have no order between them.”

For encounters on \((a,b),(b,c),(c,d)\) in that order, transitivity orders the first and third despite their disjoint participants. Arbitrary participant lists can also contain cycles unless compatibility is imposed. The selected global sequences in the examples avoid this latter problem.

**Fix.** Specify that disjoint operations have no *direct* ordering constraint, define causal order by the acyclic transitive closure of compatible participant histories, and describe the present result as an order-dependent realization of particular geometric dynamics. Reserve stronger causal correspondence claims for an explicit theorem.

**P1.2 — The concluding necessity claim needs stronger qualifications.**  
`main.tex`, §9, final paragraph.

> “When each axis of a wave in empty space is built from one sequence of Theorem 1 in every step, it must make the two axes run in opposite orders at equal price.”

The proved statement is that a nonzero diagonal profile with zero trace has opposite eigenvalues of equal magnitude. Applied to the particular kick construction at a common step size, this entails opposite nonzero sign classes and equal prices.

At a zero-profile step, both signs may vanish with different constituent prices. More substantially, convergence to a vacuum wave alone does not imply vacuum at each finite step.

For example, alternate profiles
\[
K_1=\operatorname{diag}(3,1),\qquad
K_2=\operatorname{diag}(-1,-3).
\]
Both can be implemented by Theorem 1. Neither is trace-free, and their axes use the same sign within each step. Nevertheless, writing \(S_K(h)\) for (6),
\[
S_{K_2}(h)S_{K_1}(h)
=I+2h
\begin{pmatrix}
0&I\\
-\operatorname{diag}(1,-1)&0
\end{pmatrix}
+O(h^2).
\]
The paired steps converge on bounded intervals to the nonzero vacuum profile \(\operatorname{diag}(1,-1)\), by the same consistency and stability reasoning used in Theorem 6.

Similarly, excluding turned pairs is necessary if A4–A5 and the specified source equation are retained. Other source assumptions need not impose that exclusion.

**Fix.** State necessity for exact, nonzero, stepwise vacuum profiles in this construction and for the particular six-stream matter model.

**P1.3 — The power normalization is verbally ambiguous by a factor of three.**  
`main.tex`, abstract, Table 1 A5, and §6 before (17).

The abstract says that

> “six equal streams carry its power as light.”

Table 1 describes power \(E\) carried by three opposite pairs. Section 6 states more precisely:

> “each of three opposite pairs of streams carries the power \(E\), half in each direction.”

The implemented stress gives every stream coefficient \(E/(2m)\). Consequently the three pairs together have coefficient \(3E/m\) in \(T_{tt}\).

If \(E\) were the total shared equally among six streams, each coefficient would instead be \(E/(6m)\), and the resulting tensor would be one third of (17). The aligned solution would then fail the stated equality \(G=T\) without a changed conversion constant.

The formulas, engine, and normalization tests agree. The issue concerns the physical description of the chosen normalization.

**Fix.** Explicitly call \(E\) the power assigned to each opposing pair, or specify the conversion between account power and total physical radiation power. Retain the distinction between equality and proportionality established by Theorem 9.

**P1.4 — The universal manuscript-verification claim exceeds the checker.**  
`main.tex`, §10, `README.md`, `check_paper.py`, especially `FORMULAS`, `body`, `check`, `f_link`, and `f_cross`.

The manuscript states:

> “Every numbered formula is evaluated on at least one explicit example.”

The checker describes a stronger procedure:

> “Its text must appear in the named place, and a separate transcription of it is evaluated against the reference model on explicit data.”

Several entries reuse a single downstream test. In particular:

- Equations (5), (6), and (7) all invoke `f_link`, which checks one two-dimensional null identity.
- Equations (14) and (15) invoke `f_area`, which checks the area identity using values supplied by `pair_state`.
- Equations (27)–(30) invoke `f_cross`, which supplies the area derivatives directly to the metric constructor.
- The text fragment for (2) omits the shear matrix itself. The fragment for (27) omits the defining expression \(A=A_0-\mathcal D_\varphi-\mathcal D_\psi\).

For example, changing the sign of the second area subtraction inside the defining equation would leave its checked fragment intact. The numerical test would continue using the original engine inputs.

The checksum layer detects changes against the distributed edition. It does not supply an independent semantic check of those equations.

**Fix.** Compare complete normalized equation bodies, supply distinct evaluations for definitions and intermediate formulas, and add mutations targeting presently unchecked portions. Alternatively, describe the checker accurately as verifying selected text fragments and related numerical identities.

**P1.5 — The full distribution described in the README conflicts with the checksum procedure.**  
`README.md`, `NOTE.txt`, `SHA256SUMS`, `reproduce.py::read_inputs`.

The README lists a nonempty `referee/` directory. The note says this directory was omitted from the supplied room. The supplied checksum list contains no entries for that directory.

The runner requires the exact equality
```python
present - {"SHA256SUMS"} == set(entries)
```
apart from its stated cache exclusion. Restoring the described referee files without changing the checksum list would make the runner reject the distribution.

Restoring the omitted `LICENSE` is also necessary to run the supplied package. That omission is explicitly disclosed and is not itself a defect in the manuscript.

**Fix.** Include all distributed referee files in the checksum list, or define a separate reproducible computational distribution with a precisely documented inventory. Test the advertised command on that complete distribution.

**P1.6 — The numerical Lipschitz certification does not control floating-point error.**  
`main.tex`, Table 2 caption, `model/calculate.py::certified_rate`, `up`, and `model/TESTS.txt`.

The derivative envelope used to cover the spaces between grid points is mathematically sound for the stated positive turning rate. The grid maximum itself comes from ordinary floating-point trigonometric evaluations without an enclosure of their rounding error.

The fixture gives a maximum of \(3.1404\) and a covered value of \(3.1434\), leaving appreciable room below \(3.15\). I see no numerical evidence that \(3.15\) fails. The distinction matters because the test record says:

> “largest grid value 3.140, never above 3.15”

and the implementation names this a certified rate.

Additionally, `up()` subtracts \(10^{-9}\) before taking the ceiling. This can round a sufficiently close value below the true bound. I found no affected printed entry.

**Fix.** Provide an explicit roundoff allowance, an interval calculation, or an analytic bound with sufficient margin. Use exact rational upward rounding where possible. Otherwise describe the grid calculation as numerical evidence supporting the selected bound.

**P1.7 — Conservation and smoothness need a precise regularity statement.**  
`main.tex`, §§1 and 8, Theorem 13.

Continuous arrival profiles yield \(A\in C^2\) and a \(C^2\) metric wherever \(A>0\). The worked tapered profile is continuous but has a derivative discontinuity at its cutoff. Calling every resulting metric smooth obscures this distinction.

The separate flux calculation is correct because the first stream differentiates its profile only along the opposite coordinate, and likewise for the second stream. For a general continuous profile, however, the full stress tensor need not have a classical covariant derivative in all directions.

**Fix.** State conservation in the distributional or flux sense for continuous profiles, and classical tensor conservation for \(C^1\) profiles. Use \(C^2\) for the minimum metric regularity. Explicitly restrict the post-pulse conclusions to the remaining positive-area region.

**P1.8 — The free-trial calibration is an extra geometric law.**  
`main.tex`, Table 1 A7 and §8 before (28).

The calculation from
\[
d\mathsf t=L(A)dA,\qquad
\sqrt A=\alpha+\beta\mathsf t
\]
to \(L=A^{-1/2}\) is correct when the trial includes the normalized area \(A=1\) and varies nontrivially in area.

The trial additionally presupposes uniform radius growth in that clock and a linear change of area in one label. A completely empty history with the zero initial data of Proposition 12 has constant area, so that particular history cannot perform the calibration.

The manuscript acknowledges the transfer of the clock to the illuminated region. The free-trial assumptions themselves deserve equally explicit treatment.

**Fix.** Specify the nonconstant calibration family, its area range and orientation, and why its affine clock is used as the coefficient of \(du\,dv\). Include these choices explicitly in A7.

### P2 — Minor polish

**P2.1 — The abstract compresses two different meanings of a fixed sequence.**  
`main.tex`, abstract and §5.

> “One unchanging sequence with a small turn, repeated in smaller and smaller steps”

is qualified later by

> “A smaller \(h\) is a different device, with weaker encounters and a smaller turn in each step.”

The ordering pattern is fixed across refinements. The numerical operations are fixed only at a given resolution. State this distinction in the abstract.

**P2.2 — The sharpness calculation in Proposition 12 is omitted.**  
`main.tex`, §8, Proposition 12.

The proof stops after establishing the bounds and the constant-input case. Its statement about \(\varphi(t)=t\) is correct, as shown independently below. Add the finite-sum calculation.

**P2.3 — Several small mathematical wording issues are avoidable.**  
`main.tex`, §§5–6.

- Theorem 6 uses \(|\dot p|\le\Lambda\) in a componentwise argument. Write the component or maximum norm explicitly.
- In Theorem 9 the trace of \(G-T\) equals \(-R_{\rm scalar}\). The final scalar sign is correct, but the phrase “its trace is the second” skips that minus sign.
- Table 2 says the error “halves with the step.” The displayed ratios approach two. Say approximately halves.
- Negative null Ricci removes a focusing contribution. It does not alone determine the instantaneous expansion of an arbitrary congruence with unrestricted initial data.

**P2.4 — Some companion descriptions overstate their domains.**  
`README.md`, `model/engine.py`, `model/calculate.py`.

The README says that the convergence theorem and area bound cover “every step size.” Theorem 6 explicitly restricts \(h\le1\).

The rotating-wave engine uses exact rational sine and cosine data. The corresponding nonzero coordinate \(u\) is not established to be rational. Describe these as rational metric data at selected events.

The rate-cover formula should use \(|\omega|\) if `certified_rate` is intended to support negative turning rates. Its current calls use positive rates.

**P2.5 — The phase dial needs an orientation convention.**  
`model/calculate.py::expansion` and `model/fixtures.json`.

The turned example \(a=i,d=1\) gives \(J=-1\), as the fixture correctly records. The independently generated phase dial uses \(J=\sin\theta\), yielding \(+1\) at a right angle. Both conventions give the same residual. Define which amplitude's phase is varied in the dial.

**P2.6 — The complex rational type violates the equality/hash contract.**  
`model/engine.py::C`.

`C(1)` compares equal to the integer \(1\), while its hash is formed from the tuple of real and imaginary parts. Equal numeric objects should have equal hashes. I found no effect on the supplied calculations. Make real-valued instances hash consistently with their real scalar equivalents, or make the mutable class unhashable.

### Attribution, provenance, and editorial inspection

The manuscript gives explicit attribution for the elementary-matrix commutator, semi-implicit Euler method, Brinkmann metric, homogeneous plane waves, related trapping phenomena, radiation cosmology, Hermitian Lorentz representation, conformal curvature formulas, and the plane-symmetric vacuum solution. I found no clear attempt to appropriate these standard results.

The supplied PDF extraction contains the same numbered results and numerical tables as the TeX source. All thirteen bibliography entries have corresponding citations. I found no unresolved citation indicator or internal cross-reference in the extracted text.

The seven table and figure captions carry the intended provenance categories. The assumptions table is labeled `[Assumed]`, and numerical bound columns have separate `[Model input / derived bound]` tags. The main remaining provenance concern is the unconditional wording of the numerical certification in the test record.

I found no Lean or proof-assistant references, AI-generation instructions, or software-development residue in the scientific prose. The README mentions a web page, film, and referee materials outside the supplied scientific calculation. No list of prohibited brand strings was provided. The source contains its stated institutional and program names, including the optional institutional TeX style.

## 4. What is solid

### 4.1 Independent derivation of the four-order result

Let
\[
\beta=\#b-\#b^{-1}
\]
at any intermediate stage. Since \(q\) is unchanged,
\[
r=r_0+\beta\bar zq.
\]

The two operations on \(p\) therefore contribute
\[
\begin{aligned}
\Delta p
&=z(r_0+\beta_a\bar zq)
-z(r_0+\beta_{a^{-1}}\bar zq)\\
&=(\beta_a-\beta_{a^{-1}})|z|^2q.
\end{aligned}
\]

The coefficient is invariant under cyclic rotation because the total signed \(b\)-count is zero. Fixing \(a\) first leaves six possibilities.

| Position of \(a^{-1}\) | Number of orders with \(a\) first | Result |
|---|---:|---:|
| Second | 2 | \(0\) |
| Last | 2 | \(0\) |
| Third, preceded by \(b\) | 1 | \(-1\) |
| Third, preceded by \(b^{-1}\) | 1 | \(+1\) |

Each has four distinct cyclic rotations. The counts are therefore \(4,16,4\) in negative, zero, positive order.

The individual price is \(|z|^2/2\), total constituent price \(2|z|^2\), and nontrivial composite price \(|z|^4/2\). At \(z=1/2\) these are \(1/8,1/2,1/32\), respectively.

**Every sign, factor, and counting step holds.** The fixture's three named orders and its nonzero cyclic classes agree.

### 4.2 Clock, null identity, and metric uniqueness

For \(p\ne0\), a free flight either starts at zero separation or terminates there, according to the sign of \(q/p\). The prescribed free-flight identity then gives \(V=qp/2\) without a continuity assumption. The zero-slope and zero-separation cases are fixed separately.

For two axes,
\[
\begin{aligned}
2\Delta V
&=q_+\cdot p_+-q\cdot p\\
&=q\cdot(p_+-p)+hp_+\cdot p_+\\
&=-hq^\mathsf TKq+h|p_+|^2.
\end{aligned}
\]
Multiplication by \(h\), followed by \(\Delta q=hp_+\), gives exactly (7).

The sign of the \(du^2\) coefficient is therefore positive with the manuscript's signature. The example distinguishing a finite null displacement from a smooth geodesic chord also checks. The smooth transverse solution joining \(x(0)=1\) to \(x(1)=0\) is
\[
x(u)=\cos u-\cot(1)\sin u,
\]
so that the change of \(xx'/2\) is \(+\cot(1)/2\).

For Theorem 4, the nine restricted polynomial coefficients are independent. This can be seen directly by shifting the null-coordinate argument by \(q^\mathsf TKq/2\), after which the ten quadratic monomials restrict to the stated nine-dimensional polynomial span. The five axial samples, three further axial samples, and one mixed sample eliminate all nine coefficients.

The four affine-test tangents span the tangent space. Under conformal rescaling, preservation of the same affine parameter forces the directional derivative of the multiplier to vanish along each. Connectedness then gives a constant multiplier.

**The theorem establishes pointwise conformal uniqueness and conditional constant scale.** It does not establish an absolute physical unit.

### 4.3 Rotating wave, convergence, and stability

For \(H=q^\mathsf TKq\), the inverse null-coordinate block has \(g^{uv}=1\) and \(g^{vv}=-H\). Direct differentiation gives
\[
\Gamma^i_{uu}=(Kq)_i,\quad
\Gamma^v_{ui}=(Kq)_i,\quad
\Gamma^v_{uu}=\tfrac12q^\mathsf TK'q.
\]
The derivative terms involving \(K'\) cancel in \(R(\partial_i,\partial_u)\partial_u\), leaving \(K_{ij}\partial_j\). Its contraction is \(\operatorname{tr}K\). Thus the rotating trace-free metric is vacuum.

The change of frame in Theorem 5 gives
\[
K_n=\mathcal R(n\omega h)K_0\mathcal R(-n\omega h),
\]
which produces the stated positive off-diagonal sine and the double angle.

For convergence, the slope truncation error is at most \(\Lambda h^2/2\) per component. Freezing the exact slope contributes the same position error, and using the updated slope contributes at most another \(\Lambda h^2\). The resulting recurrence is
\[
e_{n+1}\le[1+h(1+B)]e_n+\tfrac32\Lambda h^2.
\]
Iterating from zero error yields
\[
e_n\le \tfrac32\Lambda Th\,e^{(1+B)T}.
\]
The clock estimate follows by expanding each product and summing the two half-weighted component errors. The factor is correct.

For stability, substitute \(q=\mathcal R(\omega u)\xi\) and write \(S=s^2\). The characteristic determinant is
\[
\begin{aligned}
&(\lambda^2+S-\omega^2)(\lambda^2-S-\omega^2)
 +4\omega^2\lambda^2\\
&=(\lambda^2+\omega^2)^2-S^2.
\end{aligned}
\]
The roots and threshold follow exactly as stated. The double zero at equality has only one eigenvector in the first-order system and hence produces linear growth.

The numerical examples also agree with these expressions. For \(S=1,\omega=5/4\), the squared frequencies are \(41/16,9/16\), and the held-mode maximum radius is \(5/3\). For \(\omega=1/2\), the unstable exponent is \(\sqrt3/2\), giving an escaping radius of approximately \(104.26\) at \(u=6\).

The exact rational device comparison uses a different angular rate from Table 2. The manuscript and fixture both disclose that distinction.

### 4.4 Independent derivation of the expanding-pair residual

Write \(d=cb\) and \(z=a+td\). Then
\[
\bar z d=\ell+iJ,\qquad
mE=\ell^2+J^2,\qquad
m'=2\ell,\qquad \ell'=E.
\]

For \(g=m\eta\), put \(f=m'/(2m)=\ell/m\). The nonzero connection families are
\[
\Gamma^0_{00}=f,\qquad
\Gamma^0_{ij}=f\delta_{ij},\qquad
\Gamma^i_{0j}=f\delta^i_j.
\]
Using the specified curvature convention,
\[
\operatorname{Ric}_{00}=-3f',\qquad
\operatorname{Ric}_{ii}=f'+2f^2,
\]
and hence
\[
R=-\frac6m(f'+f^2),\quad
G_{00}=3f^2,\quad G_{ii}=-2f'-f^2.
\]

Now
\[
f'=\frac{Em-2\ell^2}{m^2}
=\frac{J^2-\ell^2}{m^2}.
\]
Consequently
\[
\begin{aligned}
G_{00}&=\frac{3E}{m}-\frac{3J^2}{m^2},\\
G_{ii}&=\frac{E}{m}-\frac{3J^2}{m^2}.
\end{aligned}
\]

The opposite streams cancel their mixed components. Each pair supplies \(E/m\) in the time-time component and in its own spatial component. Summing the three pairs gives exactly (17).

Therefore
\[
G-T=-\frac{3J^2}{m^2}\operatorname{diag}(1,1,1,1).
\]

Tracing with \(g^{-1}\) gives
\[
-R=\frac{6J^2}{m^3},
\]
confirming the negative scalar curvature in (18).

For a null \(N=(1,\hat n)\),
\[
\operatorname{Ric}(N,N)
=G_{00}+G_{ii}
=\frac{4\ell^2-2J^2}{m^2}.
\]
The minimum-scale value is indeed \(-2E/m\).

In the aligned branch,
\[
m=Et^2,\qquad \tau=\sqrt E\,t^2/2,
\]
so
\[
\rho=\frac{3E}{m^2}=\frac{3}{4\tau^2}.
\]

**All signs and factors hold.** The non-proportionality result for \(J\ne0\) is particularly solid because the scalar trace alone excludes proportionality to the traceless source.

Every row of Table 3 follows from these formulas. For example, the turned case at \(t=1/2\) gives \(m=5/4\), residual \(-48/25\), and null Ricci \(-16/25\), exactly as printed.

An empty initial account gives alignment algebraically. At the empty event itself the metric is degenerate, so the field equation applies only on the positive-scale branches, as the theorem specifies.

### 4.5 The loop and conformal obstruction

The Hermitian representation gives
\[
\det H(X)=2X^uX^v-(X^x)^2-(X^y)^2.
\]
The polarized adjugate identity supplies the factor \(1/4\) in the generator. Expansion of the commutator gives the four-dimensional contraction
\[
2\bigl(\langle P,Y\rangle\langle P,Z\rangle
-\langle P,P\rangle\langle Y,Z\rangle\bigr).
\]
For null \(P\), this has exactly the claimed rank-one form.

The three displayed nilpotents sum to the required traceless matrix. Their individual squares vanish. Each affine factor has determinant one, and the group commutator begins with \(+t^2[W_X,W_Y]\).

For Proposition 11, the conformal trace equation gives
\[
2\mu\varpi
=2\varpi_u\varpi_v-\varpi_x^2-\varpi_y^2.
\]
The vanishing mixed derivatives force \(\mu\) to be constant. Differentiation in \(u\) then gives
\[
\varpi_{uu}\varpi_v=0.
\]
Nonzero \(\Phi\) forces \(\varpi_v=0\) locally and therefore \(\Psi=0\) there.

Both results hold in the exact scope stated. The loop construction supplies no neighboring-point connection, a limitation the text explicitly recognizes.

### 4.6 Independent derivation of the area recurrence and crossing numbers

At tick \(n\), a pair that arrived at tick \(i<n\) contributes
\[
(n-i-\tfrac12)h^2E_i
\]
to the latest half-gain. Hence
\[
D_n=h^2\sum_{i=0}^{n-1}(n-i-\tfrac12)E_i.
\]
Subtracting consecutive readings gives
\[
D_{n+1}-D_n
=h^2\sum_{i<n}E_i+\tfrac12h^2E_n
=hV_n+\tfrac12h^2E_n.
\]

The Lipschitz left-sum error is at most \(\Lambda nh^2/2\). The weighted local remainder in the double integral is bounded by
\[
\Lambda\int_0^h(h-x)x\,dx=\frac{\Lambda h^3}{6}.
\]
Summing yields the stated bound.

For the omitted sharpness calculation, take \(E_i=ih\) and \(T=nh\). The sums give
\[
V_n=\frac{T^2-Th}{2},
\]
\[
D_n=\frac{h^3n(n-1)(2n-1)}{12}
=\frac{T^3}{6}-\frac{T^2h}{4}+\frac{Th^2}{12}.
\]
Thus both leading constants claimed in Proposition 12 are attained.

For the tapered pulse,
\[
\mathcal D(t)=
\begin{cases}
t^2/2-t^3/6,&0\le t\le1,\\
t/2-1/6,&t\ge1.
\end{cases}
\]
At \(t=2\), each pulse contributes \(5/6\), leaving area \(1\).

At the tabulated resolutions, \(1/h\) is an integer. Substitution of the tapered samples into the finite sum gives
\[
A_h=1-\frac32h+\frac16h^2.
\]

| Ticks | Recomputed area | Recomputed signed error | Upward-rounded bound |
|---:|---:|---:|---:|
| 8 | 0.635417 | −0.364583 | 0.541667 |
| 16 | 0.815104 | −0.184896 | 0.260417 |
| 32 | 0.906901 | −0.093099 | 0.127605 |
| 64 | 0.953288 | −0.046712 | 0.063152 |
| 128 | 0.976603 | −0.023397 | 0.031413 |

Every entry agrees with Table 4 and the fixture.

### 4.7 Independent check of the crossing curvature and vacuum tides

Set \(r=\sqrt A\) and \(L=1/r\). The relevant transverse connection coefficients are
\[
\Gamma^i_{ui}=\frac{r_u}{r},\quad
\Gamma^i_{vi}=\frac{r_v}{r},\quad
\Gamma^u_{ii}=\frac{rr_v}{L},\quad
\Gamma^v_{ii}=\frac{rr_u}{L}.
\]
The null-coordinate coefficients are \(L_u/L\) and \(L_v/L\).

The longitudinal Ricci component becomes
\[
\begin{aligned}
\operatorname{Ric}_{uu}
&=-\frac2r\left(r_{uu}-\frac{L_u}{L}r_u\right)\\
&=-\frac2r\left(r_{uu}+\frac{r_u^2}{r}\right)\\
&=-\frac{A_{uu}}A=\frac{\varphi}{A}.
\end{aligned}
\]
The \(vv\) component follows identically.

Since \(A_{uv}=0\),
\[
r_{uv}=-\frac{A_uA_v}{4r^3},\qquad
(\ln L)_{uv}=\frac{A_uA_v}{2A^2}.
\]
Therefore the two contributions to \(\operatorname{Ric}_{uv}\) cancel exactly. The transverse Ricci components vanish.

For the transverse curvature, direct multiplication of the connection coefficients gives
\[
R^x{}_{xyy}=\frac{2r_ur_v}{L}
\]
in the engine's index ordering. Lowering the output index and normalizing all four transverse vectors yields
\[
\mathcal K=-\frac{2r_ur_v}{Lr^2}
=-\frac{A_uA_v}{2A^{3/2}}.
\]

After both pulses,
\[
A_u=-\mathsf a,\qquad A_v=-\mathsf b.
\]
Thus \(\mathcal K<0\) for positive totals. For a unit longitudinal observer with \(2\alpha\beta L=1\), the transverse tidal eigenvalue is
\[
-\frac{2\alpha\beta r_{uv}}r
=\frac{\mathsf a\mathsf b}{4A^{3/2}}
=-\frac{\mathcal K}{2}.
\]
Vanishing Ricci trace fixes the longitudinal eigenvalue at \(\mathcal K\).

Finally,
\[
\tau^2=\frac{8A^{3/2}}{9\mathsf a\mathsf b}
\]
gives \(\mathcal K=-4/(9\tau^2)\).

At the worked event, \(A=1\) and both totals equal \(1/2\). The tidal values are \(1/16,1/16,-1/8\), and \(\tau^2=32/9\). These agree with the manuscript and fixtures.

**Every curvature sign, normalization factor, and coordinate-transformation factor checked here holds.**

### 4.8 Companion implementation

The strongest engineering component is `model/engine.py::geometry`. Its inverse-metric derivative, differentiated Christoffel symbols, Riemann index order, Ricci contraction, and Einstein tensor agree by inspection with the manuscript's conventions.

The supplied tests include meaningful independent controls using flat space in curvilinear coordinates, a sphere factor with known curvature, tensor symmetries, altered source normalization, an incorrect lapse, and unbalanced wave axes.

The exact rational loop interpolation is also appropriately designed. Each three-factor map has degree at most three. Its determinant-one inverse is its adjugate and has the same degree bound. The square loop therefore has degree at most twelve, making thirteen distinct interpolation nodes sufficient.

All displayed Table 2 entries agree with the supplied fixture. As an additional hand check, the ten-step calculation gives a final transverse slope component of approximately \(-0.18284\), compared with approximately \(-0.30598\) from the continuous closed form. Their difference agrees with the reported \(0.12314\). The tabulated bound follows from \(1.5(3.15)e^{1+\sqrt2}h\).

The analytical proofs carry substantially more weight than the recorded finite pass counts. The package is useful as a regression and calculation reference.

## 5. Confidence

Percentages for mathematical claims concern correctness under the listed hypotheses. For physical identification, the probability concerns literal applicability to nature. That assessment is necessarily subjective because the supplied material contains no empirical test.

| Claim | Confidence | Reason |
|---|---:|---|
| C1 | 100% | The premises are explicitly imposed. The independent physical validity of the inherited framework is a separate question. |
| C2 | 5% | The proposed physical readings have no independent calibration or observational support in the supplied material. |
| C3 | 99.99% | Direct finite algebra and the linearity obstruction are decisive. |
| C4 | 99.9% | The clock identity, polynomial determination, and affine rescaling argument check out. |
| C5 | 99.8% | The frame change, vacuum curvature, convergence estimate, and characteristic polynomial agree independently. |
| C6 | 99.9% | The semigroup argument and the complete Einstein residual calculation hold under A4–A5. |
| C7 | 99.8% | The Hermitian identity, contraction, and nilpotent factorization are consistent. |
| C8 | 99.7% | The conformal obstruction follows from the Hessian constraints and their integrability. |
| C9 | 99.99% | The recurrence, error estimates, and leading sharpness constants follow from direct finite sums. |
| C10 | 99.8% | Independent curvature and tidal calculations agree, subject to the regularity and positive-area qualifications. |
| C11 | 30% | The proposed necessity holds in a restricted interpretation. Bare continuum convergence admits explicit alternatives. |
| C12 | 60% | The numerical results have strong support, but comprehensive independent formula coverage and the advertised distribution procedure are overstated. |

**Work as a whole — 98%.** This is my probability that the principal conditional mathematical constructions, including the three gravitational examples and the two substantive obstruction results, remain correct following a complete independent technical audit. It excludes empirical validation of the account interpretation, priority claims, and guaranteed operation of the distributed reproduction command.

## 6. What would change my mind

### Toward stronger acceptance

- A precise causal correspondence theorem relating compatible encounter histories to the causal structure of the constructed spacetime.
- A derivation that independently fixes the geometric readings and matter normalizations now supplied by A4–A7.
- A selection rule for encounter sequences, tested against histories that presently produce incompatible source equations.
- A physical measurement distinguishing the proposed account interpretation from other realizations of the same known metrics.
- A complete reproducible distribution, independent numerical enclosures for Table 2, and equation-specific verification covering the unchecked definitions.

The first four developments would increase the scientific scope. The last would increase confidence in the engineering claims.

### Toward rejection

- A counterexample satisfying the exact hypotheses of any principal theorem while violating its stated conclusion.
- An independent tensor calculation producing different curvature or stress factors with the same signature, coordinates, and Riemann convention.
- A demonstrated failure of the numerical tables to regenerate from the complete, intended distribution.
- Evidence that the proposed physical normalizations contradict an independently specified account-to-stress calibration.
- An insistence that producing these examples establishes a general gravitational law or proves physical causal correspondence without additional arguments.

## 7. Not checked

I read all fourteen supplied source blocks, including the manifest, note, TeX manuscript, extracted PDF text, README, checksum list, requirements, reproduction script, manuscript checker, engine, calculation script, fixtures, test record, and both unit-test files.

The following remain unverified.

- **Execution and byte-level reproduction.** No interpreter or execution facility was available. I could not run the 34 recorded model checks, the unit tests, fixture regeneration, or checksum comparisons. This requires the actual distributed files and a supported Python runtime.
- **Complete floating-point regeneration.** I did not independently calculate all 8,001 grid samples, every wave-resolution maximum, every stored trajectory coordinate, or every large rational numerator in the twelve-step comparison. This requires execution or an independent numerical implementation.
- **Original PDF and compilation.** The extracted text allows comparison of contents. It cannot establish the original visual rendering, hyperlink operation, or compilation of the institutional style and fallback branches. Those require the actual PDF and TeX environment.
- **External references and priority.** The cited papers, lecture notes, book passages, DOI targets, repository release, and earlier pair-history manuscript were unavailable. Their existence, exact equation references, historical priority, and substantive correspondence require access to those sources.
- **Omitted materials.** The license, referee directory, referenced web page, and film were unavailable. I cannot verify their contents or their agreement with the advertised distribution.
- **Physical applicability.** No independent observations, experimental protocols, calibrated source measurements, or account-to-instrument mappings were supplied. Those are necessary to evaluate the proposed physical identifications beyond mathematical consistency.
