<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T01:12:41.113324+00:00, input_sha256=9ebf4c07117a2eed5d1b080f809e2546a46b62daf701ec7508b7aed18640d0b2 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

The manuscript establishes a correct collection of exact results for the stopped stochastic process defined by its two explicit assumptions. The 40% to 60% example, the attainable interval, the return criterion, both sharp bounds, and the classical comparison survive independent mathematical reconstruction. The companion calculations provide a useful exact-arithmetic reference implementation. The work establishes neither a physical realization of the exchange law nor a means of identifying that law uniquely from the proposed observations, and the manuscript acknowledges both limitations. The most important remaining issue is that the additional tests protecting the hypotheses of the theorems are outside the documented reproduction workflow. I found no stop-ship mathematical defect.

## 2. Claims

The following common hypotheses apply throughout the table. There are three participants with rows in \(\mathbb C^2\), assembled into \(H\), with \(T=H^\dagger H\) and \(D=\det T>0\). At each history the conditional pair probabilities are given by equation (1), and the selected rows undergo equation (2). Orientations, when distinguished, split the probability equally and produce identical updates. For stopped partner laws the standing restriction is \(0\le q<1\).

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | Squared normalized minors determine encounter probabilities, and encounters apply a symmetric unitary with phase \(+i\). | ASSUMED | `main.tex` §2, (1)–(2), `README.md` | Both premises are explicitly admitted. They specify the process. No physical derivation is supplied or claimed. |
| C2 | The probabilities normalize, a miss preserves \(H_A,T,q\), and the remaining coordinates rotate by \((u,v)\mapsto(v,-u)\). | PROVED | §2, (3)–(4) | Correct for every admissible \(H\). Cauchy–Binet, unitarity and the complex cross terms give the stated results. |
| C3 | The miss count is geometric, the joint stopped law is equation (5), and the partner forecast is equation (6). | PROVED | §3, Theorem 1 | Correct for the common hypotheses and every integer \(n\ge0\). The case \(q=0\) is addressed. |
| C4 | At fixed immediate rates, the single two-contact probability \(S\) determines the entire stopped law. | PROVED | §3, (7) and subsequent paragraph | Correct. For \(q>0\), \(S\) determines \(v\). For \(q=0\), the later cycle is unreachable. |
| C5 | At fixed \(a,b,q\), the full forecast interval is \([M-R,M+R]\), even with \(H_A,T\) fixed. Its midpoint minimizes worst-case absolute error. | PROVED | §4, Theorem 2 and following argument | Correct for any existing admissible preparation with \(q<1\). The rephasing construction proves attainability, including the degenerate cases through separate treatment. |
| C6 | A positive-probability sequence of misses restores all rates and changes the forecast exactly under condition (9). | PROVED | §5, Theorem 3 | Correct for a specified initial \(H\). Exhaustion of the four orbit positions proves necessity and sufficiency. |
| C7 | The two specified preparations give the reported two-miss and one-miss examples, including the 40% to 60% shift. | PROVED | §§1, 5, 7, Tables 1 and 3 | Correct for the stated rows. Conditioning on a prefix is essential. The example calculations and supplied fixtures agree. |
| C8 | The sharp matching-rate forecast difference is bounded by \(L(q)\), with unique maximizing miss probability \(\sqrt2-1\). | PROVED | §6, Theorem 4 | Correct for two preparations sharing all three immediate rates with \(0<q<1\). Attainment at each \(q\) is explicitly constructed. |
| C9 | Observing the count together with the partner gives the stated total variation distance and sharp bound. | PROVED | §7, Theorem 5 | Correct for two preparations with equal immediate rates and \(q<1\). The sharp bound is over preparations at fixed \(q\). |
| C10 | A classical four-position process reproduces every stopped law considered, and the same global forecast bound holds for the specified larger cycle family. | PROVED | §8, classical comparison | Correct by construction, with constant \(q\) and the prescribed alternating imbalance sequence. There are four transient positions and two possible exit labels. |
| C11 | The two-contact inequality is necessary and sufficient for compatibility, and unequal AB and AC rates permit classical violations. | PROVED | §8, Corollary 6 | Correct at fixed attainable rates with \(0<q<1\). The \(q=0\) case is separately stated. The numerical violation is genuine. |
| C12 | Selecting histories afterward supplies no mechanism for imposing them or communicating through that selection alone. | ARGUED | §8, scope paragraph, `index.html` | Valid within the stated random-contact experiment. No controlled intervention or general physical signalling theorem is established. |

There is no substantive **IDENTIFIED** claim supported by experimental evidence in the supplied material. The assignment of amplitudes and encounter probabilities is a model premise. Testing a physical identification would require independently reproducible preparations, observed pair histories and statistical uncertainty estimates.

## 3. Problems

### P1 — The standard reproduction workflow omits the dedicated hypothesis tests

**Files:** `reproduce.py`, `referee/verify_scope.py`, `SHA256SUMS`, `README.md`, `referee/RUN.txt`.

The additional scope verifier is scientifically valuable. It protects against changes that preserve the displayed formulas while making their statements false.

For example, Theorem 4 requires

> “For two preparations with the same immediate probabilities and \(0<q<1\)”

The scope verifier deliberately substitutes

> “For two preparations with the same miss probability and \(0<q<1\)”

That substitution produces a false theorem. The equal-thirds orbit itself supplies a counterexample. Positions 1 and 3 have the same \(q=1/3\), but their partner forecasts differ by \(3/5\), exceeding \(L(1/3)=1/5\).

The ordinary source comparison does not specifically bind this hypothesis to Theorem 4. The separate verifier does. However, `reproduce.py` neither copies nor invokes `referee/verify_scope.py`, the reproduction checksum inventory omits it, and the supplied execution record contains no report of its eight substitution tests.

The original checksums protect the distributed text against alteration. They do not provide this semantic regression protection when a revised manuscript receives updated checksums.

**Fix:** Incorporate the scope tests into the standard test suite or explicitly invoke and inventory the separate verifier. Include its results in the reproduction record.

### P2 — State the conditional probability premise directly in the manuscript

**Location:** `main.tex` §2, equation (1).

The manuscript says

> “It occurs with probability \(p_{ij}\).”

The README is more precise.

> “After each history, use the current rows to determine the conditional probabilities of the next meeting.”

The latter is the premise needed to multiply successive miss probabilities and obtain \(q^n\). The intended interpretation is clear from the manuscript as a whole, and the README explicitly confirms it. I do not regard this as a broken proof.

**Fix:** Put the README's conditional formulation directly into §2. This excludes any interpretation in terms of marginal encounter probabilities alone.

### P2 — The conditional certainty at odd counts is specific to the chosen preparation

**Location:** `main.tex` §7, immediately before Table 3.

The text says

> “At equal thirds, dividing (5) by \(\mathbb P(N=n)\) gives the following conditional chances of B.”

The preceding context identifies the two snapshots, but equal thirds alone do not imply the entries in Table 3. Theorem 2 explicitly allows an entire interval.

For example, \(H_A=(1,1)\), \(H_B=(1,0)\), \(H_C=(0,1)\) gives equal thirds with \(u=v=0\). Every conditional partner probability is then \(1/2\), including at odd counts.

**Fix:** Specify that the table concerns the equal-thirds preparation of §5 and its two-miss successor, with \(v=\mp1/3\).

### P2 — The endpoint convention is absent from the curve fixture itself

**Location:** `generated/bound.csv`, final row.

The entry at \(q=1\) gives \(L=0\) under the same `[Calculated]` label as the interior values. This is the correct continuous extension of the plotted function. A first-partner forecast does not exist there.

The manuscript, README and Python function documentation all explain the distinction correctly.

**Fix:** Add an endpoint-status field or accompanying machine-readable metadata if the curve is intended for independent reuse.

### Scope, attribution and provenance assessment

I found no materially misleading difference between the abstract and the proofs.

The abstract's claim that

> “this change is the largest possible at equal probabilities”

is supported by Theorems 2 and 4. The more general numerical maximum is correctly qualified in §6 by

> “at matching rates”.

The abstract's classical comparison is also supported by the explicit construction in §8. Its scope is the stopped experiment. The broader wording on the webpage remains tied to that experiment.

The standard ingredients are recognizable and reasonably attributed. Cauchy–Binet is named, absorbing chains and lumpability are referenced, and the contact rule is attributed to an earlier preprint. I found no explicit attempt to claim the underlying standard identities as original discoveries.

The `[Assumed]` and `[Calculated]` distinctions are generally accurate. The bounds are derived mathematical consequences of an assumed model, so `[Calculated]` is appropriate in this setting. They are never presented as measured physical bounds.

## 4. What is solid

### 4.1 Independent reconstruction of the normalization and quarter turn

The selected-row transformation is

\[
U=\frac1{\sqrt2}
\begin{pmatrix}
1&i\\
i&1
\end{pmatrix}.
\]

Direct multiplication gives

\[
U^\dagger U=I,\qquad
\det U=\frac{1-i^2}{2}=1.
\]

Consequently the full Gram matrix is preserved. The selected two-row determinant is preserved as well.

Cauchy–Binet gives

\[
D=\sum_{i<j}|\det(H_i,H_j)|^2,
\]

so division by \(D\) normalizes the three unordered-pair probabilities exactly. There is no additional factor of two.

Set \(z=x\overline y\). Following a BC contact,

\[
x'=\frac{x+iy}{\sqrt2},\qquad
y'=\frac{y+ix}{\sqrt2}.
\]

Expanding,

\[
\begin{aligned}
|x'|^2
&=\frac{a+b+i(\overline z-z)}2\\
&=\frac{a+b}{2}+\Im z=c+v,
\\
|y'|^2&=c-v.
\end{aligned}
\]

The remaining cross term is

\[
\begin{aligned}
x'\overline{y'}
&=\frac{z+\overline z-ia+ib}{2}\\
&=\Re z-iu.
\end{aligned}
\]

Thus

\[
u'=v,\qquad v'=-u.
\]

**Finding:** Every sign and normalization factor in equations (1)–(4) holds. In particular, the convention \(x=d_{BA}\), \(y=d_{CA}\) is consistent throughout the calculation and the Python implementation.

### 4.2 Independent reconstruction of the stopped law

The conditional probability of another miss after any miss prefix remains \(q\). Therefore

\[
\mathbb P(N\ge n)=q^n.
\]

The exit probabilities at position \(n\) are \(c+w_n\) and \(c-w_n\). Hence

\[
\mathbb P(N=n,J=B)=q^n(c+w_n),
\]

and similarly for C. Adding gives

\[
\mathbb P(N=n)=2cq^n=(1-q)q^n.
\]

The total mass is one for \(q<1\).

Summing the B probabilities in blocks of four,

\[
\begin{aligned}
F
&=\frac{c}{1-q}
+\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+
\frac{(1-q^2)(u+qv)}{1-q^4}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

All series converge absolutely on the stated domain.

The two-contact event has probability

\[
\begin{aligned}
S&=a+q(c+v)\\
&=\frac{1-q^2}{2}+u+qv.
\end{aligned}
\]

It follows that

\[
F=\frac{S+q^2}{1+q^2}.
\]

**Finding:** Equations (5)–(7) hold exactly. No independence assumption beyond the specified conditional transition law is needed. There is no missing exit factor.

### 4.3 Independent reconstruction of the 40% to 60% example

With the stated coordinate rows for B and C,

\[
\det(H_B,H_A)=i,\qquad
\det(H_C,H_A)=-1,\qquad
\det(H_B,H_C)=1.
\]

Thus \(D=3\), \(a=b=q=1/3\), and

\[
x\overline y=-i/3.
\]

The orbit gives the following quantities.

| Prior misses | \(u\) | \(v\) | \(p_{AB}\) | \(p_{AC}\) | \(F\) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | \(-1/3\) | \(1/3\) | \(1/3\) | \(2/5\) |
| 1 | \(-1/3\) | 0 | 0 | \(2/3\) | \(1/5\) |
| 2 | 0 | \(1/3\) | \(1/3\) | \(1/3\) | \(3/5\) |
| 3 | \(1/3\) | 0 | \(2/3\) | 0 | \(4/5\) |

A direct conditional calculation confirms the central result:

\[
\mathbb P(N\ge2)=\frac19,
\]

\[
\mathbb P(J=B,N\ge2)
=\frac25-\frac13=\frac1{15},
\]

\[
\mathbb P(J=B\mid N\ge2)
=\frac{1/15}{1/9}=\frac35.
\]

By comparison,

\[
\mathbb P(N=2)=\frac2{27},
\qquad
\mathbb P(J=B\mid N=2)=\frac12.
\]

The distinction between the two conditioning events is handled correctly throughout the supplied material.

For a specified pair of orientations the prefix probability is

\[
(1/6)^2=1/36.
\]

The four waiting-time residue masses are

\[
\frac{2/3}{1-1/81}
\left(1,\frac13,\frac19,\frac1{27}\right)
=\frac1{80}(54,18,6,2).
\]

Multiplication by the conditional B probabilities gives

\[
(27,0,3,2),\qquad (27,18,3,0).
\]

Their sums are 32 and 48, precisely the reported shares.

**Finding:** The percentages, conditioning, orientation factor, waiting-time table, illustrations and numerical fixtures agree.

### 4.4 Full interval and return criterion

The determinant constraint is

\[
|x\overline y|^2=ab,
\]

which implies

\[
|v|\le\sqrt{ab}.
\]

Multiplying \(H_B\) by a unit scalar rotates \(x\overline y\) freely while preserving all immediate probabilities, \(H_A\), and \(T\). The manuscript's explicit scalar has modulus one and produces the requested imaginary part.

This proves the entire interval, including sufficiency. No assumption about the accessibility of arbitrary rephasings through missed encounters is needed, because Theorem 2 varies preparations freely.

For actual missed encounters, the four orbit positions give the three nontrivial return conditions

\[
u=v,\qquad u=0,\qquad u=-v.
\]

In each case the returned second coordinate is \(-v\). Therefore the signed forecast change is

\[
F'-F=-\frac{2qv}{1+q^2}.
\]

It is nonzero precisely when \(qv\ne0\). Positive probability of the required nonempty prefix follows from \(q>0\).

**Finding:** Theorems 2 and 3 correctly distinguish preparation freedom from dynamical reachability. The midpoint minimax argument also holds for absolute error.

### 4.5 Sharp maximum and total variation

The interval diameter is

\[
\frac{2q\sqrt{ab}}{1+q^2}.
\]

Since \(a+b=1-q\), AM–GM gives the claimed upper bound

\[
L(q)=\frac{q(1-q)}{1+q^2}.
\]

The construction \(H_A=(t,it)\), with \(t^2=(1-q)/(2q)\), gives

\[
D=1+2t^2=1/q,\qquad
a=b=t^2/D=c,\qquad v=-c.
\]

Two misses reverse \(v\), attaining the bound.

Independently differentiating,

\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

There is exactly one critical point in \((0,1)\), namely \(r=\sqrt2-1\). The derivative changes from positive to negative there. Also \(r(r+2)=1\), which verifies the manuscript's exact identity

\[
\frac r2-L(q)
=\frac{(r+2)(q-r)^2}{2(1+q^2)}.
\]

The maximum is approximately \(0.207106781187\). The corresponding endpoints round to 39.64% and 60.36%. The difference computed before rounding is 20.71 percentage points. These printed values are mutually consistent.

For total variation, at each odd \(n\) the two partner differences have equal magnitude \(q^n\Delta\) and opposite signs. The factor \(1/2\) in total variation cancels the two contributions. Thus

\[
D_{\rm joint}
=\sum_{k\ge0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

The binary partner distance is directly

\[
D_{\rm partner}
=\frac{q\Delta}{1+q^2}.
\]

The maximum joint distance follows from \(\Delta\le1-q\). The first example yields \(1/4\) and \(1/5\), respectively.

**Finding:** Theorem 4, Theorem 5, the equality constructions, the rounding and the total variation normalization are correct.

### 4.6 Classical comparison and the unequal-rate example

For the second preparation,

\[
x=\frac{1-2i}{\sqrt7},\qquad
y=-\frac1{\sqrt7}.
\]

Consequently,

\[
(a,b,q,c,u,v)=
\left(\frac57,\frac17,\frac17,\frac37,\frac27,\frac27\right).
\]

One miss takes \(v\) to \(-2/7\) while preserving \(u\). Direct substitution gives

\[
S=\frac{40}{49},\quad
S'=\frac{36}{49},\quad
F=\frac{41}{50},\quad
F'=\frac{37}{50}.
\]

At fixed rates,

\[
S-a-qc=qv.
\]

The determinant constraint therefore gives precisely

\[
(S-a-qc)^2\le q^2ab.
\]

The attainable interval for \(S\) is

\[
\left[
\frac{38-\sqrt5}{49},
\frac{38+\sqrt5}{49}
\right].
\]

The unrestricted cycle choice \(v=c=3/7\) yields \(S=41/49\), exceeding the upper endpoint by

\[
\frac{3-\sqrt5}{49}
\approx0.015590449439.
\]

The excess in squared imbalance is \(4/49\), as reported.

More generally,

\[
c^2-ab=\frac{(a-b)^2}{4}.
\]

Whenever \(a\ne b\), the nonnegative classical cycle permits strictly greater \(|v|\) than the determinant construction. For \(q>0\), this produces a strictly larger set of \(S\) values.

**Finding:** The stated separation is exact and genuinely two-sided as a model compatibility criterion. Empirically, a violation could reject the combined model under the stipulated preparation conditions. Agreement would leave the classical reproduction available.

### 4.7 Companion implementation and supplied forms

The Python calculations correctly account for the accumulated row denominator \(\sqrt{2^n}\). In `read_rows`, the AB and AC squared determinants require denominator \(2^nD\), while BC requires \(2^{2n}D\). The implementation makes this distinction correctly.

The JavaScript independently uses the equivalent common-denominator calculation. At position \(n\), its AB and AC numerator weights acquire a factor \(2^n\), while the BC weight is already on the common scale. The four-position example remains well within exact integer representation for the intermediate quantities used.

The Python implementation also contains useful independent checks:

- Gram-matrix preservation at each algebraic step.
- Direct four-term summation with the geometric tail.
- Independent fixture expectations and decimal rounding calculations.
- Explicit tests for impossible conditioning, zero products, invalid probabilities and vanishing Gram determinant.
- Mutations of signs, inequalities, event descriptions, labels and generated values.

The supplied `paper.txt` agrees substantively with `main.tex` on the mathematical statements, displayed results and tables. I found no numerical conflict in the independently reconstructed entries of `snapshots.csv`, `orbit.csv`, `waits.csv` or `results.json`.

The curve fixture's formula, sampling convention, inserted irrational maximum and checked representative entries are consistent with the manuscript.

## 5. Confidence

The probabilities below concern the claims within their stated mathematical scope.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 100% | These premises are explicitly stipulated. This assigns no probability to their physical truth. |
| C2 | 99.99% | Direct reconstruction verifies the determinant, unitarity and cross-term signs. |
| C3 | 99.99% | Independent geometric summation gives the same normalized joint law and forecast. |
| C4 | 99.99% | The inversion is elementary and the zero-rate case is handled. |
| C5 | 99.99% | The explicit rephasing construction proves every intermediate value is attained. |
| C6 | 99.99% | Four orbit positions exhaust all possible miss histories relevant to the claim. |
| C7 | 99.99% | Independent determinant, conditional probability and residue calculations agree. |
| C8 | 99.99% | Both the equality construction and an independent derivative calculation succeed. |
| C9 | 99.99% | The absolute differences and geometric sums give the reported factors exactly. |
| C10 | 99.99% | The classical transition probabilities explicitly reproduce each stopped path mass. |
| C11 | 99.99% | Necessity, sufficiency and the strict unequal-rate separation follow algebraically. |
| C12 | 99.5% | Postselection alone supplies no controllable input in the stated process. |

**Work as a whole: 99.8%.**

This is my probability that the central mathematical conclusions and reported example results are correct under the stipulated stochastic model. It does not include empirical validity, priority, externally hosted material or independent certification of every distributed file.

## 6. What would change my mind

**Toward greater confidence**

- Independent execution of the complete reproduction workflow, including the separate scope verifier, with the distributed outputs compared byte for byte.
- A reproduction record explicitly covering the additional hypothesis mutations.
- Independent verification of the cited source for the update rule and of the manuscript's relationship to previous work.
- For any future physical interpretation, a reproducible preparation and measurement protocol with uncertainty analysis for the immediate rates and two-contact event.

**Toward rejection or narrowed acceptance**

- An admissible preparation whose directly computed update contradicts equation (4), or whose stopped law violates the reconstructed formulas.
- A demonstration that the intended preparation space imposes additional restrictions forbidding the unit-row rephasings used in Theorem 2.
- Evidence that the intended encounter probabilities are only marginal probabilities and need not hold conditionally after each history.
- Extension of the matching-rate bounds to preparations sharing only \(q\). The supplied orbit already disproves that extension.
- A claim that satisfying the two-contact inequality identifies the exchange mechanism uniquely. The manuscript's own classical construction would contradict it.
- A verified discrepancy between the distributed numerical fixtures and independent recalculation.

A physical observation outside the two-contact interval, with preparation and sampling uncertainties adequately controlled, would count against the proposed physical applicability of the combined assumptions. It would leave the conditional mathematical derivation intact.

## 7. Not checked

- **Execution and checksums.** I read the source, inventories and supplied execution record. I did not execute Python, run the tests, recompute file hashes or independently authenticate the execution record.
- **Complete numerical grid.** I checked the generating formula, significant entries and representative rational values. I did not independently recompute all 602 curve entries and every printed decimal.
- **Rendered publication.** I compared the TeX with the extracted PDF text. I did not independently inspect the binary PDF, page renderings, fonts, publisher mark or browser rendering.
- **Interactive behavior.** I inspected the JavaScript, HTML and CSS statically. Browser execution, keyboard behavior and accessibility across actual devices remain unverified.
- **External references and priority.** The referenced publications and linked repositories were not included as source texts. Their contents, bibliographic accuracy, accessibility and implications for originality require independent inspection.
- **Physical applicability.** No experimental observations, preparation apparatus, measurement model or sampling data were supplied. The material permits no independent assessment of whether any physical system obeys the proposed exchange law.
