<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T07:28:32.628065+00:00, input_sha256=f813081edbae2b154d8c83f9f86a298cf77caf8296ec7ee2c6b997fa9bb10aa8 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several substantial conditional mathematical results, including the finite dark-fringe inequalities, the scalar-flight ceiling, the storage-ring transport inequalities, and the distinction between a unit-speed representation and identification of a physical kinetic coefficient. The principal experimental exclusions remain conditional on transport and measurement identifications that the supplied material cannot independently establish. The most important mathematical problem is an overgeneralized perturbation estimate in Theorem 6, which fails for projections satisfying the stated parity and free-energy conditions. The particular Hamiltonians used for the three proposed discriminators admit a narrower, sound argument. The verification package contains useful calculations and regression tests, but its advertised coverage exceeds what its implementation checks.

## 2. Claims

The classifications below apply to the stated scope of each claim. A mathematical implication can be proved while its proposed physical application remains an identification.

| # | Claim | Support | Location and assessment |
|---|---|---|---|
| 1 | The specified sequential Pauli translations have continuum kinetic coefficient \(1/3\), and a common change of time units preserves its ratio to light speed. | PROVED | `main.tex`, §1. Requires the displayed ordered unitary, three equal durations \(h\), fixed momentum in the limit, and light speed normalized to one. The microscopic operators and timing are premises. The interaction coefficient \(b=a\) is explicitly assumed separately. |
| 2 | Two observers impose a sharp minimax speed bound, and the finite recoil model gives a sharp \(4/25\) maximum dark-setting fraction at \(a=1/3,r=2\). | PROVED | Theorems 1 and 3, Lemma 2. The radar result requires \(r\ge1,t>0\), the displayed boost and both speed inequalities. The recoil result requires the specified finite periodic Hamiltonian, joint origin node in every occupation and spin channel, real coupling, and the prescribed Fourier readout. The contrast result requires a common bare local equation at \(a=1/3\), finitely many labels, a joint zero and the specified quadratic signals. The \(11/4\) sum constant is also optimal, although its equality example is missing. |
| 3 | A carried reference removes the observer contradiction, whereas a sufficiently stable common receiver for uncountably many expanding sources forces unit speed. | PROVED | Proposition 4. Part (a) requires positive null-coordinate references transforming with the displacement and evaluation in the resulting relative coordinates. Part (b) requires the stated Lorentz relation, invariant interval, uncountably many sources, a second-countable state space, common event regions, positive asymptotic forward weight and uniform neighborhood stability. The asymptotic cap must apply to the common late regions used in the proof. These are strong hypotheses, explicitly acknowledged in substance. |
| 4 | Three finite-apparatus probability scores separate \(a=1\) and \(a=1/3\) with the displayed margins. | PROVED | Theorems 5 and 6, restricted to their specified Hamiltonians. Requires finite grids and cutoffs, real \(\lvert b\rvert\le1\), the prescribed initial states and measurements, \(0\le t\le\pi/2\) for the first two tests, and \(0\le 2t\le\pi/2\) for the fourth-order score. The latter uses the specified positive-free-energy projection and offset. Strict recoil signs require nonzero coupling and exposure. The binary instrument and controlled duration ratio are additional premises. A broader projection assertion inside the proof is false. |
| 5 | Cross-momentum Gram preservation imposes the exact \(1/3\) small-probe ceiling, and dropping it permits the eight-diagonal counterexample. | PROVED | Theorems 7–8. Requires a finite network, common identity inputs, unit total duration, nonnegative edge durations, velocities of norm at most one, the stated scalar phases, and full joint Gram conservation for Theorem 7. The equivalence concerns the four specified momenta and twelve wrong-spin probabilities, with arbitrarily accurate approximation at every sufficiently small \(h\). The finite bound uses \(0<h\le1\). The eight-diagonal example preserves intensity separately at each momentum. |
| 6 | The E821 recurrence excludes universal single-frame caps through \(0.85\) and sequential strides through \(0.8\) m. | IDENTIFIED | Theorem 9 proves the underlying inequalities for four nonnegative-duration segments, their interval identities, a single inertial background, the net-return identity and the stipulated cap or stride bounds. The experimental inference additionally identifies the recurring peaks with transport through the four quadrants, using \(D\ge39.2\) m, \(T\le46\) light-metres and \(\varepsilon\le0.1\) m. This is explicitly conditional. Independently synchronized bunch-transport measurements at multiple azimuths would test it. |
| 7 | The MLS observations exclude universal \(a=1/3\) transport and force \(a>0.70\). | IDENTIFIED | Theorem 10 and §6. The mathematical result requires a \(C^1\) flux on the specified bounded tube, nonnegative density, matching ends, zero lateral flux, nonpositive divergence, a periodic \(C^1\) laboratory embedding, the longitudinal length inequality and a single future inertial cap. The application additionally requires the stated inventory, window, geometry, throughput and calibration bounds. Direct simultaneous inventory and independently calibrated throughput measurements would test the identification. |
| 8 | The MLS integral budgets force a complementary causal component exceeding \(TQ/3\), a mean-speed floor \(14/25\) in every inertial frame, and a six-port squared-distance fraction exceeding \(23/450\). | PROVED | Theorem 11. Requires a future-causal total current, \(TQ>0\), \(S\le TQ\), \(F\ge29TQ/40\), \(d\le TQ/300\), and the longitudinal flux comparison. Part (a) additionally requires two future-causal parts and a single-frame \(1/3\) cap on the slow part. Part (c) requires the displayed amplitude-current realization, \(U=\sum_l N(f_l)\), \(m\le\sum_l|\mathbf J(f_l)|\), and finite integrated squared amplitudes. The projection-distance conclusion is sound within this representation. |
| 9 | The coupled continuum system has the stated sharp uniform propagation cone, and tilted-box conservation gives a unique unit-speed Hermitian representation under local openness. | PROVED | Theorems 12–13. Requires finitely many \(C^1\) spinors, real constant kinetic coefficients, a shared pointwise Hermitian potential for compared solutions, and uniform quantification over permitted potentials for necessity. The representation result requires a complex linear space of \(C^1\) histories, the stipulated unit-coefficient current, all tilted rectangular boxes and surjective evaluation at each event. The single-mode counterexample correctly prevents an inference to physical kinetic uniqueness. |
| 10 | The five-row embedding reproduces the slower free intensity and admits tag-sorted imitation, with direct-grouping and duplicate-cloud discriminators. | PROVED | Theorem 14. Requires \(0\le a\le1\), the specified embedding and free two-mode wave. The direct-grouping limit requires a \(C^1\) conserved pulse, the four specified leading responses, a joint zero and a nonzero bright derivative. The twin formula requires identical copies, \(\rho>0\) and \(|\mathbf J|=a\rho\). The corresponding operational access to hidden rows is assumed. |
| 11 | Recoil steps, phase-scan constraints and a moving dark plane impose the displayed energy and hidden-current identities. | PROVED | Theorems 15 and 16(a–b). Requires integer mode steps, \(g>0\), prescribed energy and momentum increments, the stated endpoint causality conditions, or the matched visible Gram matrices and causal hidden contributions, respectively. The plane identity requires the specified box, regular conserved current, transverse boundary condition, visible node and comoving stationarity. The additional total relation \(\Delta E=a\Delta P\) carries the \(1-a^2\) conclusion. |
| 12 | First-partner odds can cancel an unknown reference velocity and common gain, and a single donor has the displayed one- and two-contact thresholds. | PROVED | Theorem 16(c–d), conditional on common reference four-velocity and mass across the odds measurements, fresh preparations, the stipulated momentum and energy differences, null controls, and the stated readout model. The donor result requires a positive-energy forward null donor, positive-probability pair contacts, active unitary mixing, zero transverse net change, and existential freedom to prepare partners. The exchange probability law and physical meaning of row energy-momentum are premises. |

The central **ASSUMED** inputs are the microscopic step rule, the reversible-pair probability law, the operational readout rules, and the ten physical identifications listed in `physical_identifications`. The manuscript admits most of them explicitly. The translation from these rules to realizable laboratory equipment remains **ARGUED** at best. The supplied sources do not establish that translation.

## 3. Problems

### P0 — False uniformity claim for projected Hamiltonians

**File and location:** `main.tex`, Theorem 6 proof, immediately before `eq:duhamel-third`.

The manuscript claims the third-order estimate holds

> “uniformly over all \((n,K)\) and any projection or occupation truncation preserving the photon-parity subspaces and the retained free eigenstates”

The proof actually needs the intermediate state after the first interaction to remain in the one-photon subspace, or an equivalent uniform bound on the next interaction. Parity preservation allows mixing of one-photon and arbitrarily high odd-photon states. Commutation with the free Hamiltonian does not prevent this mixing inside degenerate eigenspaces.

There is an explicit counterexample within the displayed periodic Hamiltonian.

Take \(a=b=1\), write \(B=L_n/2\), choose \(K+1\ge B+2\), and work in the conserved total axial momentum sector \(1\). Here \(B\) is even. Let \(g=1/256\). Use \(x_+\) and \(x_-\) for the forward and backward \(x\)-polarized modes.

Define the following free states:

\[
\begin{aligned}
i&=|1,\uparrow,\mathrm{vac}\rangle,\\
f&=|0,\downarrow,y_{\vphantom{+}}^{\,0}x_+\rangle,\\
q_0&=|0,\downarrow,y_+\rangle,\\
r_0&=|1,\uparrow,x_+x_-\rangle,\\
q_H&=|-B,\uparrow,(B+1)x_+\rangle,\\
r_H&=|B-1,\downarrow,(B+2)x_+\rangle .
\end{aligned}
\]

In the second line, \(f\) is simply the forward \(x\)-emission state with no other photons.

The free energies of \(i,f,q_0,q_H\) are all \(1\). Those of \(r_0,r_H\) are both \(3\). The high-state transition uses exactly the manuscript's periodic momentum wrapping.

Compress the Hamiltonian to the span of

\[
i,\quad f,\quad
q=\frac{q_0+q_H}{\sqrt2},\quad
r=\frac{r_0+r_H}{\sqrt2}.
\]

This orthogonal projection fixes the initial and final free eigenstates, commutes with the free Hamiltonian, and preserves photon parity. Every vector in the displayed orthonormal basis is a free eigenstate.

Writing \(W'\) for the compressed interaction gives

\[
W'_{fi}=g,\qquad
W'_{qi}=\frac{\mathrm i g}{\sqrt2},\qquad
W'_{rf}=\frac{g}{\sqrt2},\qquad
W'_{rq}=\frac{g\sqrt{B+2}}2.
\]

Consequently,

\[
\langle f|(W')^3|i\rangle
=g^3\left(2+\frac{\mathrm i\sqrt{B+2}}4\right).
\]

The third-order interaction contribution to the amplitude has leading magnitude

\[
\frac{g^3t^3}{6}
\left|2+\frac{\mathrm i\sqrt{B+2}}4\right|.
\]

Its coefficient is unbounded as \(B\) increases. This contradicts the claimed uniform \(12g^3t^3\) estimate.

**Fix.** Restrict the projection statement to photon-number-preserving compressions that respect the free evolution and retain the specified initial and final states and transition. The positive-free-energy projector actually used in Theorem 6(b) has the necessary property. Add a regression test distinguishing parity preservation from photon-number preservation.

This defect does not invalidate the two recoil inequalities for the Hamiltonians actually specified in Theorem 6.

### P1 — The general-\(a\) dark-fringe statement needs its gradient qualification

**File and location:** `main.tex`, abstract and §2, “Dependence on \(a\).”

The abstract says

> “for general \(a\in(0,1)\), the dark-to-bright ratio \(|M|^2/|B|^2\) vanishes continuously as \(a\to1\)”

The calculation in the body explicitly uses

> “a pure spin-up gradient with \(u_z=1,u_t=-a,u_x=u_y=0\)”

That restriction matters. A pure spin-down gradient with \(u_z=1,u_t=a\) also satisfies the bare equation and has vanishing transverse derivatives. For that gradient,

\[
M=\frac{3+10a+3a^2}{4},\qquad
B=\frac{5+3a}{4}.
\]

Its squared ratio tends to \(4\) as \(a\to1\).

The spin-up computation correctly establishes an example whose ratio tends to zero, and rules out a uniform positive lower bound extending to \(a=1\).

**Fix.** Specify the spin-up family in the abstract. Supply the short two-component argument for the subsequent exact-zero impossibility claim for every \(0<a<1\).

### P1 — The sharp sum constant lacks an equality construction

**Files and location:** `main.tex`, Theorem 3 proof; `model/engine.py`, `dark_fringe_five_settings`; `model/TESTS.txt`, item 1.

The proof establishes the \(11/4\) upper bound and exhibits equality for the separate \(4/25\) maximum-setting bound. The latter witness does not saturate the sum inequality.

The sum constant is nevertheless correct. A suitable witness is

\[
\partial_t\psi_0=-\frac83,\quad
\partial_z\psi_0=6,\quad
\partial_x\psi_1=1,\quad
\partial_y\psi_1=\mathrm i,
\]

with the remaining derivatives zero.

It gives \(M_0=3\), \(B_0=11/2\), and

\[
\frac{S_{\rm ref}}{S_{\rm mov}+S_x+S_y}
=\frac{121/4}{9+1+1}
=\frac{11}{4}.
\]

The random gradient tests do not establish optimality.

**Fix.** Add this witness to the proof and verification engine.

### P1 — The scalar-flight equivalence needs a consistently stated observable scope

**File and location:** `main.tex`, abstract, §1, summary table and Theorem 7.

The abstract says that the networks

> “can reproduce the free spin rotation if and only if \(|a|\le1/3\)”

The theorem's actual equivalence is

> “All twelve wrong-spin probabilities can be made arbitrarily small at every small \(h>0\)”

These formulations can be read differently. The three-stage construction works exactly on the coordinate-axis probes. At a momentum with multiple nonzero components, its ordered product generally differs from the simultaneous Pauli exponential because the Pauli matrices do not commute.

The error criterion also discards a scalar hidden-output factor after undoing the spin rotation.

**Fix.** State explicitly in the abstract and summary that the equivalence concerns the specified four-probe spin test and its small-\(h\) quantifiers. Avoid implying a fixed finite realization of the full continuum propagator at all momenta.

### P1 — The first-partner experiment needs reference resetting or nondestructive access

**File and location:** `main.tex`, Theorem 16(c) and the contact-rule definition in §7.

The text proposes to

> “Pair a single unit-rest-mass two-row reference of unknown velocity \((\gamma,\mathbf h)\) successively with four fresh preparations”

The derivation uses the same reference four-momentum and squared rest mass for all four readings. The stated exchange law preserves the total current of a contacted pair. It need not preserve the reference subsystem after a crossing.

For example, a reference with rows \(e_0,e_1\) has unit squared rest mass. A positive-weight swap between its \(e_1\) row and an external \(e_0\) row leaves the reference with two parallel \(e_0\) rows and zero squared rest mass.

The algebraic cancellation is correct when the reference parameters are held fixed.

**Fix.** Require independently initialized identical reference copies, resetting between trials, or an explicitly nondestructive odds measurement. Include that premise in the physical-identification inventory.

### P1 — The experimental throughput premise is insufficiently specified inside Theorem 11

**File and location:** `main.tex`, §6, MLS confrontation and Theorem 11.

The derivation of \(F\ge29TQ/40\) uses the throughput calibration inequality \(IT\le vW\), with a positive conversion factor bounded by \(3\times10^8\) m/s. Theorem 11's parenthetical list of MLS budgets omits that condition. The preceding experimental discussion gives only an upper bound on \(v\).

Inventory, geometry and a quoted current reading alone cannot constrain the mathematical cut flux \(W\). Their connection is an additional physical identification.

**Fix.** Include \(0<v\le3\times10^8\) m/s, \(IT\le vW\), the orientation convention and \(TQ>0\) in the relevant hypotheses, or make \(S,F,d\) the independent mathematical premises of Theorem 11.

### P1 — Two useful Lorentz inequalities in Theorem 11(b) are asserted without derivation

**File and location:** `main.tex`, Theorem 11(b) proof.

The proof uses

\[
U-m\le(\gamma+h)(\rho-|\mathbf J|),
\qquad
\gamma U-\rho\le hm.
\]

Both are valid. They carry a material part of the frame-independent argument.

For the second, direct expansion yields

\[
h^2m^2-(\gamma U-\rho)^2
=h^2|\mathbf J|^2-(\mathbf h\cdot\mathbf J)^2\ge0.
\]

For the first, put \(j=|\mathbf J|\). At fixed \(\rho,j\), the expression \(U-\sqrt{U^2-\rho^2+j^2}\) is nonincreasing in its admissible argument. Its maximum occurs at \(U=\gamma\rho-hj\), giving

\[
U-m\le
\gamma\rho-hj-|\gamma j-h\rho|
\le(\gamma+h)(\rho-j).
\]

**Fix.** Include these derivations and the trivial zero-current case in the subsequent six-port proof.

### P1 — The asymptotic receiver statement needs precise region quantifiers

**File and location:** `main.tex`, Proposition 4(b).

The proof compares a late-time region defined in one chart with the weight assigned to the same event set in another chart. The transformed region generally spans multiple coordinate times in the second chart.

The phrase

> “weight on regions outside radius \((a+\epsilon)t_r\) vanishes along late times”

needs to cover those transformed regions. Decay on individual constant-time slices alone does not supply the required comparison.

**Fix.** Define the asymptotic cap for every relevant sequence of common regions whose minimum chart time tends to infinity and whose events lie beyond the specified enlarged cone. State the corresponding forward-weight quantifiers using the same region family.

### P1 — Direct contact grouping requires an additional measurement specification

**File and location:** `main.tex`, Theorem 14(b–c).

For the stated determinant contact rule,

\[
|x\wedge e_0|^2=|x_1|^2,\qquad
|x\wedge e_1|^2=|x_0|^2.
\]

The description of measuring both \(U\) and \(D_-\) “against \([1,0]\)” leaves the source of the up population or total normalization unspecified. The implementation sums amplitude components directly.

The theorem correctly labels direct grouping as an operational assumption. Its limiting fraction follows mathematically from that grouping.

**Fix.** Specify complementary references or an independent total-density measurement. Define the tag-sorted channels with the same precision.

### P1 — Numerical convergence and verification coverage are overstated

**Files and location:** `main.tex`, §3 and reproduction section; `README.md`; `model/engine.py`, `clock_free_discriminators` and `scalar_flight_network`; `model/TESTS.txt`.

There are several distinct issues.

- The three-arm paragraph reports an “observed max error \(1.18\times10^{-15}\)”. The fixture records `step_doubling_max_vec_err_all_three` as \(1.2479659782143753\times10^{-15}\). An aggregate maximum and a three-arm maximum can differ. The distributed fixture supplies no separate three-arm maximum with which to check the quoted figure.
- Step doubling is performed on the smaller grid. The larger-grid comparisons use selected final scores. The four-count step-doubling comparisons use the two \(2t\) output vectors, with no corresponding step-doubled \(t\) outputs in the code.
- Step-doubling differences are convergence diagnostics. Calling them verified errors relative to the exact propagator requires a separate error argument.
- The scalar-flight implementation tests the three nonzero probe axes at particular parameter values. It does not explicitly evaluate twelve probabilities for both devices, nor does it numerically establish the whole \(|a|\le1/3\) interval.
- The recoil-ladder fixture evaluates the expected \(8/9\) coefficient directly. It does not independently form the three invariant masses and their second difference. The moving-plane fixture similarly evaluates \(1-a^2\) without testing a conserved field and its boundary integrals.

**Fix.** Store individual convergence diagnostics, check all advertised exposures and probes, and distinguish analytic identities encoded as constants from independent numerical tests. Add direct numerical evolution-error bounds if certified accuracy is claimed.

The supplied benchmark scores themselves agree with the manuscript to the quoted precision.

### P1 — The consistency checker has substantial blind spots

**Files and location:** `check_paper.py`, `tests/test_adversarial.py`.

The checker is principally a collection of regular-expression matches and hard-coded fixture assertions. It does not generally extract numerical values from the relevant theorem and compare them computationally against the fixture.

Specific limitations include:

- A required expression elsewhere in the manuscript can satisfy a search intended for a particular theorem.
- Several manuscript values and fixture values are checked separately against literals.
- The theorem-header search requires at least twelve matched headers, and does not ensure that every theorem environment has a header.
- Tables are not individually parsed for provenance.
- Neither the projection condition in Theorem 6 nor the mathematical content of most proof steps is tested.

The nineteen supplied manuscript mutations are useful targeted regressions. Successful detection of those mutations would establish only the coverage of those particular alterations.

**Fix.** Scope checks to labeled theorem, equation and table environments. Parse numeric fields where feasible, compare them to generated values with explicit rounding conventions, and include mutations that leave another correct occurrence of the same expression elsewhere.

### P1 — The advertised reproduction package is incomplete in the supplied room

**Files and location:** `README.md`, `MANIFEST.txt`, `recognitionphysics-paper.sty`, `main.tex` reproduction section, `referee/CHANGELOG_REFEREE.md`.

The README advertises complete LaTeX sources, three verbatim referee reports and `SHA256SUMS`. The supplied manifest contains none of the three reports or `SHA256SUMS`. The style file requires local font files and `brand/recognition-physics-mark.pdf`, also absent from the manifest.

Furthermore, `reproduce.py` compares an exact serialized floating-point dataset hash while declaring broad Python-version compatibility. The supplied material provides no cross-platform evidence that the unrounded numerical diagnostics are byte-identical across supported Python and mathematical-library implementations.

**Fix.** Supply the advertised assets and archives or narrow the distribution description. Document the reference execution environment, and separate exact rational reproducibility from floating-point agreement within specified tolerances.

### P1 — Provenance and novelty language requires further qualification

**Files and location:** `main.tex`, §1, Theorem 11 and §9; `README.md`; `model/TESTS.txt`.

The claim that every table and dataset block carries an explicit provenance tag exceeds the literal implementation. The embedded arm and donor tables inherit theorem tags. Experimental geometry, detector normalization, repeated-reference preparation and the mathematical throughput identification are not individually inventoried with the same precision as the ten listed assumptions.

The text credits Trotter, Friedrichs and the experimental publications, and identifies the reversible-pair rule as inherited from the cited preprint. This is appropriate. The broader claim “New here are” cannot be verified from the supplied bibliography and source texts. In particular, the relationship between the scalar-flight construction and the established literature on discrete spin evolution deserves a more substantive comparison.

**Fix.** Distinguish inherited tags from explicit tags, expand the operational-premise inventory, and provide appropriate prior-work comparisons before asserting priority.

### P2 — Rounding, labeling and presentation

**Files and locations:** `main.tex`, §§5–7; `model/TESTS.txt`; `recognitionphysics-paper.sty`.

- The MLS formula evaluated at the adopted allowances gives \(8503/36=236.194444\ldots\) pA. The fixture's \(236.194\) and manuscript's \(236.19\) are appropriate rounded values. `model/TESTS.txt` writes \(I\le236.194\) as though the rounded-down formula were itself the proved upper bound. Use \(I\le8503/36\) or an outward-rounded bound. The \(241\) pA exclusion is unaffected.
- The E821 contradiction is more clearly displayed as \(33.32\le aD\le a^2T+(1-a^2)\varepsilon\le33.26275\). The existing mixed-direction chain obscures the argument.
- The six-port figure uses a pointwise \(\eta\) axis to illustrate an integrated conclusion. Its caption should identify the integrated density-weighted ratio explicitly.
- In Theorem 11(c), `\mathrm{code}_6` appears without definition despite the previously defined map \(C\).
- Theorem 14(c) uses \(U'\) and \(D_-'\) for quantities that appear to be quadratic coefficients. Literal first derivatives of the intensities at the node vanish. Define the coefficients explicitly.
- The arXiv hyperlink macro constructs `https://arxiv.org/hep-ex/0602035` for the E821 citation. Use the standard `/abs/` path. I could not test the link.
- The style file contains a legacy branding comment referring to “Recognition Science” and an unrelated logo-source domain. The adversarial tests also retain internal issue identifiers. No forbidden-brand inventory was supplied, so their presence can be reported without inferring a violation.

I found no explicit Lean or proof-assistant invocation in the supplied scientific manuscript, and no explicit AI-model identifier in its mathematical arguments.

## 4. What is solid

### 4.1 Sequential generator and radar inequality

Expanding each factor of the ordered one-cycle operator at fixed momentum gives

\[
U_h=I-\mathrm ih\sum_j p_j\sigma_j+O(h^2).
\]

The cycle lasts \(3h\). Therefore its leading generator per unit time is

\[
\frac13\boldsymbol\sigma\cdot\mathbf p.
\]

The factor is correct. The order of the three legs affects higher-order terms.

For the radar bound, suppose \(a<1\). The first chart gives

\[
t+z\ge(1-a)t,\qquad t-z\le(1+a)t.
\]

The second chart gives

\[
(1-a)r^2(t+z)\le(1+a)(t-z).
\]

Combining them yields

\[
(1-a)^2r^2\le(1+a)^2,
\]

and hence

\[
a\ge\frac{r-1}{r+1}.
\]

The proposed equality displacement works. At \(r=4\), the sharp lower bound is \(3/5\). The cyclic-time argument for the radial stride bound also holds for partial first and last legs.

**Check result:** All signs and factors hold.

### 4.2 Independent reconstruction of the dark-fringe result

The interaction contribution to the origin amplitude has momentum-independent column sums because each recoil is a permutation of the finite momentum torus. For each fixed incoming occupation and spin label, the joint-node condition therefore eliminates that contribution.

The derivative of the remaining amplitude is

\[
\mathrm i\sum_{\mathbf p}
(\mathbf p\cdot\mathbf x-at\,\boldsymbol\sigma\cdot\mathbf p)
\psi_0(\mathbf p).
\]

The two occupied spin-up momenta give

\[
\frac{\mathrm i}{\sqrt2}(2-1)(z-at).
\]

The inclusive leading probability is consequently

\[
\lim_{u\to0}\frac{V}{u^2}\Pr(\mathrm{origin};u)
=\frac12(z-at)^2.
\]

The \(V\) normalization and factor \(1/2\) are correct.

For the boosted gradient, set

\[
A=\partial_x\psi_1-\mathrm i\partial_y\psi_1,\qquad
C=\partial_x\psi_0+\mathrm i\partial_y\psi_0.
\]

The bare equation gives

\[
t_0=-\frac{z_0+A}{3},
\qquad
t_1=\frac{z_1-C}{3},
\]

where \(t_s,z_s\) denote the respective derivatives.

Substitution into the bright and moving amplitudes gives

\[
\begin{aligned}
B_0&=z_0-\frac14 A,&
M_0&=\frac23z_0-\frac12A,\\
B_1&=\frac32z_1-\frac14 C,&
M_1&=\frac53z_1-\frac12C.
\end{aligned}
\]

Eliminating the longitudinal derivatives yields

\[
B_0=\frac32M_0+\frac12A,\qquad
B_1=\frac9{10}M_1+\frac15C.
\]

The squared coefficient sums are

\[
\frac94+\frac14+\frac14=\frac{11}{4},
\]

and

\[
\frac{81}{100}+\frac4{100}+\frac4{100}
=\frac{89}{100}.
\]

Cauchy–Schwarz and summation over hidden labels prove the sum inequality.

For individual settings, the three relevant operator norms are \(3/2,1/2,1/2\). Thus

\[
\|\mathbf B\|
\le\frac52\max(\|\mathbf M\|,\|\mathbf X\|,\|\mathbf Y\|),
\]

which proves the \(4/25\) fraction after squaring. The supplied equality witness gives exactly \(B_0=5/2\), \(M_0=1\) and unit transverse signals.

The \(a=1\) doubled-momentum example also works because the boosted null phase satisfies \(z'-t'=(z-t)/2\). Doubling the two prepared momenta restores their free phases.

**Check result:** Every sign, factor and normalization in these results holds. The leading-order interacting statement and the exact free statement have appropriately different scopes.

### 4.3 Independent reconstruction of the clock-free margins

For the three-arm free evolution, the relative energy gaps give

\[
P_0=\frac{1+\sin((1-a)t)}3,\quad
Q_0=\frac{1+\sin(2t)}3,\quad
R_0=\frac{1-\cos(2t)}3.
\]

The signs follow from the \(+\mathrm i\) combinations in the two interference measurements.

Direct spin flips exclude a first-order interaction between the three selected spin-up arms. The endpoint interaction norms are bounded by \(1/16\). A second-order Duhamel estimate gives \(t^2/512\) per matrix element and \(3t^2/512\) per selected amplitude.

For a probability built from two such amplitudes, the numerator amplitude error is at most \(6t^2/512\). Its free magnitude is at most two, so the probability error is bounded by

\[
\frac16\left(4\frac{6t^2}{512}
+\left(\frac{6t^2}{512}\right)^2\right)
\le\frac{5t^2}{512}
\le\frac{t}{64}.
\]

The resulting score coefficients are

\[
\frac1{64}
-\frac1{13}\left(\frac5{12}-\frac1{32}\right)
=-\frac{35}{2496},
\]

and

\[
\frac5{36}-\frac1{64}
-\frac1{13}\left(\frac43+\frac1{32}\right)
=\frac{137}{7488}.
\]

Both exceed the claimed magnitude \(1/80\). The error multiplier \(15/13\) is correct.

For the recoil bit, the free energy differences are

\[
d_U=a-1,\qquad d_V=3a-1.
\]

The signed first-order amplitude is

\[
-\mathrm i\frac b{256}e^{-\mathrm itE_f}
\int_0^t e^{-\mathrm i(E_i-E_f)s}\,ds.
\]

The negative exponent and signed coupling are correct.

On the actual photon-number-preserving truncations, the third-order remainder is bounded by

\[
\frac{t^3}{6}(2g)(6g)(6g)=12g^3t^3.
\]

The resonance and off-resonance estimates then give the displayed lower bound

\[
g^2t^4\frac{2-t^2/144}{576}
>\frac{g^2t^4}{1200}.
\]

For the positive-spectrum test, the Gershgorin estimate is

\[
\min_{N\ge0}\left(N+\frac1{48}-\frac{N+2}{128}\right)
=\frac1{192}.
\]

The two transition gaps are

\[
d_P=\frac78a-1,\qquad
d_Q=-\frac78a-1.
\]

From \(\sin(2u)=2\sin u\cos u\),

\[
4S_d(t)^2-S_d(2t)^2=d^2S_d(t)^4.
\]

After the quoted probability-error estimate, the two conservative normalized score bounds recompute to approximately

\[
-0.092813,\qquad +0.040127.
\]

Multiplication by \(15/34\) converts \(1/30\) into \(1/68\). The four score coefficients have absolute sum \(11/2\), giving the frequency tolerance \(M/374\).

The fixtures give the expected rounded benchmark scores:

| Quantity | Fixture | Manuscript | Assessment |
|---|---:|---:|---|
| Three-arm \(S(1)\) at \(t=1\) | \(-0.05964487\) | \(-0.059645\) | Agrees |
| Three-arm \(S(1/3)\) at \(t=1\) | \(0.14645981\) | \(0.146460\) | Agrees |
| Positive-spectrum Gershgorin minimum | \(0.01302083\) | \(0.013021\) | Agrees |
| \(F_4(1)\) at \(t=\pi/4\) | \(-5.82728687\times10^{-7}\) | \(-5.827\times10^{-7}\) | Agrees |
| \(F_4(1/3)\) at \(t=\pi/4\) | \(8.61357455\times10^{-7}\) | \(8.614\times10^{-7}\) | Agrees |

**Check result:** The displayed margins survive independent algebraic reconstruction for the specified Hamiltonians. The arbitrary-projection extension fails as detailed in Section 3.

### 4.4 Scalar-flight ceiling and eight-diagonal device

I checked the remaining-duration telescoping argument. The external identity inputs contribute trace two, the terminal weight vanishes, and the internal edge contributions have the required duration factor. Zero-duration edges do not affect these budgets.

The resulting quadratic inequality

\[
X_j^2\le2\sqrt2hX_j+2h^2
\]

has the positive-root bound \(X_j\le(\sqrt2+2)h\). Its square is strictly below \(12h^2\).

The mixed-probe overlap identity, rank-one Bloch-vector estimate and quadratic phase remainder yield the separate contributions

\[
2h,\qquad \sqrt{72}h^2,\qquad 3h^2.
\]

Their sum is below \(2h+15h^2\).

The right-multiplied rotation used in the trace argument is essential and correct. For the supplied noncommuting example \(F_0=F_1=\sigma_z\), \(j=1\), the right-multiplied trace is \(2\mathrm i\sin x\), whereas the left-multiplied expression gives its negative.

At \(h=0.1\),

\[
5.4\sin(0.1)\simeq0.53910045>0.5375.
\]

The resulting individual probability bound is

\[
\frac{(1/160)^2}{3}=\frac1{76800}.
\]

The limiting argument gives \(6|a|\le2\), and the three-stage construction attains the permitted coefficients on the four probes.

For the eight-diagonal device, summing the projector products gives unit launch Gram matrix and the stated ordered product of exponentials. The incoming cross term vanishes because each final \(z\)-projector annihilates one input spin. The outgoing overlap is \(-\mathrm i\sin(h/\sqrt3)\). Multiplication by the superposition coefficient \(\mathrm i\) produces the positive defect \(2\sin(h/\sqrt3)\).

**Check result:** The mathematical ceiling and counterexample hold within the stated probe architecture. The fixture values agree.

### 4.5 Independent reconstruction of the storage-ring bounds

For a complete turn, interval invariance and \(m_i\le a\tau_i\) give

\[
d_i^2+(1-a^2)\tau_i^2\le t_i^2.
\]

The exact difference

\[
d_i^2+(1-a^2)\tau_i^2
-\big(ad_i+(1-a^2)\tau_i\big)^2
=(1-a^2)(d_i-a\tau_i)^2
\]

is nonnegative. Summing the resulting linear inequality and using the net-return estimate gives

\[
aD\le a^2T+(1-a^2)\varepsilon.
\]

At the conservative E821 values,

\[
0.85(39.2)=33.32,
\]

whereas

\[
0.85^2(46)+(1-0.85^2)(0.1)=33.26275.
\]

The contradiction is valid. Monotonicity of the cap hypothesis excludes all smaller caps as well.

For sequential strides, expansion of the proposed quadratic remainder gives exactly

\[
\frac{2}{75}w^2+\frac83hw+\frac23h^2.
\]

The final distance ceiling is

\[
\frac35(46)+\frac{16}{15}(0.1)
+\frac{16}{5}(3.2)
=\frac{2846}{75}<39.2.
\]

For MLS, integration of the weighted divergence relation gives the three budgets

\[
\int K^s\ge L(W-Q),\qquad
\int\rho\le TQ,\qquad
\left|\int\mathbf J\right|\le2DQ.
\]

Applying the tangent inequality to the current cap gives

\[
a\alpha L(W-Q)\le
\big(a^2T+(1-a^2)2D\big)Q.
\]

With the stipulated positive throughput conversion and adopted allowances,

\[
I_{\max}(a)
=27500\left[
\frac1{30000}
+\frac a{40}
+\frac{1-a^2}{12000a}
\right]\ \mathrm{pA}.
\]

At \(a=1/3\),

\[
I_{\max}
=27500\frac{773}{90000}
=\frac{8503}{36}\ \mathrm{pA}
\simeq236.19444\ \mathrm{pA}.
\]

The relaxed bound \(240.625<241\) pA follows. At \(a=0.70\), the same expression gives approximately \(483.836\) pA, below the adopted \(500\) pA floor. The quoted larger quadratic root \(0.723746\) agrees with the supplied fixture.

**Check result:** All central signs and coefficients in both storage-ring inequalities hold. The experimental identifications remain independent premises.

### 4.6 Hidden-sector bounds

The incoherent-split contradiction has a positive numerical margin. With complementary integrated density at most \(TQ/3\), the left-hand side is bounded below by

\[
\left(\frac{47}{120}\right)^2
=0.15340277\ldots,
\]

while the larger endpoint of the convex upper bound is

\[
\frac4{81}+\frac89\left(\frac{101}{300}\right)^2
=0.15013333\ldots.
\]

The reverse Lorentz Cauchy–Schwarz step is valid for the integrated future-causal slow current. The mean-speed proof also works using the two inequalities derived in Section 3.

For the six-port embedding, each pair of signed ports has squared norm \(\|r\|^2\). Thus \(C^\dagger C=3I\). The three signed differences are precisely the Pauli expectation components, including the sign of the \(y\) component.

The cubic identity expands correctly:

\[
(3-w)(6+2w+w^2)=18+w^2(1-w).
\]

Its weighted quadratic estimate gives

\[
7|\mathbf J(f)|\le3N(f)+18N(f-g).
\]

The saturation example has

\[
N(f)=\frac{153}{49},\qquad
|\mathbf J(f)|=\frac{81}{49},\qquad
N(f-g)=\frac6{49},
\]

and indeed

\[
7(81)=3(153)+18(6)=567.
\]

The coefficient \(18\) is sharp with the other coefficients fixed.

Finally,

\[
\frac{7(14/25)-3}{18}=\frac{23}{450}.
\]

The correct interpretation is an integrated squared distance to the specified subspace. Neither the fraction of particles occupying distinct dynamical sectors nor a pointwise lower bound follows automatically.

**Check result:** The principal hidden-sector inequalities are sound.

### 4.7 Continuum representation and five-row imitation

The conservation proof correctly cancels pointwise Hermitian mixing. The shrinking-ball energy estimate is a standard symmetric-hyperbolic argument, appropriately acknowledged. The converse example uses \(V=0\) and invalidates the proposed uniform smaller cone whenever a kinetic coefficient exceeds it.

In tilted coordinates,

\[
\partial_{y_0}=\partial_t+\frac53\sum_j\partial_{x_j},
\qquad
\partial_{y_j}=-\frac43\partial_{x_j}.
\]

Together with \(\tilde J^j=(5\rho-3J_j)/4\), these give exactly the original divergence. The constant Jacobian does not affect the vanishing flux condition.

For the representation theorem,

\[
R=\mathrm i(\partial_t+\boldsymbol\sigma\cdot\nabla)\psi
\]

gives \(2\operatorname{Im}(F^\dagger R)=0\). Complex polarization yields the required Hermitian pairing. Surjectivity of evaluation implies \(\ker F\subseteq\ker R\), which justifies the factorization \(R=VF\) and uniqueness of \(V\).

For the slower family,

\[
\mathrm i(\partial_t+\boldsymbol\sigma\cdot\nabla)
e^{\mathrm ikz}e^{-\mathrm iak\sigma_zt}b
=(a-1)k\sigma_z\psi.
\]

Its residual potential has the correct sign.

The five-row map preserves density since \(a+2c^2=1\), and its paired extra rows have cancelling currents. The direct-grouping bright-limit equation gives

\[
(1-a)\|v_\uparrow\|^2
=(1+a)\|v_\downarrow\|^2,
\]

hence the opposite-hand fraction \((1-a)/2\).

The duplicate-cloud ratio is

\[
\frac{1-a^2}{2},
\]

which equals \(4/9\) at \(a=1/3\).

**Check result:** These are valid representation and discrimination results with the stated preparation and readout restrictions. The five-row construction reproduces the same-\(a\) free intensity. It does not establish equality of all spacetime intensities between \(a=1/3\) and \(a=1\).

### 4.8 Recoil ladder, screen, plane, partner and donor identities

The second-difference result follows by expanding

\[
D(j)=D(0)+2(agE(0)-gP(0))j
+(a^2-1)g^2j^2.
\]

The offsets cancel in the specified combination. Constant \(D\) at all three steps forces \(a=1\) under \(a\ge0\), and then \(E(0)=P(0)\).

The upper-step inequality gives the claimed deficit directly. Starting-point causality is necessary for the subsequent lower bound on \(E(0)\), and the text now states it.

For the screen construction,

\[
E_A-E_B=6-\frac{17}{3}=\frac13,\qquad
P_A-P_B=2-1=1.
\]

The hidden-energy cost equals \(8/9\), and the odds ratio is \(17/15\). The normalized visible matrices are equal.

For the moving plane, integration by parts gives

\[
V=P-fL\int_{z=0}J_z\,dA
+afL\int_{z=0}\rho\,dA-aE,
\]

so \(P-aE=T+V\) has the correct boundary sign. The additional total-energy premise yields the stated unseen-sector identity.

The reference odds give

\[
H-L=2g(a\gamma-h_z),\qquad
U+V=4g\gamma,\qquad V-U=4gh_z.
\]

These imply the proposed recovered \(a\) and the five-reading affine score. The absolute coefficient sum is \(22\). At speed \(3/5\), the \(a=1\) difference becomes half its laboratory value, and the \(a=1/3\) difference changes sign with unchanged magnitude.

Finally, the donor residual satisfies

\[
p-ag=|p-g|>0.
\]

For \(p>g\), this forces \(a=1\). For \(0<p<g\), it forces \(p=(1+a)g/2\). A positive-weight active contact cannot produce the required nonzero parallel null residual in one contact. The independent intermediate row construction supplies the two-contact realization. The one-contact backward construction is also valid.

**Check result:** The identities, factors of two, and existential donor constructions hold. Their applicability to a physical exchange process depends on the stipulated energy, contact and reference rules.

## 5. Confidence

These are subjective probabilities based exclusively on the supplied texts and independent algebraic checks. They are not experimental confidence intervals.

| # | Probability | Reason |
|---|---:|---|
| 1 | 99.99% | Direct first-order expansion of the specified ordered product. |
| 2 | 99.9% | Independent derivation and equality constructions establish the sharp stated constants. |
| 3 | 95% | The material invariants are exact. The receiver proof works under the needed uniform late-region reading. |
| 4 | 99% | The finite-model signs and margins recompute correctly under number-preserving projections. The broader projection assertion has confidence below 1%. |
| 5 | 99.5% | The telescoping budgets, trace estimate, finite numerical contradiction and axis constructions agree. |
| 6 | 90% | The conditional E821 exclusion is mathematically strong. The assumed correspondence between peak recurrence and the required transport history is unverified here. |
| 7 | 70% | The conditional MLS arithmetic is strong. The low-current calibration transfer and metering-window identification lack independent verification. |
| 8 | 99% | Given the stated integral budgets and representation, the inequalities and saturation example withstand reconstruction. |
| 9 | 99.9% | The energy estimate, polarization argument and explicit slower counterexample are mutually consistent. |
| 10 | 99% | The embedding, limiting fraction and twin formula are algebraically sound. Operational discrimination remains conditional. |
| 11 | 99% | The finite differences, causal inequalities, screen witness and integrated boundary identity recompute correctly. |
| 12 | 98% | The odds and donor algebra check out under constant reference parameters and freely prepared partners. |

**Overall confidence: 94%.** This number concerns the proposition that the manuscript's principal conditional mathematical results survive independent scrutiny with the scope restrictions identified in this report. It does not represent confidence that the proposed exchange physics describes nature, that the experimental identifications have been established, or that every sentence in the paper is correct.

## 6. What would change my mind

### Toward a stronger verdict

1. Restrict the projected Duhamel estimate to a mathematically sufficient class and demonstrate explicitly why the actual positive-spectrum projector belongs to it.
2. Add the missing sharpness witness, common-region quantifiers, reference-reset premise and complete throughput assumptions.
3. Supply an independently reproducible numerical record with per-grid and per-exposure convergence tests, explicit rounding policies and additional boundary cases.
4. Provide the experimental source extracts and measurement records needed to establish the E821 transport interpretation and MLS window, charge inventory, losses, current calibration and uncertainties.
5. Demonstrate an operational realization of at least one clock-free discriminator, including preparation feasibility, detector calibration, statistical precision and exposure control.

The first three would substantially strengthen the mathematical and computational verdict. The last two would strengthen the physical and engineering verdict.

### Toward rejection

1. An admissible counterexample to a discriminator using the actual number-preserving Hamiltonian and specified measurements.
2. A finite network satisfying the full cross-momentum Gram conditions and violating the small-probe ceiling.
3. A future-causal flux satisfying all the mathematical MLS hypotheses and integral budgets while violating the claimed leakage bounds.
4. Experimental evidence that the adopted transport, calibration or metering premises fail in the cited runs.
5. Failure of the supplied engine to regenerate the central benchmark scores under a documented execution environment.

The existing projection counterexample is sufficient to reject that particular uniformity claim. It does not justify rejecting the remaining independent theorems.

## 7. Not checked

- I read the supplied manuscript, style file, manifest, engine, fixtures, verification targets, consistency checker, adversarial tests, reproduction runner, README, dependency statement, license and revision log.
- No extracted PDF text or rendered PDF was supplied. I could not check compilation, actual typography, graphical clipping, pagination or hyperlink behavior.
- I did not execute Python, regenerate the fixtures, verify file hashes, reproduce the reported floating-point convergence diagnostics, or run the nineteen manuscript mutations and ten solver checks. An executable environment and the original files would be required.
- I did not independently verify the cited publications, page and figure references, reported experimental measurements, DOI resolution, or the publication history of the exchange model. The source publications or relevant extracts would be required.
- The underlying E821 monitor traces, MLS calibration and loss records, and exact low-current integration window were unavailable.
- I could not inspect the three referee reports advertised in the README and revision log. Their claimed contents and completeness remain unchecked.
- I could not establish priority for the claimed new results from the supplied bibliography alone. A literature review covering the relevant discrete spin evolution, transport inequalities and exchange constructions would be needed.
- No list of forbidden brand strings was supplied. I could identify explicit branding and internal project references, but could not certify compliance with an unspecified exclusion list.
- No physical apparatus specification, trial counts, detector noise model or independent experimental implementation was supplied for the proposed discriminators. Their practical sensitivity and engineering feasibility remain unverified.
