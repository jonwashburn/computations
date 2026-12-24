<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T07:30:15.198003+00:00, input_sha256=8709cd1330aaf77ecf39d22dd6d469444aa0272e7f472c7906f27ea5db0f5464 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes a substantial collection of conditional mathematical results about reversible signal transformations coupled to separate energy stores. I find the continuation-order theorem, the canonical work identity, the history constructions, the phase-meter threshold and the principal asymptotic bounds sound under their specified hypotheses. The physical apparatus is a proposed classical model whose empirical realization remains unverified. The most important revision is to make the restrictions on the visible-contrast lower bound explicit wherever that result is advertised, particularly the requirement that the same test remain fully funded throughout the high-supply range. The companion calculations are useful, although their coverage is narrower than one passage of the manuscript suggests, and the long-test constructor needs a clearer domain of validity.

## 2. Claims

I distinguish mathematical truth within the specified model from empirical validity. The numbering below is also used in Section 5.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Separate stores pay their local signal-energy changes, and the controller conveys no additional history information. | ASSUMED | §§1.1, 3, 4, 8, Appendix B.3 | Explicit premises. These supply the memory mechanism. Locality of the energy accounting does not follow from reversibility or total energy conservation. |
| 2 | The chosen oscillator energies, actions and phase responses represent experimentally measurable work and signal observables. | IDENTIFIED | §§4, 5, 8, 10, Appendix B | Supported by an internally consistent canonical realization. Independent measurements of store depletion, quadratures and fourth-pulse outputs would test the identification. No experimental evidence is supplied. |
| 3 | Pooling the stores removes the distinction between histories with identical returned signals. | ARGUED | §1.2, §11 | Valid by induction if both histories complete, total initial energy agrees, and the entire subsequent response and state update depend only on the current signals, pool balance and requested letter. The absence of other memory carries the conclusion. |
| 4 | The normalized threshold separation characterizes linear intensity energy, and matched matrix orders obey an extreme-work identity. | PROVED | Theorems 1 and 10, Appendix A.1 | Theorem 1 requires additive individual energies, strictly increasing \(h\), \(h(0)=0\), equal positive inner intensities, dark outer ports and the width identity at every positive scale and every \(g>1\). Theorem 10 requires complex two-by-two matrices on the specified overlapping pairs, equality of the two full maps, \(\lvert\det P\rvert=1\), and unit total input intensity. Both proofs hold. |
| 5 | Right supply exactly orders forward continuation sets, and all binary completion answers identify the accessible normalized energy increments. | PROVED | Theorems 2 and 11, Appendix C | Requires fixed lit inner signals, dark outer signals, forward \(p,q,r\), positive supplies, unrestricted left deposits, strictly increasing energy and fixed \(g>1\). Identification additionally requires equal initial inner intensities, reproducible preparations, the same completion convention and access to arbitrarily long queries. The proofs require no continuity of \(h\). |
| 6 | The smooth drive exposes funding failure in the inner product of intensities, and a canonical phase derivative recovers local work. | PROVED | Proposition 3, Theorem 4, Corollary 5, Appendix B | Proposition 3 uses the prepared seed, exact left attenuation, passive swaps and the specified smooth right drive. Theorem 4 requires differentiability, symplecticity, a funded neighborhood, the stated radial scaling of signals and actions, fixed outgoing angles along that variation, and unit angular response. Corollary 5 additionally requires the specified aligned linear contacts and a common invertible position map. These are substantial, explicitly stated conditions. |
| 7 | There are \(4^n\) distinct histories with a common signal map, including identity-map families, admitting exact later comparisons with optimal worst-case supply precision at fixed cost span. | PROVED | Theorems 6 and 7, §6.3 | Requires the unit seed, linear energy, gain four, forward letters, room for left deposits, initial right supply near 21 for \(H_m\), or 42 for \(W_m\), and the additional outer swap for \(W_m\). The packing bound requires a common uncertainty interval and a single accessible remaining-supply coordinate. Repeated identification requires fresh reproducible copies. |
| 8 | The phase meter has a sharp deterministic error threshold, with an optimal binary reading count on the constructed grids. | PROVED | Theorem 8, Corollary 9 | Requires the stated sinusoidal meter, common returned signal and reference phase, a known finite strictly ordered supply list, reproducible histories, arbitrary phase origin, \(0\le t\le T\), independent trial-by-trial adversarial errors within the closed bounds, \(0\le\rho\le1/2\), and lowest perturbed supply above three. The binary result additionally uses \(M=4^n\), \(n\ge1\), equal spacing and the full slope cap. |
| 9 | The optimal allowance for stray outer intensity is of order \(T/M^2\), becoming \(M^{-3/2}\) for identity histories and tests. | PROVED | Theorem 12, Appendix D | Requires \(M=4^n,\ n\ge6\), letters \(p,q,r,s\), linear energy, supplies \((5,21)\), unit inner intensities, independent outer intensities in the prescribed box, a common ideal history map, a final outer gain cap \(F\ge1\), prefix funding, and fixed separating tests without intermediate observations. The upper and lower bounds have the asserted dependence on \(M,F\). |
| 10 | The minimum right-pulse count for fixed visible contrast satisfies \(N_*L(D-u)\to H\), and feasibility for small gaps requires and suffices that \(u<D\). | PROVED | Theorem 13, Lemma 14, Appendix E, §9 | Requires the returned seed, dark outer ports, exact \(p,r\), left deposit room, a single predetermined word, a funded high range including \(V\), a low range including \(V-D\), bounded \(V\ge1\), fixed \(H>0\), and \(u=4^{-n}\). The fixed response must obey (40), with gains in \([1,4]\), actual-energy withdrawal, and the monotonicity, positivity and \(C^1\) conditions stated there. The proof is asymptotic. |
| 11 | The intermediate intensity scale is \(\beta^2L(\beta)\), and the limiting optimum with an intermediate intensity floor is \(F_T(\alpha)\). | PROVED | Theorems 15 and 16, Appendices F, G and I | Uses the preceding test model with the specific smooth response, \(D=2\beta,\ u=\beta=4^{-n}\), fixed positive \(H\), bounded \(V\ge1\), and an ideal intermediate floor. Theorem 16 further requires the rounded intensity, \(\alpha\) in a fixed compact subset of \((0,\infty)\), fixed \(0<T\le\infty\), and a fixed positive margin from the limiting boundary. The equality case is expressly open. |
| 12 | Visible long comparisons with the original three letters require doubly exponentially dark outer inputs for the flat response. | PROVED | Theorem 17, Appendix H | Requires the specific two local drives, unit inner intensities and left supply five at the start of the test, independent outer intensities in \([0,\eta]\), \(0<\eta\le1\), no intermediate floor, final floor \(\beta\), \(D=2\beta\), bounded \(1\le V\le U\), fixed \(H>0\), and a fixed positive asymptotic margin. The argument holds. Its numerical illustration substitutes a quadratic response. |

The assumptions in Claims 1 and 2 delimit the physical interpretation. They do not conceal a mathematical proof of the existence of separate physical stores in an arbitrary apparatus.

## 3. Problems

### P0 — No demonstrated failure of a central mathematical theorem

I found no false central proof, incorrect principal asymptotic coefficient, or demonstrated disagreement between the manuscript's published numerical tables and the supplied results.

There are important restrictions and verification issues below.

### P1 — The abstract omits an essential condition of the pulse-count lower bound

**Location:** `main.tex`, abstract, §9, Appendix E.1. The corresponding passages also appear in `pdf_text`.

The abstract says:

> Asking also that one fixed sequence of the three exchanges bring the product of the two inner output intensities down by a fixed factor, with a floor on their ideal values, demands many more pulses.

The actual definition of a test includes:

> for \(v\ge V\) the entire sequence is funded

and

> for \(v\le V-D\) the final intensity product is at most \(e^{-H}\) times its ideal value.

The first condition is essential to the lower bound. The proof of (42) uses the resulting bound of \(V\) on the entire nominal bill.

Without this condition, for the smooth drive, take \(q^j\) alone. The ideal product is \(4^j\), while the low-run product is at most \(1+V+1/2\) throughout the stated low range. For bounded \(V\), a fixed \(j\) satisfying

\[
4^j\ge e^H(1+V+1/2)
\]

already gives the requested reduction. Both ideal final intensities meet any floor \(u\le1\). This construction has no useful discrimination requirement on the high run.

The body supplies the missing condition, so the mathematical theorem survives.

**Fix:** State in the abstract and §9 that the same sequence must run at full requested gain throughout the high-supply range and produce the fixed relative loss throughout the low-supply range.

### P1 — The computational coverage statement is too broad

**Location:** `main.tex`, Calculations, `README.md`, `checks.py`, functions `metering()` and `stray()`.

The manuscript says:

> They also run the constructions of Theorems 6, 7, 8 and 12 on every history at small depth.

The README gives a more accurate description for the routed construction:

> the routed histories of Theorem 12 at n = 6 (two splits, four random cuts each)

The code confirms this description. For each split it chooses four cuts and evaluates the two neighboring histories at each cut. The exhaustive alternating-family checks are at \(n=1,2,3\), below the stated \(n\ge6\) range of Theorem 12.

Likewise, the general unequal-gap elimination algorithm of Theorem 8 is exercised on random lists with a randomly selected true history. The exhaustive grid checks implement the binary procedure of Corollary 9.

These finite tests provide meaningful evidence. The blanket coverage statement obscures the distinction between the two constructions in each case.

**Fix:** Enumerate the tested depths, families, algorithms and sampling rules in the Calculations section. Include an exhaustive check of the routed history cost, map and letter counts at \(n=6\), if practical.

### P1 — The long-test constructor can return a word that fails its intended contrast outside the small-gap regime

**Location:** `counts.py`, `long_test()`, compared with `main.tex`, Appendix E.3.

The function checks several numerical conditions and recomputes the high-run bill. It does not enforce all the conditions used in the construction proof. In particular, that proof uses

\[
d+l<3/4.
\]

The README accurately promises an exact plan and exact bill. Those properties alone do not guarantee the low-run contrast.

A concrete mathematical example is obtained using the default smooth response and

\[
V=97/16,\qquad D=81/16,\qquad u=1/16,\qquad H=10^6.
\]

Here \(d=5\), \(l=\log4=K\), and the constructor's reserve \(t\) is essentially \(K\). Consequently \(d-3t>1/2\). The formulas in `long_test()` give

\[
J=\lceil10^6/K\rceil=721348,\qquad y=4^{-11}.
\]

The preparatory stage uses at most \(5+3(10)=35\) right pulses. Including the untouched-signal pulse and nine final raising pulses gives \(N\le J+45\). The high-run bill fits since \(3yJ<0.517<t\).

Now take the low boundary \(v=V-D=1\). Write \(s=-v\) for the actual deficit. During a right pulse,

\[
\dot s=I_C(t)[K-L(s)].
\]

Summing the integrals of \(I_C(t)\) over all right pulses gives at most \(4V/3\), since actual incident intensities are bounded by nominal ones and the total nominal bill is at most \(V\).

Once \(s\) reaches \(0.44\), its total further increase is therefore at most

\[
\frac{4V}{3}[K-L(0.44)]
<\frac{4V}{3}(0.0011)<0.009.
\]

Thus \(s<0.45\) throughout. By the symmetry of (9),

\[
K-L(0.45)=L(0.05)>0.00019.
\]

The total log loss is consequently bounded by

\[
(J+45)(K-0.00019)<10^6.
\]

The requested contrast fails.

This example is outside the small-gap theorem. It reveals an interface limitation of the constructor, with no contradiction to Theorem 13 or the published small-gap examples.

**Fix:** Check the sufficient finite hypotheses of Appendix E.3 before returning a word advertised as a contrast test. Alternatively, expose an explicit distinction between a funded spending plan and a word with certified contrast. Include a regression test for a funded plan whose low contrast fails.

### P1 — One mutation test is substantially weaker than its stated description

**Location:** `test_mutations.py`, `MODEL`, and `PLANTED_ERRORS.txt`.

The planted error is described as:

> one repetition too few

The mutation actually replaces

```python
J = least_integer(need / lost(d - 3 * t, kappa))
```

with

```python
J = least_integer(need / lost(d - 3 * t, kappa)) // 2
```

For the supplied 878-visit example this removes 439 visits. Detecting that change establishes very little about sensitivity to an off-by-one error.

The distinction matters because the ceiling used to choose \(J\) is a sufficient bound. A particular simulated word with \(J-1\) visits might still achieve the desired contrast.

**Fix:** Rename the existing mutation accurately. Add a genuine \(J-1\) mutation and independently check the defining ceiling inequalities for the construction.

### P1 — The floating-point output comparator accepts some nonfinite discrepancies

**Location:** `reproduce.py`, `same()`, and `test_engine.py`, `comparison_of_outputs_is_exact_for_integers()`.

The floating-point comparison is

```python
abs(a - b) <= TOLERANCE * max(abs(a), abs(b))
```

Comparing a finite nonzero float against positive infinity yields infinity on both sides of this inequality, which passes.

This can conceal a numerical failure in a regenerated floating-point output. I found no such nonfinite value in the supplied outputs.

**Fix:** Reject nonfinite computed values explicitly before the relative-error comparison. Add tests for both infinities and NaN.

### P2 — Provenance labels are not checked at the level of individual claims

**Location:** `check_paper.py`, final provenance check, `main.tex` §10, `checks.py`.

The automated provenance check counts occurrences of label strings and macros. It cannot establish that each label belongs to the correct calculation or premise.

For example, the \(3.2\%\) gain-shortfall calculation appears in a paragraph introduced with `[Model input / derived bound]`, while its corresponding entry in `TESTS.txt` is `[Calculated]`. The number itself is correct.

**Fix:** Put `[Calculated]` directly beside that numerical result and associate the provenance checks with individual passages when practical.

### P2 — The agreement of the two gain-mismatch magnitudes is rounded

**Location:** `main.tex` §6.3, `check_paper.py`, `TESTS.txt`.

The manuscript's approximation \(\lvert\varepsilon\rvert\simeq0.0014\) is consistent with the code. The more detailed log gives approximately \(+0.00141\) and \(-0.00139\).

The checker calls its comparison:

> the same size of gain error in either direction

It compares values that have already been rounded to four decimal places. There is no demonstrated exact symmetry.

**Fix:** Describe the agreement as agreement at the displayed precision.

### P2 — Some fixture field names are ambiguous

**Location:** `fixtures.py`, `histories()`, and `fixtures.json`.

The field `digits` contains \(2n\), although the history construction uses \(n\) base-four digits. It evidently represents the binary reading count. Similarly, `letters_each` describes the ordinary histories, while the adjacent `identity_words` have different counts of \(r,s\).

**Fix:** Use explicit field names such as `binary_digits`, `base_four_digits` and `H_letters_each`. Document the identity-family letter counts separately.

### Attribution, internal terminology and citations

The manuscript acknowledges the source of the exchanges and pair price, and cites precedents for sequential-state distinguishability, storage, pumping, scattering derivatives, quantitative languages and adaptive phase estimation.

The elementary results used in the proofs are recognizable as standard mathematics. I found no clear instance of a standard theorem being presented as an original discovery.

I found no Lean references, proof-assistant artifacts, AI-generation commentary or unexplained software-development instructions in the scientific text. The institutional names, named framework and TeX style identifiers are visible. No list of forbidden brand strings was supplied, so I cannot classify their presence as a violation.

The internal citation and theorem references appear resolved in the supplied extracted PDF text. External reference accuracy remains unchecked.

## 4. What is solid

### 4.1 Direct reconstruction of the opening comparison

The letters act in time order. On arbitrary amplitudes,

\[
\begin{aligned}
prq:\quad
(a,b,c,d)&\longmapsto(2a,b/2,c,d)\\
&\longmapsto(2a,c,b/2,d)\\
&\longmapsto(2a,c,b,d/2).
\end{aligned}
\]

Similarly,

\[
\begin{aligned}
qrp:\quad
(a,b,c,d)&\longmapsto(a,b,2c,d/2)\\
&\longmapsto(a,2c,b,d/2)\\
&\longmapsto(2a,c,b,d/2).
\end{aligned}
\]

Their ideal transformations agree on the entire amplitude space.

At the seed, the right withdrawal for \(X\) is \(3/4\), since its amplified input has intensity \(1/4\). For \(Y\), the right withdrawal is \(3\).

The following quantities agree with the manuscript, `engine.py`, `results.json` and `fixtures.json`.

| Quantity | \(X\) | \(Y\) |
|---|---:|---:|
| Returned inner intensities | \((1,1)\) | \((1,1)\) |
| Left store after return | \(23/4\) | \(8\) |
| Right store after return | \(17/4\) | \(2\) |
| Additional right cost | \(3\) | \(3\) |
| Total required right supply | \(15/4\) | \(6\) |

The width is

\[
6-\frac{15}{4}=\frac94,
\qquad
\frac{9/4}{2}=\frac98.
\]

Independently,

\[
J(4)=\frac{4+1/4}{2}-1=\frac98.
\]

Both endpoint conventions are correct. The cutoff argument gives the bound \(1+2+1/2=7/2\) after \(Y\). The numerical value \(3.37428\) in the supplied outputs satisfies that bound.

**Finding:** Every composition, sign, factor and normalization in this calculation holds.

### 4.2 Calibration and the order of continuations

Theorem 1's converse can be checked without differentiating the energy law.

Condition (iii) rearranges to

\[
h(gx)+h(x/g)=(g+g^{-1})h(x).
\]

Putting \(g=t/x\) gives

\[
\frac{h(t)}t-\frac{h(x)}x
=\frac{x h(x)}{t^2}-\frac{h(x^2/t)}t.
\]

Both terms on the right tend to zero by monotonicity and \(t>x\). Therefore \(h(x)/x\) is independent of \(x\).

The mixer argument correctly establishes additivity on the nonnegative reals. Monotonicity supplies the necessary regularity.

The fixed-gain counterexample is genuinely increasing. For \(x>0\), its derivative is bounded below by

\[
1-\frac1{10}\sqrt{1+\left(\frac{2\pi}{\log4}\right)^2}>0.
\]

Its extension by \(h(0)=0\) is legitimate.

For Theorem 2, the tick charges obey

\[
\sum_{j=0}^{N}\delta_j
=h(x)-h(x/g^{N+1})\le h(x).
\]

They are positive and summable, hence tend to zero. If \(v'<v\), select \(\delta_j<v-v'\) and set

\[
a=\lfloor v'/\delta_j\rfloor+1.
\]

Then

\[
v'<a\delta_j\le v'+\delta_j<v.
\]

This proves separation for both conventions. In particular, there is no hidden assumption that \(h\) is continuous at zero.

The identification theorem in Appendix C correctly distinguishes information recoverable from an unlimited collection of answers from information recoverable by a finite experiment.

### 4.3 Independent reconstruction of the work-phase identity

In the convention of (10), take two input variations:

\[
U=(0,0,e_i,0),\qquad V=(z,0,0,0).
\]

Their initial symplectic pairing is zero.

The radial hypothesis gives the outgoing variation

\[
V'=(Z,0,0,-2W).
\]

The angular hypothesis permits the outgoing angular variation to be written

\[
U'=(A_i,Y_i,e_i,B_i),
\]

where the unspecified derivatives \(A_i,B_i\) need not vanish.

The signal contribution to the pairing is

\[
2\bigl(\langle A_i,0\rangle-\langle Z,Y_i\rangle\bigr)
=-2\langle Z,Y_i\rangle.
\]

The store contribution is

\[
e_i\cdot(-2W)-0\cdot B_i=-2W_i.
\]

Symplecticity consequently gives

\[
0=-2\langle Z,Y_i\rangle-2W_i,
\]

or

\[
\boxed{W_i=-\langle Z,Y_i\rangle}.
\]

The factor of two in the signal symplectic form is essential. It cancels the derivative of the quadratic radial work scaling.

For the explicit phase-dependent operation,

\[
B(\theta)=-\frac32\sin\theta\cos\theta,\qquad B'(0)=-\frac32.
\]

Thus the \(X\) response has slope \(-3/4\) at \(C\), and the \(Y\) response has slope \(-3\) at \(B\). Both work readings have the correct positive sign.

The rotating-coordinate transformation in Appendix B also has the correct sign. Its signal pullback contributes \(-d\theta\wedge d\mathcal E\), which cancels the \(+d\theta\wedge d\mathcal E\) from the transformed store action.

The Hamiltonian equations on the aligned subspace give amplitude rates \(\pm K\chi/2\), hence log-intensity rates \(\pm K\chi\). The normalization is consistent throughout.

**Finding:** Every sign, factor and variation needed for Theorem 4 holds. The result is conditional on the angular and radial hypotheses. Symplecticity alone would be insufficient.

### 4.4 Reconstruction of the history costs and comparisons

The base cost is

\[
C_\varnothing=3(3/4)+2(3)=33/4.
\]

For a leading digit \(j\), the four initial loops cost

\[
3j+\frac34(4-j)=3+\frac94j.
\]

The descent costs nothing at the right, the nested history costs \(C_s/4\), and the ascent costs \(3/2\). Therefore

\[
C_{js}=\frac92+\frac94j+\frac14C_s.
\]

Suppose the suffix has length \(n-1\), value \(a\), and \(M=4^n\). Substitution gives

\[
\begin{aligned}
C_{js}
&=\frac92+\frac94j+
 \frac14\left[6+\frac{36}{M}\left(a+\frac14\right)\right]\\
&=6+\frac9M\left(\frac{jM}{4}+a+\frac14\right).
\end{aligned}
\]

Since \(m=jM/4+a\), this is precisely (16).

For the complementary request,

\[
\begin{aligned}
C_m+C_{M-1-k}
&=12+\frac9M\left(m+M-1-k+\frac12\right)\\
&=21+\frac9M\left(m-k-\frac12\right).
\end{aligned}
\]

The nearest yes and no costs are separated from 21 by \(9/(2M)\).

At \(n=2\), the supplied entries are

\[
C_6=\frac{609}{64},\quad
C_9=\frac{717}{64},\quad
C_{10}=\frac{753}{64}.
\]

They give

\[
C_6+C_9=21-\frac9{32},
\qquad
C_6+C_{10}=21+\frac9{32}.
\]

The identity construction also checks directly. If \(\lambda=2^{6n+5}\), the first \(H_ms\) acts as

\[
(a,b,c,d)\mapsto(d/\lambda,c,b,\lambda a).
\]

Applying it again restores all four amplitudes.

The one-coordinate uncertainty bound follows from packing \(M\) open intervals of radius \(\epsilon\) with centers spanning a fixed range. The required span is at least \(2\epsilon(M-1)\). The constructed span \(9(1-1/M)\) gives the exact stated radius.

**Finding:** The recurrence, indexing, complementary digit rule, amplitude exponents, identity construction and supply margin all hold.

### 4.5 The exact meter threshold

The meter amplitude calculation gives

\[
4\cos^2\theta+\frac14\sin^2\theta
=\frac{17}{8}+\frac{15}{8}\cos(2\theta).
\]

For the opening histories the supply difference is \(9/4\). Multiplication by \(2\pi/9\) gives exactly \(\pi/2\), producing the stated \(4\) and \(1/4\) readings.

For the general error theorem, centering the two extreme phases at \(-\pi/4\) makes their doubled offsets have opposite signs. The worst allowed angular displacement reduces the positive doubled offset from \(q_*\) to

\[
(1-2\rho)q_*-2b.
\]

The upper endpoint remains at most \(\pi-w\). Consequently both candidates have a guaranteed separation from the midpoint of at least \((15/8)\sin w\).

For necessity, reduce the closest-pair phase separation modulo \(\pi\) to \(x\), with \(|x|\le q_*\). The proposed supply displacements have magnitude \(\rho|x|/t\le\rho d\). They reduce the separation to \((1-2\rho)x\). The two allowed phase errors can then reduce its magnitude to at most \(w\).

The identity

\[
|\cos(2\theta)-\cos(2\theta')|
=2|\sin(\theta+\theta')\sin(\theta-\theta')|
\]

gives a maximum energy separation of \((15/4)\sin w\). Half of this separation is exactly the error threshold.

At equality the adversary can report the common midpoint. This justifies the strict inequality even for procedures using real-valued observations.

**Finding:** The factor of two in the angle, the factor of two in each pair of error bounds, the numerical coefficient and the strict endpoint all hold.

### 4.6 General matrix and stray-light results

In Appendix A, the determinant condition and matching imply the displayed restrictions on the matrix coefficients. In particular,

\[
(w-1)b_0=0
\]

removes the problematic cross term. Summing the principal two-by-two minors of the remaining Hermitian matrix gives

\[
-(|b_0|^2+k^2)|\zeta|^2.
\]

Writing \(s=1+k\), the Gram determinant identity gives

\[
|b_0|^2+k^2=2\pi(P)s+1-|\det P|^2.
\]

The determinant-one hypothesis and \(s|\zeta|^2=|\gamma|^2\) yield (24). The six-preparation polarization formulas also have the correct imaginary-part signs.

For Theorem 12, the potentially difficult upper-bound step is the refund argument. Setting \(z=(C_j-C_i)/G_j\) makes the later history's right balance equal to the earlier history's zero-stray right balance. Its left balance, compared at the same \(z\), improves by \(zG_i\). This does force the contradiction claimed in (36).

The invariant \(abcd=1\), the choice of a small incident intensity and the gross-transfer bounds give

\[
M\le400ad\le600(2+U)G.
\]

For identity histories \(G=U\). The resulting \(M^{-3/2}\) upper bound is consistent with the alternating-port construction. Its quantity \(2x+y\) doubles at each descent because

\[
2y+4x=2(2x+y).
\]

The routed block costs and letter counts in Appendix D.3 agree with the displayed word definitions and the implementation.

### 4.7 Independent reconstruction of the visible-contrast pulse law

Consider the low boundary \(v=V-D\).

After a pulse with \(j\) remaining right pulses, the nominal tail must cost at least

\[
\frac{3u}{4}+\frac{3u}{16}+\cdots+\frac{3u}{4^j}
=u(1-4^{-j}).
\]

This follows by tracking the lower bound backward through the last amplifications. Backward attenuation cannot reduce the lower bound.

The high-run funding requirement makes the whole nominal bill at most \(V\). Actual withdrawals in the low run are bounded by nominal withdrawals. Thus the low-run deficit at that point is at most

\[
D-u(1-4^{-j}).
\]

Summing the endpoint loss bounds gives

\[
H\le\sum_{j=0}^{N-1}L(D-u+u4^{-j}).
\]

Since \(L\) is \(C^1\) near zero and vanishes to the left, \(L'(0)=0\). For sufficiently small \(D\), its slope is at most one. Therefore, when \(u\le D\),

\[
H\le NL(D-u)+u\sum_{j=0}^{N-1}4^{-j}
\le NL(D-u)+\frac43D.
\]

The manuscript's weaker remainder \(2D\) is valid.

For \(u\ge D\), weakening the floor to \(D\) forces \(H\le2D\), impossible as \(D\to0\) for fixed \(H>0\).

For sufficiency, write \(d=D-u\) and \(l=L(d)\). The construction reserves \(t=l\), arranges sufficiently small probe intensity and uses

\[
J=\left\lceil\frac{H}{L(d-3l)}\right\rceil.
\]

The mean value theorem yields

\[
0\le1-\frac{L(d-3l)}l
\le3\sup_{0\le x\le d}L'(x)\to0.
\]

Hence \(Jl\to H\).

The additional pulse count is \(O(V+\log(1/l)+1)\), negligible after multiplication by \(l\). The untouched-signal argument is crucial because it prevents unaccounted savings during the preparation from consuming the intended deficit.

For the smooth response with \(d=\beta=1/M\),

\[
L(\beta)
=\frac{\log4}{1+\exp\left(M/2-1/(1-2/M)\right)}
\sim e(\log4)e^{-M/2}.
\]

Taking \(H=\log2\) gives

\[
N_*\sim
\frac{\log2}{e\log4}e^{M/2}
=\frac{e^{M/2}}{2e}.
\]

**Finding:** The necessity argument, construction, endpoint treatment and leading coefficient are correct within the small-gap regime.

### 4.8 Intermediate intensity and optimal contrast

The strongest mathematical part of the manuscript is Appendix I. I checked the main transitions of its upper and lower bounds.

The discarded loss is uniformly negligible because

\[
3yN\le V,\qquad
\frac{L(3\beta/4)}{L(\beta)}
\sim e^{-1/(6\beta)}.
\]

With \(y\) of order \(\beta^2L(\beta)\), this controls even tests with no imposed pulse budget.

The marked-signal argument is valid. The first active pulse has input at most \(\beta/6\), while the remaining provision is at most \(5\beta/4\). The marked intensity plus remaining provision is therefore below \(3\beta/2\) and cannot increase. A later active visit by the other signal would leave both signals and the remaining provision below \(2\beta\), contradicting the final floor.

The savings recurrence correctly gives

\[
w_{i+1}=w_i\exp(me^{-x_i}).
\]

The concavity estimate and the integral comparison yield

\[
w_i\le v+cg(x_i),\qquad
I_{c,v}(z)\le JE_0.
\]

For the additional rate restriction, integrating the increasing derivative of \(B(x)=x-vI_{c,v}(x)\) gives

\[
z-v\tau\le-\log w_J+E_0.
\]

Since

\[
(v+c)\tau=z+\log w_J-\log v,
\]

the combination indeed yields

\[
\log v+c\tau\le E_0.
\]

Substituting the resulting upper bound on \(v\) into the inverse integral produces exactly

\[
F(ce^{-E_0},\tau e^{E_0}).
\]

I also checked the limiting construction, including the \(\theta^2\) and \(\theta^3\) factors in the propagation inequality and the uniform local expansion of the flat response. The compactness argument legitimately transfers the subsequence result to the stated fixed-margin theorem.

Finally, differentiation of \(G(a,k)\) gives the manuscript's \(f_a(k)\). On \(1\le k\le2+a\),

\[
f'_a(k)\ge1-ke^{-k}>0.
\]

The endpoint signs establish uniqueness of the optimum. No unproved exchange of a supremum and a limit is needed.

### 4.9 Numerical consistency of the supplied material

The following comparisons agree at their stated precision.

| Quantity | Manuscript | Companion material |
|---|---:|---:|
| Pair price | \(9/8\) | \(9/8\) |
| Opening low-output bound | \(7/2\) | Numerical output \(3.37428\) |
| Neighboring comparison margin at \(n=2\) | \(9/32\) | \(9/32\) |
| Echo stray-light threshold at \(n=2\) | \(1.64\times10^{-11}\) | \(1.63709\times10^{-11}\), to displayed precision |
| Plain-history common stray-light threshold | \(5.86\times10^{-20}\) | \(5.85511525\times10^{-20}\) |
| Phase detector ceiling at \(\rho=7/18\) | \((15/8)\cos(7\pi/18)\) | \(0.641288\) |
| Critical contrast parameter | \(1.053751695\) | \(1.053751695\) |
| Critical rounded-intensity coefficient | \(0.702501130\) | \(0.702501130\) |

Table 1 agrees with direct calculation. For example, at the fourth scale,

\[
\begin{aligned}
N_0(3)&=\lceil5(256)/3\rceil=427,\\
N_X(3)&=\lceil(17/4)(256)/3\rceil=363,\\
N_Y(3)&=\lceil2(256)/3\rceil=171.
\end{aligned}
\]

All seven printed rows of Table 2 agree with the supplied `results.json`. The listed solid-curve coordinates in Figure 7 also agree with its supplied coordinate array.

For the finite smooth-response example at \(M=16\), the bounds and construction are distinguished correctly:

| Quantity | Right pulses |
|---|---:|
| Necessary bound from (42) | 411 |
| Strengthened last-pulse bound | 434 |
| Constructed word | 907 |

Using the supplied loss \(L(1/16)\simeq0.00145673163\), the construction gives \(y=4^{-11}\), 878 probe visits, 19 preparatory repetitions, one untouched-signal pulse and nine final raising pulses. Their sum is 907.

None of these three numbers is presented as an exact finite optimum.

The supplied logs report 136 successful calculations, 31 successful solver tests and 67 detected mutations. The mutation breakdown is appropriately disclosed as 23 failed calculations, 11 exceptions and 33 text mismatches. These are reported execution results. I did not independently execute them.

## 5. Confidence

The probabilities below express my confidence in the claims within the scope stated in Section 2. For a premise, the number assesses its consistency and explicit use in the proposed model. It does not estimate the prevalence of that premise in real equipment.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Separate-store architecture | 99.9% | Explicit and consistent with the supplied energy accounting and realization. |
| 2. Physical identification | 90% | The proposed calibration and measurements are coherent, although their practical realization is unevidenced. |
| 3. Pooled-store equivalence | 99.99% | Immediate state-induction argument under the memory restriction. |
| 4. Calibration and extreme-work identities | 99.7% | Independent reconstruction of the functional equation and matrix identities. |
| 5. Continuation order and identification | 99.8% | Telescoping, separation and normalized counting arguments withstand the endpoint checks. |
| 6. Smooth realization and work response | 99.5% | The symplectic normalization, angular signs and scalar dynamics agree. |
| 7. History constructions and precision | 99.9% | Exact recursive calculations and elementary interval packing. |
| 8. Phase-meter threshold | 99.8% | Matching constructive and adversarial bounds, including the closed-error endpoint. |
| 9. Stray-light envelope | 98.5% | Both constructions and the gross-transfer upper bound check out. The proof contains more interacting geometric estimates. |
| 10. Pulse-count asymptotic | 99.0% | The lower and upper bounds match with the stated regularity and small-gap conditions. |
| 11. Intermediate intensity and optimal curve | 97.5% | The difficult discrete comparison and limiting construction appear complete. This is the longest and most delicate proof. |
| 12. Outer darkness for long tests | 98.5% | The invariant, energy bound and low-run compensation argument are consistent. Direct numerical coverage of the specified response is limited. |

**Work as a whole: 95%.** This is my probability that the central conditional mathematical conclusions, including their asymptotic coefficients and the published numerical tables, survive a further independent technical audit without substantive correction.

It excludes the empirical realization of the apparatus, independent reproduction of the entire software package and correctness of the software on arbitrary inputs outside the published examples.

## 6. What would change my mind

### Toward stronger acceptance

- An explicit statement of the full discrimination requirement in the abstract and main comparison section.
- A constructor that distinguishes certified contrast from an exact high-run spending plan and enforces its finite applicability conditions.
- Independent execution of the numerical package using the original directory structure, followed by a separately implemented check of the contrast optimum and critical coefficient.
- More detailed verification of the routed histories within the theorem's stated depth range.
- Experimental measurements of store action, returned quadratures and fourth-pulse outputs, with independently calibrated gains, usable zero, cutoff, timing and phase reference.
- Successful fresh-store and pooled-store controls, with demonstrated isolation of the order selector.

### Toward rejection or substantial revision

- A counterexample to Theorem 13 within its small-gap regime satisfying all of its response and funding requirements.
- An admissible interleaving that violates the single-marked-signal argument or the initial-rate restriction (57) in Appendix I.
- A matched matrix triple satisfying Theorem 10's hypotheses and violating its eigenvalue-product identity.
- A separating history family that exceeds the scaling in Theorem 12 while respecting its full uncertainty and prefix-funding requirements.
- A phase-meter decision procedure succeeding at or above the stated error ceiling under the actual adversarial model.
- Independent reproduction revealing a discrepancy in a published table, certified integer or critical coefficient.
- Experimental evidence that the proposed isolated store dynamics fail their own independent calibration, or that the fourth-pulse distinction persists under controls that equalize all stipulated state variables.

The last outcome would challenge the physical interpretation. It would leave the conditional mathematical identities to be assessed separately.

## 7. Not checked

- I inspected the supplied `MANIFEST.txt`, `main.tex`, `pdf_text`, `README.md`, `reproduce.py`, `engine.py`, `counts.py`, `curve.py`, `checks.py`, `fixtures.py`, `check_paper.py`, `test_engine.py`, `test_mutations.py`, `TESTS.txt`, `results.json`, `fixtures.json`, `PLANTED_ERRORS.txt`, `SOLVER_TESTS.txt` and `SHA256SUMS`. No code was executed.
- I could not recompute hashes or establish byte-for-byte correspondence with the original package. `SHA256SUMS` also names `LICENSE`, `model/__init__.py` and `requirements.txt`, whose contents were not supplied.
- I could not compile the TeX, inspect the original rendered PDF, or test the standalone fallback and external style file. The extracted PDF text is consistent with the substantive manuscript passages I compared. Its flattened superscripts and fractions are insufficient for a complete typography audit.
- I did not independently reproduce all high-precision interval calculations, every fixture entry, every random trial, the full mutation suite or the reported execution counts. That would require an executable copy of the package.
- I could not verify external citations, DOI resolution, repository contents, the cited earlier preprint, or claims of priority against the wider literature. Those checks require access to the referenced sources.
- I could not establish whether any additional organization-specific names or strings are forbidden. No applicable exclusion list was provided.
- No experimental data, hardware implementation, measured uncertainty distributions or independent physical calibration records were supplied. Those would be necessary to evaluate achievable performance and empirical validity.
