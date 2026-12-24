<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T04:17:32.783069+00:00, input_sha256=6d8de89a7e0dc1fc274088181f47dda803fc50253746158c8dd633ba5f67ca00 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several sound conditional mathematical constructions, including the order-dependent shear, the rotating-wave approximation, the cosmological residual identity and the crossing-stream solution. It does not establish that reversible exchanges determine a physical gravitational theory, and the physical assumptions are more extensive than Table 1 acknowledges. The most important problem is the normalization of the six-stream stress tensor, which is essential to the advertised equivalence between alignment and Einstein's equation and is accompanied by an incorrect metric-lowering formula. I also found a purported escaping trajectory in the companion data that is analytically bounded for all time. The mathematical core merits preservation, but the physical claims, numerical examples and verification claims require correction before publication.

## 2. Claims

I read all eleven files listed in `MANIFEST.txt`, including the extracted PDF text, fixtures, both test files and reproduction instructions. My assessment of the software is based on source inspection and independent calculations. I did not execute it.

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | Reversible linear pair changes, inverse-price equality and retained encounter order constitute the underlying model. | ASSUMED | §2, P1–P3 and A1 | Explicitly admitted. The price and determinant relation follow with isotropically averaged unit inputs. The prior paper's physical interpretation is unavailable for independent inspection. |
| C2 | The four prescribed encounters produce exactly four negative, sixteen zero and four positive order coefficients. A fixed linear sequence cannot generate a kick controlled by an unknown account intensity. | PROVED | Theorem 1, Proposition 14 | Correct for arbitrary complex initial entries, the prescribed conjugate amplitudes and exactly one occurrence of each labeled move. Proposition 14 requires fixed state-independent linear maps and independently variable inputs. |
| C3 | Free flight uniquely fixes the scalar clock, and the chosen two-axis extension gives an exact quadratic null-step identity. | PROVED | Proposition 2, Theorem 3 | Correct for real scalar accounts, both zero conditions and the free-flight identity for every positive interval. The vector result requires two real axes, the additive clock, a real symmetric \(K\), and the stated kick followed by drift. Additivity is extra input. |
| C4 | Nine specified null directions determine the quadratic form up to scale, and four affine null directions fix that scale globally. | PROVED | Theorem 4 | Correct at a fixed event with the stated nine displacements. The global conclusion requires a smooth nondegenerate metric on a connected region, the specified property everywhere, the Brinkmann profile independent of \(v\), and the common affine-parameter condition along the four specified directions. The availability of all nine directions at one event is a separate hypothesis. |
| C5 | The repeated rotating device realizes the sampled wave dynamics, converges at first order, and has the stated continuous-wave stability threshold. | PROVED | Theorems 5–6, Proposition 7, equations (9)–(13) | Correct for the specified two-axis device, \(s>0\), real \(\omega\), step-dependent strength and rotation, and the prescribed initial data. The convergence bound requires a common componentwise Lipschitz constant for \(p,\dot p\), the row-sum bound, identical initial conditions, \(0<h\le1\) and \(nh\le T\). Stability concerns the continuous equation and all initial data collectively. One companion trajectory is incorrectly classified. |
| C6 | The elapsed-time assumptions select a shear, and the resulting cosmology obeys the specified Einstein equation exactly when \(J=0\). | PROVED | Theorems 8–9 | The shear characterization requires a continuous price-reversible semigroup on \(t\ge0\), identity at zero, a fixed \((1,0)\), and strict price growth on every doubling. The residual theorem requires \(b,c\ne0\), \(d=cb\), \(m>0\), equation (16) and precisely the normalization in (17). The latter is a substantive additional assumption. |
| C7 | A reversible matrix loop realizes a prescribed curvature-like commutator at a point, and a single conformal factor cannot support both specified opposed streams at one point. | PROVED | Theorem 10, Proposition 11 | The loop identities hold for real four-vectors, the stated Minkowski product, the assigned generator and small real loop parameter. The obstruction requires positive three-times-differentiable \(\Omega\) on a connected open Minkowski domain and exactly \(G=\Phi\,du^2+\Psi\,dv^2\) in the stated coordinates. Neither result supplies a general spacetime connection. |
| C8 | Latest-tick half gains implement a double integral of the arrival power with the advertised bounds. | PROVED | Proposition 12 | Correct for \(h>0\), fresh pairs included in their arrival tick, zero initial readings, \(E_i=\varphi(ih)\), nonnegative Lipschitz \(\varphi\) with constant \(\Lambda\), and \(nh\le T\). Constant input is exact. |
| C9 | The specified crossing metric solves Einstein's equation for two separately conserved null streams. | PROVED | Theorem 13 | Correct wherever \(A>0\), with the additive area of (27), sufficient differentiability for curvature, and the prescribed lapse \(A^{-1/2}\). The Lipschitz profiles of Proposition 12 suffice. The geometric ansatz carries much of the result. |
| C10 | After both streams stop, their positive integrated powers leave a Kasner vacuum with the stated tidal eigenvalues. | ARGUED | §8, equations (31)–(32) | Correct where a positive-area region exists after both compactly supported arrivals end. The coordinate transformation is valid. The claim about all longitudinally moving observers needs a short missing calculation, supplied below. |
| C11 | The chosen account readings have the stated physical meanings, and Table 1 lists all physical identifications required. | IDENTIFIED | Abstract, §§2, 4–8, Table 1 | The identifications produce consistent examples after additional choices. Table 1 is incomplete. No independent physical measurement or predictive test is reported. |
| C12 | The companion regenerates every numerical result and independently checks the manuscript's formulas. | ARGUED | §10, `README.md`, `check_paper.py`, `TESTS.txt` | Substantial finite verification exists. Some checks establish considerably less than their descriptions suggest. The supplied distribution cannot be reproduced as instructed without additional packaging material. |

The physical identifications in C11 have distinct empirical requirements.

| Identification | Present support | Observation that would test it |
|---|---|---|
| A2–A3, slope, separation and clock | Algebraic consistency of the selected discrete dynamics | Independently measure the ray separation, slope, clock and relative acceleration while varying encounter order at fixed price. |
| A4–A5, intensity, metric scale and radiation | Conditional agreement of a selected metric and stress tensor | Measure local clock rates, lengths and radiation stress independently of the account readings, including the absolute proportionality between power and stress. |
| A6, directional generator | Exact matrix representation and contraction | Compare a physically realized small-loop transport with independently determined spacetime holonomy, including its normalization and orientation. |
| A7, accumulated intensity, area and lapse | Exact recurrence and a conditional Einstein solution | Independently measure transverse area, longitudinal clock calibration and the residual tidal field for controlled arrival profiles. |

These would test the identifications only if the accounts and reported physical quantities were independently accessible. Defining both through the same mathematical prescription cannot provide that evidence.

## 3. Problems

### P0 — The six-stream stress normalization is essential and the stated metric dual is incorrect

**Location:** `main.tex` §6, immediately before (17), Table 1 A5, Theorem 9. Also `engine.py`, `six_streams`.

The manuscript writes

> “A stream with one form \(N_\flat=dt\mp dx^i\) has stress \(\tfrac{E}{2m}N_\flat\otimes N_\flat\).”

For the specified metric and vector,

\[
g=m\eta,\qquad N=\partial_t\pm\partial_i,
\]

metric lowering actually gives

\[
N^\flat_g=m(dt\mp dx^i).
\]

The one-form printed in the manuscript belongs to the affine tangent \(k=N/m\). Thus the literal metric-dual statement is wrong by a factor of \(m\), which enters twice in the stress tensor.

The code effectively uses the corrected normalization. Its two intermediate covectors are \(k^\flat_g\) and \(k^\flat_g/m\), giving the intended stress.

There is a second, more consequential issue. A5 specifies three opposite pairs of equal streams. Equal sharing and separate conservation allow

\[
T_{\mathrm{stream}}
=\frac{CE}{2m}\,k^\flat_g\otimes k^\flat_g
\]

for a constant \(C\). Every such choice gives six equal separately conserved streams. Their sum is

\[
T_C=\frac{CE}{m}\operatorname{diag}(3,1,1,1).
\]

For \(J=0\), the geometric Einstein tensor is

\[
G=\frac{E}{m}\operatorname{diag}(3,1,1,1).
\]

Consequently alignment suffices for equality only with \(C=1\). The choice of units \(G=T\) does not independently establish the conversion of the account's measured intensity coefficient into radiation stress.

The abstract says

> “The resulting expanding metric satisfies Einstein's equation with its own six streams of light exactly when the two amplitudes are aligned.”

The proof actually establishes this conditional on equation (17), including its absolute normalization.

**Fix.** Write \(k=N/m\) and \(k^\flat_g=dt\mp dx^i\). Explicitly add the per-stream stress normalization to A5, explain whether \(E\) denotes power per opposite pair or aggregate power, and qualify the abstract accordingly. Preserve Theorem 9 with equation (17) as an explicit hypothesis.

### P0 — The companion's escaping trajectory is bounded

**Location:** `calculate.py`, `wave`, construction of `tracks`; `fixtures.json`, `wave.tracks.escaping`; `TESTS.txt`, statement about escaping rays.

Both tracks use

\[
s^2=1,\qquad q(0)=(1,0),\qquad p(0)=0.
\]

The track labeled `escaping` uses \(\omega=1/2\).

Put \(a=\sqrt{1+\omega^2}\). These precise initial conditions have the exact solution

\[
q(u)=\mathcal R(\omega u)
\begin{pmatrix}
\cos au\\
-\dfrac{\omega}{a}\sin au
\end{pmatrix},
\qquad
p(u)=\mathcal R(\omega u)
\begin{pmatrix}
-\dfrac1a\sin au\\
0
\end{pmatrix}.
\]

Direct differentiation verifies the initial conditions and wave equation. In particular,

\[
|q(u)|^2
=\cos^2 au+\frac{\omega^2}{1+\omega^2}\sin^2 au
\le1.
\]

This ray stays bounded even when \(\omega=1/2\). It lives entirely in the oscillatory mode.

The fixture's final reported point, approximately \((-0.87589,0.31112)\), is consistent with that bounded solution.

Proposition 7 correctly says

> “For \(s^2>\omega^2\) some grow exponentially.”

The companion checks only that one squared frequency is negative. It never verifies that the trajectory called `escaping` excites that mode.

**Fix.** For the escaping example use \(q(0)=(0,1)\), \(p(0)=0\). In the rotating frame, with \(\gamma=\sqrt{1-\omega^2}\), this gives

\[
\xi(u)=
\begin{pmatrix}
(\omega/\gamma)\sinh(\gamma u)\\
\cosh(\gamma u)
\end{pmatrix}.
\]

Regenerate the fixture and add a test against this analytic solution. Retain the existing bounded trajectory as a useful counterexample to the stronger assertion that every ray escapes below threshold.

### P0 — The claim that finite sequences produce the three metrics exceeds the proofs

**Location:** `main.tex` §§1, 4–5, 8–9.

The introduction says

> “What we add is a finite sequence of reversible pair changes that produces each of them, together with the exact conditions under which it does and does not.”

For the wave, Theorem 3 establishes

\[
g_{(u,v,q)}(\Delta x,\Delta x)=0
\]

with the metric evaluated at the starting event. This is a precise finite algebraic identity. It does not imply that the two endpoints are connected by a null geodesic of the smooth metric.

An explicit counterexample uses \(K=\operatorname{diag}(1,-1)\), \(h=1\), \(q=(1,0)\), \(p=0\). The cycle gives

\[
q_+=(0,0),\qquad p_+=(-1,0),\qquad \Delta V=0.
\]

The smooth geodesic joining the stated transverse endpoints over \(0\le u\le1\) must instead have

\[
x(u)=\cos u-\cot(1)\sin u,\qquad y(u)=0.
\]

Its null-coordinate increment is

\[
\Delta v
=\frac12[x x']_0^1
=\frac12\cot(1)\ne0.
\]

Thus the discrete endpoints do not have the claimed stronger geometric relationship.

Theorems 5–6 establish convergence of ray states to the smooth wave equation. Refinement also changes both \(|z|^2=hs^2\) and the rotation angle. The repeated step is unchanged within each train.

For the crossing construction, Proposition 12 proves convergence of a discrete area reading. Table 4 itself says

> “The limiting area is exactly \(1\).”

Every listed finite area differs from that value. The smooth curvature calculation subsequently uses the continuum area and its derivatives.

**Fix.** Describe the result as an exact finite realization of certain algebraic updates, a convergent discretization of the ray and area equations, and conditional continuum metric constructions. Explicitly distinguish the frozen quadratic-form identity from finite null-geodesic separation. The more careful statements of the individual theorems can largely remain.

### P0 — The elapsed-time domain contradicts the zero-crossing and minimum claims

**Location:** `main.tex` §6, Theorem 8 and prose following Theorem 9, Table 3, Figure 2.

The elapsed label is stipulated to satisfy \(t\ge0\). Write

\[
\ell_0=\Re(\bar a d),\qquad
t_*=-\frac{\ell_0}{E}.
\]

Then

\[
m(t)=E(t-t_*)^2+\frac{J^2}{E}.
\]

The manuscript states

> “When \(J=0\) the first account passes through zero at one value of \(t\).”

Its own aligned example \(a=d=1\) has that zero at \(t=-1\). There is no zero on the stipulated elapsed-time domain.

Likewise, the assertion that the smallest squared scale equals \(J^2/E\) requires \(t_*\) to belong to the domain. For \(a=1+i,\ d=1\),

\[
m(t)=(1+t)^2+1.
\]

Its minimum on \(t\ge0\) is \(2\), whereas \(J^2/E=1\). This example also has no negative-null-Ricci interval on the stipulated domain.

Table 3 and Figure 2 already use negative labels. The formulas themselves naturally extend to the full real line.

**Fix.** After Theorem 8 explicitly extend the shear to the group \(U(ct)\) for all real \(t\) using reversibility. Specify which connected positive-scale branch is expanding. Alternatively retain \(t\ge0\) and qualify all zero, minimum and contracting-branch statements.

### P0 — The rotating-wave curvature sample uses an inconsistent phase

**Location:** `calculate.py`, `wave`; `engine.py`, `rotating_wave`; `fixtures.json`, `wave.tide_sample`.

The code evaluates the rotating-wave metric at \(u=0\) with

\[
(\cos 2\omega u,\sin 2\omega u)=(3/5,4/5).
\]

Equation (10) at \(u=0\) requires \((1,0)\). The stored tidal sample is consequently

\[
(0,0,3/5,4/5)
\]

where equation (12) for the declared profile and point requires \((0,0,1,0)\).

The supplied jets are self-consistent for a phase-shifted wave. The generic curvature test remains useful. The sample does not verify the particular profile at the declared coordinate.

There is a related parameter distinction in the twelve-step rational comparison. Its turn has cosine \(4/5\) and sine \(3/5\) with \(h=1/8\), giving an angular frequency \(8\arctan(3/4)\). This is a different experiment from the convergence table's \(\omega=5/4\). The README acknowledges the rational turn, but the fixture groups the data under a common `omega` field.

**Fix.** Use the correct phase at zero or introduce an explicit phase parameter. Store the rational-turn experiment separately with its own parameters. Test the correspondence between the declared coordinate and the supplied derivative data.

### P1 — The physical assumptions table is incomplete

**Location:** `main.tex` §2, Table 1, §§4, 6–8.

The text says

> “Table 1 lists everything else that we put in.”

Additional choices include the following.

- **The two-dimensional clock.** Proposition 2 is scalar. Free-flight nullness and both vector zero conditions alone also permit
  \[
  V(q,p)=\frac12q\cdot p+c(q_1p_2-q_2p_1)^2.
  \]
  The added quantity is invariant under \(q\mapsto q+hp\). Even rotational invariance does not remove this freedom. The manuscript selects addition of axis readings.
- **Independent null directions at a common event.** With \(v=q\cdot p/2\) and \(h=1\), a specified outgoing slope \(w=p-Kq\) satisfies
  \[
  2v=q\cdot w+q^TKq.
  \]
  At generic fixed \(q,v\), the nine slopes in Theorem 4 cannot all obey this relation. Independent ray offsets \(v_0\), introduced later, or an equivalent translation freedom must be allowed.
- **The homogeneous metric ansatz.** A4 requires a common scale. Equation (16) also selects a conformally Minkowski background with flat spatial slices and a specified time coordinate.
- **The stream normalization.** The missing factor choice is discussed above.
- **The crossing lapse.** The free trial gives \(d\mathsf t/dA=A^{-1/2}\) under its stated linear-radius hypothesis. Identifying that derivative with the metric coefficient \(g_{uv}\), then retaining its dependence on \(A\) for two varying labels, is an additional geometric prescription.

The final choice deserves emphasis. A calibration along one family of trials does not determine an unrestricted two-variable metric away from those trials.

**Fix.** Expand Table 1 to distinguish the conventions, geometric ansätze, normalization choices and continuation assumptions. State which identifications are independently testable.

### P1 — Table 2 uses a sampled Lipschitz maximum as a certified bound input

**Location:** `main.tex` Table 2; `calculate.py`, `wave`; `fixtures.json`, `wave.lipschitz`.

The caption states

> “for which \(\Lambda=2.546\). The bound is (11).”

The code takes a maximum over 801 floating-point samples. A sampled maximum of a derivative ordinarily supplies a lower estimate of its supremum. It does not certify a global Lipschitz upper bound.

There is a small rounding distinction as well. Substituting the printed \(2.546\) into (11) at \(h=1/40\) gives approximately \(1.067503\), which rounds to \(1.068\). The table gives \(1.067\), consistent with the more precise sampled input used by the code. The table and fixture agree with each other.

I independently established that \(2.546\) is a valid upper bound for this example, using the analytic solution in Section 4 below. The theorem and substantive numerical conclusion survive.

**Fix.** Supply an analytic or certified interval bound. State that the errors are maxima over grid times. Label the bound column as a derived bound using a specified Lipschitz estimate, and round rigorous upper bounds outward if they are intended to remain literal inequalities.

### P1 — The curvature-like loop needs a clearer physical interpretation

**Location:** `main.tex` Table 1 A6, Theorem 10 and surrounding prose.

A6 says

> “Each spacetime direction is assigned the reversible change defined in (22).”

Equation (22) defines a generator \(W_X\). It need not be invertible. For example, \(W_P=0\).

The reversible objects are the matrices constructed in Theorem 10(iii). The theorem proves a pointwise representation and a commutator contraction. It does not derive a Levi-Civita connection, establish transport between distinct points, or deduce the chosen generator from P1–P3.

The text mostly acknowledges the pointwise limitation. The table should be equally precise.

**Fix.** Describe A6 as assigning a generator and a rule for representing its infinitesimal action. Specify the loop orientation and distinguish the algebraic Ricci-shaped contraction from physically determined spacetime curvature.

### P1 — Several conclusions are too general for their hypotheses

**Location:** `main.tex` §§5, 7–9.

**The conformal obstruction.** Proposition 11 proves a restriction on a specified conformal metric and fixed opposing null covectors. The prose concludes

> “Two streams alone require a transverse scale that differs from the scale along the beams.”

The proposition does not classify unrestricted two-stream geometries. Restrict this sentence to the metric family under consideration.

**The proposed selection law.** Section 9 says a physical law

> “must make the two transverse axes of a wave in empty space run in opposite orders at equal price”.

That follows for a nonzero trace-free wave realized by one standard four-encounter block per eigenaxis with a common step. Other permitted linear sequences can synthesize the same net kick. For example, one axis could use two half-strength blocks and the other one full-strength block before the common drift.

**The remaining proper time.** Equation (32) makes \(\tau\) the remaining proper time of the fixed-spatial-coordinate Kasner observers. A longitudinally moving observer generally accumulates a different amount of proper time.

**Fix.** State the relevant realization class or observer family in each conclusion.

### P1 — Reproduction and formula-verification claims exceed the checks

**Location:** `main.tex` §10; `README.md`; `check_paper.py`; `calculate.py`; `reproduce.py`; `test_paper.py`.

The manuscript states

> “A companion package in the Python standard library regenerates every number in the tables and figures.”

The checker describes its method as

> “Each formula is handled twice.”

The implementation has several limitations.

- Five formula entries, `K`, `bound`, `tide`, `loop` and `areabound`, have no independent evaluator in `FORMULAS`. Separate finite examples cover portions of them.
- Some checks compare substrings. The `K` fragment omits the overall \(s^2\) prefactor, and the `kasner` fragment checks only the final curvature formula.
- The price test checks the trace expression without testing the determinant equivalence.
- The assumption table is checked for seven rows. The tag checker accepts either supported tag on any caption, irrespective of its meaning.
- Figure 1 receives partial structural checking. The expressions and geometry of Figures 2 and 3 are not rebuilt and compared.
- Several output fields are literal expected strings. Some have accompanying independent calculations, but the fixture alone does not reveal that distinction.
- `TESTS.txt` records thirty model-check messages. It is not an execution record for the separate unit-test suite.

The supplied room also lacks the `SHA256SUMS` file required by `reproduce.py`. `MANIFEST.txt` uses a different format, and the supplied source names do not preserve the expected `model/` and `tests/` paths.

This establishes a limitation of the supplied review material. It does not establish that the separately advertised release lacks those files.

**Fix.** Supply the actual runnable directory structure and checksum file. Narrow the verification description to the tested expressions, examples and figures. Add mutation tests for omitted prefactors, lapse normalization, trajectory classification, phase consistency and incorrect provenance tags.

### P1 — Missing regularity qualifications and incomplete tidal argument

**Location:** `main.tex` §§5 and 8.

The general plane-wave discussion introduces a varying \(K\) and immediately differentiates it. State sufficient smoothness, for example \(K\in C^2\), for the classical metric and curvature calculation. The explicit sinusoidal profile satisfies this requirement.

The crossing theorem should likewise state its differentiability requirements and the positive-area domain. The existing Lipschitz input hypothesis already provides sufficient regularity for the worked construction.

The claim about the tidal spectrum for every observer in the beam plane is correct, but the manuscript supplies neither the general boost calculation nor an equivalent argument. The code checks one observer in one example.

**Fix.** State the regularity conditions explicitly and add the short boost argument given in Section 4.

### P1 — Standard mathematical machinery needs clearer attribution

**Location:** `main.tex` §§4–7.

The classical elementary-matrix commutator and the known gravitational metrics are acknowledged. The paper also acknowledges related rotating-wave trapping results.

The kick-followed-by-drift update is the familiar symplectic Euler discretization of the transverse ray equation. The Hermitian-matrix representation of Lorentz vectors, the conformal transformation formulas, and the affine reparameterization of null geodesics are standard machinery.

The manuscript would benefit from appropriate citations or short derivations, particularly where these results enter uniqueness and obstruction proofs. I found no basis in the supplied material for alleging deliberate misattribution or claiming that the particular combined construction is already published.

**Fix.** Identify the standard ingredients by name and distinguish them from the proposed account interpretation.

### P2 — Several statements need tighter wording or provenance

**Location:** `main.tex` §§3–8, `TESTS.txt`, `engine.py`.

- The order classes count labeled operations. When \(z=0\), all physical slope changes vanish. When \(q=0\), the measured change also vanishes regardless of class.
- The composite price is generally nonadditive. The categorical statement that it differs from the sum has an exception at \(|z|=2\) for nonzero \(\sigma\), where both prices equal \(8\).
- At \(z=1/2\), `TESTS.txt` gives composite price \(1/32\) without restricting the statement to nonzero order coefficients. The sixteen identity composites have zero price.
- Alignment concerns \(a\) and \(d=cb\). For arbitrary complex \(c\), it does not necessarily describe the relative phase of \(a\) and \(b\). It also includes real negative proportionality.
- The language about \(u\) being an affine parameter should specify rays with nonzero \(du\). The null generators parallel to \(\partial_v\) have constant \(u\).
- The incoming power is obtained from the first intensity gain divided by \(h^2\). The text should state that normalization explicitly.
- At discrete resolution,
  \[
  D_{n+1}-2D_n+D_{n-1}
  =\frac{h^2}{2}(E_n+E_{n-1}).
  \]
  The statement that the acceleration equals the arriving power is exact in the continuum limit.
- `engine.py` says floating point occurs only in functions ending in `_float`. The internal `_expm4` function also uses floating point. Its scaling rule additionally assumes nonnegative time, which should be documented or corrected with an absolute value.
- All seven captions have provenance tags. The assumed physical calibrations and the sampled input to Table 2 need clearer separation from calculated outputs.

I found no Lean references, proof-assistant remnants, AI attribution or unexplained software-development jargon in the manuscript. The sources contain institutional and framework branding, including `Recognition Physics`, `Exchange Physics` and a recognition-specific style-file name. No forbidden-string list was supplied, so I cannot classify those strings as prohibited.

## 4. What is solid

### 4.1 Independent reconstruction of the order theorem

Let \(\beta\) count completed \(b\) encounters minus completed \(b^{-1}\) encounters.

1. The account \(q\) is fixed.
2. At every intermediate stage,
   \[
   r=r_0+\beta\bar zq.
   \]
3. The two updates of \(p\) sum to
   \[
   \Delta p
   =z(r_0+\beta_a\bar zq)
    -z(r_0+\beta_{a^{-1}}\bar zq)
   =(\beta_a-\beta_{a^{-1}})|z|^2q.
   \]
4. Cyclically moving an encounter past the starting point shifts the intermediate level by a common offset, leaving the difference unchanged.
5. With \(a\) placed first, the six representative orders have the following coefficients.

| Representative | \(\sigma\) |
|---|---:|
| \(a\,a^{-1}b\,b^{-1}\) | 0 |
| \(a\,a^{-1}b^{-1}b\) | 0 |
| \(a\,b\,b^{-1}a^{-1}\) | 0 |
| \(a\,b^{-1}b\,a^{-1}\) | 0 |
| \(a\,b\,a^{-1}b^{-1}\) | −1 |
| \(a\,b^{-1}a^{-1}b\) | +1 |

Each has four distinct cyclic rotations. The final counts are therefore \(4,16,4\).

For \(z=1/2\), the elementary price is \(1/8\), the four-price sum is \(1/2\), and the nonidentity composite price is \(1/32\).

**Result:** Every sign, conjugation, factor and count in Theorem 1 checks. The fixture's order classes agree.

The price-reversibility condition also follows directly. If \(A=M^\dagger M\) has positive eigenvalues \(x,y\), equal forward and inverse prices require

\[
x+y=x^{-1}+y^{-1}
=\frac{x+y}{xy}.
\]

Hence \(xy=1\), equivalently \(|\det M|=1\).

### 4.2 Independent reconstruction of the clock and metric argument

For nonzero scalar \(p\), the free-flight equation reduces to

\[
V(q+hp,p)-V(q,p)=\frac12hp^2.
\]

Every point on the \(q\)-axis can be connected to zero by a positive interval in one of the two directions used in the proof. Thus \(V(q,p)=qp/2\). The separate hypothesis at \(p=0\) removes the remaining freedom. No continuity assumption is needed.

For two axes with the additive reading,

\[
\begin{aligned}
2\Delta V
&=(q+hp_+)\cdot p_+-q\cdot p\\
&=q\cdot(p_+-p)+h|p_+|^2\\
&=-h q^TKq+h|p_+|^2.
\end{aligned}
\]

Multiplication by \(h\) and substitution of \(\Delta q=hp_+\) give exactly (7).

The polynomial argument of Theorem 4 also works. Substitution into a general symmetric quadratic form produces nine independent polynomial types. The five horizontal samples eliminate the corresponding quartic coefficients. The three remaining nonzero vertical samples eliminate the remaining pure vertical coefficients. The mixed point eliminates \(w_1w_2\).

For the scale argument, if \(\tilde g=\lambda g\) and \(k\) is a \(g\)-affinely parameterized null tangent, then

\[
\widetilde\nabla_k k=k(\log|\lambda|)\,k.
\]

Common affine parameterization implies \(k(\lambda)=0\). The four specified tangents span the tangent space, and connectedness makes \(\lambda\) constant.

**Result:** The scalar uniqueness, null-step identity and conditional metric uniqueness are sound. Their respective hypotheses are essential.

### 4.3 Independent reconstruction of the wave dynamics, stability and bound

For \(H=q^TK(u)q\), the inverse null block of the metric is

\[
\begin{pmatrix}0&1\\1&-H\end{pmatrix}.
\]

This gives

\[
\Gamma^i_{uu}=(Kq)_i,\quad
\Gamma^v_{ui}=(Kq)_i,\quad
\Gamma^v_{uu}=\frac12q^TK'q.
\]

In \(R(\partial_i,\partial_u)\partial_u\), the two \(K'\)-dependent contributions to the \(v\) component cancel. The transverse components are \(K_{ij}\). The Ricci contraction therefore yields

\[
\operatorname{Ric}_{uu}=\operatorname{tr}K.
\]

The signs agree with the stated convention and the ray equation \(q''=-Kq\).

For the rotating change \(q=\mathcal R(\omega u)\xi\),

\[
\xi''+2\omega\mathcal J\xi'
+(K_0-\omega^2I)\xi=0.
\]

The characteristic determinant is

\[
\begin{aligned}
&(\lambda^2+s^2-\omega^2)
 (\lambda^2-s^2-\omega^2)
 +4\omega^2\lambda^2\\
&=(\lambda^2+\omega^2)^2-s^4.
\end{aligned}
\]

Thus \(\lambda^2=-\omega^2\pm s^2\). The bounded, defective-zero and unstable cases are classified correctly. For \(s^2=1,\omega=5/4\), the squared frequencies are \(41/16\) and \(9/16\). For \(\omega=1/2\), one is \(-3/4\).

The convergence proof is also correct. The two local componentwise defects are bounded by

\[
\frac12\Lambda h^2,\qquad
\frac32\Lambda h^2.
\]

The update amplifies an existing maximum component error by at most \(1+h(1+B)\) when \(h\le1\). Summing from zero error gives

\[
e_n\le\frac32\Lambda nh^2e^{(1+B)nh}
\le\frac32\Lambda T e^{(1+B)T}h.
\]

The clock error has the claimed factor because there are exactly two products with an overall factor \(1/2\).

**Independent check of the Lipschitz constant.** For the particular Table 2 ray, use the explicit bounded solution derived in Section 3. Put

\[
a=\sqrt{41}/4,\quad w=5/4,\quad
c=a+w,\quad d=a-w,
\]

and

\[
A_1=\frac{c^2}{2a},\qquad B_1=\frac{d^2}{2a}.
\]

For \(F=Kq=-\dot p\), differentiation gives

\[
F'_x=-A_1\sin(cu)-B_1\sin(du),
\]

\[
F'_y=A_1\cos(cu)-B_1\cos(du).
\]

Here \(A_1<2.538434\), \(B_1<0.038434\), and \(d<0.350782\).

On \(0\le u\le0.555\),

\[
|F'_x|\le A_1+B_1d(0.555)<2.546.
\]

On the remaining interval, the derivative of \(A_1\sin(cu)+B_1\sin(du)\) is negative. Indeed \(cu\ge 1.582\), \(cu<\pi\), and the negative first term in that derivative dominates \(B_1d\). Also \(|F'_y|<2.546\) throughout, using \(0\le cu\le2.851\) and \(0\le du<0.351\). Finally \(|F|\le1\) follows immediately from the rotating-frame solution.

Thus the stated \(2.546\) is usable as a common Lipschitz constant after independent justification.

As a separate numerical spot check, manually applying the ten-step recurrence gives \(p_x(1)\) approximately \(-0.28661\). The analytic solution gives approximately \(-0.19689\). The discrepancy agrees with the reported \(0.08972\) to the displayed precision.

**Result:** The curvature signs, rotating-frame factors, spectral classification and convergence theorem check. The unstable trajectory example remains erroneous.

### 4.4 Independent reconstruction of the cosmological residual

Let \(a_{\rm sc}=\sqrt m\) denote the geometric scale factor, avoiding confusion with the initial complex amplitude.

From the definitions,

\[
m'=2\ell,\quad \ell'=E,\quad
mE=\ell^2+J^2.
\]

The conformal expansion rate and its derivative are

\[
f=\frac{a_{\rm sc}'}{a_{\rm sc}}=\frac{\ell}{m},
\qquad
f'=\frac{J^2-\ell^2}{m^2}.
\]

For the metric \(m\eta\), with the manuscript's curvature convention, the nonzero connection coefficients are

\[
\Gamma^0_{00}=f,\qquad
\Gamma^0_{ij}=f\delta_{ij},\qquad
\Gamma^i_{0j}=f\delta^i_j.
\]

Their contraction gives

\[
R_{00}=-3f',\qquad
R_{ij}=(f'+2f^2)\delta_{ij},
\]

and

\[
R=-\frac6m(f'+f^2)=-\frac{6J^2}{m^3}.
\]

Consequently,

\[
G_{00}=3f^2=\frac{3E}{m}-\frac{3J^2}{m^2},
\]

\[
G_{ii}=-(2f'+f^2)
=\frac Em-\frac{3J^2}{m^2}.
\]

Subtracting equation (17) indeed gives

\[
G-T=-\frac{3J^2}{m^2}\operatorname{diag}(1,1,1,1).
\]

The Lorentzian trace of this coordinate-diagonal residual is \(6J^2/m^3\). Since \(\operatorname{tr}_gG=-R\), the scalar sign checks.

For \(N=(1,\hat n)\), \(|\hat n|=1\),

\[
\operatorname{Ric}(N,N)
=R_{00}+R_{ii}
=\frac{4\ell^2-2J^2}{m^2}.
\]

For the turned pair \(a=i,d=1\), one has \(J=-1\), \(m=1+t^2\), \(\ell=t\). At \(t=1/2\),

\[
G_{ii}-T_{ii}=-48/25,\qquad
\operatorname{Ric}(N,N)=-16/25.
\]

At \(t=3\), the corresponding values are \(-3/100\) and \(17/50\). These agree with Table 3 and the fixture.

For the aligned expanding branch with the origin shifted appropriately,

\[
m=Et^2,\qquad
\tau=\frac{\sqrt E\,t^2}{2},
\]

so

\[
\rho=\frac{3E}{m^2}=\frac{3}{4\tau^2}.
\]

**Result:** Every sign and factor of equations (18)–(20) agrees with the stated geometry and prescribed stress. The stress calibration and time-domain defects lie outside this successful residual calculation.

### 4.5 The elapsed shear characterization and linear obstruction

Theorem 8 correctly uses the fixed idle vector to obtain upper triangular matrices. Inverse-price equality gives \(|w(t)|=1\). Continuity and the semigroup property give a continuous circle character \(w(t)=e^{i\theta t}\).

The strict doubling condition excludes \(z(t)=0\) at positive times and requires \(|1+w(t)|>1\). A nonzero \(\theta\) violates this at \(t=\pi/|\theta|\). The remaining continuous additive function is \(z(t)=ct\), with \(c\ne0\).

Proposition 14 is a valid homogeneity obstruction. Doubling the two variable inputs multiplies a fixed linear output by two and the desired cubic expression by eight.

These are genuine restrictions within the stated mathematical model.

### 4.6 The loop and conformal obstruction

The adjugate polarization identity follows immediately by expanding

\[
(A+B)(A+B)^\sharp=\det(A+B)I.
\]

The factor \(1/4\) in \(W_X\) correctly produces the indicated Lorentz action. In dimension four, expansion of the two \(\Omega\) compositions gives the contraction

\[
2\bigl(\langle P,Y\rangle\langle P,Z\rangle
-\langle P,P\rangle\langle Y,Z\rangle\bigr).
\]

The three-matrix decomposition in Theorem 10 is exact. Each summand is square-zero. The resulting factors have determinant one, and analyticity of their finite product justifies the stated commutator expansion through order \(t^2\).

For Proposition 11, the trace-free stress forces zero scalar curvature. With \(\varpi=1/\Omega\), the stated Hessian structure and commuting third derivatives imply constant \(\mu\). Differentiating

\[
2\mu\varpi
=2\varpi_u\varpi_v-\varpi_x^2-\varpi_y^2
\]

in \(u\) cancels the terms containing \(\mu\varpi_u\), leaving

\[
\varpi_{uu}\varpi_v=0.
\]

If \(\Phi\ne0\), continuity gives a neighborhood where \(\varpi_{uu}\ne0\). Hence \(\varpi_v=0\) there, implying \(\Psi=0\).

**Result:** Both proofs check within their stated algebraic and conformal domains.

### 4.7 Independent reconstruction of the crossing solution and tidal field

For a pair of age \(k\), the latest half gain is

\[
\frac12[(k+1)^2-k^2]h^2E_i
=(k+\tfrac12)h^2E_i.
\]

Therefore

\[
D_n=h^2\sum_{i=0}^{n-1}
(n-i-\tfrac12)E_i.
\]

Taking the next difference gives exactly (25). The Lipschitz error for the first integral is bounded by \(\Lambda nh^2/2\). The second-integral local remainder satisfies

\[
\int_0^h(h-s)\Lambda s\,ds=\frac{\Lambda h^3}{6}.
\]

Summation gives the stated, slightly conservative bound (26).

For the continuum metric put \(r=\sqrt A\), \(L=1/r\). The \(uu\) Ricci component reduces to

\[
-\frac2r\left(r_{uu}+\frac{r_u^2}{r}\right)
=-\frac{A_{uu}}{A}=\frac{\varphi}{A}.
\]

Similarly, \(R_{vv}=\psi/A\).

Because \(A_{uv}=0\),

\[
-(\log L)_{uv}
=-\frac{A_uA_v}{2A^2},
\qquad
-\frac{2r_{uv}}r
=+\frac{A_uA_v}{2A^2}.
\]

They cancel. The transverse Ricci components also vanish. The ambient transverse sectional curvature is

\[
\mathcal K=-\frac{2r_ur_v}{Lr^2}
=-\frac{A_uA_v}{2A^{3/2}}.
\]

The conservation argument works with \(k=L^{-1}\partial_v\), \(k^\flat=du\), and \(\sqrt{|\det g|}=LA\). The relevant flux density reduces to \(\varphi(u)\), whose \(v\)-derivative vanishes.

After both streams stop,

\[
dA=-\mathsf a\,du-\mathsf b\,dv,\qquad
d\zeta=\mathsf a\,du-\mathsf b\,dv.
\]

Thus

\[
dA^2-d\zeta^2=4\mathsf a\mathsf b\,du\,dv.
\]

With the stated \(\tau\), the metric becomes exactly (32), and

\[
\tau^2=\frac{8A^{3/2}}{9\mathsf a\mathsf b},
\qquad
\mathcal K=-\frac4{9\tau^2}.
\]

The Kasner exponents in transverse and longitudinal order are

\[
(p_x,p_y,p_z)=(2/3,2/3,-1/3).
\]

In an orthonormal comoving frame,

\[
R(e_i,e_0)e_0
=\frac{p_i(1-p_i)}{\tau^2}e_i.
\]

The three tidal eigenvalues are therefore

\[
\frac1{9\tau^2}(2,2,-4).
\]

For a longitudinal boost \(T=\cosh\chi\,e_0+\sinh\chi\,e_z\), the transverse mixed terms vanish and

\[
R(e_x,e_z)e_z=-\frac2{9\tau^2}e_x.
\]

The boosted transverse eigenvalue remains

\[
\frac2{9\tau^2}(\cosh^2\chi-\sinh^2\chi)
=\frac2{9\tau^2}.
\]

The same holds for \(e_y\). Vacuum tracelessness fixes the remaining eigenvalue. This supplies the missing all-observer argument.

**Result:** The recurrence, Ricci tensor, screen-curvature sign, Kasner transformation and tidal spectrum all check.

### 4.8 Independent reconstruction of Table 4

For the tapered profile,

\[
\mathsf a=\mathsf b=\int_0^1(1-t)\,dt=\frac12,
\]

and

\[
\mathcal D(2)=\int_0^1(2-t)(1-t)\,dt=\frac56.
\]

Consequently

\[
A(2,2)=\frac83-\frac53=1,
\quad
\mathcal K=-\frac18,
\quad
\tau^2=\frac{32}{9}.
\]

For every resolution listed, \(1/h\) is an integer. Evaluating the finite sum in Section 4.7 gives

\[
D_{2/h}=\frac56+\frac34h-\frac1{12}h^2,
\]

hence the exact discrete area is

\[
A_h=1-\frac32h+\frac16h^2.
\]

| \(h\) | Independently calculated area | Manuscript area |
|---|---:|---:|
| \(1/4\) | 0.635417 | 0.635417 |
| \(1/8\) | 0.815104 | 0.815104 |
| \(1/16\) | 0.906901 | 0.906901 |
| \(1/32\) | 0.953288 | 0.953288 |
| \(1/64\) | 0.976603 | 0.976603 |

All five signed errors and displayed bounds agree with the corresponding formulas and fixtures.

### 4.9 Companion components worth preserving

The exact complex-rational operations, second-order jet representation and curvature computation are useful independent components.

In particular, `geometry` differentiates the inverse metric through

\[
\partial_cg^{-1}=-g^{-1}(\partial_cg)g^{-1}
\]

and assembles the Riemann tensor with the index convention described in the manuscript. I found no sign or index error in that implementation by inspection.

The flat-curvilinear, sphere and curvature-symmetry tests are appropriate controls. The mutation tests also provide meaningful protection against several specific transcription errors.

The numerical entries of Tables 2–4 agree with the corresponding supplied fixture entries at their displayed precision. The TeX and extracted PDF text agree on the principal claims, theorem statements and displayed table values, allowing for extraction artifacts involving mathematical fonts and accents.

## 5. Confidence

These are my probabilities for the claims at the scopes identified in Section 2. For stipulated premises, the probability concerns whether they accurately describe the supplied model. Physical applicability is assessed separately.

| ID | Probability | Reason |
|---|---:|---|
| C1 | 100% | The premises and choice of schedules are explicitly stipulated. Their physical truth is untested. |
| C2 | 99.99% | Complete elementary enumeration and a decisive linearity obstruction. |
| C3 | 99.99% | Both identities follow directly under the stated scalar and additive-clock hypotheses. |
| C4 | 99.7% | The interpolation and affine-scale arguments work. Realization of the nine directions requires additional freedom. |
| C5 | 99.8% | Independent curvature, characteristic-polynomial and convergence calculations agree. The incorrectly labeled trajectory does not contradict the theorem. |
| C6 | 99.8% | The semigroup and residual proofs work with the explicitly prescribed stress and positive-scale domain. |
| C7 | 99.5% | The contraction, nilpotent decomposition and conformal obstruction check within their precise scope. |
| C8 | 99.99% | The recurrence and error estimates follow directly from the latest-gain definition. |
| C9 | 99.9% | Independent Ricci and conservation calculations agree. |
| C10 | 99.8% | The coordinate transformation and explicit boost calculation establish the tidal claim on the surviving vacuum domain. |
| C11 | 2% | The stated claim of assumption-list completeness fails identifiable mathematical tests. There is no independent evidence for the physical calibration. |
| C12 | 10% | The literal comprehensive verification claim exceeds the implementation, and the supplied packaging is insufficient for the advertised reproduction procedure. |

**Confidence in the work as a whole — 94%.**

This means a 94% probability that the principal conditional mathematical constructions can be retained after correcting the identified errors, clarifying the hypotheses and repairing the numerical demonstrations. It does not represent a probability that the proposed accounts describe physical spacetime or that the manuscript is correct without revision.

## 6. What would change my mind

### Toward acceptance without a narrowed scope

- An explicit account-to-stress conversion law that fixes the six-stream normalization independently of the desired Einstein solution.
- A complete statement of the clock, coordinate-offset, homogeneous-background and crossing-lapse assumptions.
- A derivation or independent measurement selecting those identifications.
- A precise account of what is exact at finite resolution and what converges in the continuum, including derivative control if curvature convergence is claimed.
- Corrected trajectory and phase fixtures, analytic comparison solutions, certified numerical bounds and an executable reproduction distribution.
- A genuine observational prediction whose measured quantities can be specified independently of the model's own definitions.

The first five would materially improve the mathematical and computational paper. The last would change the assessment of its physical significance.

### Toward rejection

- An independent curvature calculation contradicting equations (9), (18), (29) or (30) under their stated conventions.
- A counterexample to the nine-direction uniqueness or conformal obstruction theorem satisfying every explicit hypothesis.
- Evidence that the actual recurrence or rotating device differs from the expressions used for the published calculations.
- Continued presentation of the chosen stress normalization, lapse or affine clock as consequences of P1–P3 after their independent status has been established.
- A complete release that fails its claimed reproduction procedure or reveals further material numerical discrepancies.

## 7. Not checked

- **Software execution.** I could not run the Python programs, regenerate the fixtures, execute the unit tests or verify the reported thirty passing model checks. This requires an executable Python environment and the complete distribution.
- **Distribution integrity.** I could not verify the listed file sizes or checksums, inspect the missing `SHA256SUMS`, or establish that the externally advertised release contains the same files.
- **Every floating-point result.** I did not independently regenerate every component of the long trajectory arrays, all five wave-error maxima, or every large rational numerator and denominator in the twelve-step comparison. The supplied analytic calculations and spot checks establish only the results explicitly described above.
- **PDF production.** I inspected `pdf_text.txt` alongside `main.tex`. The original PDF and external style file were unavailable. I could not verify compilation, visual placement, graphical clipping, hyperlinks or extraction-sensitive mathematical accents.
- **External references.** All eleven bibliography entries have corresponding citation identifiers, and I found no unresolved citation marker in the supplied text. I could not verify DOI resolution, cited equation numbers, publication priority, the prior paper's conclusions or the accuracy of the referenced release and license links.
- **Novelty and prohibited terminology.** External literature comparison and any applicable forbidden-brand list would be required for a definitive assessment.
- **Physical validity.** No experimental observations, independently calibrated account variables, measured stress tensors or comparisons with physical gravitational systems were supplied. The manuscript establishes no empirical validation of the proposed identifications.
