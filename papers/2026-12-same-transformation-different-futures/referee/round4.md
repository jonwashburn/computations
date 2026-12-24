<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:41:50.219053+00:00, input_sha256=4877fa92d029941c3cd4f222e8e8a6affba9b258c409dea1c723cdb1f61270b6 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes a substantial collection of conditional mathematical results about reversible signal transformations coupled to separately accessible energy stores. I found no invalid proof among the numbered mathematical results, including the more difficult asymptotic contrast bound in Appendix I. The physical mechanism is stipulated and given a consistent classical Hamiltonian realization, but there is no experimental demonstration. The most important defect is a false certification guarantee in the companion numerical software, which can silently calculate bounds for a response different from the one supplied. The mathematical results merit acceptance within their specified observation and resource models, subject to correcting the computational guarantee and tightening several statements of scope.

## 2. Claims

I distinguish the ideal signal transformations, the funded physical realization, and the observations available to the experimenter. These are three different parts of the argument.

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The local stores pay their own pairs' energy changes, and the specified oscillator actions and quadratures represent physically measurable energy and phase. | ASSUMED / IDENTIFIED | §§1.1, 4, 5, 8, 10, Appendix B | The local payment rule, preparation, external schedule, drive response and extra phase control are explicitly introduced premises. Appendix B establishes mechanical consistency. Independent measurements of action changes, signal energy and quadratures would test the identification. |
| C2 | Two histories agree on every ideal signal input but can give different fourth responses. Pooling removes this difference when the pool and signals are the complete relevant state. | PROVED | §§1, 4, Proposition 3, Appendix B | Exact composition and energy accounting establish the example. The endpoint criterion holds at the lit seed, with dark outer ports, funded left attenuation, the forward alphabet and the specified smooth drive. The pooled-state induction is valid under its stated memory restriction. |
| C3 | The normalized fourth-pulse threshold difference characterizes linear intensity energy, and matched general pair operations admit an extreme-work identity. | PROVED | Theorems 1 and 10, Appendix A.1 | Theorem 1 requires an additive total energy made from a strictly increasing individual law with \(h(0)=0\), equal lit inner inputs, dark outer inputs and variation over every positive intensity and every \(g>1\). Theorem 10 requires matched complex two-by-two operations, linear intensity energy, unit total input intensity and \(\lvert\det P\rvert=1\). The determinant residual has the broader domain stated in A.1. |
| C4 | Remaining right supply completely orders forward continuation sets, and unrestricted binary experiments recover exactly the accessible normalized energy increments. | PROVED | Theorems 2 and 11, Appendix C | Requires fixed positive inner intensities, dark outer ports, \(g>1\), strictly increasing \(h\), sufficient left capacity and positive initial balances under the strict convention. Identification additionally requires equal initial inner intensities, repeatable preparations, the same completion convention and unbounded query length. No continuity of \(h\) is needed. |
| C5 | A store's work is recoverable from the derivative of the returned conjugate quadratures with respect to its starting phase. | PROVED | Theorem 4, Corollary 5, Appendix B | Requires a differentiable canonical operation on a funded neighborhood, the specified symplectic normalization, aligned radial outputs, quadratic radial work, unchanged radial output angles and unit transmission of the angle variation. Corollary 5 additionally needs the common invertible linear position map and quadratic work functions. These hypotheses are substantive and explicit. |
| C6 | There are \(4^n\) equal-map histories with complementary comparison requests, and identity-map versions with dense transfer costs. Their supply precision is optimal for the specified scalar observation model. | PROVED | Theorems 6 and 7, §6.3 | Uses linear energy, gain four, the unit lit seed, dark outer ports, adequate left capacity, integer \(n\ge0\), and the stated supplies and margins. The identity version adds the outer swap. The precision lower bound requires uncertainty in a single accessible remaining-supply coordinate. The binary question bound requires reproducible copies. |
| C7 | The phase meter has an exact worst-case error threshold, with an optimal binary digit procedure for equally spaced supplies. | PROVED | Theorem 8, Corollary 9 | Requires a known finite strictly ordered supply list, \(M\ge2\), minimum gap \(d\), reproducible history, controllable \(a\) and \(0\le t\le T\), the specified common signal and phase reference, \(0\le\rho\le1/2\), nonnegative closed error bounds, and \(v_{M-1}-\rho d>3\). The binary construction also requires equal spacing, \(M=4^n\), and the full slope cap. |
| C8 | Independent stray outer light has an optimal tolerance of order \(M^{-3/2}\) for identity histories and tests, with a more general final-gain tradeoff. | PROVED | Theorem 12, Appendix D | Requires \(M=4^n,\ n\ge6\), linear energy, the four forward letters, supplies \((5,21)\), unit inner intensities, independently variable outer intensities, common ideal signal maps, prefix funding, final gain cap \(F\ge1\), and uniform pair-separating tests without intermediate observations. The constants are conservative but established. |
| C9 | A fixed visible-contrast test exists precisely for \(u<D\) at sufficiently small gaps, and its minimum right-pulse count satisfies \(N_*L(D-u)\to H\). | PROVED | Theorem 13, Lemma 14, Appendices E–F.1 | Requires fixed \(H>0\), bounded \(V\ge1\), \(D\downarrow0\), \(u=4^{-n}>0\), the returned seed, dark outer ports, ample left capacity, and the fixed-word observation model. The drive must have gain in \([1,4]\), actual energy withdrawal, and the endpoint bounds (40) with the stated monotonicity, positivity and \(C^1\) assumptions. |
| C10 | There is a sharp asymptotic intermediate-intensity scale and a limiting optimal contrast curve, even with unlimited pulse budget. | PROVED | Theorems 15 and 16, Appendices F, G, I | Requires the particular smooth response (9), \(\beta=4^{-n}\to0\), \(D=2\beta\), \(u=\beta\), fixed \(H>0\), bounded \(V\ge1\) and the nominal intermediate floor. Theorem 16 additionally requires the rounded intensity, scaled parameter in a fixed positive compact interval, fixed budget \(0<T\le\infty\) and a fixed positive margin. Equality at criticality is left open. |
| C11 | Long visible tests without an outer swap require doubly exponentially small stray light in \(M\), with a matching leading logarithmic threshold. | PROVED | Theorem 17, Appendix H | Requires the three original letters, both local drives from Appendix B with (9), inner intensities one and left supply five at the start of the test, independent outer inputs in \([0,\eta]\), \(0<\eta\le1\), bounded \(1\le V\le U\), fixed positive contrast, final floor \(\beta\), gap \(2\beta\), and fixed positive margin. There is no intermediate floor. |
| C12 | The companion calculations reproduce the stated finite examples and provide reliable numerical certification with explicit rejection of unsupported response laws. | ARGUED | Calculations, README.md, Python sources and output logs | The supplied finite results are internally consistent where checked. The interval methodology is sensible for the intended laws. The general rejection guarantee is false, and some test descriptions exceed what their implementations establish. |

The pooled-store argument in §1.2 and the packing argument in §6.3 are short mathematical arguments expressed in prose. Both are complete under their respective hypotheses.

The experimental interpretation in §10 is **ARGUED**. Its proposed controls are sensible. Observing agreement with the predictions would support the specified accessible-storage explanation. It would leave the microscopic implementation underdetermined, as §11 acknowledges.

## 3. Problems

### P0 — Unsupported response laws can receive incorrect numerical certificates

**Files:** `counts.py`, `lost`, `pulse_floor`, `ceiling`, `long_test`. Also `README.md`, final paragraph.

The README promises:

> Both accept the two responses in `engine.py` and refuse any other.

The response check in `lost` is:

```python
if law is not E.loss and not isinstance(law, E.quadratic):
    raise TypeError("no certified enclosure for this response")
```

The quadratic branch subsequently calculates the enclosure from `law.kappa`. It never establishes that the callable actually implements that quadratic law.

A counterexample follows directly from the supplied code.

```python
class Twice(E.quadratic):
    def __call__(self, d):
        return min(E.K, 2 * self.rate * d * d) if d > 0 else 0.0

law = Twice(1)
```

This is accepted by `isinstance`. Its actual quadratic coefficient is two, while the certification code uses one.

Take \(D=u=1/4\). The arguments of \(L\) in equation (42) are \(4^{-j}/4\), all below the cap of either response. The actual infinite sum is

\[
\sum_{j=0}^{\infty}2\left(\frac{4^{-j}}4\right)^2
=\frac18\frac{16}{15}
=\frac2{15}.
\]

`ceiling` instead computes an interval around \(1/15\). The alleged upper enclosure excludes the true value.

The defect also affects pulse counts. At \(D=1/8,\ u=1/16,\ H=\log2\), the summed bound for coefficient \(\kappa\) is

\[
\frac{\kappa}{256}
\left[
N+\frac83(1-4^{-N})+\frac{16}{15}(1-16^{-N})
\right].
\]

The first admissible integer is 174 for coefficient one and 85 for coefficient two. The supplied subclass would receive the former result.

`test_engine.py::other_responses_are_refused` tests functions carrying a misleading `kappa` attribute, but misses subclasses.

**Fix.** Accept an immutable, explicitly enumerated response specification, or enforce exact type identity and immutable consistent parameters. Validate the response at the public entry points. Add the counterexample above to the regression suite.

This is a stop-ship problem for the advertised numerical certification interface. It does not invalidate the manuscript's proofs or show an error in the supplied results generated with the ordinary response instances.

### P1 — The documentation conflates fixed-deficit loss with integrated pulse loss

**Files:** `README.md`, “Range and precision”, `counts.py`, module documentation and `lost`, `main.tex`, equations (8), (9), (40).

The README says:

> `lost` in `counts.py` encloses such small losses.

The module documentation says:

> The loss of a pulse is an interval of decimals with outward rounding.

The actual function evaluates \(L(d)\) at a fixed deficit. The realized loss of a pulse is

\[
\ell=\int_0^1 L(-v(t))\,dt.
\]

These quantities can differ by orders of magnitude.

For the README's example \(v=2.999,\ u=1\), full gain continues up to

\[
t_0=\frac{\log(3.999)}{\log4}.
\]

The final deficit is at most \(0.001\). Consequently,

\[
0<\ell\le (1-t_0)L(0.001)
<0.000181L(0.001).
\]

An interval tightly enclosing \(L(0.001)\) cannot simultaneously enclose this pulse loss. The README's quoted upper bound of \(3\times10^{-217}\) is nevertheless valid.

**Fix.** Describe `lost` as an enclosure of the fixed-deficit response. Explain that equation (40) converts such values into bounds on integrated loss. Reserve claims of certified pulse loss for an actual validated integration or an explicit containing interval.

### P1 — The abstract omits the essential observation restriction on the precision lower bound

**File:** `main.tex`, abstract and §6.3. Also `pdf_text`, pp. 1 and 10.

The abstract says:

> For a fixed range of costs, asking only whether a request completes demands, in the worst case, an initial supply set to within order \(1/M\).

The proof explicitly requires:

> all subsequent observations depend on the history only through the remaining right supply.

This qualification matters. Completion is a binary observation, but its being binary does not imply that it accesses only the right supply. The manuscript's own inverse-operation example in §3 demonstrates that another supply can become accessible through a completion request.

The packing argument proves an optimal uncertainty radius for scalar remaining-supply discrimination with a fixed cost span and worst-case errors. It does not establish a general precision bound for binary completion experiments involving additional accessible state.

**Fix.** Include the scalar-access restriction and the requirement to distinguish all \(M\) alternatives in the abstract.

### P1 — Some computational coverage claims need more precise descriptions

**Files:** `checks.py`, `check_paper.py`, `TESTS.txt`, `README.md`.

Three distinctions need to be maintained.

1. `checks.py::visible` tests the low-run product in its main finite examples. Theorem 13 additionally constructs a test readable at \(C\) alone. A product test can pass when the specified single-port observation fails. The supplied trace supports one single-port example, but the general finite regression does not enforce this conclusion.

2. The numerical illustration of Theorem 17 substitutes the quadratic response. The README honestly discloses this. Several individual log entries carry the theorem number without repeating the substitution. There is no direct numerical verification of the asymptotic flat-response darkness threshold.

3. `check_paper.py` describes its passages as assembled from computed numbers or truth values. A substantial subset consists of literal expected formulas, including the contrast and darkness implications. These checks detect textual changes. They provide no independent evaluation of the mathematical implications.

The paper's final statement that the calculations “do not replace the proofs” is appropriate.

**Fix.** Assert the single-port bound directly in the finite examples, identify the substituted response consistently in every affected record, and distinguish literal transcription checks from independently recomputed numerical checks.

### P1 — The stray-light helper misdescribes what its second return value guarantees

**Files:** `engine.py::stray_limits`, `fixtures.json`, entries `plain.no`.

The docstring says:

> Below `no` every pair m > k still runs out at the right.

The calculation establishes that an ideal right-balance prefix becomes negative. An actual execution may already have stopped at the left store.

For example, at depth two take the plain family, equal outer intensities \(10^{-12}\), \(m=1,\ k=0\). The first history is funded. During the second history, by the sixth additional \(p\), the nominal intensity at \(A\) would be

\[
4^{23}10^{-12}\simeq70.37,
\]

exceeding the approximately 28 total usable energy units including the initial signals. The right withdrawals through those first six additional left pulses are only \(9.75\), which the remaining right store can pay. The left store fails first.

This stray intensity is well below the reported `plain.no` value of approximately \(0.28125\).

The minimum of the two thresholds used for the manuscript's common-light tolerance remains a valid conservative guarantee.

**Fix.** Describe `no` as the threshold for an ideal right-balance violation, or explicitly account for the first failing store when reporting actual failure locations.

### P2 — The quadratic response is described as smooth at zero

**File:** `engine.py::quadratic`.

The docstring says:

> It is smooth near zero, which is where the paper uses it.

The response \(\kappa(d_+)^2\) is \(C^1\) at zero. Its second derivative has different one-sided limits. Theorem 13 requires only \(C^1\) regularity near zero, so its application is sound.

**Fix.** Replace “smooth near zero” with “continuously differentiable near zero.”

### P2 — A few provenance and notation details should be tightened

**Files:** `main.tex`, §§2, 7, 9–10, `checks.py`, `TESTS.txt`.

- The sentence in §2 stating that the price can be inferred from threshold separation should immediately specify linear calibration. The following theorem supplies that restriction.
- The statement in §7 that \((12,30)\) is “precisely the interval” of separation unnecessarily excludes the endpoints, which Theorem 7 includes.
- The approximate slope-error allowance in §9 uses a remaining supply of approximately 15. It is a leading-order engineering estimate under a particular setting-error interpretation. It should carry the derived-bound label.
- The inverse request in the calculation log is called “p r p”. The manuscript correctly writes \(p^{-1}rp^{-1}\).
- The first gain-mismatch thresholds at depth two are reported in `TESTS.txt` as approximately \(+0.00141\) and \(-0.00139\). The paper's common rounded magnitude \(0.0014\) is accurate. The checker should describe this as agreement at the printed precision.

**Fix.** Correct the wording and attach the appropriate provenance labels.

I found no numerical mismatch between the two printed tables and their corresponding supplied JSON results. I found no unresolved internal citation keys, proof-assistant references, or AI-generation instructions in the manuscript. The custom style and institutional names are visible in the source. No list of forbidden strings was supplied against which to classify them.

## 4. What is solid

### 4.1 Independent derivation of the opening experiment and calibration

Apply the letters in time order.

For \(X=prq\),

\[
(a,b,c,d)
\longmapsto(2a,b/2,c,d)
\longmapsto(2a,c,b/2,d)
\longmapsto(2a,c,b,d/2).
\]

For \(Y=qrp\),

\[
(a,b,c,d)
\longmapsto(a,b,2c,d/2)
\longmapsto(a,2c,b,d/2)
\longmapsto(2a,c,b,d/2).
\]

The ideal equality holds over the entire complex input space.

At the seed, the work debited from the right store is

\[
W_X=1-\frac14=\frac34,\qquad
W_Y=4-1=3.
\]

The corresponding left changes are positive deposits of exactly those amounts. Starting from \((5,5)\), the final balances are

\[
X:\ (23/4,17/4),\qquad
Y:\ (8,2).
\]

The additional \(q\) costs three in both cases. The total thresholds are therefore \(15/4\) and \(6\), with the endpoint conventions printed in §2.

For general \(h\),

\[
T_Y-T_X
=h(gx)+h(x/g)-2h(x).
\]

For linear energy this becomes

\[
cx(g+g^{-1}-2)=2h(x)J(g).
\]

For the converse, imposing the identity at every gain and setting \(g=t/x\) gives

\[
\frac{h(t)}t-\frac{h(x)}x
=\frac{x h(x)}{t^2}-\frac{h(x^2/t)}t.
\]

Monotonicity bounds the right side in absolute value by a quantity tending to zero. Thus \(h(x)/x\) is independent of \(x\). The mixer argument independently yields additivity, which monotonicity extends from rationals to reals.

The fixed-gain counterexample is genuinely increasing. Its derivative on \(x>0\) is bounded below by

\[
1-\frac1{10}\sqrt{1+(2\pi/\log4)^2}>0.
\]

**Finding.** Every sign, normalization, threshold endpoint and converse step holds. The numerical price \(9/8\) is correct.

### 4.2 The continuation order and inverse problem

The separating loop is exact. Starting with inner intensities \((x/g^j,c)\), its successive actions are

\[
(x/g^j,c)
\longmapsto(x/g^{j+1},c)
\longmapsto(c,x/g^{j+1})
\longmapsto(c,x/g^j)
\longmapsto(x/g^j,c).
\]

Its right charge is exactly \(\delta_j\). Moreover,

\[
\sum_{j=0}^{N}\delta_j
=h(x)-h(x/g^{N+1})\le h(x).
\]

Therefore \(\delta_j\to0\) even if \(h\) has a jump at zero.

For \(v'<v\), choose \(\delta_j<v-v'\) and \(a=\lfloor v'/\delta_j\rfloor+1\). Then

\[
v'<a\delta_j\le v'+\delta_j<v.
\]

This also explains why the proof works under both conventions.

For the identification theorem, tracing the signal that arrives at level \(j\) proves the claimed minimum preparation cost. Its positive energy increases cannot sum to less than its net positive increase. Subtracting the two limiting slack fractions before and after an accessible \(q\) therefore returns the normalized increment.

The strict count table follows from the ceiling convention. At \(k=3\), for example,

\[
\left\lceil\frac{5}{3/256}\right\rceil=427,\quad
\left\lceil\frac{17/4}{3/256}\right\rceil=363,\quad
\left\lceil\frac{2}{3/256}\right\rceil=171.
\]

**Finding.** The order and inverse results are sound. The identification theorem correctly permits distinct underlying gains and energy functions to generate identical continuation answers.

### 4.3 Independent derivation of the phase-work identity

Use the specified symplectic form

\[
\omega=2\,dz\wedge dy+d\theta\wedge dI,
\]

with sums over all relevant coordinates understood.

Let \(A\) vary starting angle \(i\), and let \(B\) vary the radial input parameter. Their incoming pairing is zero.

At the output, the radial variation has components

\[
B'=(Z,0,0,-2W).
\]

The angle variation has the form

\[
A'=(Z_{\theta_i},Y_i,e_i,I_{\theta_i}).
\]

The signal contribution to \(\omega(A',B')\) is

\[
2\bigl(\langle Z_{\theta_i},0\rangle
-\langle Z,Y_i\rangle\bigr)
=-2\langle Z,Y_i\rangle.
\]

The store contribution is

\[
e_i\cdot(-2W)-0\cdot I_{\theta_i}=-2W_i.
\]

Canonical preservation gives

\[
0=-2\langle Z,Y_i\rangle-2W_i,
\]

hence

\[
\boxed{W_i=-\langle Z,Y_i\rangle.}
\]

The factor two cancels exactly.

The explicit quadrature calculation also checks out. Rotating into the store frame, stretching, and rotating back gives

\[
B(\theta)=-\frac32\sin\theta\cos\theta,
\qquad B'(0)=-\frac32.
\]

The preceding attenuation in \(X\) gives slope \(-3/4\). The subsequent conjugate stretch in \(Y\) gives slope \(-3\). Both reproduce the independently calculated right debits.

In Appendix B, the rotating-coordinate transformation contributes \(-d\theta\wedge d{\cal E}\) to the signal form, canceled by the corresponding term from \(d\theta\wedge dJ_{\rm tot}\). The Hamiltonian then gives the required factors \(K/2\) in the position equations and \(K\) in the log-intensity equation.

**Finding.** The signs, symplectic convention, action normalization and pulse normalization are consistent. The quadratic radial work hypothesis supplies homogeneity, while symplecticity supplies the nontrivial derivative identity. There is no circular determination of independently measured work.

### 4.4 The history construction and sharp scalar precision

At common inner intensity \(x\), a leading digit contributes

\[
3jx+\frac34(4-j)x+\frac32x
=\left(\frac92+\frac94j\right)x.
\]

The nested history contributes \(xC_s/4\). Thus

\[
C_{js}=\frac92+\frac94j+\frac14C_s.
\]

The base cost is \(33/4\). Substitution gives

\[
C_m=6+\frac9M\left(m+\frac14\right).
\]

The complementary bill is consequently

\[
C_m+C_{M-1-k}
=21+\frac9M\left(m-k-\frac12\right).
\]

The two nearest possibilities have margins \(\pm9/(2M)\). The open uncertainty interval works under both conventions.

At depth two, the supplied cost entries give

\[
C_6=\frac{609}{64},\quad
C_{10}=\frac{753}{64},\quad
C_9=\frac{717}{64}.
\]

The combined bills differ from 21 by \(+9/32\) and \(-9/32\), respectively.

Conjugating the second copy by the outer swap cancels the outer stretch and restores the inner pair. The identity costs become \(2C_m\), with spacing \(18/M\), establishing density across depths.

For the lower bound, \(M\) disjoint open uncertainty intervals of radius \(\epsilon\) require a center span of at least \(2\epsilon(M-1)\). Inserting \(9(1-1/M)\) gives exactly \(9/(2M)\).

**Finding.** The construction, letter counts, complement rule and scalar precision optimum all hold within their specified domains.

### 4.5 Exact phase-meter error bound

The meter identity follows directly from the double-angle formulas,

\[
4\cos^2\theta+\frac14\sin^2\theta
=\frac{17}{8}+\frac{15}{8}\cos2\theta.
\]

For sufficiency, centering the extreme candidates at \(-\pi/4\) yields doubled angular offsets separated from zero by at least

\[
w=(1-2\rho)q_*-2b
\]

whenever a positive error margin exists. Their possible energies are separated from the midpoint by at least \((15/8)\sin w\).

For necessity, wrapping the closest pair's nominal phase difference modulo \(\pi\) leaves a difference \(x\) with \(\lvert x\rvert\le q_*\). The proposed opposite supply perturbations are allowed because

\[
\left|\frac{\rho x}{t}\right|\le\rho d.
\]

They leave separation \((1-2\rho)x\). Opposite phase errors reduce its magnitude to at most \(w\), with zero used when the error intervals overlap.

The difference of the two cosine readings is then at most \((15/4)\sin w\). At equality in the detector bound their midpoint is an allowed common report. Repeating this construction defeats adaptive identification.

**Finding.** The theorem's strict inequality is correct. The factors of two in both error sources and the detector threshold are correct. The impossibility argument covers real-valued readings as claimed.

### 4.6 Extreme work and stray-light bounds

I checked the coefficient comparisons and Hermitian difference matrix in Appendix A. Its two potentially nonzero eigenvalues have product

\[
-(|b_0|^2+k^2)|\zeta|^2.
\]

Writing \(s=1+k\) gives

\[
|b_0|^2+k^2
=2\pi(P)s+1-|\det P|^2.
\]

Matching supplies \(s|\zeta|^2=|\gamma|^2\). The determinant-one hypothesis removes the remaining term. The six-preparation residual also has the correct sign.

For Theorem 12, the crucial refund argument correctly compares right balances at different stray intensities and left balances at the same stray intensity. The common final map is essential for the latter comparison.

The alternating construction obeys

\[
2y+4x=2(2x+y),
\]

so its gross outer cost grows as \(2^n=\sqrt M\). Combining that growth with the \(1/M\) comparison margin produces the stated \(M^{-3/2}\) sufficient scale. The upper argument independently forces a small withdrawal and uses the invariant \(abcd=1\). I found no missing inequality in the resulting envelope.

The routed block table, gross increases, final gains and letter counts agree with the supplied word definitions.

**Finding.** The extreme-work identities and both sides of the stray-light scaling result are sound. The exact numerical constants in Theorem 12 are bounds, as labeled.

### 4.7 Independent derivation of the visible-pulse asymptotic

A suffix containing \(j\) right pulses requires at least

\[
\frac{3u}{4}+\frac{3u}{16}+\cdots+\frac{3u}{4^j}
=u(1-4^{-j}).
\]

The low run cannot spend more on any right pulse than its nominal counterpart. At an endpoint with \(j\) right pulses remaining, its deficit is therefore at most

\[
D-u(1-4^{-j}).
\]

The product records the sum of log losses. Hence

\[
H\le\sum_{j=0}^{N-1}L(D-u+u4^{-j}).
\]

Since \(L\) is \(C^1\) near zero and identically zero on the negative half-line, \(L'(0)=0\). For sufficiently small \(D\), the local Lipschitz constant is at most one. For \(u\le D\),

\[
H\le NL(D-u)+\frac43u
\le NL(D-u)+2D.
\]

For \(u\ge D\), weakening the required floor to \(D\) makes the same estimate yield \(H\le2D\), which eventually contradicts fixed positive \(H\).

For the construction, write \(d=D-u\), \(l=L(d)\) and take \(t=l\). The partial spending stage leaves an error below \(3y\), the untouched-signal pulse supplies the deficit estimate, and the repeated dim visits cost at most \(3yJ\le l\).

The mean value theorem gives

\[
0\le1-\frac{L(d-3l)}l
\le3\sup_{[0,d]}L'\longrightarrow0.
\]

Thus the principal repetition count obeys \(Jl\to H\). The remaining \(O(V+\log(1/l))\) pulses contribute \(o(1)\) after multiplication by \(l\).

For the prescribed smooth response and \(\beta=1/M\),

\[
L(\beta)
\sim(\log4)e^{1-M/2}.
\]

At \(H=\log2\), this gives

\[
N_*\sim\frac{e^{M/2}}{2e}.
\]

**Finding.** The tail bound, direction of the deficit inequality, construction, regularity requirement and leading constant all hold. The exponential dependence comes from the selected flat response. The quadratic-response alternative has the stated leading order.

### 4.8 The optimal contrast curve and darkness threshold

Appendix I contains the most consequential proof in the paper. I checked its main reductions.

- The nonactive loss is \(o(1)\) even without a pulse budget because \(3yN\le V\) and \(L(3\beta/4)/L(\beta)=o(\beta^2)\).
- The marked-signal argument works. Its intensity plus remaining nominal work cannot increase. Introducing a second active signal would leave insufficient energy to reach both final floors.
- The saving from earlier losses is bounded below by \(3y(1-e^{-x_i})\). This gives the exponential walk with the correct sign.
- Concavity of \(g(x)=1-e^{-x}\) yields the asserted comparison with the auxiliary rate \(v+cg(x)\).

In particular, integration gives

\[
I_{c,v}(x)=\frac1{v+c}
\log\frac{(v+c)e^x-c}{v}.
\]

At \(z=x_J\), the two manuscript estimates are

\[
z-v\tau\le-\log w_J+E_0,
\]

\[
(v+c)\tau=z+\log w_J-\log v.
\]

Eliminating \(z\) and \(w_J\) indeed gives

\[
\log v+c\tau\le E_0.
\]

This is the essential restriction that prevents a free choice of initial rate. Inverting the integral and substituting the maximal permitted rate produces exactly the function \(F\) in equation (51).

I also checked the lower construction's scaled deficit, the uniform response approximation in equation (60), and the induction maintaining the lower rate. The final compactness argument supplies the stated uniformity with a fixed margin.

The derivative used to locate the maximum is correct. In its root-bracketing interval, \(k<2+a\) gives

\[
f'_a(k)\ge1-ke^{-k}>0,
\]

so the claimed unique maximizer follows.

For Theorem 17, the funded product invariant gives \(\eta4^N\le(8+U)^3\). Together with the dark-input lower bound this recovers the necessary scaled darkness condition. The sufficiency proof correctly replaces raw right balance by \(v+I_D\) to account for refunds from a lit outer port.

**Finding.** I found no gap in these asymptotic arguments. The fixed-margin formulation is important. The paper correctly leaves lower-order behavior at the critical coefficient unresolved.

### 4.9 Numerical and source consistency

The following supplied quantities agree across the corresponding manuscript, code and data representations.

| Quantity | Finding |
|---|---|
| Opening balances | \(17/4\) and \(2\) at the right |
| Smooth fourth output after \(Y\) | Approximately \(3.37428\), consistent with the proved upper bound \(3.5\) |
| Price | \(9/8\) |
| Depth-two neighboring comparison margin | \(9/32\) |
| Depth-two echo stray-light scale | Approximately \(1.64\times10^{-11}\) |
| Depth-two plain-history common-light limit | Approximately \(5.86\times10^{-20}\) |
| Phase detector ceiling at \(\rho=7/18\) | Approximately \(0.641288\) |
| Table 1 | All four rows agree |
| Table 2 | All seven printed rows agree with `results.json` |
| Critical curve parameter | \(1.053751695\) |
| Critical rounded-intensity coefficient | \(0.702501130\), equal to two-thirds of the reported parameter |
| Flat-response finite example at \(M=16\) | Necessary bound 411, strengthened bound 434, construction 907 |

The last example correctly distinguishes the necessary bound from the constructed pulse count. Neither is presented as the exact finite optimum.

The supplied logs report 136 successful calculations, 31 successful solver tests and 67 detected mutations. The mutation accounting distinguishes 23 failed calculations, 11 exceptions and 33 textual mismatches. The README appropriately limits the interpretation of these numbers.

The standard mathematical ingredients are generally used transparently. The manuscript acknowledges relevant precedents in sequential-machine experiments, dissipative systems, work storage, quantitative languages, derivative-based measurements and adaptive phase estimation. I found no demonstrated instance of a published result being passed off as original.

## 5. Confidence

These probabilities express my assessment of the claims within their stated scope. For the physical premise, I distinguish mathematical realizability from empirical confirmation.

| Claim | Probability | Reason |
|---|---:|---|
| C1 — Physical storage model | 0.99 | Consistent realization in the specified classical variables. No evidence establishes its adoption by an actual apparatus. |
| C2 — Equal maps and different continuations | 0.9999 | Direct composition and exact balance arithmetic. |
| C3 — Calibration and extreme-work identities | 0.998 | Independent functional-equation and matrix calculations agree. |
| C4 — Continuation order and identification | 0.999 | The separating charges and limiting ratios require no hidden regularity. |
| C5 — Phase-work identity | 0.999 | Direct symplectic pairing confirms the sign and normalization. |
| C6 — History construction and scalar precision | 0.999 | Exact recurrence, complementary costs and interval-packing proof. |
| C7 — Phase-meter threshold | 0.999 | Both constructive separation and common-answer impossibility work at the stated boundaries. |
| C8 — Stray-light envelope | 0.985 | The principal inequalities and routing constructions check out. |
| C9 — Visible-pulse asymptotic | 0.995 | Independent lower and constructive upper bounds agree. |
| C10 — Intermediate scale and optimal contrast | 0.975 | The substantive discrete-to-continuous argument and its uniformity checks hold on inspection. |
| C11 — Long-test darkness threshold | 0.99 | The product invariant and compensated-balance construction support both directions. |
| C12 — General computational certification guarantee | 0.00 | The accepted subclass counterexample directly contradicts the guarantee. |

**Confidence in the work as a whole: 0.94.** This is my probability that the manuscript's numbered mathematical results and its reported numerical examples for the intended response laws survive independent rederivation and recomputation. It excludes the demonstrated software-interface defect and any claim of empirical confirmation.

## 6. What would change my mind

**Toward stronger acceptance**

- Repair the response-validation defect and demonstrate rejection of substituted and inconsistent response implementations.
- Provide an independently executed reproduction of the tables and bounds, including certified enclosures with recorded endpoints.
- Add direct single-port contrast assertions and a validated calculation for the flat-response version of the lit-outer-port experiment.
- Qualify the abstract's precision claim with its scalar observation restriction.
- Demonstrate the four-pulse experiment with independent measurements of store depletion, complex returned signals, phase alignment and switching behavior. Reproduce the disappearance of the effect under fresh-store and pooled-store controls.

The final item would strengthen the physical identification considerably.

**Toward rejection**

- A valid funded sequence contradicting the continuation order under its actual hypotheses.
- A counterexample to the active-signal reduction or the rate restriction in Appendix I, especially one achieving a contrast exceeding \(F_\infty\) by a fixed margin.
- A sequence satisfying the final intensity floor and prescribed contrast with a leading pulse count below Theorem 13's bound.
- An independent numerical reconstruction showing that the intended, unmodified response laws produce materially different tables or certified bounds.
- Experimental persistence of the fourth-pulse separation after all relevant returned signals, phases and accessible supplies have been equalized. That would undermine the proposed state description for the experiment, while leaving the conditional mathematics intact.

## 7. Not checked

- **Execution.** I read the supplied code, fixtures and logs. I did not execute Python, rerun the solver, perform the mutation campaign or independently regenerate the JSON outputs. That requires a runnable package and interpreter.
- **High-precision numerical certification.** I checked the interval algorithms and selected analytic values. I did not independently compute every decimal endpoint, every plotted coordinate or the full large-integer pulse counts. An independent high-precision calculation would be needed.
- **Package integrity.** The overlapping digest entries in `MANIFEST.txt` and `SHA256SUMS` appear consistent. I did not recompute the hashes. The license, requirements file and package initializer referenced by the checksum list were not supplied as individual source texts.
- **PDF production.** The extracted text agrees substantively with the TeX where checked. The original PDF, custom style file and compilation log would be needed to verify rendering, mathematical typography, figure geometry and standalone compilation.
- **External references and priority.** I could check internal citation resolution only. The referenced papers, DOI targets, linked repository and publication pages were outside the room. Establishing bibliographic accuracy, priority and completeness of attribution requires those materials.
- **Physical realization.** No laboratory observations, hardware specification, calibrated noise measurements or switching-energy measurements were supplied. The feasibility of the phase reference, action-dependent control, extremely small intermediate intensities and large-depth precision requirements remains experimentally unverified.
