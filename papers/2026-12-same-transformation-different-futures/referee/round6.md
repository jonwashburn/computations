<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T08:25:00.423196+00:00, input_sha256=f8c7597d75933914819dbf2e760e631cdef8d601b81c828d6921da46c7ea2011 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

The manuscript establishes a substantial collection of conditional mathematical results about finite local energy stores, distinguishability by subsequent operations, canonical phase response, and the resources required for reliable discrimination. I found no stop-ship mathematical error in the stated theorems, including the more difficult asymptotic results in Appendices E–I. The principal limitation is experimental identification: the mathematical apparatus is constructed explicitly, but the supplied material contains no evidence that a physical implementation realizes its particular coupling and response laws. The proposed four-pulse experiment is worth developing, with a stronger treatment of unresolved differences in the returned signals. The numerical companion is unusually useful for checking the constructions, although its floating-point solver and some of its coverage claims require qualification.

## 2. Claims

Throughout this table, the basic signal model consists of four complex amplitudes, intensity equal to squared modulus, and the ordered operations specified in Eq. (1), with the generalization to intensity gain \(g>1\) where indicated. A funded operation delivers its requested transformation. The passive outer swap is available only where expressly introduced.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Each active pair can have its own energy account, paying exactly its net signal-energy increase, with no other history-dependent controller state available to the test. | ASSUMED | §§1, 3–4, 8, Appendix B | Explicit physical premises. The separate accounts, usable-energy threshold, matched phases, scheduling assumptions and optional phase control carry the physical interpretation. Appendix B demonstrates their mathematical compatibility. |
| 2 | The two opening orders have identical ideal signal transformations but different funding outcomes. Pooling removes the distinction under a memoryless response rule. The smooth drive exposes funding failure through the final intensity product. | PROVED | Eqs. (1)–(4), §1.2, Proposition 3, Appendix B | Direct composition, energy accounting and induction establish the first two statements. Proposition 3 requires the lit seed, dark outer ports, the stated smooth response, an unrestricted receiving left store and forward operations. Its equality criterion includes exact exhaustion. |
| 3 | The threshold separation characterizes linear intensity-energy calibration when measured at every scale and gain. A related extreme-work identity holds for general matched matrix triples. | PROVED | Theorems 1 and 10, Appendix A.1 | Theorem 1 requires additive individual energies, strictly increasing \(h\) on nonnegative intensities, \(h(0)=0\), equal lit inner inputs and dark outer inputs. Its converse requires every \(x>0,g>1\). Theorem 10 requires complex two-by-two local matrices, equality of the two full composite maps, unit total input intensity and \(|\det P|=1\). Both proofs hold. |
| 4 | Remaining right supply completely orders forward continuation sets. Complete binary-query information identifies precisely the accessible normalized energy increments. | PROVED | Theorem 2, Theorem 11, Appendix C | Requires fixed lit inner signals, dark outer signals, positive usable supplies, forward letters, strictly increasing energy and sufficient room for deposits. Identification additionally requires equal initial inner intensities, fixed \(g>1\), reproducible preparations, one common completion convention and arbitrarily long queries. No continuity of \(h\) is needed. |
| 5 | The returned conjugate-quadrature derivative determines the work taken from an individual store. For aligned linear contacts the full derivative is equivalent to the quadratic work function. | PROVED | Theorem 4, Corollary 5, Appendix B | Requires a differentiable canonical operation on a funded neighborhood, zero incoming and reference outgoing conjugates, the stated radial homogeneity of positions and work, fixed outgoing angles under radial variation, and unit angle response under the selected initial-angle variation. The corollary additionally requires the same invertible real position map and the specified linear canonical contacts. These are substantive, explicit hypotheses. |
| 6 | There are \(4^n\) equal-map histories with threshold comparisons, including an identity-map family. Their supply precision is optimal for a fixed cost span and one accessible residual-supply coordinate. | PROVED | Theorems 6–7, §6.3 | Requires linear energy, exact gain four, the stated unit seed, sufficient left capacity, the specified initial supplies and the extra passive swap for the identity family. The precision result requires unobserved common-range initial uncertainty and subsequent information restricted to residual right supply. Binary decision complexity assumes reproducible copies. |
| 7 | The phase meter has the exact stated worst-case error threshold, with an optimal binary procedure for the equally spaced families. | PROVED | Theorem 8, Corollary 9 | Requires the stated cosine meter, known distinct supply list, reproducibility, arbitrary phase origin, \(0\le t\le T\), independent admissibility of the closed error intervals on every trial, \(0\le\rho\le1/2\), \(b,e,T\ge0\), and smallest possible supply exceeding three. The binary corollary requires the equally spaced \(4^n\) lists and sufficient slope cap. Both directions hold. |
| 8 | The optimal worst-case tolerance of independent outer stray intensities has the envelope in Eq. (35), including the identity-family scale \(M^{-3/2}\). | PROVED | Theorem 12, Appendix D | Requires \(M=4^n,n\ge6\), the four specified letters, linear energy, initial supplies \((5,21)\), unit inner intensities, independent outer intensities in \([0,\eta]\), prefix funding, a common ideal history map, final gain cap \(F\ge1\), and fixed tests separating every ordered pair without intermediate observations. The upper and lower bounds support the claimed scaling, with loose constants. |
| 9 | Fixed visible contrast with final intensity floor \(u\) is possible for sufficiently small supply gap \(D\) exactly when \(u<D\), and the least right-pulse count satisfies \(N_*L(D-u)\to H\). | PROVED | Theorem 13, Lemma 14, Appendices E–F | Requires the returned unit seed, dark outer ports, three forward letters, unlimited left receiving capacity, fixed \(H>0\), \(u=4^{-n}\), bounded \(V\ge1\), one fixed word for both operating ranges including their boundaries, actual-energy withdrawals, gain in \([1,4]\), and Eq. (40) with the stated monotonicity, positivity, continuity and local \(C^1\) conditions on \(L\). The exponential specialization relies on the particular flat response. |
| 10 | The intermediate nominal intensity required for optimal speed is \(o(\beta^2L(\beta))\). At comparable intensities the limiting achievable contrast is governed by \(F_T\). | PROVED | Theorems 15–16, Appendices F, G, I | Requires the smooth response of Eq. (9), \(D=2\beta\), \(u=\beta=4^{-n}\), fixed positive contrast, bounded \(V\ge1\), and the nominal intermediate floor. The sharp curve additionally requires rounding the floor up to an available intensity, \(\alpha\) in a fixed compact subset of \((0,\infty)\), fixed \(0<T\le\infty\), and a fixed positive separation from the proposed boundary. The proof respects those restrictions. |
| 11 | During a long visible-contrast comparison, the outer-input tolerance has a doubly exponential restriction specified by \(\sigma=L(\beta)\log_4(1/\eta)\). | PROVED | Theorem 17, Appendix H | Requires the two full local drives of Appendix B, the flat response, three forward letters, unit inner intensities and left supply five at test entry, independent outer intensities in \([0,\eta]\), \(0<\eta\le1\), bounded \(1\le V\le U\), fixed \(H>0\), gap \(2\beta\), final floor \(\beta\), no intermediate minimum and a fixed asymptotic margin. The proof holds. The numerical illustration uses a different response, explicitly disclosed. |
| 12 | Physical store depletion and measured signal quadratures can operationally diagnose the proposed mechanism in a four-pulse apparatus. | IDENTIFIED | §§5, 8, 10–11 | Supported by the canonical construction and conditional predictions. The interference, depletion, fresh-store and pooled-store controls are appropriate. An experiment must independently establish the energy calibration, returned-state agreement, gain response and phase reference. No physical observations are supplied. |

The separate physical premises are admitted explicitly. In particular, the assumptions about the local accounts and the phase control do genuine work in the conclusions. The manuscript does not derive those premises from reversibility alone.

Two further arguments deserve classification as **ARGUED**. The total-letter asymptotic following Theorem 13 is a valid abbreviated argument, provided the fixed-size amplification blocks are rounded to an integer number of blocks before taking the block-size limit. The fractional slope-accuracy estimate in §9 is a valid leading-order engineering estimate under its stated phase-error interpretation. It is less general than the exact additive-error theorem.

## 3. Problems

### P0 — None established

I found no false theorem, consequential sign or normalization error, or material discrepancy between the printed mathematical tables and their supplied numerical results.

### P1 — The experimental null hypothesis needs a quantitative treatment of residual signal differences

**Location:** `main.tex`, §10, especially the comparison protocol and error budget.

The manuscript states:

> The hypothesis under test is that the fourth response depends on the returned signals alone.

The proposed control is:

> On control runs stop after three pulses and compare the complex outputs.

The subsequent numerical error calculation explicitly assumes:

> with all other settings exact

That calculation correctly treats supply uncertainty and readout error. It does not establish that a small unresolved difference in the returned complex signals, conjugate quadratures or relative phase could not produce the observed fourth-output difference through a sufficiently sensitive signal-only response.

This matters for the proposed empirical inference. Exact equality of mathematical inputs is sufficient in the theorem. Experimental equality within a measurement tolerance requires a response-sensitivity bound.

**Fix:** Independently calibrate the response to perturbations of the complete returned signal state. If the maximum possible difference in the returned states is \(\delta\), a calibrated Lipschitz bound is \(G\), and each fourth-output measurement has error at most \(e\), require the observed separation to exceed \(G\delta+2e\), with the other preparation uncertainties included separately. Specify how the conjugate quadratures and common phase are checked.

The manuscript already acknowledges that alternative physical mechanisms may generate the same observations. This revision would make that qualification operational.

### P1 — The floating-point pulse integrator can cease making progress

**Location:** `engine.py`, `pulse_part`, particularly the step-halving loop and the updates of `f` and `left`.

The adaptive rule controls the ratio of rates at trial points. It does not check that either the gain or the remaining integration time changes in floating-point arithmetic.

For example, consider the finite positive inputs

\[
u=2^{60},\qquad v=2^{57}.
\]

Near the transition, the quantity \(u\,\mathrm{expm1}(f)\) is approximately \(2^{57}\). Adjacent binary64 values there are separated by many whole energy units, exceeding the entire half-unit transition width. The computed rate can therefore jump directly from \(K\) to zero.

At the last representable gain giving the full rate, the halving loop can accept a step only because the trial gain rounds back to its starting value. The accepted step can also be too small to decrease `left`. The outer loop then repeats the same state indefinitely.

This is a static numerical analysis finding. I did not execute this example. It lies beyond the reported solver tests, whose largest incident intensity is \(10^6\). It does not invalidate the supplied numerical examples or the smooth ODE existence proof.

**Fix:** Detect a positive-rate iteration that advances neither state variable. Raise an explicit precision exception or switch to a suitably scaled higher-precision formulation. Add a regression test covering an unresolved transition at large absolute energy.

### P1 — The actual flat-response stray-light theorem lacks a corresponding finite integration test

**Location:** `checks.py`, `visible`; `README.md`, “What each part establishes”; `TESTS.txt`, Theorem 17 entries.

The paper proves its long-comparison outer-light result for the response in Eq. (9). The companion says:

> The comparison for Theorem 17 uses the quadratic response in place of the flat one, so that the word is short enough to run.

This limitation is honestly disclosed. It nevertheless leaves the most extreme engineering conclusion without a numerical test of its stated dynamics.

In particular, the companion already constructs a flat-response example with 907 right pulses. The outer intensity scale required by a corresponding test is beyond ordinary double-precision representation, which makes a direct implementation especially informative.

**Fix:** Add a finite flat-response integration using logarithmic or arbitrary-precision outer intensities. Check the left-store minimum, the right-store trajectory, full high-supply operation and low-supply contrast at the independent corners of the stray-light box. Retain the quadratic example as an additional test.

### P1 — The phase-decoding implementation lacks an explicit numerical safety margin

**Location:** `engine.py`, `read_digits`; `checks.py`, `metering`; `README.md`, precision discussion.

Theorem 8 and Corollary 9 are exact real-arithmetic statements. The binary decoder uses ordinary floating-point subtraction, cosine evaluation and a comparison with \(17/8\).

Even at small depth, an admissible detector error arbitrarily close to the strict mathematical ceiling can round the reported value to the decision threshold. For example, with zero phase and supply errors, an ideal low reading of \(1/4\) and a positive detector error \(15/8-2^{-52}\) have an exact sum just below \(17/8\). Binary64 rounding can return \(17/8\) itself, which the decoder assigns to digit zero.

The code tests errors at a relative distance of \(10^{-9}\) inside the theoretical ceiling. Those are useful tests, but they do not certify the entire open error interval.

**Fix:** Document an additional numerical margin, provide an indeterminate result when the computed reading is too close to the threshold, or implement an interval-based decision. Test the closest representable errors on both sides of the decision boundary.

### P2 — The rounded count-law fixtures should be distinguished from certified integers

**Location:** `fixtures.py`, `long_tests`; `fixtures.json`, `long_tests.count_law`; `results.json`, `visible.pulse_lower_bounds`; `README.md`, “Range and precision”.

The README describes pulse counts as certified integers. The detailed results preserve those integers, but the display fixtures round them to six significant figures.

For \(M=64\), for example:

| Source | Lower bound |
|---|---:|
| `results.json` | 14,063,362,128,065 |
| `fixtures.json`, `count_law` | 14,063,400,000,000 |

The latter exceeds the certified integer by 37,871,935. The rounding is explicit in the fixture generator and is reasonable for plotting. The rounded value should not be consumed as an exact lower bound.

**Fix:** Preserve the integer in the fixture and round only in the presentation layer, or name the rounded field accordingly. Describe the count certification as agreement of the integer ceilings of the enclosure endpoints.

### P2 — Some test descriptions are broader than the corresponding assertions

**Location:** `checks.py`, `counts`, `extremes`, `price`; `TESTS.txt`.

The four rows of Table 1 are computed and compared with expected values. Direct simulation of the last success and first failure uses `range(3)`, so it covers only the first three rows.

The Appendix A example check verifies the numerical multiplication \( (3/4)3=9/4=2(9/8)\). It does not independently extract the signed extrema of the example matrix. The more general randomized matrix tests are considerably stronger.

The randomized supply-separation check verifies the constructed separating bill for all generated distinct pairs, but executes the word only when the repetition count is below 400.

**Fix:** Extend the direct count simulation to the fourth row, derive the example extrema from the actual quadratic form, and distinguish arithmetic verification from executed-word coverage in the test descriptions.

### P2 — A few statements need tighter quantifiers

**Location:** `README.md`, opening paragraph; `main.tex`, §§3, 6.2 and 10.

- The README says, “The energy ends up in different stores.” This is true on the chosen seed. For dark outer ports and linear energy, equal debits also occur whenever \(|b|^2=4|c|^2\).
- Section 3 says, “After \(X\) only \(q\) can complete. After \(Y\) only \(p\) can.” This is correct among the two active letters. The passive swap remains available.
- Theorem 6's proof refers to the two closest possibilities on opposite sides of 21. At \(n=0\) there is only one possibility. The theorem itself remains true.
- Section 10 refers to “both \(q\) gains after \(X\)”. The calculation concerns the two \(q\) occurrences in \(Xq\), one inside the history and one afterward.

**Fix:** Add the indicated qualifications.

### P2 — The word validator should enforce its input representation

**Location:** `engine.py`, `letters` and its callers.

`letters` iterates through its argument and returns it. A one-pass iterator is exhausted before the caller processes it. Membership in the string `"pqrs"` also permits multi-character substrings when callers supply a sequence of strings.

The documented examples use ordinary string words, for which the implementation works.

**Fix:** Require a string explicitly or materialize and validate a sequence of individual one-character letters.

## 4. What is solid

### 4.1 Opening experiment and the calibration theorem

I recomputed the opening experiment directly.

For \(X=prq\), the inner intensities follow

\[
(1,1)\longrightarrow(1/4,1)
\longrightarrow(1,1/4)\longrightarrow(1,1).
\]

The left store gains \(3/4\), and the right store loses \(3/4\). Their final balances are

\[
(5+3/4,5-3/4)=(23/4,17/4).
\]

For \(Y=qrp\),

\[
(1,1)\longrightarrow(1,4)
\longrightarrow(4,1)\longrightarrow(1,1).
\]

The right store loses three and the left gains three, giving \((8,2)\).

The subsequent \(q\) costs three in both cases. The combined thresholds are therefore

\[
T_X=\frac34+3=\frac{15}{4},
\qquad T_Y=3+3=6.
\]

Ordinary completion distinguishes the orders on \([15/4,6)\), and strict completion distinguishes them on \((15/4,6]\). The endpoint conventions are correct.

For general linear energy,

\[
A_x=cx(1-g^{-1}),\qquad B_x=cx(g-1).
\]

Consequently,

\[
\frac{T_Y-T_X}{2h(x)}
=\frac{B_x-A_x}{2cx}
=\frac{g+g^{-1}}2-1.
\]

At \(g=4\), this gives \(9/8\). Both the sign and normalization agree with the manuscript.

The converse in Theorem 1 is particularly clean. Its functional identity gives

\[
\frac{h(t)}t-\frac{h(x)}x
=\frac{x h(x)}{t^2}-\frac{h(x^2/t)}t.
\]

Monotonicity bounds the magnitude of the right side by \(h(x)/t\) for \(t>x\). Thus the common limit is \(h(x)/x\) for every positive \(x\). No unstated continuity assumption enters this argument.

The fixed-gain counterexample is also valid. Its derivative has lower bound

\[
1-\frac1{10}\sqrt{1+\left(\frac{2\pi}{\log4}\right)^2}>0.
\]

The width law at one gain does not establish linearity.

### 4.2 Continuation order and inverse identification

Theorem 2 uses positive increments

\[
\delta_j=h(x/g^j)-h(x/g^{j+1}).
\]

Their partial sums telescope to

\[
h(x)-h(x/g^{J+1})\le h(x).
\]

Positivity therefore implies \(\delta_j\to0\), even if \(h\) has a discontinuity at zero.

For \(v'<v\), select \(\delta_j<v-v'\) and set \(a=\lfloor v'/\delta_j\rfloor+1\). Then

\[
v'<a\delta_j\le v'+\delta_j<v.
\]

The separating continuation works for both conventions. Every step holds.

The strict-count formula in Appendix C includes the successful zero-repetition case. At the final tabulated scale,

\[
\delta_3=\frac3{256},
\]

and the three counts are

\[
\left\lceil\frac{1280}{3}\right\rceil=427,\quad
\left\lceil\frac{1088}{3}\right\rceil=363,\quad
\left\lceil\frac{512}{3}\right\rceil=171.
\]

These agree with `main.tex`, `pdf_text`, `checks.py` and `results.json`.

Theorem 11 correctly distinguishes identification of normalized accessible energy increments from identification of the underlying gain and energy law. Its example of gains four and two with different energy functions demonstrates a genuine nonuniqueness.

### 4.3 Canonical work identity

I independently rederived Theorem 4, including the sign and factor of two.

Let \(U\) denote the starting-angle variation and \(V\) the radial variation. Initially,

\[
U=(0,0,e_i,0),\qquad V=(z,0,0,0).
\]

Their symplectic pairing is zero. At the output, write

\[
U'=(A_i,Y_i,e_i,B_i),\qquad
V'=(Z,0,0,-2W).
\]

Using the manuscript's form,

\[
\begin{aligned}
\omega(U',V')
&=2\bigl(\langle A_i,0\rangle-\langle Z,Y_i\rangle\bigr)
  +e_i\cdot(-2W)-0\cdot B_i\\
&=-2\langle Z,Y_i\rangle-2W_i.
\end{aligned}
\]

Preservation of the pairing gives

\[
W_i=-\langle Z,Y_i\rangle.
\]

The minus sign follows from the order of the variations. The signal normalization factor cancels the factor from differentiating the quadratic work. Both are necessary.

For the right pulse on a unit position, the conjugate component after rotating into and out of the store frame is

\[
B(\theta)=-\frac32\sin\theta\cos\theta.
\]

Thus \(B'(0)=-3/2\). Attenuation before the right pulse gives \(-3/4\). Attenuation afterward doubles the conjugate response to \(-3\). These reproduce the stated works.

I also checked the canonical coordinate transformation in Appendix B. The rotating signal coordinates contribute \(-d\theta\wedge d\mathcal E\), which cancels the extra term in \(d\theta\wedge dJ_{\rm tot}\). The Hamiltonian stretch rates are correctly normalized by \(K/2\) on positions and hence \(K\) on intensities.

The proof establishes a work-response identity under the specified radial and angular hypotheses. Generic canonicality by itself would be insufficient.

### 4.4 Equal-map histories and identity constructions

The base history costs

\[
3(3/4)+2(3)=33/4.
\]

A leading digit \(j\) adds

\[
3j+\frac34(4-j)+\frac32
=\frac92+\frac94j
\]

at the current intensity scale. The nested suffix contributes \(C_s/4\).

With \(M=4^n\), suffix value \(a\) and \(m=jM/4+a\), induction gives

\[
\begin{aligned}
C_{js}
&=\frac92+\frac94j+
  \frac14\left(6+\frac{36}{M}(a+1/4)\right)\\
&=6+\frac9M(m+1/4).
\end{aligned}
\]

The complementary history then yields

\[
C_m+C_{M-1-k}
=21+\frac9M(m-k-1/2).
\]

The comparison margin is exactly \(9/(2M)\).

For the numerical example \(n=2\),

\[
C_6=\frac{609}{64},\quad
C_{10}=\frac{753}{64},\quad
C_9=\frac{717}{64}.
\]

The combined costs are \(21+9/32\) and \(21-9/32\), respectively. The fixtures and printed example agree.

The full-map identity follows by applying the map

\[
(a,b,c,d)\mapsto(d/\lambda,c,b,\lambda a)
\]

twice. Its seed cost is \(2C_m\), and the mesh \(18/M\) tends to zero. Density is established over the union of depths.

The uncertainty lower bound is the elementary packing inequality for translated residual-supply intervals. It is correct with the stated open-interval convention. Its optimality is restricted to the accessible scalar and specified cost span.

### 4.5 Exact phase-meter threshold

The energy calculation gives

\[
4\cos^2\theta+\frac14\sin^2\theta
=\frac{17}{8}+\frac{15}{8}\cos(2\theta).
\]

For the proposed fourth pulse,

\[
\theta_Y-\theta_X
=\frac{2\pi}{9}\left(-3+\frac34\right)
=-\frac{\pi}{2}.
\]

The energies \(4\) and \(1/4\) follow.

For the necessity argument in Theorem 8, reduce the closest nominal phase difference modulo \(\pi\) to \(x\). The allowed supply errors change its magnitude to \((1-2\rho)|x|\). Opposite angular errors can reduce it further to

\[
\max(0,(1-2\rho)|x|-2b)\le w.
\]

The energy difference consequently satisfies

\[
|P(\theta)-P(\theta')|
=\frac{15}{4}|\sin(\theta+\theta')\sin(\theta-\theta')|
\le\frac{15}{4}\sin w.
\]

The midpoint is an admissible common observation exactly when the detector radius reaches half that bound. This establishes the impossibility direction, including equality.

The constructive direction centers the extreme candidates around \(-\pi/4\). Its guaranteed distance from the decision threshold is \(15\sin w/8\). The two directions meet exactly.

The proof also handles \(T=0\), \(\rho=1/2\) and loss of all positive angular margin correctly.

### 4.6 Extreme local work and stray-light limits

For Appendix A, expanding the principal minors of Eq. (25) gives the nonzero-eigenvalue product

\[
-(|b_0|^2+k^2)|\zeta|^2.
\]

Writing \(s=1+k\) and expanding the Gram determinant gives

\[
|b_0|^2+k^2
=2\pi(P)s+1-|\det P|^2.
\]

Under matching and unit determinant modulus, \(s|\zeta|^2=|\gamma|^2\). This proves the stated magnitude product, including the degenerate \(\gamma=0\) case.

The imaginary polarization signs in Appendix A.1 are correct. In particular, evaluating a Hermitian form on \(e_A+i e_C\) contributes minus twice the imaginary part of its \(AC\) entry.

For Theorem 12, the critical refund inequality survives scrutiny. If the refund covers the inner-cost difference, the manuscript's choice of equal stray intensities matches the relevant right balance while providing sufficient left balance. This contradicts guaranteed separation.

The subsequent bound uses the correct invariant \(abcd=1\) in intensity variables. The selected small \(q\)-input implies

\[
M\le400ad\le600(2+U)G.
\]

The constants used subsequently are conservative and valid. I also checked the alternating-port recursion, the routed-block gross increases, the final gains \(P,Z\), the complementary test and the two required supply margins.

This establishes an asymptotic extremal result within the stated four-letter architecture. The numerical examples alone would not establish it.

### 4.7 Visible-contrast pulse complexity

I independently reconstructed the lower and upper arguments underlying Theorem 13.

A remaining suffix containing \(j\) right pulses requires at least

\[
\frac{3u}{4}+\frac{3u}{16}+\cdots+\frac{3u}{4^j}
=u(1-4^{-j})
\]

in nominal right withdrawals. The reverse traversal through \(p\) and \(r\) preserves the necessary common lower bound.

At the low boundary, actual withdrawals cannot exceed their nominal counterparts. Therefore the deficit after a pulse with \(j\) subsequent right pulses is at most

\[
D-u+u4^{-j}.
\]

Summing the upper endpoint bounds on log loss yields Eq. (42). Since \(L'(0)=0\) and \(L'\) is continuous near zero, its local slope is eventually bounded by one. For \(u\le D\),

\[
H\le NL(D-u)+u\sum_{j=0}^{N-1}4^{-j}
\le NL(D-u)+\frac43D.
\]

The manuscript's \(2D\) bound is weaker and valid. For \(u\ge D\), the same reasoning at the weaker floor \(D\) excludes fixed positive contrast for sufficiently small \(D\).

For the construction, put \(d=D-u\), \(l=L(d)\) and \(t=l\). The local differentiability condition implies \(l=o(d)\) and

\[
0\le1-\frac{L(d-3l)}l
\le3\sup_{0\le x\le d}L'(x)\to0.
\]

Thus the proposed number of repetitions satisfies \(Jl\to H\). The selected probe intensity is of order \(l^2\) up to the fixed rounding factor, making its cumulative nominal cost admissible. The preparatory and output stages require only \(O(V+\log(1/l))\) additional right pulses.

The argument that the untouched signal establishes a sufficiently negative balance is essential. Its input to the preparatory \(q\) remains exactly \(1/4\), even if the other signal has already suffered losses. The manuscript uses this fact correctly.

Finally,

\[
L(\beta)
=\frac{\log4}
 {1+\exp\left(\frac1{2\beta}-\frac1{1-2\beta}\right)}
\sim e\log4\,e^{-M/2}.
\]

Since \(H=\log2\),

\[
N_*\sim\frac{\log2}{e\log4}e^{M/2}
=\frac{e^{M/2}}{2e}.
\]

The exponential coefficient and prefactor are correct.

### 4.8 Intermediate intensity, optimal contrast and outer darkness

Theorem 15's geometric-sum estimate is sound. The sharper inequality

\[
(1+Nx)e^{-jx}\le1+Nx-jx
\]

follows by multiplying through by \(1+jx\) and using \(j(N-j)x^2\ge0\). Its summation gives the claimed necessary condition at optimal speed.

I checked the difficult part of Theorem 16 in Appendix I separately.

- The discarded-loss estimate remains \(o(1)\) even without a pulse budget because \(3yN\le V\) and the flat response suppresses the earlier losses sufficiently rapidly.
- The marked-signal argument works. Its intensity plus the remaining nominal bill is initially at most \(17\beta/12\). If the other signal entered an active pulse, the combined resources available for the two final intensities would be insufficient.
- The saving \(3y(1-e^{-x_i})\) is a valid lower bound.
- The discrete rate recurrence and the concavity inequality have the correct directions.

For the decisive integral step, putting \(g(x)=1-e^{-x}\) gives

\[
I_{c,v}(x)=\frac1{v+c}
\log\frac{(v+c)e^x-c}{v}.
\]

At \(x=z\), the identity \(v+cg(z)=w_J\) implies

\[
(v+c)\tau=z+\log w_J-\log v.
\]

Combining this with

\[
z-v\tau\le-\log w_J+E_0
\]

gives precisely

\[
\log v+c\tau\le E_0.
\]

Increasing \(v\) to \(e^{E_0-c\tau}\) in the inverse integral gives the claimed finite bound

\[
z\le F(ce^{-E_0},\tau e^{E_0}).
\]

I found no missing factor in this substitution.

The lower construction correctly propagates its rate inequality, and the derivative of the turning-point function in Appendix I.6 is correct on the specified bracket. The compactness argument justifies the fixed-margin formulation. The equality boundary is explicitly unresolved.

For Theorem 17, the high-supply invariant

\[
I_A I_B I_C=\eta4^N
\]

and the total-energy bound give the necessary logarithmic darkness restriction. The sufficiency proof correctly follows \(v+I_D\) when the outer signal can supply a refund. Using the dark-port balance alone there would have been erroneous.

### 4.9 Numerical agreement, provenance and attribution

The central printed numbers are consistent across the supplied sources.

| Quantity | Manuscript | Companion | Finding |
|---|---:|---:|---|
| Right balance after \(X\) | \(17/4\) | \(17/4\) | Agrees |
| Right balance after \(Y\) | \(2\) | \(2\) | Agrees |
| Fourth low output | \(\le3.5\) | \(3.37428\) | Consistent bound |
| Threshold-width price | \(9/8\) | \(9/8\) | Agrees |
| Depth-two comparison margin | \(9/32\) | \(9/32\) | Agrees |
| Depth-two gain mismatch | Approximately \(0.0014\) | \(+0.00141,-0.00139\) | Agrees at printed precision |
| Echo stray intensity | \(1.64\times10^{-11}\) | Approximately \(1.63709\times10^{-11}\) | Agrees |
| Plain-history stray intensity | \(5.86\times10^{-20}\) | Approximately \(5.85512\times10^{-20}\) | Agrees |
| Meter ceiling at \(\rho=7/18,b=0\) | \((15/8)\cos(7\pi/18)\) | \(0.641288\) | Agrees |
| Critical contrast parameter | \(1.053751695\) | \(1.053751695\) | Agrees |
| Critical rounded-intensity coefficient | \(0.702501130\) | \(0.702501130\) | Agrees |

All four rows of Table 1 and all seven rows of Table 2 agree with the supplied results. The Figure 7 coordinates and the reported optimum agree with their corresponding result fields.

The reported distinction between the 411-pulse necessary lower bound, the stronger 434-pulse lower bound and the 907-pulse construction is important and correctly maintained. None is presented as the exact finite optimum.

The `[Assumed]`, `[Calculated]` and `[Model input / derived bound]` labels are generally used responsibly. The numerical smooth-drive output is distinguished correctly from the analytical cutoff bound. The companion acknowledges the limits of floating-point integration and formula matching.

The supplied logs report 140 successful calculations, 33 successful solver tests and 67 detected mutations. The mutation breakdown of 23 failed calculations, 11 exceptions and 33 text mismatches sums correctly. These are supplied reports of execution, not independently reproduced results.

The manuscript attributes the starting transformations and price definition to its first reference. It acknowledges precedents in sequential-machine distinguishability, dissipative systems, work storage, scattering derivatives and adaptive phase estimation. The monotone additive-function argument, binary decision-tree bound, Hermitian polarization and inverse-transpose canonical construction are standard mathematics. I found no explicit claim of original discovery of those standard ingredients.

No Lean or other proof-assistant references, AI-generation commentary or unresolved internal theorem citations were evident in the manuscript. The institutional and framework names remain visible, as do ordinary companion-repository references. No prohibited-string list was supplied against which to assess those names.

## 5. Confidence

These probabilities concern the claims within the scopes specified in Section 2. For the physical premises, I distinguish mathematical consistency from experimental realization.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Local-store premises are mathematically consistent | 99.9% | Appendix B supplies a concrete canonical construction with the required accounting. |
| 2. Opening distinction, pooling and endpoint criterion | 99.99% | Direct composition, explicit balances and monotone product loss. |
| 3. Calibration and extreme-work identities | 99.8% | Independent functional-equation and Hermitian-matrix calculations agree. |
| 4. Continuation order and binary identification | 99.9% | Constructive separation and exact normalized-count recovery. |
| 5. Canonical work-response identities | 99.9% | Independent symplectic derivation confirms the normalization and sign. |
| 6. Equal-map histories and scalar precision bound | 99.9% | Exact recursion, identity composition and interval packing all hold. |
| 7. Exact phase-meter threshold | 99.8% | Constructive and adversarial bounds coincide, including the closed-error boundary. |
| 8. Stray-light envelope | 98.5% | The refund obstruction and both constructive regimes check out. |
| 9. Visible-contrast asymptotic | 99.2% | Matching lower and upper arguments with sufficient regularity conditions. |
| 10. Intermediate minimum and optimal contrast curve | 97.5% | The discrete upper bound, integral comparison and matching construction withstand rederivation. This is the most technically involved claim. |
| 11. Long-comparison darkness restriction | 98.5% | The invariant and refund-aware sufficiency argument are sound. Direct testing of the specified response remains limited. |
| 12. Experimental diagnostic under independently verified model conditions | 96% | The conditional predictions are convincing. Finite-resolution discrimination needs the additional sensitivity analysis described above. |

**Work as a whole: 95%.**

This is my probability that the central mathematical conclusions, collectively and with their stated restrictions, survive a further detailed independent audit without requiring a substantive theorem correction. It is not a probability that an unspecified laboratory apparatus realizes the model, that the software is correct on every possible input, or that every result is original.

## 6. What would change my mind

### Toward stronger acceptance

- An independent derivation of the optimal-contrast upper bound, especially the restriction on the initial auxiliary rate in Eq. (57).
- A clean execution of the complete companion package with independently verified source integrity and numerical enclosures.
- A flat-response test of the outer-darkness construction using sufficient dynamic range to represent the required stray intensities.
- Independent calibration of an actual device's store action, pair-energy transfer, cutoff response and phase dependence.
- Randomized experimental runs demonstrating the predicted thresholds and phase readings, with returned-state discrepancies bounded tightly enough to exclude the calibrated signal-only explanation.

### Toward rejection or narrower acceptance

- A valid admissible sequence violating the tail-energy inequality, the single-marked-signal argument or the finite rate restriction underlying Theorem 16.
- A funded four-letter construction exceeding the asymptotic stray-light envelope while satisfying every hypothesis of Theorem 12.
- A counterexample to the claimed canonical work identity satisfying all its radial, angular and normalization hypotheses.
- Independent reproduction showing that the interval computations fail to enclose the printed critical coefficient or that a stated exact funding comparison is wrong.
- A reproducible experimental distinction surviving the fresh-store and pooled-store controls after the returned signals, controller and phase references have been adequately characterized.

The last finding would undermine the proposed physical state description. It would leave the conditional mathematical results intact.

## 7. Not checked

- **Execution.** I inspected the supplied Python sources, fixtures, numerical results and test transcripts without executing them. Independent verification requires a Python runtime and the original package layout.
- **File integrity.** I could not recompute the manifest or package digests. `SHA256SUMS` also lists `LICENSE`, `model/__init__.py` and `requirements.txt`, whose contents were not supplied inline.
- **Independent numerical certification.** I checked the interval-arithmetic design, turning-point equations and agreement of printed values. I did not independently evaluate every decimal enclosure, enormous integer pulse count, fixture entry or floating-point trajectory.
- **PDF rendering.** The extracted PDF text is consistent with the manuscript at the substantive locations examined. The actual rendered PDF and optional institutional style file were unavailable for visual or compilation checks.
- **External references and priority.** I could not resolve the citations, verify the referenced source transformations against the earlier preprint, inspect the linked repository, or establish novelty against the published literature. Those checks require the cited works and external access.
- **Physical realization.** No apparatus specifications, measured depletion data, uncertainty traces, phase-calibration records or experimental results were supplied. Establishing the physical identification requires those materials and the proposed controls.
- **Exact asymptotic boundaries.** The lower-order behavior at equality in the optimal-contrast and outer-darkness limits is not established by the supplied results. The manuscript appropriately leaves those boundaries open.
