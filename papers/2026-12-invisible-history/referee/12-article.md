<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T01:03:08.262945+00:00, input_sha256=4180a924891ce800fdfeb14e6644e97142d371846a4b46f2f9bb3154e26e2aae -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

The manuscript establishes its principal mathematical claims under the explicitly assumed determinant probabilities and symmetric contact update. The conditional shift from 40% to 60%, the full attainable interval, the return criterion, the sharp global bound and both total variation formulas are correct. The classical comparison establishes an important limitation on identifying the proposed mechanism from observations of the stopped process. The most important qualification concerns the website's description of what a failed two-contact test excludes, since the exclusion depends on the contact update as well as the determinant probabilities. I found no stop-ship mathematical error or demonstrated numerical discrepancy.

## 2. Claims

Throughout this table, a preparation means \(H\in\mathbb C^{3\times2}\) with \(T=H^\dagger H\) and \(D=\det T>0\). The specified law assigns conditional pair probabilities following each history using the current rows and applies equation (2) to the selected pair. The standing hypothesis from Section 3 onward is \(0\leq q<1\), unless further restricted.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Complex participant rows, normalized determinant probabilities and the symmetric \(+\mathrm i\) update specify the process. | ASSUMED | `main.tex` §2, equations (1)–(2), `README.md` | Explicitly admitted. Equiprobable orientations with identical updates are additional assumptions. No physical derivation is supplied. |
| 2 | The probabilities normalize, \(T\) and the selected determinant are invariant, and a BC miss sends \((u,v)\) to \((v,-u)\). | PROVED | §2, equations (1)–(4) | Correct for every preparation. The update and determinant convention are essential to the sign of the rotation. |
| 3 | The stopped joint law is \(q^n(c\pm w_n)\), the count is geometric, and \(F=1/2+(u+qv)/(1+q^2)\). | PROVED | §3, Theorem 1 | Complete for integer \(n\geq0\) under the specified law. The geometric tail converges. The \(q=0\) case is addressed and \(q=1\) correctly excluded. |
| 4 | At fixed immediate rates, the two-contact probability \(S\) determines the entire stopped law. | PROVED | §3, equation (7) and following argument | Correct. For \(q>0\), \(S\) determines \(v\). For \(q=0\), no further parameter is needed. |
| 5 | At fixed \(a,b,q\), the attainable forecasts fill \([M-R,M+R]\), even fixing A's row and \(T\). The minimax absolute error from the shared data is \(R\). | PROVED | §4, Theorem 2 and subsequent inequality | The constructive phase variation establishes sufficiency. The endpoint argument establishes minimax optimality over single numerical forecasts. |
| 6 | A positive-probability miss sequence restores all immediate probabilities while changing \(F\) precisely when \(q>0,\ v\ne0,\ u\in\{v,0,-v\}\). | PROVED | §5, Theorem 3, Table 2 | Complete for the orbit of a specified preparation under BC contacts alone. All four residue classes are exhausted. |
| 7 | With \(A=(1,\mathrm i)\), \(B=(1,0)\), \(C=(0,1)\), the forecast changes from \(2/5\) to \(3/5\) after two initial misses, with unchanged immediate probabilities and remaining-wait distribution. | PROVED | §§1, 5, 7, Tables 1 and 3 | Correct, including the \(1/9\) conditioning probability and the decomposition into 80 probability units. |
| 8 | With \(A=(1,1-2\mathrm i)\) and the same B and C, one miss suffices to change \(F\) from \(41/50\) to \(37/50\) at unchanged rates. | PROVED | §5, one-miss example | Direct substitution verifies every reported value. |
| 9 | The sharp maximum forecast difference at fixed \(0<q<1\) is \(L(q)=q(1-q)/(1+q^2)\), with global maximum \((\sqrt2-1)/2\). | PROVED | §6, Theorem 4 | Correct for pairs of preparations sharing all immediate probabilities, optimizing over those rates at fixed \(q\). Two actual misses attain the bound. |
| 10 | At matching immediate rates, partner and joint total variation distances are \(q\Delta/(1+q^2)\) and \(q\Delta/(1-q^2)\). | PROVED | §7, Theorem 5 | Correct for \(\Delta=\lvert v'-v\rvert\). The sharp joint upper bound \(q/(1+q)\) follows. |
| 11 | A classical four-position cycle reproduces every stopped law in the model. At fixed rates with \(q>0\), determinant-model attainability of \(S\) is equivalent to \((S-a-qc)^2\leq q^2ab\). | PROVED | §8, classical construction and Corollary 6 | Correct. The classical construction has four transient positions and two possible exit labels. The exclusion test concerns the specified exchange dynamics. |
| 12 | Conditioning on randomly occurring misses supplies no mechanism for imposing those misses or transmitting a chosen message. Physical testing requires additional experimental capabilities. | ARGUED | §8, scope discussion, `index.html` | Valid within the specified process. No intervention variable or communication protocol is provided. This is a limited interpretation of conditioning, without a general physical no-signalling theorem. |

There is no substantive **IDENTIFIED** claim establishing that these mathematical rows, phases or contacts correspond to an observed physical system. The proposed observational test is conditional on such an identification becoming available.

## 3. Problems

### P0 — None found

I found no false theorem, incorrect sign, missing normalization factor, broken domain restriction or established table mismatch.

### P1 — No demonstrated defect of this severity

The supplied verification code is extensive for a manuscript of this size. Its limitations are discussed below and in Section 7.

### P2 — The website abbreviates the scope of the exclusion test

**Location:** `index.html`, “What limits does the law impose?” and “A result the exchange law rules out.”

The website says:

> One of those results would rule the determinant law out.

Corollary 6 is more precise:

> A proposed probability \(S\) of meeting B first within two contacts is attainable under (1) and (2) exactly when

The distinction matters. Equation (1) alone does not imply the exclusion.

For example, keep the unequal preparation and the determinant probability prescription. Replace the BC update by the unitary matrix

\[
V=\frac1{\sqrt6}
\begin{pmatrix}
2-\mathrm i&\mathrm i\\
\mathrm i&2+\mathrm i
\end{pmatrix}.
\]

This matrix has determinant one and orthonormal rows. Acting on the initial coordinate rows, it gives

\[
H'_C=\frac{(\mathrm i,2+\mathrm i)}{\sqrt6}
=\frac{\mathrm i H_A}{\sqrt6}.
\]

Consequently \(p'_{AC}=0\), \(p'_{BC}=1/7\), and \(p'_{AB}=6/7\). Equation (1) then permits

\[
S=\frac57+\frac17\frac67=\frac{41}{49}.
\]

This alternative changes equation (2). It presents no counterexample to Corollary 6.

**Fix:** Say that a violation excludes the specified determinant-and-contact model. The manuscript already provides the necessary qualification.

### P2 — The classical comparison's structural restrictions deserve explicit repetition

**Location:** `main.tex` §8, classical comparison, and `index.html`, four-position dial description.

The manuscript says:

> Even the global bound \(L(q)\) follows from nonnegative exit probabilities

This is correct within the cycle just defined, which has constant \(q\) and the special imbalance sequence \(u,v,-u,-v\). Nonnegative exit probabilities across arbitrary four-position cycles do not yield this bound.

For instance, take \(q=c=1/3\) and compare the two cycles with imbalance sequences

\[
(0,c,c,c),\qquad (0,-c,-c,-c).
\]

Both have identical initial probabilities and nonnegative exits. Their forecast difference is

\[
2c\frac{q+q^2+q^3}{1-q^4}
=\frac{13}{40}>\frac15.
\]

The manuscript's construction is sound. The website describes the probabilities at the four positions more freely, which obscures the distinction.

**Fix:** Explicitly retain constant miss probability and the two-step sign reversal when discussing the classical derivation of \(L(q)\).

### P2 — The conditional transition assumption is clearest in the README

**Location:** `main.tex` §2 versus `README.md`, model assumptions.

The manuscript states:

> It occurs with probability \(p_{ij}\).

The README states the needed interpretation explicitly:

> After each history, use the current rows to determine the conditional probabilities of the next meeting.

The latter formulation makes the multiplication of successive conditional probabilities in Theorem 1 unambiguous. The manuscript's natural reading is consistent with it.

**Fix:** Include the README's conditional interpretation in the manuscript's first assumption block.

### P2 — The executable comparisons leave some scientific prose and the website uncovered

**Location:** `check_paper.py`, especially `check_tables`, `check_text` and `compare`, and `tests/test_paper.py`.

The source comparisons inspect selected prose, displayed equations, numerical expressions, table contents and figure elements. They do not establish semantic agreement of all prose.

For example, replacing “Every odd count gives opposite answers” with “Every even count gives opposite answers” in Table 3's caption appears capable of passing the supplied comparisons. The caption's provenance marker is counted, while this particular mathematical assertion is not checked.

The browser implementation and its static fallback tables are also outside the Python reproduction pipeline.

The README acknowledges the limitations of prose verification. I found no actual wrong value resulting from these omissions.

**Fix:** Add a regression test for the parity assertion and compare the website's four forecast rows and probability-share totals against the reference calculations.

### P2 — The supplied materials are insufficient for the advertised typesetting workflow

**Location:** `README.md`, typesetting paragraph, `recognitionphysics-paper.sty`, `MANIFEST.txt`.

The README refers to bundled fonts and the institute mark. The style file requires local font files and `brand/recognition-physics-mark.pdf`. These are absent from the supplied inventory.

This establishes a limitation of the review package. It does not establish that the linked distribution is missing those assets.

**Fix:** Include the necessary assets in any package intended to support independent typesetting, or distinguish the numerical reproduction package from the complete publication package.

## 4. What is solid

### 4.1 Independent derivation of the rotation

Let

\[
U=\frac1{\sqrt2}
\begin{pmatrix}1&\mathrm i\\ \mathrm i&1\end{pmatrix}.
\]

Direct multiplication gives \(U^\dagger U=I\), and

\[
\det U=\frac{1-\mathrm i^2}{2}=1.
\]

Thus applying \(U\) to B and C preserves their combined Gram contribution and their determinant. A's row is untouched. Cauchy–Binet gives

\[
D=\sum_{i<j}|\det(H_i,H_j)|^2,
\]

so the prescribed probabilities normalize and \(q\) remains fixed.

With \(z=x\bar y\), \(v=\operatorname{Im}z\), the determinant convention gives

\[
x'=\frac{x+\mathrm i y}{\sqrt2},
\qquad
y'=\frac{y+\mathrm i x}{\sqrt2}.
\]

Expanding the first modulus,

\[
\begin{aligned}
|x'|^2
&=\frac{a+b-\mathrm i z+\mathrm i\bar z}{2}\\
&=\frac{a+b+2v}{2}=c+v.
\end{aligned}
\]

Similarly, \(|y'|^2=c-v\). The transformed cross product is

\[
\begin{aligned}
x'\bar y'
&=\frac{z+\bar z+\mathrm i b-\mathrm i a}{2}\\
&=\operatorname{Re}z-\mathrm i u.
\end{aligned}
\]

Therefore

\[
u'=v,\qquad v'=-u.
\]

**Finding:** Every sign and factor in equations (1)–(4) holds. The \(+\mathrm i\) convention and the ordering of the determinants have been used consistently.

### 4.2 Independent derivation of the stopped law

The probability of surviving \(n\) contacts without A is \(q^n\), since every surviving history has the same conditional miss probability. No independent, identically distributed assumption about the entire pair sequence is required.

The next AB probability is \(c+w_n\). Hence

\[
P(N=n,J=B)=q^n(c+w_n).
\]

Adding the C probability gives \(q^n(1-q)\). Its sum is one for \(q<1\).

For the partner forecast, grouping four consecutive positions yields

\[
\begin{aligned}
F
&=\frac{c}{1-q}
+\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+\frac{(1-q^2)(u+qv)}
{(1-q^2)(1+q^2)}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

The series is absolutely convergent because \(|w_n|\leq c\) and \(q<1\).

The two-contact probability is

\[
S=a+q(c+v)
=\frac{1-q^2}{2}+u+qv.
\]

It follows that

\[
\frac{S+q^2}{1+q^2}
=\frac12+\frac{u+qv}{1+q^2}=F.
\]

**Finding:** Equations (5)–(7) are exact. The summation, cancellation and normalization steps all hold on the stated domain.

### 4.3 Independent calculation of the headline example

For the equal-thirds preparation,

\[
T=\begin{pmatrix}2&\mathrm i\\-\mathrm i&2\end{pmatrix},
\qquad D=4-1=3.
\]

The ordered determinants give

\[
x=\frac{\mathrm i}{\sqrt3},
\qquad y=-\frac1{\sqrt3},
\]

and therefore

\[
(q,u,v)=\left(\frac13,0,-\frac13\right).
\]

The complete orbit is as follows.

| Prior BC contacts modulo four | \(u\) | \(v\) | AB | AC | \(F\) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | \(-1/3\) | \(1/3\) | \(1/3\) | \(2/5\) |
| 1 | \(-1/3\) | 0 | 0 | \(2/3\) | \(1/5\) |
| 2 | 0 | \(1/3\) | \(1/3\) | \(1/3\) | \(3/5\) |
| 3 | \(1/3\) | 0 | \(2/3\) | 0 | \(4/5\) |

The conditioning event has probability

\[
P(N\geq2)=\frac19.
\]

The joint probability of this event and eventual first partner B is

\[
P(N\geq2,J=B)=\frac25-\frac13=\frac1{15}.
\]

Thus

\[
P(J=B\mid N\geq2)=\frac{1/15}{1/9}=\frac35.
\]

The distinction between a prefix and an exact count is handled correctly:

\[
P(N=2)=\frac2{27},\qquad
P(J=B\mid N=2)=\frac12.
\]

For the four residue classes, summing the geometric tails gives

\[
\frac{1-q}{1-q^4}(1,q,q^2,q^3)
=\frac1{80}(54,18,6,2).
\]

The initial B contributions are \(27,0,3,2\), and the later contributions are \(27,18,3,0\). Their totals are 32 and 48.

**Finding:** The manuscript, extracted PDF text, README, website, `snapshots.csv`, `waits.csv` and relevant JSON entries agree. The 80 shares are an exact probability decomposition. They carry no sample-size interpretation.

### 4.4 The interval and sharp maximum

The identity

\[
v^2+(\operatorname{Re}z)^2=ab
\]

gives the necessary restriction \(|v|\leq\sqrt{ab}\). Multiplying B's row by a unit scalar rotates \(z\) without changing any rate, A's row or \(T\). The manuscript's explicit scalar has modulus one and produces every requested imaginary component.

The resulting forecast diameter is

\[
\frac{2q\sqrt{ab}}{1+q^2}
\leq\frac{q(1-q)}{1+q^2}.
\]

The equality construction has \(t^2=(1-q)/(2q)\), \(D=1/q\) and \(v=-t^2/D=-c\). Two misses reverse \(v\), attaining the upper bound.

An independent differentiation gives

\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

The unique positive root is \(r=\sqrt2-1\), with positive derivative before it and negative derivative afterward. Substitution gives \(L(r)=r/2\).

The manuscript's alternative factorization also checks, since

\[
(r+2)(q-r)^2=(r+2)q^2-2q+r
\]

using \(r^2+2r=1\).

The reported values \(39.64\%\), \(60.36\%\) and \(20.71\) percentage points are correctly rounded independently from the exact expressions.

**Finding:** Theorem 4 establishes a genuinely sharp bound within the assumed model. The upper endpoint \(q=1\) is correctly treated as a continuous extension of the curve only.

### 4.5 Total variation and the unequal-rate exclusion

At odd counts the B and C mass differences have opposite signs and equal magnitudes \(q^{2k+1}\Delta\). The factor \(1/2\) in total variation cancels the two contributions. Consequently

\[
D_{\rm joint}=\sum_{k\geq0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

For the binary partner law the distance is \(|F'-F|\). At equal thirds, \(\Delta=2/3\) gives \(1/4\) and \(1/5\), respectively.

For the unequal example,

\[
x=\frac{1-2\mathrm i}{\sqrt7},
\qquad y=-\frac1{\sqrt7},
\]

so \(a=5/7,\ b=q=1/7,\ u=v=2/7\). One rotation gives \(u'=2/7,\ v'=-2/7\).

This produces

\[
S=\frac{40}{49},\quad S'=\frac{36}{49},
\qquad F=\frac{41}{50},\quad F'=\frac{37}{50}.
\]

The admissible two-contact interval is

\[
\left[\frac{38-\sqrt5}{49},
      \frac{38+\sqrt5}{49}\right].
\]

The classical choice \(v=3/7\) gives \(41/49\), exceeding the upper endpoint by

\[
\frac{3-\sqrt5}{49}\approx0.015590449439.
\]

All these quantities agree with `generated/results.json`.

### 4.6 Verification architecture, provenance and attribution

The Gaussian-integer numerator representation in `encounters.py` gives the correct powers of the common row denominator. In particular, the BC squared determinant needs the factor \(d^2\) in its denominator, while the BA and CA squared determinants need \(d\). The implementation does this correctly.

The four-term geometric summation provides a useful independent check of the closed form. The rational enclosure of the irrational maximum and the separate decimal calculation in `tables.py` are sound approaches.

The browser calculation in `history.js` correctly brings the three determinant weights to a common denominator \(4^n\). Its four-state example stays within exact integer representation for the intermediate integer calculations.

The provenance distinction is substantially honest. The law and preparations are explicitly assumed. The tables, bounds and forecasts are mathematical calculations conditional on those inputs. I found no calculated entry being represented as experimental evidence and no material need to relabel a reported numerical bound as empirical input.

Cauchy–Binet is identified by name. Absorbing chains and lumpability are attributed. The passage-time literature is acknowledged. I found no instance of a standard result being passed off as an original discovery.

## 5. Confidence

These probabilities concern the stated mathematical propositions and interpretations. They do not assign empirical credibility to the underlying exchange law.

| Claim | Probability | Reason |
|---|---:|---|
| 1 | 100% | The assumptions define a coherent probability process on the specified preparation space. |
| 2 | 99.99% | Direct matrix and determinant expansion verifies normalization, invariance and rotation. |
| 3 | 99.99% | Independent geometric summation reproduces the joint law and forecast. |
| 4 | 99.99% | Explicit algebra recovers the missing coordinate whenever it affects the stopped law. |
| 5 | 99.99% | The unit-phase construction supplies every point, including the degenerate cases. |
| 6 | 99.99% | Exhaustive enumeration of the four orbit positions proves necessity and sufficiency. |
| 7 | 99.99% | Direct calculation verifies the conditional event, both forecasts and all residue masses. |
| 8 | 99.99% | The unequal preparation and its successor agree exactly with the reported fractions. |
| 9 | 99.99% | The constructive extremizer, differentiation and algebraic identity agree. |
| 10 | 99.99% | Direct summation of the absolute mass differences verifies both factors. |
| 11 | 99.99% | The classical construction reproduces the marked masses, and the phase construction proves the converse test. |
| 12 | 99.5% | The stated model contains no control mechanism for selecting the conditioning event. Broader physical claims would need additional assumptions. |

**Confidence in the work as a whole: 99.5%.**

This is my probability that the central mathematical conclusions and principal reported numerical examples are correct within the explicitly assumed model. It excludes empirical applicability, priority, successful execution of every supplied test and byte-for-byte reproduction of the distributed artifacts.

## 6. What would change my mind

**Toward greater confidence**

- A successful independent execution of the complete reproduction workflow against the distributed fixtures, including all 602 curve entries.
- Independent browser tests covering the four conditional forecasts and static fallback data.
- A complete publication package permitting direct comparison of the typeset mathematics and figure with the source.

**Toward a materially worse verdict**

- A valid preparation for which the determinant update violates the stated rotation or the stopped-law formula.
- A counterexample to the fixed-\(T\), fixed-A phase construction, or an admissible forecast outside its claimed interval.
- A demonstrated fixture disagreement or a reproducible failure of the supplied verification program on the unmodified materials.
- Evidence that a physical interpretation is being asserted elsewhere as a consequence of these mathematical results without additional support.

**For a physical claim**

A meaningful experiment would require reproducible preparation, recorded pair identities, reliable detection of consecutive BC contacts, and joint uncertainty estimates for \(a,b,q,S\). A statistically established violation of equation (12) under those conditions would reject the specified model. Agreement would retain the classical construction as an explanation.

## 7. Not checked

- I read the supplied manuscript, extracted PDF text, website sources, verification code, tests, fixtures, documentation, style file and inventories. I did not execute any program.
- I did not independently recompute every decimal and reduced fraction in `generated/bound.csv`. I checked the grid formula, selected entries, the peak insertion and the endpoint conventions. Full verification would require executing the independent reader or equivalent arithmetic.
- I did not recompute the SHA-256 digests. That would require the original file bytes and a digest calculation.
- I could not verify actual PDF rendering, figure geometry, font availability or browser interaction. The raw PDF, referenced publication assets and a rendering environment would be needed.
- I could not independently verify the linked references, bibliographic details, earlier preprint, publication history or priority. Their full texts and external bibliographic records would be needed.
- No experimental data, physical preparation procedure or operational derivation of the assumed exchange dynamics was supplied. Their physical validity remains unassessed.
