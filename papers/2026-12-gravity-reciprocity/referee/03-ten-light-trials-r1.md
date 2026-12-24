<!-- Clean-room referee audit: model=claude-opus-5-6, effort=xhigh, utc=2026-12-24T03:09:25.073592+00:00, input_sha256=607c112082b88bfc2a3bd3a2ef4c84a80e76d577a26de5665acafd7c4aef64b3 -->

# Referee report

## 1. Verdict

`Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE`
`Engineering Utility Verdict: N/A (pure theory)`

- **Established.** Take a real, quadratic, constant-coefficient symbol on one symmetric field in four dimensions, obeying both Ward identities. Equality of ten listed values of that symbol then forces it to be a multiple of the linearized Einstein symbol. I re-derived this theorem, its table, the normal form behind it, the count formula, the tidal reconstruction and the Newtonian limit, and found no sign, factor or algebra error.
- **Not established.** Nothing shows that nature makes the ten values equal. That hypothesis is a finite form of Lorentz invariance relative to the light cone, and it carries the physical conclusion. The manuscript says so openly.
- **Most important problem.** The passage from a statement about principal symbols to physics is under-qualified. Section 13 writes the full equation $G^{(1)}=T/(4d)$ as a consequence of the theorem without restating that the operator must be exactly second order.
- **Related overstatements.** The abstract calls off-shell symbol coefficients "field readings". It also leaves the extra-clock question "open" without mentioning existing gravitational-wave speed constraints.
- I found no P0 defect. The P1 items below can be repaired with text, one short lemma and citations.

## 2. Claims

| # | Claim | Support | Where | Assessment |
|---|---|---|---|---|
| 1 | Experiments using only linear combinations and determinants cannot distinguish pairs with equal $[p,q]$ | PROVED | §2, eq. (area) | Correct and elementary. Hypothesis: the output is only the determinant of combinations. |
| 2 | For three light vectors, $g^2=-\lvert\tau\rvert^2/4$ | PROVED | §3 | Correct with the stated normalization of $A$, $B$ and $K$. |
| 3 | A sequence of invertible shears produces $x\mapsto x+\tau y$ and restores the auxiliaries, with price $\lvert\tau\rvert^2/2$ | PROVED | §4 | Correct. The "price" itself is a definition imported from a self-citation. |
| 4 | $P/P_0=\lvert a+b+c-c\bar b a\rvert^2$, which equals $\lvert\beta\rvert^6\lvert\tau\rvert^2$ for the chosen phases | PROVED | §5 | Correct for $r=p+q$ and fixed known $\beta$. The three-contact run is redundant for obtaining $\lvert\tau\rvert^2$ (Problem 3). |
| 5 | The two Ward identities imply $H=n^{\mathsf T}Cn$ with $C$ real symmetric | PROVED | §6 sketch, §9 detail | Complete in this manuscript, despite the citation to [nine]. The Ward identities are ASSUMED and tagged. |
| 6 | Theorem 1: ten equal trials imply $B=2d\,\mathcal E$; nine do not suffice | PROVED | §7 | Correct. The equality of the trials is a hypothesis and carries the physical content. |
| 7 | The field response depends only on determinant or count data | ASSUMED | §2, §8, §12 | Admitted: "a physical hypothesis about the vacuum". |
| 8 | If the trial is a function of $P/P_0$ alone, it is linear in it; matching at $s=1,2,3$ requires $a+b+c=0$ | PROVED | §8 | Correct within fixed-gain, three-turn constructions. |
| 9 | $\det D=k_0^4\,k^{\mathsf T}\mathrm{adj}(C)k$, and free modes exist exactly when this vanishes ($k_0\neq0$) | PROVED | §9–10 | Correct. |
| 10 | Three nonsingular driven tidal responses determine $C$ | PROVED algebraically; IDENTIFIED physically | §10–11 | The algebra is correct. The identification needs a known stress, calibrated coupling, geodesic deviation and an exactly second-order law. In principle only. |
| 11 | $C_\delta$ keeps all determinant data and signs but gives wave speed $\sqrt{1-\delta}$ | PROVED | §12 | Correct as a linear counterexample. |
| 12 | $G^{(1)}=T/(4d)$, and attraction with $G=1/(32\pi d)$ | PROVED given extra premises; IDENTIFIED | §13 | Factors are correct. The needed premise that the operator is exactly second order is not restated. The static equations are cited rather than derived. |

## 3. Problems

**P1-1. Principal symbol is used as the full equation (`main.tex`, §13; also the title).**
- The abstract claims only "the principal symbol". Section 6 defines $B$ as the "leading two-derivative equation".
- Section 13 then says "If $d\ne0$, Theorem 1 then gives $G^{(1)}_{ab}(h)=\frac{1}{4d}T_{ab}$" and integrates this to an inverse-square force.
- That step needs the operator to have constant coefficients and no other-order terms. Section 10 states such a condition for its own use. Section 13 does not.
- *Fix:* state the assumption that the full operator has constant coefficients and order at most two, then add a short lemma.
  - Order zero: $B_0(ku+uk,s)=0$ for all $k,u$ gives $B_0=0$.
  - Order one: for fixed $s$ the form is trilinear, antisymmetric in slots 1 and 2 and symmetric in slots 2 and 3, so it vanishes.
  - Higher-derivative terms are not excluded this way and must be assumed absent or negligible.

**P1-2. "Readings" are not operationally defined in the abstract (abstract, title, §6).**
- The abstract says "We derive the principal symbol … from ten equal nonzero field readings." A reader will take these as measurements made with light.
- Section 6 says otherwise: "The trial is a coefficient of the equation acting on a prescribed field", and it uses neither a propagating solution nor the response to a stress.
- No direct measurement of any trial is given. The only route offered is to reconstruct all of $C$ and then compute the trials.
- *Fix:* say in the abstract that the ten values are coefficients of the field operator on prescribed off-shell variations. Say also that their equality is the physical hypothesis.

**P1-3. The three-contact exchange is redundant for the stated purpose (abstract, §5).**
- The abstract says "A three-contact exchange and three control measurements recover the squared magnitude of the product of the pair comparisons."
- The three controls alone already do this. Each stay probability is $P_a=1/(1+|a|^2)$, so $(P_a^{-1}-1)(P_b^{-1}-1)(P_c^{-1}-1)=|abc|^2$. This holds for any $a,b,c$, without the cancellation and without $r=p+q$.
- On the family $r=p+q$ all three areas have equal magnitude, so a single control suffices.
- *Fix:* state that the coherent run realizes the product as one probability ratio but supplies no information the controls lack. State also that the recovery assumes known $|\beta|$.

**P1-4. Observational context is missing (abstract, §12).**
- The abstract says "Whether the vacuum admits that extra reference remains open". Section 12 says "No such speed has been inferred from observations."
- From general knowledge, not from the room: the near-coincident gravitational-wave and gamma-ray signals of GW170817 bound the fractional speed difference at roughly $10^{-15}$. Subluminal gravity is also constrained by gravitational Cherenkov arguments.
- In the manuscript's own model the speed is $\sqrt{1-\delta}$, so $\delta$ is already limited to about that order. The question is open in principle, but the allowed parameter is tiny.
- *Fix:* cite these bounds and translate them into $\delta$.

**P1-5. Missing literature (§6, §7, §12, bibliography).**
- Three of the five references are the author's own preprints.
- No source is cited for the standard uniqueness of the linearized Einstein operator under gauge and Lorentz invariance (Fierz–Pauli and later work).
- No source is cited for gauge-invariant, Lorentz-violating quadratic gravity actions, where a symmetric coefficient matrix like $C$ is already studied. That is the direct context for both Theorem 1 and $C_\delta$.
- *Fix:* cite both bodies of work and state what is new, namely replacing full invariance by an explicit minimal set of ten equalities.

**P1-6. A load-bearing citation cannot be located (§6, §12, §13, `\bibitem{nine}`).**
- "Nine Light Directions and the Gravitational Wave Equation" has no DOI, arXiv number or link.
- The normal form and the wave condition are proved here, so the damage is limited. The static equations $\Phi'=\Psi'$ and $(r^2\Psi')'=r^2\rho/(8d)$ rest on it alone.
- *Fix:* add an identifier, and derive the static equations in two lines or cite a textbook.

**P1-7. The tidal experiment's premises are absent from the abstract (abstract, §10–11).**
- The abstract says the readings can be determined "independently". This is independence from the exchange proposal only.
- The method still assumes the Ward-identity form of $B$, a known stress, a calibrated coupling, constant coefficients, Lorentz-covariant matter and full tidal measurement.
- No signal size is given. From the manuscript's own formulas the amplitude is $a=A^2/(16b)=A^2/(32d)=\pi G A^2$.
- *Fix:* add "in principle, given a calibrated source" and quote that amplitude.

**P2-1. Nature of the "clock" (§12).** For any invertible $C$ of Lorentzian signature, $n^{\mathsf T}Cn$ is, up to sign, the linearized Einstein symbol of a different flat metric. So $C_\delta$ has no intrinsic preferred frame. The clock is only the mismatch between the gravitational and light cones. Saying this would sharpen the section. Also note that no nonlinear completion is offered.

**P2-2. Linearity (§8).** "It follows … from the field equation and the finite comparisons" is true but indirect. Under $p,q\to\lambda p,\lambda q$, both $\mathcal D$ and $P/P_0$ scale as $\lambda^{12}$. A trial that is a function of the ratio is therefore linear by homogeneity alone.

**P2-3. Theorem 1 is not self-contained (§7).** Its statement omits the real quadratic symbol, dimension four and the Ward identities. They should be named in the theorem.

**P2-4. Untagged premises (§10, §11, §13).** Only two items carry "[Assumed]". Minimal coupling, the sign choice $B(h,s)=-T:s$ and exact second order deserve the same tag. The conclusion "Positive $d$ gives attraction" depends on that sign choice.

**P2-5. Terse gauge step (§11).** The result $S=a\,\mathrm{diag}(q_v,1,1)$ is correct. The text omits why it works: $k$ annihilates the rest-frame spatial vectors, so gauge terms do not contribute on them.

**P2-6. Overloaded notation.**
- $D$ is a shear sequence, a product $c\bar b a$ and a matrix, beside $\mathcal D$.
- $A$ is a preparation, an endpoint, a sum and a scalar amplitude.
- $p$ is a spinor and a pressure, and $q_v$ sits beside the spinor $q$.
- "Plane" in §9 means a three-dimensional subspace.

**P2-7. Minor wording.**
- §1: the energy that "doubles" is that of $p$ only. The energies of $q$ and $r$ go from 1 to 1 and from 2 to 3.
- Abstract: "up to scale" should say that the sign is also free.

**P2-8. Presentation leftovers.**
- The PDF keyword "recognition cost" does not appear in the body.
- References to "the previous page" and "the first page" depend on layout, and "Table 1" is hard-coded.
- The repository note advertises "independent referee reports" without saying who produced them or how.

**P2-9. Robustness.** The theorem uses exact equality. There is no bound on how far $C$ can be from $2d\eta$ if the ten values agree only within an error.

## 4. What is solid

**Theorem 1, reworked from scratch.**
- With $p=(1,z)$, $q=(it,1+itz)$, I reduced $U$ and $V$ modulo $K$ to $(\tfrac12-ty,\,0,\,-t,\,ty-\tfrac12)$ and $(x,1,0,-x)$.
- Lowering with $\eta$ and expanding with $\epsilon^{0123}=1$ gave exactly the printed $2n=(-t+y-t|z|^2,\,-2tx,\,1-2ty,\,-t-y+t|z|^2)$.
- All ten table rows are correct and all satisfy $m^{\mathsf T}\eta m=-1$.
- $\mathcal D=-\tfrac12m^{\mathsf T}Cm=d$ gives $m^{\mathsf T}(C-2d\eta)m=0$, and the elimination order in the proof kills all ten entries.
- Every sign and factor holds. Nine linear conditions on ten coefficients always leave a kernel, so the "nine" claim also holds.
- *Scope:* real, quadratic, constant-coefficient symbols in four dimensions with both identities.

**Normal form $H=n^{\mathsf T}Cn$, reworked.**
- $H(k,k)=0$ follows from the shift, and the parallelogram identity gives the slot exchange.
- Column operations give the determinant-squared rule. Dependence on $n$ is quadratic on each two-plane, and the coordinate interpolation and scaling argument completes the proof.
- Symmetry of $B$ in $(h,s)$ is a consequence, not an extra assumption.

**Three-turn count, reworked.**
- The second amplitude after three turns is $a+b+c-c\bar b a$ over the normalizers.
- The chosen phases give $a,\omega a,\bar\omega a$, which sum to zero. The boxed formula and the $1/8$ example are correct.
- The converse argument at $s=1,2,3$ is valid.

**Geometric identities.** The light product, the gap formula, minus the Gram determinant equal to $g^2$ for null $K$, and $\mathcal E(k;h,h)=\tfrac12|\tau|^2$ are all correct. The shear commutator restores both auxiliaries.

**Wave and source algebra, reworked.**
- The matrix $D_{ij}$, its determinant, $M_DL_D=L_DM_D=-\det(D)I$, the singular mode and $D=-M_S(T_s)/\det S$ all hold.
- The three-velocity extraction of $C$ holds, as does the statement that two velocities do not suffice.

**Oscillating pressure, reworked.**
- $\rho$, $p$, the boosted stress $-\tfrac18A^2\mathrm{diag}(1,q_v,q_v)$, the lab tide and $D/k_0^2=-\frac{A^2}{16a}\mathrm{diag}(q_v,1,1)$ are correct.
- $C=b\eta$ and $16ba=A^2$ follow. A separate cosmological-type calculation gave $a=\pi GA^2$, consistent with $G=1/(32\pi d)$.

**Counterexample.** The values $1/2$ and $(1+\delta)/2$, the cone $k_0^2=(1-\delta)|\mathbf k|^2$ and the $\delta=1/2$ numbers are correct.

**Force law factors.** The factor $-2$ relating $\mathcal E$ to $G^{(1)}$, the relation $\nabla^2\Psi=\rho/(8d)$, $\Phi=\Psi$ and $G=1/(32\pi d)$ all check in the stated conventions, given an exactly second-order operator.

## 5. Confidence

| Claim | Probability true as stated | Reason |
|---|---|---|
| 1. Determinant-only indistinguishability | 0.99 | One-line identity plus induction |
| 2. Gap formula | 0.99 | Recomputed |
| 3. Shear return | 0.99 | Recomputed step by step |
| 4. Count formula | 0.99 | Recomputed; separate from the redundancy issue |
| 5. Normal form | 0.98 | Full argument checked |
| 6. Theorem 1 and the nine-trial statement | 0.99 | Table and elimination recomputed |
| 7. The vacuum response uses only determinant data | Not rated from the room | Physical hypothesis, no evidence offered. Outside knowledge of wave-speed bounds favors it for the isotropic case |
| 8. Linearity and necessary cancellation | 0.98 | Checked; follows also from scaling |
| 9. Wave condition | 0.98 | Checked by minors and for $C=\eta$ |
| 10. Tidal reconstruction (algebra, given premises) | 0.97 | Matrix identities and example recomputed |
| 10b. The same as a practical measurement | 0.1 | No feasibility analysis, and the effect is of order $GA^2$ |
| 11. Extra-clock counterexample | 0.99 | Recomputed |
| 12. $G^{(1)}=T/(4d)$ and the force law, with exact second order added | 0.97 | Factors verified two ways |
| 12b. The same as worded in §13, from Theorem 1 and the coupling alone | 0.6 | Missing hypothesis on other-order terms |

**Work as a whole: 0.93.** This is the probability that all mathematical statements, read with the hypotheses the paper states somewhere in its text, are correct. It is not a probability that the exchange proposal describes nature.

## 6. What would change my mind

**Toward a stronger verdict (plain ACCEPT):**
- The exact-second-order hypothesis and the short lemma are added to §13.
- The abstract defines the ten values as operator coefficients and states that their equality is assumed.
- The redundancy of the three-contact run is acknowledged.
- Prior uniqueness and Lorentz-violation literature and the wave-speed bounds are cited.
- A derivation of the ten equalities from an independent physical principle would raise the significance well beyond the present conditional result.

**Toward a weaker verdict:**
- An error in the normal-form argument or in a table row that I missed, since Theorem 1 rests on both.
- Evidence that the ten-equality theorem, or an equivalent minimal set, is already published.
- A revision that presents the equality of the trials as shown by the exchange construction rather than assumed.

## 7. Not checked

- **Companion calculations.** The linked repository was not in the room. I would need the scripts, tests and outputs to compare them with the text.
- **Self-cited preprints.** I could not verify that [ep], [opt] and [nine] contain what is attributed to them. I would need the documents.
- **"Independent referee reports."** I could not assess their existence, origin or independence.
- **External references.** The Grover and Khmelnitsky–Rubakov citations match my recollection, but I did not look them up. The Zenodo identifiers are unverified.
- **Outside facts in P1-4 and P1-5.** These come from general knowledge and should be confirmed against the primary literature.
- **Novelty.** I could not search for prior versions of the ten-point theorem.
- **Compiled document.** I read source only. Layout, page-based references, the figure and the institute style file were not checked.
- **Experimental feasibility.** I would need source amplitude, coherence, geometry and tidal sensitivity figures.
