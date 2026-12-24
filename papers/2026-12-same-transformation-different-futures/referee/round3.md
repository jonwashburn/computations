<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:53:03.172421+00:00, input_sha256=f94e9ad148788c2bd536252ea2cef40c2ecd2b555024f5de75ec8f773e480663 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes a substantial collection of conditional mathematical results about a specified finite-energy exchange apparatus. I found no fatal error in the proofs of the seventeen numbered results, including the difficult asymptotic contrast bound in Appendix I. The physical mechanism is explicitly introduced through assumptions, and its experimental realization remains unverified. The most important defect is in the companion calculation package, where a certified upper bound is described as an enclosure of the largest achievable loss, a claim that the supplied equations themselves disprove. The exact exchange simulator and several analytical constructions are useful foundations for further work, subject to the corrections and numerical limitations below.

## 2. Claims

The classifications refer to the evidence actually supplied. PROVED applies to the mathematical statements under their stated hypotheses. Agreement with companion calculations means agreement by source inspection and independent calculation where possible. I did not execute the package.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Separate stores pay their respective signal-energy changes, and subsequent requests receive no information from the earlier controller. | ASSUMED | §§1.1, 3–4, Appendix B.3 | Explicitly admitted. These assumptions supply the memory mechanism. Neither reversibility nor energy conservation alone implies this architecture. |
| 2 | The two three-letter histories have identical ideal signal maps but distinguishable fourth responses. Pooling the energy removes the distinction under the stated memory restriction. | PROVED | §§1–4, Proposition 3, Appendix B | Correct for the specified letters, dark outer ports, unit inner preparation, linear energy, adequate left capacity and stated right supplies. The pooled conclusion follows by induction when the complete response state consists of the signals and pool balance. The smooth endpoint claim requires the particular funded attenuation and gain-response properties. |
| 3 | Fourth-exchange thresholds characterize linear energy calibration. For matched general matrix exchanges, extreme debit differences recover a scaled pair price. | PROVED | Theorems 1 and 10, Appendix A.1 | Theorem 1 requires a finite strictly increasing additive-per-signal law with \(h(0)=0\), equal lit inner inputs, dark outer inputs, and the threshold identity for every \(x>0,g>1\). Theorem 10 requires complex two-by-two local matrices, equality of the two total maps, \(|\det P|=1\), quadratic signal energy and unit total input intensity. The determinant and matching assumptions are substantive. |
| 4 | Remaining right supply completely orders forward continuation sets. All binary answers determine precisely the accessible normalized energy increments. | PROVED | Theorems 2 and 11, Appendix C | Requires \(g>1\), strictly increasing \(h\), dark outer ports, fixed lit inner inputs, unlimited room for left deposits and forward letters only. Identification additionally requires equal initial inner intensities, positive supply, repeated preparations, a common completion convention and arbitrarily long queries. No continuity of \(h\) is required. |
| 5 | Work at a particular store is recoverable from the returned conjugate response to that store's starting angle. | PROVED | Theorem 4, Corollary 5, Appendix B | Requires a differentiable canonical operation on a funded neighborhood, initially zero conjugates, the stated radial scaling, quadratic action debit, unchanged outgoing angles along the radial variation and identity angle response to first order. Corollary 5 additionally requires the same invertible linear position map and the specified linear canonical contacts. These assumptions are realized by the proposed model on its funded domain. |
| 6 | There are \(4^n\) same-map histories admitting later threshold comparisons, and an additional swap converts them to identity histories. The required worst-case supply precision scales as \(1/M\). | PROVED | Theorems 6–7, §6.3 | Correct for integer \(n\ge0\), linear energy, gain four, the unit seed, sufficient deposit capacity and the stated supplies of 21 or 42. The precision lower bound requires \(M>1\), bounded cost span, common returned signals, an uncertain initial supply and only one accessible history-dependent supply coordinate. Binary identification uses reproducible copies. |
| 7 | The phase meter has an exact minimax error threshold, with an optimal binary procedure for the equally spaced families at full slope. | PROVED | Theorem 8, Corollary 9 | Requires the stated meter, unit aligned input at \(C\), dark \(D\), a known finite list of distinct supplies, minimum gap \(d\), repeatability, arbitrary phase origin, slopes in \([0,T]\), closed trial-dependent errors, \(0\le\rho\le1/2\), and \(v_{\min}-\rho d>3\). Binary optimality additionally uses \(M=4^n\), \(n\ge1\), equal spacing and the full slope cap. |
| 8 | The optimum order of tolerable initial stray intensity is \(T/M^2\), including \(M^{-3/2}\) for identity histories and tests. | PROVED | Theorem 12, Appendix D | Requires the four specified letters, linear energy, supplies \((5,21)\), unit inner inputs, independent outer intensities in the stated box, ordinary prefix funding, common ideal maps, the final gain cap \(F\ge1\), robust pairwise separation by fixed tests, \(M=4^n\) and \(n\ge6\). The proof gives order bounds with considerable space between the constants. |
| 9 | Fixed visible contrast is possible for sufficiently small supply gap exactly when \(u<D\), with \(N_*L(D-u)\to H\). | PROVED | Theorem 13, Lemma 14, Appendix E | Requires the returned unit seed, dark outer ports, unlimited left deposits, original forward letters, exact left attenuation, bounded \(V\ge1\), fixed \(H>0\), \(u=4^{-n}\), a single fixed word, and the nondecreasing \(C^1\) response satisfying (40), zero on nonpositive arguments and positive on positive arguments. The specified response is essential to the exponential specialization. |
| 10 | An intermediate intensity floor constrains achievable contrast, with an asymptotically sharp continuous envelope \(F_T\). | PROVED | Theorems 15–16, Appendices F, G and I | Requires the smooth response (9), \(D=2\beta\), \(u=\beta=4^{-n}\), bounded \(V\ge1\), fixed \(H>0\), and an ideal floor throughout. Theorem 16 additionally requires rounding the floor up to an available intensity, scaled \(\alpha\) in a compact subset of \((0,\infty)\), fixed \(0<T\le\infty\) and a positive asymptotic margin. Equality at the limiting threshold is explicitly left open. |
| 11 | Visible long comparisons require doubly exponentially small stray intensity in the smooth-drive model. | PROVED | Theorem 17, Appendix H | Requires both specified local drives, original three letters, unit inner intensities and left supply five at the beginning of the test, independent outer intensities in \([0,\eta]\), \(0<\eta\le1\), fixed \(H>0\), bounded \(1\le V\le U\), final floor \(\beta\), gap \(2\beta\), and a fixed positive margin in \(\sigma\). It concerns a separately initialized test. |
| 12 | Physical intensity, store action and quadrature response can implement and independently reveal the proposed work mechanism. | IDENTIFIED | §§5, 8, 10–11, Appendix B | Supported by an explicit classical Hamiltonian model and a proposed calibration protocol. The inference that the stores explain a laboratory separation is ARGUED and valid as a proposed controlled test. The sources contain no observations establishing that a physical device obeys these equations. |

## 3. Problems

### P0 — Incorrect mathematical description of the certified loss interval

**Location:** `counts.py`, `ceiling()` docstring, with `fixtures.py`, `long_tests()`, and `fixtures.json`, `long_tests.ceilings`.

The function claims to return

> “Interval for the largest total loss of any number of pulses, u >= D.”

It computes an enclosure of the sum of the individual upper bounds in equation (42). Those upper bounds need not be jointly attainable.

There is a direct counterexample among the supplied fixtures. Take
\[
D=\frac18,\qquad u=\frac14.
\]

For \(j\ge1\),
\[
D-u(1-4^{-j})\le\frac18-\frac{3}{16}<0.
\]
Consequently the computed infinite-sum ceiling is just
\[
L(1/8)\simeq0.0900663928,
\]
which is the fixture value.

Now let \(a\) be the nominal input intensity to the last right pulse. The ideal final floor requires \(a\ge u/4\). Before that pulse the nominal bill is at most \(V-3a\). At the low boundary, the actual deficit at the beginning of that pulse is therefore at most \(D-3a\).

During its first half, the intensity gain cannot exceed two. The actual withdrawal in that half is at most \(a\). Hence throughout that half the deficit is at most
\[
D-2a\le D-u/2=0.
\]

There is no loss in the first half. The second half contributes at most \(L(D)/2\). Every earlier pulse has zero loss by (42). Thus even the supremum of achievable total loss is bounded above by
\[
0.0450331964.
\]

The reported interval near \(0.0900663928\) cannot enclose that supremum.

The manuscript itself uses the correct inequality in (42), and `pulse_floor(last=True)` already exploits the stronger last-pulse argument. This defect is confined to what the companion function claims to certify.

**Fix:** Rename or document the result as an enclosure of the infinite sum of the necessary-condition bounds. State explicitly that it is an upper bound on achievable loss. Add this example as a regression test.

### P1 — The certified count interface silently substitutes a different response law

**Location:** `counts.py`, `lost()`, `pulse_floor()`, `ceiling()` and `long_test()`.

The decisive dispatch is

```python
kappa = getattr(law, "kappa", None)
if kappa is None:
    ...
```

Every callable lacking a `kappa` attribute is evaluated analytically as the flat response. Its actual values are never consulted.

For example, passing the quadratic function itself and passing a simple wrapper around that same function produce different certified calculations.

```python
q = E.quadratic(1)
wrapped = lambda d: q(d)
```

At \(D=1/8,\ u=1/16\), the supplied results give a lower bound of 174 for `q`. Inspection shows that `wrapped` follows the flat branch and therefore receives the bound 411.

The quadratic construction uses only 291 pulses. The silently substituted bound would exclude a construction that works under the supplied quadratic response.

The internal calculations use the intended function objects, so this does not establish a discrepancy in the published count table. It is a serious reuse hazard for an interface accepting a response argument.

**Fix:** Explicitly support the two implemented response types and reject all others, or provide a response interface carrying its own certified interval evaluation.

### P1 — The abstract leaves the work observable mathematically ambiguous

**Location:** `main.tex`, abstract and §§5.1–5.2. The same wording appears in `pdf_text`.

The abstract states

> “the work drawn from that store is minus the inner product of the returned signal with its response to the store's starting phase.”

The actual theorem defines \(Y_i\) as

> “the derivative of the returned conjugates with respect to the starting angle”.

This distinction is essential. In the opening example, the manuscript explicitly says

> “Both positions have zero slope.”

The ordinary Euclidean inner product of the full returned phase-space vector \((Z,0)\) with its derivative \((0,Y_i)\) is zero. The work can nevertheless be \(3/4\) or \(3\).

Equation (11) is correct. The abstract needs to specify the projection onto conjugate quadratures.

**Fix:** State that work is minus the real inner product of the returned positions with the starting-phase derivative of the returned conjugate quadratures, under the theorem's canonical scaling conditions.

### P1 — The numerical drive cannot resolve exact funding near the threshold

**Location:** `engine.py`, `smooth_step()`, `pulse_part()` and `drive()`; `test_engine.py`, `smooth_drive_loses_output_exactly_when_unfunded()`.

The exact equivalence in Proposition 3 is much stronger than the floating-point simulation can demonstrate.

For example, let the incident intensity be one and the usable supply be \(2.999\). The request is underfunded. The actual deficit never exceeds \(0.001\), so
\[
0<\ell\le L(0.001)
=\frac{\log4}{1+\exp(500-1/0.998)}
<3\times10^{-217}.
\]

This loss is far below the resolution of double-precision subtraction from \(K=\log4\). The derivative calculation `K - law(...)` cannot retain it. The explicit `z > 700` branch also replaces sufficiently small positive losses by zero.

The corresponding solver test uses a shortage of \(0.3\) and requires a relative difference exceeding \(10^{-6}\). It tests readily visible shortages.

The README discloses double precision, which protects the manuscript's mathematical claim. It does not adequately explain the inability to use this simulator as an exact completion detector.

**Fix:** Add near-threshold regression cases, document the unresolved region, and use the exact funding engine for binary decisions. For quantitative tiny losses, accumulate loss separately with suitable precision or certified bounds.

### P1 — The phase-control accuracy estimate omits the simultaneous detector-error budget

**Location:** `main.tex`, §9, “With the phase control”; `check_paper.py`, slope accuracy checks.

The text states

> “Theorem 8 allows a phase error below \(\pi/18\) here, which requires \(\varepsilon\) below about \(1/(15M)\).”

That is the positive-margin limit at zero detector error. Equation (23) gives a stricter condition for any specified positive detector error.

At \(\rho=7/18\), the available phase-error allowance is
\[
b<
\frac12\left[
\arccos\left(\frac{8e}{15}\right)-\frac{7\pi}{18}
\right].
\]

It tends to zero as the detector error approaches the immediately preceding quoted ceiling.

The \(1/M\) scaling survives. The numerical coefficient \(1/15\) cannot be simultaneously used with an arbitrary detector error below the zero-phase-error ceiling.

**Fix:** Explicitly label the estimate as the zero-detector-error limiting estimate, and give the joint budget. Distinguish a fractional slope error from the independent additive phase error in (21).

### P1 — The quadratic numerical example does not literally satisfy the global regularity hypothesis

**Location:** `main.tex`, Appendix E.1 and §9; `engine.py`, `quadratic()`; `checks.py`, `visible()`.

The response class requires \(L\) to be continuously differentiable. The implemented law is
\[
L(d)=\min\{K,\kappa d^2\},\qquad d>0,
\]
with zero response for nonpositive \(d\).

At \(d=\sqrt{K/\kappa}\), its left derivative is \(2\sqrt{\kappa K}\) and its right derivative is zero. It is not globally \(C^1\).

The paper's proposed replacement **near zero** is legitimate, and the proof of Theorem 13 uses derivative control only near zero. I found no resulting failure of the asymptotic argument.

**Fix:** Weaken the regularity assumption to the neighborhood where it is actually used, or supply a continuously differentiable saturation. Label the implemented capped example accordingly.

### P1 — Some verification claims exceed the independent checks performed

**Location:** `test_engine.py`, `checks.py`, `check_paper.py`, `SOLVER_TESTS.txt` and `PLANTED_ERRORS.txt`.

Three specific limitations matter.

- `pulse_counts_are_exact_integers()` describes an exact closed-form test, but its `total(n)` uses the fixed exponents 40 in both geometric remainders. This produces a lower approximation for the enormous \(n\) under test. Comparing that approximation with one does not by itself prove that the preceding exact sum is below one.
- `checks.py`, `optimum()`, records “seven optima certified by interval signs to six decimals” using `len(r["table"]) == 7`. The certification is performed inside the same implementation being assessed. The subsequent table comparison and floating-point searches provide additional evidence, but this particular check contributes no independent numerical verification.
- Several planted errors count as detected through arbitrary exceptions, including `OverflowError`, `ValueError` and `ArithmeticError`. The mutation harness accepts these outcomes. The reported detection count accurately describes this criterion, but it does not establish that the intended mathematical invariant diagnosed each error.

The README appropriately limits the interpretation of the planted errors. The test names and report descriptions should be equally precise.

**Fix:** Use a rigorous two-sided remainder in the integer test, independently substitute interval results into the defining equations, and distinguish numerical assertion failures from incidental execution failures in mutation summaries.

### P2 — A rounded upper bound is presented with excessive certainty

**Location:** `checks.py`, `visible()`, and `TESTS.txt`, Theorem 13 brightness entry.

The log-loss ceiling \(0.090067\) corresponds to a product reduction of approximately
\[
100(1-e^{-0.090067})\simeq8.613\%.
\]

The report says

> “the product falls by at most 8.6%”.

Rounding the displayed percentage downward does not preserve the claimed inequality as an inference from that ceiling. Stronger information about the last pulse can independently establish an even smaller bound.

**Fix:** Write “approximately 8.6% according to this bound,” or use an outward-rounded upper percentage.

### P2 — The repeated-\(X\) statement should retain its equal-intensity qualification

**Location:** `main.tex`, final paragraph of §3.

The text says

> “For the linear calibration at gain four, \(Y\) costs exactly four copies of \(X\).”

This holds under the equal-intensity preparation of the preceding paragraph. For arbitrary lit inner inputs,
\[
C(X)=\frac34|b|^2,\qquad C(Y)=3|c|^2.
\]

For example, \(|b|^2=4,\ |c|^2=1\) gives equal costs. The preceding theorem expressly permits unequal intensities.

**Fix:** Begin the paragraph with “For equal inner intensities and linear energy at gain four.”

### P2 — Provenance and coverage descriptions need small corrections

**Location:** `README.md`, `fixtures.py`, `test_engine.py` and manuscript §§4 and 10.

- `fixtures.py` says that everything is computed and “nothing is typed in by hand.” The fourth output after \(X\) is entered as `4.0`. This value is correct and independently checked elsewhere.
- `long_words_stay_inside_the_supply()` says “Every cut at depths 2, 3 and 4.” The loop samples every seventeenth cut at depth four. The README correctly describes this sampling.
- The manuscript defines `[Model input / derived bound]` for values obtained from proved inequalities. The particularly important \(7/2\) output ceiling and associated error budget are presented without this marker. Their mathematical derivation is clear, but consistent marking would distinguish them more immediately from the simulated value \(3.37428\).
- The README's opening “the next exchange answers differently” needs the specified preparation, supply and choice of fourth request. Many next exchanges give the same answer.

**Fix:** Correct these descriptions and distinguish computed numerical values, sufficient bounds and physical inputs consistently.

## 4. What is solid

### 4.1 Independent calculation of the first experiment and calibration

Applying the letters in time order gives
\[
\begin{aligned}
X:\ &(a,b,c,d)
\longmapsto(2a,b/2,c,d)\\
&\longmapsto(2a,c,b/2,d)
\longmapsto(2a,c,b,d/2),\\[2mm]
Y:\ &(a,b,c,d)
\longmapsto(a,b,2c,d/2)\\
&\longmapsto(a,2c,b,d/2)
\longmapsto(2a,c,b,d/2).
\end{aligned}
\]

Thus equality holds on the entire ideal input space.

On the unit seed, the right pulse in \(X\) raises intensity \(1/4\) to one, drawing \(3/4\). In \(Y\) it raises one to four, drawing three. The left store receives the corresponding amounts.

| Quantity | \(X\) | \(Y\) |
|---|---:|---:|
| Left balance | \(23/4\) | \(8\) |
| Right balance | \(17/4\) | \(2\) |
| Fourth requested withdrawal | \(3\) | \(3\) |
| Required initial right supply | \(15/4\) | \(6\) |

All signs and factors agree with `engine.step()`, both JSON files and the manuscript.

For linear energy \(h(x)=cx\),
\[
\begin{aligned}
T_Y-T_X
&=B_x-A_x\\
&=cx(g-1)-cx(1-g^{-1})\\
&=cx(g+g^{-1}-2).
\end{aligned}
\]
Division by the initial energy \(2cx\) gives precisely \(J(g)\). At \(g=4\), the answer is \(9/8\).

The converse in Theorem 1 is also sound. The assumed identity implies
\[
\frac{h(t)}t-\frac{h(x)}x
=\frac{x h(x)}{t^2}-\frac{h(x^2/t)}t.
\]
Monotonicity bounds the magnitude of the right side by \(h(x)/t\) for \(t>x\). Its limit is zero. Since the left-hand limit must be the same for every fixed \(x>0\), \(h(x)/x\) is constant.

The single-gain counterexample is genuinely increasing. Its derivative is bounded below by
\[
1-\frac1{10}\sqrt{1+\left(\frac{2\pi}{\log4}\right)^2}>0.
\]

No unstated differentiability of the general energy law enters this proof.

### 4.2 Independent derivation of the symplectic work identity

Use the supplied convention
\[
\omega=2\,dz\wedge dy+d\theta\wedge dI,
\]
with sums over coordinates understood.

At the input, choose the angle variation \(A\) and radial variation \(B\) in that order. Their pairing vanishes.

At the output write
\[
A'=(U,Y_i,e_i,Q),\qquad
B'=(Z,0,0,-2W).
\]

The signal pairing is
\[
2(\langle U,0\rangle-\langle Z,Y_i\rangle)
=-2\langle Z,Y_i\rangle.
\]

The store pairing is
\[
e_i\cdot(-2W)-0\cdot Q=-2W_i.
\]

Preservation of the two-form therefore gives
\[
0=-2\langle Z,Y_i\rangle-2W_i,
\]
and hence
\[
\boxed{W_i=-\langle Z,Y_i\rangle.}
\]

The sign and factor of two are correct.

As a separate check of the apparatus, transformation into the store frame maps \((1,0)\) to \((\cos\theta,\sin\theta)\). Stretching and rotating back gives
\[
\begin{aligned}
z'&=2\cos^2\theta+\tfrac12\sin^2\theta,\\
y'&=-\tfrac32\sin\theta\cos\theta.
\end{aligned}
\]

At zero angle, the conjugate derivative is \(-3/2\). Attenuation before the pulse divides the incident position by two, giving \(-3/4\) in \(X\). Attenuation afterward multiplies the conjugate by two, giving \(-3\) in \(Y\).

These values agree with both phase-response tables and `engine.pair_pulse()`.

The rotating-frame calculation in Appendix B also has the correct sign. The extra term from \(\Phi_{-\theta}\) is \(-d\theta\wedge d\mathcal E\), which cancels the contribution from \(d\theta\wedge dJ_{\rm tot}\).

The work theorem is a valid consequence of its canonical and radial hypotheses. The radial debit hypothesis is strong, but Appendix B supplies a noncircular realization through conservation of \(J_{\rm tot}\).

### 4.3 Independent calculation of the history family

The base word costs
\[
C_{\varnothing}=3\left(\frac34\right)+2(3)=\frac{33}{4}.
\]

At the leading digit \(j\), the four initial loops cost
\[
3j+\frac34(4-j)=3+\frac94j.
\]

The descent costs zero on the right, the nested history costs \(C_s/4\), and the ascent costs \(3/2\). Thus
\[
C_{js}=\frac92+\frac94j+\frac14C_s.
\]

Assume the formula at depth \(n-1\), with \(M=4^n\) and suffix value \(a\):
\[
C_s=6+\frac{36}{M}\left(a+\frac14\right).
\]

Substitution gives
\[
\begin{aligned}
C_{js}
&=6+\frac94j+\frac9M\left(a+\frac14\right)\\
&=6+\frac9M\left(m+\frac14\right),
\end{aligned}
\]
because \(m=jM/4+a\).

Adding the complementary history gives
\[
\begin{aligned}
C_m+C_{M-1-k}
&=12+\frac9M\left(M+m-k-\frac12\right)\\
&=21+\frac9M\left(m-k-\frac12\right).
\end{aligned}
\]

The nearest yes and no cases lie respectively \(9/(2M)\) below and above 21. The open uncertainty interval is correct for both completion conventions.

At depth two,
\[
C_6=\frac{609}{64},\qquad
21-C_6=\frac{735}{64}.
\]
The two relevant test costs are
\[
C_{10}=\frac{753}{64},\qquad C_9=\frac{717}{64}.
\]
Both distances are \(18/64=9/32\), exactly as displayed.

For the echo, the map of \(H_ms\) is
\[
(a,b,c,d)\mapsto(d/\lambda,c,b,\lambda a).
\]
Its square is the identity. With dark outer ports the echoes cost exactly \(2C_m\). Density and the threshold comparison follow directly.

The finite precision bound also holds. If \(M\) ordered costs span \(S\), at least one adjacent gap is at most \(S/(M-1)\). Robust distinguishability with open uncertainty radius \(\epsilon\) requires every gap to be at least \(2\epsilon\). Consequently
\[
\epsilon\le\frac{S}{2(M-1)}.
\]
The constructed family attains the advertised \(9/(2M)\).

### 4.4 Independent check of the phase-meter threshold

The meter coefficient follows from
\[
4\cos^2\theta+\frac14\sin^2\theta
=\frac{17}{8}+\frac{15}{8}\cos2\theta.
\]

For two candidate supplies separated by \(\Delta\ge d\), the proposed slope \(t=q_*/\Delta\) produces nominal phase separation \(q_*\). Each phase has uncertainty at most \(\rho q_*+b\).

After centering at \(-\pi/4\), the doubled phase offsets of the upper candidate lie between
\[
(1-2\rho)q_*-2b
\quad\text{and}\quad
(1+2\rho)q_*+2b.
\]
When the claimed margin is positive, these are \(w\) and \(2q_*-w\). Since \(q_*\le\pi/2\), the minimum sine on that interval is \(\sin w\).

Thus the guaranteed distance from the middle reading is exactly the claimed sufficient margin
\[
\frac{15}{8}\sin w.
\]

For necessity, reduce the closest pair's phase difference modulo \(\pi\) to \(x\), with \(|x|\le q_*\). The proposed supply perturbations are admissible because \(|x|/t\le d\). They reduce the difference to \((1-2\rho)x\). The remaining phase uncertainties can reduce its magnitude to at most \(w\).

The cosine subtraction identity gives
\[
|P(\theta)-P(\theta')|
\le\frac{15}{4}\sin w.
\]

Closed readout-error intervals overlap exactly when half this separation is allowed. The common-answer construction defeats arbitrary adaptive procedures, including real-valued readings.

The strict inequality in Theorem 8 is therefore correct. The factors of two in both error contributions are necessary.

### 4.5 The long-pulse asymptotic withstands rederivation

With \(j\) right pulses remaining, the minimum nominal energy committed to the final floor is
\[
\frac{3u}{4}+\frac{3u}{16}+\cdots+\frac{3u}{4^j}
=u(1-4^{-j}).
\]

At the low boundary the actual deficit cannot exceed
\[
D-u(1-4^{-j}).
\]

Since each actual right charge is no greater than its nominal counterpart, multiplying the actual-to-ideal intensity ratios gives
\[
H\le\sum_{j=0}^{N-1}L(D-u+u4^{-j}).
\]

Put \(d=D-u>0\). For small \(D\), the derivative bound gives
\[
H\le NL(d)+u\sum_{j\ge0}4^{-j}
=NL(d)+\frac43u.
\]

The manuscript's weaker remainder \(2D\) is valid. Taking the weaker floor \(u=D\) also proves impossibility for \(u\ge D\) once \(D\) is sufficiently small.

For sufficiency, let \(l=L(d)\), \(t=l\). Then
\[
0\le1-\frac{L(d-3l)}l
\le3\sup_{[0,d]}L'\longrightarrow0.
\]
The proposed visit count therefore satisfies \(Jl\to H\).

The choice \(y\asymp l^2\) makes the total nominal probe bill \(3yJ=O(l)\), and the number of preparatory and lifting pulses is \(O(\log(1/l))\). Multiplication by \(l\) makes that overhead vanish.

I checked the critical preparatory operation \(rprqr\). It transforms the nominal pair \((y,1)\) into \((1,y)\) and draws \(3/4\). If its terminal deficit is less than \(d\), its loss is at most \(l\), its withdrawal is at least \(3/4-l\), and every earlier right operation was funded. These are the steps needed to control savings from underfunded earlier operations.

The proof of Theorem 13 holds.

For the flat law,
\[
L(\beta)\sim(\log4)\exp\left(1-\frac1{2\beta}\right).
\]
Taking \(\beta=1/M\) and \(H=\log2\) yields
\[
N_*\sim
\frac{\log2}{\log4}\exp(M/2-1)
=\frac{\exp(M/2)}{2\mathrm e}.
\]

The numerical factor is correct. The dependence on the unusually flat response is indispensable.

### 4.6 The optimal contrast proof contains the necessary savings correction

Appendix I is the strongest and most technically demanding part of the manuscript.

I checked the following steps individually.

1. The omitted pulses contribute \(o(1)\) even without a prescribed pulse budget, using \(3yN\le V\) and the exponential ratio \(L(3\beta/4)/L(\beta)\).
2. The marked-signal argument correctly excludes two different active signals. The bounds \(\beta/6+5\beta/4<3\beta/2\) and \(3\beta/2+\beta/6<2\beta\) provide the necessary strict inequality.
3. An active signal with accumulated loss \(x_i\) saves at least \(3y(1-e^{-x_i})\) on the next nominal withdrawal. Ignoring the additional saving from that pulse's own loss weakens the upper bound in the permissible direction.
4. From (55),
   \[
   w_{i+1}-w_i\ge c\bigl(g(x_{i+1})-g(x_i)\bigr),
   \]
   so \(w_i-cg(x_i)\) is nondecreasing. The direction of the resulting bound \(w_i\le v+cg(x_i)\) is correct.
5. Direct integration reproduces (56). Combining
   \[
   z-v\tau\le-\log w_J+E_0
   \]
   with
   \[
   (v+c)\tau=z+\log w_J-\log v
   \]
   gives exactly
   \[
   \log v+c\tau\le E_0.
   \]
6. Substituting \(v=\exp(E_0-c\tau)\) into the inverse integral produces the stated \(F(ce^{-E_0},\tau e^{E_0})\). Both rescaling factors are correct.
7. The constructive lower bound preserves the rate inequality through the concavity estimate for \(g\). The choice of \(c_0\) supplies the required slack.
8. Differentiating \(G(a,k)\) gives the stated \(f_a(k)\). On \(1\le k\le2+a\), the derivative bound \(f'_a(k)\ge1-ke^{-k}>0\) is valid.

The unrestricted maximum really is finite for fixed positive \(a\). The theorem's positive-margin formulation handles the discretization issue correctly.

### 4.7 Other checks

- **Appendix A.** The Hermitian matrix in (25), its complex conjugations, determinant cancellation, principal-minor sum and Gram determinant identity all check out. The six-preparation polarization formulas have the correct imaginary signs.
- **Appendix C.** The ceiling counts are correct under strict completion. For example, at \(k=3\), the counts are
  \[
  \left\lceil\frac{1280}{3}\right\rceil=427,\quad
  \left\lceil\frac{1088}{3}\right\rceil=363,\quad
  \left\lceil\frac{512}{3}\right\rceil=171.
  \]
  The gain bracket and full-information equivalence follow.
- **Appendix D.** The outer-refund argument, invariant intensity product, pressure inequalities, alternating-port recurrence and routed-block gross increases agree with the supplied algebra. The numerical constant \(600\cdot48\cdot84=2{,}419{,}200<1600^2\) is correct.
- **Appendix F.** The three intermediate-floor conclusions follow from the exponential upper estimate and the specified choices of reserve. The summation producing the \((N+1)/2\) coefficient is correct.
- **Appendix H.** The invariant \(I_AI_BI_C=\eta4^N\) gives the claimed necessary darkness scaling. Tracking \(m=v+I_D\) correctly accounts for the right-side refund in the sufficient construction.
- **Numerical consistency.** The two numbered tables, displayed history costs, worked comparisons, phase slopes, detector ceiling, and quoted critical coefficient agree across the supplied manuscript, extracted PDF text and stored numerical outputs. The conversion \(2(1.053751695)/3=0.702501130\) is exact at the displayed precision.
- **Attribution and presentation.** The supplied bibliography acknowledges relevant sequential-machine, storage, energy-language, pumping and phase-estimation precedents. I found no clear instance of a standard result falsely claimed as original. All manuscript citation keys have corresponding bibliography entries. I found no Lean or proof-assistant references, AI-generation remnants or unrelated internal development instructions in the paper.

## 5. Confidence

These probabilities express my assessment of the statements under their declared conditions. For the assumptions, the score concerns explicit specification and mathematical consistency. For the physical identification, it concerns the proposed correspondence conditional on realizing and calibrating the apparatus.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Local-store assumptions are consistently specified | 99.9% | Explicit ledger and Hamiltonian realization with a separately admitted schedule. |
| 2. Same signal map, different local continuation and pooled control | 99.99% | Direct composition, energy accounting and elementary induction. |
| 3. Calibration and extreme-work identities | 99.8% | Independent functional-equation and Hermitian-form checks. |
| 4. Continuation order and binary identification | 99.9% | Telescoping increments and normalized counting establish both directions. |
| 5. Canonical work-response identity | 99.9% | Direct symplectic pairing reproduces the sign and normalization. |
| 6. History constructions and supply precision | 99.9% | Independent recurrence, complementary-cost and interval-packing calculations. |
| 7. Exact phase-meter threshold | 99.8% | Matching constructive and adversarial arguments, including equality. |
| 8. Stray-light envelope | 98% | The upper and lower arguments are coherent, with several interacting routing estimates. |
| 9. Minimum visible-pulse asymptotic | 99% | Independent examination of the necessary bound, preparation and attainable rate. |
| 10. Intermediate-floor and optimal-contrast bounds | 96% | The extended savings argument checks out, with residual uncertainty from its length and uniform-limit reasoning. |
| 11. Long-test darkness scaling | 98% | Correct invariant and controlled-refund construction. |
| 12. Conditional experimental identification | 90% | Mechanically coherent and experimentally distinguishable in principle. Actual implementation and exclusion of additional physical state remain untested. |

**Whole-work confidence: 94%.**

This is my probability that the principal conditional mathematical conclusions survive independent detailed verification without a change to their substantive statements. It excludes the incorrect companion-function description identified above, unrestricted reuse of the numerical interfaces and any assertion of demonstrated laboratory performance.

## 6. What would change my mind

### Toward stronger acceptance

- An independently executed reproduction using the archived source tree, with independently verified interval enclosures for the critical coefficient and large integer counts.
- Correction of the `ceiling()` contract and explicit refusal of unsupported response laws.
- An independent finite implementation of the contrast bound that accounts for savings and verifies convergence under controlled refinement.
- Experimental measurements of the individual store debits, funded gain, cutoff behavior and conjugate responses, followed by randomized fourth-pulse comparisons.
- Successful fresh-store and pooled-store controls, with measured switching, phase-reference and detector uncertainties.

These would increase confidence in the computational and physical claims. The main mathematical conclusions already have substantial support.

### Toward rejection

- A valid sequence satisfying the exact hypotheses of Theorem 13 with asymptotically smaller pulse cost, or a fixed-contrast sequence with \(u\ge D\) for arbitrarily small \(D\).
- A valid interleaving that defeats the single-active-signal argument or violates the finite savings bound (58).
- A robust common-map history family exceeding the asymptotic stray-light envelope under Appendix D's precise funding rules.
- A canonical counterexample satisfying all the radial and angle hypotheses of Theorem 4 while violating the work identity.
- Independently reproduced discrepancies in the published numerical tables or failure of certified intervals to contain their claimed mathematical quantities.

For the proposed physical mechanism, persistence of the separation with a genuinely fresh right store or a memory-free pooled supply would undermine the proposed explanation. Such a result would leave the conditional algebra intact.

## 7. Not checked

I read the supplied manifest, manuscript, extracted PDF text, README, reproduction driver, calculation modules, test modules, text-comparison script, recorded test outputs, both JSON files and checksum listing. My review was restricted to these inline sources.

I could not independently verify the following.

- **Execution and archive integrity.** No interpreter or filesystem was available. The reported 135 calculation passes, 67 detected mutations and 28 solver-test passes are supplied records. Verifying them requires an executable copy of the original directory tree.
- **Complete checksum verification.** The overlapping digest strings appear consistent between the two listings. I did not recompute file hashes. `LICENSE`, `requirements.txt` and `model/__init__.py` appear in `SHA256SUMS` without corresponding inline source entries.
- **Numerical certification at full precision.** I inspected the interval algorithms and checked selected calculations. I did not independently reproduce every bisection, every plotted coordinate, the largest certified integer or every fixture entry.
- **PDF rendering and compilation.** The extracted text broadly agrees with the TeX source. The original PDF binary, optional style package and a TeX engine would be needed to verify typesetting and standalone compilation.
- **External references and priority.** The referenced works were unavailable. I could not verify their contents, publication metadata, external links or whether earlier literature contains equivalent theorems. No list of forbidden brand strings was supplied.
- **Physical performance.** No experimental data, construction specifications, measured uncertainty distributions or independent apparatus calibrations were supplied. The proposed experiment remains a prediction of the declared model.
