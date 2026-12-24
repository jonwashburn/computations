# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes substantial mathematical results about distinguishability, energy accounting, phase response and the resources required for specified observations in an explicitly constructed classical model. I found no fatal error in the principal mathematical theorems, including the optimal-contrast argument in Appendix I. The physical interpretation remains conditional on the stipulated stores, couplings, preparations and controls, with no experimental evidence supplied. The most important problem is that the companion's floating-point implementation can produce an ostensibly funded comparison whose exact energy requirement exceeds the available supply. The verification package also contains incorrect numerical coverage claims and a reproducibility defect. I would accept the mathematical results within their stated model and withhold acceptance of the computational package as a reliable general-purpose verification implementation.

## 2. Claims

I read all sixteen files listed in `MANIFEST.txt`, including the extracted PDF, both JSON files, the verification programs and the three recorded test reports. The classifications below distinguish mathematical results from their proposed physical interpretation and computational implementation.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Separate stores pay for their respective exchanges, swaps are passive and the controller carries no usable information about past order into a later test. | ASSUMED | §§1.1–1.2, Appendix B.3 | Explicitly admitted. The locality of payment and the restrictions on the controller carry much of the physical conclusion. Conservation alone does not imply them. |
| 2 | Equal ideal signal maps can leave distinguishable supplies. Pooling removes this distinction when the pool and signals constitute the full relevant state. | PROVED | §§1–4, Proposition 3 | For the specified letters, dark outer ports, lit seed, linear energy, independent funded stores and the stated drive, the calculations and endpoint proof hold. The pooled conclusion is a valid induction assuming identical initial resources, completed histories, conservation and a deterministic response depending only on the stated state and next letter. |
| 3 | Threshold widths characterize linear intensity energy, and matched pair transformations satisfy an extreme-work identity. | PROVED | Theorems 1 and 10, Appendix A.1 | Theorem 1 requires additive individual energies, strictly increasing \(h\), \(h(0)=0\), equal positive inner intensities, dark outer ports and the width identity for every \(g>1,x>0\). Theorem 10 requires complex two-by-two pair matrices, matching on the entire input space, unit total intensity and \(|\det P|=1\). Both proofs hold. The six-preparation residual has the broader domain explicitly stated in A.1. |
| 4 | Remaining right supply completely orders forward continuation sets, and unlimited binary queries identify precisely the accessible normalized energy increments. | PROVED | Theorems 2 and 11, Appendix C | Fixed lit inner inputs, dark outer inputs, forward \(p,q,r\), room for all deposits, strictly increasing energy law, fixed gain \(g>1\), positive supplies and a common completion convention are essential. Identification additionally uses equal initial intensities, reproducible preparations and unbounded query lengths. No continuity assumption on \(h\) is missing. |
| 5 | In the canonical realization, the returned conjugate response determines the work and, for the specified linear contacts, its entire quadratic form. | PROVED | Theorem 4, Corollary 5, Appendix B | Requires a differentiable canonical operation on a funded neighborhood, the stated symplectic normalization, zero reference conjugates, radial scaling, quadratic action debit, unchanged reference angles and unit outgoing angle derivative. The corollary additionally requires aligned, invertible linear position maps with inverse-transpose conjugate maps and a common final \(F\). These are substantial restrictions. They do not assume the work-response identity itself. |
| 6 | The model's action debit and phase response are independently measurable physical work. | IDENTIFIED | §§5, 8, 10, Appendix B | Supported by the explicitly normalized oscillator Hamiltonian and the proposed calibration. Physical validation requires independent measurements of action changes, conjugate slopes and returned signals. No such observations are supplied. |
| 7 | A fixed resource range supports \(4^n\) histories with a common map, including identity-map versions, with optimal worst-case supply precision of order \(1/M\). | PROVED | Theorems 6 and 7, §6.3 | Integer \(n\ge0\), gain four, linear energy, unit lit seed, dark outer ports, sufficient left capacity and the stated supplies. Identity histories additionally use \(s\). The precision bound requires \(M>1\), a fixed cost span, common returned signals and subsequent observations depending on history only through remaining right supply. The open-interval endpoint qualification is correct. |
| 8 | The phase meter has an exact adversarial error threshold, with optimal binary reading of the equally spaced families. | PROVED | Theorem 8, Corollary 9 | Requires a known finite list of distinct supplies, reproducibility, common returned signal and reference phase, arbitrary offset, bounded nonnegative slope, closed trial-dependent error bounds, \(0\le\rho\le1/2\) and \(v_{M-1}-\rho d>3\). The corollary uses the equally spaced \(4^n\) families, \(n\ge1\), and the full slope cap. Necessity and sufficiency both hold. |
| 9 | The optimal stray-light tolerance has the stated gain-dependent envelope and scales as \(M^{-3/2}\) for identity histories and tests. | PROVED | Theorem 12, Appendix D | Requires \(M=4^n,n\ge6\), four allowed letters, linear energy, initial supplies \((5,21)\), unit inner inputs, independent outer intensities in the uncertainty box, common ideal history map, final gain cap \(F\ge1\), and unconditional pair-separating finite tests without intermediate observations. The upper and constructive lower bounds check out. |
| 10 | A fixed visible contrast is possible exactly for \(u<D\) at sufficiently small gaps, with \(N_*L(D-u)\to H\). | PROVED | Theorem 13, Lemma 14, Appendices E–F.1 | Returned seed, dark outer ports, forward letters, unrestricted left deposits, fixed \(H>0\), bounded \(V\ge1\), \(u=4^{-n}\), and one word working on both supply ranges including their boundaries. The response must satisfy (40), with gain in \([1,4]\), actual-energy charging and the stipulated nondecreasing \(C^1\) loss law. The mathematical construction works in exact arithmetic. Its implementation has the P0 defects below. |
| 11 | The intermediate-intensity restriction, optimal contrast curve and long-test outer darkness have the stated asymptotics. | PROVED | Theorems 15–17, Appendices F–I | Smooth response (9), \(D=2\beta,\ u=\beta=4^{-n}\), fixed \(H>0\), bounded \(V\ge1\). Theorems 15–16 constrain ideal intermediate intensities. Theorem 16 requires rounded \(y\), scaled \(\alpha\) in a compact positive interval and fixed \(0<T\le\infty\), with a positive decision margin. Theorem 17 instead uses both smooth local drives, left supply five, independent outer inputs in \([0,\eta]\), \(0<\eta\le1\), and no intermediate floor. The proofs support these specific regimes. |
| 12 | The companion implements and reliably verifies the stated finite calculations throughout its advertised numerical range. | ARGUED | Calculations, `README.md`, `engine.py`, `reproduce.py`, test reports | False in this breadth. Exact seed calculations and the interval curve evaluation are credible. The long-test construction, pulse-count bounds, exact-input interface and reproduction procedure require correction. |

## 3. Problems

### P0 — The long-test generator can violate the high-supply funding requirement

**Files and location:** `engine.py`, `long_test`; `main.tex`, Appendix E.3, equations (44)–(45); `README.md`, Range and precision.

The proof reserves an additional amount \(t=L(D-u)\) before generating the initial withdrawal sequence. The code computes

```python
target = V - u - 0.75 - t
```

in binary floating point. The reserve can disappear completely even when `long_test` accepts the input.

There is a counterexample within the manuscript's own history-reading regime. Choose \(n=4\), \(M=256\), \(k=0\), \(H=\log 2\). Appendix F.1 gives

\[
u=\frac1{256},\qquad D=\frac2{256},\qquad
V=15-\frac{23}{1024}.
\]

Then \(t=L(1/256)\) is approximately \(9.7\times10^{-56}\). It easily passes the code's \(10^{-100}\) rejection threshold. Nevertheless, floating-point subtraction produces exactly

\[
T_0=V-u-\frac34=\frac{14565}{1024}.
\]

The greedy refinement spends exactly \(T_0\) in its first five scales, with repetition counts \(18,3,3,1,3\). The later scales spend zero.

The rest of the generated word costs \(3/4+3yJ+u-y\). Its exact total is therefore

\[
V+(3J-1)y>V.
\]

The high run fails the definition of a test at its required boundary. This is a mathematical counterexample to the implementation's funding guarantee, independent of the accuracy of the differential-equation solver.

The manuscript says, “The total ideal cost is at most \(T+3/4+t+u=V\).” That statement is sound for the mathematical construction. The code has lost the term that makes it true.

**Fix:** Construct the withdrawal target and the discrete spending plan using exact rational arithmetic with a conservatively enclosed reserve. Verify the resulting complete word's ideal bill analytically from its compressed stages before returning it. Add the example above as a regression test.

### P0 — The pulse-count routine can return the wrong integer lower bound

**Files and location:** `engine.py`, `pulse_floor`, `loss_ceiling`; `README.md`, Range and precision; `checks.py`, `visible`.

The docstring describes `pulse_floor` as the “Least N that the ceiling does not exclude.” Ordinary floating-point arithmetic cannot enforce that statement at the count scales accepted by the function.

An exact counterexample uses the quadratic response with coefficient one,

\[
u=2^{-30}=4^{-15},\qquad D=2u,\qquad H=1.
\]

All arguments encountered in the ceiling are inside the quadratic part of the response. The exact sum in (42) is

\[
S_N=2^{-60}\left[
N+\frac83(1-4^{-N})+\frac{16}{15}(1-16^{-N})
\right].
\]

Consequently the first integer satisfying \(S_N\ge1\) is \(2^{60}-3\).

The code accumulates approximately \(203.7333\cdot2^{-60}\) in `head`. In binary64, subtracting that quantity from one rounds to \(1-2^{-52}\). Division by \(2^{-60}\), followed by addition of 200, rounds the result to \(2^{60}\). The returned integer is three too large.

This incorrectly excludes three counts on the asserted basis of (42). It does not establish that an actual test exists at any of those counts.

`loss_ceiling` also replaces a positive remainder by a constant tail after 200 terms. For \(u=D\), the infinite remainder is mathematically positive, even if negligible at ordinary display precision.

**Fix:** Use directed enclosures for the ceiling and its tail, followed by integer search. Alternatively, publish approximate count estimates with explicit error intervals and remove claims of exact integer exclusion outside the certified range.

### P0 — A supplied large count does not reproduce the mathematical construction exactly

**Files and location:** `fixtures.json`, `long_tests.bounds`, final row; `fixtures.py`, `long_tests`; `engine.py`, `long_test`.

For \(D=0.072265625,\ u=0.0625\), the recorded constructed count is

\[
3\,103\,857\,050\,182\,825\,279\,616.
\]

Here \(d=D-u=5/512\), so the exact leading quotient in the construction is

\[
\frac{H}{L(d)}
=\frac{1+\exp(62976/1255)}2.
\]

It is approximately \(3.103857050182814\times10^{21}\). A conservative upper bound is \(3.103857050182818\times10^{21}\), obtainable by bounding the exponential's positive Taylor series and its remainder. Replacing \(d\) by \(d-3L(d)\) increases this quotient by fewer than 16,000. The refinement and final raising stages add fewer than 301 pulses.

The recorded integer therefore exceeds the exact count prescribed by (44) and its surrounding construction by millions of pulses. The relative discrepancy is tiny. The presentation as a precise integer is unjustified.

The README acknowledges double precision, but the JSON values and the accompanying description of computed constructions do not distinguish reliable significant digits from unreliable integer digits.

**Fix:** Compute these counts with certified precision or report them as approximate scientific-notation values with error bounds. Keep exact counts only where their integer rounding is certified.

### P0 — Integer signal inputs silently defeat the exact-arithmetic interface

**Files and location:** `engine.py`, `step` and `run`; `README.md`, Range and precision.

The README says, “Signals, supplies, costs, routing outcomes and stray light limits are exact fractions.” That is true for the principal calculations using `Fraction` signal tuples. It fails for ordinary integer signal tuples accepted by the same interface.

Consider

```python
E.run("q", sig=(0, 1, 1, 1),
      right=Fr(9, 4) - Fr(1, 2**60))
```

The exact right withdrawal is \(9/4\). Ordinary completion must fail.

In `step`, the expression `3 * d / 4` evaluates to a float when `d` is an integer. Adding it to the fractional intermediate balance rounds away the deficit \(2^{-60}\). The computed balance becomes zero, and ordinary completion succeeds.

**Fix:** Normalize all signal and balance inputs to exact fractions at the public exact-run boundary, or reject unsupported types explicitly. Test integer tuples near both completion boundaries.

### P0 — The reported solver coverage is numerically incorrect

**Files and location:** `checks.py`, `solver`; `TESTS.txt`, SOLVER.

The report states that the default solver was checked “on 41 inputs up to intensity 1e6.”

The loops contain seven supplies and six intensities, giving 42 combinations. Five satisfy the early skip condition \(3u\le v\):

- \(v=0.4,\ u=0.01\)
- \(v=1,\ u=0.01,0.3\)
- \(v=2.9,\ u=0.01,0.3\)

The actual number checked is **37**.

This is a coverage-count mismatch. It does not show that any of the 37 numerical solutions is wrong.

**Fix:** Increment a counter after the skip condition, assert the expected count and generate the report from that counter.

### P1 — The documented reproduction command can fail its own integrity check

**Files and location:** `README.md`, Run it; `reproduce.py`, `main` and `sums`.

The documented command creates `fresh` relative to the working directory. When run from the package root, the output directory lies inside the tree later scanned by `sums()`.

That function flags every unlisted file except specified cache, Git and checksum files. The newly generated output files therefore become integrity failures under a normal checksum list for the original package.

Moreover, `SHA256SUMS` is required by the program and is absent from the supplied manifest. The inline materials do not establish that the downloadable package contains the necessary file or directory structure.

**Fix:** Exclude the newly created output directory from the integrity scan, perform the integrity check before writing outputs, or place generated outputs outside the source tree. Supply the checksum list with the verification materials.

### P1 — The solver's purported rigorous brackets are uncertified

**Files and location:** `engine.py`, `pulse_bracket`; `checks.py`, `solver`; `test_engine.py`, `pulse_lies_between_two_sided_sums`.

The monotone integral argument for two-sided sums is mathematically valid. The implementation uses ordinary floating-point evaluations and sums, with an additional \(10^{-12}\) allowance in the lower-bound stopping criterion.

In particular, a sufficiently small positive loss can disappear in `K - law(...)`. The procedure can then report the ideal log gain as its lower endpoint despite the mathematical solution falling strictly short of full gain.

The description “rigorous two sided sums” overstates the numerical guarantee. The interval machinery in `curve.py` is absent here.

**Fix:** Use outward-rounded evaluations and accumulated bounds, including a justified treatment of the cutoff. Otherwise describe the procedure as an independent numerical comparison.

### P1 — The output comparator tolerates changes in integer counts

**Files and location:** `reproduce.py`, `same`.

The relative tolerance of \(10^{-6}\) applies to integers as well as floating-point values. Thus an integer pulse count of 1,479,146 and one of 1,479,147 compare equal. At the largest recorded scales the accepted absolute discrepancy is enormous.

This weakens the claimed comparison of freshly generated outputs with the archived outputs.

**Fix:** Require exact equality for integers and fraction strings. Apply explicitly justified tolerances only to floating-point fields.

### P1 — The abstract omits important restrictions on observable contrast

**Files and location:** `main.tex`, abstract, §9 and Appendix E.1; corresponding `pdf_text`.

The abstract says:

> “Asking instead that the product of the final signals fall by a fixed factor, with a floor on the ideal output, demands many more pulses.”

The formal requirement is:

> “the final intensity product is at most \(e^{-H}\) times its ideal value.”

It concerns the two inner intensities, one fixed forward word, a high-supply funding requirement, a low-supply contrast requirement and specified operating ranges. The abstract's wording could denote the product of complex signals or all four signals, the latter being identically zero at the seed.

The abstract also leaves the impression that the pulse-count conclusion extends to arbitrary observational procedures. The proof concerns the precisely defined test class.

**Fix:** State that the result concerns the product of the two inner intensities under a single fixed sequence of the three original exchanges, with a specified supply gap and ideal-intensity floor.

### P1 — Verification coverage is narrower than some descriptions suggest

**Files and location:** `main.tex`, Calculations; `checks.py`, `histories`, `stray`, `visible`, `optimum`; `check_paper.py`; `test_mutations.py`.

Several distinctions matter:

- The gain-error search examines diagonal and adjacent comparisons. The reported “first answer” requires either an exhaustive search or an argument excluding earlier changes elsewhere.
- The routed construction of Theorem 12 is sampled at depth six, with two splits and four random cuts per split. The comment says “all three splits.”
- The numerical check associated with Theorem 17 uses the quadratic response in place of the theorem's smooth response. This substitution is disclosed in the code and test report.
- The rescaled probe calculation chooses its step independently of \(L(\beta)\). It is a useful consistency check, with a narrower interpretation than direct simulation of the theorem.
- Many manuscript comparisons are literal-string checks. The mutation tests also count selected exceptions as detections.

The recorded 64 detections establish coverage of those deliberately chosen changes. They provide limited evidence about omitted hypotheses, incorrect derivations or numerical stability.

**Fix:** Publish a coverage table distinguishing exhaustive enumeration, sampled checks, formula evaluation, approximate simulation, certified enclosure and textual comparison. Add boundary tests for the numerical failures above.

### P2 — The fixed-gain calibration conclusion is overstated

**Location:** `main.tex`, §2, following Theorem 1.

The text says:

> “A device with one fixed gain therefore needs the mixer in (i) for this calibration.”

The counterexample establishes that a single fixed gain does not identify linearity through the width test alone. It does not establish that the particular mixer is the only possible independent calibration.

**Fix:** Say that an additional calibration is required to establish linearity, and that mixer conservation supplies one.

### P2 — Provenance labels and report locations need tightening

**Files and location:** `main.tex`, Appendix G.1; `checks.py`, `price`; `TESTS.txt`, PRICE.

The `[Calculated]` label immediately preceding the asymptotic conclusion about the critical intensity can be read as labeling the existence and impossibility statements. Those statements are consequences of the theorem. The decimal coefficients are calculated.

The inverse-pulse and lit-outer-port examples are attributed to Section 4 in the recorded calculations, although they appear in Section 3. The logarithmically periodic counterexample appears in Section 2.

**Fix:** Attach calculation labels directly to the numerical coefficients, mark derived bounds consistently, and correct the check locations.

### P2 — The phase-response terminology could be more precise

**Location:** `main.tex`, abstract and §§5.1–5.2.

The work is the negative inner product with the returned position vector. A normalized scalar projection would include division by \(\|Z\|\).

**Fix:** Use “negative inner product with the returned positions” in the abstract. Equation (11) itself is correct.

## 4. What is solid

### 4.1 Independent recalculation of the opening experiment and calibration

Using intensities at the two inner ports,

| Stage | \(X=prq\) | \(Y=qrp\) |
|---|---|---|
| Initial | \((1,1)\) | \((1,1)\) |
| First exchange | \((1/4,1)\) | \((1,4)\) |
| Second exchange | \((1,1/4)\) | \((4,1)\) |
| Third exchange | \((1,1)\) | \((1,1)\) |

For \(X\), the left deposit and right withdrawal are both \(3/4\). For \(Y\), both are \(3\). Starting from five units per store gives

\[
X:\ (23/4,17/4),\qquad Y:\ (8,2).
\]

The next right pulse costs three. The two initial right-supply thresholds are

\[
T_X=3/4+3=15/4,\qquad T_Y=3+3=6.
\]

Their separation divided by initial inner energy is

\[
\frac{6-15/4}{2}=\frac98
=\frac{4+1/4}{2}-1.
\]

Ordinary completion separates the histories on \([15/4,6)\), and strict completion on \((15/4,6]\).

For the smooth drive, the fourth pulse after \(Y\) can deliver at most \(2+1/2\) additional units. Its output is therefore at most \(7/2\). The recorded numerical result \(3.37428\) respects this bound.

Every sign, factor and endpoint in this calculation holds. The opening paths in both JSON files agree.

For Theorem 1, the two mixer preparations establish additivity on nonnegative arguments. Strict monotonicity is sufficient for the rational-squeeze extension. Conversely, the width identity yields

\[
\frac{h(t)}t-\frac{h(x)}x
=\frac{xh(x)}{t^2}-\frac{h(x^2/t)}t.
\]

Both terms on the right tend to zero by monotonicity. The limit therefore makes \(h(x)/x\) independent of \(x\). No unstated differentiability or continuity at zero is required.

### 4.2 Independent rederivation of the phase-work identity

Let \(A\) be the variation of starting angle \(i\), and let \(B\) be the radial variation of the initial signal. At the input their symplectic pairing is zero.

At the output, write the variations in position, conjugate, angle and action order:

\[
A'=(Z_\theta,Y_i,e_i,I_\theta),\qquad
B'=(Z,0,0,-2W).
\]

The signal part is

\[
2\bigl(\langle Z_\theta,0\rangle-\langle Z,Y_i\rangle\bigr)
=-2\langle Z,Y_i\rangle.
\]

The store part is

\[
e_i\cdot(-2W)-0\cdot I_\theta=-2W_i.
\]

Canonical preservation gives

\[
0=-2\langle Z,Y_i\rangle-2W_i,
\]

hence

\[
W_i=-\langle Z,Y_i\rangle.
\]

The minus sign and factor of two are correct.

Independently, applying the stated rotations and stretch to \((1,0)\) gives

\[
A(\theta)=2\cos^2\theta+\tfrac12\sin^2\theta,\qquad
B(\theta)=-\tfrac32\sin\theta\cos\theta.
\]

Thus \(B'(0)=-3/2\). Attenuation before amplification produces slope \(-3/4\), while the inverse-transpose action on the conjugate after amplification produces slope \(-3\). The table in §5.1 agrees.

The canonical-coordinate change in Appendix B also has the correct cancellation of the two \(d\theta\wedge d\mathcal E\) terms. The factor \(1/2\) in the position equations follows from the chosen symplectic form.

### 4.3 Independent rederivation of the history construction

At common inner intensity one, the leading digit costs

\[
3j+\frac34(4-j)=3+\frac94j.
\]

The descent costs zero at the right. The nested history costs \(C_s/4\), and lifting both inner signals costs \(3/2\). Therefore

\[
C_{js}=\frac92+\frac94j+\frac14C_s.
\]

The base cost is \(33/4\). Substitution gives

\[
C_m=6+\frac9M\left(m+\frac14\right).
\]

For the complementary test,

\[
\begin{aligned}
C_m+C_{M-1-k}
&=12+\frac9M\left(M+m-k-\frac12\right)\\
&=21+\frac9M\left(m-k-\frac12\right).
\end{aligned}
\]

The two nearest comparisons lie \(9/(2M)\) on opposite sides of the nominal supply.

At \(M=16,m=6\),

\[
C_6=\frac{609}{64},\quad C_{10}=\frac{753}{64},
\quad C_9=\frac{717}{64}.
\]

The two combined costs are \(21+9/32\) and \(21-9/32\), agreeing with the worked example and fixtures.

The outer swap makes \(H_ms\) an involution when applied twice. The right cost doubles at the dark seed. The resulting spacing \(18/M\) and endpoint limits establish density over increasing depth.

The packing argument is also correct for one accessible supply coordinate. \(M\) disjoint open intervals of radius \(\epsilon\) require a span of at least \(2\epsilon(M-1)\).

### 4.4 Continuations and inverse identification

The positive tick costs telescope:

\[
\sum_{j=0}^{N}\delta_j
=h(x)-h(x/g^{N+1})\le h(x).
\]

Hence \(\delta_j\to0\), including energy laws with a jump at zero. The selected number of repetitions satisfies

\[
v'<\left(\lfloor v'/\delta_j\rfloor+1\right)\delta_j
\le v'+\delta_j<v.
\]

This proves separation under either convention.

The ceiling-count argument in Appendix C correctly includes the successful zero-repetition query. I obtain all four rows of Table 1:

| \(k\) | \(\delta_k\) | \(N_0\) | \(N_X\) | \(N_Y\) |
|---|---:|---:|---:|---:|
| 0 | \(3/4\) | 7 | 6 | 3 |
| 1 | \(3/16\) | 27 | 23 | 11 |
| 2 | \(3/64\) | 107 | 91 | 43 |
| 3 | \(3/256\) | 427 | 363 | 171 |

The reduction from ordinary to strict answers is valid for the full infinite collection of queries. The manuscript correctly warns against treating it as a uniformly finite equality test.

### 4.5 The phase-meter threshold

The measured energy expands to

\[
4\cos^2\theta+\tfrac14\sin^2\theta
=\frac{17}{8}+\frac{15}{8}\cos2\theta.
\]

For the extreme pair chosen in the sufficiency proof, the nominal doubled offsets are \(\pm q_*\), with error at most \(2\rho q_*+2b\). When the claimed threshold is positive, the surviving angular interval gives the stated margin \((15/8)\sin w\).

For necessity, reducing the closest pair's difference modulo \(\pi\), applying the opposite allowed supply perturbations, and then applying opposite phase perturbations leaves a separation of at most \(w\). The cosine subtraction identity bounds the energy difference by \((15/4)\sin w\). At equality the two closed reporting intervals meet. The same report can be maintained through adaptive queries.

The strict detector inequality is therefore correct. The binary digit settings and their total slope also check out.

### 4.6 Extreme work differences and stray light

The Hermitian matrix in (25) has the correct conjugations. Its principal two-by-two minors sum to

\[
-(|b_0|^2+k^2)|\zeta|^2.
\]

Writing \(s=1+k\), the Gram determinant gives

\[
|b_0|^2+k^2=2\pi(P)s+1-|\det P|^2.
\]

Matching supplies \(s|\zeta|^2=|\gamma|^2\), including the zero-\(\gamma\) case. The claimed signed-extrema product follows. The polarization signs and residual in (27) also hold.

In Appendix D, the refund inequality follows from comparing the right store to the zero-stray history and the left store at the same nonzero stray intensity. The invariant \(abcd=1\), discrete powers of four and the selected small withdrawal justify the pressure estimate. The alternating construction doubles \(2x+y\) at each descent, giving the required \(O(\eta\sqrt M)\) gross outer exposure. The routed construction's letter counts and outer-increase formulas agree with the supplied word definitions.

These results concern exact funding under the specified uncertainty boxes. The power-law tolerance does not extend to the long smooth-drive comparison of Appendix H.

### 4.7 Visible contrast and the optimal curve

The reverse-energy lemma gives the geometric sum

\[
\frac{3u}{4}+\frac{3u}{16}+\cdots+
\frac{3u}{4^j}=u(1-4^{-j}).
\]

Consequently the low-run loss satisfies

\[
H\le\sum_{j=0}^{N-1}L(D-u+u4^{-j}).
\]

The \(C^1\) assumption and vanishing negative-side response imply \(L'(0)=0\). The excess above \(NL(D-u)\) is at most \(4u/3\) for sufficiently small gaps. The manuscript's \(2D\) estimate is valid.

For the construction, \(l=L(d)=o(d)\) and

\[
0\le1-\frac{L(d-3l)}{l}
\le3\sup_{[0,d]}L'\longrightarrow0.
\]

The exact spending plan reserves enough energy for the repetitions and final lift. Its additional \(O(\log(1/l))\) pulses are negligible on the leading scale. This establishes the claimed asymptotic despite the implementation defect.

For the specified smooth law,

\[
L(\beta)\sim (\log4)e\,e^{-1/(2\beta)}.
\]

Thus \(H=\log2,\ \beta=1/M\) gives

\[
N_*\sim\frac{e^{M/2}}{2e}.
\]

The coefficient is correct.

I also checked the central upper-bound step in Appendix I. The single-marked-signal argument excludes an interleaving advantage at leading order. Concavity gives the monotonicity of \(w_i-cg(x_i)\). The integral comparison produces

\[
(v+c)\tau=z+\log w_J-\log v.
\]

Combining it with \(z-v\tau\le-\log w_J+E_0\) yields

\[
\log v+c\tau\le E_0.
\]

Substituting the resulting upper value of \(v\) into the inverse integral gives exactly

\[
F(ce^{-E_0},\tau e^{E_0}).
\]

The attainment argument retains the correct \(\theta\) factors, the uniform small-deficit expansion and the direction of the integral inequality. The derivative in Appendix I.6 has the stated sign, and its root is unique on the stated interval.

Table 2, the critical coefficients and all listed solid-curve coordinates agree between `main.tex` and `results.json`. The interval evaluator implements outward enlargement and rejects unresolved signs and decimal-rounding boundaries.

The explicit margin in Theorem 16 is essential. The text correctly leaves the lower-order decision at equality open.

### 4.8 Attribution and presentation

The manuscript acknowledges relevant preceding work on sequential distinguishability, stored energy, pumping, amplifier response, scattering derivatives, quantitative languages and adaptive phase estimation. The elementary uses of the spectral theorem, monotonicity, symplectic preservation and binary-tree counting are recognizable standard arguments. I found no demonstrated instance of a standard result being falsely claimed as an original discovery.

All ten citation keys have corresponding bibliography entries. The PDF extraction contains the expected numbered references and theorem sequence. I found no Lean references, proof-assistant remnants, conspicuous AI instructions or unexplained software-development terminology in the mathematical exposition.

No forbidden-brand list was provided. The institutional and program names are visible and explicitly identified.

## 5. Confidence

The probabilities below concern the claims in Section 2 with their stated qualifications. For physical premises, confidence in their explicit status and internal consistency is distinct from empirical verification.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Separate-store model as an internally consistent premise | 0.999 | Explicit bookkeeping and a compatible Hamiltonian construction. |
| 2. Opening separation and pooled-state equivalence | 0.9999 | Direct composition, exact accounting and state induction. |
| 3. Calibration and extreme-work identities | 0.998 | Functional-equation and Hermitian-form calculations independently checked. |
| 4. Continuation ordering and inverse identification | 0.998 | Telescoping increments, exact integer counts and accessible-index argument hold. |
| 5. Canonical work-response identities | 0.999 | The symplectic pairing fixes the sign and normalization directly. |
| 6. Physical work identification within the specified calibrated realization | 0.97 | Coherent mechanics and testable predictions. No empirical confirmation of a particular apparatus. |
| 7. History construction and precision bound | 0.999 | Exact recursion, complementary sum, identity composition and interval packing. |
| 8. Exact phase-meter error threshold | 0.998 | Constructive separation and matching adversarial indistinguishability. |
| 9. Stray-light envelope | 0.98 | Both bound arguments survive detailed algebraic inspection. |
| 10. Visible-contrast pulse asymptotic | 0.993 | The lower bound and exact-arithmetic construction agree to leading order. |
| 11. Intermediate floors, optimal contrast and long-test darkness | 0.96 | The finite comparison argument, limiting curve and converse mechanisms check out. These are the most technically demanding proofs. |
| 12. Reliable verification throughout the advertised numerical range | 0.001 | Explicit counterexamples to the implemented funding and integer-count guarantees. |

**Work as a whole: 0.93.** This is my probability that the central mathematical theorem set is jointly correct within its explicitly stipulated model, including the asymptotic and optimality statements. It excludes the demonstrated software defects and any claim of experimental confirmation.

## 6. What would change my mind

### Toward acceptance without qualification

- An exact or certified implementation of the compressed long-test construction, checking the ideal cost of every generated word against \(V\).
- Certified integer pulse bounds or clearly delimited approximate numerical outputs.
- Regression tests covering the funding, rounding and integer-input counterexamples in Section 3.
- A clean reproduction run from the documented directory, with the checksum list and stable output comparisons.
- A revised abstract and provenance treatment that identify the observation class and separate numerical coefficients from mathematical deductions.
- Independent experimental measurements of store depletion, phase response and the fourth-pulse outputs, including pooled and freshly supplied controls, would strengthen the physical interpretation.

### Toward rejection

- A valid counterexample to the marked-signal reduction or initial-rate restriction in Appendix I.
- An allowed fixed word achieving contrast beyond \(F_T(\alpha)\) by a fixed asymptotic margin.
- A violation of the refund inequality under the exact uncertainty and common-map hypotheses of Appendix D.
- Evidence that the proposed canonical implementation fails to preserve the stated symplectic form or total free energy on its claimed funded domain.
- Experimental evidence of persistent order dependence after all relevant returned states and pooled resources have been independently equalized would undermine the proposed physical state description.

## 7. Not checked

- I did not execute Python, compile TeX or regenerate the test logs. The recorded 130 calculation passes, 64 mutation detections and 22 solver-test passes are supplied records. The numerical counterexamples above follow from code inspection and arithmetic.
- I could not verify the manifest hashes, the missing checksum list, the downloadable repository layout or any external artifact. This would require the actual files and an execution environment.
- I did not independently recompute every interval endpoint, every large floating-point count, every randomized test or every fixture word. I compared the supplied tables and plotted coordinates and independently reworked the principal formulas and selected numerical cases.
- I could not inspect the rendered PDF graphics for clipping, misplaced typography or visual overlap. The supplied extraction and TeX source establish their textual and numerical content.
- I could not resolve the external DOIs, inspect the cited preprint's referenced page, establish priority or conduct a comprehensive literature comparison. Those findings require the cited works themselves.
- I could not verify laboratory realizability, switching costs, available phase precision, attainable signal darkness or the assumed exclusion of controller memory. Those require a specified physical apparatus and independent measurements.
- No laboratory observations, external referee reports or film assets were supplied. I have drawn no conclusions from their claimed existence.
