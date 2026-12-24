# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

The manuscript proves a constructive identifiability theorem for the specified finite, deterministic credit-book model, including its exceptional zero-probability cases. The three-contact bound is sharp, and the worked probabilities, reconstructed coordinates and longer prediction agree with my independent calculations. I found no mathematical error in the central proof. The physical interpretation remains an explicit model premise, and no experimental validation or statistical reconstruction guarantee is established. The most important practical issue is that the reproduction script will reject the supplied file layout if the accompanying receipts are placed inside its source directory.

## 2. Claims

The standing mathematical hypotheses are a common finite label set \(V\), a single definite matrix \(H\in\mathbb C^{|V|\times2}\) of column rank two, \(D=\det(H^\dagger H)>0\), the specified ordered squared-area contact law, and the same fixed turn \(U\) at every contact. Reconstruction uses exact joint probabilities of admissible model distributions. These hypotheses are explicit.

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | A preparation has a definite credit book, contacts have the specified squared-area probabilities, and every contact applies the prescribed turn. | ASSUMED | `main.tex`, §2, equations `turn`, `law` | Explicitly stipulated. These dynamical assumptions carry substantial content. Conservation alone does not imply them. |
| C2 | \(D\) represents total rest mass squared, with the corresponding interpretation for subsets. | IDENTIFIED | §§2, 7 | Explicit model identification. The determinant identities support internal consistency. Independent measurements of calibrated credits and rest masses would test the identification. |
| C3 | The law is normalized, preserves \(Q\) and \(D\), and determines each subset's fraction of squared rest mass. Absolute \(D\) is unidentifiable. | PROVED | §§2, 6–7 | Correct for the standing hypotheses, any subset \(S\subseteq V\), and invertible common right transformations. The determinant expansion is sufficient. |
| C4 | Perfect transfer after two passes, together with unitarity and port symmetry, constrains the turn to the specified form up to phase and relative sign. | PROVED | §2, “What fixes the turn?” | Correct for a fixed unitary two-port matrix with identical successive passes and amplitude-level port symmetry. The remaining phase, sign and uniform use are explicitly supplied assumptions. |
| C5 | Two-contact distributions recover the initial weights and the accessible imaginary interference terms, but can miss a relative sign. | PROVED | §§3, 5 | Correct. The two specified real books furnish an explicit counterexample to general two-contact identification. |
| C6 | Three-contact distributions recover every complex product of normalized minors sharing an endpoint. | PROVED | §5, Lemma `phase` | Complete constructive proof under the standing hypotheses. The vanishing-minor and cancellation branches are valid. |
| C7 | Agreement through length three, equivalence under a single \(GL(2,\mathbb C)\) right action, and agreement at every finite length are equivalent. Three is sharp in general. | PROVED | §6, Theorem `all` | Correct for two definite books satisfying the standing hypotheses. The lemma supplies precisely the products required for the coordinate reconstruction. |
| C8 | Even agreement on possible histories of every finite length can fail to identify the probability law. | PROVED | §6, “What if only the possible histories are known?” | Correct for the exhibited three-label family, with nonzero real \(x\) outside a countable exceptional set. |
| C9 | Marginalizing over writings preserves the stated contact law. | PROVED | §7, “Which probabilities enter the theorem?” | Correct conditional on the stipulated normalized writing kernel and writing-independent credit update. The nonzero array and determinant-one writing table are unnecessary for this particular marginalization argument. |
| C10 | The worked example gives the displayed continuation table, residuals, recovered rows and five-contact prediction. | PROVED | §§3–4, 8 | Correct for \(q=\pm1\) and the stated initial rows. The supplied implementation and receipt agree with the derivations. |
| C11 | Exact identification does not furnish a finite-sample guarantee, a universal positive zero-detection tolerance or a three-step memory bound. | ARGUED | §8, `README.md` | Valid scope qualifications. The manuscript supplies no quantitative stability or sample-complexity theorem. |
| C12 | The companion performs exact finite-instance verification on the specified clean source package. | ARGUED | `README.md`, Python sources, tests and receipt | Strong static and recorded evidence. Execution was not independently verified. The source-package boundary needs clarification. |

The substantive conclusions C6 and C7 do not appear inside their assumptions. In particular, neither phase accessibility nor identifiability is stipulated.

## 3. Problems

### P1 — Reproduction instructions and supplied inventory disagree

**Location:** `README.md`, opening instructions, `reproduce.py`, source-inventory comparison, `SHA256SUMS`, `MANIFEST.txt`.

The README says:

> Run from this directory with CPython 3.10.12.

and:

> Use the original package unchanged.

The runner constructs its inventory from every file recursively under the source directory, excluding only `SHA256SUMS`. It then requires exact equality with the digest inventory:

```python
if disk!=set(manifest) or not set(files)<=disk:
    raise SystemExit('Unexpected or missing input files. Start from a clean copy.')
```

`SHA256SUMS` contains eight source entries. The supplied room inventory additionally contains `receipt/RESULT.json` and `receipt/run.log`. Neither is in the digest inventory. A colocated `MANIFEST.txt` would introduce another discrepancy.

Consequently, reconstructing the directory literally from the supplied paths makes the advertised command fail before the calculation begins.

The recorded successful run is compatible with a clean source package and separately stored review receipts. This finding supplies no reason to reject the recorded numerical results.

**Fix:** Distribute the eight inventoried files and `SHA256SUMS` in a clearly designated source directory, with receipts and the review manifest outside it. Document that layout explicitly and retain the strict inventory check.

### P1 — The recovered complex coordinate lacks a direct regression test

**Location:** `model.py`, `recover`; `tests/test_calculation.py`, `test_complex_and_zero`, `test_cancellation`, `test_two_vs_three`.

The crucial coordinate conversion is:

```python
Z(re/p((),'02'),-im/p((),'02'))
```

The minus sign is correct. It implements the conjugation needed to recover \(B/A\) from \(A\overline B\).

However, the successful calls to `recover` in the supplied verification use the two real example books. For both, `im` is zero. The complex tests exercise the separate test helper `read`, which returns the product before this coordinate conversion.

An erroneous reversal of the imaginary sign in `recover` would therefore escape the mathematical regression tests.

**Fix:** Construct the short tables for

\[
H=\begin{pmatrix}
1&0\\
\mathrm i&0\\
0&1
\end{pmatrix}
\]

using `law`, call `recover`, require the middle row to equal \((\mathrm i,0)\), and replay the recovered tables. This exercises the implemented complex conversion without expanding the advertised scope of the solver.

### P2 — A calculated quantity appears inside an assumed display

**Location:** `main.tex`, §3, opening display.

The `[Assumed]` display includes both the selected \(H_q\) and

\[
Q=\begin{pmatrix}3/2&0\\0&1\end{pmatrix}.
\]

The latter follows from \(H_q^\dagger H_q\). The immediately following `[Calculated]` sentence makes the intended distinction understandable.

**Fix:** Move the displayed \(Q\) into the calculated passage.

### P2 — The plotted area proportionality is rounded

**Location:** `main.tex`, Figure 1 caption.

The caption says:

> Black area is proportional to joint probability on one scale.

The displayed radii are rounded, as the README correctly explains. The resulting disk areas are correspondingly approximate. The empty ring is explicitly explained as a zero marker.

**Fix:** Say that filled-disk areas are proportional to probability up to rounding of the radii.

### Assessment of overclaiming and attribution

I found **no P0 defect**.

The abstract claims:

> We prove that the joint probabilities of all ordered sequences through length three recover the book up to one common invertible change of coordinates.

The theorem states:

> \(G=Hg\) for a single invertible complex \(2\times2\) matrix \(g\).

These agree. The proof also supplies an actual construction of the representative.

The closing qualification:

> This procedure uses the full history and implies no three-step memory bound.

is appropriate. The result concerns identification from short distributions, with subsequent propagation through the complete history.

The README accurately limits the companion:

> The calculation verifies these finite instances.

The code contains no general arbitrary-label reconstruction routine, and the README does not promise one.

Cauchy–Binet is named, the phase-retrieval connection is attributed, and the other comparisons are accompanied by specific references. I found no demonstrable instance of unattributed appropriation in the supplied material. Independent verification of the cited literature remains outstanding.

## 4. What is solid

### 4.1 Independent calculation of normalization, conservation and calibration

Write

\[
D=\left(\sum_i|u_i|^2\right)
  \left(\sum_j|v_j|^2\right)
  -\left|\sum_i\overline{u_i}v_i\right|^2.
\]

Expanding the squared determinants gives

\[
\begin{aligned}
\sum_{i,j}|\Delta_{ij}|^2
&=\sum_{i,j}\left(
 |u_i|^2|v_j|^2+|v_i|^2|u_j|^2
 -2\operatorname{Re}(u_iv_j\overline{v_i}\overline{u_j})
 \right)\\
&=2\left(\sum_i|u_i|^2\right)
     \left(\sum_j|v_j|^2\right)
 -2\left|\sum_i\overline{u_i}v_i\right|^2\\
&=2D.
\end{aligned}
\]

Hence

\[
\sum_{i,j}P_H(ij)=\frac{1}{2D}
\sum_{i,j}|\Delta_{ij}|^2=1.
\]

The orientation factor \(1/2\) is necessary and correct.

For the turn,

\[
U^\dagger U=I,\qquad
\det U=s^2(1-\mathrm i^2)=1.
\]

Embedding \(U\) into the appropriate two rows gives a unitary left action. It preserves \(H^\dagger H\). The determinant of the two contacting rows is multiplied by one.

For calibration, unitarity of \(W\) gives \(|a|^2=|e|^2=t\) and \(|c|^2=1-t\). The transferred fraction after two passes is

\[
|(W^2)_{21}|^2=|c(a+e)|^2=(1-t)|a+e|^2.
\]

Using

\[
|a+e|^2+|a-e|^2=4t
\]

gives the retained fraction

\[
1-4t(1-t)+(1-t)|a-e|^2
=(2t-1)^2+(1-t)|a-e|^2.
\]

Both terms are nonnegative. Zero retention forces \(t=1/2\) and \(a=e\). Port symmetry supplies \(b=c\), and zero retention then implies

\[
a^2+b^2=0,\qquad b=\pm\mathrm i a.
\]

Every sign and factor holds. A common phase and the choice of relative sign remain free at this stage, exactly as acknowledged in the manuscript.

### 4.2 Independent reconstruction of the phase lemma

This is the decisive proof.

Let

\[
A=d_{ik},\qquad B=d_{jk},\qquad C=d_{ij}.
\]

If \(A=0\) or \(B=0\), the desired product vanishes. If \(i=j\), it is a known squared magnitude. Otherwise the remaining nontrivial case has three distinct labels and \(A,B\ne0\).

For arbitrary complex \(a,b\),

\[
\begin{aligned}
|s(a+\mathrm i b)|^2
&=\tfrac12\left(
 |a|^2+|b|^2-\mathrm i a\overline b
 +\mathrm i b\overline a
 \right)\\
&=\tfrac12(|a|^2+|b|^2)
 +\operatorname{Im}(a\overline b).
\end{aligned}
\]

The interference term has the positive sign used throughout the paper.

After \(ik\), direct determinant expansion yields

\[
\begin{aligned}
A'&=A,\\
B'&=s(B+\mathrm i d_{ji})=s(B-\mathrm i C),\\
C'&=s(C+\mathrm i d_{kj})=s(C-\mathrm i B).
\end{aligned}
\]

Both orientation reversals are correct.

**Imaginary part.** If \(C\ne0\), conditioning on \(ij\) is legitimate and gives

\[
\operatorname{Im}(A\overline B)
=m_{ik}(ij)-\tfrac12(m_{ik}+m_{jk}).
\]

If \(C=0\), the opening \(ik\) is possible and gives

\[
B'=sB,\qquad C'=-\mathrm i sB\ne0.
\]

Thus the prefix \(ik,ij\) has positive probability. Its corresponding excess is

\[
\operatorname{Im}(A\overline{B'})
=s\operatorname{Im}(A\overline B).
\]

Division by \(s\) recovers the desired component.

**Real part.** The opening \(jk\) is possible because \(B\ne0\). It gives

\[
Y=m_{ik}(jk)-\tfrac12(m_{ik}+m_{ij})
=\operatorname{Im}(A\overline C).
\]

If \(B'\ne0\), the prefix \(ik,jk\) is possible. Its excess is

\[
\begin{aligned}
E&=\operatorname{Im}(A\overline{C'})\\
&=s\operatorname{Im}
  (A\overline C+\mathrm i A\overline B)\\
&=s\bigl(Y+\operatorname{Re}(A\overline B)\bigr).
\end{aligned}
\]

Therefore

\[
\operatorname{Re}(A\overline B)=E/s-Y.
\]

If \(B'=0\), then \(B=\mathrm i C\), and

\[
\operatorname{Re}(A\overline B)
=\operatorname{Re}(-\mathrm i A\overline C)
=\operatorname{Im}(A\overline C)=Y.
\]

The blocked route supplies precisely the constraint needed to finish the calculation.

Every conditional denominator used is positive and has prefix length at most two. No unstated continuity argument, division by a potentially zero minor, genericity assumption or limiting procedure is required.

**Result:** The lemma is proved in full, including the exceptional cases.

### 4.3 Independent reconstruction of the main theorem

Normalization ensures the existence of \(a,b\) with \(m_{ab}>0\). Form \(F_H\) from rows \(h_a,h_b\). Its determinant is nonzero.

Writing

\[
h_i=x_i h_a+y_i h_b
\]

and taking determinants against \(h_b\) and \(h_a\) respectively gives

\[
x_i=\frac{\Delta_{ib}}{\Delta_{ab}},
\qquad
y_i=\frac{\Delta_{ia}}{\Delta_{ba}}.
\]

The opposite denominator orientation in the second expression is essential and correct.

Normalization cancels in each ratio, so

\[
(x_i,y_i)=
\frac{1}{m_{ab}}
\left(d_{ib}\overline{d_{ab}},
      d_{ia}\overline{d_{ba}}\right).
\]

Both products have shared endpoints. The phase lemma therefore determines every row of

\[
X=HF_H^{-1}.
\]

This includes zero rows and rows parallel to either basis row.

Two books with identical short tables yield identical \(X\), hence

\[
G=XF_G=HF_H^{-1}F_G.
\]

The right multiplier is invertible.

Conversely, for \(G=Hg\),

\[
\Delta_{ij}(G)=\det(g)\Delta_{ij}(H),
\quad
D(G)=|\det g|^2D(H).
\]

Consequently every initial pair weight agrees. The row update commutes with right multiplication, so the same relation persists after each contact. Induction proves equality of all finite word probabilities, including extensions of impossible words.

The two explicit sign preparations establish sharpness for three labels. The theorem correctly says “in general.” It does not require three contacts to be necessary for every individual book or every label count.

**Result:** All three implications hold. The reconstruction is constructive, and the concluding equivalence has exactly the stated scope.

### 4.4 Independent numerical calculation of the worked example

For the original books,

\[
D=\frac32,\qquad
A=\frac1{\sqrt3},\qquad
B=q\sqrt2 A,\qquad C=0.
\]

Thus the first ordered probabilities for \(02,12,01\) are respectively

\[
\frac16,\quad\frac13,\quad0.
\]

Reversing any of these pairs preserves the probability.

All initial minors are real. Every imaginary interference term in a possible first update therefore vanishes, proving equality of the complete second tables for the two signs.

After \(02\),

\[
(A',B',C')=(A,qA,-\mathrm i qA).
\]

All three unordered weights are \(1/3\), giving

\[
P(02,12)=\frac16\frac16=\frac1{36}.
\]

After \(12\),

\[
A''=s(1+q)A,\qquad
B''=qA,\qquad
C''=\mathrm i s(1-q)A.
\]

The resulting conditional probability of \(01\) is

\[
\frac{|C''|^2}{2}
=\frac{(1-q)^2}{12}.
\]

Multiplication by \(1/36\) gives

\[
P(02,12,01)=\frac{(1-q)^2}{432}.
\]

My independently obtained table is:

| Next | Conditional \(+\) | Conditional \(-\) | Joint \(+\) | Joint \(-\) |
|---|---:|---:|---:|---:|
| 01 | 0 | \(1/3\) | 0 | \(1/108\) |
| 10 | 0 | \(1/3\) | 0 | \(1/108\) |
| 02 | \(1/3\) | 0 | \(1/108\) | 0 |
| 20 | \(1/3\) | 0 | \(1/108\) | 0 |
| 12 | \(1/6\) | \(1/6\) | \(1/216\) | \(1/216\) |
| 21 | \(1/6\) | \(1/6\) | \(1/216\) | \(1/216\) |
| Total | 1 | 1 | \(1/36\) | \(1/36\) |

All 24 numerical entries and four totals agree with `main.tex` and `receipt/run.log`.

The residual is

\[
R=\frac{(1+q)^2}{6}-\frac13
=\frac q3,
\]

where \(q^2=1\). Consequently

\[
\operatorname{Re}z=\frac{R}{s/3}=q\sqrt2.
\]

Since \(|z|^2=2\), the imaginary part is zero. The recovered chart has \(D=3\), in agreement with `check_paper.py`.

For the five-contact forecast,

\[
U^2=\begin{pmatrix}0&\mathrm i\\\mathrm i&0\end{pmatrix}.
\]

The two successive \(12\) turns following \(02\) transform the areas into

\[
(qA,qA,\mathrm i A).
\]

The first four contact probabilities are therefore all \(1/6\). The fourth turn produces

\[
d_{01}=\mathrm i s(1-q)A.
\]

The complete forecast follows:

\[
P(02,12,12,02,01)
=\left(\frac16\right)^4\frac{(1-q)^2}{12}
=
\begin{cases}
0&q=+1,\\
1/3888&q=-1.
\end{cases}
\]

The plotted noninitial radii should be

\[
4.50/\sqrt6\approx1.8371,\qquad
4.50/\sqrt{18}\approx1.0607.
\]

The manuscript's \(1.837\) and \(1.061\) are correctly rounded.

### 4.5 Support alone and exact zero detection

The countable-exclusion argument is valid. For any fixed finite list of formal turns, the first column remains affine in \(x\), and the second remains independent of \(x\). Every proposed next minor is therefore affine in \(x\).

Each nonidentically zero minor has at most one real root. Excluding all such roots, their negatives and zero removes only a countable subset of the real line. For the remaining choices, the two signs have identical support at every finite depth.

An independent calculation also gives, for the generalized real parameter,

\[
D_x=\frac12+x^2,
\qquad
P_x(02,12,01)
=\frac{x^2(1-x)^2}{128D_x^3}.
\]

Consequently,

\[
P_x(02,12,01)-P_{-x}(02,12,01)
=-\frac{x^3}{32D_x^3}.
\]

This is nonzero for every nonzero real \(x\). It independently confirms the claimed difference at length three.

Taking \(x\) arbitrarily close to \(1\) also produces arbitrarily small positive probabilities approaching the exact cancellation at \(x=1\). This substantiates the README's zero-detection warning.

### 4.6 Physical scope

For any \(S\subseteq V\), the same determinant expansion gives

\[
\det(H_S^\dagger H_S)
=\frac12\sum_{i,j\in S}|\Delta_{ij}|^2.
\]

Division by \(D\) produces exactly the stated subset probability identity.

For \(g=\operatorname{diag}(\sqrt r,1)\), \(r>0\), the new determinant is \(rD\), while every contact probability is unchanged. Absolute mass therefore cannot be recovered from this contact law alone.

The writing marginalization is also sound. For a fixed contact sequence, the credit evolution is independent of the writing outcomes. The contact factors can be separated from the sum over writing histories. Summing the final normalized kernel removes it, and successive backward sums remove the remaining kernels.

The mathematical requirements for that argument are normalization of \(K\) and writing-independent credit evolution. No independence between successive writings is necessary.

### 4.7 Companion implementation

Static inspection supports the following conclusions.

- `R` implements the expected rational representation of \(\mathbb Q(\sqrt2)\), including division by the algebraic conjugate.
- `Z` implements complex multiplication and squared magnitude with the correct signs.
- `rest` sums each unordered squared minor once, agreeing with \(D\).
- `law` uses the correct denominator \(2D\), updates from the original pair of rows simultaneously, and stops on zero probability.
- `node` correctly specializes \(2D=3\) to the two trial books and rejects unsupported signs.
- `recover` implements the appropriate phase calculation for the example's restricted support, including the conjugation needed for the coordinate.
- The generated counts are \(6+36+216=258\) nonempty histories per sign, plus the empty history.
- `check_paper.py` correctly compares the displayed continuation table, totals, selected formulas, diagram radii, residuals and five-contact forecast.
- The different occurrences of the supplied source digest strings agree by textual inspection.

The digest lock detects manuscript drift. It contributes no independent mathematical validation of unparsed statements. The README accurately acknowledges this limitation.

The tests include meaningful coverage of cancellation, impossible prefixes, nonunitary coordinate changes, port interchange and several deliberate manuscript corruptions. The principal remaining mathematical coverage gap is the complex-coordinate conversion identified in Section 3.

## 5. Confidence

These probabilities express my assessment of the claims at their stated scope. For stipulated conventions, the confidence concerns their faithful specification in the model. No empirical probability for an independently measured physical mass law can be inferred from these materials.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 1.000 | The preparation, probability law and fixed update are explicitly specified premises. |
| C2 | 1.000 | The mass interpretation is explicitly adopted as a credit-model convention. Its physical validity remains untested. |
| C3 | 0.9999 | Direct determinant, unitarity and scaling calculations establish all parts. |
| C4 | 0.9999 | The nonnegative-sum identity establishes the stated constraints on the turn. |
| C5 | 0.9999 | The interference identity and explicit real counterexample establish the two-contact limitation. |
| C6 | 0.999 | Independent derivation confirms the phase recovery and every exceptional branch. |
| C7 | 0.999 | The coordinate construction and commuting right action establish the equivalence. |
| C8 | 0.9999 | The affine-root exclusion is rigorous, and the distinguishing probability can be computed directly. |
| C9 | 0.9999 | Repeated finite summation of normalized writing kernels proves the marginalization. |
| C10 | 0.9999 | Independent calculations reproduce the printed table, residuals and forecast. |
| C11 | 0.999 | The sampling qualifications are appropriate, and the parameter family confirms arbitrarily small positive weights. |
| C12 | 0.98 | The sources and recorded results are mutually consistent, subject to clean staging and independent execution. |

**Overall confidence: 0.995.**

This is my probability that the manuscript's central conditional mathematical result, sharpness claim, exceptional-case handling and reported finite calculations are correct. It excludes empirical validation of Exchange Physics, independent confirmation of bibliographic priority and byte-for-byte execution of the supplied package.

## 6. What would change my mind

### Toward greater confidence

- Independent execution from a clearly separated clean source package, reproducing the reported output digests.
- A second implementation using direct normalized-minor evolution or a different exact arithmetic representation.
- Successful complex-coordinate regression tests and general-label reconstruction tests containing zero rows, parallel rows and exact cancellations.
- Independent verification of the cited theorem statements and conditions.

For the physical interpretation, confidence would require independently calibrated credit preparations, independent mass measurements and observed ordered contact frequencies agreeing with the model's quantitative predictions.

### Toward rejection or narrower acceptance

- Two admissible definite books with identical exact distributions through length three and inequivalent reconstructed coordinate matrices would directly refute the theorem.
- A valid exceptional configuration requiring division by an impossible prefix would invalidate the constructive proof.
- A discrepancy between independently evaluated exact probabilities and the manuscript's printed values would require correction of the numerical claims.
- Failure of the clean, correctly staged package to reproduce its recorded outputs would reduce the engineering verdict.
- Experimental evidence contradicting the calibrated contact rule would undermine its physical application while leaving the conditional algebraic theorem intact.

## 7. Not checked

- **Execution and digests.** I did not execute Python, regenerate the outputs, recompute cryptographic digests or verify the recorded interpreter environment. This requires an executable clean source tree and the specified interpreter.
- **Complete generated fixtures.** `tables.json` and `audit.json` were represented by output digests and a partial recorded audit. Their complete contents were unavailable for independent entry-by-entry comparison.
- **Rendered manuscript.** No rendered PDF, typesetting package or fonts were supplied. I inspected the LaTeX source and diagram instructions. I could not verify final rendering, page layout or compilation.
- **External references.** The five cited publications were unavailable in full. Their theorem numbering, version-specific hypotheses, bibliographic accuracy and relationship to priority require the cited source texts.
- **Physical identification.** No measurements, apparatus description, independent calibration records or experimental results were supplied. The interpretation of \(D\) as physical squared rest mass and the realization of the specified turn remain unverified.
- **Statistical reconstruction.** No general robustness, conditioning or sample-complexity analysis was supplied. Establishing practical estimation guarantees would require additional mathematical analysis and an explicit observation-error model.
