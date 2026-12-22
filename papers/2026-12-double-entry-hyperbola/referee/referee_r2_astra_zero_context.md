# Anonymous referee report

## *The Double-Entry Hyperbola — Exchange Cost and Perspective Skew in Kinematics, Scattering, and Clocks*

**Manuscript dated 22 December 2026**

| Assessment | Verdict |
|---|---|
| **Theory / Claims Verdict** | **REJECT** |
| **Engineering / Reproducibility Verdict** | **PASS** |
| P0 — Stop-ship mathematical or factual errors | None identified in the principal theorems |
| P1 — Serious gaps, overclaims or attribution deficiencies | Four findings |
| P2 — Minor corrections and qualifications | Several findings |
| Suitability for a flagship mathematical physics journal | Insufficient original scientific contribution |

## 1. Executive assessment

The manuscript is mathematically much sounder than its ambitious scope might initially suggest. I have checked the principal derivations, including the complex covering space, composition of exchange matrices, Wigner rotation, helicity amplitudes, Schwarzian derivative, Schwarzschild geometry, classical entropy inequalities and noncommutative quantum extension.

**The principal displayed mathematical identities survive scrutiny.** The numerical results are reproducible to the stated precision. The companion package is unusually comprehensive for a paper of this character.

My reason for recommending rejection is primarily scientific significance. The manuscript introduces a common parametrization of several established mathematical and physical results. Its sole expressly claimed novelty, the correspondence between the Schwarzian derivative of the Joukowski cost and the four-graviton angular factor, is correct. However, it follows almost immediately from a classical Schwarzian identity and an established tree amplitude. Its uniqueness theorem is an elementary consequence of the prescribed divisor and asymptotic behavior.

The paper supplies no new scattering prediction, gravitational field equation, entropy inequality of demonstrated originality, observable, or dynamical principle. The author commendably acknowledges most of these limitations. That intellectual honesty improves the manuscript considerably, but does not establish the level of originality expected of a flagship research journal.

A substantially shorter mathematical physics exposition could be valuable. A research article at this level would need a further substantive result.

---

# Part I — Theory and claims

## 2. Severity-graded principal findings

### P0 — No fatal error identified in the principal mathematical results

I found no counterexample to the principal numbered theorems under their intended, appropriately qualified hypotheses.

In particular, the following potentially vulnerable results are correct.

- The ordered monodromy calculation in Theorem 4.1.
- Both composition formulas in Theorem 5.2.
- The Wigner rotation formula in Theorem 5.4, including its sign convention.
- The normalization and color-order assignments in Theorem 6.1.
- The factor \(8/3\) in Corollary 6.3.
- The meromorphic uniqueness argument in Theorem 6.4.
- The lapse classification in Proposition 7.4.
- The sharp classical entropy factor in Theorem 9.1.
- The logarithmic quantum relative-entropy bound in Proposition 9.2.

There are qualifications concerning physical interpretation, singular limits and the companion implementation, detailed below.

### P1.1 — The originality and significance of the Schwarzian correspondence are insufficient

**Locations:** Abstract, introduction item 4, Sections 6.2–6.4.

This is the principal issue determining my publication recommendation.

Introduce the classical Koebe function

\[
k(z)=\frac{z}{(1-z)^2}.
\]

The manuscript's cost satisfies

\[
J(z)=\frac{1}{2k(z)}.
\]

Consequently, Möbius invariance of the Schwarzian gives immediately

\[
\{J,z\}=\{k,z\}
       =-\frac{6}{(1-z^2)^2}.
\]

The last expression is a classical and explicitly documented example in the theory of univalent functions. See [Chuaqui and Osgood, *Sharp Distortion Theorems Associated with the Schwarzian Derivative* (1993)](https://doi.org/10.1112/jlms/s2-48.2.289).

Moreover,

\[
\frac{4}{W^2}
=\frac{16z^2}{(z^2-1)^2}
=16k(z^2).
\]

Thus the mathematical content of the proposed correspondence can be compressed to

\[
z^2\{k,z\}=-6k(z^2).
\]

The other input is the long-established four-graviton amplitude. For example, equations (2.6)–(2.8) of [Blas, Martín Camalich and Oller](https://arxiv.org/pdf/2010.12459) explicitly give the relevant helicity amplitudes with the same normalization after accounting for the convention for \(\kappa\).

There is also significant adjacent literature that the manuscript should discuss.

- [Haldar, Sinha and Zahed, *Quantum field theory and the Bieberbach conjecture*](https://arxiv.org/abs/2103.12108) apply univalent-function theory, Koebe functions and Schwarzian derivatives to scattering amplitudes. Appendix E contains the same rational Schwarzian factor in a different amplitude problem.
- [Cui, Gao, Rugh and Tan, *Rational maps as Schwarzian primitives*](https://arxiv.org/abs/1511.04246) provide the broader mathematical setting for Schwarzian derivatives with prescribed critical points.
- Equation (11) of [Calabrese and Cardy](https://arxiv.org/pdf/hep-th/0405152) gives the classical two-branch-point Schwarzian structure in conformal field theory.

My targeted literature search did not establish that another author had previously printed precisely the manuscript's equation (6.8) in its particular gravitational interpretation. Absolute priority cannot be established by a negative literature search.

I therefore consider the narrow wording “believed new” defensible, subject to a fuller literature discussion. The more serious problem is the mathematical depth of the observation.

Indeed, Theorem 6.4(c) can be proved directly without introducing a quadratic differential. Its hypotheses give

\[
F(J)=P(J)+\frac{a}{J}+\frac{b}{J+2}.
\]

The prescribed fall-off forces \(P=0\) and \(a+b=0\). Therefore

\[
F(J)=\frac{2a}{J(J+2)}=\frac{2a}{W^2}.
\]

The Schwarzian formulation is a pleasing geometric restatement of this fact. It supplies no additional scattering constraint.

The manuscript itself points out that the same angular dependence occurs in one color ordering of Yang–Mills theory and in massless electron scattering. This observation substantially weakens any interpretation specific to gravity.

**Required action:** Discuss the Koebe identity explicitly, engage the existing scattering and univalent-function literature, and confine the priority claim to the particular juxtaposition of two established formulas. A flagship submission needs a further consequence of the correspondence that carries independent mathematical or physical content.

### P1.2 — The horizon interpretation conflates several distinct entropy statements

**Locations:** Section 9.2, especially lines 969–977 and 1008 of `main.tex`.

The finite-dimensional inequalities are correct. The explanation of their possible application to horizons is materially less secure.

For an appropriate reference state, the relative-entropy identity has the form

\[
S(\rho\Vert\sigma)
=\Delta\langle K_\sigma\rangle-\Delta S_{\mathrm{vN}}.
\]

The generalized second law involves further geometric and quantum assumptions. In particular, the relevant argument in [Wall's proof](https://arxiv.org/pdf/1105.3445), especially equations (44)–(45), uses monotonicity of relative entropy between different horizon cuts, together with a relation between boost energy and area. [Casini's analysis](https://arxiv.org/abs/0804.2182) also makes the modular-energy subtraction essential.

The manuscript's introductory assertion that comparison with the vacuum expresses total entropy growth as a relative entropy is too general. The subsequent `[Assumed]` designation is welcome, but does not completely repair that introductory statement.

There is a second distinction concerning classical records.

Any two quantum states can be subjected to the same finite measurement. The existence of the resulting probability distributions does not imply that the original states commute.

For example,

\[
\sigma=
\begin{pmatrix}
3/4&0\\0&1/4
\end{pmatrix},
\qquad
\rho=
\begin{pmatrix}
3/4&1/10\\1/10&1/4
\end{pmatrix}
\]

are noncommuting density matrices. Measuring in the displayed basis gives identical classical probabilities, hence zero measured relative entropy, while the full quantum relative entropy is positive.

A common classical description that completely and reversibly represents the states is a substantially stronger premise. The manuscript needs to distinguish that premise from ordinary measurement.

The argument concerning vacuum modular invariance is plausible under the usual Minkowski vacuum representation assumptions. It needs an explicit standard-form implementation, uniqueness of the vacuum and appropriate spectrum assumptions. The two null translation subgroups generate time and one spatial translation directly. The remaining conclusion requires the spectrum condition or an equivalent additional argument. See the discussion of the vacuum centralizer in [Lashkari, JHEP 04 (2021) 189](https://doi.org/10.1007/JHEP04(2021)189).

Finally, the open question concerning quantum fields needs updating. Relevant recent work includes [Correa da Silva, Fröb, Lechner and Sangaletti, *Integral representations of \(f\)-divergences for general von Neumann algebras*](https://arxiv.org/abs/2607.05195), particularly Theorem 3.19, and [Hiai, Mosonyi and Tomamichel, *Hockey stick \(f\)-divergences*](https://arxiv.org/abs/2607.08760).

These developments provide a much more concrete starting point for generalizing the information-theoretic statements. They do not establish the manuscript's physical identification of excess horizon entropy.

**Required action:** Separate the classical measurement model, the exact quantum divergence, the algebraic quantum field theory extension and the geometric generalized second law. Specify exactly which equality is assumed in each setting.

### P1.3 — Imaginary momentum does not establish the existence of bound states

**Locations:** Section 3.3, Section 8, Table 2.

The arithmetic continuation

\[
E=mc^2\cos\theta,\qquad p=imc\sin\theta
\]

is correct on the complexified free mass shell.

The claim that energies in the interval \((-mc^2,mc^2)\) belong to bound states is too strong. Imaginary momentum identifies an evanescent solution of an asymptotic free equation. Existence of a normalizable bound state requires an interaction, the appropriate Hamiltonian domain and boundary conditions.

The free Dirac operator already supplies a counterexample to the unrestricted physical interpretation. Its spectral gap contains no bound-state eigenvalues.

The hydrogenic example is sound for the conventional subcritical point-Coulomb problem, with an infinitely heavy nucleus and the usual physical solution. One obtains

\[
E_{1s}=mc^2\sqrt{1-(Z\alpha)^2},
\qquad
\lambda=\frac{Z\alpha mc}{\hbar}.
\]

The asymptotic exponential follows from the continued momentum, while the selection of the actual eigenvalue comes from the Dirac–Coulomb problem.

Likewise, the negative-energy free branch only acquires its usual antiparticle interpretation with the additional structure of relativistic quantum theory.

**Required action:** Replace the classification of the entire energy gap as bound states by a statement about possible evanescent asymptotic behavior. Specify the additional assumptions of the hydrogenic example.

### P1.4 — Solar-system comparisons overstate what the numerical examples establish

**Locations:** Sections 7.3–7.4, Appendix B, companion `README.md`, and `build_fixtures.py`.

The calculated values are correct for the specified metrics and numerical inputs. The interpretation of the observational comparisons requires more care.

The value

\[
42.9799\pm0.0009
\ \text{arcseconds per century}
\]

is correctly transcribed from [Park et al. (2017)](https://doi.org/10.3847/1538-3881/aa5be2). It is an estimated gravitoelectric contribution extracted through a modeled ephemeris analysis. It is not a direct measurement of an isolated Schwarzschild orbit. The same analysis accounts for planetary perturbations, solar oblateness, frame dragging and correlations among fitted parameters.

Similarly, the light-bending and radar-delay values in the companion fixtures are constructed from reported estimates of the PPN parameter \(\gamma\). They are not independently measured values for the particular idealized grazing trajectories used in Appendix B.

The discrepancy of approximately 8,333 quoted uncertainties for the clocks-only model is numerically reproducible. Interpreting this as an actual statistical significance for rejection of the entire alternative theory is unjustified without reanalysis of the observational model and systematics.

The metric labeled “no action of the field on itself” has

\[
g_{tt}=1-2U,\qquad B^2=1+2U.
\]

Its weak-field PPN parameters are \(\beta=0,\gamma=1\). Calling this an illustrative truncation is defensible. Establishing that it represents the general physical absence of gravitational self-interaction would require a dynamical theory.

These distinctions are important because the manuscript otherwise carefully acknowledges that it is using Schwarzschild's solution as an input.

**Required action:** Present the exercise as a comparison of specified metric functions and leading PPN coefficients. Label observationally inferred quantities and model-derived equivalents explicitly.

---

## 3. Detailed mathematical audit

### 3.1. Section 2 — The complex hyperbola

**Definition 2.1 and Propositions 2.2–2.4 — Correct.**

Writing \(X=1+J\), one has

\[
X^2-W^2=1,\qquad X+W=z,\qquad X-W=z^{-1}.
\]

This establishes the claimed algebraic isomorphism between \(\mathbb C^\times\) and the affine hyperbola.

The rational function decomposition is also correct. The invariant field of the involution \(z\mapsto1/z\) is

\[
\mathbb C(z)^{\mathbb Z_2}=\mathbb C(J),
\]

and the odd part is a one-dimensional vector space over this field generated by \(W\).

The proof by symmetric Laurent polynomials is elementary and sufficient.

I independently obtain

\[
|J|=\cosh u-\cos\theta,\qquad
|J+2|=\cosh u+\cos\theta,
\]

and hence

\[
J(|z|)=\frac{|J|+|J+2|}{2}-1.
\]

Two qualifications are necessary.

- At \(z=\pm1\), the expression \(dJ/W\) is initially \(0/0\). It extends holomorphically as \(dz/z\).
- The focal ellipses and hyperbolas include degenerate limiting cases. The zero-price ellipse is the focal segment itself.

The seven examples in Table 3 are correct.

### 3.2. Section 3 — Real costs and collision channels

**Theorem 3.1 and Proposition 3.2 — Correct.**

The classification follows immediately from

\[
\operatorname{Im}J=\sinh u\sin\theta.
\]

The three ranges and their intersections are correct.

With all four momenta incoming and signature \(+---\), the Mandelstam conventions are consistent throughout.

| Physical channel | Signs of \((s,t,u)\) | Cost range |
|---|---|---|
| \(s\) | \(+,-,-\) | \(-2<J<0\) |
| \(u\) | \(-,-,+\) | \(J>0\) |
| \(t\) | \(-,+,-\) | \(J<-2\) |

The identity

\[
W^2=-\frac{4tu}{s^2}
\]

has the correct sign, including the physical \(s\)-channel where \(W\) is imaginary.

The argument excluding three energies of the same sign is valid for the stated real, nondegenerate kinematics.

All rational values in Table 5 check.

**P2:** Equation (3.4) requires a choice \(r\geq0\). Without this choice, the preceding argument yields

\[
|\sinh(r/2)|=\tan(\theta_u/2).
\]

The physical crossing discussion should also distinguish relabeling real kinematics from analytic continuation of an interacting scattering amplitude.

### 3.3. Section 4 — Monodromy and winding

**Theorem 4.1 — Correct.**

The square-root sheet returns exactly when \(n_0+n_{-2}\) is even. Following the logarithm along the lifted path gives the asserted integral, including the \(-2\zeta_*\) term for an exchanged sheet.

The order dependence is genuine. I independently continued the roots numerically along products of based loops. Let \(A\) denote a positive lap around \(0\), and \(B\) a positive lap around \(-2\), starting above the real axis on the exterior sheet.

| Word | \((n_0,n_{-2})\) | Computed \(k\) |
|---|---:|---:|
| \(AB\) | \((1,1)\) | \(-1\) |
| \(BA\) | \((1,1)\) | \(+1\) |
| \(ABA^{-1}B^{-1}\) | \((0,0)\) | \(-2\) |
| \(ABABA^{-1}B^{-1}\) | \((1,1)\) | \(-3\) |

These agree with the stated infinite-dihedral-group action.

The commutator construction and parity statement are correct.

**P2:** The integer \(k\) in the odd-parity case depends on the chosen initial logarithm. Replacing \(\zeta_*\) by \(\zeta_*+2\pi i m\) changes it by \(2m\). The integral itself is invariant.

The abstract should specify a simple circuit around the entire segment when stating the value \(\pm2\pi i\). Arbitrary loops with winding numbers \((1,1)\) can give other odd multiples, as the manuscript's own theorem demonstrates.

### 3.4. Section 5 — Composition of exchange matrices

**Lemma 5.1, Theorem 5.2 and Corollary 5.3 — Correct.**

I expanded the general product independently. The cross terms are precisely

\[
\frac{2(a_1b_1a_2c_2+c_1d_1b_2d_2)}
{\det A_1\det A_2}.
\]

The diagonal normalization in Lemma 5.1(c) works over \(\mathbb C\) when all entries are nonzero and the determinant is nonzero.

The restrictions on zero entries matter. For example, an invertible nontrivial upper triangular shear has \(J=0\), yet cannot be diagonally rescaled into the identity. The manuscript correctly retains the general formula for these cases.

The complex loop-angle formula, cancellation identity and Mach–Zehnder probability formula all have the correct coefficients and signs.

The d'Alembert classification is correct, subject to a wording correction. For the exceptional solution \(1+J=0\), it is \(J(1)=-1\) that excludes it from the normalized costs.

**P2:** Averaging uniformly over the real loop angle is an additional statistical prescription. Merely failing to know the angle does not imply its cosine has zero expectation. For general complex diagonal rescalings, the term “phase” should also be qualified.

### 3.5. Theorem 5.4, Corollary 5.5 and Appendix A.1 — Wigner rotation

**Correct, with an implementation convention issue described in Part II.**

The polar decomposition is valid. The involution used in the proof preserves products and fixes the relevant planar boosts.

With the manuscript's convention

\[
R(\omega)=\exp(-i\omega\sigma_3/2),
\]

the ordered product \(B_y(b)B_x(a)\) leaves a positive rotation angle parameter. The rest-frame sequence described in the corollary instead produces \(B_x(a)B_y(b)\), leaving \(R(-\omega)\).

The manuscript explicitly makes this distinction in the proof.

For perpendicular boosts, I obtain

\[
\tan\frac{\omega}{2}
=\tanh\frac a2\tanh\frac b2,
\]

and

\[
\tan\omega=\frac{\sinh a\sinh b}{\cosh a+\cosh b}.
\]

The hyperbolic triangle argument and Gauss–Bonnet area calculation agree.

For \(a=b=\ln4\),

\[
\tan(\omega/2)=\frac9{25},\qquad
\cos\omega=\frac{272}{353},\qquad
\sin\omega=\frac{225}{353},
\]

so that

\[
\omega=39.5977527090^\circ.
\]

The small-rapidity behavior and the limiting \(90^\circ\) angle are correct.

The attribution to Borel, Thomas, Wigner and the later geometric literature is appropriate. See also [Rhodes and Semon](https://arxiv.org/abs/gr-qc/0501070).

**P2:** When the two boosts cancel exactly, \(c=0\), the direction \(\mathbf m\) is indeterminate. This does not invalidate the existence assertion.

---

## 4. Section 6 — Scattering amplitudes and the Schwarzian

### 4.1. Theorem 6.1

**Correct.**

The color ordering is particularly easy to interchange accidentally. The manuscript gets it right.

\[
|A(1^-2^-4^+3^+)|
=\left|\frac{s}{t}\right|
=\frac2{|J|},
\]

\[
|A(1^-2^-3^+4^+)|
=\left|\frac{s}{u}\right|
=\frac2{|J+2|}.
\]

The four-point KLT relation then gives

\[
|M|=8\pi G\frac{|s|^3}{|tu|}.
\]

The manuscript's use of \(\kappa^2=8\pi G\) is consistent with the convention in which the usual \(32\pi G\) coupling appears as \((\kappa/2)^2\).

I checked the following additional consequences.

- The forward limit is \(8\pi Gs^2/|t|\).
- Changing the negative-helicity pair from \(12\) to \(13\) multiplies the gravitational magnitude by \((t/s)^4\).
- The \(14\) version gives \((u/s)^4\).
- The third gluon ordering has magnitude \(s^2/|tu|\).
- The equal-handed, massless Møller amplitude has the stated factor \(2e^2s^2/|tu|\).

The fermionic exchange sign is compatible with the constructive combination of the two denominators after the helicity spinor contractions. A reference for the underlying Møller helicity calculation would be useful, for example [Appendix B of this treatment](https://arxiv.org/pdf/1608.06551).

The paper should specify in the abstract that the amplitude formulas concern the indicated nonzero MHV configuration. Equal helicities of two named legs alone do not specify a nonvanishing four-point amplitude.

### 4.2. Proposition 6.2 and Corollary 6.3

**Correct.**

Direct differentiation yields

\[
J'=\frac{z^2-1}{2z^2},\qquad
J''=\frac1{z^3},\qquad
J'''=-\frac3{z^4}.
\]

Consequently,

\[
\{J,z\}=-\frac6{(z^2-1)^2},
\]

and

\[
z^2\{J,z\}=-\frac3{2W^2}.
\]

The logarithmic-coordinate Schwarzian and its additive constant \(-1/2\) are also correct.

In the physical \(s\)-channel,

\[
W=i\sin\theta,
\]

so that

\[
z^2\{J,z\}=\frac{3}{2\sin^2\theta}.
\]

The coefficient \(8/3\) follows exactly.

An important distinction is the sign of a rational representative. With the conventional stripped angular factor,

\[
F=\frac{s^2}{tu}=-\frac4{W^2}
  =\frac83z^2\{J,z\}.
\]

The manuscript compares magnitudes and is consequently correct. Its later choice of \(+4/W^2\) as a representative should be explicitly identified as an overall-sign choice.

### 4.3. Theorem 6.4

**Correct under the stated meromorphic hypotheses.**

A quadratic differential on the sphere that is regular at infinity must have coefficient \(O(z^{-4})\). Multiplication by \((z^2-1)^2\) therefore produces a bounded entire function. Liouville's theorem completes the argument.

The local ramification coefficient

\[
\frac{1-n^2}{2}
\]

is correct.

The rational function hypothesis is essential. An absolute value is not itself a meromorphic angular function. The theorem applies to a rational representative obtained after stripping the helicity dependence.

The alternative scattering argument using large complex momentum shifts is also defensible. A same-helicity BCFW shift can preserve \(s\) and the helicity prefactor while making \(t\) grow linearly. The required gravitational \(1/z^2\) behavior is established in [Arkani-Hamed and Kaplan](https://arxiv.org/abs/0801.2385).

As an independent check, I tested **6,610 nondegenerate rational spinor shifts**, with permutations of the legs, outside the companion implementation. The stripped angular factor, three-color-order identity and linear dependence of the shifted invariant agreed exactly.

The conclusion remains subject to P1.1 concerning significance.

### 4.4. Section 6.4 — Relation to JT gravity

The quoted thermal Schwarzian value is correct,

\[
\left\{e^{2\pi i\tau/\beta},\tau\right\}
=\frac{2\pi^2}{\beta^2}.
\]

The distinction between the scattering identity and the dynamical Schwarzian boundary action is important and is acknowledged appropriately. Relevant background is provided by [Maldacena, Stanford and Yang](https://arxiv.org/abs/1606.01857).

**P2:** Replace the effective Möbius groups by \(\mathrm{PSL}(2,\mathbb R)\) and \(\mathrm{PSL}(2,\mathbb C)\), or mention the central kernel of the stated \(\mathrm{SL}\) actions.

The assertion that every other Möbius transformation turns one physical collision into another is false if arbitrary complex Möbius maps are allowed. For example, \(J\mapsto J+i\) leaves the Schwarzian invariant and generally leaves the physical real kinematic locus.

---

## 5. Section 7 — Gravitation and clocks

### 5.1. Theorem 7.1 and Corollary 7.2

**Correct on the stated exterior sheet.**

The substitutions give

\[
R=\mu\frac{(z+1)^2}{2z}=\mu(J+2),
\]

\[
1-\frac{2\mu}{R}=\frac{J}{J+2}.
\]

The signed lapse is

\[
N=\frac{z-1}{z+1}=\tanh(u/2).
\]

For \(u>0\), this equals the positive proper-time rate. On the opposite exterior sheet it is negative with respect to a fixed global Killing-time orientation.

The distinction matters. A physical clock's elapsed proper time remains positive. It is the oriented lapse that changes sign.

At \(z=1\), the quotient \(J/W\) is understood by continuity. There is no stationary timelike observer on the horizon.

The inverse-square identity is exact:

\[
\frac{dR}{dl}=N,\qquad
c^2\frac{dN}{dl}=\frac{GM}{R^2}.
\]

The local proper acceleration of a static observer is instead

\[
a_{\rm local}=\frac{GM}{R^2N}.
\]

The manuscript's far-end force interpretation incorporates the redshift factor. The weightless-string discussion should be identified as an idealized test-system argument, especially close to a horizon. The physical limitations of such apparatus are substantial, as discussed by [Brown](https://arxiv.org/abs/1207.3342).

### 5.2. Proposition 7.3 and Appendix A.2

**Correct.**

The timelike effective potential gives

\[
\ell^2=\frac{x^2}{x-3},\qquad
\mathcal E^2=\frac{(x-2)^2}{x(x-3)},
\]

with \(x=R/\mu\).

At the circular solution,

\[
V''(x)=\frac{2(x-6)}{x^3(x-3)}.
\]

The orbital classifications follow.

| Landmark | \(R/\mu\) | \(J\) | \(N^2\) |
|---|---:|---:|---:|
| Horizon | 2 | 0 | 0 |
| Photon sphere | 3 | 1 | \(1/3\) |
| Marginally bound circular orbit | 4 | 2 | \(1/2\) |
| Marginally stable circular orbit | 6 | 4 | \(2/3\) |

The critical impact parameter \(3\sqrt3\,\mu\), ISCO energy \(\sqrt{8/9}\), and corresponding binding-energy fraction of approximately \(5.72\%\) are correct.

“Marginally bound” and “marginally stable” would be more precise descriptions of the equality cases.

### 5.3. Interior continuation

The continuation \(u=i\theta\) gives the correct Schwarzschild interior metric in the indicated coordinates.

The proper-time bound

\[
\tau\leq\frac{\pi GM}{c^3}
\]

follows by dropping the nonpositive spatial contributions. Equality corresponds to the special constant-\(t\), constant-angle trajectory associated with the bifurcation geometry. A generic infaller arriving from the exterior does not attain it.

The interpretation of the negative signed-radius branch as a positive areal-radius negative-mass Schwarzschild solution is algebraically correct away from the singularity.

The complex continuation is a coordinate construction. It does not represent a regular physical passage through the horizon in isotropic coordinates.

### 5.4. Proposition 7.4 — The lapse family and its attribution

**Correct. This section has been attributed substantially appropriately.**

For

\[
h=\psi^4\delta,\qquad
\psi=1+\frac{\mu}{2\rho},
\]

the identity

\[
\Delta_hN
=\psi^{-5}\bigl[\Delta(\psi N)-N\Delta\psi\bigr]
\]

gives the complete normalized radial harmonic family

\[
N_A=A+(1-A)\frac{z-1}{z+1}.
\]

Since the static Schwarzschild lapse satisfies the full tensor equation, linearity gives

\[
N_A\mathcal R_{ij}-\nabla_i\nabla_jN_A
=A\mathcal R_{ij}.
\]

The spatial metric is nonflat for \(\mu\neq0\), so \(A=0\) is necessary and sufficient.

I checked the primary sources directly.

- Equation (15) and the following inversion discussion of [Dadhich, Kar, Mukherjee and Visser](https://arxiv.org/pdf/gr-qc/0109069) contain the same spatial metric, the constant-plus-odd lapse and the inversion symmetry. The correspondence is \(\kappa=A,\lambda=1-A\) after normalization.
- Case II, equations (10)–(11), of [Casadio, Fabbri and Mazzacurati](https://arxiv.org/pdf/gr-qc/0111072) gives the corresponding family with a redefined mass parameter.
- The terminology of odd and even Schwarzschild lapse functions is also established in numerical relativity. See [Reimann's treatment of maximal slicing](https://arxiv.org/abs/gr-qc/0404118).

The manuscript explicitly concedes that its contribution here is a reformulation. That concession is accurate.

Two additional qualifications are needed.

1. The harmonic classification requires \(\mu>0\) for the stated black-hole setting. At \(\mu=0\), the ratio itself degenerates.
2. For \(A<0\), the harmonic function vanishes at \(z=1-2A>1\). Thus the full mathematical family does not consist exclusively of globally regular exterior clock laws.

The weak-field relation

\[
\gamma=\frac1{1-A}
\]

is correct when the dynamically inferred Newtonian mass is used. The case \(A=1\) has no ordinary Newtonian clock potential and must be excluded from this parametrization.

---

## 6. Independent solar-system recalculation

I independently reconstructed the four functions of Appendix B, using high-precision arithmetic and a quadrature implementation separate from the companion engine. I used different changes of variable for the bending and perihelion integrals and checked numerical convergence.

### 6.1. Results

| Metric | Surface redshift | Bending, arcsec | Echo, μs | Mercury, arcsec/century |
|---|---:|---:|---:|---:|
| Schwarzschild | \(2.122504823\times10^{-6}\) | 1.751193839 | 247.240430 | 42.98054837 |
| Clocks alone | \(2.122507075\times10^{-6}\) | 0.875597683 | 123.620223 | 21.49027406 |
| Nordström | \(2.122507075\times10^{-6}\) | 0 | 0 | −7.16342411 |
| Linear metric coefficients | \(2.122509328\times10^{-6}\) | 1.751194569 | 247.240446 | 57.30740010 |

**All entries of Table 11 round correctly.**

The leading perihelion formula supplies a useful independent check:

\[
\Delta\varpi_{\rm PPN}
=
\Delta\varpi_{\rm GR}
\frac{2+2\gamma-\beta}{3}.
\]

| Metric | \(\beta\) | \(\gamma\) | Relative precession |
|---|---:|---:|---:|
| Schwarzschild | 1 | 1 | 1 |
| Clocks alone | \(1/2\) | 0 | \(1/2\) |
| Nordström | \(1/2\) | −1 | \(-1/6\) |
| Linear metric coefficients | 0 | 1 | \(4/3\) |

These reproduce the reported pattern. The standard PPN expression is reviewed in [Will, *The Confrontation between General Relativity and Experiment*](https://arxiv.org/abs/1403.7377).

### 6.2. Observational inputs

I checked the principal quoted observational inputs against their literature sources.

| Quantity | Manuscript input | Finding |
|---|---:|---|
| Solar redshift | \(638\pm6\) m/s | Correctly quoted from [González Hernández et al.](https://arxiv.org/abs/2009.10558) |
| VLBI \(\gamma\) | \(0.99992\pm0.00012\) | Correctly quoted from [Lambert and Le Poncin-Lafitte](https://doi.org/10.1051/0004-6361/201016370) |
| Viking \(\gamma\) | \(1.000\pm0.002\) | Correctly quoted from [Reasenberg et al.](https://articles.adsabs.harvard.edu/pdf/1979ApJ...234L.219R) |
| Cassini \(\gamma-1\) | \((2.1\pm2.3)\times10^{-5}\) | Correctly quoted from [Bertotti, Iess and Tortora](https://doi.org/10.1038/nature01997) |
| Mercury gravitoelectric contribution | \(42.9799\pm0.0009\) arcsec/century | Correctly quoted from [Park et al.](https://doi.org/10.3847/1538-3881/aa5be2), subject to P1.4 |

The redshift calculation gives approximately \(636.31\) m/s at infinity and \(633.35\) m/s at one astronomical unit. Including Earth's own potential gives approximately \(633.10\) m/s, in agreement with the analysis of González Hernández et al.

### 6.3. Minor geometrical discrepancy in the radar calculation

The function `echo_delay()` treats the supplied Earth and Mars distances as longitudinal distances along the straight ray.

If they are heliocentric radial distances \(r_i\), the corresponding longitudinal distances are

\[
x_i=\sqrt{r_i^2-b^2}.
\]

For \(b=R_\odot\), my independent calculations give

| Endpoint convention | Schwarzschild delay |
|---|---:|
| Companion implementation | \(247.240429506\,\mu\mathrm{s}\) |
| Radial-distance interpretation | \(247.240124696\,\mu\mathrm{s}\) |

The discrepancy is approximately \(0.305\) ns and changes no printed digit. It is a P2 issue. The integration endpoints should nevertheless be stated explicitly.

The straight-ray prescription itself is appropriately disclosed.

---

## 7. Section 8 — Relativistic energy

**Theorem 8.1 — Correct.**

The longitudinal Doppler factor yields

\[
1+J=\gamma,\qquad W=\gamma v/c.
\]

The formulas for kinetic energy, momentum, proper time and invariant momentum transfer follow correctly.

All entries in Table 12 agree with independent evaluation.

The heavy-quark rationalizing variable is an appropriate analogy. The introduction of this parametrization supplies no independent derivation of special relativity.

The bound-state interpretation requires the correction described in P1.3.

**P2:** In the spacetime description of a clock striking after one unit of proper time, specify the normalization of \(ct\) and \(x\). Dimensionful coordinates require the corresponding factors of \(c\tau\).

---

## 8. Section 9 — Relative entropy and irreversibility

### 8.1. Theorem 9.1

**All five parts are correct under the stated positivity assumptions.**

The fundamental identities are

\[
pJ(p/q)=\frac{(p-q)^2}{2q},
\]

\[
pW(p/q)=\frac{p^2-q^2}{2q}.
\]

They imply

\[
\mathbb E_PJ=\mathbb E_PW
=\frac12\chi^2(P\Vert Q).
\]

For the opposite probability measure, with the same oriented ratio \(p/q\),

\[
\mathbb E_QW=-\mathbb E_QJ.
\]

The equivalence in part (c) follows from

\[
J-W=z^{-1}-1.
\]

The logarithmic sandwich is exactly the standard pair of tangent inequalities for \(\log z\). Jensen's inequality gives the sharper bound

\[
D(P\Vert Q)\leq\log(1+\chi^2(P\Vert Q)).
\]

The attribution to [Gibbs and Su, Theorem 5](https://arxiv.org/pdf/math/0209021) is correct.

The sharpness proof also checks. For the positive-support family used in the proof,

\[
P=(1-q^2,q^2),\qquad Q=(1-q,q),
\]

one obtains

\[
\mathbb E_PJ=\frac{q(1-q)}2
\]

and

\[
\frac{D}{\mathbb E_PJ}\longrightarrow2.
\]

The third-order Taylor remainder in part (e) is valid because

\[
g'''(x)=-(1+x)^{-2}.
\]

The numerical constant in equation (9.4) is correct. The independent-product identity for Pearson divergence is also correct.

### 8.2. Zero-probability histories

The manuscript explicitly uses a limiting interpretation for the last three rows of Table 13. This preserves the numerical identities involving the extended weighted contributions.

There is a subtle distinction that should be made explicit.

For

\[
P=(1,0),\qquad Q=(1-q,q),
\]

the ordinary forward-process expectation satisfies

\[
\mathbb E_P[e^{-\sigma}]=1-q,
\]

rather than one. The history of zero forward probability contributes no ordinary expectation.

The limiting expressions \(pJ\to q/2\) and \(pW\to-q/2\) are valid extensions of weighted products, but cannot be interpreted as ordinary expectations of finite random variables on the support of \(P\).

This is the familiar absolute-irreversibility issue. See [Murashita, Funo and Ueda](https://arxiv.org/abs/1401.4494).

The theorem itself avoids the problem through strict positivity. The manuscript should explicitly state that the fluctuation-theorem equivalence does not automatically extend to the zero-probability examples.

The thermodynamic identification of \(\ln(p/q)\) also requires an appropriate physical reverse process and sufficient trajectory information. Arbitrarily coarse-grained records generally retain only part of the entropy production.

### 8.3. Proposition 9.2 — Noncommuting quantum states

**Correct, including the stronger logarithmic inequality.**

Let \(H=\rho-\sigma\). In an eigenbasis of \(\sigma\),

\[
2\bar J=
\sum_{i,j}|H_{ij}|^2
\frac{\log q_i-\log q_j}{q_i-q_j},
\]

with continuous diagonal value \(1/q_i\).

This is the Bogoliubov–Kubo–Mori quadratic form. It is important to identify which quantum \(\chi^2\) divergence is being used. Several inequivalent choices occur in the literature.

The manuscript's second-derivative proof is valid. Its trace comparison follows because, for \(0<X\leq Y\),

\[
\operatorname{tr}HXH(Y-X)\geq0
\]

and similarly for the second replacement.

The logarithmic proof also checks. The Gibbs variational principle gives

\[
S(\rho\Vert\sigma)
\leq
\log\operatorname{tr}
e^{2\log\rho-\log\sigma}.
\]

Lieb's three-matrix inequality then yields

\[
\operatorname{tr}e^{2\log\rho-\log\sigma}
\leq
\int_0^\infty
\operatorname{tr}\bigl[\rho(\sigma+x)^{-1}
\rho(\sigma+x)^{-1}\bigr]\,dx
=1+2\bar J.
\]

The continuity argument for singular \(\rho\) is valid with faithful fixed \(\sigma\). The integral representation of the second derivative should technically be read as an improper integral when the endpoint state is singular.

#### Literature attribution

The principal attribution claims are correct.

| Claim | Primary literature check |
|---|---|
| BKM metric and entropy Hessian | [Lesniewski and Ruskai (1999)](https://doi.org/10.1063/1.533053) |
| \(S\leq2\bar J\) | [Gao and Rouzé, Lemma 2.2](https://arxiv.org/pdf/2102.04146) |
| Integral quantum \(f\)-divergences | [Hirche and Tomamichel (2024)](https://arxiv.org/abs/2306.12343) |
| Exact logarithmic bound | [Beigi, Hirche and Tomamichel, equation (4.47)](https://arxiv.org/pdf/2501.03799) |

In particular, equations (2.9)–(2.11) of the last reference identify precisely the quadratic form used here. Equation (4.47) states the full inequality chain in Proposition 9.2.

The manuscript correctly declines priority for this result.

#### Independent edge tests

I separately evaluated pure target states with

\[
\rho=|+\rangle\langle+|,
\qquad
\sigma=\operatorname{diag}(q,1-q).
\]

| \(q\) | \(S\) | \(\ln(1+2\bar J)\) | \(\bar J\) |
|---:|---:|---:|---:|
| 0.5 | 0.693147 | 0.693147 | 0.500000 |
| 0.9 | 1.203973 | 1.423360 | 1.575522 |
| \(1-10^{-20}\) | 23.025851 | 44.665407 | \(1.25\times10^{19}\) |

The direct resolvent integrals agreed with the spectral computation, including the ill-conditioned example.

**P2:** The limiting statement \(S/\bar J\to1\) must specify fixed faithful \(\sigma\), or an appropriate uniform relative perturbation condition. It is false for arbitrary pairs approaching one another while the reference simultaneously approaches rank deficiency. The classical sharpness family in Theorem 9.1 supplies a commuting counterexample to that stronger reading.

A useful explicit condition is

\[
\eta=
\|\sigma^{-1/2}(\rho-\sigma)\sigma^{-1/2}\|<1.
\]

The manuscript's own proof then gives

\[
\frac1{1+\eta}
\leq\frac{S}{\bar J}
\leq\frac1{1-\eta}.
\]

This would also supply an appropriate quantum replacement for the classical \(\varepsilon\) appearing in the final horizon discussion.

---

## 9. Remaining interpretive and presentational corrections

The following are P2 findings unless identified above as P1.

1. **Coordinate distance.** The isotropic radius \(\rho\) is a coordinate radius. Calling it a distance without qualification can suggest proper radial distance.

2. **Branch endpoints.** Explicitly distinguish removable quotients, divergent Schwarzians and metric-coordinate degeneracies at \(z=\pm1\).

3. **Newton's constant.** The algebra does not determine \(G\). A formal negative-mass continuation of the metric does not establish the physical consistency of a negative gravitational coupling. The amplitude magnitude formula also presumes a positive coupling normalization.

4. **Singular versus regular horizons.** The identification of two branch points with the horizon and singularity is algebraic. Their geometrical and causal properties remain fundamentally different.

5. **Scope of the rational decomposition.** Proposition 2.3 is proved for rational functions. Broader statements about arbitrary functions require their own regularity and domain qualifications.

6. **Figures.** Figure 4's caption should specify that the Schwarzian crosses occur in the gravitational panel. The plotted curves and numerical markers themselves are consistent.

7. **Notation.** Several inline expressions in the appendices use a slash followed by a product without grouping. For example, write \(1/[a(1\pm e)]\) and \(2(x-6)/[x^3(x-3)]\) explicitly.

8. **Fine-structure constant.** The rounded value \(137.036\) is consistent with the [2022 CODATA recommended value](https://physics.nist.gov/cuu/pdf/wall_2022.pdf). Its status as an external input is correctly stated.

9. **Terminology.** The repeated transitions among “yin,” “yang,” “price,” “trade,” “cost” and “skew” create a substantial vocabulary burden. The mathematical content would be clearer with fewer parallel names.

---

# Part II — Engineering and reproducibility

## 10. Required reproduction procedure

### 10.1. Package integrity

I executed the requested command inside `companion_code/`.

```sh
shasum -a 256 -c SHA256SUMS
```

**Result — PASS.**

All 20 listed files matched their SHA-256 checksums.

I repeated the integrity check after completing the review. All 20 files still matched.

### 10.2. Independent reproduction from scratch

I verified that the requested destination did not previously exist, created the fresh scratch directory and executed the requested command from the workspace root.

```sh
python3 companion_code/reproduce.py --from-scratch /tmp/ref_yinyang_test
```

Temporary-file environment variables were confined to that directory.

| Environment | Value |
|---|---|
| Python | 3.14.6 |
| mpmath | 1.3.0 |
| Platform | Darwin arm64 |
| Exit status | 0 |
| Reported runtime | 33 seconds |

The following results came from the actual reproduction run.

| Check | Result |
|---|---|
| Package integrity | 20 files passed |
| First calculation | 516 tests passed |
| Second calculation | 516 tests passed |
| Comparison of repeated calculations | Three files byte-identical |
| Published numerical fixture | Byte-identical |
| Numerical entries | 7,474 |
| Calculated entries | 7,198 |
| Model inputs | 276 |
| Generated tables | 48 CSV files |
| Independent formula tests | 31 passed |
| Manuscript mutation tests | 64 passed |
| Program and invalid-input tests | 75 passed |
| Refusal-path tests | 12 passed |
| Printed values | 361 occurrences, 341 distinct keys |
| Manuscript comparison | 16 tabular structures and 85 formulas/statements matched |
| Generated companion drawings | 7 |
| Failed or skipped tests | 0 |

The reproduction concluded with `EVERYTHING PASSED`.

I also compared the separately regenerated `TESTS.txt` against its distributed counterpart. They were byte-identical.

### 10.3. Independent numerical audit of the manuscript

Beyond running the author's tests, I wrote a separate temporary calculation using the standard library and high-precision mathematical functions, without importing the companion engine.

I reconstructed the numerical values from the manuscript's definitions and checked all 361 keyed occurrences, including repeated values, exact rational entries, decimal rounding, observational inputs and numerical thresholds.

**No incorrect printed numerical value was identified.**

Representative independent results include the following.

| Quantity | Independent result |
|---|---:|
| \(J(2)\) | \(1/4\) |
| \(W(2)\) | \(3/4\) |
| Integral around \(J=0\) from \(z=2\) | \(-2\ln2\) |
| Mean cost for the \(2,3\) composition | \(13/12\) |
| Equal-leg rotation at \(z=4\) | \(39.597752709^\circ\) |
| Four-graviton factor at the rational half-angle | \(625/144\) |
| Gravitational magnitude divided by \(\kappa^2\) at \(60^\circ,E=1\) | \(64/3\) |
| ISCO energy | \(0.94280904\) |
| Solar bending | \(1.751193839''\) |
| Mercury advancement | \(42.980548370''\) per century |
| Sharp entropy example at \(q=0.001\) | \(1.99899967\) approximately |

The companion numerical residuals are comfortably smaller than the advertised \(10^{-14}\) tolerance.

| Test family | Largest reported residual in regenerated fixtures |
|---|---:|
| Six contour integrations | \(4.28\times10^{-50}\) |
| Closed-boost computations | \(8.02\times10^{-51}\) |
| Gluon amplitudes | \(5.35\times10^{-51}\) |
| Graviton skew formula | \(1.34\times10^{-50}\) |
| Schwarzian match | \(1.61\times10^{-50}\) |
| KLT versus direct graviton formula | \(5.35\times10^{-51}\) |

These are empirical computational residuals. They do not constitute certified global numerical error bounds.

### 10.4. PDF and publication figures

The main reproduction program deliberately generates simplified companion illustrations, while the six publication figures have a separate construction script.

I independently copied the manuscript materials into the temporary directory, regenerated the six publication figures from the freshly computed fixtures, and rebuilt the manuscript using LuaLaTeX and BibTeX.

| Verification | Result |
|---|---|
| Publication figures regenerated | 6 |
| Figure-script numerical comparisons | 1,012 passed |
| Rebuilt manuscript length | 36 pages |
| Rebuilt bibliography | Byte-identical |
| Extracted text of rebuilt and submitted PDF | Identical |
| Rendered appearance of all six figures | Identical at 120 dpi |
| Rendered appearance of complete manuscript | Identical at 120 dpi |
| PDF binary comparison excluding timestamps and document identifiers | Identical |

The submitted PDF accurately represents the supplied source and numerical figures.

---

## 11. Code audit and adversarial findings

The reproduction package has real strengths. It uses exact rational complex arithmetic, independent matrix constructions, symbolic rational identities, curvature calculations from metric derivatives, quadrature checks, fixed seeds, negative controls and manuscript mutation tests.

There are nevertheless several discrepancies that the successful reproduction does not expose.

### E1 — Backward-loop API returns an incorrect result for negative lap counts

**Severity: P1 engineering defect, outside the published computation path.**

**Location:** `yinyang_engine.py`, function `walk()`.

The program sets the number of integration panels proportional to `laps` when `marks` is zero. A negative count gives an empty Python range.

I directly evaluated the ellipse corresponding to \(|z|=2\).

| Invocation | Observed integral | Correct integral |
|---|---:|---:|
| `walk(..., laps=-1)` | \(0\) | \(-2\pi i\) |
| `walk(..., laps=-1, marks=4)` | \(-2\pi i\) | \(-2\pi i\) |

An optional output-sampling setting therefore changes the computed mathematical result.

The published negative-direction example avoids the defect by explicitly reversing the path and its derivative while retaining a positive lap count. Its printed value is correct.

**Recommendation:** Use a positive panel count based on the absolute number of laps and retain the sign in the integration interval, or explicitly reject negative lap counts and document the supported reversal procedure.

### E2 — Engine and manuscript disagree on the price of a complex cost

**Severity: P1 implementation inconsistency.**

**Locations:** `yinyang_engine.py` lines 97–104, `build_fixtures.py` around line 279, and `tests/test_programs.py` lines 121–124.

Equation (2.5) defines the price for arbitrary nonzero complex \(z\).

For \(z=1+i\),

\[
J=-\frac14+\frac i4,
\]

and the paper gives

\[
\operatorname{price}(z)
=\frac{3}{2\sqrt2}-1
=0.0606601717798\ldots.
\]

The engine instead raises a `ValueError` when given this complex cost. The fixtures describe the corresponding price as absent, and the program tests explicitly require that rejection.

The independent formula test correctly verifies equation (2.5) for complex arguments. Thus two different parts of the verification package enforce incompatible domains.

**Recommendation:** Implement the manuscript's general formula directly as a function of \(J\),

\[
\operatorname{price}
=\frac{|J|+|J+2|}{2}-1,
\]

or explicitly rename the existing engine function to indicate that it implements only the real-cost restriction.

The published price values remain correct.

### E3 — Closed-boost ordering and signed rotation require reconciliation

**Severity: P1 convention and documentation discrepancy.**

**Locations:** `yinyang_engine.py` lines 298–310, `build_fixtures.py` lines 436–445, and Corollary 5.5.

For the physical protocol specified by the manuscript, the second boost is performed in the body's rest frame, giving

\[
B_x(a)B_y(b)=B_{\mathbf m}(c)R(-\omega).
\]

The engine's default `order="xy"` constructs \(B_y(b)B_x(a)\) and reports \(+\omega\).

At \(a=b=\ln4\) I obtained

| Engine order | Signed rotation |
|---|---:|
| `xy` | \(+39.597752709^\circ\) |
| `yx` | \(-39.597752709^\circ\) |

Both are legitimate matrix products. They describe different ordering conventions.

The independent test `test_a_right_angle()` correctly reconstructs the manuscript's rest-frame protocol and verifies the negative rotation. The main fixture's statement that starting along \(x\) produces positive rotation is consequently misleading for the protocol in Corollary 5.5.

Table 8 prints the positive magnitude, which is correct.

**Recommendation:** Name whether boost directions are specified in the original or instantaneous rest frame. Include both the signed rotation and its magnitude in the fixture specification.

### E4 — Probability inputs are insufficiently validated

**Severity: P2.**

The engine's `side_by_side()` checks that both input totals agree, without checking that each distribution is normalized to one. It also admits empty distributions.

For example, the engine accepts

```python
P = [2, 0]
Q = [1, 1]
```

and returns a quantity labeled relative entropy.

These are finite positive measures of equal total mass, so certain homogeneous identities survive. They do not satisfy the probability assumptions of Theorem 9.1, and the logarithmic inequality requires the appropriate normalization.

The published probability examples are normalized correctly.

### E5 — Symbolic identities need domain exclusions

**Severity: P2.**

The symbolic engine proves rational-function equality by cross multiplication. This is appropriate and useful, but cannot establish that both sides are defined at every substitution.

The fixture metadata occasionally describes identities as valid for every value of their variables, including statements about the vacuum metric that omit the degeneration at \(z=1\).

The identities should be described as rational identities on their common domains, with removable singularities handled separately.

### E6 — Distinguish independently evaluated formulas from independent physical evidence

**Severity: P2.**

The manuscript checker compares the LaTeX source against stored formulas, and the independent test suite refers to the stored labels through its documentation strings. This is effective protection against transcription changes.

The numerical tests provide substantial evidence of computational consistency. They cannot verify the completeness of a theorem's hypotheses or the validity of its physical interpretation.

The KLT and direct four-graviton expressions also share underlying spinor-helicity identities. Their agreement is a valuable implementation check, but should not be presented as independent experimental or dynamical confirmation.

The manuscript largely acknowledges these limitations.

---

## 12. Engineering verdict

**PASS.**

The requested from-scratch reproduction succeeds. Every published numerical claim I checked is reproducible at its stated precision. The six publication figures and the manuscript itself can also be regenerated accurately.

The engineering verdict applies to **reproduction of the submitted scientific results**. The broader engine has three significant defects or convention discrepancies that should be corrected before it is advertised as a general-purpose implementation of all the manuscript's definitions.

No submitted file was edited. The temporary review directory `/tmp/ref_yinyang_test` was removed after verification.

---

# Part III — Final editorial recommendation

## 13. What the manuscript establishes

The paper successfully demonstrates that the following objects can be expressed through one elementary complex parametrization.

- The reciprocal involution and its invariant rational functions.
- The three real loci of a Joukowski map.
- The monodromy of the inverse hyperbolic cosine.
- Matrix composition and the spherical and hyperbolic cosine laws.
- Wigner rotation and hyperbolic triangle area.
- Selected four-point gauge and gravitational amplitude magnitudes.
- The isotropic Schwarzschild radius and signed lapse.
- Relativistic energy and momentum.
- Pearson divergence and established relative-entropy bounds.

The presentation has pedagogical strengths. Several connections are elegant, and the numerical verification is more disciplined than is customary for an expository paper.

## 14. What would justify a research publication at this level

A substantially revised research submission would benefit from at least one genuinely consequential extension, such as

- a higher-point amplitude construction yielding a previously unavailable relation or computational simplification;
- a scattering characterization that derives a nontrivial physical constraint beyond the assumed pole and fall-off structure;
- a geometric classification of static or rotating gravitational solutions that extends existing lapse classifications;
- a rigorous horizon result with a defined algebra of observables, an appropriate quantum divergence, and a proven relation to generalized entropy.

Any such result would require a fresh assessment of originality and correctness.

## 15. Decision

| Category | Final verdict |
|---|---|
| **Theory / Claims** | **REJECT** |
| **Engineering / Reproducibility** | **PASS** |

The manuscript contains a coherent collection of largely correct mathematical reformulations and a reproducible numerical implementation. Its principal proposed novelty is too elementary and too closely determined by established formulas to support publication as an original research contribution in a flagship mathematical physics journal.

I recommend rejection on scientific significance grounds, together with encouragement to pursue a shorter expository treatment after correcting the interpretive and implementation issues identified above.