<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-25T00:36:38.864841+00:00, input_sha256=d67b2c19c4269d997c832ccb00ebec1e1fa26f7dca76d0ba37f852769766838b -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: N/A (pure theory)

The manuscript establishes its central mathematical claims under the explicitly specified determinant probability law and symmetric contact update. All five theorems and the corollary are sound, including the sharpness constructions, the positive-probability history criterion and the distinction between conditional and unconditional forecasts. The companion calculations agree with the mathematical results I independently reconstructed. The paper establishes neither a physical law of nature nor a uniquely nonclassical mechanism, and its concluding discussion substantially respects those limits. The most consequential discrepancy is the loss of complex conjugation bars in the supplied extracted text, which makes some of its equations mathematically incorrect when read literally.

## 2. Claims

The common hypotheses below are a matrix \(H\in\mathbb C^{3\times2}\) with \(D=\det(H^\dagger H)>0\), pair selection according to equation (1) evaluated at the current preparation, and the update (2) with phase \(+\mathrm i\). I understand pair selection as the conditional transition law given the preceding contacts. All first-encounter results additionally require \(0\le q<1\).

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Complex rows, normalized determinant probabilities and symmetric mixing specify the encounter process. | ASSUMED | `main.tex`, §2, (1)–(2) | Explicitly admitted. Equal orientation probabilities are also assumed. These are legitimate mathematical premises without supplied empirical validation. |
| 2 | Probabilities normalize, the Gram matrix and selected determinant are invariant, and a BC contact sends \((u,v)\) to \((v,-u)\). | PROVED | §2, (1)–(4) | Correct under the common hypotheses, including at zero and unit miss probability. The signs depend on the conjugation and the specified \(+\mathrm i\) update. |
| 3 | The complete first-encounter law is geometric with periodic partner probabilities, and one additional two-contact probability determines it at fixed immediate rates. | PROVED | §3, Theorem 1, (5)–(7) | Correct for every integer \(n\ge0\) and \(q<1\). The case \(q=0\) is handled separately. No independence of successive pair identities is required. |
| 4 | The compatible forecasts form exactly the stated closed interval, even with A's row and \(T\) fixed. Its radius is the minimax absolute forecast error. | PROVED | §4, Theorem 2, (8), following argument | Correct for any existing admissible preparation with \(q<1\), allowing arbitrary complex row phases. The construction proves sufficiency, including the degenerate interval cases. |
| 5 | A positive-probability miss history can restore the immediate rates while changing the forecast exactly under condition (9). | PROVED | §5, Theorem 3 | Correct for a specified initial \(H\), considering finite BC-only prefixes. This is an existence criterion for such a prefix. |
| 6 | The equal-thirds example changes the B forecast from \(2/5\) to \(3/5\) after two misses. The unequal example changes it from \(41/50\) to \(37/50\) after one. | PROVED | §§5, 7, Tables 1–3 | Correct for the two stated preparations. The equal-thirds comparison conditions on at least two misses. |
| 7 | The sharp shift at fixed \(q\) is \(L(q)=q(1-q)/(1+q^2)\), with unique maximizing \(q=\sqrt2-1\). | PROVED | §6, Theorem 4, (10) | Correct for \(0<q<1\), comparing preparations with matching immediate rates. Attainment by two actual misses is established for every such \(q\). |
| 8 | Observing both the miss count and partner gives the stated total variation distance and sharp bound \(q/(1+q)\). | PROVED | §7, Theorem 5, (11) | Correct for two preparations with matching immediate probabilities and \(q<1\). The bound is sharp over preparations at fixed \(q\). |
| 9 | A classical four-position absorbing chain reproduces the entire stopped experiment. | PROVED | §8, “A classical comparison” | The explicit transition construction suffices. It requires \(0\le q<1\) and nonnegative exit probabilities at all four positions. |
| 10 | The two-contact inequality exactly characterizes determinant-model compatibility and excludes some otherwise valid four-position cycles at unequal rates. | PROVED | §8, Corollary 6, (12) | Correct for admissible fixed rates and \(0<q<1\). At \(q=0\), only \(S=a\) is possible. Compatibility does not identify the underlying mechanism. |
| 11 | Partner identity can be recorded without elapsed-time measurements, whereas sorting by missed contacts requires additional observational access. | ARGUED | §8, “Scope of the comparison” | Valid as a conditional operational observation. No experimental implementation or statistical validation is supplied. |

There is no separately established **IDENTIFIED** claim connecting the amplitudes to measured physical quantities. Such an identification would require an operational specification of the preparations and contact observations, followed by measured conditional frequencies. The manuscript acknowledges this limitation.

## 3. Problems

**No P0 defect was found in the mathematical manuscript or in the numerical results I independently checked.**

### P1 — Complex conjugation disappears from the extracted mathematical text

**Location:** `paper.txt`, §2, equation (3) and the calculation preceding (4), and §4, proof of Theorem 2.

The extraction gives

> \(v=\operatorname{Im}(xy)\)

and subsequently

> \(z=xy\).

The TeX source instead gives

> \(v=\operatorname{Im}(x\overline y)\)

and

> \(z=x\overline y\).

The code in `encounters.py`, `read_rows`, agrees with the TeX through `(x*y.conj()).im`.

This distinction changes predictions. After one miss in the unequal example,

\[
x'=\frac{1-3i}{\sqrt{14}},\qquad
y'=\frac{1+i}{\sqrt{14}}.
\]

Consequently,

\[
\operatorname{Im}(x'\overline{y'})=-\frac27,\qquad
\operatorname{Im}(x'y')=-\frac17.
\]

The latter would produce \(38/50\) instead of the correct \(37/50\).

This is a substantive transcription defect in the extracted representation. There is no evidence here that the original rendered PDF lacks the bars.

**Fix:** Supply a mathematical text extraction that preserves conjugation, or use explicit `conj` notation in an accessible text version.

### P1 — The verification of assumption descriptions is partly self-referential

**Location:** `README.md`, “Reproduce the calculations”, and `tables.py`, `summary` and `_reference_json`.

The README says the program

> compares every entry with separate reference calculations and exact expected values.

Both the generated and reference JSON obtain their preparation descriptions from the same `PREPARATIONS` constant and their law description from the same `ASSUMPTIONS` constant.

A mistaken change to the declared initial row in `PREPARATIONS`, for example, could therefore survive generation and verification while the numerical calculation continued using the original row. The existing mutation tests exercise changes to generated files and manuscript content, which is valuable, but they do not close this particular gap.

The supplied descriptions are correct. This is a coverage limitation concerning provenance.

**Fix:** Independently check the structured preparation and contact-law descriptions against the actual calculation inputs, or qualify the README's description of the independence of the comparisons.

### P2 — The abstract could specify the history criterion more precisely

**Location:** `main.tex`, abstract and Theorem 3.

The abstract says

> show exactly when a single history can connect two different forecasts.

The theorem establishes when

> a finite sequence of misses of positive probability restores all immediate pair probabilities and changes \(F\).

The theorem is precise. The abstract's wording could also suggest a characterization of reachability between arbitrary specified preparations or through arbitrary contacts.

**Fix:** Specify that the criterion concerns BC-only histories returning to the same immediate probabilities.

### P2 — The direction of the model comparison could be clearer

**Location:** `main.tex`, abstract and §8.

The abstract says

> a two-contact test rules out some such cycles.

The corollary instead characterizes when a proposed \(S\)

> is attainable under (1) and (2).

These statements agree when the first is understood as excluding some classical cycles from representation by the determinant model. The observational implication deserves equal prominence. An observed violation of (12) would exclude the determinant model while potentially retaining the classical comparison.

The closing sentence, “Passing the test leaves the classical explanation available,” is correct.

**Fix:** State the inclusion of the two model classes explicitly in the abstract.

### P2 — Complex determinant terminology

**Location:** `main.tex`, §2, immediately following (1).

The phrase

> the three squared determinants sum to \(D\)

should read “the three squared moduli of the determinants sum to \(D\).” Ordinary complex squares do not satisfy this identity. Equation (1) and the implementation already use the correct operation.

## 4. What is solid

### Independent derivation A — Normalization, rotation and first passage

Cauchy–Binet gives

\[
\det(H^\dagger H)=
\sum_{i<j}|\det(H_i,H_j)|^2.
\]

Since \(D>0\), division by \(D\) produces a valid probability vector.

The contact matrix is

\[
U=\frac1{\sqrt2}
\begin{pmatrix}1&i\\i&1\end{pmatrix}.
\]

Direct multiplication gives \(U^\dagger U=I\) and

\[
\det U=\frac{1-i^2}{2}=1.
\]

Thus \(T\) and the selected determinant are preserved. For BC contacts, \(q\) consequently remains constant.

Set \(z=x\overline y\). Expanding the updated determinants gives

\[
\begin{aligned}
|x'|^2
&=\frac{a+b+i\overline z-iz}{2}
=c+v,\\
|y'|^2
&=\frac{a+b+iz-i\overline z}{2}
=c-v,\\
x'\overline{y'}
&=\frac{z+\overline z-ia+ib}{2}\\
&=\operatorname{Re}z-iu.
\end{aligned}
\]

Hence \(u'=v\) and \(v'=-u\). Every sign and factor of two is correct in the TeX.

The probability of surviving \(n\) contacts without A follows from the product of successive conditional miss probabilities,

\[
P(N\ge n)=q^n.
\]

Multiplication by the exit probabilities gives (5). Their sum is \(q^n(1-q)\), which normalizes for \(q<1\).

The B forecast is therefore

\[
\begin{aligned}
F
&=\sum_{n\ge0}q^n(c+w_n)\\
&=\frac{c}{1-q}
 +\frac{u+qv-q^2u-q^3v}{1-q^4}\\
&=\frac12+\frac{u+qv}{1+q^2}.
\end{aligned}
\]

Absolute convergence follows from \(|w_n|\le c\) and \(q<1\). There is no unstated integrability problem.

For \(S=a+q(c+v)\),

\[
S=c(1+q)+u+qv
=\frac{1-q^2}{2}+u+qv,
\]

which yields exactly

\[
F=\frac{S+q^2}{1+q^2}.
\]

At \(q=0\), the first contact necessarily includes A. At \(q=1\), the stopped partner is undefined. Both exclusions are correctly respected.

### Independent derivation B — The interval and its sharp maximum

Since

\[
|z|^2=ab=c^2-u^2,
\]

the determinant constraint is equivalently

\[
u^2+v^2\le c^2.
\]

At fixed rates, the allowed range of \(v\) is precisely \([-\sqrt{ab},\sqrt{ab}]\). Indeed, multiplying B's row by a unit scalar preserves its contribution to \(T\), preserves every determinant modulus and rotates \(z\) through its full circle.

For \(z\ne0\), the manuscript's choice

\[
\lambda=\frac{\sqrt{ab-(v')^2}+iv'}{z}
\]

has modulus one, and \(\operatorname{Im}(\lambda z)=v'\). Thus the entire interval is attained while retaining the specified A row and Gram matrix.

The resulting diameter is

\[
2R=\frac{2q\sqrt{ab}}{1+q^2}
\le\frac{q(1-q)}{1+q^2}.
\]

The upper inequality becomes equality exactly when \(a=b\) for positive \(q\). The proposed preparation with \(t^2=(1-q)/(2q)\) gives

\[
D=1+2t^2=\frac1q,\qquad
v=-\frac{t^2}{D}=-c.
\]

Two misses reverse \(v\), providing the required history with probability \(q^2>0\).

An independent differentiation gives

\[
L'(q)=\frac{1-2q-q^2}{(1+q^2)^2}.
\]

The unique interior maximum occurs at \(r=\sqrt2-1\), and \(L(r)=r/2\). The manuscript's alternative completed-square identity also checks because \(r(r+2)=1\).

The reported numbers are correct.

| Quantity | Independently checked value |
|---|---:|
| Equal-thirds maximum shift | \(1/5\) |
| Equal-thirds minimax error | \(1/10\) |
| Maximizing miss probability | \(0.414213562373\) |
| Global maximum shift | \(0.207106781187\) |
| Lower maximizing forecast | \(39.64\%\) |
| Upper maximizing forecast | \(60.36\%\) |
| Maximum shift in percentage points | \(20.71\) |

The rounded endpoints differ by 20.72 percentage points. This is a harmless consequence of independently rounding the endpoints and their exact difference.

### Independent derivation C — Conditioning in the equal-thirds example

The initial normalized determinants are

\[
x=i/\sqrt3,\qquad y=-1/\sqrt3.
\]

They give \(u=0\), \(v=-1/3\), \(q=1/3\). Two updates use

\[
U^2=\begin{pmatrix}0&i\\i&0\end{pmatrix},
\]

so the updated B and C rows are exactly those stated, and \(v\) becomes \(1/3\).

Substitution gives the following comparison.

| Quantity | Initially | After the two-miss prefix |
|---|---:|---:|
| \(a,b,q\) | \(1/3,1/3,1/3\) | \(1/3,1/3,1/3\) |
| \(S\) | \(1/3\) | \(5/9\) |
| \(F\) | \(2/5\) | \(3/5\) |

The conditional calculation independently confirms the result:

\[
P(N\ge2,J=B)=F-S=\frac1{15},
\]

\[
P(J=B\mid N\ge2)
=\frac{1/15}{1/9}=\frac35.
\]

In contrast, \(P(N=2)=2/27\) and \(P(J=B\mid N=2)=1/2\). The README, JSON and tests correctly distinguish these events.

The residue probabilities are

\[
\frac1{80}(54,18,6,2),
\]

and the B contributions are respectively \((27,0,3,2)\) and \((27,18,3,0)\). Their totals reproduce the two forecasts. These agree with `generated/waits.csv`.

### Return histories and total variation

The four successive coordinate pairs are

\[
(u,v),\quad(v,-u),\quad(-u,-v),\quad(-v,u).
\]

Equating the first coordinate to \(u\) in the last three positions gives exactly \(u=v\), \(u=0\), and \(u=-v\). Each applicable position reverses the second coordinate. A forecast change then requires \(qv\ne0\). The proof covers all longer finite prefixes by periodicity.

For total variation, only odd counts contribute when the immediate rates match. At each odd \(n\), the two partner masses differ by opposite amounts of magnitude \(q^n\Delta\). The factor \(1/2\) in total variation cancels the two contributions. Thus

\[
D_{\rm joint}
=\sum_{k\ge0}q^{2k+1}\Delta
=\frac{q\Delta}{1-q^2}.
\]

The partner distance follows directly from the difference of binary forecasts. For the equal-thirds example, \(\Delta=2/3\), giving \(1/4\) jointly and \(1/5\) for the partner. There is no normalization or factor error.

### Classical comparison and unequal-rate example

The classical cycle permits the square \(|u|,|v|\le c\). The determinant model permits the disk \(u^2+v^2\le c^2\). This supplies a direct geometric explanation of the strict restriction at unequal rates.

In the unequal example,

\[
x=\frac{1-2i}{\sqrt7},\qquad
y=-\frac1{\sqrt7},
\]

so \(u=v=2/7\), as stated. The initial and successor forecasts are \(41/50\) and \(37/50\).

The permitted two-contact interval is

\[
\left[\frac{38-\sqrt5}{49},\frac{38+\sqrt5}{49}\right].
\]

The unrestricted proposal \(41/49\) exceeds its upper endpoint by

\[
\frac{3-\sqrt5}{49}\approx0.015590449439.
\]

This agrees with `generated/results.json`. The unrestricted cycle is a valid classical process, and its incompatibility with the determinant law is correctly reported.

### Companion material, attribution and provenance

The Gaussian-integer implementation correctly tracks the factors \(\sqrt{2^n}\) in the two mixed rows. In particular, the BC determinant requires the squared scale \(d^2D\) in its probability denominator, whereas the determinants involving A require \(dD\). `read_rows` implements this distinction correctly.

The four-term geometric-tail calculation supplies a useful independent numerical check of the simplified forecast formula. The endpoint, impossible-conditioning, phase-variation and return-position tests address meaningful failure modes.

The supplied short CSV tables and central JSON quantities agree with the manuscript. For the curve data, the integer-index reference formula

\[
L(i/600)=\frac{i(600-i)}{600^2+i^2}
\]

is correct, as are the checked grid entries, peak insertion and continuous extension at \(q=1\).

The `[Assumed]` and `[Calculated]` distinctions are substantively appropriate. The bounds are derived mathematically from disclosed assumptions. I found no model input disguised as a measured or independently established physical result.

Cauchy–Binet is explicitly named. The absorbing-chain treatment and reduced-state context are attributed. I found no demonstrated misappropriation of a standard result in the supplied material.

## 5. Confidence

These probabilities express my assessment of the claims within their stated mathematical and operational domains.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Specified stochastic model | 100% | The premises are explicit and define a coherent mathematical process. This assigns no probability to physical applicability. |
| 2. Normalization and rotation | 99.99% | Direct complex matrix multiplication establishes every identity. |
| 3. Stopped law and two-contact sufficiency | 99.99% | The conditional product and convergent geometric sums independently reproduce the formulas. |
| 4. Full interval and minimax radius | 99.99% | The unit-phase construction establishes the entire converse. |
| 5. Return-history criterion | 99.99% | Exhaustion of four residue classes is complete. |
| 6. Numerical examples | 99.99% | Independently recalculated determinants, forecasts and conditional masses agree. |
| 7. Sharp global bound | 99.99% | Both the extremizing construction and independent maximization check. |
| 8. Total variation formulas | 99.99% | Direct summation gives the claimed distances with the correct normalization. |
| 9. Classical representation | 99.99% | Explicit valid transitions reproduce the stopped law exactly. |
| 10. Two-contact compatibility test | 99.99% | Algebraic inversion and the established interval converse suffice. |
| 11. Operational observations | 99% | Sound given distinguishable partners and suitable access to contact records. |

**Work as a whole: 99.5%.** This is my probability that the central mathematical conclusions and reported scientific numerical examples are correct under the specified process. It excludes physical realization, unexecuted software behavior and the fidelity of every extracted or generated character.

## 6. What would change my mind

**Toward stronger acceptance**

- A clean execution of the reproduction suite against the distributed sources and all supplied fixtures would increase confidence in the computational package.
- A conjugation-preserving text representation and an independent check of preparation descriptions would resolve the principal reproducibility concerns.
- Independently calibrated physical preparations, repeatable contact observations and sampling-error analysis could support an empirical application of the model.
- Establishing a distinctively nonclassical interpretation would require additional observable predictions beyond the stopped law, given the exact classical construction.

**Toward rejection or narrower acceptance**

- A valid preparation satisfying the stipulated transition law that violates the interval, return criterion or stopped-law formulas would directly undermine the theorem concerned.
- Evidence that pair probabilities were intended only as unconditional marginals, without the current-state conditional transition interpretation, would invalidate the derivation of the prefix probabilities.
- A reproducible disagreement between the determinant-based row calculations and the published numerical fixtures would require reassessment of the computational claims.
- A statistically established violation of (12) under controlled preparations would count against the model's physical applicability. The conditional mathematical implication would remain intact.

## 7. Not checked

I read all 18 supplied source blocks, including the manuscript, extracted paper text, companion programs, tests, documentation, inventories and generated data.

I did not execute any program, compile the manuscript, recompute file hashes or independently perform every decimal division in the 602-entry curve fixture. Establishing those matters would require execution against the original files and an independent comparison of the complete outputs.

I could not inspect rendered mathematical typography or the plotted figure directly. The original PDF or page images would be needed to distinguish rendering behavior from text-extraction loss. The font and publisher-mark assets referenced by the style file were also outside the supplied material.

I could not verify external reference contents, linked resources, bibliographic accuracy, priority or novelty against the wider literature. Those checks require access to the cited works and relevant prior publications.

No experimental observations, physical preparation protocol or measurement calibration were supplied. The physical validity of the assumed exchange law remains unestablished.
