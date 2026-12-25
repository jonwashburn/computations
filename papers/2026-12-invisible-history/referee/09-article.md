<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T00:55:08.708815+00:00, input_sha256=d4ff44da13417fe05c155a35e49f806cfdf29e5b6582f0e0ef0df0ef30d89731 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: N/A (pure theory)

The manuscript establishes an exact first-passage law for the specified three-participant stochastic model, including sharp forecast bounds, attainable extrema, and a necessary and sufficient two-contact compatibility test. The central 40% to 60% example is mathematically correct, including its conditioning and normalization. The construction of a classical process reproducing the stopped experiment is sound and materially limits the physical interpretation. The most important problem is an ambiguous change of conditioning origin in the accompanying web exposition, which produces an incorrect prediction under its most immediate reading. I found no stop-ship mathematical defect in the manuscript.

## 2. Claims

The common hypotheses below are a matrix \(H\in\mathbb C^{3\times2}\), \(D=\det(H^\dagger H)>0\), the determinant probabilities (1), and the symmetric contact update (2), applied successively using the current preparation. Results concerning a next partner assume \(0\le q<1\).

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The rows, determinant probabilities and symmetric complex update specify the encounter process. | ASSUMED | `main.tex` §2, (1)–(2) | Explicit premises. Equal orientation probabilities are additionally assumed when orientation is recorded. No physical derivation is supplied or claimed. |
| C2 | The probabilities normalize, contacts preserve \(T\), and BC contacts rotate \((u,v)\) to \((v,-u)\). | PROVED | §2, (1)–(4) | Correct for the common hypotheses, including the stated determinant ordering and positive imaginary mixing phase. |
| C3 | The joint waiting and partner law is geometric with periodic exit probabilities, and \(F=\frac12+(u+qv)/(1+q^2)\). At fixed rates, \(S\) determines that entire law. | PROVED | §3, Theorem 1, (5)–(7) | Complete under the sequential transition rule and \(q<1\). The zero-miss-rate case is handled separately. |
| C4 | The exact attainable forecast interval is \([M-R,M+R]\), even at fixed A row and \(T\). The minimum worst-case absolute error using the shared data is \(R\). | PROVED | §4, Theorem 2, (8) | Correct for any admissible starting preparation with \(q<1\). Independent rephasing of B proves attainability within the stated preparation space. |
| C5 | An actual positive-probability sequence of misses restores the immediate rates while changing the forecast exactly under condition (9). | PROVED | §5, Theorem 3 and Table 2 | Correct for a specified initial \(H\), with \(q<1\). Exhaustion of the four coordinate positions establishes necessity and sufficiency. |
| C6 | The equal-thirds example gives \(2/5\) initially and \(3/5\) following two initial misses. The unequal example gives \(41/50\) and \(37/50\) following one miss. | PROVED | §§5, 7, Tables 1 and 3 | Correct for the two expressly chosen preparations. The numerical fixtures agree. The first comparison conditions on \(N\ge2\). |
| C7 | At matching immediate rates the shift is bounded by \(L(q)\), with sharp global maximum \((\sqrt2-1)/2\). | PROVED | §6, Theorem 4, (10) | Correct for two preparations with identical \(a,b,q\) and \(0<q<1\). The construction attains the bound through actual misses for every such \(q\). |
| C8 | Recording the wait together with the partner gives the two total variation distances in (11), with sharp joint bound \(q/(1+q)\). | PROVED | §7, Theorem 5 | Correct for two preparations with matching immediate probabilities and \(q<1\). Strict improvement requires \(q\Delta>0\). |
| C9 | A classical four-position cycle reproduces every stopped law of the determinant model. | PROVED | §8, “A classical comparison” | Explicit constructive proof. Four transient positions and two labelled exit outcomes suffice. The construction concerns observations through A's first participation. |
| C10 | At fixed admissible rates, \((S-a-qc)^2\le q^2ab\) exactly characterizes attainable two-contact probabilities. Some classical cycles violate it whenever \(q>0\) and \(a\ne b\). | PROVED | §8, Corollary 6, (12) | Correct for \(0<q<1\). At \(q=0\) the separate assertion \(S=a\) is correct. The strict separation follows from \(ab<c^2\). |
| C11 | Conditioning on the random history supplies no controlled communication mechanism, and agreement with the stopped law cannot uniquely identify the exchange mechanism. | ARGUED | §8, “Scope of the comparison”, `index.html` | Valid within the specified experiment. The classical construction establishes observational nonuniqueness. No general physical communication theorem follows. |

There is no independently supported **IDENTIFIED** physical claim. The amplitudes, their update, and the conversion of determinants into encounter probabilities constitute the model definition. The paper correctly acknowledges the additional experimental work required to connect these objects to observations.

## 3. Problems

### P1 — The web exposition changes the origin of the waiting count without saying so

**Location:** `index.html`, “What happens while A waits?”, first two paragraphs.

The text says:

> In row 1, the next AB chance is zero, so A must meet C. In row 3, the next AC chance is zero, so A must meet B.

It immediately continues:

> If A misses exactly three more meetings, the answers reverse.

Taken from the just-specified rows 1 and 3, this is false. Three further misses lead respectively to positions 0 and 2 modulo four. Both give a conditional B probability of \(1/2\).

The manuscript's Table 3 gives the correct calculation from the original two snapshots:

| Starting position | Zero further misses | One further miss | Two further misses | Three further misses |
|---|---:|---:|---:|---:|
| 0 | \(1/2\) | 0 | \(1/2\) | 1 |
| 2 | \(1/2\) | 1 | \(1/2\) | 0 |

The intended comparison is evidently between one and three further misses measured from positions 0 and 2. The subsequent diagram and numerical decomposition use that convention correctly.

**Fix:** Explicitly return to the original snapshots before comparing the two waiting counts. For example, “Starting from rows 0 and 2, exactly one further miss gives C and B respectively. Exactly three further misses reverse those answers.”

This is a localized exposition defect. The manuscript, numerical tables and interactive forecast calculations preserve the correct distinction.

### P1 — The default reproduction procedure does not numerically verify the distributed fixtures

**Location:** `reproduce.py::main`, `check_paper.py::main`, `tables.py::verify_tables`, `README.md`.

The reproduction runner verifies the distributed files against `SHA256SUMS`, then generates fresh outputs and verifies those fresh outputs. Its final calculation subprocess invokes:

```python
[*python, "check_paper.py", "--write"]
```

The original `generated/` directory is absent from that numerical comparison. A stale fixture accompanied by a correspondingly updated inventory could therefore survive the default reproduction procedure.

The README accurately says:

> The run generates four CSV files and one JSON file, then reads them back.

The separate `--verify-data` capability is useful and substantially mitigates this limitation. The missing coverage concerns the default end-to-end procedure.

**Fix:** Include `--verify-data` with the original `generated/` directory in the final subprocess, alongside `--write`. Retain the existing independent reader and mutation tests.

I found no evidence that the distributed examples actually disagree with the calculation.

### P2 — State the conditional transition hypothesis explicitly

**Location:** `main.tex` §2, immediately following (1), and Theorem 1's proof.

The law says:

> It occurs with probability \(p_{ij}\).

The proof subsequently uses:

> At each successive miss the BC probability remains \(q\).

The ordinary interpretation of the stated encounter process supports this inference. A fully explicit formulation would specify that, conditional on the entire preceding history, the next pair has probability \(p_{ij}(H_n)\), where \(H_n\) is the updated matrix.

This distinction matters because retaining a probability as an unconditional marginal alone would not establish the prefix probability \(q^n\).

**Fix:** Add a sentence specifying the conditional transition kernel. The same clarification can cover the orientation probabilities.

### P2 — The sharp classical bound depends on the particular cycle structure

**Location:** `main.tex` §8, “A classical comparison”.

The statement

> Even the global bound \(L(q)\) follows from nonnegative exit probabilities

is valid in its surrounding context, which specifies the sequence \(u,v,-u,-v\). Nonnegativity alone does not establish that bound for general classical waiting processes.

For example, two processes could have the same initial rates and constant miss probability \(q\), while after any first miss one always exits to B and the other always exits to C. Their forecast difference would be \(q\), exceeding \(L(q)\) for \(0<q<1\).

**Fix:** Begin the sentence with “Within this four-position cycle”. This preserves the result and makes its dependence on the imposed recurrence explicit.

### Provenance and attribution

I found no materially misleading provenance classification. The manuscript marks the encounter law as assumed. The example preparations are specified explicitly and recorded under `[Assumed]` in `results.json`. The numerical consequences and the sharp bound are legitimately calculated mathematical results.

The \(q=1\) entry of `bound.csv` is the continuous extension of the algebraic function. The README and figure caption explain that no next partner exists there.

Cauchy–Binet is named. Absorbing chains, lumpability and open quantum walks receive references. I found no instance in the supplied text of an elementary standard result being represented as an original discovery.

## 4. What is solid

### 4.1 Independent derivation of the contact rotation

Write
\[
U=\frac1{\sqrt2}
\begin{pmatrix}1&i\\i&1\end{pmatrix}.
\]

Direct multiplication gives
\[
U^\dagger U=I,\qquad
\det U=\frac{1-i^2}{2}=1.
\]

Consequently, mixing B and C preserves \(H^\dagger H\), its determinant, and the BC determinant. Cauchy–Binet supplies
\[
D=\sum_{i<j}|\det(H_i,H_j)|^2.
\]
Thus the three unordered probabilities sum to one.

With \(z=x\overline y\), linearity gives
\[
x'=\frac{x+iy}{\sqrt2},\qquad
y'=\frac{y+ix}{\sqrt2}.
\]

Expanding the first squared modulus,
\[
\begin{aligned}
|x'|^2
&=\frac{a+b-i z+i\overline z}{2}\\
&=\frac{a+b}{2}+\Im z\\
&=c+v.
\end{aligned}
\]

The second squared modulus is \(c-v\). For the new relative product,
\[
\begin{aligned}
x'\overline{y'}
&=\frac{(x+iy)(\overline y-i\overline x)}2\\
&=\frac{z+\overline z+i(b-a)}2\\
&=\Re z-iu.
\end{aligned}
\]

Therefore
\[
u'=v,\qquad v'=-u.
\]

**Check result:** Every sign, determinant ordering and factor of two agrees with equations (1)–(4), `encounters.py` and the web calculation.

### 4.2 Independent derivation of the stopped law

Under the sequential transition rule, the probability of surviving \(n\) contacts without A is \(q^n\). The next exit probabilities are \(c+w_n\) and \(c-w_n\), where the rotation gives
\[
(w_0,w_1,w_2,w_3)=(u,v,-u,-v).
\]

Hence
\[
P(N=n,J=B)=q^n(c+w_n)
\]
and the analogous C probability has the opposite sign before \(w_n\).

Adding gives
\[
P(N=n)=(1-q)q^n.
\]

For \(q<1\) this sums to one. The probability series are absolutely convergent since the exit probabilities are bounded.

Summing B's probabilities over a full four-position cycle and its repetitions,
\[
\begin{aligned}
F
&=\frac{c}{1-q}
+\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+
\frac{(1-q^2)(u+qv)}{(1-q^2)(1+q^2)}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

Independently,
\[
S=a+q(c+v)
=\frac{1-q^2}{2}+u+qv.
\]

It follows that
\[
F=\frac{S+q^2}{1+q^2}.
\]

At fixed rates and \(q>0\),
\[
v=\frac{S-a}{q}-c,
\]
which determines every subsequent \(w_n\). For \(q=0\), A participates immediately and \(F=S=a\).

**Check result:** Theorem 1 and equation (7) hold exactly. No independence assumption beyond the specified conditional transition rule is required.

### 4.3 The interval, reachability criterion and global optimum

The elementary identity
\[
|z|^2=ab
\]
implies \(v^2\le ab\). Since \(F\) is affine in \(v\), its stated center and radius follow.

For attainability, rephasing B by \(\lambda\) preserves its contribution to \(T\) and every determinant modulus. The transformation \(z\mapsto\lambda z\) reaches all imaginary parts in \([-\sqrt{ab},\sqrt{ab}]\). The displayed construction of \(\lambda\) has modulus one whenever \(z\ne0\). The degenerate cases are correctly separated.

The minimax assertion follows from the triangle inequality between the two attainable endpoints.

For actual missed encounters, the four positions are
\[
(u,v),\ (v,-u),\ (-u,-v),\ (-v,u).
\]
Matching the first component to its initial value gives exactly the three nontrivial return conditions in Theorem 3. In each case the second component reverses sign. Requiring \(qv\ne0\) supplies both positive reachability and a changed forecast.

For the global bound,
\[
|F'-F|
\le\frac{2q\sqrt{ab}}{1+q^2}
\le\frac{q(1-q)}{1+q^2}.
\]

The equality construction has
\[
D=1+2t^2=1/q,\qquad
a=b=t^2/D=c,\qquad v=-c.
\]
Two misses give \(v'=c\), with prefix probability \(q^2\).

I independently differentiated the bound:
\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

Its only root in the admissible interval is \(r=\sqrt2-1\). The derivative changes from positive to negative there. Substitution gives \(L(r)=r/2\).

The manuscript's alternative square identity also checks, since
\[
(r+2)(q-r)^2=(r+2)q^2-2q+r.
\]

The maximum shift is approximately \(20.71067812\) percentage points. The independently rounded endpoint percentages are \(39.64\%\) and \(60.36\%\). Their displayed difference is \(20.72\) points because of separate rounding. The reported \(20.71\) points correctly rounds the exact difference.

**Check result:** Theorems 2–4 are sound, including attainment, uniqueness of the maximizing miss probability and the degenerate cases.

### 4.4 The central example and its conditioning

For the first preparation,
\[
x=i/\sqrt3,\qquad y=-1/\sqrt3,\qquad
v=-1/3.
\]

The four forecasts, in order, are
\[
\frac25,\quad\frac15,\quad\frac35,\quad\frac45.
\]

These agree with the interactive table in `index.html`.

The distinction between two different conditioning events is essential:

| Quantity | Exact value |
|---|---:|
| \(P(N\ge2)\) | \(1/9\) |
| \(P(N=2)\) | \(2/27\) |
| \(P(N\ge2,J=B)\) | \(1/15\) |
| \(P(J=B\mid N\ge2)\) | \(3/5\) |
| \(P(J=B\mid N=2)\) | \(1/2\) |
| Probability of a specified pair of initial BC orientations | \(1/36\) |

In particular,
\[
P(N\ge2,J=B)=F-S=\frac25-\frac13=\frac1{15}.
\]

The residue masses follow directly from
\[
\frac{(1-q)q^j}{1-q^4}
=\frac{54}{80}\left(\frac13\right)^j
\quad(j=0,1,2,3).
\]

The B contributions are therefore \(27,0,3,2\) initially and \(27,18,3,0\) after the prefix. This verifies the totals \(32/80\) and \(48/80\), including the factor of nine between the two odd residue classes.

The theorem and the fixtures consistently distinguish the unrestricted future after two misses from requiring exactly two misses.

### 4.5 Total variation and the classical comparison

At even counts the two preparations have identical marked probabilities. At odd counts \(2k+1\), the B and C differences have equal absolute magnitude \(q^{2k+1}\Delta\). The factor \(1/2\) in total variation cancels the two partner contributions.

Thus
\[
D_{\rm joint}
=\sum_{k\ge0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

The partner distance follows from the difference of the two forecasts. At equal thirds, \(\Delta=2/3\), giving \(1/5\) and \(1/4\) respectively.

The classical inclusion is particularly transparent from
\[
ab=c^2-u^2.
\]

The determinant rule imposes
\[
u^2+v^2\le c^2,
\]
whereas the specified classical cycle allows
\[
|u|\le c,\qquad |v|\le c.
\]

Every determinant preparation consequently supplies valid classical exit probabilities. At \(u\ne0\), the classical choice \(v=c\) violates the determinant constraint. This establishes the strict separation asserted in the abstract for positive \(q\) and unequal rates.

For the unequal example,
\[
x=\frac{1-2i}{\sqrt7},\qquad
y=-\frac1{\sqrt7},\qquad u=v=\frac27.
\]

I obtain
\[
S=\frac{40}{49},\qquad F=\frac{41}{50},
\]
and after one miss,
\[
S'=\frac{36}{49},\qquad F'=\frac{37}{50}.
\]

The exact attainable two-contact interval is
\[
\left[\frac{38-\sqrt5}{49},\frac{38+\sqrt5}{49}\right].
\]

The classical alternative gives \(41/49\), exceeding the upper endpoint by
\[
\frac{3-\sqrt5}{49}\approx0.015590449439.
\]

The squared-coordinate excess is \(4/49\). These values agree with `generated/results.json` and the README.

### 4.6 Companion implementation and cross-document consistency

By static inspection:

- `encounters.py` correctly accounts for the B and C row denominators. The resulting squared determinant denominators are \(dD\) for pairs containing A and \(d^2D\) for BC, with \(d=2^n\).
- `run_rows` checks the full Gram matrix, the rotated coordinates, orientation summation, four-step periodicity and the geometric tail.
- `history.js` correctly rescales all three determinant weights to a common denominator \(4^n\). Its residue-mass expression is algebraically equivalent to the manuscript's.
- The contents of `snapshots.csv`, `orbit.csv` and `waits.csv` agree with the three manuscript tables.
- The bound grid formula \(i(600-i)/(600^2+i^2)\) is correct. The irrational peak is correctly inserted between \(248/600\) and \(249/600\). The inspected grid entries agree with the formula.
- The reader uses independent exit sequences for the example forecasts and separate decimal calculations for the rounded irrational quantities. The mutation tests cover several consequential errors, including reversed signs, incorrect conditioning events and altered preparation descriptions.
- The supplied `paper.txt` reproduces the substantive statements and numerical results of `main.tex`. I found no consequential discrepancy between them.

The manuscript-specific source checker is a regression checker. Its successful operation would establish agreement with its encoded expectations. The general mathematical proofs remain necessary, as the README acknowledges.

## 5. Confidence

These probabilities concern correctness within the stated mathematical scope.

| Claim | Confidence | Reason |
|---|---:|---|
| C1 | 100% as a model specification | The premises are expressly declared and mathematically well-defined. This assigns no probability to their physical realization. |
| C2 | 99.999% | Direct verification of normalization, unitarity and both rotation signs. |
| C3 | 99.999% | Independently summed the complete probability series and checked the boundary case. |
| C4 | 99.999% | The phase construction proves both the bound and its attainability while preserving the additional data. |
| C5 | 99.999% | Exhaustive four-position argument with the correct positive-probability restriction. |
| C6 | 99.999% | Direct determinant calculations and independent conditional probability arithmetic agree. |
| C7 | 99.999% | Independent differentiation, equality construction and polynomial identity agree. |
| C8 | 99.999% | Direct total variation summation verifies the normalization and denominators. |
| C9 | 99.999% | The classical transition construction explicitly reproduces every marked exit mass. |
| C10 | 99.999% | Exact algebra and the phase construction establish necessity and sufficiency. |
| C11 | 99.9% | Valid for the stipulated observations and uncontrolled random histories, with no broader physical conclusion established. |

**Overall confidence: 99.7%.** This is my probability that the manuscript's principal mathematical conclusions and reported example calculations are jointly correct under the stated model. It excludes empirical validity, scientific priority and successful execution of every supplied program.

## 6. What would change my mind

### Toward stronger acceptance

- Correcting the web exposition's waiting-count origin and explicitly stating the conditional transition kernel.
- A successful independent execution comparing both freshly calculated and distributed fixtures.
- An automated comparison of the web implementation's four forecasts and residue masses against the exact reference calculations.
- For any proposed physical application, a reproducible procedure connecting actual preparations to \(H\), together with identifiable pair records and a statistical analysis accounting for uncertainty in all the estimated rates.

### Toward rejection or narrowed acceptance

- An additional preparation constraint that disallows the independent B-row rephasing used in Theorem 2. This could invalidate the full interval and the sufficiency direction of Corollary 6 in that restricted model.
- Evidence that the intended encounter law specifies only marginal probabilities and permits additional history-dependent transition probabilities. The geometric survival argument would then require reconsideration.
- An independently established disagreement between the determinant updates and the reported exact fixtures.
- A claim that the stopped observations establish a uniquely nonclassical mechanism would conflict directly with the classical construction in §8.

For a physical realization, a statistically reliable violation of (12) under a reproducible single preparation would count against the assumed exchange law. Agreement would leave the classical explanation available.

## 7. Not checked

- **Program execution.** I inspected the Python and JavaScript sources without executing them. A clean interpreter run, test output and direct verification of the supplied `generated/` directory would be needed to certify runtime reproduction.
- **Every bound-grid decimal.** I checked the generation formula, indexing, endpoints, peak placement and representative entries. I did not independently recompute all 602 rows.
- **File integrity.** The inventory and checksum declarations were available. I did not recompute the file digests.
- **Typesetting and rendering.** The supplied inventory omits the local font and publisher-mark assets required by `recognitionphysics-paper.sty`. I could not reproduce the PDF build, inspect the original rendered mathematical typography or exercise the browser interface.
- **External references and priority.** The cited works were unavailable in the supplied material. I could not verify the bibliographic details, linked page locations, the exact relationship to *The Third Contact*, or the originality of the results relative to prior literature.
- **Physical realization.** No experimental preparation protocol, measurements, calibration data or sampling analysis were supplied. The empirical applicability of the encounter law remains unestablished.
