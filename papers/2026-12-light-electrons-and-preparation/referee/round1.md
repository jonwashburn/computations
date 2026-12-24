<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T04:46:42.233086+00:00, input_sha256=64a8b95d1a5fe120401f73e861347b56765cdc43942beb63f27544d4efd55304 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several substantial conditional results, including the light-cone pushforward, the radiation formula under an additional coupling assumption, the finite exchange-symmetry obstruction, and the original-rate separation at the specified final time. The vacancy-shear criterion also has a sound mathematical core. The most serious problem is that the claimed continuum and shrinking-aperture theorems depend on estimates and limiting arguments that the manuscript does not establish. There are also outright errors in the two-photon probability formula, the static-response proof, and the assertion of exact spatial confinement inside an unfinished axial leg. The companion contains useful finite computations, but its advertised coverage and numerical certification exceed what its source supports.

## 2. Claims

I inspected all eight files listed in `MANIFEST.txt`, including the manuscript, extracted PDF text, four Python files, test summary, and README. The following classifications concern the support **in the supplied manuscript**. Where an attempted proof is incomplete or erroneous, I classify the claim as ARGUED and identify the failure. Independent repairs appear in Section 4.

| No. | Central claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The finite generator conserves total flow, generates unitary evolution, and preserves both exchange characters under slot-independent interactions. A single-spinor turn cannot distinguish the characters. | PROVED | §1.1, Lemma 1. §3.1, Theorem 5 | Requires a finite page list, Hermitian single-particle matrices, real light energies, the counter-push identity, and the stated adjoint absorption term. Exchange invariance additionally requires an injective permutation-closed page list, slot-independent coefficients, and commuting detector projections. The spin statement assumes \(R(2\pi)=-I_2\). These hypotheses suffice. |
| C2 | The spinor map pushes Lebesgue measure to \((\pi/4)d^3p/K\), and invariant entry measures are Lebesgue multiples plus a possible origin atom. Static calibration and decay select the quoted normalization. | PROVED for the pushforward and invariant-measure classification. ARGUED for the printed calibration proof | §§2.1–2.2, Theorems 1–2 | Theorem 1 covers all nonnegative Borel functions. The classification requires a locally finite nonnegative Borel measure invariant under the entire specified group. The normalization additionally requires the specified damped response, \(r,\epsilon>0\), the two-ordering prescription, unit Coulomb calibration and equal-time decay. The result is correct, but the antiderivative has the wrong sign. |
| C3 | The ordered response represents electrostatic energy, the transverse response describes radiative channels, and the radiative and static couplings coincide. | IDENTIFIED and ASSUMED | §§2.2–2.4, especially (7), Theorem 3 | The static-energy prescription is an identification. Transverse factorization, calibrated probe intensities, independent vacuum-driven oscillators and \(g=d\) are additional physical inputs. Several are explicitly acknowledged. The finite generator does not imply them. Independent measurements of static forces, polarization-resolved intensities, and absolute photon counts would test these identifications. |
| C4 | The calibrated oscillator model yields the stated mode count, absolute pulse spectrum, broadside value and averaged Liénard power. The general finite generator leaves radiation strength free. | PROVED within the specified model | §§2.3–2.4, Theorems 3–4 and Proposition 1 | Requires nonzero signed wave momenta, a complex-linear transverse response with the four specified probe intensities, periodic traveling-wave normalization, the stated static match, independent linear oscillator drives from vacuum, \(g=d\), and the prescribed neutral excursion with \(\Omega>0,\ |V|<c\). The continuum-window claim uses bounded windows with negligible boundary. The three-state counterexample requires the displayed \(H_b\), \(b\in\mathbb R\), and the short-time limit. The substantive formulas check out. |
| C5 | The 24-state model gives exact coincidence identities, exchange-weight interpolation, and a conditional operational-purity criterion. | PROVED with qualifications | §§3.2–3.3, Theorems 6–7 | Requires precisely the six momentum-photon pages, four spin strings, displayed couplings, specified two-writing inputs, and inclusive outgoing coincidence detector. The purity proof requires the full family of swap-commuting, momentum-preserving projectors. Strict contrast requires \(I>0\). The code implements the displayed block and verifies representative instances. |
| C6 | A particular averaged, weighted pair of shears with an initially vacant mode characterizes alternating tensors. Without the vacancy the universal implication fails. | PROVED for the mean criterion | §3.4, Theorem 8 | Requires \(n\ge2\), finite complete modes and spectator register, extension by zero on the vacant mode, both specified shears on every pair, and precisely the stated output weights. The weighting is essential. The stronger assertion about equality for every individual shear is false. |
| C7 | A two-fresh-photon null detects antisymmetry precisely at full column rank, with the coefficient in (22), and a rank-one apparatus admits a stationary symmetric dark pair. | ARGUED as a combined theorem | §3.4, Theorem 9 | The rank argument is recoverable for a complete, exchange-invariant apparatus with momentum-compatible transitions, fresh vacuum, sufficient occupation capacity and the stated spare-mode collision exclusion. Equation (22) double-counts distinct photon channels. The stationary counterexample and the quoted leading coefficients survive correction. |
| C8 | The original and ordered laws separate uniformly at \(T=\pi/2\), with the stated conditional, per-offer and continuous-meter blur bounds. | PROVED | §§4.1–4.3, Theorem 10 and Proposition 2(1) | Requires the specified periodic chart, \(N\ge1,\ K\ge0\), idle reference, four specified recoil modes, \(\gamma=1/256\), coherent uniform source, real nonnegative transmission in \(\mathcal E\), positive \(z\)-spin, vacuum, the specified detector and completed ordered legs. The blur result requires the continuous meter and the stated displacement bound. The proof is uniform in the claimed parameters. |
| C9 | Exact ordered darkness extends throughout the late stopping window. The reversible controller and 6300-launch experiment have the advertised error guarantee. | ARGUED | §4.3, Proposition 2(2–3) | The controller geometry, dimension bound, spill inequality and conditional-probability calculation are sound. Exact darkness inside a leg is false for the specified finite-grid Hamiltonian. The dynamical probability bounds used by the decision calculation are insufficiently established in the manuscript. |
| C10 | Dividing motion and coupling rates by three gives exact generator averaging and continuum agreement for the stated classes of preparations and readers. | PROVED for the generator identity. ARGUED for the complete theorem | §§4.1, 4.4, Theorem 11 | The finite entrywise identity holds, including truncated boundary rows. The weighted-overlap argument can support convergence for fixed continuous preparations. The extension from vanishing one-cell variation to all fixed continuous position readers needs a separate high-frequency argument. |
| C11 | The digital-lamp criterion is exactly \(M\to\infty\). Every bounded-support preparation separates, and unread site or layer records can restore separation. | ARGUED, with essential ASSUMED estimates | §4.4, Theorem 12 and Proposition 3 | Assumes the specified chart, lamp calibration, positive \(z\)-spin, vacuum, \(1\le M\le N\), and divergent cutoff for the agreement statement. The proof imports uncited spectral margins and omits the essential divided-rate upper bound for superpositions. I find independent mathematical support for these conclusions, described in Section 4. |
| C12 | Every numerical table and finite-matrix control is verified from scratch, including certified spectral enclosures and comprehensive manuscript consistency checks. | ARGUED and materially overstated | Abstract, §5, `engine.py`, `check_paper.py`, `test_adversarial.py`, `README.md` | There are genuine numerical checks. Full certification, comprehensive mutation detection and complete table coverage do not follow from the supplied implementation. A finite-time ratio is incorrectly reported because of premature rounding. |

## 3. Problems

### P0 — The two-photon formula counts distinct channels twice

**Location:** `main.tex`, Theorem 9, equation (22) and its proof. The error is reproduced in `pdf_text.txt`, pp. 15–16.

The proof explicitly evaluates

\[
\frac14\left(2\cdot8^2+2\cdot\frac12\cdot8^2\right)=32.
\]

The left side is **48**.

This is a structural counting error. A final occupation containing one photon in channel \(k\) and one in channel \(j\ne k\) is a single Fock state. The formula counts it for both \((k,j)\) and \((j,k)\), after already adding both emission orders at amplitude level.

For the full-rank identity example, the printed formula similarly gives 3 where the manuscript and Hamiltonian give 2.

The companion contains a correctly constructed occupation-state Hamiltonian, but its comments explicitly leave the analytical coefficient unresolved. Its assertions merely require the bright coefficients to exceed 15 and 0.9.

**Fix.** Sum over \(k\le j\) in (22), with the appropriate stated definition of \(W\), or use the simpler Frobenius-norm formula derived in Section 4. Add direct analytical-versus-Hamiltonian coefficient tests, including unequal and complex couplings.

### P0 — Exact darkness inside a leg contradicts the finite-grid evolution

**Location:** `main.tex`, §§4.1 and 4.3, Proposition 2(2–3).

The proposition includes stops “including inside legs” and asserts that “the ordered probability stays \(0\).”

On a completed \(z\)-leg, the phase multiplier \(e^{-ihp_z\sigma_z}\) implements an exact one-cell translation of each spin component. At a fractional duration \(0<\tau<h\), the corresponding kernel for positive spin is

\[
K_\tau(j)=\frac1{12N}
\sum_{p=-6N}^{6N-1}e^{ip(jh-\tau)}.
\]

This is a finite Fourier interpolation kernel. Its numerator in the geometric-series representation contains \(1-e^{-i12N\tau}\), which is nonzero for \(0<\tau<h\). The translation has spatial tails across the grid.

There is also a direct counterargument for the actual aperture preparations. For \(N\ge24\), the final \(z\)-leg lies within the claimed late window. At its start, choose any nonzero component with fixed horizontal position, photon occupation, retained register and \(z\)-spin. At any specified bright height its amplitude during that leg is a nonzero trigonometric polynomial in \(\tau\), up to a scalar phase. It cannot vanish throughout an open time interval. Inclusive detection retains that nonnegative contribution.

This disproves the asserted zero probability at every common stopping time. It also affects the outside-box controller experiment.

**Fix.** Restrict exact support statements to completed legs. For arbitrary stop times, derive a quantitative leakage bound under a stated preparation regularity condition, or specify and analyze a different intra-leg dynamics.

### P0 — The shrinking-cube theorem lacks the estimates needed for its conclusion

**Location:** `main.tex`, §4.4, Theorem 12, pp. 22–23 of `pdf_text.txt`.

The abstract states that agreement “holds if and only if \(M\to\infty\).”

The proof invokes the following ingredients without deriving them or supplying a usable citation.

- The coupled point-source spectral margin.
- The free ordered and divided probability bounds \((1/43)^2\) and \((1/2000)^2\).
- An undefined ordered lower-envelope lamp.
- The lamp shift estimate with constant 3000.
- Concentration of the shrinking coherent source on a limiting radius-\(a\) sphere.

The last assertion is especially consequential. A bound on the mass of an individual momentum slice does not establish a limiting spatial propagation radius.

There is a separate logical failure in the necessity proof. The translate-and-dimension argument, even if every imported estimate is granted, establishes a positive lower bound on the **ordered** signal for arbitrary normalized finite-support superpositions. The theorem requires a positive lower bound on

\[
P_{\rm ord}-P_{\rm div}.
\]

An individual-site upper bound on \(P_{\rm div}\) is insufficient. For a superposition of \(m^3\) sites the immediate norm estimate can grow to \(m^3/150^2\). The compactness argument supplies no comparison between that quantity and its unnamed positive lower bound.

The code calculates the dimension ratio and subtracts the supplied lamp constants. It does not evaluate these missing spectral estimates.

**Fix.** Supply the propagation and spectral arguments, including uniform control of the divided signal on every bounded-support subspace. A possible independent route is given in Section 4.

### P0 — The cutoff argument in Theorem 11(2) does not imply the claimed convergence

**Location:** `main.tex`, §4.4, last paragraph of the proof of Theorem 11.

The weighted-overlap estimate requires, among other conditions,

\[
R\le K+1,\qquad hR^2\longrightarrow0.
\]

The proof then substitutes a cutoff proportional to \(N\),

\[
L_N=\frac{N}{ab^2},
\]

with an unexplained fixed parameter \(b\). For \(R=L_N/2\), the term \(hR^2\) grows proportionally to \(N\). Such an \(R\) can also exceed the occupation cutoff.

The obstruction is substantive. Take a fixed smooth spatial envelope modulated by momentum \(p_N=\lfloor N^{3/4}\rfloor\) along one axis. Its one-cell variation tends to zero, since \(hp_N\to0\). Nevertheless, its soft-cutoff loss tends to one for every \(R=o(\sqrt N)\).

Stone–Weierstrass approximation of the detector does not remove this obstruction from the supplied proof.

**Fix.** Prove convergence of fixed spatial Fourier observables using neighboring-momentum evolution estimates, or strengthen the input hypothesis to require vanishing soft-cutoff loss at an admissible scale.

### P0 — The static-response antiderivative has the wrong sign

**Location:** `main.tex`, §2.2, Theorem 2, following equation (6).

For the manuscript's function

\[
F_\epsilon(t)=\frac1{2r}
\left[
\arctan\frac{t-r}{\epsilon}
-\arctan\frac{t+r}{\epsilon}
\right],
\]

direct differentiation yields

\[
F'_\epsilon(t)=
\frac{2\epsilon t}
{(r^2+\epsilon^2-t^2)^2+4\epsilon^2t^2}.
\]

The manuscript prints a negative numerator and subsequently writes

\[
-\Im G_\epsilon=-C\pi^2F'_\epsilon.
\]

The correct relation has a plus sign. Using the printed relation with the actual endpoint values would give negative static energy.

**Fix.** Correct both signs. The final positive calibration \(C=\pi^{-3}\) survives.

### P0 — The stronger individual-shear equality is false

**Location:** `main.tex`, §3.4, Theorem 8(1).

The theorem says that for alternating \(F\), “exact equality holds for every unit-determinant shear.”

Take a normalized alternating two-particle tensor on distinct occupied modes \(x,q\), and use the tested pair \(x,v_*\). Every nonzero input has exactly one slot in this pair. The proof's own calculation gives

\[
\|C_{xv_*}F\|^2=\frac23,\qquad
\|D_{xv_*}F\|^2=\frac43.
\]

Their mean is one. Neither individual norm is one.

General determinant-one shears can have arbitrarily large shear parameters, so the fixed normalization cannot establish the stronger interpretation either.

**Fix.** Assert equality of the specified two-shear mean for every tested pair. The central equivalence then holds.

### P0 — The reported short-time ratios are corrupted by premature rounding

**Location:** `main.tex`, Table 4 caption. `engine.py`, `part2_twenty_four_page_book`, particularly `eval_at_t` and the subsequent short-time calculation. `TESTS.txt`.

The paper reports, at \(t=10^{-3}\),

\[
P_{+,\parallel}/t^2=1.000000.
\]

At \(u=1\), subtracting \(5I/4\) from the even block gives

\[
A=\begin{pmatrix}
0&1&1\\1&0&0\\1&0&5/4
\end{pmatrix}.
\]

Here \(A_{10}=1\), \((A^2)_{10}=0\), and \((A^3)_{10}=2\). Thus

\[
\frac{P_{+,\parallel}}{t^2}
=1-\frac23t^2+O(t^4)
=0.9999993333\ldots
\]

at the specified duration, which rounds to **0.999999**.

The even-sector emission ratio similarly equals

\[
1-\frac{51}{64}t^2+O(t^4)
=0.9999992031\ldots,
\]

also rounding to **0.999999**.

The engine first rounds probabilities of order \(10^{-6}\) to ten decimal places, then divides the rounded values by \(10^{-6}\). This discards precisely the corrections under examination.

The limiting coefficients remain correct.

**Fix.** Compute ratios using unrounded probabilities, round only the final presentation values, and rerun the finite-time checks. Distinguish the two emission sectors.

### P0 — Numerical certification and comprehensive verification are overstated

**Location:** `main.tex`, abstract, Table 2 caption and §5. `README.md`, `engine.py`, `check_paper.py`.

The abstract claims:

> “All numerical tables and finite-matrix controls are verified from scratch by a pure-Python standard-library companion package.”

The README promises verification of:

> “every table, rounding precision, formula constant, and inequality direction.”

The actual checker uses selected table fields and literal substring searches. In particular:

- It does not verify equation (22) or its erroneous arithmetic.
- It does not check the antiderivative signs in Theorem 2.
- The two full-rank \(>0\) entries at \(t=1\) in Table 6 are neither computed for that state and duration by the engine nor checked by the table checker.
- The rank-one dark short-time rate in Table 6 is checked against a literal zero.
- The provenance check merely searches for macro names that already occur in the preamble.
- The checker does not independently assess the assumptions or constants underlying the asymptotic theorems.

The directional-spectrum routine correctly estimates the analytical Taylor remainder,

\[
4|z|^{27}/27!,
\]

but omits floating-point rounding, transcendental-function error and cancellation error. For \(z=0\), the formal series remainder is zero even when the final computed intensity contains a rounded representation of an irrational number. This cannot be a certified enclosure of the exact result.

The matrix exponential is also a floating-point, degree-20 scaling-and-squaring approximation. A unitarity residual below \(10^{-12}\) provides no general proof of the docstring's claimed accuracy below \(10^{-14}\).

**Fix.** Replace claims of universal checking with an explicit coverage list. Reserve “certified” for calculations with rigorous numerical error bounds. Test the analytical formulas directly against independently constructed operators.

### P0 — The late-window decision guarantee imports unproved dynamical bounds

**Location:** `main.tex`, §4.3, Proposition 2(2–3).

The proof establishes the controller's geometry and then begins its spill argument with

\[
(1-b)/100\le \frac98p+9b.
\]

This already assumes the crucial original-law lower bound for the core preparation. The proof supplies no derivation of that bound.

Likewise, the eventual \(10^{-4}\) divided-law upper bound is asserted without establishing the needed preparation regularity, convergence, and stopping-time control.

For the ordinary coarse screen, a vanishing intra-leg probability drift only compares adjacent stops separated by \(O(h)\). It does not itself transfer a lower bound across the entire fixed-width stopping window.

The probability-tree calculation is valid conditional on the stated probability bounds. The complete experimental guarantee does not follow as written.

**Fix.** Supply the missing dynamical estimates and correct the fractional-leg assertion. One route to an independent original-law controller bound is given in Section 4.

### P0 — Proposition 3 imports its decisive layer-bit estimate

**Location:** `main.tex`, §4.4, Proposition 3(2).

The proof states that the alternating-phase component's

> “zone-boundary spin response separates divided rates from ordered legs by at least \(1/2000\)”

without proving this inequality.

The unread-register decomposition alone cannot establish the quantitative spin response. Neither the engine nor the supplied references provide this estimate.

The ordered half-probability can be derived exactly, and a direct momentum estimate supports the claimed divided-law inequality. Those arguments need to appear in the manuscript.

**Fix.** Prove the modulation identity for ordered legs and derive explicit divided-motion momentum bounds, including the interaction correction.

### P1 — The physical content of calibration needs sharper boundaries

**Location:** `main.tex`, §§2.2–2.4, abstract and §5.

The abstract says that “four conserved probes fix two transverse polarizations.”

The actual theorem begins:

> “Suppose the local radiation response at momentum \(p\ne0\) factors through \(j_\perp\) via a complex-linear map…”

Transverse factorization already restricts the input response to a two-dimensional complex space. The four measured intensities determine its Gram matrix. They cannot exclude additional output channels invisible to these inputs, establish transverse factorization itself, or determine the independent-oscillator dynamics.

Equation (7)'s identification of static energy with the integrated imaginary response is also an additional physical prescription. Replacing its factor 2 by another positive constant would alter the inferred normalization.

**Fix.** State the exact conditional result in the abstract. Tag and explain the static-response prescription, the two-ordering factor, the assumed drive law and the calibration observations. Specify whether the static Fourier phase represents an opposite-wave pair or one signed coefficient.

### P1 — A leading-coefficient null is not a single finite-time exposure test

**Location:** `main.tex`, Theorem 9, abstract and §5.

The mathematical criterion uses

\[
\lim_{t\to0}P_2(t)/t^4=0.
\]

This requires access to a probability coefficient. A single run supplies a random outcome. Even an exact probability null at one positive duration is not generally sufficient.

For example, take one occupied electron mode, one spare mode, one fresh channel, two slots, no pair term, a full-rank scalar vertex of strength one, and resonant free energies. In the symmetric sector the Hamiltonian, after removal of a scalar, is

\[
\begin{pmatrix}
0&\sqrt2&0\\
\sqrt2&0&2\\
0&2&0
\end{pmatrix}.
\]

Its eigenvalues are \(0,\pm\sqrt6\). At \(t=2\pi/\sqrt6\) the initial repeated symmetric state returns exactly, with zero two-photon probability.

The all-time alternating null additionally needs an exchange-invariant retained system and the collision exclusion to hold on every accessible page. General abelian flow groups do not automatically admit a spare momentum avoiding every collision. Nonzero matrix entries must also respect the channel recoil, which restricts the allowed momentum blocks of \(M\).

**Fix.** Call the test a short-time coefficient criterion for a specified uninterrupted evolution. State the apparatus completeness, momentum compatibility, exchange symmetry and noncollision hypotheses explicitly.

### P1 — The weighted-overlap theorem needs a complete operator and domain argument

**Location:** `main.tex`, Theorem 11.

The unrestricted photon evolution is infinite-dimensional. The manuscript invokes the differential equation and overlap differentiation without specifying a domain or constructing the unlimited evolution. The claimed Schur constants are given largely by order estimates.

The statement also says “any common bounded observable,” whereas the proof's omitted-mass argument directly applies to observables block-diagonal across the retained and omitted occupations. A general effect can have cross terms of order the square root of the omitted mass.

These shortcomings are repairable. The linear oscillator couplings admit elementary uniform occupation-tail estimates, and the weighted overlap can be compared directly with the full ordered vector.

**Fix.** Include the domain or finite-cutoff limiting construction, explicit row and column estimates, and a full-vector norm argument. Define the common observable space precisely.

### P1 — Several strict and all-time claims need nondegeneracy qualifications

**Location:** `main.tex`, Table 1, Theorems 6–7, Figure 2 and §5.

Table 1 states

\[
0<2|D|^2<4|D|^2.
\]

Theorem 6 correctly establishes strict inequalities for nonzero \(u\) and sufficiently small nonzero \(t\). At \(t=0\), and for all \(t\) when \(u=0\), the coincidence terms vanish.

Similarly, Theorem 7's strict suppression for \(0<w<1/2\) requires \(I>0\). The interpolation identity itself is valid at \(I=0\).

The statement that the even and odd emission amplitudes are equal in the short-time proof should mean equality of their leading coefficients. Their second-order terms differ for \(u\ne0\).

The operational-purity inference also requires the specified two-writing input family and calibrated comparison. Purity alone does not characterize every possible incoming spatial preparation.

**Fix.** Separate exact probability identities from strict inequalities and leading-order emission statements throughout.

### P1 — Some numerical illustrations lie outside the relevant theorem's hypotheses

**Location:** `main.tex`, Tables 7–9 and accompanying prose. `engine.py`, `part3_coupled_axial_and_3d_simulation`.

Theorem 12 requires \(1\le M\le N\), coupling \(\gamma=1/256\), and an asymptotic sequence of grids. Table 9 uses \(N=2\), \(\gamma=0\), and includes \(M=4,8\).

The manuscript says the table “illustrates Theorem 12 directly.” Two rows violate its size restriction, and all four omit its interaction. Moreover, the \(M=2\) row has \(P_{\rm ord}<P_{\rm div}\), which is entirely compatible with an eventual asymptotic result but supplies no evidence for its eventual sign.

The coupled axial calculation uses a spatially constant horizontal profile and applies \(K=0\) to all three laws. The theoretical ordered law has unlimited occupations. The full three-dimensional tapered simulation is free.

**Fix.** Identify these as finite free-motion illustrations or truncated axial controls. Add admissible multi-grid computations, including fixed \(M\), growing \(M\), marked preparations and interacting cases.

### P1 — Controller extrema depend on floating-point floor operations

**Location:** `main.tex`, Table 8. `engine.py`, `part3_controller_tree_and_margins`.

For the stated floor implementation, exact arithmetic at site index \(i\) would give

\[
k=\left\lfloor\frac{128i}{N}\right\rfloor,\qquad
i'=i+\left\lfloor\frac N{32}-\frac{Nk}{128}\right\rfloor.
\]

At \(N=128\), this gives \(k=i\) and \(i'=4\) for every site. The exact extrema would both be \(4/128\). Table 8 instead reports \(3/128\) and \(5/128\).

At \(N=64\), exact arithmetic similarly gives \(i'=2\) everywhere, whereas the table includes a minimum of \(1/64\).

The engine forms the arguments using floating-point multiples of \(\pi\), then applies `floor`. Near integer boundaries this changes the selected codes and shifts. The resulting controller can remain within the allowed calibration tolerances. The claim of exact floor-based verification is nevertheless misleading.

The table's “mapped bijectively” qualification also requires the retained label as part of the output.

**Fix.** Compute grid codes and translations using integer arithmetic. Report separately the permitted calibrated variants and the exact label-assisted injection.

### P1 — Provenance tags blur the distinction between assumed estimates and arithmetic

**Location:** `main.tex`, §§4.3–4.4. `README.md`, `engine.py`.

The definition of `[Model input / derived bound]` refers to model parameters or cited theorem bounds. The central point-source margins and the layer-bit estimate have no supporting theorem citation or proof here.

Calling the subsequent subtraction `[Calculated]` correctly describes the subtraction alone. It does not authenticate either input bound.

The controller's \(1/100\) and divided-law \(10^{-4}\) performance claims similarly need proved or explicitly assumed provenance. The numerical engine's controller docstring claims to check the behavior of \(z(N,R)\), yet the function does not implement that calculation.

**Fix.** Separate model inputs, external estimates, proved inequalities and arithmetic consequences. Supply precise references or proofs for imported results.

### P1 — Reproduction and adversarial-test coverage are incomplete

**Location:** `reproduce.py`, `test_adversarial.py`, `README.md`, `TESTS.txt`, `MANIFEST.txt`.

The README promises exact byte agreement with the packaged fixture. The runner performs that comparison only if the fixture exists. No `fixtures.json` is supplied in this room.

The runner expects `model/engine.py` and `tests/test_adversarial.py`. The supplied manifest lists flattened names. The intended directory layout is inferable, but the literal manifest layout does not satisfy the runner's source requirements.

The adversarial suite's header claims a nonempty-output-directory refusal test. There is no such test in its body. Its non-Hermitian example checks one runaway matrix through an exponential unitarity residual. It does not establish a general Hermiticity check.

`TESTS.txt` reports engine assertions. It contains neither a successful manuscript-checker transcript nor an adversarial-suite transcript.

**Fix.** Supply the actual fixture and package tree, enforce reference-fixture presence when claiming byte reproduction, test the runner's refusal cases, and publish the complete test receipt. Add mutations of the erroneous formulas identified in this report.

### P2 — Notation, unfinished code commentary and editorial residue

**Location:** `main.tex`, Theorems 2–3, Figure 2, §4.2. `engine.py`, various functions.

- The imaginary-part sign in the fourth polarization probe depends on the inner-product convention. With the usual physics convention it is negative. Either sign gives the same zero-cross-term conclusion here. Specify the convention.
- Figure 2 labels its ordinate \(P/|D|^2\), while annotating bars with unnormalized probabilities. The zero bar also has a nonzero graphical height.
- The integer-code specification allows codes from \(-97\) through \(96\) if the exact stated floor-error rule is used on the half-open interval. A 195-code alphabet is sufficient but is not the exact attained range.
- `engine.py` contains unfinished development commentary including “Wait:”, `VERDICT.md`, `LEAK.md`, `AtRest/Silence`, “site & film,” and inconsistent descriptions of \(K=0\) versus \(K=1\) and which grids are simulated.
- One shear-test comment calls the symmetric excess 1. Its implemented weighted calculation and the table correctly give \(4/3\).
- The series-enclosure docstring initially gives the wrong signs for its elementary Fourier integral, subsequently corrects itself, and implements the corrected expression.

No explicit Lean or other proof-assistant invocation appears in the supplied sources. The manuscript contains house-style macros, institutional identifiers and a companion-repository reference. No forbidden-string list was supplied, so I cannot classify those identifiers as prohibited. All manuscript citation keys appear to have bibliography entries.

**Fix.** Remove unfinished commentary, reconcile documentation with executed code, define mathematical conventions, and correct the figure and code-range descriptions.

## 4. What is solid

### 4.1. Independent recalculation of the light-cone measure and static response

Put

\[
x=|a|^2,\qquad y=|b|^2,\qquad
\mu=\frac{y-x}{x+y}.
\]

Polar coordinates give

\[
d^2a\,d^2b=\frac14\,dx\,dy\,d\alpha_1\,d\alpha_2.
\]

The azimuth is \(\alpha_2-\alpha_1+\pi\). Integrating the common phase gives \(2\pi\). The remaining radial transformation is

\[
x=\frac K2(1-\mu),\qquad y=\frac K2(1+\mu),
\]

with absolute determinant \(K/2\). Hence

\[
d^2a\,d^2b\longmapsto
\frac14(2\pi)\frac K2\,dK\,d\mu\,d\phi
=\frac\pi4\frac{d^3p}{K}.
\]

All signs and factors in Theorem 1 hold. The omitted axes are null sets, and nonnegativity justifies the use of Tonelli.

For the numerical test function, the cone integral becomes

\[
\frac{\pi^2}{2}
\int_0^\infty K^3e^{-K}\,dK
\int_{-1}^{1}(1+\mu^2)\,d\mu
=\frac{\pi^2}{2}\cdot6\cdot\frac83
=8\pi^2.
\]

This agrees with the reported exact value.

The Haar-lift classification is sound. If the invariant measure vanishes away from the origin, the corresponding case \(C=0\) is immediate.

For \(r,\epsilon>0\), the remaining angular and radial integration gives

\[
G_\epsilon=a_0+\frac{C\pi^2}{r^2+(\epsilon+it)^2}.
\]

With the corrected antiderivative sign,

\[
-\Im G_\epsilon=C\pi^2F'_\epsilon.
\]

The endpoints are

\[
F_\epsilon(0)=-\frac1r\arctan(r/\epsilon),
\qquad F_\epsilon(\infty)=0.
\]

Therefore

\[
2\int_0^\infty-\Im G_\epsilon\,dt
=\frac{2C\pi^2}{r}\arctan(r/\epsilon)
\longrightarrow\frac{C\pi^3}{r}.
\]

Unit calibration gives \(C=\pi^{-3}\). Equal-time decay removes \(a_0\), leaving \(d^3p/(4\pi^2K)\).

**Result.** The final normalization is correct conditional on the response prescription. The printed differentiation is incorrect.

### 4.2. Independent recalculation of the pulse spectrum and power

The signed-wave cell coefficient is

\[
\frac{g}{2K}
=\frac{4\pi}{2L_{\rm box}^3K}
=\frac{\Delta^3}{4\pi^2K}.
\]

The two transverse polarizations have already been summed in \(|J_\perp|^2\). No further degeneracy factor belongs in this expression.

For the prescribed trajectory the natural-unit current contributes

\[
|J_\perp|^2
=\frac{\kappa}{\hbar c^3}(1-\mu^2)|A|^2.
\]

Multiplying by the radial measure \(\omega^2\,d\omega\,d\Omega\), the \(1/K\) cell coefficient and \(1/T\) yields equation (14).

At broadside resonance,

\[
A(\Omega,0)
=\frac{QV}{\Omega}\int_0^{2\pi}\sin x\,e^{ix}\,dx
=\frac{i\pi QV}{\Omega}.
\]

Consequently,

\[
D_*=\frac{\kappa Q^2V^2}{8\pi\hbar c^3},
\qquad
2\pi D_*=\frac{q^2\beta^2}{4}.
\]

For the total power, write \(B=1-\mu\dot z/c\). The retarded coordinate satisfies \(du=B\,dt\), with \(B\) strictly positive. Differentiating \(h=Q\dot z/B\) gives

\[
\frac{dh}{du}
=\frac{Q}{B}\frac{\ddot z B-\dot z\dot B}{B^2}
=\frac{Q\ddot z}{B^3}.
\]

The zero extension of \(h\) is continuous at the endpoints and has square-integrable weak derivative. The half-line Parseval factor is \(\pi\), giving

\[
\int_0^\infty\omega^2|A|^2\,d\omega
=\pi Q^2\int_0^T\frac{\ddot z^2}{B^5}\,dt.
\]

Angular integration then gives

\[
\overline P=\frac{2\kappa Q^2}{3c^3T}
\int_0^T\frac{\ddot z^2}{(1-\dot z^2/c^2)^3}\,dt.
\]

For \(b=1-\beta^2\), the quarter-cycle integral reduces to

\[
\begin{aligned}
\int_0^\infty\frac{1+w^2}{(1+bw^2)^3}\,dw
&=\frac{3\pi}{16\sqrt b}
+\frac{\pi}{16b^{3/2}}\\
&=\frac{\pi(3b+1)}{16b^{3/2}}.
\end{aligned}
\]

The final result is

\[
\boxed{\overline P=
\frac{\kappa(QV\Omega)^2(4-3\beta^2)}
{12c^3(1-\beta^2)^{3/2}}}.
\]

Every substantive sign, power of \(c\), frequency factor and polarization factor in this calculation holds.

The oscillator solution would be more explicit with \(i\dot B=\bar f\alpha B\) for its scalar prefactor and an integrable drive on a finite observation interval. The prescribed pulse satisfies the needed regularity.

The three-state freedom is also real. Expanding \(e^{-itH_b}\) gives leading amplitudes \(-it\) and \(-ibt\). The finite generator therefore permits an independent emission coefficient.

### 4.3. Exchange symmetry and the 24-state contrast

The displayed six-dimensional matrix has the required relabeling symmetry and outgoing reflection. Both are used to establish \(V_{21}=V_{20}\). The even and odd blocks in (18) follow directly from the normalized pair sums and differences.

The outgoing odd state is isolated. The incoming odd state still couples to a photon state with matrix element one.

For parallel spin, the two outgoing writings have amplitudes \((D+zX)/\sqrt2\). Their probabilities sum to \(|D+zX|^2\). For opposite spin, the two spin strings are orthogonal, and the corresponding result is \(|D|^2+|X|^2\).

Thus the exact coincidence identities are

\[
P_{-,\parallel}=0,\qquad
P_{\pm,\perp}=2|D|^2,\qquad
P_{+,\parallel}=4|D|^2.
\]

The leading radiation probability is \(t^2+O(t^4)\) for either parallel exchange sector. The unpolarized antisymmetric average is \(|D|^2\).

The exchange-weight law follows from orthogonality of invariant sectors for every commuting measurement operator. For the specified state \(\sqrt w E+i\sqrt{1-w}O\), the page probabilities are indeed \(1/2,1/2\), independently of \(w\).

These results establish an obstruction inside the stated finite model. They do not establish a general obstruction to relativistic spin-statistics arguments, whose additional hypotheses are absent here.

### 4.4. Vacancy shear and corrected two-photon coefficient

The vacancy proof works at the level of individual fibers.

For \(k\) copies of occupied mode \(x\) and a vacant partner, the mean weighted squared norm is

\[
\frac12\left(\frac23+\frac43+2^k-2\right)|a|^2
=2^{k-1}|a|^2
\]

for \(k\ge1\). Every repetition with \(k\ge2\) creates positive excess. No cancellation by other fibers is possible.

After repeats are removed, the remaining two-slot excess is

\[
\frac23|a+b|^2.
\]

Its vanishing is exactly the transposition relation. The four-slot \(\varepsilon\otimes\varepsilon\) example is invariant on its original two modes, and its four nonzero entries each contribute \(1/4\) additional excess upon testing against the vacancy.

For the two-photon calculation, fix the old register, final electron writing and the two slots occupied by the spare mode. Let \(F_{xy}\) denote the incoming amplitude with \(x,y\) in those slots, and define

\[
J=F+F^{\mathsf T},\qquad A=MJM^{\mathsf T}.
\]

Expanding the unitary gives

\[
\Pi_2 U(t)\Psi=-\frac{t^2}{2}\Pi_2H^2\Psi+O(t^3).
\]

The two-emission amplitude in \(H^2\Psi\) is \(2A_{kj}\) for a distinct-channel occupation \(k<j\). It is \(\sqrt2 A_{kk}\) for a repeated-channel occupation. These factors account for both time orders and the bosonic occupation normalization.

The coefficient for this final electron writing is therefore

\[
\begin{aligned}
\lim_{t\to0}\frac{P_2(t)}{t^4}
&=\frac14\left(
4\sum_{k<j}|A_{kj}|^2+
2\sum_k|A_{kk}|^2\right)\\
&=\frac12\|A\|_F^2.
\end{aligned}
\]

One sums this expression over the orthogonal final electron writings and old-register states.

For a normalized repeated product \(F=vv^{\mathsf T}\),

\[
\frac12\|2(Mv)(Mv)^{\mathsf T}\|_F^2
=2\|Mv\|^4.
\]

The rank-one bright vector has \(\|Mv\|^2=4\), giving 32. The identity vertex has \(\|Mv\|^2=1\), giving 2. Both quoted coefficients are correct.

Full column rank makes \(MJM^{\mathsf T}=0\) imply \(J=0\), using a left inverse and its transpose. A kernel vector produces a nonalternating silent leading coefficient. The stationary dark-pair example additionally has a vanishing zero-photon Hamiltonian block, so its all-time darkness follows.

### 4.5. Uniform original-rate separation at the specified final time

Theorem 10 is particularly strong within its declared scope.

The plateau contains at least \(4N^3\) sites in a grid of \(1728N^3\) sites. Thus

\[
P_{\rm pass}\ge\frac1{432}.
\]

The normalized comparison slab has \(288N^3\) sites. Positivity and \(f^2\le f\) give

\[
\langle v,u\rangle\ge
\sqrt{\frac{4N^3}{288N^3}}
=\frac1{\sqrt{72}}>\frac1{10}.
\]

The slab's transverse constancy selects axial Fourier momenta. Its free evolution at \(T=3Nh\) is an exact \(3N\)-cell translation.

The four distinct photon occupations are orthogonal. Recoil is a permutation of momentum indices and each relevant Pauli matrix is unitary. The perturbing interaction on the vacuum trajectory therefore has norm \(2\gamma\). Duhamel gives

\[
\|U_{\rm orig}(T)v-w\|
\le2\gamma T=\frac{\pi}{256}<\frac1{64}.
\]

The detector equals one on the translated slab. Hence

\[
P_{\rm orig}>
\left(\frac1{10}-\frac1{64}\right)^2
=\frac{729}{102400}
>\frac1{144}.
\]

Multiplication by the acceptance bound gives \(1/62208\) per offer.

At completed ordered legs there are exactly \(N\) vertical shifts, and the horizontal couplings preserve vertical position. The maximum vertical displacement is \(a\), establishing the ordered zero. The continuous-meter blur calculation also holds, giving the stated \(1/288\) separation.

The proof uses an amplitude comparison and survives arbitrary occupation caps. I found no missing factor or sign in this argument.

### 4.6. The controller and decision calculation have useful independent support

The register-assisted translation is reversible by construction. The bound \(Am^3\ge(12N)^3\) follows from orthogonality of the output columns. The spill identity expands exactly to \(|9U-8V|^2\).

I also find an independent route to the missing original-law controller estimate. For a vacuum input supported in \([0,a/16]^3\), introduce

\[
S(x)=\sum_d(2-2\cos x_d).
\]

On a no-hit cell, calibration implies \(|x_d|\le141a/128\), giving \(S<1\), whereas globally \(S\le12\).

For free original propagation write \(U_p=e^{-it\sigma\cdot p}\). The SU(2) identity gives, for a unit spinor \(\chi\),

\[
\|(U_{p+e_d}-U_p)\chi\|^2
\ge 2(1-\cos t)(|p+e_d|-|p|)^2
-\|\widehat{p+e_d}-\hat p\|^2
\]

for the stated stopping window, away from Fourier wraparound.

For \(|p|\ge12\), summing over \(d\) gives a lower bound

\[
2(1-\cos t)(1-\sqrt3/22)^2-3/132>1.54.
\]

A state supported in the controller cube has mass at most \(1/128\) in each individual momentum slice, by Cauchy–Schwarz. The three wraparound slices and \(|p|<12\) together have mass below \(3/128+(23/128)^3<0.03\).

Discrete Parseval and the triangle inequality then give

\[
\sqrt{\mathbb E_{\rm free}S}
\ge\sqrt{0.97\cdot1.54}-\sqrt3\,a/16>1.16.
\]

Consequently the free outside-box probability exceeds \((1.16^2-1)/11>0.03\). The vacuum interaction changes its square-root probability by at most \(2\gamma T<0.013\). This leaves ample margin above \(1/100\).

The conditional decision argument is sound. Given the assumed history-wise probability bounds, the generating-function estimates yield

\[
\Pr_{\rm orig}(S_{6300}<21)
\le(2e^{-15/16})^{21},
\]

\[
\Pr_{\rm low}(S_{6300}\ge21)
\le(e^{1/4}/2)^{21}.
\]

Both are below \(0.8^{21}<0.01\). Independence between launches is unnecessary when the conditional bounds hold.

These calculations support important components of Proposition 2. They leave the false fractional-leg darkness claim and the missing complete low-rate analysis to be corrected.

### 4.7. The continuum claims appear mathematically recoverable

The following is my own reconstruction from the supplied Hamiltonians. It explains why my confidence in several asymptotic conclusions is appreciably higher than my assessment of their manuscript proofs.

**Finite-cutoff comparison.** On vacuum input, the \(r\)-th interaction-picture Dyson term has norm bounded by

\[
\frac{(8\gamma T)^r}{\sqrt{r!}},
\]

since after \(r-1\) emission or absorption events each ladder factor is at most \(\sqrt r\). Free propagation preserves occupation. The resulting summable tail controls replacement of unrestricted occupation by a large fixed cap uniformly in \(N\) and in larger caps.

For the manuscript's soft cutoff, its weight changes by at most \(2/R\) across an emission edge. Each row and column has at most eight ladder transitions, with relevant ladder factors bounded by \(\sqrt{R+2}\). These estimates allow the generous stated \(72/\sqrt R\) bound. On the enlarged cutoff support the generator norms are bounded by a constant times \(R\), also well within the manuscript's generous \(512R\) allowance.

Writing \(V\) for the divided vector and \(\Psi\) for the full ordered vector, with \(W\) extended by zero outside the retained occupations, gives

\[
2(1-\Re\langle V,W\Psi\rangle)=
\|\sqrt W(V-\Psi)\|^2+
\|\sqrt{1-W}V\|^2+
\|\sqrt{1-W}\Psi\|^2.
\]

This controls \(\|V-\Psi\|^2\) by \(4z\) and avoids the omitted-mass difficulty for general effects.

For fixed continuous sampled envelopes, approximation by a fixed trigonometric polynomial establishes the necessary Fourier tightness. Choosing, for instance, \(R=\min(K+1,N^{1/4})\) then works.

**High-frequency propagation.** The stronger conclusions require additional analysis. Fix a finite occupation cap and parameterize the conserved charge-plus-light momentum block by its initial vacuum momentum \(p\). Away from the finitely many recoil boundary slices, each generator takes the form \(p_d\sigma_d+R_d\), with \(R_d\) independent of \(p\). Put \(q=hp\).

The free one-cycle matrices of the two laws have eigenphases \(\pm\alpha(q)\), with

\[
\alpha_{\rm div}(q)=|q|,
\]

and

\[
\cos\alpha_{\rm ord}(q)=
\cos q_x\cos q_y\cos q_z+
\sin q_x\sin q_y\sin q_z.
\]

The plus sign follows from the specified order \(y,x,z\).

For a fixed cap, the interacting cycle is \(C(q,h)=D(q)+hE(q)+O(h^2)\), where \(D\) is the free cycle. Away from phase crossings, let \(\Pi_\pm\) be its spectral projections and \(g\) the eigenvalue separation. In the free spectral decomposition the off-diagonal first-order correction can be removed by a unitary conjugation \(e^{hX}\) with

\[
X_{st}=-\frac{E_{st}}{\lambda_s-\lambda_t},\qquad s\ne t.
\]

Unitarity makes \(X\) anti-Hermitian. The remaining cycle error is \(O(h^2/g)\). Over \(N=a/h\) cycles the accumulated error is \(O(h/g)\). The diagonal first-order correction generates a bounded unitary within each band.

For any fixed spatial Fourier character \(e^{i\ell\cdot x}\), the probability expectation pairs blocks \(p\) and \(p+\ell\). Their within-band interaction unitaries differ by \(o(1)\) whenever \(h/g\to0\). The relevant phase difference becomes

\[
N[\alpha(q+h\ell)-\alpha(q)]
=a\,\ell\cdot\nabla\alpha(q)+o(1).
\]

Thus the limiting propagation of position observables is governed by the two velocities \(\pm a\nabla\alpha(q)\), with weights given by the free spin projections.

Near \(q=0\), the ordered and divided eigenprojectors differ by \(O(|q|)\), and their velocities differ by \(O(|q|)\). For \(|p|\to\infty\) with \(hp\to0\), the spectral error \(h/g\) tends to zero. Bounded momenta are handled directly by the finite-dimensional product expansion. Vanishing one-cell variation puts asymptotically all incident momentum mass near \(q=0\), which supplies the missing mechanism behind Theorem 11(2).

This argument also explains the shrinking-cube result.

- For \(M\to\infty\) with \(Mh\to0\), the incident variation vanishes, bounded-momentum mass vanishes, and the initial position tends to the origin. Both laws consequently concentrate on the radius-\(a\) sphere for continuous position observables.
- If \(Mh\) stays positive, normalized cube indicators form a Fourier-tight family along convergent-width subsequences. The stronger norm comparison applies, including to the binary reader.
- For arbitrary fixed finite support, the scaled Fourier density is a squared trigonometric polynomial. The divided propagation again has limiting radius \(a\), apart from measure-zero crossing sets. The ordered propagation has an open set of velocities of smaller magnitude.

The lamp can be handled using its continuous score

\[
s(x)=\sum_d[2-2\cos(x_d-\pi/1536)].
\]

The two rounding stages change the normalized score by at most \(0.0009\). Scores below \(0.2081\) guarantee acceptance, and scores above \(0.2099\) guarantee rejection.

For example, consider the open momentum box

\[
|q_d-\pi/4|<1/8
\]

in each axis. The free ordered formula gives \(|\nabla\alpha_{\rm ord}|<0.68\) there, by differentiating the displayed cosine product. Its limiting positions lie safely within the lamp, even with the small displacement allowed for the fully marked cube. The divided limiting sphere lies safely outside it.

The box has normalized momentum volume

\[
\frac{(1/4)^3}{(2\pi)^3}
=\frac1{512\pi^3}
> \frac1{136^2}.
\]

For a point source the scaled incident density is uniform. For a normalized finite-support superposition its Fourier polynomial cannot vanish on this entire open box. The integral of its squared modulus over the box is strictly positive and has a positive minimum on the fixed finite-dimensional unit sphere. This supplies the missing uniform ordered lower bound together with a divided upper bound tending to zero. Passive finite registers can be summed by convexity.

The occupation-tail estimate permits removal of the fixed cap. For a uniform assertion over all finite divided caps, small caps are handled individually, and sufficiently large caps are controlled by the same tail estimate.

This reconstruction supports the physical-width and bounded-support conclusions and the fully marked-site separation. It requires the spectral control absent from the submitted proof. The manuscript's translate-and-dimension calculation is valid as a conditional lower-bound argument, and its quoted dimension ratio is correct.

### 4.8. The unread layer-bit mechanism has an independent elementary check

Let \(Z_d\) multiply the site amplitude by \((-1)^{i_d}\). This shifts the corresponding momentum by half the reciprocal grid.

On a completed ordered \(d\)-leg, the momentum shift changes its spin translation by the scalar factor \(-1\). The other legs commute with the modulation, including their position-diagonal recoil factors. Hence a modulated input has exactly the same inclusive spin probabilities as the unmodulated input under completed ordered legs.

Tracing out an alternating-layer bit gives the equal mixture of the original and modulated inputs. Averaging the complementary spin readings in the two settings therefore gives exactly \(1/2\).

For the divided law, the free spin-flip probability at momentum \(p\) is

\[
\frac{p_x^2+p_y^2}{|p|^2}
\sin^2\left(\frac{T-2h}{3}|p|\right).
\]

A plain cube has variation \(6/M\). At \(M\ge180000\), the unmodulated mass outside \(|hp_d|\le0.1\) in every coordinate is below \(0.0034\), using the Fourier expression for one-cell variation.

After \(z\)-modulation this puts nearly all mass along the \(z\)-boundary, where the transverse spin-flip factor is below \(0.0022\). Its total free flip probability is below \(0.006\).

After \(x\)-modulation the transverse factor exceeds \(0.998\) on the corresponding good region. Pairing momenta separated by \(3e_x\) changes the sine argument by almost \(\pi/2\). The sum of the two sine squares exceeds \(0.99\) there. The three wraparound slices cost at most \(3M/(12N)\le1/256\), and the shifted momentum-weight difference in \(\ell^1\) is bounded by \(6Mh<0.05\). This gives a free \(x\)-modulated flip probability above \(0.46\).

The divided interaction changes any of these probabilities by at most \(4\gamma T/3<0.009\) through the vacuum Duhamel bound. Averaging the two settings and the two unread-bit components leaves much more than the claimed \(1/4000\) separation.

The conclusion is credible and independently derivable. The manuscript supplies only the mixture decomposition and the assertion of the crucial spin estimate.

### 4.9. Attribution and finite numerical work

The light-cone identity is expressly identified with the Kustaanheimo–Stiefel identity. The driven oscillator and classical radiation results have named references, and the manuscript cites spin-statistics and product-formula literature. Standard Haar uniqueness, Tonelli and Parseval arguments are recognizable and named.

I found no demonstrated instance of a standard result falsely claimed as an original discovery. The missing references for the specific asymptotic estimates are a separate and substantial problem.

The Python implementation contains meaningful checks of the three-state model, the exchange commutators, the 24-state versus reduced-block evolution, representative mixtures, the weighted shear examples, the resting-pair Hamiltonian and finite-grid propagation. Its Pauli-matrix signs, Fourier transform normalization, recoil indexing and ordered-cycle multiplication agree with the corresponding supplied equations on inspection.

## 5. Confidence

The probabilities below refer to mathematical truth or physical validity as specified in each row. They are independent of whether the manuscript has supplied a complete proof.

| Claim | Probability | Reason |
|---|---:|---|
| C1. Finite conservation and exchange obstruction | 99.99% | Direct finite-matrix and permutation identities under explicit hypotheses. |
| C2. Pushforward, classification and final calibrated measure | 99.9% | Independent recalculation confirms the result after correcting the antiderivative sign. |
| C3. Physical calibration and shared-coupling identification | 50% | Neutral assessment of the empirical identification within this proposed architecture. The room contains no independent physical measurements establishing it. |
| C4. Conditional pulse spectrum, power and free coupling | 99.9% | The normalization, retarded-time calculation, angular integral and counterexample independently check out. |
| C5. Exchange contrast, mixture and restricted purity criterion | 99.9% | Exact block structure and sector orthogonality establish the substantive identities. |
| C6. Averaged vacancy-shear criterion | 99.99% | The fiberwise excess calculation is decisive. The additional individual-shear equality has probability 0%. |
| C7. Theorem 9 as printed | 0% | Equation (22) gives 48 in its own purported 32 example. The corrected rank criterion has confidence 99.9% under the necessary apparatus hypotheses. |
| C8. Original-rate separation at the stated final time | 99.99% | Independent slab-overlap, recoil-norm and support calculations agree. |
| C9. Complete late-window and controller guarantee as stated | 0% | Exact fractional-leg darkness is mathematically false. The conditional statistical calculation exceeds 99.9% confidence. |
| C10. Divided-rate continuum conclusions | 97% | The manuscript's cutoff extension fails, but the neighboring-momentum spectral argument provides strong independent support. |
| C11. Cube criterion and unread-record conclusions | 96% | The independent velocity, spectral-support and modulation calculations support the conclusions. The submitted proofs omit essential uniform estimates. |
| C12. Comprehensive numerical verification and certification | 0% | The source omits claimed checks, reports prematurely rounded ratios, and does not provide rigorous numerical enclosure arithmetic. |

**Confidence in the work as a whole: 0%.**

Here “the work as a whole” means that all advertised main theorems, displayed formulas, uniform guarantees and comprehensive verification claims are correct as submitted. Explicit counterexamples and arithmetic contradictions rule out that conjunction. This assessment does not diminish the individual results established above.

## 6. What would change my mind

### Toward acceptance

The following revisions would materially change the verdict.

1. Correct the signs in Theorem 2, the individual-shear qualification, equation (22), and the short-time numerical ratios.
2. Restrict exact ordered darkness to completed legs or provide a separately defined and proved interpolation law. Rebuild the late-window guarantee accordingly.
3. Supply a self-contained continuum proof, including uniform occupation tails, the high-frequency fixed-reader argument, and the limiting spatial propagation of shrinking sources.
4. Establish both sides of the finite-support lamp comparison, including coherent superpositions and unread registers. Define the envelope and prove the calibration margins.
5. Include the controller dynamical bounds and layer-bit calculation in the manuscript.
6. Narrow the physical claims to the actual response assumptions and explicitly identify the observations needed to validate them.
7. Supply the full reproduction package, repair the checker and rounding paths, and either implement rigorous numerical enclosures or withdraw the certification language.

A substantially shortened submission centered on the conditional radiation calculation, finite exchange identities, corrected selection criteria and Theorem 10 would already have a strong mathematical basis.

### Toward a more negative assessment

My assessment of the salvageable components would fall if independent reconstruction of the Hamiltonians revealed missing transitions, if the supplied numerical summary could not be reproduced from the actual source package, or if the high-frequency spectral argument failed under the intended conserved-sector embedding.

Physical claims would require reassessment if the proposed response measure, polarization calibration or controlled preparations proved incompatible with the intended microscopic dynamics. The supplied material does not settle those questions.

## 7. Not checked

- I did not execute Python, regenerate fixtures, compile the manuscript, or compare file hashes. The requested review was limited to the inline texts.
- `fixtures.json`, the reproduction receipt, `LICENSE`, the house-style file and the referenced referee directory were absent. Their contents and the advertised byte-for-byte reproduction could not be verified.
- I did not independently numerically recompute every quadrature, large matrix exponential or three-dimensional grid entry. Agreement with `TESTS.txt` is documentary evidence, with the specific rounding defect identified above.
- I could not inspect the cited publications or verify DOI resolution, bibliography metadata, precise lemma numbering, or whether the external preprints contain the omitted estimates. The supplied citation keys are internally consistent.
- I did not inspect the rendered PDF visually. The extracted text generally follows the manuscript, with predictable losses of mathematical typography. The substantive errors identified above are present in the TeX source itself.
- The independent continuum reconstruction in Section 4 is a mathematical audit argument. I did not perform a separate formal verification of every uniform spectral remainder or an exhaustive numerical stress test across occupation caps and grid sequences.
- No laboratory data, apparatus specifications sufficient for construction, or independent experimental calibration records were supplied. The identification of these mathematical models with actual electrons, radiation and microscopic motion remains unverified.
