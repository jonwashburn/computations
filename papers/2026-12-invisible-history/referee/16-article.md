<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T01:21:39.014703+00:00, input_sha256=9af2f1a19f53ce25097c113d2925ae6425275b67bdda2ace0de3a0f2daa352d9 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

The manuscript establishes an exact first-passage law for its stipulated three-participant stochastic process, including sharp bounds, attainability, and a complete classification of probability-restoring miss histories. The central 40%–60% calculation is correct, including its conditioning event. The classical comparison is valid and substantially limits the physical interpretation of the result. No experimental evidence establishes that the stipulated law governs a physical system. The most important remaining weakness is that the companion website independently implements the probability calculation without automated comparison against the extensively tested Python implementation.

## 2. Claims

The common mathematical hypotheses below are a matrix \(H\in\mathbb C^{3\times2}\), \(D=\det(H^\dagger H)>0\), the conditional pair-selection rule (1), and the simultaneous symmetric update (2) with phase \(+i\). The stopped-experiment results additionally assume \(0\le q<1\). When orientations are distinguished, the specified orientation probabilities are equal and the update is identical in either orientation.

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The rows, determinant probabilities, and contact update specify the stochastic process. | ASSUMED | `main.tex` §2, `README.md`, `generated/results.json` | Explicitly stipulated. The conditional interpretation is particularly clear in the README. No physical derivation is supplied. |
| C2 | Pair probabilities normalize, the update preserves \(T\) and the selected determinant, and a BC contact sends \((u,v)\) to \((v,-u)\). | PROVED | §2, equations (1)–(4) | Correct under the common hypotheses. The sign depends on the specified phase and determinant ordering. |
| C3 | The miss count is geometric, the marked exit law is (5), and the partner forecast is (6). At fixed immediate rates, \(S\) determines the entire stopped law. | PROVED | §3, Theorem 1 and equation (7) | Complete for \(0\le q<1\). The hypothesis that the current rows determine successive conditional probabilities is essential. The \(q=0\) case is handled. |
| C4 | At fixed \(a,b,q\), the forecast fills the interval \(M\pm R\), even with \(H_A,T\) fixed. The optimal worst-case absolute prediction error is \(R\). | PROVED | §4, Theorem 2 and following paragraph | The phase construction proves attainability for every original admissible preparation. Degenerate products and zero miss probability are covered. The minimax statement concerns a single point forecast from the shared data. |
| C5 | A positive-probability miss sequence restores all rates and changes the forecast exactly under condition (9). | PROVED | §5, Theorem 3 | Correct for a specified starting matrix. The existential condition and the reversal of \(v\) follow from exhausting the four residues. |
| C6 | The two stated preparations exhibit the claimed two-miss and one-miss forecast changes. | PROVED | §§1, 5, 7 | Direct substitutions under the specified initial rows give all reported fractions. The principal example conditions on at least two initial misses. |
| C7 | For matching immediate probabilities, the sharp shift is bounded by \(L(q)\), with global maximum \((\sqrt2-1)/2\). | PROVED | §6, Theorem 4 | Correct for \(0<q<1\). Both preparations must have identical \(a,b,q\). The construction attains the bound for each such \(q\). |
| C8 | Recording the miss count gives the stated total variation distances and sharp joint bound. | PROVED | §7, Theorem 5 | Correct for two preparations with equal immediate probabilities. Strict improvement requires \(q>0\) and different \(v\). |
| C9 | A classical cycle reproduces every stopped law of the model and shares the global bound. | PROVED | §8, classical comparison, using §3 | The explicit construction suffices. There are four transient positions and two possible exit marks. The common bound uses the specified alternating cycle structure. |
| C10 | The two-contact inequality (12) is necessary and sufficient at fixed rates, and some classical cycles violate it when \(a\ne b\). | PROVED | §8, Corollary 6 | Correct for \(0<q<1\) and rates of an admissible preparation. The converse uses Theorem 2. At \(q=0\), only \(S=a\) is possible. |
| C11 | Observing the stopped law cannot establish the determinant mechanism, and conditioning on a randomly occurring prefix supplies no intervention. | ARGUED | §8, `index.html` | Valid within the stated comparison. Classical observational equivalence follows constructively. No general physical signaling theorem is established or needed. |
| C12 | The supplied software reproduces the manuscript’s numerical results and checks the fixtures. | ARGUED | `README.md`, Python sources, tests, `referee/RUN.txt` | Strong computational support by source inspection and the supplied execution record. Independent execution and exhaustive numerical verification remain outstanding. |

There is no substantive **IDENTIFIED** claim establishing a correspondence between these mathematical rows and measured physical states. The material expressly acknowledges that preparing and observing such states would require additional work. An experimental identification would require independently specified preparations, observable contact records, and successful quantitative predictions with sampling uncertainty accounted for.

## 3. Problems

### P1 — The independent web calculation lacks regression coverage

**Files:** `history.js`, `index.html`, `reproduce.py`, `tests/test_paper.py`, `referee/verify_scope.py`.

The website computes the four sets of probabilities independently using complex arithmetic and a geometric sum. It also contains hard-coded tables, explanatory figures, percentages, and conditional statements.

The numerical reproduction suite neither reads these web files nor executes their calculation. The outer manifest lists them, but the numerical `SHA256SUMS` inventory and reproduction workflow do not include them.

In particular, the README refers to rows 1 and 3 of the interactive table. `verify_scope.py` establishes their mathematical values using `run(I)`. It does not inspect those actual HTML rows.

I independently checked the displayed values and the JavaScript calculation by hand and found agreement. The defect is missing regression coverage, with no demonstrated current numerical discrepancy.

**Fix:** Add a comparison of the four JavaScript outcomes and the static HTML table against the exact Python results. Include the conditional forecasts, the 80-share totals, and the unequal-rate example. Keep this separate from the standard-library-only numerical reproduction if necessary.

### P2 — Make the conditional probability premise explicit in the manuscript

**File:** `main.tex`, §2, immediately following equation (1).

The manuscript says:

> It occurs with probability \(p_{ij}\).

The README supplies the more precise statement:

> After each history, use the current rows to determine the conditional probabilities of the next meeting.

Theorem 1 uses this latter interpretation when multiplying the successive conditional miss probabilities. Marginal one-contact probabilities alone would be insufficient.

The conventional reading of §2 and the explicit README premise resolve the issue. I find no mathematical failure here.

**Fix:** Include the README’s conditional formulation in §2 itself.

### P2 — Clarify the distinction between equal thirds and matching rates

**Files:** `main.tex` and `paper.txt`, abstract.

The abstract says:

> Under the specified law of Exchange Physics, this change is the largest possible at equal probabilities.

Theorem 4 instead addresses:

> two preparations with the same immediate probabilities

and establishes the larger global maximum of approximately 20.71 percentage points.

The abstract is correct when “equal probabilities” means that all three probabilities equal one third. Matching the probabilities across snapshots permits unequal probabilities within each snapshot.

**Fix:** Use the unambiguous formulation already present in `index.html`:

> When all three immediate chances are one third, 40% and 60% are the extremes under this law.

### P2 — Distinguish the plotting extension in the exported curve

**File:** `generated/bound.csv`, final row.

The row at \(q=1\) reports \(L=0\) with the same `[Calculated]` status as the admissible values. The continuous extension is mathematically correct. At that parameter, however, neither partner forecast exists.

The manuscript caption, README, and Python docstring explain this correctly. A reader using the CSV alone loses that distinction.

**Fix:** Include an applicability column or equivalent metadata identifying the final row as a continuous extension.

### Severity summary

I found **no P0 defect**. In particular, I found no false theorem, erroneous sign, missing factor, invalid normalization, or demonstrated disagreement between the principal numerical results and their supplied fixtures.

## 4. What is solid

### 4.1 Independent derivation of the rotation and first-passage law

The normalized determinants use the order \(BA\) and \(CA\). Retaining that order is essential.

The contact matrix is

\[
U=\frac1{\sqrt2}
\begin{pmatrix}
1&i\\
i&1
\end{pmatrix}.
\]

Direct multiplication gives \(U^\dagger U=I\), while

\[
\det U=\frac{1-i^2}{2}=1.
\]

Consequently the embedded row operation preserves \(H^\dagger H\), and multiplication of the selected two-row matrix by \(U\) preserves its determinant. The two-column Cauchy–Binet identity gives

\[
D=\sum_{i<j}|\det(H_i,H_j)|^2.
\]

There is no missing normalization factor associated with the unordered pairs.

Now set \(z=x\bar y\). Under a BC contact,

\[
x'=\frac{x+iy}{\sqrt2},\qquad
y'=\frac{y+ix}{\sqrt2}.
\]

Expanding the first norm gives

\[
\begin{aligned}
2|x'|^2
&=(x+iy)(\bar x-i\bar y)\\
&=a+b+i(\bar z-z)\\
&=a+b+2\operatorname{Im}z.
\end{aligned}
\]

Thus \(|x'|^2=c+v\). Interchanging \(x,y\) gives \(|y'|^2=c-v\).

For the cross term,

\[
\begin{aligned}
2x'\bar y'
&=(x+iy)(\bar y-i\bar x)\\
&=z+\bar z+i(b-a).
\end{aligned}
\]

Therefore

\[
x'\bar y'=\operatorname{Re}z-iu,
\]

and the rotation is exactly

\[
(u',v')=(v,-u).
\]

Every sign and factor agrees with §2 and `encounters.py`.

For a prefix of \(n\) misses, successive conditional probabilities multiply to \(q^n\). If orientations are recorded, summing their probabilities gives \(2^n(q/2)^n=q^n\).

The next-contact exit probabilities are \(c+w_n,c-w_n\). Hence

\[
P(N=n)=2cq^n=(1-q)q^n.
\]

For \(q<1\), these masses sum to one. The partner forecast is

\[
\begin{aligned}
F
&=\sum_{n\ge0}q^n(c+w_n)\\
&=\frac{c}{1-q}
  +\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

The series is absolutely convergent because \(|w_n|\le c\) and \(q<1\). No additional integrability or continuity assumption is required.

Finally,

\[
S=c+u+qc+qv
=\frac{1-q^2}{2}+u+qv,
\]

which gives

\[
F=\frac{S+q^2}{1+q^2}.
\]

The two-contact reduction is exact. No approximation to the infinite waiting tail enters this calculation.

### 4.2 Independent reconstruction of the principal example

For \(H_A=(1,i)\), \(H_B=(1,0)\), \(H_C=(0,1)\),

\[
T=
\begin{pmatrix}
2&i\\
-i&2
\end{pmatrix},
\qquad D=4-1=3.
\]

The normalized determinants are

\[
x=\frac{i}{\sqrt3},\qquad
y=-\frac1{\sqrt3}.
\]

Thus \(a=b=q=1/3\), \(u=0\), and \(v=-1/3\).

The four positions follow directly.

| Prior BC contacts modulo four | \(a\) | \(b\) | \(v\) | \(S\) | \(F\) |
|---:|---:|---:|---:|---:|---:|
| 0 | \(1/3\) | \(1/3\) | \(-1/3\) | \(1/3\) | \(2/5\) |
| 1 | \(0\) | \(2/3\) | \(0\) | \(1/9\) | \(1/5\) |
| 2 | \(1/3\) | \(1/3\) | \(1/3\) | \(5/9\) | \(3/5\) |
| 3 | \(2/3\) | \(0\) | \(0\) | \(7/9\) | \(4/5\) |

These values agree with the manuscript, corresponding JSON entries, and interactive table.

The conditioning distinction is important and correctly handled:

\[
P(N\ge2)=q^2=\frac19,
\]

whereas

\[
P(N=2)=q^2(1-q)=\frac2{27}.
\]

Furthermore,

\[
P(J=B,N\ge2)=F-S=\frac25-\frac13=\frac1{15}.
\]

Consequently,

\[
P(J=B\mid N\ge2)=\frac{1/15}{1/9}=\frac35.
\]

In contrast,

\[
P(J=B\mid N=2)=\frac{1/27}{2/27}=\frac12.
\]

Both quantities are correctly distinguished in the README, tests, and JSON. The probability of one specified pair of orientations is correctly \((1/6)^2=1/36\).

The residual waiting law also follows directly:

\[
P(N-2=n\mid N\ge2)
=\frac{q^{n+2}(1-q)}{q^2}
=q^n(1-q).
\]

The manuscript’s claim about the unchanged distribution of **further** misses is exact.

### 4.3 Independent proof of the interval and sharp maximum

The determinant coordinates satisfy

\[
v^2\le |x\bar y|^2=ab.
\]

At fixed rates, \(F\) is affine in \(v\) with coefficient \(q/(1+q^2)\). This establishes the proposed interval as an upper and lower bound.

For attainment, replacing \(H_B\) by \(\lambda H_B\), with \(|\lambda|=1\), preserves \(H_B^\dagger H_B\), every determinant modulus, and \(H_A\). It sends \(z\) to \(\lambda z\). For \(z\ne0\), the manuscript’s choice

\[
\lambda=\frac{\sqrt{ab-(v')^2}+iv'}{z}
\]

has modulus one and produces the requested imaginary part. If \(ab=0\), the phase construction is unnecessary. If \(q=0\), the forecast is already determined.

This proves the entire interval, including its endpoints. The two-endpoint absolute-error argument then proves the minimax radius.

For matching rates,

\[
|F'-F|
\le\frac{2q\sqrt{ab}}{1+q^2}
\le\frac{q(1-q)}{1+q^2}.
\]

Equality in the second inequality requires \(a=b\). Equality in the upward direction additionally requires \(v=-c\) and \(v'=c\).

The proposed construction gives

\[
D=1+2t^2=\frac1q,\qquad
x=\frac{it}{\sqrt D},\qquad
y=-\frac{t}{\sqrt D},
\]

so \(v=-t^2/D=-c\). Two misses reverse that value with probability \(q^2>0\).

As an independent optimization check,

\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

Its unique zero in \((0,1)\) is \(r=\sqrt2-1\). The derivative changes from positive to negative there. Using \(r^2+2r=1\) gives \(L(r)=r/2\).

The manuscript’s alternative square-completion identity also expands correctly. Its peak forecasts and rounding are consistent:

| Quantity | Independently checked value |
|---|---:|
| Maximizing \(q\) | \(0.414213562373\) |
| Maximum shift | \(0.207106781187\) |
| Lower forecast | \(39.64\%\) |
| Upper forecast | \(60.36\%\) |
| Shift in percentage points | \(20.71\) |

Subtracting the separately rounded endpoint percentages gives 20.72. The reported 20.71 is nevertheless correct because the difference was rounded from its exact value.

The matching-rate hypothesis is indispensable. Positions 1 and 3 in the preceding table have identical \(q\) and forecast difference \(3/5\), exceeding \(L(1/3)=1/5\). The companion scope test correctly exercises this distinction.

### 4.4 Return histories and total variation

Iterating the rotation produces

\[
(u,v),\quad(v,-u),\quad(-u,-v),\quad(-v,u).
\]

Equality of the first coordinate with the original \(u\) requires respectively no restriction, \(u=v\), \(u=0\), or \(u=-v\). In each of the last three cases the second coordinate becomes \(-v\).

A forecast change then requires \(qv\ne0\). This proves both directions of Theorem 3, including positive reachability.

For Theorem 5, even miss counts contribute zero because the two preparations share \(u\). At odd count \(2k+1\), the two absolute partner-mass differences sum to \(2q^{2k+1}\Delta\). The factor of two cancels the defining factor \(1/2\) in total variation:

\[
D_{\rm joint}
=\sum_{k\ge0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

The binary-partner distance is

\[
D_{\rm partner}=|F'-F|
=\frac{q\Delta}{1+q^2}.
\]

The sharp joint bound follows from \(\Delta\le2\sqrt{ab}\le1-q\).

At equal thirds, the residue masses are

\[
\frac{(1-q)q^j}{1-q^4}
=\frac1{80}(54,18,6,2).
\]

The two B contributions are respectively \((27,0,3,2)\) and \((27,18,3,0)\). Their totals are 32 and 48. The partner and joint distances are \(16/80=1/5\) and \(20/80=1/4\). All factors agree with `generated/waits.csv`.

### 4.5 Classical comparison and exclusion test

For the unrestricted classical cycle, nonnegative exits require

\[
|u|\le c,\qquad |v|\le c.
\]

The determinant model further requires

\[
v^2\le ab=c^2-u^2.
\]

Consequently every determinant-model stopped law is reproduced by the classical cycle. Whenever \(a\ne b\), choosing \(v=c\) gives a valid classical cycle outside the determinant constraint. Positive \(q\) makes this difference observable through \(S\).

The bound \(L(q)\) for the classical comparison depends on retaining the four-position imbalance pattern \(u,v,-u,-v\). The manuscript specifies that pattern. The result does not extend automatically to arbitrary finite-state classical processes.

For the unequal example, direct evaluation gives

\[
D=7,\quad
x=\frac{1-2i}{\sqrt7},\quad
y=-\frac1{\sqrt7},\quad
u=v=\frac27.
\]

The initial and successor forecasts are \(41/50\) and \(37/50\). Their respective two-contact probabilities are \(40/49\) and \(36/49\).

Inverting the two-contact equation yields

\[
v=\frac{S-a-qc}{q}.
\]

Squaring and applying the determinant constraint gives precisely

\[
(S-a-qc)^2\le q^2ab.
\]

The phase construction proves sufficiency. Here the resulting interval is

\[
\frac{38-\sqrt5}{49}
\le S\le
\frac{38+\sqrt5}{49}.
\]

The alternative \(41/49\) exceeds the upper endpoint by

\[
\frac{3-\sqrt5}{49}
\approx0.015590449439.
\]

The quoted squared-coordinate excess \(4/49\) and the JSON endpoint roundings also agree.

This is a valid one-directional model exclusion criterion. Passing it provides no unique identification of the determinant mechanism.

### 4.6 Software, provenance, and attribution

The following implementation details withstand source inspection:

- `encounters.py` correctly accounts for the implicit denominator \(\sqrt{2^n}\). The AB and AC squared determinants require denominator \(2^nD\), while BC requires \(2^{2n}D\).
- The row-based calculation checks the full scaled Gram matrix, both orientations, and the four-step recurrence. The geometric-tail calculation is a meaningful independent comparison with the closed forecast.
- `tables.py` constructs separate reference snapshots and uses a different grid formula for the curve. The rational grid identity is \(L(i/600)=i(600-i)/(600^2+i^2)\).
- The irrational maximum belongs between \(248/600\) and \(249/600\). The supplied grid places it correctly, giving 601 rational grid points and one additional peak.
- `history.js` correctly rescales all determinant weights to a common denominator \(4^n\). Its four-position mass formula reduces algebraically to \(80(1-q)q^k/(1-q^4)\).
- The tests cover zero products, impossible conditioning, the zero miss rate, singular Gram input, sign changes, altered event descriptions, and unequal-rate comparisons.
- The manuscript and extracted PDF text agree on the substantive formulas, examples, theorem hypotheses, and reported numerical results.
- The `[Assumed]` and `[Calculated]` distinctions are generally appropriate. The bounds are derived mathematical quantities. They are not presented as experimental measurements.
- Cauchy–Binet is honestly named. Absorbing chains and lumpability are attributed to standard references. The contact rule is attributed to a prior preprint. I found no internal evidence of a standard theorem being falsely claimed as original.

## 5. Confidence

The probabilities below concern the propositions in Section 2 within their stated scope.

| Claim | Confidence | Reason |
|---|---:|---|
| C1 | 100% | The formal process is explicitly stipulated and mathematically well-defined. This assigns no empirical probability to its physical applicability. |
| C2 | 99.99% | Direct determinant and complex-conjugation calculations establish the identities. |
| C3 | 99.99% | Independently summed the absolutely convergent exit law and checked the boundary case. |
| C4 | 99.99% | The unit-modulus construction gives every required value while preserving the specified shared information. |
| C5 | 99.99% | Four algebraic cases exhaust all finite miss histories. |
| C6 | 99.99% | Both examples and the distinct conditioning events check exactly. |
| C7 | 99.99% | Independent differentiation, the manuscript’s identity, and the attaining construction agree. |
| C8 | 99.99% | Direct evaluation of the absolute mass differences verifies both denominators and normalization. |
| C9 | 99.99% | The stated classical transition probabilities explicitly generate the same marked exit masses. |
| C10 | 99.99% | Inversion of the affine statistic and the phase construction prove necessity and sufficiency. |
| C11 | 99.9% | The observational equivalence is explicit, and the process supplies no control over the selected prefix. |
| C12 | 98% | Detailed static agreement and a positive supplied execution record, without independent execution or exhaustive fixture comparison. |

**Overall confidence: 99%.** This is my probability that the manuscript’s central conditional mathematical results, its headline numerical examples, and the substantive numerical companion agree as presented. It excludes physical applicability, historical priority, and byte-for-byte reproducibility.

## 6. What would change my mind

### Toward stronger acceptance

- Independent execution of the supplied reproduction workflow, including verification of all curve entries and regenerated fixtures.
- Automated agreement between the JavaScript implementation, displayed HTML results, and exact Python calculations.
- For a physical interpretation, an independently defined preparation and measurement procedure followed by quantitative tests of the marked exit law and two-contact constraint, with uncertainty in all estimated probabilities included.

Even successful stopped-experiment observations would leave the exhibited classical explanation available. Stronger physical identification would require additional observables or interventions distinguishing the competing mechanisms.

### Toward rejection

- An admissible preparation under the stipulated update that violates the rotation, forecast interval, return classification, or marked law.
- A pair of preparations with identical **all three** immediate probabilities violating the sharp forecast bound.
- An attainable \(S\) outside (12), or an admissible value inside (12) for which the phase construction fails.
- A reproducible disagreement between the manuscript and calculated fixtures affecting a central result.
- Evidence that the claimed stochastic law was intended to specify only unconditional one-contact marginals. That interpretation would invalidate the multiplication of successive conditional probabilities.

An experimental violation of the bound under properly controlled conditions would reject the proposed physical model. The conditional mathematical theorems would remain valid.

## 7. Not checked

- **Execution.** No tools were used. I did not run Python, JavaScript, the reproduction workflow, or the tests. `referee/RUN.txt` reports 20 successful tests, eight rejected scope alterations, and matching generated files. That record was supplied to me.
- **Exhaustive fixture arithmetic.** I inspected the supplied curve and checked its generating formula, significant points, peak placement, and endpoint conventions. I did not independently recompute every decimal in all 602 rows.
- **File integrity.** I did not recompute the manifest hashes or establish the provenance of the supplied execution record. Original files and an independent verification run would be required.
- **Rendered output.** I compared `main.tex` with `paper.txt`. I could not verify the binary PDF, font assets, rendered page images, graphical placement, or actual browser behavior.
- **External references and novelty.** The referenced works were not supplied in full. I could not verify their bibliographic details, linked locations, exact contents, or priority relative to this manuscript. No conclusion about originality follows from this review.
- **Physical realization.** No experimental protocol, measured data, state-preparation calibration, or sampling analysis was supplied. The physical applicability of the determinant law remains untested.
