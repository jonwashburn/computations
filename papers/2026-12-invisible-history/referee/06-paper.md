<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T00:44:42.238999+00:00, input_sha256=2f3a3551e56e71cfb6b2faf1cd8ed52e0d947ba3ab3a8d20d8ad3eda13ad02a3 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: N/A (pure theory)

The manuscript establishes an exact first-encounter law, a sharp interval of compatible forecasts, a complete characterization of probability-restoring histories, and sharp distinguishability bounds for the stipulated three-participant process. The principal numerical example and the unequal-probability counterexample are correct. The classical comparison is mathematically sound and appropriately limits the physical interpretation. The most important qualification is that the transition law is assumed throughout, and no evidence establishes its physical realization. I found no P0 or P1 defect.

## 2. Claims

The common mathematical hypotheses are a matrix \(H\in\mathbb C^{3\times2}\) with \(D=\det(H^\dagger H)>0\), the determinant probabilities (1), and the symmetric contact update (2), interpreted as the transition rule conditional on the current preparation. The stopped-experiment results additionally require \(0\le q<1\), except where a stricter restriction is stated.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Squared normalized minors specify meeting probabilities, and contacts apply the symmetric \(+\mathrm i\) unitary transformation. | ASSUMED | §2, (1)–(2) | Both premises are explicitly marked. Equal orientation probabilities are also stipulated. No physical derivation is supplied. |
| 2 | The probabilities normalize, and consecutive BC contacts preserve \(H_A,T,q\) while rotating \((u,v)\) to \((v,-u)\). | PROVED | §2, (3)–(4) | Correct for every admissible preparation. The algebraic transformation exists even when a BC contact has zero probability. |
| 3 | The miss count is geometric, the joint stopped law is (5), and the first-partner forecast is (6). Fixed immediate probabilities and \(S\) determine the entire stopped law. | PROVED | Theorem 1, §3, (5)–(7) | Correct for \(q<1\). The \(q=0\) case is handled separately. No unjustified independence assumption is needed under the stated transition-law interpretation. |
| 4 | At fixed admissible \(a,b,q\), the complete forecast interval is \(M\pm R\), even with \(H_A,T\) fixed. The minimax absolute error is \(R\). | PROVED | Theorem 2, §4, (8) | Explicit phase construction proves attainability. The minimax statement concerns a single forecast based on the shared data. |
| 5 | A positive-probability BC history can restore all rates and change \(F\) exactly when \(q>0,\ v\ne0,\ u\in\{v,0,-v\}\). | PROVED | Theorem 3, §5, Table 2 | Correct existential characterization for a specified initial preparation. The four residue classes exhaust all histories under consideration. |
| 6 | The specified equal-thirds preparation changes from \(2/5\) to \(3/5\) after two misses. The unequal example changes from \(41/50\) to \(37/50\) after one. | PROVED | §§1, 5, 7, Tables 1 and 3 | Both examples follow directly from the stated rows and update. The distinction between further misses and total misses is correct. |
| 7 | Among preparations with matching rates, the maximum forecast separation at fixed \(0<q<1\) is \(L(q)\). Its global maximum is \((\sqrt2-1)/2\). | PROVED | Theorem 4, §6, (10) | Both inequalities, attainability by two misses, and uniqueness of the maximizing \(q\) are established. |
| 8 | At matching immediate rates, the partner and joint total variation distances are \(q\Delta/(1+q^2)\) and \(q\Delta/(1-q^2)\). The sharp joint bound is \(q/(1+q)\). | PROVED | Theorem 5, §7, (11) | Correct for \(q<1\), including zero. Sharpness follows from the construction in Theorem 4. |
| 9 | A classical cycle reproduces every stopped law considered, including the global separation bound. | PROVED | §8, classical comparison | The explicit construction is sufficient proof. It uses four transient positions and two possible exit labels, with nonnegative exits requiring \(\lvert u\rvert,\lvert v\rvert\le c\). |
| 10 | At fixed admissible rates with \(0<q<1\), a proposed two-contact probability is attainable exactly when \((S-a-qc)^2\le q^2ab\). Some classical cycles violate this when \(a\ne b\). | PROVED | Corollary 6, §8, (12) | Necessity and sufficiency both hold. The separation concerns the specified model class. At \(q=0\), necessarily \(S=a\). |
| 11 | Partner identity can be observed without a clock, while stratification by misses requires additional history information. Physical testing requires preparation and observation procedures. | ARGUED | §8, scope discussion | Valid under the stated observational conditions. No experimental implementation or statistical analysis is supplied. |

There is no independently established **IDENTIFIED** claim connecting the complex rows to a measured physical state. The paper explicitly leaves that connection to a potential experiment. Reproducible preparation of the proposed rows, observation of successive pairs, and estimated conditional encounter frequencies would be required to test it.

## 3. Problems

### P0 — None found

I found no false theorem, incorrect sign, missing normalization factor, contradictory numerical result, or materially misleading physical conclusion.

### P1 — None found

The mathematical proofs are sufficiently complete for their stated model. The companion verification offers substantial coverage of the central calculations.

### P2 — Make the conditional transition assumption explicit

**Location:** `main.tex`, §2 and Theorem 1.

The specification says, “It occurs with probability \(p_{ij}\).” The proof subsequently concludes that the probability of \(n\) consecutive misses is \(q^n\).

The conventional interpretation of the specification as a stochastic transition rule justifies this multiplication. Marginal probabilities alone would be insufficient. The text could eliminate the distinction with one sentence.

Suggested addition:

> Conditional on the complete preceding contact history, the next pair has probabilities (1) evaluated at the current matrix \(H\).

This clarifies an existing premise. It does not require an additional independence assumption.

### P2 — Qualify the abstract's domain

**Location:** `main.tex`, abstract and §§3–4.

The abstract states, “We find the full range at any fixed rates.”

Theorem 2 specifies “with \(q<1\),” and §3 correctly states, “When \(q=1\), every subsequent pair is BC and A has no next partner.”

The boundary is handled correctly in the mathematics and figure. The abstract should say “at any fixed rates for which A eventually participates.”

Similarly, “A’s state is unchanged” would be more precise as “A’s amplitude row is unchanged,” consistent with §2.

### P2 — The supplied typesetting package is incomplete

**Location:** `README.md`, `recognitionphysics-paper.sty`, `MANIFEST.txt`.

The README describes bundled fonts and an institute mark. The style file explicitly loads files under `fonts/` and `brand/`. Neither directory appears in the supplied inventory.

The supplied material therefore does not independently support the advertised PDF build. Include those assets and their licenses in the reproducibility packet, or distinguish the complete typesetting distribution from the numerical distribution.

This finding concerns the supplied packet. It has no bearing on the numerical calculations.

## 4. What is solid

### 4.1 Independent derivation of the rotation and stopped law

The selected-row transformation is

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

Consequently \(T\) and the selected minor remain invariant. Cauchy–Binet gives

\[
D=\sum_{i<j}|\det(H_i,H_j)|^2,
\]

which establishes the probability normalization.

Set \(z=x\bar y\), so that \(\operatorname{Im}z=v\). The BC update gives

\[
\begin{aligned}
2|x'|^2
&=a+b+i(\bar z-z)=a+b+2v,\\
2|y'|^2
&=a+b+i(z-\bar z)=a+b-2v,\\
2x'\bar y'
&=z+\bar z+i(b-a).
\end{aligned}
\]

It follows that

\[
|x'|^2=c+v,\qquad |y'|^2=c-v,
\qquad x'\bar y'=\operatorname{Re}z-iu.
\]

Thus \(u'=v,\ v'=-u\). **Every sign and factor agrees with the manuscript.** In particular, changing the convention for complex conjugation without changing the update would reverse the relevant sign.

Since the conditional miss probability remains \(q\),

\[
P(N=n,J=B)=q^n(c+w_n).
\]

Summing one complete four-position cycle and its repetitions independently gives

\[
\begin{aligned}
F
&=\frac{c}{1-q}
+\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

The series converges absolutely for \(q<1\). Summing both partner probabilities gives \((1-q)q^n\), whose total mass is one.

There is also a direct check of (7). After two misses both coordinates reverse, so the resulting forecast is \(1-F\). Decomposing according to whether A participates within the first two contacts gives

\[
F=S+q^2(1-F),
\]

hence

\[
F=\frac{S+q^2}{1+q^2}.
\]

This independently confirms the numerator and denominator.

### 4.2 Independent derivation of the full interval and sharp bound

At fixed rates,

\[
|z|^2=|x|^2|y|^2=ab,
\]

so \(v^2\le ab\).

Multiplying B's row by \(\lambda\) with \(|\lambda|=1\) preserves its contribution to \(T\), preserves every squared minor, and sends \(z\) to \(\lambda z\). For \(z\ne0\), the choice

\[
\lambda=\frac{\sqrt{ab-s^2}+is}{z}
\]

has modulus one for every \(s\in[-\sqrt{ab},\sqrt{ab}]\). Its transformed imaginary part is precisely \(s\).

Therefore the forecast interval has radius

\[
R=\frac{q\sqrt{ab}}{1+q^2}.
\]

The cases \(ab=0\) and \(q=0\) both produce singleton intervals. There is no missing regularity or continuity hypothesis.

For matching rates,

\[
|F'-F|
\le 2R
\le \frac{q(1-q)}{1+q^2},
\]

because \(2\sqrt{ab}\le a+b=1-q\).

For the proposed extremizing rows,

\[
x=\frac{it}{\sqrt D},\qquad
y=-\frac{t}{\sqrt D},\qquad
D=1+2t^2.
\]

Taking \(t^2=(1-q)/(2q)\) gives \(D=1/q\) and

\[
a=b=c,\qquad v=-c.
\]

Two BC updates send \(v\) to \(c\), attaining the upper bound with prefix probability \(q^2>0\).

An independent maximization gives

\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

Its unique interior zero is \(r=\sqrt2-1\), with positive derivative before it and negative derivative afterward. Since \(1+r^2=2(1-r)\),

\[
L(r)=\frac r2.
\]

The reported maximum of approximately \(20.71\) percentage points is correct. The two independently rounded percentages, \(39.64\%\) and \(60.36\%\), differ by \(20.72\) displayed points because of rounding. The exact difference supports the manuscript's \(20.71\).

### 4.3 Independent checks of both examples

For \(H_A=(1,i)\) and the two coordinate rows,

\[
D=3,\qquad x=i/\sqrt3,\qquad y=-1/\sqrt3.
\]

Hence \(u=0\), \(v=-1/3\), and \(q=1/3\).

The successive imbalances are

\[
0,\ -1/3,\ 0,\ 1/3.
\]

The corresponding conditional B probabilities are

\[
1/2,\ 0,\ 1/2,\ 1.
\]

Two misses shift the sequence by two positions. The four residue probabilities are

\[
\frac{(1-q)q^j}{1-q^4}
=\frac1{80}(54,18,6,2)_j.
\]

Consequently,

\[
F_{\rm initial}=\frac{27+0+3+2}{80}=\frac25,
\]

\[
F_{\rm later}=\frac{27+18+3+0}{80}=\frac35.
\]

The conditioning distinction is particularly important and is implemented correctly.

| Quantity | Independently obtained value |
|---|---:|
| \(P(N\ge2)\) | \(1/9\) |
| \(P(N=2)\) | \(2/27\) |
| \(P(J=B,N\ge2)\) | \(1/15\) |
| \(P(J=B\mid N\ge2)\) | \(3/5\) |
| \(P(J=B\mid N=2)\) | \(1/2\) |
| Probability of one specified oriented two-miss prefix | \(1/36\) |

For \(H_A=(1,1-2i)\),

\[
D=7,\qquad
z=\frac{-1+2i}{7},\qquad
u=v=\frac27.
\]

One miss preserves \(u\) and negates \(v\). Substitution gives exactly \(41/50\) and \(37/50\).

The two-contact interval is

\[
\frac{38-\sqrt5}{49}
\le S\le
\frac{38+\sqrt5}{49}.
\]

The unrestricted classical alternative produces \(41/49\), exceeding the admissible upper endpoint by \((3-\sqrt5)/49\). The README and JSON report this correctly.

### 4.4 Total variation and the classical comparison

At even counts the two matching-rate preparations agree. At odd \(n\), the absolute differences for the two partners both equal \(q^n\Delta\). The factor \(1/2\) in total variation cancels the two partner contributions, yielding

\[
D_{\rm joint}
=\sum_{k\ge0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

Marginalizing first gives

\[
D_{\rm partner}
=|F'-F|
=\frac{q\Delta}{1+q^2}.
\]

For the equal-thirds example, \(\Delta=2/3\), giving \(1/4\) and \(1/5\), respectively.

The classical comparison also has an exact geometric interpretation. Within the specified four-position cycle, nonnegative exit probabilities permit

\[
|u|\le c,\qquad |v|\le c.
\]

The determinant model imposes the additional restriction

\[
u^2+v^2\le c^2,
\]

since \(ab=c^2-u^2\). Thus the classical cycle permits a square in the \((u,v)\) plane, while the determinant preparations occupy the inscribed disk. The fixed-rate restrictions differ whenever \(a\ne b\).

This establishes the claimed separation cleanly. Passing the two-contact inequality cannot exclude a classical explanation.

### 4.5 Companion calculation, provenance, and attribution

Static inspection supports the following findings.

- `encounters.py` correctly tracks the Gaussian-integer numerators and the common row denominator. The factors \(dD\) and \(d^2D\) in `read_rows` correctly distinguish minors containing one scaled row from minors containing two.
- The explicit orientation sum in `run_rows` is correct. The four-term tail calculation supplies a useful independent comparison with the closed forecast formula.
- `tables.py` uses separately specified reference exit sequences, rational grid calculations, and high-precision decimal comparisons. The supplied snapshots, orbit, waits and JSON values agree with the manuscript and my recalculations.
- `generated/bound.csv` has the expected analytical grid specification and correctly positions the irrational maximum between \(31/75\) and \(83/200\). The endpoint \(q=1\) is explicitly described as a continuous extension.
- `tests/test_paper.py` covers the return classes, phase variation, degenerate products, impossible conditioning, orientation conventions, input domains, and deliberately corrupted manuscript and fixture content.
- `check_paper.py` implements manuscript-specific transcription checks. Its stored formulas are useful regression checks, although their agreement cannot independently establish the general theorems. The README acknowledges this limitation.

The `[Assumed]` and `[Calculated]` labels are appropriate. The plotted bound is a derived mathematical quantity, and its status as a model-dependent bound is clear from Theorem 4. I found no misleading provenance classification.

Cauchy–Binet is named, absorbing Markov chains and reduced-state prediction are referenced, and the prior contact rule is attributed. I found no instance in the supplied material of an elementary standard result being improperly claimed as an original discovery.

The eight page images, extracted text, and TeX agree on the mathematical statements and principal numerical results.

## 5. Confidence

These probabilities concern the claims within their stated mathematical scope. For the assumed law, the confidence concerns its explicit specification and internal consistency.

| Claim | Confidence | Reason |
|---|---:|---|
| 1. Model specification | 100% | Both defining assumptions are explicit and mathematically consistent. |
| 2. Normalization and rotation | 99.99% | Direct matrix and complex-arithmetic verification. |
| 3. Stopped law and sufficiency of \(S\) | 99.99% | Independent four-term summation and first-step decomposition agree. |
| 4. Full interval and minimax radius | 99.99% | Constructive attainability and elementary endpoint argument. |
| 5. Return criterion | 99.99% | Exhaustive four-position enumeration. |
| 6. Numerical examples | 99.99% | Direct determinant calculations and independent probability sums. |
| 7. Sharp maximum | 99.99% | Explicit extremizer and independent differentiation. |
| 8. Total variation distances | 99.99% | Direct summation with the normalization factor checked. |
| 9. Classical realization | 99.99% | Explicit valid transition probabilities reproduce the joint masses. |
| 10. Two-contact characterization | 99.99% | Direct inversion and constructive sufficiency, including the unequal example. |
| 11. Operational qualifications | 99.5% | Sound under the stated observation conditions. |

**Overall confidence: 99.8%.**

This is my probability that the central mathematical conclusions and reported principal numerical results are correct under the stipulated process. It does not assign a probability to physical realization, scientific novelty, or successful execution of the complete reproduction package.

## 6. What would change my mind

**Toward stronger acceptance**

- An independently executed clean reproduction, including verification of all supplied numerical fixtures and manuscript comparisons, would resolve the remaining computational uncertainty.
- A complete typesetting distribution would resolve the packaging issue.
- Independent experimental preparation and contact-frequency data, with sampling uncertainty accounted for, could establish empirical relevance beyond the conditional mathematics.

**Toward rejection or a narrower verdict**

- An admissible preparation violating the derived quarter-turn transformation, forecast interval, or return criterion would directly overturn the corresponding theorem.
- Evidence that the intended contact probabilities are merely marginal frequencies, with additional history-dependent transition probabilities, would invalidate the derivation of the geometric waiting law without additional assumptions.
- A reproducible discrepancy between the supplied calculations and the analytical results would require reassessment of the affected computational claims.
- A stronger assertion that these stopped observations establish a uniquely nonclassical mechanism would be contradicted by the manuscript's own classical construction.

## 7. Not checked

- I did not execute Python, run the tests, compile TeX, or recompute file checksums. The computational assessment is based on source inspection and independent mathematical calculation.
- I inspected the supplied bound table and checked its generating formula, representative entries, peak, and endpoints. I did not independently recompute every one of its 602 numerical entries.
- I could not verify the external references, linked preprint, repository contents, bibliographic details, or priority of the results. Those checks require the external documents or their supplied contents.
- I could not verify the font and publisher-mark assets referenced by the style file because they were absent from the supplied inventory.
- No experimental observations, preparation protocol, measurement model, or sampling-error analysis were supplied. The physical applicability of the exchange law therefore remains unverified.
