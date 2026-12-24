# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: BUILD ON

The manuscript establishes a constructive, sharp identifiability theorem for the specified finite-dimensional stochastic model. I checked the phase-recovery argument, including its impossible-contact cases, and found the proof complete. The numerical examples, companion arithmetic, supplied tables and verification receipt agree on the results I independently recalculated. The most important problem is a misleading explanation of conditional probabilities in the interactive continuation display. The principal scientific limitation is that the physical identification of the determinant and the applicability of the exchange law remain premises without experimental support in the supplied material.

## 2. Claims

The following common hypotheses apply wherever the table refers to the **specified model**. There is one definite matrix \(H\in\mathbb C^{n\times2}\) on a finite set of identifiable labels, with \(D=\det(H^\dagger H)>0\). Ordered contacts have probability \(|\Delta_{ij}|^2/(2D)\). Every possible contact applies the same specified matrix \(U=2^{-1/2}\left(\begin{smallmatrix}1&i\\i&1\end{smallmatrix}\right)\) to its two rows. Sequence probabilities follow the recursive law in Section 2. Reconstruction uses exact joint probabilities from the same initial preparation.

| ID | Claim | Support | Location and assessment |
|---|---|---|---|
| C1 | The specified model describes the evolution and sampling of contacts. | ASSUMED | `main.tex`, §2, explicitly marked `[Assumed]`. These premises supply the dynamics and observational law. They do not assume identifiability. |
| C2 | \(D\) represents total squared rest mass, with the corresponding determinant for a subset representing its squared rest mass. | IDENTIFIED | §§2, 7. The identification is explicit within the credit description. Conservation and the subset identity provide mathematical consistency. No independent physical calibration is supplied. |
| C3 | The contact law normalizes, the turn preserves \(Q,D\) and the contacting minor, and the initial distribution determines every subset's determinant fraction. | PROVED | §§2, 7. Requires the specified model and any subset of its finite labels. Direct determinant expansion, unitarity and restriction to the subset suffice. |
| C4 | A lossless two-port turn with perfect transfer after two identical passes and port symmetry has equal mixing magnitudes and relative phase \(\pm i\). | PROVED | §2.1. Requires a complex \(2\times2\) unitary, perfect transfer of an isolated input, and port symmetry. The positive real diagonal, sign choice and uniform application are additional explicit specifications. |
| C5 | Three probability layers recover every shared-endpoint product \(d_{ik}\overline{d_{jk}}\), including exact zeros and blocked routes. | PROVED | Lemma 1, §5. Requires the specified model. The proof exhausts the zero, repeated-index, direct-comparison and cancellation cases. |
| C6 | Equality through three contacts, equivalence under one common right action of \(GL(2,\mathbb C)\), and equality at every finite length are equivalent. | PROVED | Theorem 2, §6. Requires two definite positive-\(D\) books on the same finite labeled set under the same specified model. The proof constructs the common coordinate chart explicitly. |
| C7 | Three is the smallest universally sufficient depth. The two displayed preparations agree through two contacts and differ at three. | PROVED | §§3–4, 6. Requires the displayed \(H_q\), \(q=\pm1\), for the counterexample. This establishes worst-case sharpness. |
| C8 | Identical support at every finite length, even together with equal probabilities through length two, can fail to determine the law. | PROVED | §6.1. Requires the stated real one-parameter family and a choice of \(x\ne0\) outside a countable exceptional set. The existence argument is complete. |
| C9 | Marginalizing the auxiliary writings gives the contact-only law. | PROVED | §7.1. Requires the stated joint conditional factorization, normalized nonnegative writing kernels and writing-independent credit updates. The auxiliary nonzero array and determinant-one writing table are stipulated but unnecessary for this marginalization. |
| C10 | The reconstructed example predicts five-contact probabilities \(0\) and \(1/3888\). | PROVED | §8. Requires the two reconstructed charts and the specified turn. The direct calculation agrees with the supplied code and receipt. |
| C11 | Exact short distributions suffice for prediction, while rare conditioning events can make empirical reconstruction difficult. | ARGUED | §8 and `README.md`. The warning follows from the conditional ratios and is valid. No quantitative sampling or stability theorem is established. |

For C2, an empirical test would require a specified physical preparation, an independently calibrated mapping to credit rows, and independent measurements of total and subsystem rest masses. Contact frequencies alone cannot establish the absolute mass scale. The manuscript itself proves this obstruction.

## 3. Problems

I found **no P0 defect** in the mathematical argument or the numerical results.

### P1 — The continuation display gives inconsistent instructions about conditional probabilities

**Files:** `page.js`, function `continuation()`, and `index.html`, the continuation display.

For ordinary positive-probability paths the script displays:

> Every fraction includes the entire opening.

The same display presents the last pair's conditional probability separately from the joint probability. For example, selecting \(02,12\) gives \(1/6\) for the last pair and \(1/36\) for the whole sequence. Only the latter includes the probability of reaching the opening as a multiplicative factor.

There is also a related problem for impossible openings. The script gives the instruction:

> Multiply those two chances for the whole sequence.

It can display this instruction alongside an undefined conditional probability. The later explanatory note correctly identifies the undefined quantity.

The manuscript handles the distinction correctly in §4:

> For any prefix \(p\) of at most two contacts with \(P(p)>0\)

The numerical implementation also handles it correctly through the `null` branch.

**Fix:** Replace the first message with wording that distinguishes the conditional and joint columns. Show the multiplication instruction only for preparations with positive opening probability. Explain directly that an impossible opening forces zero joint probability for every extension.

### P2 — The geometric explanation of the interference term is ambiguous

**File:** `index.html`, “How the probabilities give both signs.”

The page says:

> After the next contact, 12, mixing those two contributions would give their average at 02 if they had no shared component.

The relevant contributions before the second turn are \(A'=A\) and \(C'=-iqA\). These already have zero ordinary real inner product for both signs. Nevertheless, their mixing gives the two extreme outcomes.

The precise manuscript expression in §4 is

\[
R=\operatorname{Im}(A\overline{C'}).
\]

The geometric comparison is between \(A\) and the **rotated** contribution \(iC'\). That rotation is decisive.

**Fix:** Specify that the average results when \(A'\) and \(iC'\) are perpendicular in the complex plane.

### P2 — The theorem's provenance could be distinguished more precisely from its inputs

**File:** `companion/README.md`, “Read the results.”

The README assigns `[Model input / derived bound]` to the reconstruction theorem. This category combines two logically different statuses. The exchange law is a model input. The bound of three is a proved consequence, including a separate lower-bound example.

The manuscript itself makes the distinction sufficiently clear, and the README explicitly says the general result requires the mathematical argument.

**Fix:** Separate the assumed law and the proved depth bound in the provenance description.

### Scope and attribution assessment

I found no material overclaim in the title or abstract. In particular, the abstract specifies a definite book, finite labels, positive rest mass, the squared-area law and the specified turn. Its assertion that reconstruction works with impossible contacts and exact cancellations is supported by Lemma 1.

The public statement

> Three reveal every difference that can change a later probability.

is justified within the scope provided by the surrounding text. The site subsequently specifies complete distributions and excludes an inference from a single observed triple.

The manuscript names Cauchy–Binet, supplies the relevant determinant expansion and identifies related work in hidden Markov models, phase retrieval and tomography. I found no internal evidence of unattributed appropriation. The accuracy of the external citations remains unverified.

## 4. What is solid

### 4.1 Normalization, conservation and calibration

Expanding the squared minors gives

\[
\begin{aligned}
\sum_{i,j}|\Delta_{ij}|^2
&=\sum_{i,j}|u_i|^2|v_j|^2
 +\sum_{i,j}|v_i|^2|u_j|^2\\
&\quad-2\operatorname{Re}
 \sum_{i,j}u_i v_j\overline{v_i u_j}\\
&=2\left[
\left(\sum_i|u_i|^2\right)
\left(\sum_j|v_j|^2\right)
-\left|\sum_i\overline{u_i}v_i\right|^2
\right]\\
&=2D.
\end{aligned}
\]

Consequently \(\sum_{i,j}P_H(ij)=1\). The orientation factor of two is correct throughout.

For the turn,

\[
U^\dagger U=I,\qquad
\det U=\tfrac12(1-i^2)=1.
\]

The embedded row operation preserves \(H^\dagger H\), and the contacting minor is multiplied by one.

For the calibration argument, write \(W=\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)\). Unitarity gives

\[
|(W^2)_{11}|^2
=1-|c(a+e)|^2
=1-(1-t)|a+e|^2.
\]

Since \(|a+e|^2+|a-e|^2=4t\), this becomes

\[
(2t-1)^2+(1-t)|a-e|^2.
\]

Vanishing forces \(t=1/2\) and \(a=e\). With \(b=c\), zero retention then implies \(a^2+b^2=0\), hence \(b=\pm ia\).

Every displayed factor holds. The calibration leaves a phase and sign choice, exactly as acknowledged in §2.1.

### 4.2 Independent reconstruction of the phase lemma

This is the central proof. I rederived it without assuming the result.

For complex \(X,Y\),

\[
\left|\frac{X+iY}{\sqrt2}\right|^2
=\frac{|X|^2+|Y|^2}{2}
+\operatorname{Im}(X\overline Y).
\]

The positive sign follows from the cross term
\(iY\overline X-iX\overline Y=2\operatorname{Im}(X\overline Y)\).

Set

\[
A=d_{ik},\qquad B=d_{jk},\qquad C=d_{ij}.
\]

The target is \(A\overline B\).

**Step 1.** Zero \(A\) or \(B\) gives a zero product. When \(i=j\), the target is the known magnitude \(m_{ik}\). All remaining cases have distinct labels with \(A,B\ne0\).

**Step 2.** After contact \(ik\), antisymmetry gives

\[
\begin{aligned}
A'&=A,\\
B'&=s(d_{jk}+i d_{ji})=s(B-iC),\\
C'&=s(d_{ij}+i d_{kj})=s(C-iB).
\end{aligned}
\]

Both minus signs are correct.

**Step 3.** When \(C\ne0\), contact \(ij\) is possible. The measured excess at \(ik\) is directly \(\operatorname{Im}(A\overline B)\).

When \(C=0\), the preliminary contact \(ik\) produces

\[
C'=-isB\ne0,\qquad B'=sB.
\]

Contact \(ij\) is now possible. Its excess at \(ik\) is \(s\operatorname{Im}(A\overline B)\). Division by \(s\) recovers the desired component.

**Step 4.** The initial contact \(jk\) is possible because \(B\ne0\). Its effect on \(A\) gives the known quantity

\[
Y=\operatorname{Im}(A\overline C).
\]

If \(B'\ne0\), the opening \(ik,jk\) is possible. Its relevant excess is

\[
\begin{aligned}
\operatorname{Im}(A\overline{C'})
&=s\operatorname{Im}(A\overline C+iA\overline B)\\
&=s\left[Y+\operatorname{Re}(A\overline B)\right].
\end{aligned}
\]

Division by \(s\), followed by subtraction of \(Y\), recovers the real component.

**Step 5.** If \(B'=0\), the preceding measurement route is impossible. But \(B=iC\), so

\[
\operatorname{Re}(A\overline B)
=\operatorname{Re}(-iA\overline C)
=\operatorname{Im}(A\overline C)=Y.
\]

This resolves the cancellation case without conditioning on a zero-probability event.

The companion cancellation test is particularly appropriate. Its three unnormalized minors are \(1,1+i,1-i\), giving \(D=5\). The target is \((1-i)/5\), and the blocked-route formula returns the correct real part \(1/5\).

Every sign and scale in Lemma 1 survives the independent derivation. The longest required conditioning prefix has two contacts. No continuity, genericity or limiting argument is required.

### 4.3 Reconstruction and the equivalence theorem

Choose \(a,b\) with \(m_{ab}>0\). Such a pair exists by normalization. Its row matrix \(F_H\) is invertible.

Writing \(h_i=x_i h_a+y_i h_b\) gives

\[
x_i=\frac{d_{ib}}{d_{ab}},\qquad
y_i=\frac{d_{ia}}{d_{ba}}.
\]

The reversal in the second denominator is essential and correctly present.

Multiplication by conjugate denominators gives

\[
(x_i,y_i)=
\frac{1}{m_{ab}}
\left(d_{ib}\overline{d_{ab}},
d_{ia}\overline{d_{ba}}\right).
\]

Both products are covered by Lemma 1. This construction works for zero rows and for arbitrary linear dependencies between other rows.

Equality of the probability tables therefore implies equality of the reconstructed charts. Consequently

\[
G=HF_H^{-1}F_G.
\]

Conversely, for \(G=Hg\),

\[
\Delta_{ij}(G)=\det(g)\Delta_{ij}(H),
\qquad
D(G)=|\det g|^2D(H).
\]

The normalized squared minors agree. Left multiplication by the contact turn commutes with right multiplication by \(g\). Induction proves equality of all finite sequence probabilities, with zero branches included.

The proof establishes the claimed equivalence. It also establishes why absolute \(D\) cannot be reconstructed from contacts.

### 4.4 Independent calculation of the sharp example and forecast

For \(H_q\),

\[
D=\frac32,\qquad
A=\frac1{\sqrt3},\qquad
B=\sqrt2 qA,\qquad C=0.
\]

All initial minors are real. The interference corrections after every possible first turn therefore vanish. Initial magnitudes agree for both signs, which proves agreement of the complete second layer.

After \(02\),

\[
(A',B',C')=(A,qA,-iqA).
\]

All three unordered weights are \(1/3\), so the ordered opening \(02,12\) has probability \(1/36\).

After \(12\),

\[
(A'',B'',C'')=
\left(s(1+q)A,\ qA,\ is(1-q)A\right).
\]

Thus

\[
P(01\mid02,12)
=\frac{|C''|^2}{2}
=\frac{(1-q)^2}{12},
\]

and

\[
P(02,12,01)=\frac{(1-q)^2}{432}.
\]

The two values are \(0\) and \(1/108\). The \(02\) ending exchanges those values. Each \(12\) ending has joint probability \(1/216\). Reversing any contact's orientation preserves the update and its probability.

For the residual calculation,

\[
R=\frac{q}{3},\qquad
\operatorname{Re}z=\frac{q/3}{s/3}=q\sqrt2.
\]

The independently known \(|z|^2=2\) forces \(\operatorname{Im}z=0\).

For the five-contact path, direct multiplication gives

\[
U^2=\begin{pmatrix}0&i\\i&0\end{pmatrix}.
\]

Two consecutive \(12\) turns following \(02\) therefore leave the areas at

\[
(qA,qA,iA).
\]

The first four conditional probabilities are \(1/6\). The fourth turn changes the \(01\) area to \(is(1-q)A\). Hence

\[
P(02,12,12,02,01)
=\frac{(1-q)^2}{12\cdot6^4}
=\begin{cases}
0&q=+1,\\
1/3888&q=-1.
\end{cases}
\]

All signs, ordered-pair factors and normalizations agree with §§3, 4 and 8.

### 4.5 Cross-check of the full three-contact fixture

Orientation symmetry permits a compact independent calculation of all three-contact values. The following table uses units of \(1/864\). Each cell gives the joint probability numerator for one particular ordered sequence. Each displayed pair can be reversed independently. A single number applies to both preparations, and a tuple gives the positive and negative preparations respectively.

| First two contacts | Ending 01 | Ending 02 | Ending 12 |
|---|---:|---:|---:|
| \(01,\) any | 0 | 0 | 0 |
| \(02,01\) | 4 | 4 | 4 |
| \(02,02\) | 8 | 4 | 0 |
| \(02,12\) | (0, 8) | (8, 0) | 4 |
| \(12,01\) | 2 | 5 | 5 |
| \(12,02\) | (1, 9) | 2 | (9, 1) |
| \(12,12\) | 16 | 0 | 32 |

For example, after \(12,02\), the areas are

\[
\left(sA,\ (q+\tfrac12)A,\ i(\tfrac12-q)A\right).
\]

This gives the unequal positive probabilities \(1/864\) and \(1/96\) at \(12,02,01\), confirming the additional website example.

The grouped calculation accounts for all 216 ordered triples per preparation. It predicts 32 entries that differ between preparations. The displayed patterns in `data.js` agree with this calculation. The six rows in the manuscript, static website table and supplied `run.log` agree exactly.

The paper's disk radii also check:

\[
4.50/\sqrt6\approx1.837,\qquad
4.50/\sqrt{18}\approx1.061.
\]

The film's use of different scales at different depths is explicitly disclosed in the transcript. Its arrow normalization is consistent with the manuscript's normalized minors and the website's unnormalized minors.

### 4.6 Identical support at all lengths

The argument in §6.1 is sound. For fixed turns, the first column remains affine in \(x\), and the second remains independent of \(x\). Every candidate minor is therefore affine in \(x\). Nonidentically-zero minors have at most one real root.

There are countably many finite words and proposed next contacts. Excluding their isolated roots, the negatives of those roots and zero leaves permissible real values of \(x\). The two resulting books have identical vanishing patterns at every length.

An independent direct check of the distinguishing probability gives

\[
P_{H_x}(02,12,01)
=\frac{x^2(1-x)^2}{128(1/2+x^2)^3}.
\]

Replacing \(x\) by \(-x\) changes this by a nonzero amount for every \(x\ne0\). This verifies the claimed probability distinction independently of the equivalence theorem.

### 4.7 Companion implementation and provenance

The arithmetic in `model.py` correctly represents \(\mathbb Q(\sqrt2,i)\). The real-field multiplication and reciprocal formulas are correct. Complex multiplication, squared modulus and the row update agree with the manuscript.

Several implementation details deserve credit:

- `rest()` sums one orientation of each minor, giving \(D\) exactly.
- `law()` divides by \(2D\). Its reuse of the initial determinant is justified by conservation.
- `node()` uses the specialized denominator \(3\) and explicitly restricts its input signs.
- `recover()` conjugates the inferred product when forming the row coordinate. The imaginary-row test checks this easily missed sign.
- The browser implementation reconstructs from the probability layers and replays the short distributions using exact integer-based field arithmetic.
- The code distinguishes zero joint probabilities from undefined conditional probabilities.
- The manuscript checker independently compares numerical rows, totals, selected expressions and figure radii. Its final digest check establishes source identity relative to the stored digest.

The `[Calculated]` tags appropriately describe the supplied finite calculations. The receipt reports twelve successful tests, including cancellation, nonunitary coordinate changes and deliberate manuscript mutations.

The software implements a specialized example and a set of additional checks. The README accurately states that the general theorem relies on the manuscript proof. I found no claim that the test suite constitutes a machine-checked proof of the theorem.

## 5. Confidence

These probabilities express my confidence in the claims at their stated scope.

| Claim | Confidence | Reason |
|---|---:|---|
| C1 | 100% | The stochastic rule and update are explicitly stipulated. |
| C2 | 100% as a model identification | The determinant is explicitly assigned this meaning. No particular physical realization is established. |
| C3 | 99.99% | Direct determinant expansion and unitary multiplication verify all factors. |
| C4 | 99.99% | The nonnegative decomposition and remaining phase choices check exactly. |
| C5 | 99.9% | Independent derivation validates every branch, including the zero denominators avoided by the construction. |
| C6 | 99.9% | The coordinate construction and commuting actions establish both implications. |
| C7 | 99.99% | Direct calculation produces the separating triple and complete two-layer agreement. |
| C8 | 99.9% | The countable exclusion is valid, and the explicit distinguishing probability confirms the conclusion. |
| C9 | 99.99% | Finite successive summation removes the normalized writing kernels under the stated independence condition. |
| C10 | 99.99% | Direct repeated application of the turn gives the stated five-contact probabilities. |
| C11 | 99.9% | The conditioning formula directly explains the sensitivity to rare prefixes. |

**Confidence in the work as a whole: 99%.** This means the conditional mathematical results, sharpness claims and supplied example calculations are correct and mutually consistent. It excludes empirical validation of Exchange Physics, independent authentication of the execution receipts and claims of priority relative to external literature.

## 6. What would change my mind

**Toward greater confidence or broader acceptance**

- An independently executed reproduction matching the supplied output digests would increase confidence in the engineering package.
- A second implementation of the general reconstruction algorithm, tested on larger complex books with deliberate cancellations, would strengthen the evidence for practical implementation.
- A quantitative perturbation theorem, with explicit dependence on opening probabilities and basis conditioning, would establish a stronger engineering result.
- Independently calibrated physical preparations, observed contact distributions and held-out longer-sequence predictions would permit assessment of the physical model.
- Independent mass measurements tied to a specified credit calibration would address the physical identification of \(D\).

**Toward rejection or narrower acceptance**

- Two positive-\(D\) definite books under the specified turn with identical short tables and inequivalent reconstructed charts would refute the central theorem.
- A valid configuration where the phase lemma requires conditioning on an impossible prefix outside its handled cases would invalidate the constructive proof.
- An independently reproduced disagreement between the exact arithmetic and the supplied numerical tables would undermine the companion's reliability.
- Evidence that the physical realization changes its credit update with hidden writings, uses a variable turn or produces mixtures would prevent direct application of the theorem to that realization. The conditional mathematical result would remain intact.

## 7. Not checked

- I did not execute Python or JavaScript, regenerate outputs, compute digests or independently authenticate the logged test run. I inspected the supplied source, receipt and fixtures and performed the mathematical checks reported above.
- The generated `tables.json` and `audit.json` files were represented by output digests and related supplied material. Independent byte-for-byte verification would require the actual generated files or a fresh execution.
- The compiled PDF, typesetting package, fonts and page images were absent. I could not verify rendered equations, pagination or the PDF links.
- The film files, frame data, stylesheet and local caption script were absent. I checked the supplied captions, descriptive transcript, HTML, JavaScript and numerical fixture. Actual film imagery, visual scaling in execution, synchronization and browser behavior remain unverified.
- The cited publications were supplied only through bibliography entries and manuscript descriptions. Their precise theorem hypotheses, version numbers, attribution accuracy and implications for novelty require the referenced texts.
- No experimental records, independent physical calibration or operational specification of a realization were supplied. The physical adequacy of the law and its rest-mass interpretation therefore remain untested.
