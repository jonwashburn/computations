# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

The manuscript establishes an exact, constructive identifiability theorem for the specified stochastic contact law, including the cases of initially impossible contacts and exact destructive cancellation. The three-contact bound is genuinely sharp, and the supplied numerical examples agree with my independent calculations. I found no mathematical error in the central proof and no material discrepancy between the manuscript, calculation code, supplied probability tables and explanatory texts. The principal limitation is experimental applicability, since the reconstruction uses exact probabilities and supplies no finite-sample accuracy guarantees. The manuscript acknowledges this limitation and does not establish that the stipulated law describes a physical system.

## 2. Claims

For compactness, let **M** denote the following complete set of model hypotheses.

- A finite, fixed set of labelled participants.
- One definite initial matrix \(H\in\mathbb C^{n\times2}\), with \(D=\det(H^\dagger H)>0\).
- Ordered contact probabilities \(P_H(ij)=|\Delta_{ij}|^2/(2D)\).
- The specified deterministic update \(U=2^{-1/2}\begin{pmatrix}1&i\\i&1\end{pmatrix}\) on the contacting rows, leaving all other rows unchanged, uniformly at every contact.
- The recursive joint probability law in Section 2, including zero-probability extensions.

Whenever reconstruction is claimed, the observations are the exact joint probabilities from repeated instances of the same preparation. Comparisons between books use the same labels and law.

| # | Claim | Support | Location and assessment |
|---|---|---|---|
| 1 | The contact process obeys M. | ASSUMED | `main.tex`, Section 2. Explicitly stipulated. Neither the squared-area rule nor the particular turn is derived from empirical observations. |
| 2 | \(D\) represents total squared rest mass. | IDENTIFIED | Sections 2 and 7. Explicitly introduced under `[Assumed]`. The determinant has the stated mathematical properties, but its physical interpretation receives no independent empirical support here. |
| 3 | Pair probabilities normalize, the update preserves \(Q,D\) and the contacting area, and the first table determines each subset's fraction of squared mass. | PROVED | Sections 2 and 7. Under M, for every subset \(S\subseteq V\). The determinant expansion and unitarity suffice. Absolute mass remains unidentifiable. |
| 4 | Complete transfer after two identical passes constrains a symmetric unitary turn to equal magnitudes and relative phase \(\pm\pi/2\). | PROVED | Section 2, “What fixes the turn?” Requires a complex \(2\times2\) unitary, complete transfer of the isolated input and port symmetry. The remaining phase, sign and uniform application are explicitly supplied by the law. |
| 5 | The first two tables are equivalent to knowing the initial weights and the imaginary interference terms accessible after possible first contacts. | PROVED | Sections 3 and 5. Under M with exact probability tables. The determinant update gives both directions of this equivalence. |
| 6 | Three tables determine every product \(d_{ik}\overline{d_{jk}}\). | PROVED | Section 5, Lemma 1. Under M with exact tables through length three. All zero, coincident-label and cancellation cases are covered. |
| 7 | Agreement through length three, equivalence under a common right action of \(GL_2(\mathbb C)\), and agreement at all finite lengths are equivalent. Three is sharp in general. | PROVED | Section 6, Theorem 2. Requires two books satisfying M on the same finite labels. The proof constructs a common representative and establishes invariance by induction. |
| 8 | The two specified preparations agree through two contacts, separate at three, and give the displayed recovered coordinates and five-contact probabilities. | PROVED | Sections 3, 4 and 8. Requires M and the specified \(H_q\), \(q=\pm1\). The exact arithmetic implementations agree with the derivation. |
| 9 | Two books can have the same possible histories at every finite length while differing in probability at length three. | PROVED | Section 6.1. Uses the displayed real one-parameter family and a nonzero parameter outside a countable exceptional set. The exclusion argument is complete. |
| 10 | Marginalizing over the additional writings leaves the contact law unchanged. | PROVED | Section 7.1. Requires the stated joint conditional law, normalized nonnegative writing kernels and identical credit updates for both writings, at every positive-probability past. The writing mechanism itself is assumed. |
| 11 | Exact reconstruction does not immediately provide reliable reconstruction from observed frequencies. | ARGUED | Section 8 and `README.md`. Valid caution. Rare-prefix division and exact zero decisions justify it. No quantitative statistical performance theorem is claimed. |

For claim 2, a meaningful physical test would compare independently measured squared masses with the predicted subset ratios and, given an independent calibration of the credit scale, with absolute values of \(D\). Contact probabilities alone cannot establish the absolute mass identification.

## 3. Problems

**No P0 or P1 defect found in the stated mathematical results.** The following are limited issues in the presentation and companion implementation.

### P2 — The physical identification is less clearly qualified on the website

**Location:** `index.html`, “The fixed rule behind each impression.”

The website says:

> This sum is the square of the total rest mass.

The corresponding manuscript statement appears under `[Assumed]` and says:

> In the credit description of Exchange Physics, \(D=\det Q\) is the total rest mass squared.

The distinction matters because Section 7 establishes that the contact law is unchanged by transformations multiplying \(D\) by any positive factor. The mathematical identification of the sum with a determinant is proved. Its interpretation as physical rest mass is a separate premise.

The website eventually acknowledges the need for observations, so I do not regard this as a material scientific overclaim.

**Fix:** Qualify the website sentence locally with “In this model” and state that the absolute mass scale cannot be recovered from the probabilities.

### P2 — Input validation depends on whether an earlier contact is impossible

**Location:** `companion/model.py`, `law`; `companion/tests/test_calculation.py`, `test_impossible`.

The routine checks labels while traversing the word and returns immediately upon encountering a zero factor. Consequently, inspection of the code gives different validation behavior for these inputs:

```python
law(trial(1), ('03',))
law(trial(1), ('01', '03'))
```

The first raises an unknown-label error. The second returns zero without examining the invalid second contact.

Both examples involving `03` are outside the mathematical domain. This has no effect on any reported probability.

**Fix:** Validate the sequence before evaluation, or explicitly document that the caller must supply a word over the legitimate label alphabet. Include the corresponding regression test if validation is intended.

### P2 — The JavaScript arithmetic comment is too restrictive

**Location:** `page.js`, introductory comment.

> Only SVG radii use floating point.

Floating-point conversions also enter display scaling, CSS spot sizing and geometric positioning. The probability arithmetic, comparisons and zero tests examined remain exact.

**Fix:** State that floating point is used for display and geometry, while probability calculations use exact arithmetic.

### Scope and provenance assessment

The strongest website wording is:

> Three reveal every difference that can change a later probability.

The manuscript theorem requires agreement on:

> every ordered sequence through length three.

The website immediately specifies that it means the chances of *all* ordered sequences through three contacts. Its later scope section supplies the definite-book and fixed-turn restrictions. I find no material discrepancy.

Similarly, the film's statement that three complete tables fix every later chance is preceded by the required definite finite book, positive rest mass and fixed turn.

The `[Assumed]` and `[Calculated]` tags are appropriate for the principal premises and finite calculations. The three-contact bound is derived mathematically. There is no fitted numerical bound masquerading as a calculation. The README distinguishes mathematical proof from finite-instance verification.

The manuscript names Cauchy–Binet and attributes related results in hidden Markov models, phase retrieval, fermionic tomography and sequential measurement. I found no demonstrated instance of an existing result being falsely presented as original. Establishing priority would require examining the external literature.

## 4. What is solid

### 4.1 Normalization and conservation

Expanding the squared minors independently gives

\[
\begin{aligned}
\sum_{i,j}|u_iv_j-v_iu_j|^2
&=2\left(\sum_i|u_i|^2\right)
       \left(\sum_j|v_j|^2\right)\\
&\quad-2\left|\sum_i\overline{u_i}v_i\right|^2\\
&=2D.
\end{aligned}
\]

Thus division by \(2D\) normalizes the ordered law exactly. The orientation factor is correct.

Writing \(s=1/\sqrt2\),

\[
U^\dagger U=I,\qquad
\det U=s^2(1-i^2)=1.
\]

The embedded row operation therefore preserves \(H^\dagger H\), and the contacting minor is multiplied by one.

Applying the same determinant expansion to the rows in any subset gives

\[
\sum_{i,j\in S}P_H(ij)
=\frac{\det(H_S^\dagger H_S)}{D}.
\]

This remains valid for empty, singleton and rank-deficient subsets. No additional regularity assumption is needed.

### 4.2 Independent rederivation of the phase lemma

This is the crucial proof.

Set

\[
A=d_{ik},\qquad B=d_{jk},\qquad C=d_{ij}.
\]

For two complex numbers \(A,B\),

\[
\begin{aligned}
|s(A+iB)|^2
&=\frac12(A+iB)(\bar A-i\bar B)\\
&=\frac12\left(|A|^2+|B|^2
-iA\bar B+iB\bar A\right)\\
&=\frac{|A|^2+|B|^2}{2}
+\operatorname{Im}(A\bar B).
\end{aligned}
\]

The interference term has the manuscript's positive sign and unit coefficient.

**Step 1. Handle trivial products.**

If \(A=0\) or \(B=0\), the desired product vanishes. If \(i=j\), it is \(|A|^2\). Otherwise the remaining case has three distinct labels and two positive initial contact weights.

**Step 2. Compute the preliminary turn.**

Following \(ik\), bilinearity and antisymmetry give

\[
\begin{aligned}
A'&=A,\\
B'&=s(d_{jk}+i d_{ji})=s(B-iC),\\
C'&=s(d_{ij}+i d_{kj})=s(C-iB).
\end{aligned}
\]

Both minus signs are correct.

**Step 3. Recover the imaginary component.**

If \(C\ne0\), conditioning on \(ij\) is legitimate and gives

\[
\operatorname{Im}(A\bar B)
=m_{ik}(ij)-\frac{|A|^2+|B|^2}{2}.
\]

If \(C=0\), the first contact \(ik\) produces

\[
C'=-isB\ne0,\qquad B'=sB.
\]

Contact \(ij\) is consequently possible after \(ik\). The corresponding excess is

\[
\operatorname{Im}(A\overline{B'})
=s\operatorname{Im}(A\bar B).
\]

Division by \(s\) recovers the desired value.

**Step 4. Recover the real component.**

The possible opening \(jk\) sends \(A\) to \(s(A+iC)\). Its excess gives

\[
Y=\operatorname{Im}(A\bar C).
\]

If \(B'\ne0\), the opening \(ik,jk\) is possible. The new excess is

\[
\begin{aligned}
\operatorname{Im}(A\overline{C'})
&=s\operatorname{Im}(A\bar C+iA\bar B)\\
&=s\left[Y+\operatorname{Re}(A\bar B)\right].
\end{aligned}
\]

Consequently, division by \(s\) followed by subtraction of \(Y\) is correct.

If \(B'=0\), then \(B=iC\) and

\[
\operatorname{Re}(A\bar B)
=\operatorname{Re}(-iA\bar C)
=\operatorname{Im}(A\bar C)=Y.
\]

The blocked route supplies the required relation without any conditional probability on a null event.

**Result:** Every sign, factor and division in Lemma 1 checks out. The longest conditioning prefix has length two and positive probability. The proof also covers cancellation of \(C'\) when \(B'\ne0\).

### 4.3 Independent rederivation of the global reconstruction

Normalization guarantees some \(a,b\) with \(m_{ab}>0\). The corresponding two-row matrix \(F_H\) is invertible.

Write

\[
h_i=x_i h_a+y_i h_b.
\]

Taking determinants with \(h_b\) gives

\[
\Delta_{ib}=x_i\Delta_{ab}.
\]

Taking determinants with \(h_a\) gives

\[
\Delta_{ia}=y_i\Delta_{ba}.
\]

The reversed denominator in the second coordinate is essential and is correct in the manuscript. Hence

\[
(x_i,y_i)
=\frac{1}{m_{ab}}
\left(d_{ib}\overline{d_{ab}},
d_{ia}\overline{d_{ba}}\right).
\]

Both numerators are products covered by Lemma 1. The same formula returns the correct basis rows and accommodates a zero row.

If two books have identical short tables, their reconstructed coordinate matrices coincide:

\[
HF_H^{-1}=GF_G^{-1}.
\]

Therefore

\[
G=HF_H^{-1}F_G.
\]

Conversely, for invertible \(g\),

\[
\Delta_{ij}(Hg)=\det(g)\Delta_{ij}(H),
\qquad
D(Hg)=|\det g|^2D(H).
\]

Every normalized pair weight is preserved. Since all turns operate on the left, they commute with the right action of \(g\). Induction on the word length proves equality of every finite joint probability, including zero branches.

**Result:** The equivalence theorem is complete. It does not assume the desired identifiability in the choice of basis. It also requires no continuity, integrability or generic-position hypothesis.

### 4.4 Independent calculation of the principal example

For the supplied preparations,

\[
D=\frac32,\qquad
(A,B,C)=\left(\frac1{\sqrt3},
q\sqrt{\frac23},0\right).
\]

Let \(a=1/\sqrt3\). After \(02\),

\[
(A',B',C')=(a,qa,-iqa).
\]

All three unordered weights are \(1/3\). Thus

\[
P(02)=\frac16,\qquad P(02,12)=\frac1{36}.
\]

After the second contact,

\[
(A'',B'',C'')
=\left(s(1+q)a,\,qa,\,is(1-q)a\right).
\]

In particular,

\[
P(01\mid02,12)
=\frac{|C''|^2}{2}
=\frac{(1-q)^2}{12}.
\]

Multiplication by \(1/36\) gives

\[
P(02,12,01)=\frac{(1-q)^2}{432},
\]

which evaluates to \(0\) and \(1/108\).

The residual is

\[
R=\frac{(1+q)^2}{6}-\frac13
=\frac q3.
\]

Since \(s\,m_{02}=1/(3\sqrt2)\), the recovered coordinate is \(q\sqrt2\). The known magnitude forces its imaginary part to vanish.

The reconstructed chart has \(D=3\), consistent with the nonunitary change of basis.

For the five-contact sequence, the two successive \(12\) updates exchange the other two minors with factor \(i\). The resulting triple is

\[
(qa,qa,ia).
\]

The first four conditional probabilities are all \(1/6\). The fourth update produces the final \(01\) minor \(is(1-q)a\). Therefore

\[
P(02,12,12,02,01)
=\frac{(1-q)^2}{12\cdot6^4}
=
\begin{cases}
0,&q=+1,\\
1/3888,&q=-1.
\end{cases}
\]

All signs and factors agree with the manuscript, receipt, website and film texts.

### 4.5 Check of the supplied complete short tables

Orientation reversal leaves both the probability and update unchanged. Consequently, the third-order tables can be checked by grouping the 216 entries per preparation into 27 unordered-pair patterns, retaining the probability of each individual directed word.

I obtain the following compressed table. A pair of values denotes the \(q=+1\) and \(q=-1\) results respectively. Single values apply to both.

| First two pairs | Joint prefix | Ending 01 | Ending 02 | Ending 12 |
|---|---:|---:|---:|---:|
| 01, any | 0 | 0 | 0 | 0 |
| 02, 01 | 1/36 | 1/216 | 1/216 | 1/216 |
| 02, 02 | 1/36 | 1/108 | 1/216 | 0 |
| 02, 12 | 1/36 | (0, 1/108) | (1/108, 0) | 1/216 |
| 12, 01 | 1/36 | 1/432 | 5/864 | 5/864 |
| 12, 02 | 1/36 | (1/864, 1/96) | 1/432 | (1/96, 1/864) |
| 12, 12 | 1/9 | 1/54 | 0 | 1/27 |

For example, the less conspicuous \(12,02\) prefix produces minors

\[
A''=sa,\qquad B''=(q+1/2)a,\qquad
C''=i(1/2-q)a.
\]

This accounts for the exchange of \(1/864\) and \(1/96\), including the website's example where both final probabilities are positive and unequal.

Doubling the sum of each row's last three entries returns the prefix probability. The corresponding first-contact and second-contact probabilities normalize correctly.

The supplied `data.js` values follow these patterns. They imply **32 differing directed entries among 216** at depth three, with no differences at depths one or two.

The figure radii also check:

\[
4.50/\sqrt6\approx1.837,\qquad
4.50/\sqrt{18}\approx1.061.
\]

The website's unnormalized arrow length of \(1/2\) per contribution is consistent with the manuscript's normalized-area calculation because the original book has \(D=3/2\).

### 4.6 Calibration and the support-only counterexample

For the calibration result, unitarity gives

\[
|(W^2)_{11}|^2
=1-|c(a+e)|^2
=1-(1-t)|a+e|^2.
\]

Using \(|a+e|^2+|a-e|^2=4t\) yields exactly

\[
(2t-1)^2+(1-t)|a-e|^2.
\]

Zero retention forces \(t=1/2\) and \(a=e\). With \(b=c\), zero retention then gives \(a^2+b^2=0\). The manuscript correctly retains the additional choices needed to obtain its particular \(U\).

For the support-only example, every fixed formal sequence of turns acts by a matrix independent of the real parameter \(x\). The first column remains affine in \(x\), and the second remains constant. Every candidate minor is therefore affine. Removing the isolated roots and their negatives from a countable family leaves admissible nonzero real values.

As a further check, direct calculation for this family gives

\[
P_{H_x}(02,12,01)
=\frac{x^2(1-x)^2}
{128(1/2+x^2)^3}.
\]

Replacing \(x\) by \(-x\) changes this probability for every nonzero real \(x\). This independently confirms the claimed separation. It also exhibits arbitrarily small positive probabilities near an exact cancellation.

### 4.7 Companion implementation

The supplied source supports the stated finite-instance verification scope.

- `model.py` implements the correct multiplication and conjugate-denominator division in \(\mathbb Q(\sqrt2)\), with complex numbers represented by two such elements.
- `rest()` sums each unordered squared minor once. The specialized denominator of three in `node()` is correct for the permitted signs.
- `recover()` includes the necessary conjugation when converting \(A\bar B/|A|^2\) to \(B/A\).
- `page.js` reconstructs from probabilities and applies the induced minor update directly. Its normalization \(2(1+|r|^2)\) is correct for the recovered chart.
- The cancellation fixture has unnormalized \(A=1\), \(B=1+i\), \(C=1-i\), so \(B=iC\) exactly. Its target normalized product is \((1-i)/5\). This genuinely exercises the blocked-route case.
- The displayed receipt agrees with Table 1, the residuals, the recovered signs and the longer forecasts. The listed twelve tests correspond to the supplied test methods.
- The source digest strings repeated across the manifest, companion inventory, checker and receipt agree where comparable.

The manuscript digest check is a change detector. The README correctly describes its inability to evaluate mathematical proofs.

## 5. Confidence

These probabilities express my judgment after mathematical rederivation and static source review. For explicit premises and model identifications, the confidence concerns their status within the stated model.

| Claim | Confidence | Reason |
|---|---:|---|
| 1. Specified contact model | 100% | Explicitly defined and consistently used as a premise. |
| 2. Rest-mass identification within the model | 100% | Explicit convention. Its applicability to nature is unestablished. |
| 3. Normalization, conservation and subset ratios | 99.99% | Direct determinant and unitary identities. |
| 4. Two-pass calibration | 99.99% | Independent derivation confirms the nonnegative decomposition and remaining choices. |
| 5. Information in two tables | 99.9% | The interference identity and its converse are direct. |
| 6. Shared-endpoint phase recovery | 99.9% | Every algebraic branch and denominator condition checks. |
| 7. Global equivalence and sharpness | 99.9% | Constructive coordinate recovery, invariance and explicit counterexample. |
| 8. Numerical examples and forecasts | 99.99% | Independent calculation reproduces the stated values. |
| 9. Identical support at all lengths | 99.9% | Countable exclusion is valid, with an independent explicit separation formula. |
| 10. Marginalization over writings | 99.99% | Finite backward summation of normalized conditional kernels suffices. |
| 11. Sampling limitations | 99.9% | Rare-event division and arbitrarily small positive probabilities substantiate the caution. |

**Work as a whole: 99%.** This means the probability I assign to the correctness of the conditional mathematical results and their reported finite examples, including consistency with the supplied source and fixtures. It excludes empirical validation, originality, unobserved execution behavior and external bibliographic accuracy.

I assign no empirical probability to the general physical identification. The supplied material specifies neither an independently characterized apparatus nor measurements capable of estimating it.

## 6. What would change my mind

**Toward rejection or substantial revision**

- A pair of definite positive-\(D\) books satisfying the exact specified law, sharing every short probability but differing at a later length.
- A valid configuration in which a required conditional denominator in Lemma 1 vanishes despite the corresponding branch hypotheses.
- An independently reproduced discrepancy between the exact row evolution and any supplied probability entry.
- Evidence that the cited prior literature already contains the same general reconstruction result under the same hypotheses, accompanied by a misleading originality claim.

**Toward stronger engineering or physical endorsement**

- A general-purpose reconstruction implementation for arbitrary finite label sets, with tests spanning complex books, zero rows, multiple independent basis choices and cancellations.
- Quantitative stability bounds or a statistically justified reconstruction procedure for finite observations, including treatment of rare prefixes.
- Independent regeneration of the calculation artifacts and browser verification from the supplied sources.
- Repeatable physical preparations with an independently calibrated turn, measured ordered-contact distributions, independent mass measurements and successful predictions of withheld longer histories.

The first two engineering additions would extend the utility of the result. They are unnecessary for the validity of the present exact theorem.

## 7. Not checked

I reviewed the manifest and all sixteen listed source, receipt and explanatory files supplied inline. No tools were used.

I could not independently verify the following.

- **Execution and reproducibility.** I did not execute Python or JavaScript, regenerate `tables.json` or `audit.json`, recompute cryptographic digests, or establish that the supplied receipt came from the stated execution. This requires an independent run on the original files.
- **Rendered manuscript and film.** The actual PDF, typesetting package, rendered pages, video frames and associated visual assets were unavailable. I could compare the TeX, captions, transcript, HTML and JavaScript only.
- **Browser behavior.** The complete stylesheet, caption script and browser runtime were unavailable. Rendering, accessibility and interaction behavior require an executable copy of the website.
- **External references and priority.** The five cited works were not supplied. Their theorem numbering, precise hypotheses, version information and relationship to the claimed contribution require examination of the original publications.
- **Physical realization.** No experimental results, independent mass calibration, apparatus specification or observed contact histories were supplied. The physical identification and empirical applicability therefore remain unverified.
