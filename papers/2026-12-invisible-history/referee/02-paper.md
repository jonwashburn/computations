<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T00:22:35.638920+00:00, input_sha256=e33003fcfb90d451ad8d3c06c671c51c30a355114bbe1a3efe88c9899a2188ef -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: N/A (pure theory)

The manuscript establishes its principal mathematical results under the explicitly assumed determinant probabilities and symmetric complex contact rule. The first-partner law, attainable interval, historical return criterion, sharp displacement bound, total variation formulas and two-contact compatibility test are correct. The supplied numerical results agree with my independent calculations. The analysis establishes no empirical law of physics, and the manuscript substantially acknowledges this limitation. The most important revision concerns an insufficiently qualified statement about the extreme forecasts at the maximum of the displacement bound.

## 2. Claims

Throughout this report, the base model means a complex \(3\times2\) matrix \(H\), with \(T=H^\dagger H\), \(D=\det T>0\), conditional pair-selection probabilities given by the squared normalized determinants, and the specified symmetric \(+\mathrm i\) update acting on the selected rows. I understand the selection probabilities as the transition probabilities at each successive contact, conditional on the current preparation.

| Claim | Support | Location | Assessment |
|---|---|---|---|
| C1. The determinant probabilities and symmetric contact update specify the proposed process. | ASSUMED | `main.tex` §2, equations (1)–(2) | Explicitly admitted. Equal orientation probabilities are an additional explicit assumption. No physical derivation is supplied. |
| C2. The probabilities normalize, the update preserves \(T\) and the selected determinant, and a miss sends \((u,v)\) to \((v,-u)\). | PROVED | §2, equations (1)–(4) | Valid for every preparation in the base model. The normalization, conjugation and signs are correct. |
| C3. A's waiting count is geometric, the marked exit probabilities have the stated four-periodic form, and \(F=\tfrac12+(u+qv)/(1+q^2)\). The two-contact probability \(S\) determines the entire stopped law at fixed immediate rates. | PROVED | §3, Theorem 1 and equations (5)–(7) | Requires the base model and \(0\le q<1\). The proof handles \(q=0\) separately and excludes \(q=1\) correctly. |
| C4. The full forecast interval is \(M\pm R\), including when A's row and \(T\) are fixed. Its midpoint is minimax under absolute error. | PROVED | §4, Theorem 2 and following argument | Requires an admissible initial preparation with \(q<1\) and fixed \(a,b,q\). The phase construction proves attainability, including the degenerate cases. |
| C5. A positive-probability history consisting entirely of misses can restore the immediate rates while changing \(F\) exactly under the stated return criterion. | PROVED | §5, Theorem 3 | Requires a specified starting preparation, \(q<1\), and existence of a finite miss sequence. The four residue classes exhaust all possibilities. |
| C6. The equal-thirds example moves from \(2/5\) to \(3/5\) after two misses. The unequal example moves from \(41/50\) to \(37/50\) after one. | PROVED | §§1 and 5, Tables 1–2 | Correct for the two specified preparations. The post-history forecasts are conditional probabilities. All corresponding supplied snapshot values agree. |
| C7. The largest displacement at fixed immediate rates is \(2q\sqrt{ab}/(1+q^2)\). Maximizing over rates at fixed \(q\) gives \(L(q)\), whose unique maximum is \((\sqrt2-1)/2\). | PROVED | §6, Theorem 4 | Requires two preparations with identical immediate rates and \(0<q<1\). The equality construction and maximization are correct. A subsequent sentence needs qualification. |
| C8. The partner and joint total variation distances are \(q\Delta/(1+q^2)\) and \(q\Delta/(1-q^2)\), with sharp joint bound \(q/(1+q)\). | PROVED | §7, Theorem 5 | Requires two preparations in the base model with identical immediate rates, \(0\le q<1\), and \(\Delta=|v'-v|\). Correct, including the factor of one-half in total variation. |
| C9. A classical four-position absorbing chain reproduces the stopped experiment and obeys the same global displacement bound. | ARGUED | §8, “A classical comparison” | The explicit prose construction is sufficient and valid for \(0\le q<1\), \(|u|,|v|\le c\), with the specified cyclic transitions. The bound is specific to that family of cycles. |
| C10. At fixed admissible rates, the determinant model permits precisely the two-contact probabilities satisfying \((S-a-qc)^2\le q^2ab\). | PROVED | §8, Corollary 6 | Requires \(0<q<1\) and the base model. Necessity and sufficiency both follow. The stated \(q=0\) extension is correct. The unequal-rate exclusion is genuine. |

There is no independently established **IDENTIFIED** claim connecting the complex rows to measured physical degrees of freedom. The manuscript treats that connection as an experimental question. A physical interpretation would require a reproducible mapping from preparations to rows and independently observable contact sequences.

None of the mathematical proofs conceals its conclusion inside an assumption. The assumptions do, however, specify essentially all of the distinctive dynamics. The conclusions inherit that dependence.

## 3. Problems

### P1 — The statement about extreme forecasts at the maximizing miss probability needs qualification

**File and location:** `main.tex`, §6, paragraph below the figure.

The manuscript states:

> The extreme forecasts at \(r\) are \(1/2-r/4\) and \(1/2+r/4\), about \(39.64\%\) and \(60.36\%\).

The proof establishes a more specific result:

> For an upward change, equality with \(L(q)\) requires and suffices that \(a=b\) and the second coordinate move from \(-c\) to \(c\).

The quoted forecasts are the endpoints for a pair of preparations attaining the maximum displacement. Fixing \(q=r\) alone permits forecasts outside those endpoints.

For example, take \(q=r\), \(a=1-r\), \(b=0\). This is realized by

\[
H_B=(1,0),\qquad H_C=(0,1),\qquad
H_A=\left(0,\sqrt{\frac{1-r}{r}}\right).
\]

Then \(u=c\), \(v=0\), and

\[
F=\frac12+\frac{1-r}{2(1+r^2)}
=\frac34.
\]

Interchanging B and C gives \(F=1/4\).

Indeed, holding only \(q\) fixed gives the constraint

\[
u^2+v^2\le c^2,
\]

so the actual extreme forecasts over all preparations at that \(q\) are

\[
\frac12\pm\frac{c}{\sqrt{1+q^2}}.
\]

At \(r\), these are approximately \(22.94\%\) and \(77.06\%\).

The surrounding discussion makes the intended interpretation recoverable, so I classify this as an important scope ambiguity rather than a failure of Theorem 4.

**Fix:** Write “The two forecasts attaining the largest possible displacement at \(q=r\) are …”

### P1 — The supplied review package cannot directly execute the documented reproduction procedure

**Files and location:** `README.md`, `reproduce.py`, `inventory.txt`, `MANIFEST.txt`, `test_paper.py`.

The reproduction program explicitly requires a regular file named `SHA256SUMS`. The supplied materials contain `inventory.txt` and `MANIFEST.txt`. The inventory also refers to `tests/test_paper.py`, `LICENSE`, fonts and branding assets that are absent under their required paths in the supplied material.

This matters because `reproduce.py` checks those inputs before starting the numerical calculation. The supplied `test_paper.py` also determines its project root by ascending two directory levels, consistent with its intended placement under `tests/`.

This is a limitation of the review package. I cannot determine whether the original distribution has the same problem.

**Fix:** Supply the original directory structure and complete checksum inventory with all required files, or provide a documented standalone review bundle containing the numerical dependencies and an appropriate manifest.

### P2 — The abstract could distinguish the remaining contact count from elapsed physical time more precisely

**File and location:** `main.tex`, abstract and §§3 and 7.

The abstract says:

> So is the distribution of the time A will wait.

The mathematical definition is:

> Let \(N\) count the consecutive misses before A first takes part.

Section 7 correctly specifies that the comparison counts only the further misses from each snapshot.

The equality holds for the residual discrete waiting count. The model supplies no durations between global contacts. Moreover, the original count conditioned on having already missed twice has a shifted distribution.

**Fix:** Say “The distribution of the number of further contacts before A participates is unchanged.”

### P2 — The condition for a strictly stronger two-contact restriction should be explicit in the abstract

**File and location:** `main.tex`, abstract and §8.

The abstract says:

> For unequal pair probabilities we give an exact two-contact test that excludes some such cycles.

Section 8 correctly identifies the operative condition as \(a\ne b\).

For instance, \(a=b=1/4,\ q=1/2\) gives three probabilities that are not all equal, but \(\sqrt{ab}=c\). The determinant restriction then coincides with the classical cycle restriction.

**Fix:** Specify that the immediate AB and AC probabilities must differ for strict exclusion, with \(q>0\).

### P2 — The exact-arithmetic interface admits inexact inputs in one important method

**File and location:** `encounters.py`, `Law.compatible` and `Law.radius_squared`.

The module advertises:

> Exact arithmetic for The Invisible History. No floating point or sampling.

The calculation pipeline respects that description. The public methods do not enforce it uniformly.

`Law.compatible(S)` accepts floating-point values of \(S\). At a sharp boundary, conversion of the rational terms to floating point can alter the comparison. For example, with

```python
h = Law(0, Q(1, 3), Q(2, 3), 0)
```

the unique admissible \(S\) is \(1/9\). Passing the floating-point expression `1/9` allows cancellation against the floating-point conversion of the exact rational term, although that binary floating-point number differs from the rational \(1/9\).

Also, `Law(1, 0, 0, 0).radius_squared` performs integer true division and returns floating-point zero.

Neither issue affects the supplied results, whose main calculation uses fractions.

**Fix:** Require exact numeric types in `compatible`, construct the radius expression through `Q`, and add tests for integer-only preparations and floating-point candidates.

### P2 — Some provenance information could be more specific

**Files and location:** `README.md`, calculation descriptions, `tables.py`, `results.json`.

The manuscript correctly marks the determinant and update laws `[Assumed]`. The numerical outputs appropriately carry `[Calculated]`.

The README's `[Calculated]` paragraph also introduces the particular starting rows. Those rows are selected model inputs. The JSON assumption summary omits the equiprobability of orientations, although the reported `one_orientation` value depends on it.

**Fix:** Separate the chosen preparations from their calculated consequences and include the orientation assumption in the JSON summary. The sharp bounds can legitimately be described as calculated or derived model bounds.

### Severity summary

I found no P0 error in the mathematical proofs, principal numerical results or supplied small tables.

## 4. What is solid

### Independent calculation 1 — Normalization, the quarter turn and the first-partner law

Cauchy–Binet gives

\[
D=\det(H^\dagger H)
=\sum_{i<j}|\det(H_i,H_j)|^2.
\]

Since \(D>0\), the three normalized probabilities are nonnegative and sum to one.

For the BC update, write

\[
U=\frac1{\sqrt2}
\begin{pmatrix}
1&\mathrm i\\
\mathrm i&1
\end{pmatrix}.
\]

Direct multiplication gives \(U^\dagger U=I\), and

\[
\det U=\frac{1-\mathrm i^2}{2}=1.
\]

Consequently \(T\), \(D\) and the BC determinant remain unchanged. A's row remains untouched.

With \(z=x\overline y\), determinant linearity gives

\[
x'=\frac{x+\mathrm i y}{\sqrt2},
\qquad
y'=\frac{y+\mathrm i x}{\sqrt2}.
\]

Expanding the first squared modulus,

\[
\begin{aligned}
|x'|^2
&=\frac{a+b+\mathrm i\overline z-\mathrm i z}{2}\\
&=\frac{a+b}{2}+\operatorname{Im}z\\
&=c+v.
\end{aligned}
\]

The corresponding calculation gives \(|y'|^2=c-v\). Finally,

\[
\begin{aligned}
x'\overline{y'}
&=\frac{(x+\mathrm i y)(\overline y-\mathrm i\overline x)}2\\
&=\frac{z+\overline z+\mathrm i(b-a)}2\\
&=\operatorname{Re}z-\mathrm i u.
\end{aligned}
\]

Thus \(u'=v\) and \(v'=-u\). Both signs hold with the manuscript's determinant ordering.

A string of \(n\) misses has probability \(q^n\). Its subsequent exit probabilities are \(c\pm w_n\), giving

\[
P(N=n,J=B)=q^n(c+w_n).
\]

Adding the C exit yields \(P(N=n)=q^n(1-q)\), whose sum is one for \(q<1\).

Summing the B probabilities directly over complete cycles gives

\[
\begin{aligned}
F
&=\frac{c}{1-q}
+\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+
\frac{(1-q^2)(u+qv)}
{(1-q^2)(1+q^2)}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

All series converge absolutely on the stated domain. The \(q=0\) result reduces to \(F=a\).

The two-contact quantity independently gives

\[
S=a+q(c+v)
=\frac{1-q^2}{2}+u+qv,
\]

hence \(F=(S+q^2)/(1+q^2)\).

**Finding:** Every sign, factor, normalization and convergence step holds.

### Independent calculation 2 — Attainability and the sharp displacement bound

The determinant definition implies

\[
|z|^2=|x|^2|y|^2=ab,
\]

so \(v^2\le ab\). At fixed immediate rates this bounds the forecast by

\[
F\in
\left[
\frac12+\frac{u-q\sqrt{ab}}{1+q^2},
\frac12+\frac{u+q\sqrt{ab}}{1+q^2}
\right].
\]

Multiplying \(H_B\) by any unit complex scalar preserves its Gram contribution and the squared moduli of all affected determinants. It rotates \(z\) through the entire circle of radius \(\sqrt{ab}\).

For every proposed \(v'\) in the permitted interval, the manuscript's choice

\[
\lambda=\frac{\sqrt{ab-(v')^2}+\mathrm i v'}{z}
\]

has modulus one when \(z\ne0\). It realizes the desired imaginary part. When \(z=0\), the imaginary part is necessarily zero.

This proves the full interval, including the additional fixed-\(T\) and fixed-A restrictions.

Its diameter satisfies

\[
\frac{2q\sqrt{ab}}{1+q^2}
\le\frac{q(a+b)}{1+q^2}
=\frac{q(1-q)}{1+q^2}.
\]

Equality requires \(a=b\) and opposite extreme values of \(v\) when \(0<q<1\).

For the proposed attaining family,

\[
H_A=(t,\mathrm i t),\quad
H_B=(1,0),\quad H_C=(0,1),
\]

the three unnormalized squared determinants are \(t^2,t^2,1\). Therefore

\[
D=1+2t^2,\qquad q=\frac1D,\qquad
v=-\frac{t^2}{D}=-c.
\]

The given \(t^2=(1-q)/(2q)\) is correct. Two misses reverse \(v\) with positive probability \(q^2\).

As an independent maximization,

\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

Its unique zero in \((0,1)\) is \(r=\sqrt2-1\), with positive derivative before and negative derivative after. Since \(1+r^2=2(1-r)\),

\[
L(r)=\frac r2.
\]

The manuscript's separate square-factor identity expands to the same result.

**Finding:** The interval, attainment, displacement bound and maximum are proved without a missing regularity assumption.

### Independent calculation 3 — The numerical examples and conditional probabilities

For the equal-thirds preparation,

\[
D=3,\quad x=\frac{\mathrm i}{\sqrt3},
\quad y=-\frac1{\sqrt3},
\quad z=-\frac{\mathrm i}{3}.
\]

The first three states are therefore

| Misses | \(u\) | \(v\) | \(a\) | \(b\) | \(S\) | \(F\) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | \(-1/3\) | \(1/3\) | \(1/3\) | \(1/3\) | \(2/5\) |
| 1 | \(-1/3\) | 0 | 0 | \(2/3\) | \(1/9\) | \(1/5\) |
| 2 | 0 | \(1/3\) | \(1/3\) | \(1/3\) | \(5/9\) | \(3/5\) |

The probability of two misses is \(1/9\). The probability of two misses and eventual exit to B is

\[
\frac25-\frac13=\frac1{15}.
\]

Conditioning gives \((1/15)/(1/9)=3/5\), confirming the central result independently.

The four residue probabilities are

\[
P(N\equiv j\pmod4)
=\frac{(1-q)q^j}{1-q^4}
=\frac1{80}(54,18,6,2)_j.
\]

Their B contributions are respectively \((27,0,3,2)\) and \((27,18,3,0)\) in units of \(1/80\). The totals are \(32/80\) and \(48/80\).

For the unequal preparation,

\[
D=7,\quad x=\frac{1-2\mathrm i}{\sqrt7},
\quad y=-\frac1{\sqrt7},
\]

so \(u=v=2/7\). The two forecasts are

\[
\frac12+\frac{14+2}{50}=\frac{41}{50},
\qquad
\frac12+\frac{14-2}{50}=\frac{37}{50}.
\]

The classical alternative with \(v=3/7\) gives \(S=41/49\). The determinant-compatible upper endpoint is

\[
\frac{38+\sqrt5}{49},
\]

confirming the README's exclusion margin \((3-\sqrt5)/49\).

**Finding:** All these quantities agree with `main.tex`, `results.json`, `snapshots.csv`, `waits.csv` and `orbit.csv` wherever reported.

### Timing and distinguishability

At even counts the two preparations agree. At each odd count the B and C mass differences have magnitude \(q^{2k+1}\Delta\) with opposite signs. The factor of one-half in total variation cancels the two equal magnitudes.

Consequently

\[
D_{\rm joint}
=\sum_{k\ge0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

For the partner alone the alternating signs survive marginalization, giving \(q\Delta/(1+q^2)\).

At equal thirds, \(\Delta=2/3\), producing exactly \(1/4\) and \(1/5\). The sharper joint distinguishability is genuine.

### Computational and attribution assessment

The Gaussian-integer update, scaled Gram calculation and determinant denominators in `encounters.py` agree with the mathematical model. In particular, the BC squared determinant requires \(d^2D\) in the denominator, while the other squared determinants require \(dD\). The implementation uses these factors correctly.

The four-term summation and orientation multiplicities are correct. The coefficient comparison in `verify_bounds()` implements the stated quadratic identity. The rational enclosure strategy in `at_peak()` is valid for the affine functions supplied by `tables.py`.

I checked the curve formula and representative entries, including the rational points immediately surrounding the inserted irrational maximum. The reported rounded peak quantities are consistent. The rounded difference of the separately rounded endpoint percentages is \(20.72\) points, while the independently rounded exact difference is \(20.71\) points. This is ordinary rounding and presents no discrepancy.

The manuscript names Cauchy–Binet and acknowledges the classical absorbing-chain and reduced-state context. I found no clear instance of a standard result being passed off as an original discovery. The supplied sources do not establish priority.

## 5. Confidence

These are probabilities of correctness under the stated mathematical assumptions. They do not assign empirical credibility to the proposed physical law.

| Claim | Probability | Reason |
|---|---:|---|
| C1. Explicit mathematical specification | 100% | The rules are directly stipulated and define a consistent process. |
| C2. Normalization and quarter turn | 99.99% | Direct independent matrix and complex-number calculations agree. |
| C3. Stopped law and two-contact sufficiency | 99.99% | Independent geometric summation reproduces both formulas. |
| C4. Full attainable interval and minimax error | 99.99% | The unit-modulus row construction establishes the converse exactly. |
| C5. Historical return criterion | 99.99% | Exhaustive enumeration of the four orbit positions. |
| C6. Numerical examples | 99.99% | Direct determinant and conditioning calculations agree with the fixtures. |
| C7. Sharp displacement theorem | 99.99% | Independent inequality, equality construction and differentiation agree. |
| C8. Total variation formulas | 99.99% | The signed and absolute geometric sums give the stated denominators. |
| C9. Classical reproduction | 99.99% | The specified transition probabilities reproduce every stopped-path probability. |
| C10. Two-contact compatibility test | 99.99% | Exact elimination of \(v\), with full attainability already established. |

**Overall confidence: 99.8%.**

This is my probability that the central mathematical results, interpreted with their stated hypotheses, and the reported principal numerical examples are correct. It excludes physical applicability, originality, successful execution of the unavailable complete distribution and exhaustive verification of every numerical fixture entry.

## 6. What would change my mind

### Toward a stronger assessment

- A complete reproducible distribution, with successful independent execution and comparison against all supplied numerical fixtures.
- Explicit clarification of the maximizing-pair restriction in §6 and the residual-contact interpretation of waiting time.
- Tests enforcing exact arithmetic throughout the public compatibility interface.
- For a physical interpretation, reproducible preparations with independently specified rows, observable pair histories, and statistical comparisons against the complete predicted joint distribution.

The strongest empirical evaluation would include unequal-rate preparations near the determinant compatibility boundary. Observing a compatible value alone would leave the classical reproduction available.

### Toward a weaker assessment

- An admissible preparation violating the quarter-turn identity, full-interval construction or historical return criterion.
- An independently generated disagreement between the row evolution and the reported stopped probabilities.
- A reproducible discrepancy between the numerical generator and an archived result.
- Evidence that the proposed physical interpretation requires additional hidden preparation-dependent transition rules.

An experimental violation of the compatibility inequality, established with adequate treatment of sampling uncertainty, would count against the proposed physical model. The conditional mathematical derivation would remain valid.

## 7. Not checked

- I did not execute Python, run the tests, calculate file digests or compile the manuscript. This review used only the supplied text.
- I could not verify the documented clean reproduction procedure. That requires the complete original directory structure, required checksum file and listed dependencies.
- I did not independently recompute every decimal and reduced fraction in the 602-row `bound.csv` fixture. I checked the generation formula, selected entries, extrema and insertion logic.
- The supplied tests check freshly generated output and selected numerical properties. I could not establish byte-for-byte agreement between a fresh execution and every supplied archived fixture.
- No extracted PDF or rendered manuscript pages were supplied. Typography, figure rendering, cross-references and correspondence with a published PDF remain unchecked.
- I could not verify external references, linked preprints, bibliographic details, prior publication claims or originality against the literature. That would require access to the cited works and a broader literature search.
- No experimental protocol, physical preparation mapping, observed contact records or uncertainty estimates were supplied. Physical applicability therefore remains unverified.
