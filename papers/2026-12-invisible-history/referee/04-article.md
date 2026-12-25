<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T00:37:26.637603+00:00, input_sha256=ef99393d36615c4c798647eb72e35e9f7589bef19b3b99b708abeac5736d63c7 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: N/A (pure theory)

The manuscript establishes an exact first-passage law, a sharp characterization of compatible forecasts, and a necessary and sufficient condition for a history of missed encounters to change the forecast while restoring the immediate probabilities. The principal numerical examples and extremal bounds are correct. The classical comparison establishes a genuine distinction between two specified model classes while also demonstrating the limits of identifying the proposed law from observations. No empirical evidence establishes the exchange law as a law of nature, and the manuscript largely respects that limitation. The most consequential discrepancy is the loss of complex conjugation in the supplied PDF text extraction, which changes the mathematics if read literally.

## 2. Claims

The common hypotheses below are a three-row complex matrix \(H\), two columns, \(D=\det(H^\dagger H)>0\), the determinant probabilities of equation (1), and the symmetric simultaneous update of equation (2). Probabilities are understood as conditional on the current preparation at each contact. Write \(a=p_{AB}\), \(b=p_{AC}\), \(q=p_{BC}\), \(c=(1-q)/2\), \(u=(a-b)/2\), and \(v=\operatorname{Im}(x\overline y)\). The stopped experiment requires \(0\le q<1\).

| No. | Claim | Support | Location and assessment |
|---|---|---|---|
| 1 | Complex participant rows, normalized determinant probabilities and the specified unitary mixing rule define the encounter process. | ASSUMED | `main.tex` §2, equations (1)–(2). Both premises are explicitly tagged. Equiprobable orientations are also stipulated. No empirical derivation is supplied. |
| 2 | The probabilities normalize, and a BC encounter preserves \(H_A,T,q\) while sending \((u,v)\) to \((v,-u)\). | PROVED | §2, equations (3)–(4). Under the common matrix hypotheses, Cauchy–Binet and direct complex multiplication establish this. No requirement that \(q<1\) is needed here. |
| 3 | The waiting count is geometric, the marked exit probabilities are \(q^n(c\pm w_n)\), and the first-B probability is \(1/2+(u+qv)/(1+q^2)\). | PROVED | Theorem 1. Requires the common hypotheses, \(q<1\), and integer \(n\ge0\). The series converges absolutely. The almost-sure exit assertion is justified. |
| 4 | At fixed immediate probabilities, the two-contact probability \(S\) determines the entire stopped law. | PROVED | §3, equation (7). For \(q>0\), \(S\) recovers \(v\). For \(q=0\), immediate participation settles the experiment. The assertion concerns this model and this stopping rule. |
| 5 | The compatible first-partner forecasts form the closed interval \(M\pm R\), even at fixed \(H_A,T\), and \(M\) minimizes worst-case absolute error. | PROVED | Theorem 2 and following argument. Requires an admissible starting preparation and \(q<1\). The phase construction establishes attainability, including the stated degenerate cases. |
| 6 | A positive-probability sequence of misses can restore all rates and change the forecast precisely when \(q>0,\ v\ne0,\ u\in\{v,0,-v\}\). | PROVED | Theorem 3. Requires a specified starting preparation, \(q<1\), and a history consisting exclusively of BC encounters. Exhaustion of the four residues is complete. |
| 7 | The designated equal-thirds example changes the first-B forecast from \(2/5\) to \(3/5\) after two misses. The unequal example changes it from \(41/50\) to \(37/50\) after one. | PROVED | §5 and Theorem 1. Requires the exact rows specified in the two examples. The numerical fixtures agree. The first comparison conditions on at least two initial misses. |
| 8 | The sharp matching-rate forecast difference is bounded by \(L(q)=q(1-q)/(1+q^2)\), attainable through two misses, with maximum \((\sqrt2-1)/2\). | PROVED | Theorem 4. Requires matched immediate probabilities and \(0<q<1\). The construction, equality conditions and unique maximizing \(q\) are correct. |
| 9 | Recording the waiting count as well as the partner gives the stated two total variation distances and sharp joint bound. | PROVED | Theorem 5 and its consequence. Requires two preparations with matched immediate probabilities and \(q<1\). The comparison uses the count of further misses from each snapshot. |
| 10 | A classical four-position absorbing cycle reproduces every stopped law considered here. The determinant model imposes the additional exact compatibility inequality \((S-a-qc)^2\le q^2ab\). | PROVED | §8 and Corollary 6. The classical construction requires nonnegative exits and \(q<1\). The corollary requires admissible rates and \(q>0\). Strict separation occurs for \(a\ne b\). |
| 11 | Conditioning on the random BC history supplies no controllable communication procedure, and agreement with the stopped law cannot identify the underlying mechanism uniquely. | ARGUED | §8 and `index.html`. Valid within the stipulated process, which supplies no control over the selected pair. Non-identifiability follows directly from the classical construction. No general physical no-signalling theorem is established. |

There is no independently supported **IDENTIFIED** claim connecting the complex rows to a measured physical system. The manuscript treats such a connection as a prospective experimental question.

## 3. Problems

I find no P0 defect in the mathematical argument of `main.tex` or in the numerical results I independently checked.

### P1 — Essential conjugation disappears from the extracted mathematics

**Location:** `paper.txt`, §2, equation (3), the product following it, and §4, proof of Theorem 2.

The TeX specifies

\[
v=\operatorname{Im}(x\overline y),\qquad z=x\overline y.
\]

The supplied extraction reads “\(v=\operatorname{Im}(xy)\)” and “Set \(z=xy\).” The conjugate is also absent from the transformed product.

This loss has numerical consequences even within the manuscript's own examples. After the first miss in the unequal example,

\[
x'=\frac{1-3i}{\sqrt{14}},\qquad
y'=\frac{1+i}{\sqrt{14}}.
\]

Consequently,

\[
\operatorname{Im}(x'\overline{y'})=-\frac27,
\qquad
\operatorname{Im}(x'y')=-\frac17.
\]

The latter would give \(38/50\) through equation (6), contradicting the correct \(37/50\).

`encounters.py` explicitly evaluates `(x*y.conj()).im`. The web explanation also specifies the conjugate. The discrepancy is confined to the supplied extraction as far as I can establish.

**Fix:** Provide a mathematical text representation that preserves conjugation, or explicitly mark this extraction as unsuitable for reconstructing the equations. Inspect the rendered PDF separately.

### P2 — The normalization sentence is imprecise for complex determinants

**Location:** `main.tex` §2 immediately after equation (1), also `paper.txt`.

The manuscript says “the three squared determinants sum to \(D\).” For complex rows, the correct identity uses squared **moduli**.

In the equal-thirds example, the ordinary squares of the three unnormalized determinants sum to

\[
(-i)^2+1^2+1^2=1,
\]

whereas \(D=3\).

Equation (1) already uses the correct absolute square, and the subsequent mathematics and code follow that definition. This is a terminology defect rather than a failure of the normalization argument.

**Fix:** Write “the three squared moduli of the two-row determinants sum to \(D\).”

### P2 — The abstract compresses two important scope restrictions

**Location:** `main.tex` abstract and `paper.txt` abstract.

The abstract promises to “show exactly when a single history can connect two different forecasts.” Theorem 3 specifically concerns a “finite sequence of misses of positive probability” that “restores all immediate pair probabilities and changes \(F\).”

The theorem establishes existence from a specified preparation under those restrictions. General contact histories and arbitrary prescribed destination forecasts are outside its statement.

The abstract also says “a two-contact test rules out some such cycles.” Section 8 more precisely states “Passing the test leaves the classical explanation available.” The inequality characterizes which cycle predictions are compatible with the determinant law. Its violation would exclude the determinant model at the specified rates.

**Fix:** State both restrictions explicitly in the abstract. The web article already communicates the direction of the second comparison particularly well.

### P2 — The independence of the verification checks has a limited scope

**Location:** `README.md`, reproduction description, and `tables.py`, `summary()` and `_reference_json()`.

The README says the outputs are compared against “separate reference calculations and exact expected values.” This is substantially accurate for the numerical results. However, both the generator and the reference JSON use the same `ASSUMPTIONS` and `PREPARATIONS` constants.

Consequently, the JSON comparison does not independently establish that those descriptions encode the intended model. The manuscript comparisons provide additional protection, but they do not compare these metadata strings directly against the implemented row operations.

The supplied tests also omit the separate JavaScript implementation.

**Fix:** Describe the metadata checks as shared-definition checks. Add independent expected preparation records and a regression test comparing the four web forecasts against the exact results.

## 4. What is solid

### 4.1. Independent reconstruction of the complex update

The two-row matrix is

\[
U=\frac1{\sqrt2}
\begin{pmatrix}
1&i\\
i&1
\end{pmatrix}.
\]

Direct multiplication gives \(U^\dagger U=I\) and

\[
\det U=\frac{1-i^2}{2}=1.
\]

Thus the full Gram matrix and the determinant of the selected pair are invariant. In particular, during BC encounters the denominator \(\sqrt D\) and the miss probability \(q\) remain fixed.

Put \(z=x\overline y\). Then

\[
\begin{aligned}
|x'|^2
&=\frac{(x+iy)(\overline x-i\overline y)}2\\
&=\frac{a+b+i(\overline z-z)}2\\
&=\frac{a+b}{2}+\operatorname{Im}z\\
&=c+v.
\end{aligned}
\]

The analogous calculation gives \(|y'|^2=c-v\). Furthermore,

\[
\begin{aligned}
x'\overline{y'}
&=\frac{(x+iy)(\overline y-i\overline x)}2\\
&=\frac{z+\overline z+i(b-a)}2\\
&=\operatorname{Re}z-iu.
\end{aligned}
\]

Therefore

\[
u'=v,\qquad v'=-u.
\]

**Finding:** Every sign, conjugation and factor of two in the TeX derivation is correct. The orientation convention introduces no extra factor into the unordered probabilities.

### 4.2. Independent reconstruction of the stopped law

The probability of surviving the first \(n\) contacts without A is \(q^n\), since each preceding miss leaves the next miss probability unchanged.

The exit probabilities at position \(n\) are \(c+w_n\) and \(c-w_n\). Their sum is \(2c=1-q\), yielding

\[
P(N=n)=(1-q)q^n.
\]

For \(q<1\), summing gives one. For \(q=0\), only \(n=0\) contributes.

The first-B probability is consequently

\[
\begin{aligned}
F
&=\sum_{n\ge0}q^n(c+w_n)\\
&=\frac{c}{1-q}
 +\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+
 \frac{(u+qv)(1-q^2)}{(1-q^2)(1+q^2)}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

All cancellations are legitimate on the stated domain.

An independent derivation of equation (7) comes from the two-miss reversal. It interchanges the subsequent B and C exit probabilities at every waiting count. Hence the forecast after two misses is \(1-F\). Partitioning by whether the process exits within two contacts gives

\[
F=S+q^2(1-F),
\]

and therefore

\[
F=\frac{S+q^2}{1+q^2}.
\]

**Finding:** Both formulas hold exactly. No additional integrability or continuity assumption is needed.

### 4.3. The equal-thirds example and its conditioning

Initially,

\[
x=\frac{i}{\sqrt3},\qquad
y=-\frac1{\sqrt3},
\]

so \(q=1/3,\ u=0,\ v=-1/3\).

Repeated application of the verified update gives

| Misses | \(u\) | \(v\) | \(a\) | \(b\) | \(F\) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | \(-1/3\) | \(1/3\) | \(1/3\) | \(2/5\) |
| 1 | \(-1/3\) | 0 | 0 | \(2/3\) | \(1/5\) |
| 2 | 0 | \(1/3\) | \(1/3\) | \(1/3\) | \(3/5\) |
| 3 | \(1/3\) | 0 | \(2/3\) | 0 | \(4/5\) |

The required distinction between prefix conditioning and exact waiting time checks out:

\[
P(N\ge2)=\frac19,\qquad
P(N=2)=\frac{2}{27}.
\]

The two associated partner probabilities are

\[
P(J=B\mid N\ge2)=\frac35,
\qquad
P(J=B\mid N=2)=\frac12.
\]

Indeed,

\[
P(N\ge2,J=B)=F-S=\frac25-\frac13=\frac1{15}.
\]

Dividing by \(1/9\) gives \(3/5\). A specified sequence of two orientations has probability \((1/6)^2=1/36\).

The waiting-count residues have masses

\[
\frac{(1-q)q^j}{1-q^4}
=\frac1{80}(54,18,6,2)_j.
\]

The respective B contributions are

\[
(27,0,3,2),\qquad (27,18,3,0).
\]

The totals are 32 and 48. These agree with `snapshots.csv`, `waits.csv`, `results.json`, the manuscript and both web presentations.

The 80 shares are a probability decomposition. They do not constitute experimental sample counts.

### 4.4. Full interval, attainability and history restrictions

The inequality \(v^2\le ab\) is immediate from

\[
|x\overline y|^2=ab.
\]

The important part of Theorem 2 is its converse. Multiplying B's row by \(\lambda\), with \(|\lambda|=1\), leaves \(H_A\), \(H^\dagger H\), and all three immediate probabilities unchanged. It sends \(z\) to \(\lambda z\).

For every permissible \(v'\), the manuscript's choice

\[
\lambda=\frac{\sqrt{ab-(v')^2}+iv'}{z}
\]

has unit modulus whenever \(z\ne0\). This establishes the entire interval constructively. When \(ab=0\) or \(q=0\), the forecast interval collapses as asserted.

The minimax conclusion follows from the endpoint separation \(2R\) and the triangle inequality.

Theorem 3 correctly distinguishes free changes of preparation from actual stochastic histories. The four residue classes exhaust the possible coordinate pairs. In a rate-restoring history that changes the forecast, the destination necessarily satisfies

\[
v'=-v,\qquad F'=2M-F.
\]

This also makes precise how restricted the reachable alternative forecast is.

### 4.5. Independent reconstruction of the sharp maximum

For matched rates,

\[
|F'-F|
=\frac{q|v'-v|}{1+q^2}
\le\frac{2q\sqrt{ab}}{1+q^2}
\le\frac{q(1-q)}{1+q^2}.
\]

The second inequality follows from \(2\sqrt{ab}\le a+b\). Equality in the upward direction requires \(a=b=c\), \(v=-c\), and \(v'=c\).

For the proposed preparation,

\[
t^2=\frac{1-q}{2q},\qquad D=1+2t^2=\frac1q.
\]

Thus \(a=b=t^2/D=c\), and \(v=-t^2/D=-c\). Two misses have positive probability \(q^2\) and attain the opposite endpoint.

Differentiating independently,

\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

The only root in \((0,1)\) is \(r=\sqrt2-1\), with the derivative positive before it and negative afterward. Using \(r^2+2r=1\) gives \(L(r)=r/2\).

The manuscript's alternative square identity also expands correctly.

| Quantity | Independently checked value |
|---|---:|
| \(L(1/3)\) | \(1/5\) |
| Maximizing \(q\) | \(0.414213562373\) |
| Maximum difference | \(0.207106781187\) |
| Lower forecast | \(39.64\%\) |
| Upper forecast | \(60.36\%\) |
| Difference before endpoint rounding | \(20.71\) percentage points |

The rounded endpoints differ by 20.72 percentage points when subtracted after rounding. This is ordinary independent rounding, not a numerical inconsistency.

### 4.6. Total variation

At even \(n\), the two preparations agree on the marked exit probabilities. At odd \(n=2k+1\), the B and C differences have absolute magnitude \(q^{2k+1}\Delta\) each.

The factor \(1/2\) in total variation cancels the two contributions. Therefore

\[
D_{\mathrm{joint}}
=\sum_{k\ge0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

The binary partner distance is

\[
D_{\mathrm{partner}}
=|F'-F|
=\frac{q\Delta}{1+q^2}.
\]

Since \(\Delta\le2\sqrt{ab}\le1-q\), the sharp joint bound is \(q/(1+q)\).

For the equal-thirds example, \(\Delta=2/3\), giving \(1/5\) and \(1/4\). Both the normalization and the differing denominator signs are correct.

### 4.7. Classical comparison and excluded alternative

A classical cycle with the prescribed four positions has nonnegative transitions whenever \(|u|,|v|\le c\). Each transition row sums to \(2c+q=1\). Its stopped output law follows by multiplying the survival and exit probabilities.

The determinant model imposes the stronger condition

\[
v^2\le ab=c^2-u^2.
\]

When \(q>0\), substitution of \(v=(S-a)/q-c\) yields precisely Corollary 6. The phase construction supplies sufficiency.

For the unequal example,

\[
x=\frac{1-2i}{\sqrt7},\qquad
y=-\frac1{\sqrt7},
\]

so \(a=5/7,\ b=q=1/7,\ c=3/7,\ u=v=2/7\).

The initial forecast and its one-miss successor are

\[
F=\frac12+\frac{16}{50}=\frac{41}{50},
\qquad
F'=\frac12+\frac{12}{50}=\frac{37}{50}.
\]

The corresponding two-contact probabilities are \(40/49\) and \(36/49\).

The unrestricted cycle permits \(v=3/7\), hence \(S=41/49\). The determinant interval is

\[
\left[\frac{38-\sqrt5}{49},\frac{38+\sqrt5}{49}\right].
\]

The exact excess is \((3-\sqrt5)/49\). The squared-coordinate excess is \(4/49\). Both agree with `results.json` and the README.

This is a valid model exclusion criterion at known rates. It is insufficient to establish a unique physical mechanism.

### 4.8. Companion implementation, provenance and attribution

The following features withstand source inspection:

- `encounters.py` correctly retains Gaussian integer numerators, including the distinct \(dD\) and \(d^2D\) determinant denominators.
- The four-term geometric summation provides a useful computational cross-check of the closed forecast formula.
- The exact interface rejects Boolean and floating-point inputs. The tests explicitly cover impossible conditioning, \(q=0\), \(q=1\), vanishing products and singular preparations.
- `tables.py` independently reconstructs the numerical grid through \(i(600-i)/(600^2+i^2)\). The 601 rational grid points plus the inserted irrational maximum explain the 602 entries.
- `history.js` correctly compensates for its implicit row denominators. Its residue-weight calculation reduces to \(80(1-q)q^k/(1-q^4)\). The four displayed forecasts agree with the mathematical orbit.
- `check_paper.py` checks equations, table ordering, signs, numerical precision and selected event descriptions. The mutation tests cover meaningful errors, including confusing a prefix with an exact count.

The `[Assumed]` and `[Calculated]` labels are substantially honest. The sharp bound is a calculated consequence of specified model inputs. I find no reason to require a separate `[Model input / derived bound]` designation here. The \(q=1\) plotting extension is documented explicitly.

Cauchy–Binet is named, the contact rule is attributed, and the manuscript supplies references for absorbing chains, lumpability and quantum-walk passage problems. I find no supplied evidence of a standard theorem being falsely claimed as original.

## 5. Confidence

These probabilities assess the claims under the stated mathematical hypotheses.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Specification of the assumed process | 1.000 | Explicitly stipulated and mathematically coherent. |
| 2. Normalization, invariants and rotation | 0.9999 | Direct complex-matrix calculation. |
| 3. Marked geometric law and forecast | 0.9999 | Independent summation confirms every factor. |
| 4. Two-contact sufficiency | 0.9999 | Direct inversion, with the zero-rate case handled separately. |
| 5. Exact interval and minimax error | 0.9999 | Explicit construction proves attainment under the additional constraints. |
| 6. Rate-restoring history criterion | 0.9999 | Complete enumeration of the four residues. |
| 7. Both numerical examples | 0.9999 | Independently reconstructed probabilities and conditioning events. |
| 8. Sharp global bound | 0.9999 | Independent differentiation and explicit extremizing preparations. |
| 9. Total variation formulas | 0.9999 | Direct summation of the absolute differences. |
| 10. Classical realization and compatibility test | 0.9999 | Explicit transition construction and reversible algebraic constraint. |
| 11. Operational interpretation | 0.99 | Valid within the specified controls and stopped observations. |

**Work as a whole: 0.999.**

This is my probability that all substantive mathematical conclusions of the TeX manuscript are correct within the stated model and that its central numerical results are accurate. It excludes empirical validity, historical priority, flawless file reproduction and the reliability of the extracted text as a standalone mathematical source.

## 6. What would change my mind

**Toward a less favorable verdict**

- A valid complex preparation satisfying the stated hypotheses that violates the quarter-turn recurrence or the forecast interval.
- A positive-probability rate-restoring sequence of misses outside Theorem 3's classification.
- An independently established discrepancy between direct row evolution and a reported numerical result.
- Evidence that the rendered manuscript itself omits the essential conjugation.
- An expanded claim that the results establish an experimental law, uniquely identify complex-amplitude dynamics, or exclude classical explanations generally.

**Toward greater confidence or a broader assessment**

- A clean execution of the supplied reproduction suite with independently verified outputs.
- A faithful mathematical extraction and independent regression checks of the web implementation.
- An operational specification of how the rows are prepared and contacts observed, followed by repeated trials measuring the immediate rates, \(S\), and the marked waiting-count distribution.
- A statistical treatment accounting jointly for uncertainty in the three rates and the two-contact probability.

An experimentally established violation of equation (12), after accounting for those uncertainties and preparation consistency, would count against the proposed physical application. Agreement would retain the classical explanation.

## 7. Not checked

- I read the supplied source material without executing any Python, JavaScript, TeX or shell commands. I cannot certify that the complete reproduction or test suite passes.
- I inspected the supplied curve data and checked its generating formula, key entries, extrema and endpoint conventions. I did not independently recompute every decimal field in all 602 rows.
- I did not recompute the SHA-256 digests or establish the byte-level integrity of the distribution.
- The rendered PDF, local typography assets, publisher mark and linked page images could not be independently inspected from the supplied texts. A rendering is needed to distinguish a PDF defect from the demonstrated extraction loss.
- The references and external links were not independently consulted. Bibliographic accuracy, priority and the precise relationship to the cited earlier contact rule remain unverified.
- No experimental records, physical preparation procedure or measurement-error model were supplied. The empirical applicability of the exchange law remains unestablished.
