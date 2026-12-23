# Referee report: *Four Angles in Graviton Scattering*

## 1. Verdicts

Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: N/A (pure theory)

The main theorem is correct under the hypotheses stated in the manuscript. I rederived the angular factors, the subtraction, the contour integral and the uniqueness proof, and found no error. Hand evaluation reproduces all four entries of Table 1 and falls inside both printed numerical intervals. I found no P0 defect and no P1 concern, and no blocking objection remains.

The result applies only to the amplitude class defined in Section 2 of the manuscript. The abstract, the marked premises and the closing section all make this clear, so I do not ask for a narrower scope. The engineering verdict reflects that the paper proposes nothing to build.

This report rests on the submitted text alone. I ran no program, and all arithmetic was done by hand.

## 2. Submission, scope and missing inputs

The submission is *Four Angles in Graviton Scattering* by Jonathan Washburn, a preprint dated 23 December 2026. I had the complete TeX source: seven sections, Lemma 1, Theorem 2, two figures, one table and three references.

- **Abstract.** It asks how much of the intermediate particle content of a graviton loop survives angular integration. It claims that four exact samples fix four real squared-coupling weights. It also claims that equal absorptive loop-to-tree ratios require $(70,56,28,8)$ for spins $(0,\tfrac12,1,\tfrac32)$. It calls the result conditional and the numerical inverse poorly conditioned.
- **Section 1.** It poses the inverse question: given an angular dependence, which sums over states could have produced it?
- **Figure 1.** A schematic two-particle cut, marked [Assumed].
- **Figure 2.** A bar chart of the eighth binomial row, marked [Calculated]. All nine heights are correct.
- **Table 1.** Pure-graviton cut differences at $y=1/2,2/3,3/4,4/5$.

From the shared package I read `README.md`, `angles.py`, `reproduce.py`, `requirements.txt`, and the parts of `examples.py`, `check_paper.py` and `tests/test_lock.py` that concern this manuscript. I did not assess the calculations for the other three papers.

The following were not supplied:

- `SHA256SUMS`. Without it, `reproduce.py` stops in `verify()`.
- The other three TeX sources. `check_paper.py` needs all four, so it cannot check this paper alone.
- The generated CSV files, `RESULTS.sha256` and the `referee/` folder linked from the README.
- A compiled PDF and the optional institute style file. I assessed the figures from their TikZ source.
- The three cited works. No step of the proof depends on them.

I treat these as gaps in the review bundle, not as defects of the release. They limit what I can say about reproduction and do not affect the mathematical assessment.

## 3. What is established, and under which hypotheses

The hypotheses appear in Sections 2 and 3 of the manuscript:

1. Four-dimensional massless scattering at a fixed interior angle, $0<y<1$, and the leading two-particle cut.
2. One graviton species with the two-derivative tree amplitude.
3. Extra intermediate states that are opposite-helicity pairs with $j=0,\tfrac12,1,\tfrac32$. They are produced only by mixed-helicity incidence and have the minimal angular dependence of Eq. (1).
4. One common regulator on both cuts, removed after the subtraction.

Under these hypotheses the following are proved:

- The subtracted cut is finite, independent of the regulator within the stated class, and given by Eq. (4).
- Its values at the four sample angles determine the four real weights uniquely.
- It vanishes at all four angles only for $(70,56,28,8)$, and for those weights it vanishes at every interior angle.

The paper does not establish that this spectrum occurs in nature, that a common loop-to-tree ratio should hold, or that a consistent interacting theory exists. It claims none of these.

## 4. Independent derivation

### 4.1 Angular factors, Eq. (1)

For all-outgoing helicities $(-2,+2,j,-j)$, multiplying the tree by $stu$ leaves eight brackets. Little-group weights force leg 1 into all four angle brackets and leg 2 into all four square brackets.

Take incoming spinors $(1,0)$ and $(0,1)$, and the columns of $U(c,d)$ for the outgoing pair. Then $\langle13\rangle=d$ and $\langle14\rangle=\bar c$, while $[23]$ and $[24]$ equal $\bar c$ and $-d$ up to a common sign. Every admissible monomial is $\pm\bar c^{\,4+2j}d^{\,4-2j}$, which is Eq. (1). The equal-helicity tree is $gs^4/(stu)=gs/(xy)$, so dividing by $gs$ gives $K$. The case $j=\pm2$ reproduces the tree ratio $x^4$.The same count does not forbid pair production from equal-helicity incidence. For scalars, $\langle12\rangle^4\langle34\rangle^2[34]^2$ has the right weights. The manuscript is right to list that exclusion as a separate premise.

### 4.2 Subtraction, Eqs. (2) and (3)

$A=\overline{c'}\,\bar c$ and $B=-\overline{d'}\,d$ do not change when the intermediate frame is multiplied by a phase, so the odd powers are unambiguous. Direct substitution confirms $A+B=a$ and $|AB|^2=v(1-v)w(1-w)$.

Put $\alpha=A/a$, $\beta=B/a$ and $p=\alpha\beta$. From $\alpha+\beta=1$,

$$\alpha^2+\beta^2=1-2p,\quad \alpha^4+\beta^4=1-4p+2p^2,\quad \alpha^6+\beta^6=1-6p+9p^2-2p^3,$$

which is Eq. (3). Also $\alpha^8+\beta^8=1-pQ_m(p)$ with $Q_m=8-20p+16p^2-2p^3$, as printed.

Up to a common nonzero constant, the two loop-to-tree ratios differ by $D_n(y)/[x^4K(x)]$. The denominator is finite and nonzero for interior $y$, so equal ratios and $D_n=0$ are the same condition.

The subtracted numerator is proportional to $P$, while $K(v)K(w)=1/|P|^2$. The integrand is therefore bounded by a constant times $1/|P|$, an inverse-distance singularity at four separate points of the sphere. This is integrable, so dominated convergence applies and the limit is the same for every regulator in the class described.

### 4.3 Contour integral, Lemma 1

I checked Eq. (4) by a slightly different route. Because $A+B=a$, we have $1/\bar P=(1/\bar A+1/\bar B)/a$. The antipodal map $(v,z)\mapsto(1-v,-z)$ exchanges $A$ and $B$ and preserves the measure, so the two terms contribute equally.

On the unit circle $1/\bar A=z/(avz+h)$. The azimuthal mean of $Q(P/x)/\bar A$ is then $Q(P(z_1)/x)/(av)$ for $v>y$ and zero for $v<y$, where $z_1=-h/(av)$ and $P(z_1)=(v-y)(1-v)/x$. Substituting $v=y+xt$ gives

$$D_n(y)=2x^2\int_0^1\frac{Q(p(t))}{r+t}\,dt,$$

including the prefactor. Absolute integrability justifies the order of integration.

The antipodal map also shows that the integrated cut depends only on the sum of the two orientation strengths for each nonzero spin. The premise of equal strengths is therefore harmless. If it fails, $n_j$ is the mean of the two.

### 4.4 Uniqueness, Theorem 2

The symmetrized kernel is $(2r+1)/\{2[r(r+1)+p]\}$, as printed. The partial-fraction identity holds because both sides, after clearing denominators, are cubics that agree at four points. Multiplying by $q(p(t))$ and integrating writes $\int q^2/\prod(c+p)\,dt$ as a combination of the four vanishing integrals. The weight is positive on $0\le p\le\tfrac14$, so $q$ vanishes there and hence identically. The map from weights to the coefficients of Eq. (3) is triangular with unit diagonal, so the weights coincide.

Since $r\mapsto r(r+1)$ is injective for $r>0$, the same proof gives uniqueness for any four distinct interior angles. Three angles cannot suffice for unrestricted real weights, because three linear equations in four unknowns have a nonzero kernel.

## 5. Numerical and source audit

### 5.1 Table 1

Dividing $Q_m(p)$ by $c+p$, with $c=r(r+1)$, gives a closed form that does not use the supplied code:

$$D_0(y)=-2x^2\Bigl[(2c^3+16c^2+20c+8)\ln\tfrac{r+1}{r}-\tfrac{2r+1}{2}\bigl(2c^2+\tfrac{47}{3}c+\tfrac{87}{5}\bigr)\Bigr].$$

| $r$ | $y$ | Closed form | Hand value | Printed |
|---|---|---|---|---|
| 1 | 1/2 | $-\frac12(128\ln2-85.1)$ | −1.81141955584 | −1.811419556 |
| 2 | 2/3 | $-\frac29(1136\ln\frac32-458.5)$ | −0.46852506908 | −0.468525069 |
| 3 | 3/4 | $-\frac18(6008\ln\frac43-1726.9)$ | −0.18673641129 | −0.186736411 |
| 4 | 4/5 | $-\frac{2}{25}(22808\ln\frac54-5088.3)$ | −0.09264946996 | −0.092649470 |

All four printed entries are correctly rounded.

### 5.2 Norms and sensitivity

All entries of $M$ are positive and decrease with $r$. So $\|M\|_\infty$ is the $r=1$ row sum, $(43\ln2-29.55)/2\approx0.1276643820$.

For the inverse I used the even Legendre polynomials $P_{2k}(2t-1)$, $k=0,\dots,3$, which are polynomials of degree $k$ in $p$. Their integrals against $1/(r+t)$ are $2\mathcal Q_{2k}(2r+1)$, where $\mathcal Q$ is the Legendre function of the second kind. Solving that system gives the scalar row of $M^{-1}$:

$$(-2.745127\times10^{8},\;1.890484\times10^{10},\;-1.301169\times10^{11},\;1.720186\times10^{11}).$$

At full working precision this row maps the closed forms above to $-70$ within $10^{-7}$. It has the largest absolute row sum, about $321\,314\,930\,856.3$, and the resulting condition number is about $41\,020\,472\,087.6$. Both lie inside the printed intervals. I carried no formal error bound, so these values corroborate the intervals but do not certify them.

The Legendre form also explains the sensitivity. At $2r+1=3,5,7,9$ the $P_6$ component is suppressed roughly as $(2r+1)^{-7}$. For example, changing the weights by $(400,-225,36,-1)$ shifts the four data by only about $-3.0\times10^{-6}$, $-3.3\times10^{-8}$, $-1.7\times10^{-9}$ and $-1.8\times10^{-10}$. The last shift is less than half a unit in the last printed decimal.

Nine-decimal rounding can move the scalar weight by up to about 161. With the actual rounding errors of Table 1, inversion gives a scalar weight near 112.7 instead of 70. The manuscript's advice not to invert the table is correct.

### 5.3 Source audit

| Manuscript item | Source | Finding on inspection |
|---|---|---|
| Eq. (3), $Q_m$, weights | `COLUMNS`, `MAXIMAL`, `spin_identity()` | Correct and exact. Both sides have degree at most 8 on $a+b=1$, so nine samples prove the identity. |
| Eq. (4) | `column()` | Correct prefactor $2(1-y)^2$ and expansion in $t$. Moments up to order 6 suffice. |
| Moments, $N=90$, remainder | `moments()` | Correct. The logarithm is stored as a midpoint and half-width, and the error is multiplied by $r$ at each step. |
| $\eta<10^{-70}$ | `grid()` | Enforced. By hand the $r=1$ row dominates, with $\eta\approx2\times10^{-87}$. |
| Inverse-norm and condition intervals | `grid()` | Correct. With $B=M_0^{-1}$, $X=M^{-1}$ and $E=M-M_0$, the identity $B-X=BEX$ gives both bounds in Section 6.1. |
| Table 1 rounding | `grid()`, `text()` | Correct. Both ends of the error interval are rounded in exact rational arithmetic and must agree. |
| Printed values and Figure 2 data | `check_cut()` | The strings it requires are present in the supplied TeX. |

The code starts from Eq. (4). It does not test Eq. (1), the regulator limit or Lemma 1, and the README says that the contour calculation and the choice of states need separate scrutiny. The "inverse round trip" check multiplies $M_0^{-1}$ by $-M_0m$, so it tests only the elimination. The relevant unit tests alter signs, digits, an inequality and a coefficient, and protect transcription. Section 4 above covers the steps the code leaves out.

### 5.4 What inspection cannot settle

I cannot confirm that the programs run to completion, that the tests pass, that the digests match, or that the TeX compiles. The last printed digit of each interval is certified only by the rational arithmetic in `angles.py`. I read that code and found it sound, but did not run it.

## 6. Attempts to break the result

- **Circularity.** The weights $m$ enter Eq. (4) only as a subtraction point, fixed by the binomial theorem and $A+B=a$. The uniqueness proof compares two arbitrary weight vectors, and $m$ cancels from their difference. I found no circularity.
- **Surviving singularities.** An extra spin-2 pair in the mixed channel would add $n_2(A^8+B^8)$, which equals $n_2x^4$ at the four singular directions. The limit in Eq. (2) would then diverge logarithmically. The one-graviton premise is therefore necessary, and it is stated.
- **States outside the class.** $M$ is square and invertible, so some real weights fit any four real numbers exactly. Four samples alone can never reveal that the class is wrong. Section 7 of the manuscript says that testing the class needs further data or restrictions on the weights.
- **Physical identification.** The weights equal the lower-spin multiplicities of maximal supergravity. The manuscript claims only this equality of summed squared strengths. It disclaims any inference of supersymmetry, separate species or a consistent interacting theory.
- **The common ratio.** Equality of the loop-to-tree ratios is assumed, not derived. Section 7 calls it "a substantial extra condition".

## 7. Findings

**P0 (release-blocking):** none.

**P1 (significant, not blocking):** none.

I found no confirmed error in the manuscript or in the code that supports it.

**Question**

- Eq. (3) and Section 4: do references [2] or [3] already contain the decomposition $1-8p+20p^2-16p^3+2p^4$ behind the pure-graviton difference? If so, a citation there would help. I did not have those papers and express no view on priority.

**Editorial suggestions, none affecting a result**

1. **Sections 6 and 6.1.** The letter $b$ denotes the data vector $Mn$ and, shortly afterwards, the inverse norm whose interval is printed. It is also $\sqrt y$ in Section 3 and a node in the proof of Theorem 2. Renaming the inverse norm would prevent misreading. The letter $h$ also has three meanings.
2. **Figure 1.** The labels $j,-j$ describe the mixed-helicity cut. In the equal-helicity cut that is subtracted, both intermediate gravitons carry the same helicity. The caption could say which cut is drawn.
3. **Theorem 2.** The theorem could be stated for any four distinct interior angles and without equal orientation strengths (Sections 4.3 and 4.4 above).
4. **Table 1.** Listing the scattering angles, 90°, 109.5°, 120° and 126.9°, would connect the table to the title.
5. **Tests.** The closed form in Section 5.1 would let readers check Table 1 without the interval code. A direct evaluation of Eq. (2) at one angle would test Lemma 1, which the package does not do.
6. **README, opening paragraph.** It describes each paper as treating a "class of experiments". Here the inputs are exact values of a subtracted absorptive part of helicity amplitudes, and no measurement procedure is given. "Class of problems" would be more accurate for this paper.

No blocking objection remains. The manuscript is sound as a conditional inverse result about the amplitude class it defines.