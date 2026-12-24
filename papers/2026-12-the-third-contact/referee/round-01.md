# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The reconstruction theorem is correct under the stated finite-book, exact-probability model. Its bound of three contacts is genuinely sharp, and the proof handles vanishing areas and exact cancellation without dividing by an impossible history. The supplied numerical examples agree with the mathematics and the inspected calculation code. The physical interpretation of the credit book remains a model premise, with no experimental validation or statistical reconstruction guarantee supplied. The most important problem is reproducibility of the companion as delivered, because the documented runner requires a missing checksum file and a different location for the test file.

## 2. Claims

For the mathematical claims below, the common hypotheses are a finite label set \(V\), one definite matrix \(H\in\mathbb C^{|V|\times2}\), and \(D=\det(H^\dagger H)>0\). Contacts are ordered, their probabilities are the specified squared-area probabilities, and every possible contact applies the same specified complex unitary turn. Reconstruction uses exact joint probabilities. Comparisons between books use the same labeled set and the same law.

| ID | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The preparation, contact probabilities and uniform complex turn constitute the model of exchange. | ASSUMED | §2, equations `turn` and `law` | Explicitly marked `[Assumed]`. The positive real diagonal, choice of phase sign and uniform use are premises. |
| C2 | \(D\) represents total squared rest mass, and the corresponding determinant for a subset represents its squared rest mass. | IDENTIFIED | §§2, 7.1 | Explicit physical identification. The determinant algebra is consistent with it. Independent measurements of total and subset masses would test it. |
| C3 | The ordered law is normalized, the turn preserves \(Q\) and \(D\), and the first table determines every subset's squared-mass fraction. | PROVED | §§2, 7.1 | Complete elementary determinant and unitary calculations. The subset identity holds for every subset, including rank-deficient submatrices. |
| C4 | A unitary two-port device with perfect transfer after two identical passes and port symmetry must be balanced with \(b=\pm\mathrm i a\). | PROVED | §2.1 | Correct for the stated calibration assumptions. An overall phase and the relative phase sign remain free. |
| C5 | The two specified preparations agree through two contacts and differ at three, with the displayed residual recovering their relative sign. | PROVED | §§3–4, equations `sharp` and `residual` | Correct for \(H_q\), \(q=\pm1\). All directed continuations and both residuals check. |
| C6 | Three tables determine every normalized area product with a common endpoint. | PROVED | §5, Lemma `lem:phase` | Complete constructive proof under the common hypotheses. All exceptional branches are covered. The cancellation identity has the correct sign. |
| C7 | Equality through length three, equivalence under one right action of \(GL(2,\mathbb C)\), and equality at every finite length are equivalent. Three is sharp in general. | PROVED | §6, Theorem `thm:all` | Correct for definite positive-\(D\) books on the same finite labels. No genericity, nonvanishing-minor or additional regularity assumption is needed. |
| C8 | Even the complete set of possible finite histories need not identify the probability law. | PROVED | §6.1 | Correct existence proof using the real family \(H_{\pm x}\), with nonzero \(x\) outside a countable exceptional set. |
| C9 | Summing over the separate writings leaves the specified contact law. | ARGUED | §7.1 | The backward summation is valid conditional on normalized writing kernels and the stipulated contact and credit dynamics at every reachable history. The larger writing model is not supplied for independent verification. |
| C10 | The five-contact example has probabilities \(0\) and \(1/3888\). | PROVED | §8, equation `five` | Correct for the two recovered charts, including all four prefix factors. The Python formulas agree. |
| C11 | The fixed reconstruction depth supplies neither a finite-sample guarantee nor a three-step memory conclusion. Exact zero detection has no uniform positive tolerance. | ARGUED | §8, `README.md` | Sound qualifications. The tolerance statement also follows directly from the supplied continuous family, as calculated below. |

## 3. Problems

**No P0 mathematical, normalization, sign, factor or numerical defect found.** The following deficiencies concern the supplied verification package, the strength of its tests, and minor qualifications to the exposition.

### P1 — The documented reproduction procedure cannot run from the supplied inventory

**Files:** `MANIFEST.txt`, `README.md`, `reproduce.py`, `test_calculation.py`.

The README instructs the reader to run

```text
python3 -B reproduce.py --from-scratch ../contact-calculation
```

The runner requires

```python
for row in (source/'SHA256SUMS').read_text().splitlines():
```

No `SHA256SUMS` is included in the supplied inventory. `MANIFEST.txt` has a different format and cannot be substituted directly.

There is a second discrepancy. The runner requires `tests/test_calculation.py`, while the supplied inventory lists `test_calculation.py` at the top level. The test file itself uses

```python
(Path(__file__).resolve().parents[1]/'main.tex').read_text()
```

which presupposes its placement inside the `tests` directory.

These discrepancies prevent reproduction using the literal supplied layout. They do not establish that the original distribution has the same defects.

**Fix:** Supply the original directory structure and its trusted `SHA256SUMS`, or provide a runner and checksum inventory matching the distributed files. Include a successful clean reproduction receipt.

### P1 — Mutation tests do not distinguish mathematical checks from the manuscript checksum

**Files:** `check_paper.py`, `evaluate`; `test_calculation.py`, `mutate`, `test_typographic_mutants`, `test_swap`.

The checker ends with

```python
need(digest==SOURCE,'manuscript changed outside the parsed fields')
```

The mutation helper accepts any `ValueError` from `evaluate`.

Consequently, a mutation of a table entry, direction of an inequality or plotted radius can pass its negative test solely because the manuscript digest changed. For example, deleting the explicit radius comparison from the checker would still leave the altered-radius manuscript capable of passing the rejection test.

The README accurately acknowledges that the digest cannot evaluate a proof. The remaining weakness is that the test suite does not establish which individual mathematical and parsing checks are effective.

**Fix:** Separate the substantive validation from the integrity check. Test the parsed fields with the digest check disabled in the test harness, or assert the specific failure diagnostic expected for each mutation. Retain independent tests of the manuscript digest.

### P2 — The specialized table generator has an undocumented normalization restriction

**File:** `model.py`, `node`.

The recurrence uses

```python
w=w*minor(h,i,j).sq()/3
```

Here \(3=2D\) specifically for \(q=\pm1\). This is correct for every published table. However, the function accepts other values of \(q\), including values from the family studied in §6.1.

For example, calling the recurrence with \(q=2\) gives \(1/6\) for the first directed contact \(02\), whereas the general `law` function gives \(1/18\), since \(D=9/2\).

The README confines the numerical example to the two signs, so this does not invalidate a reported calculation.

**Fix:** Restrict `node` explicitly to \(q=\pm1\), or compute the denominator from the initial book. Document the intended domain.

### P2 — The conditioning formula needs a local depth qualification

**File:** `main.tex`, §4, equation `read`.

The manuscript says

> We can infer the unordered weight of a pair after any prefix \(p\) of positive probability from two entries of the tables

The identity is correct whenever both entries are available. With only the three supplied layers, direct lookup applies to prefixes of length at most two.

The lemma subsequently makes the relevant restriction explicit:

> In every case the longest prefix in the denominator of \eqref{eq:read} has length two and positive probability.

There is no gap in the proof. The earlier sentence is locally broader than the direct lookup operation.

**Fix:** Add “for which the extended sequence is included in the given tables.”

### P2 — The writing marginal would benefit from an explicit joint-law premise

**File:** `main.tex`, §7.1.

The text says

> The two writing probabilities at each contact sum to one, and the credit turn is the same for either writing.

It concludes

> Each sum removes one writing factor, leaving the contact factor in \eqref{eq:law}.

This reasoning works when the joint conditional probability of a contact \(e\) and writing \(b\), given the full past, factors as

\[
\Pr(e,b\mid\text{past})
 =\frac{m_e(H_{\text{past}})}2
   K(b\mid e,\text{past}),
\qquad
\sum_b K(b\mid e,\text{past})=1,
\]

and the credit update is independent of \(b\).

The specified contact law supports this reading. The determinant-one writing table and nonzero array are insufficient on their own to establish these probabilistic properties from the supplied information.

**Fix:** Mark the joint conditional law as an explicit premise or supply the full writing rule from which it follows. The reconstruction theorem itself needs no change.

### Scope, attribution and provenance

The abstract's principal claim is

> the joint probabilities of all ordered sequences through length three recover the book up to one common invertible change of coordinates.

The theorem states precisely the corresponding equivalence, including

> \(G=Hg\) for a single invertible complex \(2\times2\) matrix \(g\).

I find no material discrepancy between these statements. The distinction between complete probability tables and individual observations is handled honestly. The final section explicitly disclaims a three-step memory bound and identifies the problem of rare conditioning events.

The determinant expansion is the two-column Cauchy–Binet identity. The coordinate recovery is an application of the elementary determinant formulas for solving a two-dimensional linear system. Both are derived directly. I find no misleading claim of originality for these standard ingredients.

The `[Assumed]` and `[Calculated]` tags correctly distinguish the chosen model and preparations from the displayed numerical consequences. The README's `[Model input / derived bound]` description of the theorem is acceptable. No fitted constant or empirical measurement is represented as calculated evidence.

The supplied bibliography allows an internal check of citation correspondence, but not verification of the cited publications' contents or priority.

## 4. What is solid

### 4.1. Normalization, conservation and calibration

Write \(u,v\) for the two columns of \(H\). Expanding the squared minors gives

\[
\begin{aligned}
\sum_{i,j}|u_i v_j-v_i u_j|^2
&=2\left(\sum_i|u_i|^2\right)
      \left(\sum_j|v_j|^2\right)
   -2\left|\sum_i\bar u_i v_i\right|^2\\
&=2\det(H^\dagger H).
\end{aligned}
\]

Thus

\[
\sum_{i,j}P_H(ij)
=\frac{1}{2D}\sum_{i,j}|\Delta_{ij}|^2=1.
\]

The diagonal contributions vanish. The factor \(1/2\) is necessary because the ordered sum includes both orientations.

For the turn,

\[
U^\dagger U=I,\qquad
\det U=\frac12(1-\mathrm i^2)=1.
\]

The embedded row operation preserves \(H^\dagger H\). The contacting minor is multiplied by \(\det U=1\), so it remains fixed.

For the calibration argument, unitarity gives

\[
|(W^2)_{11}|^2
=1-|(W^2)_{21}|^2
=1-(1-t)|a+e|^2.
\]

Using \(|a|^2=|e|^2=t\),

\[
|a+e|^2=4t-|a-e|^2.
\]

Therefore,

\[
|(W^2)_{11}|^2
=(2t-1)^2+(1-t)|a-e|^2.
\]

Both terms are nonnegative. Zero retention requires \(t=1/2\) and \(a=e\). Port symmetry gives \(b=c\), and the vanishing diagonal element of \(W^2\) then gives

\[
a^2+b^2=0,\qquad b=\pm\mathrm ia.
\]

Every step holds. The remaining phase choices are correctly acknowledged as additional premises.

Applying the same determinant expansion to \(H_S\) proves the subset identity directly. Its mathematical validity is independent of the physical interpretation of mass.

### 4.2. Independent reconstruction of the phase lemma

This is the decisive proof.

Set

\[
A=d_{ik},\qquad B=d_{jk},\qquad C=d_{ij},
\qquad s=1/\sqrt2.
\]

The initial probabilities determine \(|A|^2,|B|^2,|C|^2\). A vanishing \(A\) or \(B\) makes the requested product zero. When \(i=j\), the answer is \(|A|^2\). The remaining case has three distinct labels and \(A,B\ne0\).

**Step 1. Check the interference sign.**

For arbitrary complex \(X,Y\),

\[
\begin{aligned}
|s(X+\mathrm iY)|^2
&=\frac12\left(
 |X|^2+|Y|^2
 -\mathrm iX\bar Y+\mathrm iY\bar X
 \right)\\
&=\frac{|X|^2+|Y|^2}{2}
  +\Im(X\bar Y).
\end{aligned}
\]

The manuscript's plus sign and coefficient one are correct.

**Step 2. Check the opening \(ik\).**

The contacting minor remains fixed. For the other two minors, antisymmetry gives

\[
\begin{aligned}
A'&=A,\\
B'&=s(d_{jk}+\mathrm i d_{ji})
   =s(B-\mathrm i C),\\
C'&=s(d_{ij}+\mathrm i d_{kj})
   =s(C-\mathrm i B).
\end{aligned}
\]

Both minus signs are necessary.

**Step 3. Recover the imaginary part.**

When \(C\ne0\), the opening \(ij\) is possible and directly yields

\[
\Im(A\bar B)
=m_{ik}(ij)-\frac{m_{ik}+m_{jk}}2.
\]

When \(C=0\), that opening is unavailable. Instead, opening \(ik\) gives

\[
B'=sB,\qquad C'=-\mathrm i sB\ne0.
\]

The next contact \(ij\) is now possible. Its excess on \(ik\) is

\[
\Im(A\overline{B'})=s\Im(A\bar B).
\]

Division by the known nonzero \(s\) completes this branch.

**Step 4. Recover the real part.**

The opening \(jk\) is possible because \(B\ne0\). It changes \(A\) to \(s(A+\mathrm i C)\). Consequently,

\[
Y=m_{ik}(jk)-\frac{m_{ik}+m_{ij}}2
 =\Im(A\bar C).
\]

After the alternative opening \(ik\), the magnitude of \(B'\) is known.

If \(B'\ne0\), the prefix \(ik,jk\) is possible. The relevant excess is

\[
\begin{aligned}
E&=m_{ik}(ik,jk)
-\frac{m_{ik}(ik)+m_{ij}(ik)}2\\
&=\Im(A\overline{C'})\\
&=s\Im(A\bar C+\mathrm iA\bar B)\\
&=s\bigl(Y+\Re(A\bar B)\bigr).
\end{aligned}
\]

Hence

\[
\Re(A\bar B)=E/s-Y.
\]

If \(B'=0\), then

\[
B=\mathrm i C,\qquad
A\bar B=-\mathrm iA\bar C,
\]

so

\[
\Re(A\bar B)=\Im(A\bar C)=Y.
\]

The impossible contact supplies an exact algebraic constraint.

**Step 5. Check availability of the data.**

Every conditional weight used above is computed from

\[
m_e(p)=\frac{2P(p,e)}{P(p)}
\]

with a positive denominator and \(|p|\le2\). The required numerator has length at most three. Zero numerators are harmless.

This proves the lemma, including its degenerate cases. No continuity, generic phase assumption or limiting argument enters.

The cancellation test in `test_calculation.py` is consistent with this proof. Its unnormalized minors are

\[
\Delta_{02}=1,\quad
\Delta_{12}=1+\mathrm i,\quad
\Delta_{01}=1-\mathrm i,
\]

and \(D=5\). Thus \(B=\mathrm iC\), \(B'=0\), and the recovered product must be

\[
A\bar B=\frac{1-\mathrm i}{5}.
\]

In particular, its real component is nonzero, as the test requires.

### 4.3. Independent reconstruction of the theorem

Normalization guarantees some pair \(a,b\) with \(m_{ab}>0\). Therefore

\[
F_H=\begin{pmatrix}h_a\\h_b\end{pmatrix}
\]

is invertible.

Write

\[
h_i=x_i h_a+y_i h_b.
\]

Taking the determinant with \(h_b\) and then with \(h_a\) gives

\[
\Delta_{ib}=x_i\Delta_{ab},
\qquad
\Delta_{ia}=y_i\Delta_{ba}.
\]

The second denominator is \(\Delta_{ba}\), which incorporates the necessary reversal of sign.

It follows that

\[
(x_i,y_i)=
\frac1{m_{ab}}
\left(d_{ib}\overline{d_{ab}},
      d_{ia}\overline{d_{ba}}\right).
\]

Each numerator involves a common endpoint and is supplied by the phase lemma. This includes zero rows and the two basis rows.

If \(H\) and \(G\) agree through length three, they yield the same chart \(X\), and

\[
H=XF_H,\qquad G=XF_G.
\]

Therefore

\[
G=H F_H^{-1}F_G.
\]

The matrix \(F_H^{-1}F_G\) is one common invertible right transformation.

Conversely, if \(G=Hg\) for invertible \(g\), then

\[
\Delta_{ij}(G)=\det(g)\Delta_{ij}(H),
\qquad
D(G)=|\det g|^2 D(H).
\]

Thus every normalized minor acquires the same unit-modulus factor, and all first probabilities agree. The identity

\[
T_{ij}(Hg)=(T_{ij}H)g
\]

propagates the equivalence after each possible contact. Induction establishes equality of all finite sequence probabilities, including zero branches.

The remaining implication is restriction of the full law to the first three layers.

The argument establishes exactly the claimed equivalence. In particular, a change in absolute \(D\) is invisible to the contact law. Taking \(g=\operatorname{diag}(\sqrt r,1)\) multiplies \(D\) by \(r>0\) with every sequence probability unchanged.

### 4.4. Independent numerical reconstruction of the sharp example

For the specified initial rows,

\[
Q=\operatorname{diag}(3/2,1),\qquad D=3/2,
\]

and

\[
A=\frac1{\sqrt3},\qquad B=\sqrt2 qA,\qquad C=0.
\]

Every initial minor is real. Consequently every interference correction after a possible first contact vanishes. The initial squared magnitudes agree for both signs, proving equality of the entire second table. Impossible openings contribute zero throughout.

After \(02\),

\[
(A',B',C')=(A,qA,-\mathrm i qA).
\]

Each unordered weight is \(1/3\). Therefore

\[
P(02)=\frac16,\qquad P(02,12)=\frac1{36}.
\]

After \(12\),

\[
\begin{aligned}
A''&=s(A'+\mathrm i C')=s(1+q)A,\\
B''&=qA,\\
C''&=s(C'+\mathrm i A')=\mathrm i s(1-q)A.
\end{aligned}
\]

The directed conditional probabilities for \(01,02,12\) are respectively

\[
\frac{(1-q)^2}{12},\qquad
\frac{(1+q)^2}{12},\qquad
\frac16.
\]

Reversing a pair leaves these probabilities unchanged. Multiplying by \(1/36\) produces the complete manuscript table.

| Next | Conditional \(+\) | Conditional \(-\) | Joint \(+\) | Joint \(-\) |
|---|---:|---:|---:|---:|
| 01 | 0 | \(1/3\) | 0 | \(1/108\) |
| 10 | 0 | \(1/3\) | 0 | \(1/108\) |
| 02 | \(1/3\) | 0 | \(1/108\) | 0 |
| 20 | \(1/3\) | 0 | \(1/108\) | 0 |
| 12 | \(1/6\) | \(1/6\) | \(1/216\) | \(1/216\) |
| 21 | \(1/6\) | \(1/6\) | \(1/216\) | \(1/216\) |
| **Total** | **1** | **1** | **\(1/36\)** | **\(1/36\)** |

In particular,

\[
P_{H_q}(02,12,01)=\frac{(1-q)^2}{432}.
\]

The residual for the \(02\) continuation is

\[
R=\frac{(1+q)^2}{6}-\frac13=\frac q3.
\]

Since \(m_{02}=1/3\),

\[
\Re z=\frac{R}{s m_{02}}=\sqrt2q.
\]

The independent magnitude calculation gives \(|z|^2=2\), forcing \(\Im z=0\).

The first figure also checks numerically. Starting from its reference radius of \(4.50\) mm, proportional area requires radii

\[
\frac{4.50}{\sqrt6}\approx1.837117\text{ mm},
\qquad
\frac{4.50}{\sqrt{18}}\approx1.060660\text{ mm}.
\]

Both round to the displayed values. The empty ring is explicitly described as a zero marker.

Every sign, factor, table entry and displayed radius in this calculation agrees with the relevant Python expressions.

### 4.5. The five-contact forecast

The recovered chart has \(D=3\). Its normalized initial areas agree with those of the example.

After \(02\), the triple of areas is

\[
(A,qA,-\mathrm i qA).
\]

The square of the turn is

\[
U^2=\begin{pmatrix}0&\mathrm i\\\mathrm i&0\end{pmatrix}.
\]

Two successive contacts \(12\) therefore change the triple to

\[
(qA,qA,\mathrm iA).
\]

The first four directed conditional probabilities in \(02,12,12,02,01\) are all \(1/6\). After the fourth turn,

\[
d_{01}=\mathrm i s(1-q)A.
\]

The fifth directed conditional probability is \((1-q)^2/12\), giving

\[
P(02,12,12,02,01)
=\frac{(1-q)^2}{12\cdot6^4}
=\begin{cases}
0 & q=+1,\\
1/3888 & q=-1.
\end{cases}
\]

The manuscript and `check_paper.py` agree exactly.

### 4.6. Equality of support and the tolerance limitation

For the extended real family \(H_x\),

\[
D_x=\frac12+x^2.
\]

Any fixed finite list of turns acts by a fixed left matrix. Its first resulting column is affine in \(x\), while its second is independent of \(x\). Each proposed next unnormalized minor is consequently affine in \(x\).

Such a minor is identically zero or has at most one real root. There are countably many finite lists and proposed contacts. Excluding all isolated roots, their negatives and zero still leaves admissible real \(x\).

For those values, \(H_x\) and \(H_{-x}\) have identical vanishing factors along every fixed list. Hence they have the same possible finite histories.

A direct additional check gives

\[
P_{H_x}(02,12,01)
=\frac{x^2(1-x)^2}{128D_x^3}.
\]

Indeed, the three directed factors are

\[
\frac1{4D_x},\qquad
\frac{x^2}{4D_x},\qquad
\frac{(1-x)^2}{8D_x}.
\]

The difference between the two signs is

\[
P_{H_x}(02,12,01)-P_{H_{-x}}(02,12,01)
=-\frac{x^3}{32D_x^3},
\]

which is nonzero for every nonzero \(x\).

This independently confirms the probability distinction. Taking \(x\) arbitrarily close to \(1\) also produces arbitrarily small positive probabilities approaching an exact zero, substantiating the README's caution about fixed zero-detection tolerances.

### 4.7. Scope of the calculation code

The arithmetic in `model.py` correctly implements the required field operations on \(\mathbb Q(\sqrt2,\mathrm i)\) for the supplied examples. In particular, division of real field elements uses the correct conjugate denominator \(a^2-2b^2\).

The functions `minor`, `rest`, `turn` and `law` agree with the manuscript's unnormalized implementation. Reusing the initial mass in `law` is justified by conservation.

The example reconstruction correctly conjugates the recovered area product when converting it to the chart ratio. The minus sign in

```python
Z(re/p((),'02'),-im/p((),'02'))
```

is necessary.

The test file separately exercises the phase lemma's cancellation branch, complex inputs, zero rows, a nonunitary change of coordinates and the two-versus-three distinction. The nominal table size is correctly stated as

\[
6+36+216=258
\]

entries per sign, excluding the empty history.

The companion is a finite-instance calculation and audit. Its README correctly limits what those calculations establish about the general theorem.

## 5. Confidence

These probabilities express my judgment of the claims within their stated scope. For C1 and C2, the confidence concerns their status as explicit model stipulations. The supplied material gives no defensible numerical probability that the model describes an actual physical system.

| Claim | Confidence | Reason |
|---|---:|---|
| C1 | 100% | The law and turn are explicitly specified as assumptions. |
| C2 | 100% | The mass interpretation is expressly stipulated within the model. Its empirical validity is unestablished. |
| C3 | 99.99% | Direct determinant expansion and unitary multiplication establish every mathematical identity. |
| C4 | 99.99% | The calibration identity is an exact nonnegative decomposition with the stated equality conditions. |
| C5 | 99.99% | Independent calculation reproduces the entire directed continuation table and residuals. |
| C6 | 99.95% | Both components of the product are recovered constructively, with all denominator and cancellation branches accounted for. |
| C7 | 99.95% | The chart construction and right-action invariance prove both substantive directions. |
| C8 | 99.9% | Countability and affine dependence suffice, and the explicit triple difference confirms inequivalence. |
| C9 | 99.5% | The conditional summation is elementary given the stipulated joint-law factorization. The larger physical model remains unverified. |
| C10 | 99.99% | The repeated turn and all five conditional factors agree independently. |
| C11 | 99.9% | The zero-tolerance obstruction follows from the explicit family, and the statistical qualifications are sound. |

**Confidence in the work as a whole: 99.5%.**

Here the work as a whole means the conditional mathematical results, their stated scope and the reported finite numerical consequences. This probability excludes empirical validity, originality relative to unsupplied literature, and successful execution of the incomplete reproduction package.

## 6. What would change my mind

### Toward stronger acceptance

- A complete executable companion with its original checksum inventory, correct directory structure and clean reproduction receipt would remove the principal engineering objection.
- Tests that distinguish substantive verification failures from digest failures would strengthen confidence in the audit mechanism.
- A general reconstruction implementation exercising arbitrary label sets, multiple chart choices and complex cancellation branches would support wider engineering use.
- A supplied joint writing law would settle the scope of the marginalization argument.
- Independently calibrated preparations and measured ordered contact frequencies would begin to test the physical assumptions. Independent mass measurements would be needed to test the mass identification.

### Toward rejection or narrower acceptance

- A positive-\(D\) pair of definite books obeying the specified turn and law, agreeing through length three but giving different charts, would refute the central theorem.
- A legal phase-lemma branch requiring conditioning on a zero-probability prefix would invalidate the constructive proof.
- An independently reproduced discrepancy in the directed table, chart ratio or five-contact probability would require correction of the corresponding numerical result.
- A full writing model in which past writings alter subsequent contact probabilities outside the credit-book law would invalidate the asserted application of the marginalization argument.
- Evidence that the proposed apparatus lacks the required uniform turn, definite preparation or squared-area law would undermine the physical application while leaving the conditional theorem intact.

## 7. Not checked

I read all seven supplied inline files, including the inventory, manuscript, README, requirements, calculation code, checker, runner and tests as represented in the supplied texts. The inventory itself lists seven payload files in addition to the manifest.

I could not independently verify the following.

- **Execution and generated results.** No execution facility, `tables.json`, `audit.json` or `RESULT.json` was supplied. The code was inspected statically, and the reported examples were recalculated algebraically. I cannot certify that the full test suite passes.
- **File integrity.** The manuscript digest constant in `check_paper.py` matches the corresponding string in `MANIFEST.txt`. I could not independently calculate the file digests or inspect the original `SHA256SUMS`.
- **Original package layout.** The supplied inventory does not establish whether the absent checksum file and flattened test path are defects in the original distribution or consequences of its preparation for review.
- **Rendered manuscript.** No compiled PDF, extracted PDF text, separate rendered figures or custom LaTeX style package was supplied. I checked the mathematical and graphical specifications in the TeX source.
- **Published references and priority.** The five cited publications were not supplied. Their theorem statements, bibliographic details, precise scope and relevance to novelty require comparison with the original texts.
- **Physical applicability.** No experimental observations, independent credit-book preparation procedure, mass calibration or complete writing dynamics were supplied. The correspondence between the stipulated quantities and measurable physics remains unverified.
