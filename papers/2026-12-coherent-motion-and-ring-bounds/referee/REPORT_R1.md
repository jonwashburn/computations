<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:51:35.448066+00:00, input_sha256=770f296f283155311c2f2d8dd4fbd4993b7ed9286128425bff17623ab2476bff -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several useful conditional inequalities, particularly the complete-turn storage-ring bound, the current-meter bound, and the finite-gradient dark-fringe comparison at \(a=1/3\). The scalar-flight ceiling and the finite-apparatus discrimination margins also appear mathematically sound under suitable precise definitions, although their supplied proofs need completion. The most important problem is that the tilted-box theorem establishes a unit-speed *representation* of a family of histories, while the manuscript claims that it establishes the physical kinetic coefficient uniquely. An explicit family of histories satisfies the stated openness hypothesis and simultaneously admits arbitrary slower kinetic coefficients. Further false statements, incomplete proofs, and substantial overclaims about computational verification preclude acceptance of the manuscript as submitted.

## 2. Claims

I distinguish mathematical consequences from the physical premises required to apply them. The numbering below is used in Section 5.

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Three successive equal-duration Pauli translations give the leading isotropic kinetic coefficient \(1/3\), unchanged relative to light by a common clock rescaling. | ARGUED, ASSUMED | `main.tex`, Introduction | Correct to first order in the leg duration at fixed momentum, assuming the specified Pauli translations, equal leg durations and an independently calibrated light speed. The microscopic law is an explicit premise. The coefficient alone does not establish a radial transport cap of \(1/3\). |
| 2 | The two-observer minimax inequality, finite-node recoil cancellation, \(1/9\) dark-response bound and carried-frame invariance hold. | PROVED | Radar theorem, recoil-cancellation lemma, five-setting theorem, material-frame proposition (a) | The minimax result requires \(r\ge1,t>0\) and the two stated longitudinal caps. Cancellation requires a finite periodic momentum space, a joint node in every spin and occupation channel, and momentum-independent interaction column sums. The contrast theorem requires the displayed boost, \(a=1/3\), finite labels, the bare gradient equation and inclusive quadratic detection. The material-frame result assumes the prescribed positive null reference coordinates and their joint transformation. These assumptions support the restricted results. The abstract goes further. |
| 3 | The three clock-free discriminators have the advertised uniform margins and the projected Hamiltonian has a positive spectral floor. | ARGUED, with a PROVED spectral bound under the intended coupling | Clock-free discriminators section | The three-arm argument contains an arithmetic error. The recoil and four-count arguments omit essential uniform estimates. I recover their margins using the coupling implemented in `engine.py`, the stated finite grids and cutoffs, the specified preparations, \(|b|\le1\), and the stated exposure windows. The positive-floor argument additionally requires \(a\ge1/3\), the offset and strictly positive branch projection. Strict discrimination requires nonzero exposure and, for the recoil tests, nonzero coupling. |
| 4 | Cross-momentum isometric scalar-flight networks have the sharp small-probe ceiling \(|a|\le1/3\), while the eight-diagonal construction attains \(1/\sqrt3\) without that condition. | ARGUED for the general obstruction, PROVED for the constructions | Scalar-flight network and eight-diagonal theorems | The obstruction requires normalized common inputs, complete terminal outputs, finite scalar flights, consistent departure-to-arrival phases, total duration one, speeds at most one and joint Gram conservation at every vertex. The proof omits two substantial estimates, both recoverable. The explicit constructions work on the four probes. The eight-diagonal product is unitary at every momentum. |
| 5 | A four-segment complete return satisfies the stated speed-cap and ordered-stride inequalities, including pointwise exclusion of unsupported coherent routes. | PROVED | Complete-turn ring theorem | Requires nonnegative segment durations and distances, the segment and total interval identities, common frame within each route, return error at most \(\varepsilon\), and either \(0\le a\le1\) with \(m_i\le a\tau_i\), or the two stride inequalities with \(h_i\ge0\). The amplitude extension requires an ordinary well-defined integral whose factored route amplitudes vanish outside admissible support. The proof is sound. |
| 6 | The signed throughput of a closed tube obeys the open-interval current-meter inequality in any one inertial background. | PROVED subject to minor domain qualifications | Open-interval current-meter theorem | Requires a regular tube and periodic embedding, \(C^1\) flux, nonnegative density, matching ends, zero lateral flux, nonpositive divergence, finite inventory, bounded laboratory coordinates, the longitudinal length lower bound, and the stated single-frame causal speed inequality. The integration argument works, with the regularity qualifications in Section 3. |
| 7 | The E821 and MLS observations instantiate those inequalities and exclude the quoted universal transport caps. | IDENTIFIED, ASSUMED | Both experimental confrontation subsections | The geometry, conversions and conservative numerical consequences are consistent with the supplied inputs. Bunch propagation through the quadrants, actual initial inventory, common measurement window, one-sign current and optical calibration transfer are physical identifications. Several are explicitly acknowledged. Tagged longitudinal transport and simultaneous calibrated inventory/current measurements would test them. |
| 8 | The MLS budgets imply an incoherent fast share above \(1/3\), a boosted mean speed above \(14/25\), and a six-port squared-distance floor above \(23/450\). | PROVED for the six-port algebra, ARGUED for parts of the integrated argument | Hidden fast-sector theorem | Requires the stated MLS budgets, future-causal currents, a single slow-sector frame for the incoherent split, and for the coherent bound a finite six-port representation with the specified density and signed-axis currents, equal-split Pauli comparison vectors and integrable densities. The bounds are recoverable. Their interpretation as the amount of a physically fast coherent sector requires an additional identification. |
| 9 | The coupled spinor system has the stated sharp \(C^1\) domain-of-dependence equivalence for a prescribed potential. | PROVED for sufficiency, ARGUED incorrectly for necessity | Sharp \(C^1\) domain-of-dependence theorem | Conservation and sufficiency hold for finite families, real constant coefficients, Hermitian local mixing, common prescribed potential, \(C^1\) solutions, \(c>0\) and \(\max_l|a_l|\le c\). The converse changes the prescribed potential and the quantification over solutions. |
| 10 | Tilted-box conservation and local openness uniquely force the physical kinetic speed to be one. | PROVED for a narrower representation theorem, ARGUED incorrectly for coefficient identification | Tilted-box theorem | For a complex linear space of \(C^1\) histories with surjective evaluation at every event, vanishing net flux of the specified unit-coefficient current gives a unique pointwise Hermitian residual potential **for the chosen unit derivative operator**. The current and the derivative operator already contain the unit coefficient. Openness of values does not independently identify it. |
| 11 | A five-row encoding imitates the specified slower free pulse and has the stated direct-spin and twin-contact signatures. | PROVED for the encoding and algebraic signatures, ARGUED for calibration and reachability | Five-row imitation theorem and following paragraph | For \(0\le a\le1\), the displayed encoding, the stated component grouping and nonzero density give the advertised currents and ratios. The direct-pulse limit additionally requires \(C^1\) conservation, a joint zero and the four quadratic directional matches. The general calibration-transfer claim lacks definitions and a complete proof. |
| 12 | The recoil ladder, screen bypass, moving-plane, first-partner and donor results follow under the hypotheses given. | PROVED for several algebraic identities, ARGUED or ASSUMED for the remaining claims | Final mathematical section | The quadratic second difference, top-step deficit, reference-velocity cancellation and donor residual equation are sound under their stated algebraic premises. Additional causality, normalization, exchange-probability and boundary assumptions enter several claimed consequences. The moving-plane implication as stated is false. |

## 3. Problems

### P0 (stop-ship)

**P0.1 — The claimed identification of unit kinetic speed does not follow.**  
`main.tex`, abstract, tilted-box theorem, Introduction and scope section.

The abstract says that “continuum tilted-box conservation forces unit speed \(a=1\) with a unique local Hermitian potential when all local row amplitudes are independently preparable.”

The proof instead defines
\[
R(\psi)=i(\partial_t+\boldsymbol{\sigma}\cdot\nabla)\psi(x)
\]
and proves \(R(\psi)=V(x)\psi(x)\). The unit coefficient has already been selected in this definition and in the definition of the current.

Take one spinor label, any \(0<a<1\), a fixed real \(k\ne0\), and the complex vector space
\[
S=\{\psi_b(t,\mathbf x)=e^{ikz}e^{-iak\sigma_z t}b:
b\in\mathbb C^2\}.
\]
Evaluation at every event is invertible as a function of \(b\). This is precisely the stated local openness. Every history satisfies the slower free equation
\[
(\partial_t+a\boldsymbol{\sigma}\cdot\nabla)\psi_b=0.
\]
The unit-coefficient density and current are spatially constant, and the density is time independent, so the stipulated divergence vanishes. Meanwhile
\[
i(\partial_t+\boldsymbol{\sigma}\cdot\nabla)\psi_b
=(a-1)k\sigma_z\psi_b.
\]
The potential on the right is Hermitian and is the unique potential for that derivative operator.

Thus the mathematical representation theorem works exactly as proved, even when the histories arise from a slower free kinetic law.

**Fix:** State the representation theorem separately. To identify the kinetic coefficient, add a justified condition on spatial derivatives at fixed field value, an independently specified potential, or another observable distinguishing the two representations. Explain the independent physical basis for the stipulated unit-coefficient current.

**P0.2 — The abstract's universal dark-fringe claim is false.**  
`main.tex`, abstract, five-setting theorem and material-frame discussion.

The abstract claims that at least \(1/9\) must enter a dark setting “unless \(a=1\).” The theorem explicitly imposes “the bare local spin equation at \(a=1/3\).”

For a general proposed \(a\), boost the moving zero \((1,a)\) by \(r=2\). Its new time and longitudinal coordinates are
\[
\left(\frac{5+3a}{4},\frac{3+5a}{4}\right).
\]
Choose an allowed pure-up gradient with \(u_z=1,\ u_t=-a,\ u_x=u_y=0\). The moving and reference amplitudes are respectively
\[
M=\frac{3(1-a^2)}4,\qquad B=\frac{5-3a}{4}.
\]
The two transverse signals vanish. At \(a=9/10\),
\[
\frac{|M|^2}{|B|^2}=\left(\frac{57}{230}\right)^2<\frac19.
\]
The ratio tends to zero as \(a\to1\).

**Fix:** Restrict the published \(1/9\) margin to the tested \(a=1/3\) law. Any broader qualitative exclusion must be stated and proved with its own coefficient dependence.

**P0.3 — The moving-dark-plane theorem omits an indispensable hypothesis.**  
`main.tex`, screen bypass and moving-plane theorem (b), `engine.py`, `recoil_passing_partners_transfer`.

The integration argument gives
\[
\Delta T+\Delta V=\Delta P-a\Delta E.
\]
The claimed conclusion is
\[
\Delta T_{\rm unseen}+\Delta V_{\rm unseen}
=(1-a^2)\Delta P.
\]
This requires \(\Delta E=a\Delta P\) for the **total** preparations, or an equivalent additional premise. Unit norms and a stationary visible density do not imply that relation for unseen currents.

For example, adding a constant future-causal unseen current to only one preparation maintains conservation and leaves its visible preparation unchanged. A constant unseen density at rest contributes \(\Delta P=0\) and nonzero \(\Delta E\). It violates the claimed implication for \(a>0\).

The additional two-window claim introduces \(\Delta R\) without defining it or proving the bound. The engine assigns `unseen_sum_a13 = 1 - a13 ** 2` and `two_window_floor_a13 = Fraction(2, 3)`. Neither assignment checks the missing physical or analytical implication.

**Fix:** Define the integration region, \(f,E,P\), transverse boundary conditions and all window variables. State and justify the total energy-momentum relation separately. Supply the two-window proof or remove that result.

**P0.4 — The domain-of-dependence converse has incorrect quantifiers.**  
`main.tex`, sharp \(C^1\) domain-of-dependence theorem (b).

The statement concerns two solutions with “the same prescribed \(V\).” Its converse says “set \(V=0\).” That establishes a counterexample within the class of possible potentials. It does not prove necessity for an already prescribed potential, nor for an arbitrary particular pair of solutions.

Identical solutions give a trivial counterexample to the pairwise reading. Even under a universal reading over all solution pairs for fixed \(V\), no regularity or existence premise on \(V\) is stated. For example, the Hermitian potential \(V(t)=\mathbf1_{\mathbb Q}(t)I\) admits only the zero \(C^1\) solution, by continuity of the differential expression and the two dense sets of times. The dependence property is then vacuous at every speed.

**Fix:** Quantify the sharpness assertion uniformly over the class of permitted potentials and solution pairs. The supplied free solution establishes necessity for that version. A fixed-potential theorem needs stronger hypotheses and a corresponding proof.

**P0.5 — Two explicit arithmetic or directional errors survive the verification package.**  
`main.tex`, three-arm sign proof and first-partner theorem (c). `engine.py`, `recoil_passing_partners_transfer`.

The three-arm proof prints
\[
\frac5{36}-\frac1{64}
-\frac1{13}\left(\frac43+\frac1{32}\right)
=\frac{131}{7488}.
\]
The correct numerator is \(137\). The resulting lower bound is stronger than required, so this error does not defeat the discriminator.

The first-partner theorem says the \(a=1\) difference “rises by \(+\frac12\Delta_{\rm lab}\).” Direct substitution gives
\[
H-L=2g(5/4-3/4)=g
=\frac12\Delta_{\rm lab}.
\]
It decreases by half. The code correctly asserts `dmov_a1 - 0.5 * dlab_a1` is approximately zero. The fixture gives the corresponding decrease from 2 to 1.

**Fix:** Correct both statements and add checks of the intermediate rational identities and directional prose. The strict intermediate inequalities in the sign proof also require \(t>0\).

**P0.6 — The written photon Hamiltonian does not unambiguously specify the verified operator.**  
`main.tex`, finite-apparatus Hamiltonian definition. `engine.py`, `build_axial_sector`.

The manuscript writes the creation interaction as \(\sqrt{n_q}\,a_q^\dagger\). The program inserts a single factor \(\sqrt{n_q+1}\) for creation from occupation \(n_q\). With conventional normalized bosonic creation operators, an additional occupation square root changes the matrix elements. Reading the displayed prefactor as the input occupation can even suppress creation from vacuum.

The proof and code require a single ladder factor. The convention needed to reconcile them is absent.

The program also has no momentum-grid parameter and never reduces charge momentum to centered periodic representatives. It computes an axial sector with unreduced integer charge momenta. This can represent a sufficiently large nonwrapping grid, but it does not verify arbitrary finite periodic grids.

**Fix:** Define the interaction by its matrix elements, including the cutoff and periodic boundary convention. State the actual grid represented in each numerical calculation. Implement momentum wrapping for claims of general finite-grid verification.

**P0.7 — The claimed moving-screen sharp example is unsupported by its stated matching premise.**  
`main.tex`, screen-bypass theorem (a). `engine.py`, screen-bypass example.

The proof says “full all-site phase cancellation forces equal visible exchange matrices \(B^\dagger B=A^\dagger A\).” With the row normalization used earlier, equality of those matrices implies equality of their traces and therefore equality of the visible densities. The alleged saturating example instead has visible energies 6 and 5.

The numbers do satisfy the two total momentum-energy differences and the displayed weighted inequality. The code checks those algebraic facts. It supplies no equal-matrix or full phase-scan construction.

**Fix:** Specify whether the matching matrices are normalized, define the relation between those matrices and physical energy, and exhibit arrays satisfying every premise. If only the visible difference inequality is intended, state it as the hypothesis and narrow the sharpness claim accordingly.

**P0.8 — The reproduction and verification claims materially exceed the supplied implementation.**  
`main.tex`, Reproducing the calculations. `README.md`, `reproduce.py`, `check_paper.py`, `test_adversarial.py`.

The manuscript claims that the package “verifies every displayed number in this manuscript.” The checker searches for selected regular expressions anywhere in the document and compares a limited set of fixture values to hard-coded expectations. It does not verify every occurrence, equation, coefficient, table entry or provenance tag.

For example, changing the erroneous \(131/7488\) to another incorrect value would escape its checks. Changing the printed four-count numerical scores would also escape them. It does not check whether the stated first-partner increase agrees with the actual decrease.

The supplied reproduction runner requires `model/TESTS.txt`, which is absent from the manifest and inline sources. Even if the flattened filenames are restored to the documented directory structure, this required input remains missing. The promised one-command reproduction cannot be performed from the supplied set. The advertised optional manuscript mode also unconditionally launches a test that reads a manuscript.

The claimed rejection of optimized Python execution is ineffective in scripts using `assert __debug__`. Optimization removes that assertion. The environment-variable check in `reproduce.py` does not cover every invocation with `-O`.

**Fix:** Supply a complete reproducible directory tree or remove unused mandatory file dependencies. Make the manuscript verification comprehensive or describe it accurately as selected consistency checks. Use explicit runtime checks for optimized execution and test the optional manuscript path.

**P0.9 — The blanket sharpness claim is demonstrably false.**  
`main.tex`, Honest scope section.

The statement “Every result above is sharp within its stated hypotheses” conflicts with the proof and the manuscript's own description of conservative bounds.

For example, the five-setting proof obtains squared coefficient sums \(11/4\) and \(89/100\). Its own Cauchy–Schwarz argument gives
\[
S_{\rm ref}\le\frac{11}{4}(S_{\rm mov}+S_x+S_y),
\]
which implies a dark share of at least \(4/33>1/9\). The reported \(1/9\) is therefore not sharp. The manuscript also calls the network error floor conservative.

**Fix:** Attribute sharpness only to established optima, such as the minimax inequality and the small-probe scalar-flight ceiling.

### P1 (important revision)

**P1.1 — Essential uniform analytic estimates are omitted.**  
`main.tex`, recoil-bit, four-count and network proofs.

The phrases “third-order Dyson integration bounds,” “Higher-order returns contribute at most,” and “is bounded in modulus by \(10\delta\)” introduce numerical constants without the necessary estimates. The network's duration-weighted difference estimate also requires more than the first-order phase inequality quoted there.

I recover sufficient estimates in Section 4. Incorporate them into the manuscript. Finite numerical samples cannot establish uniformity over arbitrary grid and cutoff sizes.

**P1.2 — The network definition uses inconsistent amplitude labels and incomplete boundary conditions.**  
`main.tex`, scalar-flight network definition and proof.

The definition writes \(s_{e,j}=e^{-ih\tau_e v_{e,j}}r_e(0,k)\), while the proof uses \(s_{e,j}\) for the departure at nonzero momentum. An interior departure generally already depends on earlier flights.

The Gram identity needs explicit exterior ports for common normalized launch and terminal readout. Without them, the incoming sum at a source can be empty. The proof also writes \(r_e^\dagger\sigma_jr_e\) for a departing row, which is dimensionally inconsistent with the preceding \(r_e^\dagger r_e\). The scalar trace is \(r_e\sigma_jr_e^\dagger\) in that convention.

In the eight-diagonal proof, each corner operator annihilates one \(z\)-basis input. Its nonzero output lies in an \(x\)-eigenspace. The statement that it maps the inputs into orthogonal \(z\)-eigenstates is inaccurate, although the cross term does vanish.

**Fix:** Give a single consistent edge equation, include the identity input and complete output ports in the conservation law, and correct the row conventions and projector description.

**P1.3 — The common-receiver proof needs uniform stability across late observations.**  
`main.tex`, carried-frame proposition (b).

To exclude every smaller source from a single neighborhood \(U_s\), the lower-bound neighborhood must work uniformly over the relevant late readings and regions. Stability for each individual region with a neighborhood depending on that region is insufficient.

Continuous families of increasingly concentrated moving pulses illustrate the distinction. Each fixed finite reading can vary continuously with the source, while the neighborhood maintaining overlap shrinks with the reading.

**Fix:** State the order of all quantifiers, specify the common event regions on which the receiver evaluates the different states, and require exactly the uniform lower-bound property used in the countability argument. Define the relative chart orientation giving the positive boost sign used there.

**P1.4 — The tilted-box face condition needs an explicit signed sum.**  
`main.tex`, tilted-box theorem (a).

“Equality of integrated reference-normal odds across opposite faces” can mean equality separately for every opposite-face pair. That condition is stronger than divergence-free flow. Conservation implies cancellation of the **sum** of the four oriented flux differences. Individual pairs can have nonzero differences.

**Fix:** Write the transformed four flux components and one signed boundary equation, with induced coordinate measures and the common absolute Jacobian.

**P1.5 — Several exchange-mechanism claims depend on missing definitions.**  
`main.tex`, tilted references, five-row calibration, history span, first-partner statistics and single-donor theorem.

The manuscript cites the reversible-pair formalism but also promises direct proofs from explicit hypotheses. It does not define the native mixing exchange, the probability law for choosing pairs, the precise mean readout functional \(F\), admissible controls, or the conditions that make the proposed contacts available.

The two linear equations for \(F(X),F(Y)\) imply their vanishing. They do not by themselves establish the claimed propagation of calibration throughout an unspecified reachable set. The history-span and five-participant ordering claims lack their advertised constructions.

The donor residual equation is necessary. Sufficiency requires the freedom to prepare suitable partner rows and positive probabilities for both required contacts. For a fixed inventory containing only one other backward null row of energy \(q>0\), absorbing a forward null transfer \(g\) would leave that row with squared invariant \((q+g)^2-(g-q)^2=4qg>0\), impossible for a single null row.

**Fix:** Specify whether the donor theorem is existential over freely chosen partner preparations. Include the exchange-selection and contact rules, calibration transfer lemma, history-span argument and ordering counterexample.

**P1.6 — The ladder's unbounded-length conclusion uses additional starting-point causality.**  
`main.tex`, recoil-ladder theorem (b).

The proof explicitly uses \(E(0)+P(0)\ge0\). The stated top-step premise \(P(m)\le E(m)\) alone does not give this. For instance, fixing \(E(0)=g\) and taking \(P(0)=g-(1-a)mg\) saturates the top-step inequality for arbitrary \(m\) and fixed \(a<1\). This example violates starting-point causality, which is precisely the extra condition required.

The displayed saturating construction also has momentum step one. General \(g\) needs the corresponding rescaling.

**Fix:** State future causality at the starting point, or throughout the ladder, and define the conversion \(f\) appearing in \(D(j)\). Clarify which invariant quantities may vary with \(j\).

**P1.7 — The transport interpretation and the nominal numerical thresholds need tighter qualification.**  
`main.tex`, Introduction, E821 and MLS sections. `fixtures.json`, `e821_ring` and `mls_meter_and_leak`.

An ordered three-leg sequence with all signs positive has displacement \((h,h,h)\) in duration \(3h\), hence radial speed \(1/\sqrt3\). The axial average \(1/3\) is insufficient to assert a universal radial cap of \(1/3\). The later stride theorem correctly treats this separately.

The conservative E821 root in the fixture is \(0.851472\), while the manuscript calls \(a>0.8515\) the “exact threshold.” Rounding the root upward does not preserve that strict inference from the relaxed chord bound. The \(0.85\) exclusion remains sound. The small-root branch of the quadratic is excluded by applying the original cap hypothesis at a larger candidate cap, a monotonicity argument worth stating explicitly.

The nominal MLS estimate \(0.9748\) in the engine ignores finite-window terms and uses the full circumference. Those extra approximations should accompany the printed number.

The \(541\) pA datum is the inventory-frequency product. The calibrated optical estimates are \(527,536,539\) pA. The abstract, plot band and fixture name `transformer_readings_pA` obscure these distinct measurement paths.

**Fix:** Separate spin response, directional displacement, radial speed and physical current throughout. Report rounded roots as approximations, disclose nominal-limit assumptions and label each experimental quantity by its actual measurement method.

**P1.8 — The coherent distance bound is overinterpreted as a fast-sector inventory.**  
`main.tex`, abstract, hidden-sector theorem and MLS figure. `engine.py`, `leak_curve`.

The proved quantity is an integrated squared amplitude distance from a specified equal-split subspace. With orthogonal projection it measures the norm outside that subspace. Identifying that norm with a separate physically fast transport sector requires a dynamical decomposition that the theorem never supplies.

The plot also labels \((3+18\eta)/7\) as a maximum speed. It is an upper bound. At \(\eta=0\) the exact speed ratio of a nonzero encoded spinor is \(1/3\), whereas the plotted upper bound is \(3/7\).

**Fix:** Use “squared distance from the equal-split subspace” for the mathematical result and “upper bound” for the curve. State any physical sector identification explicitly.

**P1.9 — Minor regularity and convexity details are missing.**  
`main.tex`, current-meter and hidden-sector proofs.

The meter proof requires a sufficiently regular transverse domain and periodic \(C^1\) embedding \(\mathbf X\), or corresponding weak hypotheses permitting the divergence theorem. The assumed longitudinal factor must be justified for the chosen moving or stationary coordinates.

In the incoherent argument, replacing \(q\) by \(1/3\) in the right-hand side needs justification because \((1-q)^2\) decreases. The correct dimensionless upper envelope is
\[
f(q)=\frac{(1-q)^2}{9}+\frac89(1/300+q)^2.
\]
It is convex, and its endpoint maximum on \([0,1/3]\) is \(f(1/3)\). The conclusion survives.

**Fix:** State the domain and integrability assumptions, future causality of the slow component and the endpoint convexity calculation.

**P1.10 — Test coverage and numerical terminology are misleading.**  
`engine.py`, `test_adversarial.py`, `README.md`.

`evolve_sparse` performs truncated floating-point Taylor evolution with a stopping tolerance. Its norm-drift check does not certify the state-vector error or produce exact matrix evolution.

The fourth solver-level adversarial test claims to test replacement of 18 by 17. It actually evaluates a cubic at the inadmissible value \(w=1.1\). It never tests either six-port inequality. The first mutation named `flip_inequality_E821` modifies the radar theorem. Several purported verification targets are stored constants, including donor contact counts and the two-window floor.

An actual valid six-port test is available. Take \(g=\mathrm{code}_6((1,1)/\sqrt2)\), scale its \(+x\) component by \(9/7\) and every other component by \(6/7\) to obtain \(f\). Then
\[
N(f)=153/49,\qquad |\mathbf J(f)|=81/49,\qquad N(f-g)=6/49.
\]
Coefficient 18 gives equality and coefficient 17 fails strictly.

**Fix:** Use that admissible example, add independent reference calculations and tests of boundary conditions, and describe the matrix evolution as numerical. Distinguish computed values from embedded expectations.

**P1.11 — Provenance and attribution need revision.**  
`main.tex`, Introduction, experimental sections, final mathematical section. `README.md`, `fixtures.json`, `check_paper.py`.

The assertion “Every quantitative claim below carries one of three explicit provenance tags” is inaccurate. Numerous intermediate and final claims have no individual tag, while mathematical claims incorporating exchange rules and measurement identifications are grouped under `[Calculated]`. No `[Assumed]` block occurs in the supplied fixture.

The checker merely requires that the three macro names appear somewhere. Their definitions alone satisfy that condition.

The manuscript honestly calls the symmetric-hyperbolic energy argument classical. A standard source for that argument and for the sequential product continuum limit would improve attribution. I found no basis in the supplied material for alleging misappropriation of a particular published theorem.

**Fix:** Attach provenance at the actual premise or result level and distinguish mathematical evaluation from physical identification. Supply the relevant standard references. Make the checker inspect the association between claims and tags.

### P2 (minor polish)

**P2.1 — Undefined or inconsistent terminology.**  
`main.tex`, material-frame proposition and exchange sections. `engine.py`, comments.

“Finite page Hamiltonian,” “live controls,” “native energy and push” and “unseen” quantities require definitions or conventional replacements. The code contains implementation-specific names such as `LocalMotion`, `pipe_speed` and `codeSix`. They should be reconciled with the manuscript notation.

**P2.2 — Some displayed formulas need scope qualifications.**  
`main.tex`, cone proof, imitation theorem and numerical discussions.

Center the integration cube at \(\mathbf x_0\) in the cone proof. State that normalized twin and spin fractions require nonzero density. At \(b=0\) or zero exposure, the recoil inequalities reduce to equality and do not provide strict signs. The four-count experiment still requires a controlled exposure ratio of two and common preparation conditions.

**P2.3 — Package contents and manuscript references are inconsistent.**  
`README.md`, `MANIFEST.txt`, `main.tex`.

The README refers to a referee directory, an additional test inventory, a checksum manifest, an interactive page and a mechanism film. These are absent from the supplied sources. The manuscript also promises published referee reports that cannot be inspected here.

I found no explicit Lean or proof-assistant references, no identifiable AI-generation instructions in the manuscript, and no unresolved citation keys among the supplied bibliography entries. No list of forbidden brand strings was supplied. The checker has no such comprehensive list either.

## 4. What is solid

### 4.1 Independent rederivation of the dark-fringe comparison

At a joint origin node, the photon-number term and every recoil shift have charge-momentum column sums independent of the incoming momentum. Their contribution to the summed amplitude derivative therefore vanishes separately in every outgoing spin and occupation channel.

For the normalized two-mode input, the remaining derivative is
\[
\frac{i}{\sqrt2}\,[2(z-at)-(z-at)]
=\frac{i}{\sqrt2}(z-at).
\]
Consequently,
\[
\lim_{u\to0}\frac{V\Pr(\mathrm{origin};u)}{u^2}
=\frac{(z-at)^2}{2}.
\]
The normalization, recoil cancellation and sign are correct.

At \(r=2\), the boost has longitudinal matrix
\[
\begin{pmatrix}5/4&3/4\\3/4&5/4\end{pmatrix}.
\]
It maps the moving zero at \(a=1/3\) to \((3/2,7/6)\) and the reference to \((3/4,5/4)\).

Write \(B_s=3u_{s,t}/4+5u_{s,z}/4\) and \(M_s=3u_{s,t}/2+7u_{s,z}/6\). Then
\[
B_0-\frac32M_0
=-\frac32u_{0,t}-\frac12u_{0,z}
=\frac12(u_{1,x}-iu_{1,y}),
\]
and
\[
B_1-\frac9{10}M_1
=-\frac35u_{1,t}+\frac15u_{1,z}
=\frac15(u_{0,x}+iu_{0,y}).
\]
Both Pauli signs are correct. The coefficient norms squared are \(11/4\) and \(89/100\). Summing Cauchy–Schwarz over labels and spins gives the claimed factor 3 with room to spare.

The finite-displacement compactness assertion can also be recovered. Along a hypothetical violating sequence, divide the center amplitude by \(u\), take a convergent subsequence of states, and put \(d=\sqrt{L/800}\). The limiting center contribution has norm at most \(d\). Each dark derivative then has norm at most \(2d\), so the reference derivative has norm at most \(6d\). Its full amplitude has norm at most \(7d\), giving a squared response at most \(49L/800\). The required bright response is at least \(399L/800\). These are incompatible.

**Finding:** The comparison holds for the stated \(a=1/3\) model, fixed finite apparatus and limiting measurement rule. The universal wording fails as detailed in P0.2.

### 4.2 Independent rederivation of the clock-free margins

I used the single-square-root occupation coupling implemented in `engine.py`.

For the three-arm state, free evolution gives
\[
P_0=\frac{1+\sin((1-a)t)}3,\quad
Q_0=\frac{1+\sin 2t}3,\quad
R_0=\frac{1-\cos 2t}3.
\]
In particular, the plus sign in \(f_X+if_Y\) gives the stated positive sine.

There is no first-order coupling among the three up-spin arms. Each endpoint interaction column has norm at most \(1/16\). The twice-iterated Duhamel formula, retaining a unitary middle propagator, bounds a specified arm-to-arm correction by
\[
\frac{t^2}{2}\left(\frac1{16}\right)^2=\frac{t^2}{512}.
\]
The sum of three initial amplitudes therefore changes each relevant amplitude by at most \(3t^2/512\). Squaring the two-arm combinations and dividing by six gives the manuscript's conservative probability bound \(5t^2/512\le t/64\).

Substitution yields
\[
S_1\le-\frac{35}{2496}t,\qquad
S_{1/3}\ge\frac{137}{7488}t.
\]
Both imply the advertised \(t/80\) separation. The per-reading error amplification is \(15/13\), so \(t/100\) is admissible. Convex averaging preserves the bounds.

For the recoil calculation, write \(H=H_0+W\), where \(H_0\) preserves photon number. From the vacuum, \(\|W|i\rangle\|\le2g\). On the one-photon subspace the coupling to the zero- and two-photon subspaces has norm at most \(6g\), by the maximum absolute row and column sums. The final one-photon column also has norm at most \(6g\). Photon-number parity eliminates the second-order transition.

The third-order Duhamel remainder, with one exact unitary propagator retained, is bounded by
\[
\frac{t^3}{6}(2g)(6g)(6g)=12g^3t^3
\le\frac{gt^3}{384}
\]
for \(g\le1/256\). Projection and occupation truncation preserve these estimates.

At resonance the first-order magnitude is \(gt\). For the stated off-resonant gaps, the elementary sine estimate on the prescribed interval gives
\[
S_d(t)\le t-\frac{t^3}{144}.
\]
The difference of the lower resonant and upper off-resonant squared amplitudes is consequently at least
\[
g^2t^4\frac{2-t^2/144}{576}
>\frac{g^2t^4}{1200}
\]
for positive exposure. The resonant channel is forward at \(a=1\) and backward at \(a=1/3\).

For the positive-spectrum test, the claimed Gershgorin estimate is
\[
N+\frac1{48}-\frac{N+2}{128}
=\frac{127N}{128}+\frac1{192}.
\]
The spectral floor is correct.

Writing \(S_d(t)=2\sin(dt/2)/d\) before taking absolute values gives
\[
4S_d(t)^2-S_d(2t)^2=d^2S_d(t)^4.
\]
The preceding amplitude remainder bounds the individual probability error by
\[
g^2t^4\left(\frac2{384}+\frac{t^2}{384^2}\right)
\le\frac{g^2t^4}{180}.
\]
Thus the deficit error is at most \((4+16)g^2t^4/180=g^2t^4/9\).

Over the four-count interval, \(|dt/2|\le15\pi/64\), so \(\sin(dt/2)/(dt/2)>0.9\). After including the two deficit errors, the normalized score before the contact factor has upper bound at \(a=1\)
\[
\frac1{64}-\frac{225}{640}(0.9)^4+\frac{11}{90}
<-\frac1{30},
\]
and lower bound at \(a=1/3\)
\[
\frac{289}{576}(0.9)^4-\frac{961}{5760}-\frac{11}{90}
>\frac1{30}.
\]
Multiplication by \(15/34\) gives \(1/68\). The coefficient absolute sum \(11/2\) gives the stated tolerance \(M/374\).

**Finding:** The intended finite-model margins are sound. The manuscript needs the missing estimates, the corrected rational numerator and an explicit measurement rule giving the contact probabilities. The supplied samples agree in sign and reported rounding with the corresponding fixture entries.

### 4.3 Independent completion of the scalar-flight obstruction

Use common identity inputs and the corrected flight convention. Set
\[
X_j^2=\sum_e\tau_e\|s_{e,j}-r_e\|^2.
\]
The duration-weighted energy identities give
\[
\sum_e\tau_e\|r_e\|^2
=\sum_e\tau_e\|s_{e,j}\|^2=2.
\]

At an edge with phase \(\theta=h\tau_ev_{e,j}\), the increase of the squared difference is bounded by
\[
\|e^{-i\theta}s-r\|^2-\|s-r\|^2
\le2h\tau_e\|s-r\|\|s\|+h^2\tau_e^2\|s\|^2.
\]
Joint Gram conservation preserves the squared difference at vertices. Telescoping with the remaining-time weight and applying Cauchy–Schwarz gives
\[
X_j^2\le2\sqrt2hX_j+2h^2.
\]
Hence \(X_j\le(\sqrt2+2)h\) and \(X_j^2<12h^2\).

The overlap identity then gives the scalar trace lower bound \(2(1-h)\). For the Pauli traces, the leading term is bounded by \(2h\) using the rank-one Bloch-vector identity. The summed error from substituting \(s_{e,j}=r_e+(s_{e,j}-r_e)\) is bounded by
\[
h\sqrt{\sum_{e,j}\tau_e v_{e,j}^2\|r_e\|^2}
 \sqrt{\sum_j X_j^2}
\le\sqrt{72}\,h^2.
\]
The quadratic phase remainders contribute at most \(3h^2\). Their combined bound is below \(15h^2\).

For a corrected output block
\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\]
the three wrong amplitudes are \(c,b,w=(a+b-c-d)/2\). Consequently
\[
|a-d|^2=|2w-b+c|^2
\le6(|w|^2+|b|^2+|c|^2).
\]
After summing over hidden labels, the Frobenius distance from the scalar part of the output is at most \(2\delta\). The output has total Frobenius norm \(\sqrt2\). Expanding the combined trace about its scalar parts and using Cauchy–Schwarz bounds it by \(4\sqrt2\delta<10\delta\).

These estimates establish
\[
6(1-h)|\sin(ah)|\le2h+15h^2+30\delta.
\]
At \(h=0.1,\ a=1,\ \delta=1/160\), the two sides are approximately \(0.53910045\) and \(0.5375\). The probability conclusion is \(1/(3\cdot160^2)=1/76800\).

Taking \(\delta=h^2\) and passing to the limit gives \(|a|\le1/3\). The three-stage construction attains every coefficient within that interval on the prescribed probes.

For the eight-diagonal device, the corner projector sum, factorized unitary and axial rotations are correct. The incoming cross term is zero because one \(z\)-input is annihilated on each corner. The outgoing overlap is \(-i\sin(h/\sqrt3)\). The stated relative phase \(+i\) therefore gives an excess \(+2\sin(h/\sqrt3)\) for the unnormalized superposition.

**Finding:** The network results survive independent reconstruction under the corrected definition. The finite error floor and asymptotic ceiling concern the specified probes and conservation conditions.

### 4.4 Independent rederivation of the ring bounds

The return identity gives
\[
T^2\le\left(\sum_i\tau_i\right)^2+\delta^2,
\qquad \sum_i\tau_i\ge T-\varepsilon.
\]
The segment cap gives \(d_i^2+(1-a^2)\tau_i^2\le t_i^2\). Direct expansion yields
\[
d_i^2+(1-a^2)\tau_i^2-
[ad_i+(1-a^2)\tau_i]^2
=(1-a^2)(d_i-a\tau_i)^2.
\]
All signs are correct. Summation gives
\[
aD\le a^2T+(1-a^2)\varepsilon.
\]

For the stride result, with \(w=\tau_i-3h_i>0\), the residual polynomial is
\[
(w+3h_i)^2-\frac{(w+5h_i)^2}{3}
-\frac{16}{25}w^2
=\frac2{75}w^2+\frac83h_iw+\frac23h_i^2.
\]
It is nonnegative. The complementary case \(\tau_i\le3h_i\) uses \(d_i\le t_i\). Both cases yield the asserted stride inequality after summation.

The supplied E821 allowances give
\[
0.85(39.2)=33.32,\qquad
0.85^2(46)+(1-0.85^2)(0.1)=33.26275.
\]
The excluded cap is established conditionally. Every smaller physical cap would also satisfy the \(0.85\) hypothesis. The stride calculation gives
\[
\frac35(46)+\frac{16}{15}(0.1)+\frac{16}{5}(3.2)
=\frac{2846}{75}<39.2.
\]
These values agree with the fixtures.

For the MLS inequality, integration of the weighted divergence gives
\[
\int K^s\ge L(W-Q),\quad
\int\rho\le TQ,\quad
\left|\int\mathbf J\right|\le2DQ.
\]
The pointwise tangent inequality is
\[
a|\mathbf J|+(1-a^2)U\le\rho.
\]
Using \(\int U\ge\int\rho-2DQ\) gives the claimed throughput inequality with the displayed signs.

At \(a=1/3\), the numerical assumptions yield
\[
\frac{W}{TQ}\le
\frac1{30000}+\frac{1/9+(8/9)/300}{40/3}
=\frac{773}{90000}.
\]
Multiplication by the inventory prefactor gives \(236.19444\ldots\) pA, below the looser \(240.625\) pA bound. At \(a=0.70\), the corresponding upper bound is approximately \(483.836\) pA, below the stipulated \(500\) pA.

**Finding:** The principal conditional storage-ring inequalities and conservative numerical exclusions are sound. The external observation-to-model identifications remain essential.

### 4.5 Other sound results

- The radar minimax proof has the correct boost signs, saturation event and all-boost limit.
- The carried-frame invariants follow by direct multiplication, for the specified joint transformation of material coordinates and event coordinates.
- The six-port cubic identity expands to \(18+w^2-w^3\). The weighted quadratic inequality, equal-split second moment, cancellation of \(18N(g)\), and final calculation \((7\cdot14/25-3)/18=23/450\) are correct.
- The paired hidden rows of \(\mathcal C_a\) cancel their spatial currents and preserve the total squared norm. The direct-spin ratio at a nonzero pulse is \((1-a)/2\), and the twin ratio is \((1-a^2)/2\). Both agree with the supplied fixtures.
- The polarization proof in the tilted-box theorem genuinely produces a unique Hermitian map for the chosen residual operator. The kernel argument uses the full complex linear history space and surjective evaluation correctly.
- The recoil curvature follows from the coefficient \((a^2-1)g^2\) of \(j^2\). The causal top-step deficit follows by subtraction.
- The first-partner formula eliminates the unknown velocity because \(H-L=2g(a\gamma-h_z)\) and \(U+V=4g\gamma\). The five-reading error amplification is \(6+6+5+1+4=22\).
- For a surviving null donor, \(p-ag=|p-g|>0\) gives the two stated kinematic branches. In particular \(p=2g/3\) at \(a=1/3\), and \(p=g\) is impossible under the nonempty-residual premise.

## 5. Confidence

These are subjective probabilities of the stated mathematical or physical claims, conditional on the listed source material. For claims containing distinct mathematical and physical propositions, I give separate probabilities where their support differs materially.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Sequential leading generator | 99.9% | Direct first-order multiplication gives the coefficient. A universal radial \(1/3\) cap from ordered strides alone has probability 0%. |
| 2. Radar and restricted dark-fringe comparison | 99.99% | The gradient and boost calculations check exactly. The universal \(1/9\) assertion has probability 0% by counterexample. |
| 3. Finite discrimination margins | 99% | Independent uniform estimates recover the margins for the implemented interaction. The written operator needs clarification. |
| 4. Scalar-flight ceiling and counterexample | 99.5% | The omitted bounds can be completed and the constructions check directly, given the corrected input and edge conventions. |
| 5. Complete-turn inequalities | 99.99% | Exact nonnegative-remainder proof and numerical substitution both check. |
| 6. Current-meter inequality | 99.9% | The weighted conservation argument works with ordinary integration and embedding regularity. |
| 7. Experimental applicability | 85% E821, 65% MLS | The proposed identifications are plausible, with greater uncertainty for the undocumented low-current window and calibration transfer. These are judgments about applicability, not statistical confidence levels. |
| 8. Hidden-sector bounds | 99% mathematically | The convexity, boost and six-port estimates support the stated conditional inequalities. A separate physically fast coherent inventory is not established. |
| 9. Domain-of-dependence equivalence as written | 0% | Its necessity statement has an explicit quantifier counterexample. Sufficiency exceeds 99.9%. |
| 10. Unique physical kinetic-speed identification | 0% | The explicit locally open slower family refutes uniqueness of the coefficient. The fixed-operator representation theorem exceeds 99.9%. |
| 11. Five-row encoding and algebraic signatures | 99.99% | Exact component calculations establish these identities. I assign 50% to the broader calibration-transfer claim given its incomplete specification. |
| 12. Complete final collection of exchange and recoil claims | 0% | The moving-plane conclusion fails under the stated hypotheses. The elementary curvature, velocity-elimination and residual identities individually exceed 99.9%. |

**Confidence in the work as a whole: 0%.** Here the work as a whole means the conjunction of the principal theorem statements, the abstract's scope claims and the advertised verification guarantees as submitted. Explicit counterexamples and arithmetic contradictions rule out that conjunction. This assessment leaves substantial reusable mathematics in the individual components.

## 6. What would change my mind

### Toward acceptance

1. Replace the unit-speed identification with the proved Hermitian representation theorem, or supply an independent identification condition that excludes the explicit slower family.
2. Correct the universal dark-fringe statement, moving-plane hypotheses, domain-of-dependence quantifiers and numerical errors.
3. Define the photon Hamiltonian, scalar-network boundary ports, exchange probabilities, reference readouts and accessible donor partners without relying on unavailable definitions.
4. Include the uniform perturbative and network estimates, the true scope of the sharpness results and a valid construction for the claimed screen saturation.
5. Supply a complete runnable package with accurate verification claims, genuine adverse examples, grid-boundary tests and independent numerical error controls.
6. Provide experimental documentation sufficient to associate the E821 signal with the required complete-turn transport and the MLS inventory with the same current-meter interval. Independent low-current calibration and recorded uncertainty and loss budgets would substantially strengthen the empirical conclusions.

A revision meeting the mathematical requirements could warrant acceptance with narrowed scope even if the experimental identifications remain explicitly conditional.

### Toward a more negative assessment

- A valid normalized scalar network satisfying the full joint Gram condition and violating the reconstructed bound would overturn a central salvageable result.
- A correctly implemented finite-grid Hamiltonian violating the derived margins under the intended single-ladder-factor convention would undermine the discriminator program.
- Experimental records establishing incompatible measurement windows, an invalid optical transfer or a nontransport origin of the recurrence peaks would remove the corresponding empirical confrontation.
- Evidence that the supplied fixture values cannot be independently regenerated from the intended operators would reduce the engineering utility verdict further.

## 7. Not checked

I inspected all eight inline sources, including the manifest, manuscript, engine, fixtures, checker, adversarial tests, reproduction runner and README. No extracted PDF text was supplied.

I could not independently verify the following matters from this material.

- **Execution and numerical reproduction.** I did not execute Python, regenerate the fixture file, compare cryptographic hashes, reproduce the random trials or independently exponentiate the full sparse matrices. These require an execution environment and the complete documented file tree.
- **Typesetting.** The custom `recognitionphysics-paper` package and rendered PDF are absent. Compilation, visual layout, hyperlink operation and final reference resolution require those materials.
- **External observations.** The cited articles, raw monitor traces, scraping records, transformer calibrations, photodiode logs and associated uncertainties are absent. The experimental numbers were checked as supplied inputs.
- **Exchange formalism.** The referenced reversible-pair preprint is absent. I could not verify its normalization conventions, event-selection probabilities, preparation constraints or ordering results against the manuscript.
- **Novelty and bibliographic accuracy.** The supplied bibliography permits internal citation-key inspection. Establishing priority, checking external identifiers and confirming that the cited pages contain the attributed statements require the external publications.
- **Distribution claims.** The additional test inventory, referee reports, license materials and ancillary presentation assets described in the README were unavailable. No independent forbidden-brand specification was supplied.
