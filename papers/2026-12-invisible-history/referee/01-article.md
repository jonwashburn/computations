<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T00:20:02.818327+00:00, input_sha256=00a30ecf6e26d2238d8431fdfda7b6c712b2c5593e97faa9af54626b17aa87be -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: N/A (pure theory)

The manuscript establishes its principal mathematical claims under the stipulated determinant probabilities and symmetric contact update. The change from 40% to 60%, the complete interval of compatible forecasts, the return criterion, the sharp bound and the total variation formulas all withstand independent derivation. I found no P0 defect in the mathematical results or numerical examples. The most important qualification concerns the public article's description of the two-contact test, which can exclude the determinant model for certain observations but cannot establish it against the broader classical model. No supplied evidence establishes that a physical system obeys the proposed exchange law.

## 2. Claims

The common hypotheses below are three labeled participants, a matrix \(H\in\mathbb C^{3\times2}\) with \(D=\det(H^\dagger H)>0\), selection according to the current normalized squared row determinants at every contact, and the specified simultaneous \(+\mathrm i\) update of the selected rows. Distinguished orientations have half the unordered pair probability and identical updates.

Write \(a=p_{AB}\), \(b=p_{AC}\), \(q=p_{BC}\), \(c=(1-q)/2\), \(u=(a-b)/2\), and \(v=\operatorname{Im}(d_{BA}\overline{d_{CA}})\). All first-partner results require \(q<1\). The waiting variable \(N\) counts missed contacts.

| # | Claim | Support | Location and assessment |
|---|---|---|---|
| 1 | The determinant probabilities and complex mixing rule specify the dynamics. | ASSUMED | `main.tex`, §2, equations (1)–(2). Explicitly labeled `[Assumed]`. The rule supplies the entire stochastic mechanism. No physical derivation is offered. |
| 2 | The probabilities normalize, and a BC contact preserves \(H_A,T,q\) while sending \((u,v)\) to \((v,-u)\). | PROVED | §2, equations (1)–(4). The common hypotheses suffice, including \(D>0\). Cauchy–Binet, unitarity and the determinant expansion establish the result. |
| 3 | The marked waiting law is \(q^n(c\pm w_n)\), the wait is geometric, and \(F=\frac12+(u+qv)/(1+q^2)\). At fixed rates, \(S=P(N\le1,J=B)\) determines the entire stopped law. | PROVED | §3, Theorem 1 and subsequent calculation, \(0\le q<1\), integer \(n\ge0\). The \(q=0\) case is handled separately. The derivation is complete. |
| 4 | At fixed admissible rates, the exact forecast interval has center \(M=\frac12+u/(1+q^2)\) and radius \(R=q\sqrt{ab}/(1+q^2)\), even with \(H_A,T\) fixed. The minimax absolute error is \(R\). | PROVED | §4, Theorem 2 and following argument. Requires the common hypotheses and freedom to vary the preparation subject to those constraints. The phase construction establishes attainability. The minimax statement concerns a single forecast based on the shared data. |
| 5 | A positive-probability sequence of misses can restore the rates and change the forecast exactly when \(q>0,\ v\ne0,\ u\in\{v,0,-v\}\). | PROVED | §5, Theorem 3. For a specified starting preparation and histories consisting solely of misses before A participates. The four residue classes exhaust the possibilities. |
| 6 | The displayed preparations produce the 40% to 60% and \(41/50\) to \(37/50\) changes. | PROVED | §§5 and 7, with the respective specified rows. Both examples follow by direct substitution. The supplied rational-arithmetic implementation agrees on inspection. |
| 7 | At matching immediate rates the shift is bounded by \(2q\sqrt{ab}/(1+q^2)\), hence by \(L(q)=q(1-q)/(1+q^2)\). The latter is attained by two misses and has maximum \((\sqrt2-1)/2\). | PROVED | §6, Theorem 4. Requires \(0<q<1\). Attainment of \(L(q)\) is existential over preparations at that \(q\). The equality construction and global maximization are correct. |
| 8 | For matching rates, the partner and joint total variation distances are \(q\Delta/(1+q^2)\) and \(q\Delta/(1-q^2)\), with sharp joint bound \(q/(1+q)\). | PROVED | §7, Theorem 5, \(0\le q<1\), \(\Delta=|v'-v|\). Uses the count of further misses from each preparation. Both formulas and the sharpness claim hold. |
| 9 | A classical four-position absorbing chain reproduces the entire stopped experiment and obeys the same global shift bound. | PROVED | §8, constructive argument. Requires the stipulated four-position pattern, constant \(q<1\), and \(|u|,|v|\le c\). The transitions are nonnegative and normalized. This is an explicit classical realization. |
| 10 | At admissible fixed rates with \(0<q<1\), the exact determinant-model compatibility condition is \((S-a-qc)^2\le q^2ab\). | PROVED | §8, Corollary 6. Necessity follows from the determinant product, sufficiency from Theorem 2. The classical value \(41/49\) in the example violates the condition. |
| 11 | Sorting runs by random missed contacts does not itself provide a communication mechanism. | ARGUED | §8 and `index.html`, “Where did the history go?” Valid for the specified process with fixed preparation and no controllable contact selection. No general physical no-signalling theorem follows. |

There is no substantive empirical **IDENTIFIED** claim established by the supplied material. The proposed operational identification is that labeled records of meetings would supply \(N,J\) and the frequencies entering \(S\). That identification would require a specified physical implementation, reproducible preparations and reliable contact observations. None is supplied.

## 3. Problems

### P1 — The public explanation overstates the discriminating power of the two-contact test

**Location:** `index.html`, “How far can the chances move?”, compared with `main.tex`, §8.

The article says:

> To tell the two rules apart, start with unequal pair chances and ask about the first two meetings.

The manuscript establishes:

> A classical process can reproduce the entire stopped experiment.

These statements require a clear qualification. Every stopped law generated by the determinant model belongs to the specified classical family. The classical family additionally permits some outcomes that violate the determinant constraint.

Consequently, an observation outside the determinant interval but inside the classical interval could exclude the determinant model. An observation inside the determinant interval cannot distinguish the two families, even with exact knowledge of the entire stopped law.

Furthermore, the relevant inequality is \(a\ne b\). Merely having three probabilities that are not all equal is insufficient. For example, \(a=b=1/4,\ q=1/2\) gives identical attainable intervals for the two models.

**Fix:** Describe this as a one-sided compatibility test, specify \(p_{AB}\ne p_{AC}\) and \(q>0\), and state explicitly that successful compatibility does not select the determinant model.

The manuscript's corollary itself is correct.

### P1 — The supplied verification package lacks an executable end-to-end check

**Location:** `encounters.py`, especially `results()`, and the four CSV files.

Substantial exact checks are implemented, but the supplied Python file defines functions without invoking `results()` at module execution. Running it directly under ordinary Python does not exercise those assertions.

There is also no supplied fixture reader, CSV generator or test driver that establishes correspondence between the Python results and all four delivered CSV files. The manuscript links to reproduction instructions, but those instructions are outside the supplied material.

The existing checks cover the two principal preparations well. They do not exhaust the return theorem's cases or independently test the entire phase-variation construction.

**Fix:** Supply a documented executable test entry point, automated comparisons against all fixtures, and explicit cases for \(u=-v\), failure of the return condition, degenerate products \(ab=0\), and zero-probability conditioning. Include a check of the rounded irrational maximum.

This is a reproducibility limitation. I found no corresponding failure in the mathematical proofs.

### P2 — The description of the extreme forecasts needs its constraint stated explicitly

**Location:** `main.tex`, §6, final paragraph.

The text says:

> The extreme forecasts at \(r\) are \(1/2-r/4\) and \(1/2+r/4\).

These are the endpoints for the matching rates that maximize the shift at \(q=r\). They are not the extreme possible forecasts over all preparations with that miss probability.

For example, take \(a=1-r,\ b=0,\ q=r\). This is realizable using \(H_B=(1,0)\), \(H_C=(0,1)\) and \(H_A=(0,\sqrt{(1-r)/r})\). It gives \(v=0\) and

\[
F=\frac12+\frac{1-r}{2(1+r^2)}=\frac34.
\]

Interchanging the roles of B and C gives \(1/4\).

The preceding theorem supplies the intended context, so this is an ambiguity in the description of the result.

**Fix:** Say “The two forecasts attaining the maximum matched-rate shift at \(r\) are ...”

### P2 — A prefix probability is described ambiguously

**Location:** `main.tex`, §5, “Two misses at equal probabilities.”

The sentence

> The probability of two misses is \(1/9\)

means that the run **begins** with two misses. In the manuscript's own notation,

\[
P(N\ge2)=\frac19,\qquad P(N=2)=\frac{2}{27}.
\]

The subsequent conditional calculation and the opening table caption use the correct prefix event.

**Fix:** Write “The probability of at least two initial misses is \(1/9\).” Likewise, describe the unchanged waiting distribution consistently as the distribution of the remaining contact count. No continuous-time law has been specified.

### P2 — Exact-arithmetic guarantees are slightly broader than the implementation

**Location:** `encounters.py`, module docstring, `Law.radius_squared` and `Law.compatible`.

The module advertises “No floating point or sampling.” The constructor permits integer arguments, so `Law(1,0,0,0).radius_squared` evaluates ordinary integer division with `/` and produces the floating-point value `0.0`. Moreover, `compatible(S)` accepts a floating-point argument without applying the constructor's exact-type restriction.

Neither issue affects the displayed examples.

**Fix:** Normalize the stored rates to `Fraction` or explicitly construct a rational result in `radius_squared`. Apply the exact-input restriction to `compatible` as well.

### P2 — The endpoint in the bound fixture needs a domain annotation

**Location:** `bound.csv`, final row, and `encounters.py`, `bound()`.

The value \(L(1)=0\) is the correct algebraic extension of the plotted function. At \(q=1\), however, A never participates and there is no defined first-partner shift. The manuscript handles this correctly with an open endpoint and explicit caption.

**Fix:** Identify the final CSV row as a limiting curve value in the accompanying documentation or add an applicability field.

## 4. What is solid

### Independent calculation A — Normalization, the phase rotation and the stopped law

Let \(h_{i1},h_{i2}\) denote the entries of row \(i\). Expanding the Gram determinant gives

\[
\begin{aligned}
D
&=\left(\sum_i |h_{i1}|^2\right)
  \left(\sum_i |h_{i2}|^2\right)
  -\left|\sum_i\overline{h_{i1}}h_{i2}\right|^2\\
&=\sum_{i<j}|h_{i1}h_{j2}-h_{i2}h_{j1}|^2.
\end{aligned}
\]

The sum is over unordered pairs, so there is no missing factor of two.

The BC row transformation is

\[
U=\frac1{\sqrt2}
\begin{pmatrix}1&i\\i&1\end{pmatrix}.
\]

Direct multiplication gives \(U^\dagger U=I\), and

\[
\det U=\frac{1-i^2}{2}=1.
\]

Embedding \(U\) in the three-row transformation preserves \(T\), hence \(D\). The selected determinant and \(q\) are preserved as well.

Put \(z=x\overline y\). The transformed squared norms are

\[
\begin{aligned}
|x'|^2
&=\frac{a+b-i z+i\overline z}{2}
=c+v,\\
|y'|^2&=c-v.
\end{aligned}
\]

The transformed product is

\[
\begin{aligned}
x'\overline{y'}
&=\frac{(x+iy)(\overline y-i\overline x)}2\\
&=\frac{z+\overline z+i(b-a)}2\\
&=\operatorname{Re}z-iu.
\end{aligned}
\]

Thus \(u'=v\) and \(v'=-u\). The sign of the second coordinate is correct.

For a prefix of \(n\) misses, repeated conditional multiplication gives \(q^n\). No independent-contact hypothesis is needed. With distinguished orientations, summing the histories gives the same factor,

\[
2^n(q/2)^n=q^n.
\]

The exit probabilities therefore give

\[
P(N=n,J=B)=q^n(c+w_n),
\quad
P(N=n,J=C)=q^n(c-w_n).
\]

Their sum is \((1-q)q^n\), which sums to one for \(q<1\).

Since \(|w_n|\le c\), all the series used here converge absolutely. Summing four residue classes independently produces

\[
\begin{aligned}
F
&=\frac{c}{1-q}
+\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+\frac{(1-q^2)(u+qv)}{1-q^4}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

Finally,

\[
S=a+q(c+v)
=\frac{1-q^2}{2}+u+qv,
\]

so

\[
F=\frac{S+q^2}{1+q^2}.
\]

**Assessment:** Every sign, normalization, orientation factor and summation step holds. At \(q=0\), the law reduces to immediate participation with \(F=S=a\). At \(q=1\), the first-partner variable is undefined.

### Independent calculation B — The two displayed preparations

For the equal-thirds example,

\[
T=\begin{pmatrix}2&i\\-i&2\end{pmatrix},
\qquad D=3.
\]

The chosen determinant ordering gives

\[
x=\frac{i}{\sqrt3},\qquad
y=-\frac1{\sqrt3},\qquad
v=-\frac13.
\]

Also \(a=b=q=1/3\) and \(u=0\). Because

\[
U^2=\begin{pmatrix}0&i\\i&0\end{pmatrix},
\]

two misses produce precisely \(H_B=(0,i)\) and \(H_C=(i,0)\). The coordinates become \((0,1/3)\).

Substitution gives

\[
F_{\rm initial}=\frac12-\frac1{10}=\frac25,
\qquad
F_{\rm later}=\frac12+\frac1{10}=\frac35.
\]

The two-contact probabilities are respectively \(1/3\) and \(5/9\). Independently,

\[
P(J=B,N\ge2)=\frac25-\frac13=\frac1{15},
\]

and therefore

\[
P(J=B\mid N\ge2)=\frac{1/15}{1/9}=\frac35.
\]

This confirms that the comparison uses the same eventual partner event under two different conditioning sets.

For the unequal example,

\[
H_A=(1,1-2i),\qquad D=7,
\]

so

\[
x=\frac{1-2i}{\sqrt7},\qquad
y=-\frac1{\sqrt7}.
\]

Consequently,

\[
(a,b,q)=\left(\frac57,\frac17,\frac17\right),
\qquad u=v=\frac27.
\]

One miss gives \((u',v')=(2/7,-2/7)\). The forecasts are

\[
F=\frac12+\frac{16}{50}=\frac{41}{50},
\qquad
F'=\frac12+\frac{12}{50}=\frac{37}{50}.
\]

The exact admissible interval for the two-contact probability is

\[
\boxed{\frac{38-\sqrt5}{49}\le S\le
       \frac{38+\sqrt5}{49}}.
\]

The example's \(40/49\) lies inside it. The classical alternative \(41/49\) lies outside it because \(3>\sqrt5\).

**Assessment:** Both preparations, both forecast changes and the stated exclusion calculation are correct. In particular, \(40/49\) is an attainable example, not the upper endpoint of the determinant interval.

### Independent calculation C — Attainability and the sharp global bound

The elementary identity

\[
u^2+v^2\le u^2+ab=c^2
\]

follows from \(v^2\le |x\overline y|^2=ab\) and \(ab=c^2-u^2\).

At fixed rates, multiplying \(H_B\) by a unit-modulus scalar leaves \(H_B^\dagger H_B\) unchanged and rotates \(x\overline y\) around its circle of radius \(\sqrt{ab}\). Every imaginary part in the claimed interval is attained. No continuity assumption about an unspecified preparation space is required.

The forecast diameter is consequently

\[
\frac{2q\sqrt{ab}}{1+q^2}
\le\frac{q(a+b)}{1+q^2}
=\frac{q(1-q)}{1+q^2}.
\]

For the manuscript's proposed attaining rows,

\[
t^2=\frac{1-q}{2q},\quad
D=1+2t^2=\frac1q,\quad
x=\frac{it}{\sqrt D},\quad
y=-\frac{t}{\sqrt D}.
\]

Hence \(a=b=c\) and \(v=-t^2/D=-c\). Two misses reverse \(v\), attaining the full diameter with probability \(q^2>0\).

For an independent maximization,

\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

The numerator changes sign exactly once on \((0,1)\), at \(r=\sqrt2-1\). Since \(r^2+2r=1\),

\[
L(r)=\frac r2.
\]

The manuscript's stronger algebraic certificate also checks directly:

\[
(r+2)(q-r)^2=(r+2)q^2-2q+r.
\]

This is exactly \(2(1+q^2)(r/2-L(q))\).

**Assessment:** Both inequalities, the equality construction, uniqueness of the maximizing miss probability and the quoted 20.71 percentage-point maximum are correct.

### Independent calculation D — Waiting information and the numerical shares

For matching rates, the two preparations agree at every even missed count. At an odd count \(n\), the differences in the two exit masses are opposite and each has magnitude \(q^n\Delta\). The factor \(1/2\) in total variation cancels the two partner contributions. Thus

\[
D_{\rm joint}
=\sum_{k\ge0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

The partner-only distance is the absolute difference of the forecasts, giving \(q\Delta/(1+q^2)\).

At equal thirds, \(\Delta=2/3\), yielding \(1/4\) and \(1/5\), respectively.

The four residue masses reduce to

\[
\frac{2/3}{1-1/81}
\left(1,\frac13,\frac19,\frac1{27}\right)
=\frac1{80}(54,18,6,2).
\]

The resulting allocation is

| Further misses modulo four | Total shares | B initially | B after two |
|---|---:|---:|---:|
| 0 | 54 | 27 | 27 |
| 1 | 18 | 0 | 18 |
| 2 | 6 | 3 | 3 |
| 3 | 2 | 2 | 0 |
| **Total** | **80** | **32** | **48** |

The twenty-point shift is exactly \((48-32)/80\). The conditional odd-wait statements and the nine-to-one mass ratio are correct.

### Companion material, provenance and attribution

- `snapshots.csv`, `waits.csv` and `orbit.csv` agree with the corresponding mathematical results throughout.
- The sampled entries of `bound.csv` agree with \(L(q)\). For a rational \(q=m/n\), the appropriate independent check is \(L=m(n-m)/(n^2+m^2)\). The entries at \(1/3,\ 1/2,\ 2/3\), the two grid points surrounding the maximum, and the symbolic maximum agree.
- `encounters.py` correctly accounts for the implicit row divisor \(\sqrt d\). The AB and AC squared determinants require a divisor \(dD\), while BC requires \(d^2D\). The code uses these factors correctly.
- The JavaScript calculation uses the corresponding common denominator \(4^n\). Its four displayed B forecasts should be \(40\%,20\%,60\%,80\%\) in order. Its contour bundles represent \(32,16,48,64\) shares, respectively. The static HTML and the supplied SVG groupings agree with the equal-thirds calculations.
- The manuscript's `[Assumed]` tags correctly identify the two dynamical premises. The `[Calculated]` tags are appropriate for the conditional mathematical results. The global bound is a derived model result with a complete proof. I found no empirical quantity mislabeled as calculated.
- Cauchy–Binet is named. The absorbing-chain construction and reduced-state prediction are placed in their classical mathematical context. The manuscript acknowledges the earlier proposed contact rule. I found no basis in the supplied material for an accusation of unattributed appropriation.

## 5. Confidence

These probabilities concern correctness within the stated mathematical model. For the assumed rule, the confidence concerns its explicit status and mathematical specification.

| Claim | Confidence | Reason |
|---|---:|---|
| 1. Explicit model premises | 100% | Both governing rules are stated and labeled as assumptions. |
| 2. Normalization and quarter turn | 99.99% | Direct determinant and complex-product expansions agree. |
| 3. Stopped law and two-contact sufficiency | 99.99% | Independent summation reproduces both formulas, including the degenerate case. |
| 4. Full interval and minimax error | 99.99% | The unit-phase construction establishes every endpoint and intermediate value. |
| 5. Return characterization | 99.99% | Exhaustive four-position orbit with the correct positivity condition. |
| 6. Numerical preparations | 99.99% | Direct calculations reproduce all reported principal probabilities. |
| 7. Sharp bound | 99.99% | Independent optimization and the explicit attaining family agree. |
| 8. Total variation formulas | 99.99% | Direct summation verifies the absolute-value and normalization factors. |
| 9. Classical reproduction | 99.99% | The absorbing transitions reproduce each marked probability individually. |
| 10. Determinant compatibility test | 99.99% | The criterion follows by invertible substitution for \(q>0\), with constructive sufficiency. |
| 11. No communication by sorting alone | 99.5% | Valid under fixed preparation and the stipulated lack of control over contacts. |

**Overall confidence: 99.8%.** This is my probability that the manuscript's central mathematical propositions and principal reported numerical examples are jointly correct under the specified law. It excludes empirical validity, priority claims and complete executable verification of every supplied artifact.

## 6. What would change my mind

**Toward greater confidence**

- An executable verification package that reproduces and checks every fixture, including all rounded bound values.
- Independent tests of general complex preparations, phase reparameterization, all return branches and degenerate rates.
- Explicit clarification of the one-sided classical comparison and the constraints on the quoted extreme forecasts.
- For a physical interpretation, a defined experimental implementation with independently calibrated preparations, complete labeled contact histories and a statistical analysis specified before examining the outcomes.

**Toward a less favorable verdict**

- A valid preparation satisfying the stated assumptions whose directly calculated stopped law contradicts the forecast or interval formula.
- A demonstrated inconsistency between the intended physical preparation equivalences and the independent row-phase variation used to establish attainability. Such a restriction would change the model's admissible preparation space.
- A claim that agreement with the two-contact inequality establishes the determinant dynamics against the classical family. The supplied construction already disproves that inference.
- Reproducible evidence that a proposed physical implementation violates the fixed-preparation compatibility inequality after accounting for preparation variation and sampling uncertainty. That would undermine the physical application while leaving the conditional mathematical theorem intact.

## 7. Not checked

- I read the supplied manifest, manuscript, HTML, JavaScript, CSS, Python and four CSV files. I did not execute code, render the webpage, compile the manuscript or verify the manifest hashes.
- I did not independently recompute every rational and twelve-decimal entry in `bound.csv`. Full certification would require an exhaustive arithmetic comparison against the defining function.
- The linked PDF, page-preview images, TeX style package, external repository and linked reproduction instructions were unavailable for comparison.
- I could not verify the cited publications, exact bibliographic details, linked page destinations, or the earlier preprint's implementation of the contact rule. Assessing originality would require those sources and a literature search.
- No experimental records, physical realization, calibration procedure or sampling model were supplied. The empirical validity of the exchange law remains unassessed.
