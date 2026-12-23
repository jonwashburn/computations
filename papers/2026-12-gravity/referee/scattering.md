# Referee report: Four Angles in Graviton Scattering

## 1. Verdicts and summary

Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: N/A (pure theory)

The central claim is correct as stated. Within the manuscript's restricted class of amplitudes, four exact values of the subtracted cut determine four real weights. Zero difference at all four angles forces (70, 56, 28, 8). I re-derived the amplitude factors, the reduction to one integral and the uniqueness proof, and found no error. I also reproduced the four table entries and the condition-number interval by hand. There are no P0 or P1 findings, and no blocking objection remains.

The engineering verdict reflects that the paper proposes no device or estimation method. It correctly warns against applying its inverse to rounded data.

This review was prepared by Claude, an AI model, from the supplied text alone. I executed no code and made no literature search, so I offer no opinion on priority. "MS §" denotes a section of the manuscript.

## 2. What is established, and under which hypotheses

The results rest on five hypotheses, all present in the manuscript:

- **H1.** Scattering is massless, four-dimensional and two-body, at interior angles $0<y<1$. Only the leading two-particle $s$-channel cut is kept.
- **H2.** There is one graviton, with the two-derivative tree amplitudes.
- **H3.** Extra intermediate states are non-interfering pairs of helicity $\pm j$, $j=0,\tfrac12,1,\tfrac32$, with the minimal angular factor of MS eq. (1). Both orientations carry equal weight for $j>0$.
- **H4.** Those pairs contribute only to mixed-helicity incidence.
- **H5.** The same cutoff is used in both helicity channels.

Under these hypotheses the manuscript proves three things:

1. The subtracted cut is finite and equals $D_n(y)=2x^2\int_0^1 Q(p(t))/(r+t)\,dt$ at every interior angle.
2. The map from real weight vectors to the four sampled values is injective, and (70, 56, 28, 8) is its only zero.
3. That zero persists at every interior angle.

The paper does not claim to derive supersymmetry, resolve species with equal total weight, or construct a consistent interacting theory. It presents the equal-ratio condition as an extra premise.

## 3. Derivations checked independently

**Amplitude factors (MS §2, eq. (1)).** I took $\lambda_1=(1,0)$, $\lambda_2=(0,1)$ and the columns of $U$ as outgoing spinors.
- The brackets $\langle13\rangle,\langle14\rangle,[23],[24]$ equal $d,\bar c,-\bar c,d$. This is the manuscript's list up to the sign of one reference spinor.
- Momentum conservation gives $\langle13\rangle[23]=-\langle14\rangle[24]$. All allowed monomials are therefore the same function up to sign, and $k=4+2j$ is unique.
- The tree ratio $x^4$ is correct, because the negative pair has invariant $s$ in one channel and $u$ in the other.

**Composition and finiteness (MS §3, eqs. (2) and (3)).** Direct multiplication confirms $A=av+hz$, $B=a(1-v)-hz$, $A+B=a$ and $|P|^2=v(1-v)w(1-w)$.
- Expanding power sums with $A+B=a$ reproduces every coefficient of $Q_n$. Setting $n=m$ gives $8-20p+16p^2-2p^3$.
- At each singular direction one of $A,B$ vanishes and the other equals $a$, so the subtraction removes the logarithmic divergence.
- The bound by a constant times $1/|P|$ is integrable, and dominated convergence applies.

**Reduction to one integral (MS §4, Lemma 1).** The partial fractions follow from $1/\bar P=(1/\bar A+1/\bar B)/a$.
- At the first pole $A=(v-y)/a$ and $B=(1-v)/a$, which gives the stated $P(z_1)$. The pole lies inside the unit circle exactly when $v>y$. The second pole is the mirror image.
- As a check on the relative phase of $A$ and $B$, I took $Q(p)=p$ and expanded the original two-dimensional integral near $x=0$. Fourier expansion at the two endpoints gives $x^3/3$, in agreement with the lemma.

**Uniqueness (MS §5, Theorem 2).** The partial-fraction step is valid because $q$ has degree at most three and the values $c=2,6,12,20$ are distinct and positive. It converts the four conditions into the integral of $q^2$ against a positive weight, so $q=0$. The triangular form of MS eq. (3) then returns the weights. A determinant identity gives a second proof:

$$\det\left[\int_0^1\frac{p^k}{c_r+p}\,dt\right]=\frac{1}{4!}\prod_{r<s}(c_s-c_r)\int\frac{\prod_{i<j}(p_i-p_j)^2}{\prod_{r,i}(c_r+p_i)}\,dt_1\cdots dt_4>0 .$$

This holds for any four distinct positive $c$ in increasing order. The theorem therefore extends to any four distinct interior angles, and the particular choice affects only the conditioning.

## 4. Numerical claims (MS §6)

The moment recurrence gives closed forms for the pure-graviton table. All four entries agree with the printed digits.

| $y$ | Closed form of $D_0(y)$ | Hand value | Printed |
|---|---|---|---|
| 1/2 | $\frac{851}{20}-64\ln2$ | −1.81141955584 | −1.811419556 |
| 2/3 | $\frac29\left(\frac{917}{2}-1136\ln\frac32\right)$ | −0.46852506908 | −0.468525069 |
| 3/4 | $\frac18\left(\frac{17269}{10}-6008\ln\frac43\right)$ | −0.18673641129 | −0.186736411 |
| 4/5 | $\frac{2}{25}\left(\frac{50883}{10}-22808\ln\frac54\right)$ | −0.09264946996 | −0.092649470 |

**Condition number.** In the variable $t$ the basis polynomials are symmetrized Bernstein forms, and all are positive. Combined with the kernel $1/(c+p)$, this makes all minors of $M$ of a given order share one sign. The entries of $M^{-1}$ therefore alternate in sign, and a single solve against $(1,-1,1,-1)$ gives the inverse norm. By hand elimination in extended precision I obtain:

- $\|M\|_\infty=\frac{43}{2}\ln2-\frac{591}{40}=0.127664382038824$, from the $r=1$ row.
- $M^{-1}(1,-1,1,-1)^T\approx(-3.213149\times10^{11},\ 1.799314\times10^{11},\ -2.840343\times10^{10},\ 7.713502\times10^{8})$.
- $\|M^{-1}\|_\infty\approx321{,}314{,}930{,}856.4$, set by the spin-0 row.

The product is approximately 41,020,472,087.63, inside the stated interval.

The poor conditioning has a simple origin. If $Q(p(t))$ is replaced by the Legendre polynomial $P_{2k}(1-2t)$, the cut becomes $4x^2\mathcal Q_{2k}(2r+1)$, where $\mathcal Q$ is the Legendre function of the second kind. These functions fall steeply with $k$, so the columns of $M$ are nearly dependent.

The printed table is accurate to $5\times10^{-10}$. Under the inverse, errors of that size can shift $(n_0,n_{1/2},n_1,n_{3/2})$ by up to about 161, 90, 14 and 0.39. The warning against inverting the table is justified.

## 5. Audit of the calculation sources

| Source | Manuscript statement | Assessment by reading |
|---|---|---|
| `spin_identity`, `poly`, `paths` | MS eq. (3), binomial identity | Correct. Both sides have degree at most 8 and are compared at nine exact points. |
| `moments` | Recurrence, logarithm series and remainder (MS §6.1) | Correct. The error is multiplied by $r$ at each step, as required. |
| `column` | MS eq. (4) on the basis polynomials | Correct, including the prefactor $2x^2$. Errors are summed in absolute value. |
| `inverse`, `grid` | Inverse-norm bounds and condition interval | Correct. Elimination is exact, and strict containment between consecutive integers is required. |
| `text`, `grid` | Nine-decimal table | Correct. Rounding is monotone, so equal rounded endpoints certify the digits. |
| `check_cut` | Printed values and formulas | The compared strings match the supplied manuscript. |

**Error analysis.** The largest remainder occurs at $r=1$. The code's formulas give $\eta\approx1.7\times10^{-87}$ and $\|M_0^{-1}\|_\infty\eta\approx5.5\times10^{-76}$. My condition number lies 0.37 from the nearest integer, and every table entry is more than $2\times10^{-10}$ from a rounding tie. The acceptance conditions in `grid()` should therefore hold with very large margins. I infer this from the formulas, not from a run.

Because `grid()` requires $\|M_0^{-1}\|_\infty\eta<1$, a successful run also certifies that the exact $M$ is nonsingular. That is a second route to uniqueness at these four angles, conditional on Lemma 1.

**What the code does not test.**
- It starts from MS eq. (4), so it tests neither the amplitude class nor the contour reduction. The README says this.
- The check `multiply(inv, pure) == [-F(n) for n in MAXIMAL]` is an exact round trip, because `pure` is built from the same weights. It tests the elimination and is not independent evidence for (70, 56, 28, 8).
- `check_paper.py` regenerates its reference tables with the same `calculate()` that wrote the CSV files. It detects corruption and transcription errors, but not a mistake common to both.

**What inspection cannot settle.** I could not verify the SHA-256 digests, the `SHA256SUMS` file (not supplied), the test outcomes, the generated CSV files, the typeset output, the linked repository or the `referee/` directory.

## 6. Attempts to break the result

- **Circularity.** None found. The identity $A^8+B^8=x^4-8Px^3+20P^2x^2-16P^3x+2P^4$ follows from $A+B=a$ alone. The pure-graviton table therefore needs no supergravity input, even though the code computes it as $-Mm$.
- **Fewer angles.** Three angles leave a one-parameter family of real weights, so four is the minimum.
- **Testing the amplitude class.** $M$ is square and nonsingular, so any four real values of $D$ correspond to exactly one real weight vector. Four samples identify weights within the class but cannot test the class itself. That would need a fifth angle, or a sign or integrality condition on the weights.
- **Dropping H4.** Uniqueness fails.
  - Take a scalar pair with equal-helicity amplitude proportional to $\langle12\rangle^4\langle13\rangle[13]\langle14\rangle[14]/(stu)$. It has eight brackets and the correct helicity weights.
  - It adds a constant $\lambda\ge0$ to the equal-helicity cut, so equal ratios require $D_n(y)=\lambda x^4$.
  - The weights $m+\lambda M^{-1}(x_i^4)$ satisfy all four conditions and are positive for small $\lambda$.
- **Dropping H5.** Cutoffs $\epsilon$ and $\rho\epsilon$ in the two channels shift the difference by a finite multiple of $x^4\ln\rho$. Conversely, the limit is the same for any common cutoff with $0\le K_\epsilon\le CK$ and $K_\epsilon\to K$ pointwise.
- **Physical identification.** The match with maximal-supergravity multiplicities is presented as a coincidence of weights, with the appropriate disclaimers. I found no unsupported identification.

## 7. Findings

- **P0 (release-blocking):** none.
- **P1 (significant, not blocking):** none.
- **Confirmed mathematical or numerical errors:** none.
- **Open questions affecting the claims:** none.

The following are editorial suggestions. None affects a verdict.

1. **MS §2, paragraph beginning "The possible additional channels".** Label H4 as [Assumed]. The vanishing of equal-helicity pair production is standard for minimally coupled massless matter. However, the bracket count in that section does not imply it, and uniqueness depends on it.
2. **MS §5.** State the theorem for any four distinct interior angles, and note that four values cannot test the amplitude class.
3. **MS §3, near eq. (2).** Say that $D_n$ does not depend on the choice of common cutoff. Also state that both cuts carry the same identical-pair factor of 1/2 over the full sphere, which is why $1$ and $A^8+B^8$ enter with equal weight.
4. **Abstract.** "Equal loop-to-tree ratios" is a valid sufficient condition, but the proof uses only equal absorptive parts. Saying so would be more precise and would strengthen the result.
5. **MS §6.1.** Print $\eta$ and $\|M_0^{-1}\|_\infty$ so that readers can check the interval without the code.
6. **MS §7.** "Exchange Physics" is used without a definition or reference.
7. **README, "Run the calculations".** "Independent comparison" should read "separate comparison", because both sides use the same `calculate()`.

**Conclusion.** No blocking objection remains. The manuscript and the parts of the companion package relevant to it are suitable for release within their stated conditional scope.