# Anonymous Referee Report

**Manuscript:** *The Law on the Web: Massless Electrodynamics from Permanent Double-Entry Records*  
**Version reviewed:** 22 December 2026, 65 pages, including Appendices A–C  
**Materials reviewed:** Manuscript PDF, complete LaTeX source, bibliography, figure sources, companion programs, tests and published numerical fixtures.

## 1. Recommendation

| Category | Verdict |
|---|---|
| **Theory / Claims** | **REVISE — major revision** |
| **Engineering / Reproducibility** | **PASS** |
| Suitable for publication in its present form | No |
| Central fixed-momentum integrand identity | Supported |
| Derivation of physical unitarity | Incomplete and conditional |
| Novelty at flagship-journal level | Requires stronger justification |

I found a substantial and mathematically interesting core to this manuscript. In particular, the recursive reconstruction of a charged line in arbitrary external fields, followed by the reconstruction of a web at fixed loop momenta, survives detailed examination. The numerical agreement with independent Dirac-matrix calculations is convincing within the stated domain.

I also found an explicit counterexample to a stated lemma, several missing domain restrictions, a normalization problem in the second derivation, and an important gap between the algebraic cutting conditions of Section 5 and the physical unitarity principle from which they are claimed to follow.

The central integrand identity appears repairable without changing its formula. I therefore recommend major revision rather than rejection on mathematical grounds. Whether the resulting contribution meets the journal's originality threshold is a separate editorial question.

---

## 2. Severity-graded findings

I use **P0** for a demonstrably false mathematical or factual statement requiring correction before publication, **P1** for a serious gap, overclaim or attribution problem, and **P2** for a minor correction or clarification.

| ID | Severity | Location | Finding |
|---|---|---|---|
| 1 | **P0** | Lemma 5.4(b), p. 32 | The assertion that exactly one of \(b,c\) vanishes at a nonzero null transfer is false under the stated hypotheses. |
| 2 | **P0** | Corollary 3.4, p. 14 | Standing entries alone do not imply \(|\det A|=1\). A collinear counterexample exists. |
| 3 | **P1** | Theorems 3.1–3.6, 4.7 | The domain of the one-act uniqueness theorem does not cover every act subsequently evaluated. |
| 4 | **P1** | Section 5 | Passage from full probability conservation to individually imposed tree-level cutting identities needs additional assumptions and an isolation argument. |
| 5 | **P1** | Section 5, Theorem 5.5 | The statistics and coupling conclusions depend on a more restrictive composition and normalization ansatz than P9 alone specifies. |
| 6 | **P1** | Section 6, D3 and Theorem 6.2 | Decay at infinite cost is dependent on the choice of external spinor units. |
| 7 | **P1** | Proposition 4.3 | The uniqueness of the middle weight uses complex homogeneity substantially stronger than ordinary absence of an energy scale. |
| 8 | **P1** | Sections 1, 8, 9 | The distinction between the proposed axiomatization, established amplitude methods and genuinely new mathematical results needs sharpening. Relevant prior work is missing. |
| 9 | **P1** | Sections 5.6–5.8 | The closed-book calculation reproduces a logarithm under prescribed subtraction rules. It does not establish a consistent renormalized extension. |
| 10 | **P2** | Section 7 | The description of the photon sign convention differs from the implementation. |
| 11 | **P2** | Table 12 | A rounded numerical lower bound is strictly false. |
| 12 | **P2** | Section 8 | The summary of the BABAR comparison omits a reported localized discrepancy. |
| 13 | **P2** | Companion code | Floating-point collinear handling and the large-cutoff evaluation of \(S(U)\) have reproducible numerical weaknesses. |
| 14 | **P2** | Sections 2–9 | Several endpoint, attribution, terminology and normalization qualifications are needed. |

---

# Part I. Mathematical and physical review

## 3. Section 2 — Accounts, exchanges and boosts

### 3.1 Spinor algebra

I checked Lemma 2.1, including its determinant identity, both contraction identities and the minus signs in part (e). They are correct with the manuscript's alternating form

\[
\langle u,v\rangle=u_0v_1-u_1v_0.
\]

The identification

\[
T=p^0I-\mathbf p\cdot\boldsymbol\sigma
\]

is consistent with the chiral gamma-matrix convention in the companion code. The interpretation of positive and negative Hermitian rank-one matrices is internally coherent.

The independent complex transformations of the two spinor spaces are appropriate for complexified kinematics. The physical Lorentz subgroup is recovered by imposing the stated conjugacy condition.

### 3.2 Cost from momentum transfer

Lemma 2.4 is correct on its stated domain.

Writing

\[
X=\langle l_1,l_2\rangle,\qquad
Y=\langle\tilde n_1,\tilde n_2\rangle,
\]

the exchange equations give

\[
\det K=bcXY,\qquad
\det P=(ad-bc)XY.
\]

Consequently,

\[
J=\frac{2\det K}{\det P}.
\]

This identity is also the source of the missing hypothesis in Lemma 5.4(b), discussed below.

### 3.3 Unitary evolution and the boost transformation

Proposition 2.5, Theorem 2.6, Corollary 2.7 and Theorem 2.8 are correct for independent incoming holdings and nondegenerate exchange kinematics.

Solving the second component of the unitary relation gives

\[
A=\frac{1}{U_{11}}
\begin{pmatrix}
\det U&U_{01}\\
-U_{10}&1
\end{pmatrix}.
\]

For

\[
U=e^{i\delta}
\begin{pmatrix}
\alpha&\beta\\
-\bar\beta&\bar\alpha
\end{pmatrix},
\]

one obtains

\[
|\det A|=1,\qquad
p(A)=J(A)=\frac{2|\beta|^2}{1-|\beta|^2}.
\]

The identification \(|\beta|=\tanh(r/2)\) and the decomposition into diagonal unitary matrices surrounding a transverse boost are correct.

The deflection formula also checks:

\[
\theta=2\arctan\sinh(r/2).
\]

The one-ninth example yields \(J=1/4\), \(e^r=2\), speed \(3/5\) and deflection approximately \(38.9424^\circ\).

The physical interpretation requires care. The change from a scattering matrix to a transfer matrix is a standard transformation. The manuscript supplies an interpretation in terms of oppositely ordered books. It does not derive the existence of Lorentz symmetry from more elementary principles, since the spinor space and its frame transformations have already been introduced.

### 3.4 P0 — Corollary 3.4 fails for collinear standing entries

The claim that standing entries in normalized units imply \(|\det A|=1\) requires the independence assumption in Theorem 2.8.

Take

\[
l_1=l_2=n_1=n_2=e_0=(1,0)^T,
\]

with all four other sides equal to \(e_0\). Choose

\[
A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
\]

Both exchange equations are satisfied because every row and every column sums to one. All four entries are standing credits.

Nevertheless,

\[
\det A=3,\qquad J=\frac23,\qquad p(A)=4.
\]

The physical transfer is \(K=0\). The area formula has vanishing denominators.

In this example the exchange matrix is underdetermined by the physical record. Assigning a cost to a chosen matrix produces a number that is unrelated to the physical transfer.

**Required correction.** Restrict Corollary 3.4 and the introductory cost statements to independent starting holdings and regular exchanges. Treat the singular and collinear limits separately.

The last geometric assertion of Theorem 2.6 also needs independent nonzero holdings so that the designated equal-energy, opposite-momentum frame exists.

### 3.5 Classification

The Sylvester-inertia argument and the three canonical forms are correct. The cost ranges meet at \(J=0,-2\), as stated.

The cost is a signed dimensionless ratio of Mandelstam invariants. Describing it as a universal physical expense risks assigning more meaning to it than follows from the algebra. In particular, the positive reciprocal price function and the signed quantity \(J\) coincide only on the boost branch.

---

## 4. Section 3 — The first derivation

### 4.1 Theorem 3.1 is a valid and interesting functional-equation result

On its explicitly stated domain, the one-act uniqueness theorem is correct.

The frame invariants are

\[
x=\langle l,r\rangle,\qquad
y=\langle l,n\rangle,\qquad
z=\langle r,n\rangle.
\]

The two independent scaling laws reduce the unknown function to

\[
f(l,r,n)=\frac{\Phi(xz/y)}{y}.
\]

The construction in the proof realizes every nonzero complex ratio \(q=w'/w\). In particular,

\[
a=1,\quad d=-|q|D,\quad
c=-\frac{(1+|q|)D}{b},\qquad
D^2=-\frac q{|q|}
\]

gives

\[
ad-bc=D,\qquad
\frac{dD}{a}=q,\qquad
J=-2(1+|q|).
\]

Lemma 2.9 then supplies the required standing realization. There is no hidden continuity assumption in this step.

This is one of the strongest parts of the paper. The arbitrary real normalization allowed in P7 is genuinely used.

### 4.2 Proposition 3.2 and the rival laws

The listed examples generally establish the intended local nonuniqueness.

- \(w^2/\langle l,n\rangle\) violates reading independence.
- \(|w|/\langle l,n\rangle\) survives the restricted normalized standing condition.
- A function of \(-\det K\) introduces additional momentum dependence.
- An unrestricted exchange front factor permits arbitrary cost dependence.
- Higher powers of the area correspond to different unit counts.

The massive example satisfies

\[
h(q)^2=\frac{q}{q+m^2}
      =\frac{\det K}{\det K-m^2}.
\]

The sign is correct.

There is a logical qualification. These are local rivals, and several cannot be extended to complete histories while retaining the other global requirements. The manuscript acknowledges this. The conclusion in Section 8 should retain that qualification whenever it says that every premise is necessary.

Further, the introduction's assertion that dropping *a clause* of the premises always gives an explicit rival goes beyond the particular clauses actually tested.

### 4.3 P1 — The uniqueness theorem has a narrower domain than its applications

Theorem 3.1 assumes that no two of \(l,r,n\) are proportional.

Theorems 3.3 and 3.6 subsequently apply its conclusion to more general exchanges and light vertices. Definition 4.4's general-position requirements constrain determinants, contraction rates and nested pole coincidences. They do not explicitly impose all the nonproportionality conditions of Theorem 3.1.

For example, take

\[
l_1=e_0,\quad l_2=e_1,\quad
A=\begin{pmatrix}0&1\\1&1\end{pmatrix},
\quad
\tilde n_1=e_0,\quad\tilde n_2=e_1.
\]

Then

\[
n_1=e_1,\quad n_2=e_0+e_1,\qquad
\tilde l_1=e_1,\quad\tilde l_2=e_0+e_1.
\]

Here \(\det K=1\), but the first act has \(r=n_1=e_1\). The triple lies outside the domain of Theorem 3.1.

One can extend the generic expression by a separate prescription or by continuity. The first road deliberately avoids regularity assumptions, so such an extension needs to be stated.

A related issue occurs when the two incoming holdings of an exchange are proportional. The manuscript assigns amplitude zero after Theorem 3.5. This is a sensible continuation of the current-contraction formula, but its logical status is an additional prescription.

**Required correction.** Define the domains of the primitive acts and the continued exchange and light weights separately. Prove the extension or identify it as an additional premise. Then state Theorem 4.7 on precisely that domain.

### 4.4 Theorem 3.3 — The front factor

The scaling argument is correct for independent holdings:

\[
F(u,v)=\phi(\langle u,v\rangle),\qquad
\phi(px)=p^2\phi(x).
\]

It follows that \(F\) is proportional to \(\langle u,v\rangle^2\), and the selected sign gives

\[
W=\frac{g_1g_2}{bc}.
\]

The proof depends on the unit cancellation of an internal entry in a longer history. This dependence should be emphasized when presenting the result as a theorem about a single exchange.

The argument also assumes a nontrivial amplitude sector. If every act vanishes, internal-unit cancellation imposes no restriction on the front factor.

For complex exchanges, \(1/(bc)\) can remain finite when \(\det A=0\), while the displayed expression using \(J\det A\) is undefined. The latter form requires a further domain qualification.

### 4.5 Theorems 3.5 and 3.6 — Photon exchange and external light

The contraction identity

\[
\frac{\langle l_1,l_2\rangle\langle l_2,l_1\rangle}
{\langle l_1,n_1\rangle\langle l_2,n_2\rangle}
=
\frac{\langle l_1,l_2\rangle
      \langle\tilde n_1,\tilde n_2\rangle}{\det K}
\]

is correct.

I also checked the signs of the two photon vertices,

\[
R_+=\varepsilon h
\frac{\langle l,q\rangle\langle\tilde n,\rho\rangle}
{\langle\rho,\tilde q\rangle},
\]

\[
R_-=-\varepsilon h
\frac{\langle l,\rho\rangle\langle\tilde n,\tilde q\rangle}
{\langle\rho,q\rangle}.
\]

They agree with the balance equations and the chosen orientation of the alternating form. Reference-spinor independence follows from those equations.

The twofold little-group weight is obtained from the restricted front-factor dependence and the unit-cancellation requirement. This is a conditional derivation of the spin-one weight. The identification of that weight with physical photon helicity still uses the standard massless representation theory.

The treatment of the simultaneous collinear branch should be made completely explicit. Its importance is demonstrated by a floating-point failure in the companion code, described below.

### 4.6 Polarized electron scattering

The expressions for the equal-hand and opposite-hand rates give

\[
A(\theta)=-
\frac{(7+\cos^2\theta)\sin^2\theta}
{(3+\cos^2\theta)^2}.
\]

The right-angle result is \(-7/9\). The alternatives \(-1/3,+1,-3/5\) also follow from the stated modifications.

The calculation assumes the physical identification of the two chiral accounts of a Dirac electron, including equal magnitudes and opposite signed account strengths. The general premises allow a broader set of chiral couplings. This identification belongs among the physical inputs.

---

## 5. Section 4 — Unrecorded entries and the integrand theorem

### 5.1 Lemma 4.2

The rank-one determinant identity gives

\[
\det(P_F-xl\otimes\tilde k)=\det P_F-xr(P_F).
\]

For \(r(P_F)\ne0\), the solution is unique and the shifted matrix cannot be zero, because its contraction with \(l,\tilde k\) remains nonzero.

This part is correct.

### 5.2 P1 — Proposition 4.3 requires complex homogeneity

The proof of Proposition 4.3 is mathematically correct under equation (4.4), including the use of the multiplicative quotient and the removal of a potential sign ambiguity by taking square roots in \(\mathbb C^\times\).

The physical explanation of its hypothesis is too strong.

Ordinary scale invariance only requires positive real dilations. For example,

\[
c(P)=\frac{1}{|\det P|}
\]

is frame invariant, independent of endpoint units and homogeneous of degree \(-2\) under positive real scaling. On real nonsingular momenta, a more general possibility is

\[
c(P)=
\begin{cases}
\kappa_+/\det P,&\det P>0,\\
\kappa_-/\det P,&\det P<0.
\end{cases}
\]

There is no energy scale in either example.

The manuscript excludes them by imposing a specific transformation under **complex** dilation, with the loop measure transforming by \(p^4\). A real four-momentum integration measure does not have that transformation law for arbitrary complex \(p\).

Being able to evaluate an integrand at complex momenta does not establish this homogeneity of the integration prescription.

**Required correction.** State explicitly that complex scale covariance or an appropriate holomorphic continuation is an additional hypothesis. The result then becomes a clean uniqueness theorem for the prescribed covariance class.

The claim that no other scale-free weight exists must be narrowed accordingly.

### 5.3 Proposition 4.5 — Counting histories

The recurrence and exponential generating function are correct:

\[
B=x+B^2,\qquad
b_n=n!C_{n-1}=\frac{(2n-2)!}{(n-1)!}.
\]

I verified the sequence

\[
1,\ 2,\ 12,\ 120,\ 1680.
\]

The count concerns labelled meetings. The later treatment of indistinguishable exchanges is consistent with that choice.

### 5.4 Theorem 4.6 — Reconstruction of a charged line

This theorem is the main technical result, and its proof is sound.

The charged-line shift is

\[
\tilde l\mapsto\tilde l-z\tilde k,\qquad
k\mapsto k-zl.
\]

Each internal determinant becomes affine in \(z\),

\[
\det P_F(z)=r(P_F)(x_F-z).
\]

The potentially nonzero large-\(z\) boundary contribution cancels after summing over orders. The relevant identity, interpreted as a rational identity before setting the total sum to zero, is

\[
\sum_{\pi\in S_n}
\prod_{i=1}^{n-1}
\frac{1}{r_{\pi_1}+\cdots+r_{\pi_i}}
=
\frac{\sum_jr_j}{\prod_jr_j}.
\]

The balance conditions imply \(\sum_jr_j=0\).

The factorization of a propagator at a rank-one matrix also has the correct sign:

\[
-(m\otimes\tilde m)(\cdot,y)
=\langle\tilde m,y\rangle m.
\]

Consequently, the partial-fraction reconstruction at \(z=0\) produces the stated \(1/\det P_F\) recursion.

I examined the risk of coincident poles associated with nonnested subsets. These do not produce higher-order poles within an individual ordered contribution. Their residues can be grouped additively. The manuscript's nested distinctness condition is sufficient for this particular step.

A useful improvement would be to state the permutation identity as a separate lemma.

### 5.5 Theorem 4.7 — Webs

The four-term decomposition of the photon contraction is correct:

\[
\sum_{i,j}E_{ij}(u,\tilde u)E'_{ij}(v,\tilde v)
=
\langle u,v\rangle\langle\tilde u,\tilde v\rangle.
\]

The factor of two relative to the Dirac current contraction is also correct.

Applying Theorem 4.6 independently to each account, multiplying the resulting finite sums and contracting each exchanged photon yields the claimed integrand.

**My assessment is that this theorem establishes a valid identity in four-dimensional spinor algebra**, subject to the domain corrections above.

Its precise accomplishment is substantial but limited:

- The exchanged photon momenta and external-photon attachments are fixed.
- All orders of the meetings on each line are included.
- Each charged line is open and distinct.
- The loop momenta have specified routings.
- The result is unintegrated.
- Overall phases and conventional normalization are supplied separately.

The proof does not establish equality of regulated loop integrals, dimensional continuation, rational contributions from extra-dimensional loop components, renormalization or infrared-finite observables.

The paper generally acknowledges these limits. They should remain prominent in the abstract and conclusions.

### 5.6 Theorem 4.8 — Light of one hand

The chain identity

\[
\sum_{\pi}
\frac1{\langle l,h_{\pi_1}\rangle
\cdots\langle h_{\pi_r},n\rangle}
=
\frac{\langle l,n\rangle^{r-1}}
{\prod_j\langle l,h_j\rangle\langle h_j,n\rangle}
\]

is correct, including the empty-product convention.

I checked the field-reference choice, the recursion for \(B(R';y)\), the contraction giving the negative determinant term and the cancellation of the exchanged \(K\) in the two-account case.

The resulting eikonal product agrees with known massless QED MHV amplitudes.

### 5.7 Proposition 4.9 — Vanishing histories

The argument is correct in general position. The determinant condition forces the specified branch to vanish when an external quantum is split off at the inappropriate end of a subhistory.

The half-count follows by reversing the tree order for a designated quantum. With several quanta these conditions overlap, so the fraction surviving cannot be obtained by treating the conditions as independent. The manuscript avoids that incorrect inference.

### 5.8 Proposition 4.10 — The curve of histories

This is the second particularly interesting mathematical contribution.

I checked the normalization of the middle spinors, the bilinear constraint

\[
\Gamma(c,C)=K_2(m_1,\tilde m_2)=0,
\]

the fractional-linear parametrization, the matrix-pencil characterization of the two \(w=0\) solutions, and the residue signs.

For the supplied example,

\[
\Omega=
\frac{(t+6)^2\,dt}
{32(t+2)(t+8)(t+22)}.
\]

The residues at \(-2,-22,-8,\infty\) are respectively

\[
\frac1{240},\quad
\frac1{35},\quad
-\frac1{672},\quad
-\frac1{32}.
\]

They sum to zero. The two prescribed histories and the two alternative histories each sum to \(-11/336\) in the selected order.

The repeated-root example in Appendix C is also correct. I checked its recursive general-position conditions separately.

The residue construction should be distinguished from an independently established physical integration measure. Its success demonstrates a mathematical ambiguity in the representation of the same amplitude.

#### Additional independent test of the open question

I implemented a separate high-precision calculation of the neighboring-posting prescription for four and five meetings. I solved the rank-one constraints using the common projective directions of successive partial-total matrices and evaluated the determinant weights.

The following are representative results.

| Meetings | P8, first order of meetings | Neighboring postings, same order | Difference between complete permutation sums |
|---:|---:|---:|---:|
| 3 | \(-2.8420401\times10^{-6}\) | \(-2.8420401\times10^{-6}\) | \(1.5\times10^{-57}\) |
| 4 | \(-8.9389160\times10^{-4}\) | \(1.3638647\times10^{-5}\) | \(1.9\times10^{-56}\) |
| 5 | \(-1.2902654\times10^{-12}\) | \(2.2294578\times10^{-15}\) | \(2.8\times10^{-55}\) |

Two further four-meeting examples exhibited the same pattern.

These calculations used 55-digit arithmetic. They support the manuscript's statement that the rules disagree order by order beyond three meetings. They also suggest that the complete permutation sums may agree more generally.

This remains numerical evidence. I have no general proof.

The question could lead to a more substantial mathematical development of the paper.

### 5.9 Proposition 4.11 — Common ordering

The induction on a leaf of the account-interaction forest is valid. Two accounts with two oppositely ordered shared exchanges provide the stated obstruction.

The associated claim about the impossibility of a single chronological narrative should remain explicitly interpretive. A decomposition into terms without a common ordering does not by itself establish a physical failure of causal ordering.

---

## 6. Section 5 — Unitarity, statistics and normalization

### 6.1 Theorem 5.1 — The count of a middle

The theorem is correct.

For \(n=1,\kappa=i\),

\[
\frac{i}{x+i\varepsilon}
+\overline{\frac{i}{x+i\varepsilon}}
=
\frac{2\varepsilon}{x^2+\varepsilon^2}
\longrightarrow 2\pi\delta(x).
\]

The spinor measure satisfies

\[
\int_{\mathbb C^2}\Psi(m\otimes\bar m)\,d^4m
=
2\pi\int\frac{d^3p}{2|\mathbf p|}\Psi(p).
\]

The normalization can be checked with the exponential test function used in the paper. Both integrals equal \(\pi^2\).

The dilation argument forces

\[
4-2n=2,
\]

hence \(n=1\). The support argument fixes the real part of \(\kappa\), and the positive measure fixes its imaginary part.

The singularity at the cone apex is locally integrable in this calculation.

### 6.2 P1 — The transition from P9 to the pole rule

This is the most serious conceptual gap in the manuscript.

For a scattering operator \(S=1+M\), the formal identity

\[
M+M^\dagger+M^\dagger M=0
\]

follows from preservation of the norm of every superposition. The subsequent identification of particular terms with individual web cuts requires further work.

In particular:

1. **An operator space and its completeness measure must be specified.** Spinor phase redundancy, multiparticle states, identical-particle factors and spectator identities affect the intermediate-state sum.

2. **An individual web is generally only one contribution to a coefficient of the coupling expansion.** Distinct diagrams, photon attachments and partitions can have the same coupling monomial. Equality of coupling coefficients does not automatically imply equality for every web separately.

3. **An isolated pole must be isolated mathematically.** The proof should identify a neighborhood of external kinematics in which the relevant cut is the only contribution with the chosen singular support.

4. **The external variables must permit the required smearing.** Theorem 5.1 holds for arbitrary test functions of a Hermitian matrix \(P\). Applying it to scattering data requires showing that the constrained external kinematics induce the necessary local test functions and measure.

5. **The prescription at singular configurations is physical input.** P9 already specifies a one-sided boundary value. Its selection is crucial for the sign of the result.

The indicated two-Compton-scattering configuration is a plausible setting for a rigorous isolation argument. It could probably be developed into one.

There is a further infrared issue. An ordinary scattering operator on finite-particle Fock states of massless charged particles is delicate because of soft and collinear divergences. This difficulty persists even for several familiar proposals for dressed states. See [Hannesdottir and Schwartz, *An S-Matrix for Massless Particles*](https://arxiv.org/abs/1911.06821) and [Prabhu, Satishchandran and Wald, *Infrared Finite Scattering Theory*](https://arxiv.org/abs/2203.14334).

The paper acknowledges that higher-order unitarity is open. That acknowledgment is welcome, but it does not supply the missing implication at the orders used.

**Required correction.** Either prove the localized cutting identities under explicit scattering-theoretic hypotheses or elevate equations (5.2) and (5.4) to independent consistency conditions. In the latter formulation the subsequent results are conditional algebraic theorems.

### 6.3 Lemmas 5.2 and 5.3

The conjugation argument in Lemma 5.2 is internally consistent for real external kinematics and the stated orientations.

For a line with \(n\) quanta, the relation

\[
\chi(\tau,\sigma)\sigma\tau\theta^n\kappa^{n-1}
=
-\overline{\chi(\sigma,\tau)\theta^n\kappa^{n-1}}
\]

does force \(\theta\) and \(\kappa\) to be imaginary under the assumed common-factor ansatz and nonvanishing examples.

The algebraic relation in Lemma 5.3 is correct once the spectator and permutation conventions are accepted.

However, the argument already assumes that exchanging two identical entries acts by a scalar character satisfying \(\xi^2=1\). It also prescribes how these ordered lists compose with the pair creation and annihilation processes.

These are meaningful assumptions about the state space. They need a more explicit place in the list of premises.

### 6.4 P0 — Explicit counterexample to Lemma 5.4(b)

Lemma 5.4(b) asserts that for a single exchange carrying nonzero null momentum, precisely one of \(b,c\) vanishes.

Choose

\[
l_1=e_0,\qquad l_2=e_1,\qquad
\tilde n_1=\tilde n_2=e_0,
\]

and

\[
A=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
\]

The exchange equations determine

\[
n_1=(2,1)^T,\qquad n_2=(1,1)^T,
\]

\[
\tilde l_1=3e_0,\qquad \tilde l_2=2e_0.
\]

Every entry is nonzero. The transfer is

\[
K=n_1\otimes\tilde n_1-l_1\otimes\tilde l_1
=
\begin{pmatrix}-1&0\\1&0\end{pmatrix}.
\]

Thus

\[
K\ne0,\qquad \det K=0,
\]

while

\[
b=c=1.
\]

Both accounts have exactly one meeting, as allowed by the lemma.

The proof uses

\[
\det K=bc\,
\langle l_1,l_2\rangle
\langle\tilde n_1,\tilde n_2\rangle.
\]

Its inference silently divides by the last two area factors. In this counterexample the second area vanishes.

The failure is not confined to abstract complex coordinates. Collinear standing configurations also allow nonzero null transfers with \(bc\ne0\).

**Required correction.** Add

\[
\langle l_1,l_2\rangle
\langle\tilde n_1,\tilde n_2\rangle\ne0,
\]

or an appropriate stronger condition such as nonzero \(s\). Then explain separately what occurs on the exceptional branches.

The generic application in Theorem 6.2 already fixes \(s\ne0\), so this correction need not invalidate that application.

Lemma 5.4(a), including the negative sign in the physical-polarization decomposition, remains valid. Its longitudinal cancellation is a Ward identity and follows from the reference-spinor independence proved earlier.

### 6.5 Theorem 5.5 — Constants and statistics

Given the two local cutting conditions and the stated factorization ansatz, I obtain the manuscript's algebraic conclusions:

\[
\kappa=i,\qquad
\theta_a=ig_a,\qquad
\eta_{ab}=ig_ag_b.
\]

Likewise,

\[
\chi(-,+)=-\overline{\chi(+,-)}
\]

together with the intermediate-debt relation gives

\[
-\xi|\chi(+,-)|^2=1.
\]

For \(\xi^2=1\), this requires \(\xi=-1\).

The two-Compton construction is particularly useful because it accesses a genuine real null intermediate photon with nonzero amplitudes, avoiding the vanishing of isolated real massless three-point amplitudes.

The theorem's algebra is persuasive. Its interpretation currently extends too far.

The proof assumes a universal normalization structure, common coefficients for specified kinds of acts, scalar exchange characters, compatible spectator composition and the prescribed side of the propagator boundary value. Some of these choices can be altered by rephasing external states.

The conclusions should be described as consistency of the coupling and statistics conventions within this framework. A full derivation of the spin-statistics theorem would require substantially more structure.

Feynman's original connection between probability consistency, pair creation and electron statistics is appropriately relevant. See [*The Theory of Positrons*](https://doi.org/10.1103/PhysRev.76.749).

### 6.6 Corollary 5.6

The common-sign conclusion from the products \(g_ag_b\) requires enough independent nonzero couplings. The proof mentions three or more accounts. This restriction belongs in the statement.

For two distinct species with only their mutual product specified, the separate magnitudes remain undetermined by that product.

### 6.7 Proposition 5.7 — Once per unit

The distributional argument is sound under the assumed isolated-pole setup. Indeed,

\[
(x+i0)^{-k}-(x-i0)^{-k}
=
-\frac{2\pi i(-1)^{k-1}}{(k-1)!}\delta^{(k-1)}(x),
\]

so multiplication by \(x^{k-1}\) yields

\[
-2\pi i\,\delta(x)
\]

for every positive integer \(k\).

The corresponding intermediate-state contribution vanishes after multiplication by \(x^{k-1}\) for \(k>1\).

The argument therefore excludes higher **positive integral equal counts** within the specified family. It does not classify all possible representations, phase laws, spin assignments or nonlocal modifications of the amplitudes.

Its physical conclusion inherits the qualification concerning the derivation of the cutting identity.

### 6.8 Powers of \(2\pi\)

Proposition 5.8 has consistent counting:

\[
-2(2N+R)+4-4(E-N+1)=-2(2E+R).
\]

The resulting normalization is

\[
g_a=\frac{\sqrt2\,eQ_a}{(2\pi)^2},
\qquad
g^2=\frac{\alpha}{2\pi^3}.
\]

My numerical evaluation agrees with the reported values.

The sign of the exchange amplitude agrees with the conventional QED current-current amplitude. The language about repulsion should make clear that the physical interpretation additionally employs the conventional scattering-amplitude and long-range-interaction dictionary.

---

## 7. Second order and Appendix B

### 7.1 Theorem 5.9 — Taking back

I checked both decompositions of the repeated self-interaction, including the shifted totals

\[
P'_2=P_2-x_1l\otimes\tilde k,\qquad
P'_1=P_1-x_2l\otimes\tilde k.
\]

The central partial-fraction cancellation is correct:

\[
\frac1{\det P_1\det P'_2}
+
\frac1{\det P_2\det P'_1}
=
\frac1{\det P_1\det P_2}.
\]

The relative signs of the three resulting terms agree with direct contraction.

The first term reproduces the stated vertex-integrand numerator. The reduction of the two remaining terms to a constant times the exchange follows from Lorentz covariance of a convergent isolated one-vector integral.

One qualification is essential. The regulator for each such isolated term must depend only on the single external null momentum occurring in that integral, together with universal parameters. Lorentz covariance by itself permits dependence on other external invariants.

The Pauli–Villars-style example should specify the contour or distributional definition of its integral. Power counting alone does not establish convergence as an ordinary real integral over Minkowski space.

### 7.2 Theorem 5.10 — Closed-book contribution

The two orderings of the closed book have opposite contributions from the artificial rank-one subtraction. Their cancellation is correct.

I verified the azimuthal average and the cancellation of the term odd in the credit/debt sign. With

\[
U=\frac{2E}{Q},
\]

the remaining integral is

\[
S(U)=\frac{\pi^2}{4}\int_0^U
\left[
2v-(v^2+1)\ln\left|\frac{v+1}{v-1}\right|
\right]\,dv.
\]

Its antiderivative agrees with the manuscript.

For large \(U\),

\[
S(U)=-\frac{\pi^2}{3}\ln U^2-\frac{5\pi^2}{9}
+O(U^{-2}).
\]

The manuscript's slightly weaker stated remainder is adequate.

The apparent singularity of the closed expression at \(U=1\) is removable after integration:

\[
S(1)=\frac{\pi^2}{6}(1-4\ln2)
\approx-2.915791576.
\]

This is worth including since the corresponding implementation currently raises an exception.

### 7.3 Theorem 5.11 — Regulator dependence

The finite-part calculation of the logarithmic coefficient checks.

For \(x=c\omega(c)\), the relevant coefficient is the finite part of

\[
\int_{-1}^{1}\frac{1+c^2}{c^4}\,dc.
\]

The antiderivative

\[
-\frac1{3c^3}-\frac1c
\]

gives \(-8/3\) after removing the divergent terms with the prescribed symmetric exclusion in \(x\).

The logarithmic coefficient is therefore independent of the smooth positive angular cutoff within the specified class.

For timelike transfer, I obtain the additional imaginary part

\[
-\frac{i\pi^3}{3}g_a^2.
\]

The sign is consistent with the upper-edge prescription for \(\ln(-D)\).

The proof would benefit from a precise definition of the two-dimensional principal value and a short justification of differentiating the parameter-dependent excluded integral.

### 7.4 P1 — Scope of the subtraction prescription

The manuscript correctly finds that, under the chosen common energy cutoff, the finite terms differ between spacelike and timelike exchange:

\[
C_{\mathrm{space}}=-\frac{5\pi^2}{9},
\qquad C_{\mathrm{time}}=0.
\]

This is a significant obstruction.

The calculation uses:

- A selected sign for a closed charged book.
- A selected weighting of positive- and negative-energy entries.
- A prescribed principal value or boundary value depending on the channel.
- A frame-dependent energy cut defined from the external record.
- Removal of a contribution that would generate a double pole.
- Separate treatment of finite constants across channels.

The manuscript acknowledges that one strength cannot absorb both constants. I agree with that assessment.

The Laurent singularity argument of Theorem 5.1 concerns an isolated propagating entry. It does not, on its own, supply a gauge-preserving renormalization theorem for loop corrections. Removing the quadratic term is an additional subtraction rule.

The result should be described as recovery of the universal logarithmic coefficient under S1–S7.

### 7.5 Lemma B.1 and Theorem 5.12 — Dispersion argument

The phase and frame argument of Lemma B.1 is valid provided the claimed linearity means genuine bilinearity with coefficients depending only on the remaining external data. This qualification should appear explicitly.

The two-body phase-space normalization

\[
\frac{\pi^2}{2}\,d\Omega
\]

and its integrated value \(2\pi^3\) are correct.

The angular average over a third charged pair gives \(1/3\) of the exchange tensor. The cut of the repeated exchange inside one pair gives

\[
b(x)=
(1+x)^2\ln\frac{1+x}{x}-\frac32-x.
\]

I obtain the same discontinuities as the paper:

\[
f-\bar f=-\frac{2i\pi^3}{3},
\qquad
h-\bar h=2i\pi^3 b(\lambda^2/D).
\]

The logarithm

\[
f(D)=\frac{\pi^2}{3}\ln\frac{-D}{\mu^2}
\]

has precisely the required jump on the stated branch. The Morera and Liouville uniqueness argument works if the growth bounds are uniform in the punctured domain and the required continuous boundary limits exist.

The assumptions of a single analytic function, a prescribed cut and the bounds at zero and infinity carry substantial physical content. They should remain explicit.

The identification of the integrated result of Theorem 5.9 with the dispersively reconstructed \(h\) is left open by the paper. I confirm that it is not established here.

### 7.6 Running coupling

For a single account,

\[
\frac{\pi^2}{3}g_a^2
=\frac{\alpha Q_a^2}{6\pi}.
\]

For the two chiral accounts of one Dirac electron, this gives

\[
\frac{\Delta g^2}{g^2}
=
\frac{\alpha}{3\pi}
\ln\frac{Q^2}{Q_0^2}.
\]

The coefficient and the distinction between the growth of \(g\) and \(g^2\) are correct.

The logarithmic contribution is the established one-loop QED result. Its physical extraction from a complete infrared-safe observable remains outside this manuscript.

### 7.7 Anomaly condition

The cubic condition

\[
\sum_a g_a^3=0
\]

is the appropriate pure Abelian gauge-anomaly cancellation condition for the specified left-handed description. A vectorlike Dirac electron satisfies it.

The paper correctly imports this condition and does not claim a derivation.

The phrase “third order” should be tied to the order of the particular scattering process. The anomalous three-current triangle is already a one-loop object with three gauge couplings.

---

## 8. Section 6 — The second derivation

### 8.1 Theorem 6.1

The little-group exponents are correct:

\[
x^{m+2}z^m y^{-m-1}.
\]

The other branch has inverse behavior in the simultaneous collinear limit. The finiteness assumption selects the first branch.

This is a conventional on-shell three-point classification specialized to the manuscript's weights. Its correspondence with Benincasa and Cachazo is accurate.

### 8.2 P1 — D3 must be formulated in a specified normalization

The theorem studies an amplitude transforming under complex rescalings of external spinors. Consequently, decay of the amplitude as \(J\) tends to infinity is not an invariant statement without a normalization prescription.

Indeed, use the canonical matrix already introduced in the proof,

\[
A(J)=
\begin{pmatrix}
1&1\\
1&1+2/J
\end{pmatrix}.
\]

Then

\[
bc=1,\qquad\det A=\frac2J.
\]

Take \(l_1=e_0,l_2=e_1\), together with

\[
\tilde n_1=e_0,\qquad
\tilde n_2=\frac{sJ}{2}e_1.
\]

The exchange equations define the remaining entries, and the invariant \(s\ne0\) remains fixed.

The proposed answer now reads

\[
W=g_1g_2(-s)^m,
\]

which remains constant as \(|J|\to\infty\).

The manuscript's proof changes to units with \(|\det A|=1\) before applying D3. That restriction resolves the problem, but it is absent from the original demand.

**Required correction.** Formulate D3 directly in terms of a normalized quantity, for example

\[
\frac{G(J,s)}J\longrightarrow0,
\qquad G=Wbc,
\]

at fixed \(s\) and fixed additional invariants. State explicitly that the limit is required in every complex direction.

With this correction, the Liouville argument and the solution

\[
W=\frac{g_1g_2(-s)^m}{bc}
\]

are valid in the regular nonzero-\(s\) sector.

### 8.3 Physical content of the no-scale corollary

Corollary 6.3 follows within the family of counts \(2m+2\) and under the analyticity, pole-factorization and large-cost assumptions.

The proof does not establish that all conceivable interactions without an energy scale must have a spin-one mediator. The conclusion belongs to the specified ansatz.

### 8.4 The spin-two comparison

The relative angular correction \(1+3J/8\) is supported by the stress-tensor calculation in the companion code after removal of the common sign.

At a right angle the factors are \(5/8\) and \(7/4\).

The manuscript appropriately limits its claim concerning gravity. The comparison should explicitly state the common sign and the stress-tensor normalization used in making it.

### 8.5 Theorem 6.4 and Corollary 6.5

The uniqueness proof follows directly from the detailed partial-record factorization assumption.

For every stretch,

\[
\mathcal A(z)=H(z)+
\sum_F
\frac{\kappa\mathcal A_F}{r(P_F)(x_F-z)}.
\]

The sum decays at infinity, the imposed boundary condition forces \(H=0\), and induction fixes the answer.

This is correct.

Its converse requires a consistent choice of intermediate spinor representatives or invariant cancellation of their units. The statement that the result is completely independent of the leaf weights should retain that condition.

The normalization \(\kappa^{\mathcal N}\) must also be retained when identifying this answer with the first road. The standard QED normalization requires the compatible strength and phase choices established separately.

The second route is a reconstruction theorem under strong analyticity and factorization assumptions. The manuscript's detailed D2 already contains much of the propagator and sewing information.

---

## 9. Appendix A — Reconstruction of the phase

I find the phase argument correct, subject to the stated additional assumptions.

The character argument first yields

\[
\rho(h)=|h|\upsilon(h/|h|).
\]

The prescribed two-history cancellation then imposes a translation limit on \(\rho\). The inverse-function argument is legitimate because the real derivative of the indicated map at zero is multiplication by two.

The real-axis limit excludes \(\upsilon(-1)=1\), and the subsequent comparison between a general upper-half-plane direction and the imaginary axis forces

\[
\upsilon(e)=e
\quad\text{or}\quad
\upsilon(e)=\bar e.
\]

This successfully rules out discontinuous multiplicative characters without initially assuming their continuity.

The result has an important interpretive limitation. The assumption that every history is transformed by the same multiplicative map \(\rho\) is strong. The proof reconstructs the phase within that class.

I consider this appendix a useful independent contribution and recommend retaining it.

---

# Part II. Literature and originality

## 10. Established results and attribution

The paper is generally commendable in identifying known physics. Several distinctions should nevertheless be improved.

### 10.1 On-shell reconstruction

The attribution of three-point amplitudes and complex momentum factorization is substantially correct. The relevant primary sources include:

- [Benincasa and Cachazo, *Consistency Conditions on the S-Matrix of Massless Particles*](https://arxiv.org/abs/0705.4305).
- [Britto, Cachazo and Feng, *New Recursion Relations for Tree Amplitudes of Gluons*](https://arxiv.org/abs/hep-th/0412308).
- [Britto, Cachazo, Feng and Witten, *Direct Proof of Tree-Level Recursion Relation*](https://arxiv.org/abs/hep-th/0501052).

There is an important missing attribution concerning the improved large-complex-momentum behavior of QED amplitudes.

The cited Badger–Henn paper explicitly credits the earlier work of [Badger, Bjerrum-Bohr and Vanhove, *Simplicity in the Structure of QED and Gravity Amplitudes*](https://arxiv.org/abs/0811.3405), especially Sections 3.3.1–3.3.3, for the improved scaling under shifts of the charged pair.

The manuscript should cite that source alongside [Badger and Henn](https://arxiv.org/abs/1005.4939).

The extension in Theorem 4.6 to arbitrary external matrices is worth distinguishing from the special case of physical on-shell photon polarizations.

### 10.2 Light of one hand

I verified the cited recent result of [Bartsch, Kampf and Podivín](https://arxiv.org/abs/2505.16639).

Their equations (2.25)–(2.28) contain the corresponding multi-fermion MHV structure, including distinct charges in the eikonal factors. They also explain its relation to earlier QCD results.

This supports the manuscript's decision to identify its closed formula as known.

The equal-charge four-fermion result also has a precursor in the amplitudes collected by [Mangano and Parke](https://arxiv.org/abs/hep-th/0509223). The one-pair formula goes back to Kleiss and Stirling.

### 10.3 Transfer matrices

The appearance of \(\mathrm U(1,1)\), the hyperbolic parameter and Lorentz-group structure in lossless transmission is established mathematics.

The manuscript's citation to [Monzón and Sánchez-Soto](https://www.sciencedirect.com/science/article/abs/pii/S0030401899000656) is appropriate. A useful additional reference is [*The Transfer Matrix: A Geometrical Perspective*](https://arxiv.org/abs/1205.1318).

The manuscript's contribution here is the application of this construction to the signed spinor ledger and the associated cost interpretation.

### 10.4 P1 — Missing directly related ledger antecedent

A particularly relevant omission is the published article by Pardo-Guerra, Thapa, Simons and Washburn, [*Coherent Comparison as Information Cost: Axiomatic Foundations for Discrete Ledger Dynamics*](https://doi.org/10.3390/foundations6020017).

It contains both the reciprocal comparison function

\[
\frac12(x+x^{-1})-1
\]

and a framework of balanced double-entry updates on a graph.

That article does not establish the scattering-amplitude results under review. It is nevertheless a direct antecedent of the manuscript's conceptual framework and price function.

It should be cited and its relationship to the present work explained. The distinction between the earlier reciprocal cost and the current signed cost \(J\) is especially important.

The older economic analogy associated with Braun is correctly relevant as well. See [Braun's original paper](https://www.biosystems.physik.lmu.de/paperpdfs/money_momentum_p_a.pdf).

### 10.5 Grassmannians and alternative residue representations

The manuscript cites positive-Grassmannian work, but the comparison presently remains superficial.

The paired spinor shift, momentum-preserving bridge and appearance of different residue decompositions deserve a more detailed comparison with:

- [Arkani-Hamed et al., *Scattering Amplitudes and the Positive Grassmannian*](https://arxiv.org/abs/1212.5605).
- [*From Twistor String Theory to Recursion Relations*](https://arxiv.org/abs/0909.0229).

The global-residue method for establishing equivalence between different amplitude representations has extensive prior history.

I did not locate an earlier publication containing precisely Proposition 4.10's three-meeting constraint curve and its four particular histories. The originality claim should concern that concrete construction.

### 10.6 Vacuum polarization and dispersion relations

The manuscript appropriately acknowledges earlier spectral and cutting approaches.

[Källén's 1952 paper](https://inspirehep.net/files/07f7e35dd5f55a719980271e0b00e65e) develops spectral expressions for renormalization constants. [Kniehl's dispersion-relation treatment](https://arxiv.org/abs/hep-ph/9607255) directly discusses the absorptive part and one-subtraction construction for vacuum polarization and a vertex correction. [Caron-Huot and Wilhelm](https://arxiv.org/abs/1607.06448) provide a closely related modern perspective on obtaining renormalization-group information from scattering data.

The manuscript's contribution is the particular normalization and reconstruction using its account variables. The logarithmic coefficient itself has no novelty.

### 10.7 Static susceptibility formula

I specifically checked the unusual attribution to [Thakur, Sadhukhan and Agarwal, equation (33)](https://arxiv.org/pdf/1706.09201).

Upon substituting \(U=2k_F/q\), their logarithmic and polynomial terms reproduce the stated expression involving \(S(U)\), including its normalization.

This attribution is correct and important. It also establishes that the closed-form function obtained from the prescribed cutoff has a known mathematical antecedent.

### 10.8 Overall originality assessment

The strongest plausible original contributions are:

1. The functional-equation construction of Theorem 3.1.
2. The particular interpretation of the charged-line shift and its reconstruction for arbitrary fields.
3. The product representation of fixed-momentum web integrands in terms of the proposed acts.
4. The three-meeting rational curve and residue decomposition.
5. The phase characterization of Appendix A.

I found no earlier derivation of these exact results as a package from permanent ledger premises. A literature search cannot establish universal priority.

The manuscript's difficulty at a flagship journal is that many of its physical conclusions become familiar once the spinor variables, little-group representation, propagator weights and analyticity assumptions are recognized.

The revised paper should explain which new mathematical mechanism provides insight or computational leverage beyond the known amplitude machinery. A general result for the alternative histories discussed after Proposition 4.10 could materially strengthen the case.

---

# Part III. Numerical and experimental claims

## 11. Independent numerical checks

The central numerical claims are supported.

| Quantity | Independently checked value | Assessment |
|---|---:|---|
| Boost, one-ninth crossing | \(J=1/4\) | Correct |
| Corresponding rapidity | \(\ln2\) | Correct |
| Deflection | \(38.9424^\circ\) | Correct |
| Equal-hand Møller rate at \(90^\circ\), in \(g^4\) | \(16\) | Correct |
| Opposite-hand rate | \(2\) | Correct |
| Polarized asymmetry | \(-7/9\) | Correct |
| No-front asymmetry | \(-1/3\) | Correct |
| Smallest loop | \(3/32\) | Correct |
| Smallest loop with unsigned determinants | \(-17/96\) | Correct |
| Lit loop, agreeing orders | \(-3257/30184\) | Correct |
| Lit loop, crossed orders | \(569/7546\) | Correct |
| Lit loop total | \(-981/30184\) | Correct |
| Three partners, all orders | \(-251/13440\) | Correct |
| Unit-charge \(g\) | \(0.01084782968\) | Correct |
| Unit-charge \(g^2\) | \(0.000117675409\) | Correct |
| Electron logarithmic coefficient | \(0.0007743\) | Correct |
| One massless electron, OPAL interval | \(0.000936895108\) | Correct |
| Three massive leptons, OPAL interval | \(0.002020417658\) | Correct |
| Spacelike finite term | \(-5.483113556\) | Correct |
| Finite-term gap divided by logarithmic coefficient | \(5/3\) | Correct |

I also independently integrated the massive-lepton vacuum-polarization difference using the Feynman-parameter representation. Its value agrees with the companion calculation.

## 12. Experimental comparisons

### 12.1 Polarimetry

The values

\[
86.00\pm0.67\%,\qquad87.44\pm0.88\%
\]

are correctly transcribed from Table 3 of [Magee et al.](https://arxiv.org/pdf/1610.06083), at \(4.5\,\mu\mathrm A\).

Under the stated independence and calibration assumptions, I obtain

\[
\frac79\frac{86.00}{87.44}
=0.764968995,
\]

with propagated uncertainty

\[
0.009735863.
\]

The difference from \(7/9\) is approximately \(1.316\) standard errors.

The inferred ratio of chances is

\[
R=\frac{1+A}{2(1-A)}
=3.75476\pm0.17625,
\]

where \(A\) denotes the assumed positive magnitude of the asymmetry.

The conventional analyzing power is independently documented in [Hauger et al.](https://arxiv.org/abs/nucl-ex/9910013).

These calculations are arithmetically correct. Their evidential status is limited because the Møller polarimeter's calibration already incorporates the conventional analyzing power. The manuscript states much of this clearly. That caution should also accompany the strongest comparative claims in the README.

### 12.2 OPAL running coupling

The original [OPAL measurement](https://arxiv.org/pdf/hep-ex/0505072) reports

\[
\Delta\alpha(-6.07)-\Delta\alpha(-1.81)
=(440\pm58\pm43\pm30)\times10^{-5},
\]

with the momentum arguments in \(\mathrm{GeV}^2\).

The quadrature uncertainty is

\[
0.0007818568,
\]

correctly rounded to \(0.0008\). The Standard Model comparison \(0.00460\) is also correct.

The measured quantity includes hadronic contributions and mass effects. Consequently, this comparison supplies context for the QED coefficient but cannot independently validate the ledger's second-order prescriptions.

### 12.3 LEP, JADE and E158

The following quoted numbers are supported by their sources:

- The global two-photon ratio \(0.982\pm0.010\), excluding the additional theoretical uncertainty, appears in [the 2006 preliminary LEP combination](https://arxiv.org/pdf/hep-ex/0612034), Table 2.1. The manuscript should identify its preliminary status and discuss the [later final combination](https://arxiv.org/abs/1302.3415).
- The JADE forward-backward asymmetry of \(-(11.8\pm3.8)\%\) at \(33.5\) GeV is correct. See [the original publication](https://doi.org/10.1016/0370-2693(82)91160-1).
- The E158 parity asymmetry of \(-131\pm14\pm10\) parts per billion is correct. See [Anthony et al.](https://arxiv.org/pdf/hep-ex/0504049).

The statements that the pure vectorlike first-order electromagnetic predictions for the latter parity-sensitive effects vanish are appropriate.

### 12.4 P2 — BABAR qualification

The manuscript says that the initial-state/final-state radiation interference is observed and agrees with the textbook.

The [BABAR paper, Section VIII](https://arxiv.org/pdf/1508.04008) reports overall consistency while also identifying a localized discrepancy of approximately \(0.03\) in the charge-asymmetry slope around \(3\) GeV, unexplained by the systematic effects considered.

The manuscript should acknowledge this qualification. It does not undermine the existence or charge-odd character of the interference.

### 12.5 Fundamental constants and masses

The stated inverse fine-structure constant is consistent with [CODATA 2022](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf).

The electron mass used in the program, \(0.51099895069\) MeV, also matches that CODATA compilation. The [PDG 2024 lepton summary](https://pdg.lbl.gov/2024/tables/rpp2024-sum-leptons.pdf) gives \(0.51099895000\) MeV, along with the muon and tau masses used by the program.

The electron-mass source in the fixture should be made more precise. This discrepancy has no significant effect on the displayed running-coupling calculation.

---

# Part IV. Engineering and reproducibility

## 13. Reproduction environment and procedure

I performed the requested reproduction using a fresh directory under `/tmp/ref_weblaw_*`, with temporary-file environment variables directed into that directory and Python bytecode generation disabled.

The environment was Python 3.14.6 on Darwin arm64.

I executed the equivalent of:

```sh
(cd companion_code && shasum -a 256 -c SHA256SUMS)

python3 companion_code/reproduce.py --from-scratch \
    /tmp/ref_weblaw_wumLPWD3/run

python3 -B -m unittest discover \
    -s companion_code/tests -p 'test_*.py'
```

I also rebuilt the manuscript and regenerated its publication figures from a temporary copy, keeping the supplied directories untouched.

### Results

| Check | Result |
|---|---|
| Package checksum manifest | **21/21 passed** |
| First fixture generation | **265 passed, 0 failed** |
| Second fixture generation | **265 passed, 0 failed** |
| Byte comparison of regenerated core outputs | **3/3 identical** |
| Published numerical fixtures | **2,522 numerical entries agreed** |
| Calculated entries | 2,464 |
| Model inputs | 58 |
| Randomized displayed-formula tests | **44 passed** |
| Manuscript corruption tests | **54 passed** |
| Program and wrong-rule tests | **49 passed** |
| Reproduction refusal tests | **12 passed** |
| Separate unittest discovery | **159 passed** |
| Marked manuscript numbers | **247 agreed** |
| Distinct numerical keys | **210 agreed** |
| Numerically checked tables | **11 agreed** |
| Generated CSV tables | 29 |
| Companion SVG figures | 6 |
| Regenerated publication PDF figures | 7 |
| Manuscript rebuild | **65 pages, successful** |
| Extracted PDF text comparison | **Identical** |
| Rendered page comparison at 98 dpi | **65/65 identical** |
| Final package checksum verification | **21/21 passed** |

The complete automated reproduction reported success in approximately 17 seconds. The separate unittest invocation completed in approximately 13.5 seconds.

The package is exceptionally reproducible for a mathematical-physics submission.

## 14. Independence of the numerical comparison

I inspected the relevant source files, particularly:

- `weblaw_engine.py`
- `dirac_reference.py`
- `web_check.py`
- `build_fixtures.py`
- `check_paper.py`
- `reproduce.py`
- All four Python test modules.

The two amplitude implementations are meaningfully distinct.

The ledger side constructs binary histories, computes rank-one decompositions, evaluates front factors and acts, and multiplies the middle weights.

The Dirac side implements:

- Explicit \(4\times4\) gamma matrices.
- Four-vector reconstruction.
- Slash matrices and fermion propagators.
- Open photon indices.
- Contraction with the Minkowski metric.
- Summation over vertex orders using subset recursion.

The Dirac implementation does not call the ledger's amplitude recursion.

The comparison shares the external records, photon routing, strengths and selected phase conventions. This is appropriate, though it means errors in common input generation could affect both calculations.

The exact-fraction batch also shares the custom Gaussian-rational number type, which is a computational dependency but does not make the amplitude algorithms circular.

## 15. Reproduced numerical comparison results

I obtained the following values.

| Test | Cases | Largest observed discrepancy |
|---|---:|---:|
| Turns | 200 | \(6.34\times10^{-15}\) |
| Boosts | 200 | \(2.44\times10^{-14}\) |
| Trades | 200 | \(6.22\times10^{-14}\) |
| Polarized electron asymmetry | 100 | \(4.81\times10^{-14}\) |
| Light of one hand | 240 | \(1.38\times10^{-11}\) |
| Nonzero real-momentum webs | 933 | \(1.3671\times10^{-11}\) |
| Vanishing real-momentum webs | 67 | \(5.4837\times10^{-14}\) absolute |
| Gaussian-rational webs | 500 | Exactly zero |

For the first five rows, I additionally recomputed the errors with the diagram result as denominator, as described by the manuscript's Table 11. Some internal program checks use a different but numerically equivalent denominator or compare the two component rates separately.

All stated tolerance bounds survive this independent recomputation.

The real-momentum web batch contains the reported:

- 404 webs with loops.
- 212 webs with complex internal transfer.
- 786 webs containing debt.
- 274 webs containing pair creation or annihilation.
- 188,253 total histories.

The 500 exact webs contain 18,306 histories, including 132 webs with loops and 18 with two loops.

The smallest nonzero diagram sum in the real batch was approximately \(5.79\times10^{-8}\), while the largest nominally vanishing result was \(5.48\times10^{-14}\). The separation is sufficiently large that the \(10^{-9}\) classification threshold is harmless for this batch.

I also verified every row of the supplied `paper/figures/random_webs.csv` against regenerated output at its stated printing precision.

### Additional tests with independent seeds

I ran further batches without modifying the package.

| Additional test | Result |
|---|---|
| 1,000 real webs, seed 314159 | All within tolerance |
| Largest nonzero relative discrepancy | \(1.7574\times10^{-12}\) |
| Largest absolute discrepancy in vanishing cases | \(5.5495\times10^{-14}\) |
| 100 exact webs, seed 271828 | 100 exact agreements |
| Exact internal photon gauge changes, parameter \(3/7\) | 100 agreements |
| Replacement of external polarizations by their momenta | 136 exact Ward-identity zeros |

These tests increase confidence that the agreement is structural and extends beyond the published random seeds.

They remain finite tests of a four-dimensional algebraic identity.

## 16. Engineering findings requiring correction

### 16.1 P2 — Section 7's photon sign description

The manuscript describes a minus sign for each quantum on an account in debt.

The actual `physical_polarization()` implementation in `web_check.py` multiplies the polarization by the **quantum's own sign**:

```python
k, s = q["entry"], q["side"]
...
return tuple(s * x for x in e)
```

The owning charged account's initial sign is a separate quantity.

Published web index 8 provides a direct illustration. Both charged accounts remain in credit, but the two quanta have signs \(-1,+1\). The diagram and history sums agree:

\[
D\approx0.5501879659+7.3241744666i.
\]

Using the literal owning-account interpretation would produce an incorrect relative sign.

I found 51 nonzero webs in the published batch with all charged accounts in credit and a negative product of quantum signs.

The manuscript should use the more precise convention already explained in the source-code documentation.

### 16.2 P2 — Table 12's lower bound

The actual smallest relative discrepancy among failed wrong-rule cases is

\[
0.002676517949443195.
\]

Table 12 says that every failure misses by **at least** \(0.0027\).

This is strictly false. The displayed value is correctly rounded as a decimal approximation but is an invalid lower bound.

Replace it with “approximately \(0.0027\)” or a conservative lower bound such as \(0.0026\).

The wrong-rule agreement counts themselves are correct:

| Rule | Agreements among 933 nonzero webs |
|---|---:|
| Exchange front factor omitted | 142 |
| Exchange front factor replaced by its squared magnitude | 142 |
| Finished entry used at a passing posting | 162 |
| Wrong debt strength sign | 520 |
| Unmodified law | 933 |

### 16.3 P2 — Collinear floating-point failure

The floating-point branch of `quantum_act()` decides which area vanishes by comparing two normalized magnitudes.

If both vanish exactly, the strict comparison fails to choose the zero branch, and the function evaluates an act with a zero denominator.

I reproduced this with the balanced three-point input

\[
l=q=n=(1,0),\qquad
\tilde l=\tilde q=(1,0),\qquad
\tilde n=(2,0).
\]

The quantum is absorbed, and the balance is exact.

| Representation | Result |
|---|---|
| Integer/exact components | Zero amplitude |
| Floating-point components | `ZeroDivisionError` |

The manuscript explicitly assigns zero to the relevant collinear branch. The floating-point implementation should implement the same convention and include a regression test.

Near-collinear inputs also warrant a documented conditioning policy.

### 16.4 P2 — Instability of the cutoff expression

The implementation of `closed_book_share(U)` evaluates two quantities of order \(U^2\) whose leading terms cancel.

For sufficiently large \(U\), ordinary floating-point evaluation loses the logarithmic answer.

I compared the implementation with a 70-digit evaluation.

| \(U\) | Companion result | High-precision result |
|---:|---:|---:|
| \(10^3\) | \(-50.93432014\) | \(-50.93432018\) |
| \(10^5\) | \(-81.17254407\) | \(-81.23512678\) |
| \(10^6\) | \(-105.65290831\) | \(-96.38552943\) |
| \(10^7\) | \(-83004.59984\) | \(-111.53593207\) |

The published tests use more moderate values and remain within tolerance.

An asymptotic expansion for large \(U\), together with a stable logarithm and the removable value at \(U=1\), would resolve this problem.

### 16.5 Limits of the verification claims

The claim that every computed numerical result is reproducible is substantially supported for the marked manuscript values.

The automated manuscript checker has a narrower role than its strongest descriptions might suggest. It does not inspect:

- Every small integer or symbolic coefficient in the mathematics.
- Every unmarked numerical statement.
- The semantic interpretation of a rounded number in surrounding prose.
- Five excluded tables primarily composed of words and assumptions.
- The correctness of literature quotations or empirical interpretation.
- The validity of a theorem outside sampled domains.

The distinction matters because the automated tests passed despite the counterexample to Lemma 5.4(b) and the incorrect lower-bound wording in Table 12.

The tests should include deliberately degenerate algebraic configurations, alongside their existing generic randomized cases.

---

# Part V. Required revisions and editorial assessment

## 17. Required revisions before reconsideration

I recommend that the editor require the following.

1. **Correct the false universal statements.** Repair Lemma 5.4(b), Corollary 3.4 and every dependent reference.

2. **Specify a consistent mathematical domain.** Separate generic spinor triples, normalized real standing entries, complex on-shell entries, collinear limits and singular exchanges.

3. **Resolve the unitarity gap.** Establish the operator-to-cut implication rigorously within a suitable restricted perturbative framework, or present the cutting conditions as additional premises.

4. **List the state and normalization assumptions explicitly.** Include spectator composition, the permutation character, compatible emission and absorption coefficients, and the physical identification of a vectorlike Dirac charge.

5. **Reformulate D3 invariantly.** Make the large-cost condition independent of arbitrary complex external-unit choices.

6. **Rename the scale-free uniqueness result more precisely.** Identify the complex homogeneity hypothesis in Proposition 4.3.

7. **Clarify the second-order result.** Keep the distinction between a recovered logarithmic coefficient and a consistent renormalized extension.

8. **Update the literature discussion.** Include the earlier QED large-\(z\) work, the directly related ledger article and a substantive comparison with existing residue and on-shell graph constructions.

9. **Correct the numerical and experimental qualifications.** In particular, address the photon sign, the Table 12 lower bound and the BABAR discrepancy.

10. **Extend the companion's boundary tests.** Include the explicit counterexamples and numerical stability cases identified above.

## 18. Suggested positioning of the revised manuscript

The most defensible central claim is an algebraic reconstruction of a specified class of four-dimensional massless QED integrands from a restricted set of spinor-based local weights and a recursive rule for unrecorded intermediate entries.

The manuscript has credible evidence for that claim.

The more ambitious interpretation of permanent records as a foundational explanation of electrodynamics remains underdetermined. Spinor kinematics, helicity information, complex scaling rules, local factorization, quantum amplitude composition and intermediate-state propagator weights already supply substantial physical structure.

The author is unusually candid about many of these inputs. The revised manuscript should make their precise logical role equally clear throughout.

I would encourage concentrating the publication on the functional-equation theorem, the arbitrary-field recursion, the fixed-momentum web identity and the alternative-history residue construction. These are the parts most likely to interest a mathematical-physics readership independently of the proposed ontology.

---

# 19. Final verdict

## Theory / Claims Verdict — **REVISE**

Two explicit counterexamples invalidate statements as written. The mathematical domain, physical unitarity argument, complex scale covariance, large-cost normalization and originality assessment require substantial revision.

I found no counterexample to the central fixed-momentum web identity on its regular domain. The paper contains enough credible mathematics to merit reconsideration after the necessary corrections.

## Engineering / Reproducibility Verdict — **PASS**

The supplied package passes its integrity checks, reproduces its published numerical fixtures from scratch, passes independent unittest discovery, reproduces the publication figures and manuscript, and agrees with additional independently seeded numerical and exact-arithmetic tests.

The identified boundary and numerical-stability defects should be corrected, but they do not overturn reproduction of the published results.

**Review integrity.** No files in `paper/` or `companion_code/` were modified. All temporary calculations, additional test programs, regenerated figures and manuscript builds were confined to the fresh review directory, which was removed after verification.