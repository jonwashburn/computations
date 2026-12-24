<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:57:31.865237+00:00, input_sha256=b7553bf3fd62ded34f2ac9d3ee4e5e6b0ae35dc088f0b54da13420382afc66cb -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several useful finite-dimensional results, including the free-clock estimates, the massive transition-current identity, a conditional noisy CHSH calculation, and a substantial distinction between polynomial and exponential energy-moment constraints. It does not establish the complete autonomous relativistic experiment advertised in the abstract. The most important problem is the failure of the mathematical chain connecting the charged dynamics to the claimed calibrated experiment, beginning with an incorrect coherent-state phase and continuing through an unproved finite-page approximation and an unresolved carrier-localization issue. There are also independent errors in the optical-ring and early-detection proofs. The companion contains reusable calculations, but its claim of exhaustive independent verification is false.

## 2. Claims

The classifications below distinguish a valid subsidiary calculation from the larger claim for which it is used. A failed attempted proof is classified as ARGUED where its conclusion remains unsupported.

| ID | Central claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The reciprocal charged generator admits the displayed exact coherent radiation solution, normalized packet solutions, and coherent-state visibility. | ARGUED for the solution as stated. PROVED for the overlap identity. | `main.tex`, Theorem `thm:coherent` | The coherent amplitude equation and overlap modulus are correct. The defined global phase omits a necessary radiation contribution. |
| C2 | Positive ray cubature, explicit radiation and coherence bounds, and finite matrix approximations realize the continuum charged evolution. | PROVED for the basic cubature and radiation estimates, subject to the hypotheses below. ARGUED for the complete approximation claim. | Theorem `thm:cubature` | The resource moments and count/energy constants check out. The packet coherence and finite-page convergence statements require additional definitions and proofs. |
| C3 | Finite Fourier clocks approximate prescribed motion autonomously on fixed finite pages, at the stated bare energy cost. | PROVED | Theorem `thm:clock` | Valid for continuous pointer couplings, a fixed finite charged system, positive duration, and free initially localized hands. The pointer MSE theorem concerns free hands. |
| C4 | A normalized conserved in-span massive current exists uniquely, approaches the affine current at large mass, and yields occupation-independent energy control. | PROVED for the current, finite-matrix limit, and energy estimate with uniform vertex majorants. | Theorem `thm:massive` | The displayed energy budget is an upper bound on a positive observable. The description of that number as a positive spectral floor is incorrect. |
| C5 | A semibounded transverse-recoil model matches the exact continuum visibility and exhibits a positive spacelike commutator on the same preparation. | PROVED for the band argument and specified commutator algebra. ARGUED for the full calibration. ASSUMED for the continuum target range. | Proposition `prop:band`, Theorem `thm:commutator` | The local algebra is sound. The numerical calibration omits a relative phase, and the claimed continuum target is an input to the theorem. |
| C6 | Five reciprocal turns prepare an entangled source, and independent imperfect measurements yield the stated all-trials CHSH law. | PROVED for the finite circuit and conditional probability law. ASSUMED for settings and noise. | Bell source subsection, Theorem `thm:bell` | The circuit and main probability formula check out. Two rounded lower bounds are invalid at the stated input endpoints. |
| C7 | Positive-energy carriers implement a complete relativistic Bell voyage with local stations, frame-independent memories, and a universal half-tick leakage bound. | PROVED for the isolated Fourier kernel and boost geometry. IDENTIFIED for physical transport. ARGUED for the complete voyage. | Theorem `thm:bell`, Proposition `prop:leak` | The identification of a momentum-correlated carrier and hub reference with a locally accessible localized carrier is unestablished. |
| C8 | Calibration and bounded emitted energy force an optical-ring discrepancy independent of mode count, including a stronger normalized-profile floor. | PROVED for the conditional polynomial argument. ARGUED for the stronger assertion as stated. | Theorem `thm:ring` | The main complex-analysis argument works with the specified transfer polynomial. The stronger floor needs a missing alignment hypothesis. |
| C9 | The single-mode experiment gives \(64/81\) versus zero, while the Chebyshev family achieves the advertised finite window and must eventually use divergent energy. | PROVED for the specified single-mode matrix. ARGUED for the Chebyshev device and its asymptotic application. | Proposition `prop:singlemode` | The polynomial recurrence establishes numerical quotients. It does not establish the device-level discrepancy or calibration estimates used in the argument. |
| C10 | Finite generators preclude exact delayed response, and positivity plus a mean-energy cap gives a dimension-independent early-count floor. | PROVED for analyticity. ARGUED for the quantitative result in the submitted proof. | Theorem `thm:horizon` | The holomorphic matrix element in part (b) has the wrong time dependence. The result appears repairable with the same constants. |
| C11 | Arbitrarily many fixed polynomial moments permit uniform early-information hiding, while exponential tails impose a positive finite-test obstruction. | PROVED, with minor qualifications | Theorems `thm:hiding` and `thm:bandwidth` | The underlying construction and finite-difference argument are sound for a nondegenerate early interval. The numerical example does not implement exact moment matching. |
| C12 | The companion independently recomputes and checks every numerical claim, table, inequality, and matrix assertion. | ARGUED and contradicted by inspection | Appendix, `README.md`, `reproduce.py`, `check_paper.py`, engine and tests | Coverage is selective, several inputs are hard-coded, and the supplied files do not constitute the advertised executable package. |

### Physical and experimental premises

The manuscript explicitly admits externally scheduled macro-stages, positive smoothing, finite pages, fresh product setting registers, and independent noise channels in its final scope section. These are genuine assumptions. They carry substantial parts of the experimental interpretation.

The identification of the reciprocal generator with electromagnetic radiation requires additional physical evidence. Agreement would need to be tested against independently calibrated radiation spectra, angular distributions, momentum recoil, and interference phases for the same charge histories.

The carrier identification requires measurements of position and record accessibility at a station with the hub reference unavailable locally. The Bell noise identification requires independent detector characterization and measured joint frequencies, including missed trials. No such observations are supplied.

## 3. Problems

### P0 — Stop-ship

**P0.1 — The displayed coherent solution has an incorrect phase.**

**Location:** `main.tex`, Theorem `thm:coherent`, equation `eq:dressed_char` and its proof.

The theorem defines the phase by saying that

> \(\Phi_{\mathrm{pair}}(t)\) integrates the longitudinal charge-density self and pair potential at positions \(X_i(t)\).

The proof subsequently requires that

> its real part \(\operatorname{Re}(\alpha_k\overline{D_k})\) enters the purely real global phase derivative \(\dot{\Phi}_{\mathrm{pair}}(t)\).

These are different definitions. The second contribution generally does not vanish.

With \(U\) the longitudinal potential, the necessary equation is
\[
\dot\Phi
=
U+\sum_k\operatorname{Re}(\alpha_k\overline{D_k}).
\]
The omission already invalidates the claimed pointwise Schrödinger equation in the vacuum sector. The detailed derivation appears in Section 4.

This matters beyond an overall phase convention. Different alternatives and packet offsets can acquire different radiation phases.

**Fix:** Define the full phase in the theorem, integrate it separately for each branch and offset, and propagate the correction through the coherence estimate, ordering argument, calibration calculation, and code.

---

**P0.2 — The finite-page convergence assertion lacks a defined common norm and the principal approximation estimates.**

**Location:** `main.tex`, Theorem `thm:cubature` (c), with consequences for Theorems `thm:clock`, `thm:massive`, and `thm:bell`.

The claim is

> finite left-endpoint matrix products converge in vector norm to \(\Psi\) with error at most \((M+1)t\varepsilon_{\mathrm{cut}}\).

The displayed \(\Psi\) is a momentum character with constant modulus in momentum, not an \(L^2\) vector. A normalized compact-offset packet is an \(L^2\) vector, but a finite list of exact momentum pages has no specified isometric embedding into that space.

The proof discusses only the occupation taper. It does not supply:

- An embedding or comparison space for the finite momentum states.
- Bounds on the momentum boundary errors from every recoil, pair transfer, and probe shift.
- A relationship between progression lengths and \(\varepsilon_{\mathrm{cut}}\).
- A time-mesh estimate for left-endpoint products.
- A definition of \(M\) sufficient to establish the claimed uniform estimate.
- A complete estimate comparing the weighted costs of the tapered and untapered target states.

The inequality for the occupation taper addresses one genuine part of this problem. It cannot establish the entire claim.

**Fix:** Specify the target as a normalized packet or an explicitly defined finite-observable approximation. Construct the comparison maps and prove separate spatial, occupation, time-discretization, and weighted-cost estimates. State the order in which approximation parameters are chosen.

---

**P0.3 — The carrier localization claim conflicts with the stated reciprocal reference unless the observables are explicitly relational.**

**Location:** `main.tex`, 64-cell carrier subsection, Theorem `thm:bell` (b), Proposition `prop:leak`. Also `model_engine.py`, `carrier_launch_unitary_check` and `carrier_dirichlet_prob`.

The manuscript describes each carrier as

> paired with a reciprocal hub reference carrying momentum \(-k\bmod n\)

and asserts that the Householder operation creates

> the localized origin state \(u=n^{-1/2}(1,\dots,1)^T\).

On the stated momentum-correlated sector the corresponding physical state is
\[
|\Omega\rangle
=\frac1{\sqrt n}\sum_k |k\rangle_C|-k\rangle_R.
\]
Consequently,
\[
\operatorname{tr}_R|\Omega\rangle\langle\Omega|
=\frac1n\sum_k|k\rangle\langle k|
=\frac{I_C}{n}.
\]
Free phases leave this reduced state unchanged. A carrier-only position measurement therefore gives \(1/n\) at every site, including integer ticks.

The Dirichlet kernel is valid for the coherent sector coordinate. With the reciprocal reference included, that coordinate can represent a relative position. A station's ability to measure or act on this coordinate using only local resources has not been established.

The code treats the \(n\)-component sector vector directly. It never constructs the carrier-reference tensor product or tests a carrier-only measurement.

**Fix:** Specify the physical Hilbert space, the position observables, their support, and the reference resources available at each station. Either construct genuinely local reception and processing on that space or restrict the result to a relative-coordinate circuit.

---

**P0.4 — The claimed normal-line calibration uses a different overlap from the corrected dynamics.**

**Location:** `main.tex`, Theorem `thm:commutator` (a). `model_engine.py`, `normal_line_bounds`, especially `k_cos2_packet`.

The code averages
\[
\exp\!\left[
-\frac{G}{2}\left(\frac{q\pi}{2}\right)^2
\left|\sum_i e^{iz_i}\right|^2
\right].
\]
This is the coherent-overlap modulus for the branch assignment described in the engine comments, with two positive charges active in one branch and two negative charges active in the other.

It is not generally the real part of the full unread overlap.

For that assignment, put
\[
S_+=e^{iz_{L+}}+e^{iz_{R+}},\qquad
S_-=e^{iz_{L-}}+e^{iz_{R-}}.
\]
The missing dynamical phase from P0.1 for the resonant pulse is
\[
\Phi_{\mathrm{rad},\pm}
=-\frac{3\pi}{16}Gq^2|S_\pm|^2.
\]
For example, writing \(\tau=t-2\pi\), the convolution entering this phase is
\[
\int_0^\tau\sin(\tau-u)\frac{\sin u}{2}\,du
=\frac{\sin\tau-\tau\cos\tau}{4}.
\]
Integrating its product with \(\sin\tau/2\) from \(0\) to \(2\pi\) gives \(3\pi/16\). The two propagation signs yield the factor \(Gq^2|S_\pm|^2\).

The two branches generally have different \(|S_\pm|^2\). Symmetry of the offset distribution can cancel the imaginary part of the averaged overlap. Its real part still contains the cosine of the phase difference.

There is also a separate numerical issue. The code uses eight midpoint nodes per offset, despite comments discussing exact integration and much higher accuracy. Even for the modulus-only calculation, the continuous probability density coded as \(2\cos^2(\pi z)\) gives
\[
\mu=\mathbb E e^{iz}
=2\sin(1/2)\frac{4\pi^2}{4\pi^2-1},
\qquad
\mathbb E\left|\sum_i e^{iz_i}\right|^2=4+12\mu^2.
\]
The leading calibration value is consequently
\[
G_0=\frac{64}{\pi(4+12\mu^2)}
\approx1.304745.
\]
The bounded range \(49/4\le|\sum_i e^{iz_i}|^2\le16\) bounds the correction from averaging the exponential to less than \(3\times10^{-6}\) in \(G\). This excludes the reported continuous-packet calibration \(1.30481\), even before correcting the phase.

The density extended by zero is also not \(C^\infty\) at the aperture endpoints.

**Fix:** Derive the actual branch overlap, include the radiation phase, specify the packet amplitude and probability measure separately, and use controlled quadrature with a convergence or error certificate. A continuity-based existence result may survive these corrections.

---

**P0.5 — The all-time energy number is described as a positive energy floor, which the theorem does not prove.**

**Location:** `main.tex`, abstract, summary table, Figure `fig:clock`, Theorem `thm:massive`, and scope discussion.

The abstract claims

> a cutoff-independent all-time positive energy floor \(K + m/3 + (n-1)/2 + 5/(16384\pi)\).

The actual theorem states
\[
0\le
\left\langle K_{\mathrm{mov}}+\tfrac12L+D+V\right\rangle
<
K+\frac m3+\frac{n-1}{2}+\frac5{16384\pi}.
\]

This is an upper bound on a positive energy account for a particular preparation.

The spectral lower form bound obtained from the proof is
\[
H\ge -P_*-C,
\qquad
C=\frac{4Q^2}{\pi\varepsilon}.
\]
It permits negative energy.

Indeed, at a dial reading with nonzero \(B\), a momentum page with \(p=-B\) has shifted kinetic term \(m-E_m(B)<0\). At fixed dial size this negative contribution can grow linearly with mass, while the clock expectation on a pointer basis state remains fixed.

The independence also concerns ray count and photon ceiling at fixed positive smoothing. The electromagnetic constant diverges as \(\varepsilon\to0\).

**Fix:** Replace the positive-floor language throughout. Report the negative spectral lower bound and the positive-observable upper budget separately, including their parameter dependence.

---

**P0.6 — The full Bell experiment and its frame independence are overclaimed.**

**Location:** `main.tex`, title, abstract, introduction, Theorem `thm:bell` (b), and final scope section.

The abstract opens with

> We construct an autonomous, time-independent, reciprocal momentum-exchange dynamics for moving charges, internal quantum clocks, radiation, and a complete relativistic Bell experiment

while the scope section states

> the handoffs between macro-stages ... remain scheduled externally.

The fixed generator is constructed for the charged stage, conditional on finite-page data. The remaining experiment is a scheduled collection of operations.

The proof further claims that invariance of \(E_k\Delta t-p_k\Delta X\) implies

> the full trip operator equals the laboratory operator before any state or analyzer is chosen.

Invariance of an individual propagation phase does not establish covariance of the full experiment. The manuscript does not construct the boosted equal-time carrier and reference spaces, the station capture and dwell operations, the momentum exchange implementing reversal of flight direction, or the transformations of the clocked measurement interactions.

Independent operations on separate tensor factors commute. Together with identically prescribed circuit gates, this establishes order-independent circuit statistics. The physical identification of those gates with the spacelike-local instruments remains unsupported, especially given P0.3.

**Fix:** Narrow the claim to a scheduled quantum circuit with assigned spacetime events and verified kinematic order reversal, or supply a complete transport and interaction model establishing the stronger claim.

---

**P0.7 — The stronger optical-ring floor is false under the printed hypotheses.**

**Location:** `main.tex`, Theorem `thm:ring`, final assertion and final sentence of proof.

The statement claims that for

> unit normalized launch/receipt profiles with mean mode frequency \(\le E\ge1\), the uniform reversal-arc gain cannot fall below \(F\).

The proof adds

> under \(P(1)=1\) and \(P'(1)\le E-1\).

Unit normalization of two different profiles does not imply unit overlap.

For example, take frequencies \(1,2\), launch profile \(f=(1,0)\), and receipt profile
\[
g=(c,\sqrt{1-c^2}).
\]
Both have unit norm and mean frequency at most \(2\). The transfer amplitude has constant modulus \(c\). It achieves calibration \(\eta=c>0\).

At \(T=1/4,\ E=2\), the supplied JSON gives
\[
F=0.0005082812653\ldots.
\]
Choosing \(c=10^{-4}\) violates the asserted stronger floor.

The main floor involving \(D(T,E,\eta)\) is unaffected by this counterexample.

**Fix:** Require perfect phase-aligned calibration \(P(1)=1\), specify the degree convention after removing the common lowest-frequency phase, and derive the boundary derivative bound. Otherwise retain explicit dependence on \(\eta\).

---

**P0.8 — The Chebyshev device bounds and calibration are assumed in the proof that purports to establish them.**

**Location:** `main.tex`, Proposition `prop:singlemode` (b). `model_engine.py`, `ring_chebyshev_window`.

The proposition asserts that

> every complete meeting-event discrepancy is bounded by \(4(GC)^2R_n\)

and that a particular finite pulse and write interval achieve calibration probability greater than \(9/10\).

The proof says

> Part (b) follows directly from the recurrence \(T_{k+1}(2)=4T_k(2)-T_{k-1}(2)\ge3T_k(2)\).

The recurrence gives a lower bound on \(T_n(2)\). It provides none of the following:

- Construction and normalization of the launch and receipt profiles.
- Proof of their claimed minimax property.
- A bound on the actual pulse-evolved transfer or meeting probability.
- The stated \(4(GC)^2\) prefactor.
- The single-pair \(4(\pi/2)^2R_n\) estimate.
- Calibration at the specified pulse width and write time.

The engine directly assigns
```python
exact_bound = 4.0 * ((G * C) ** 2) * ripple
```
and never computes these pulse dynamics.

The claimed asymptotic divergence follows conditionally if the upper bound is proved for a common family satisfying the hypotheses of the lower-bound theorem. That essential premise is missing.

**Fix:** Supply the device Hamiltonian, profiles, normalization, actual finite-pulse error proof, and an independently evaluated calibration witness. Label the current quotients as evaluations of assumed device bounds.

---

**P0.9 — The proof of the dimension-independent early-count bound uses a false matrix-element identity.**

**Location:** `main.tex`, Theorem `thm:horizon` (b).

The proof sets
\[
v=P^\dagger P U(t)x,\qquad
g(z)=\langle v,e^{i(z-t)A}x\rangle
\]
and asserts
\[
g(t)=p(t),\qquad |g(s)|\le\|PU(s)x\|.
\]

With the manuscript's inner-product convention,
\[
g(t)=\langle PU(t)x,Px\rangle,
\]
and at real \(s\),
\[
g(s)=\langle PU(t)x,PU(t-s)x\rangle.
\]
Both asserted relations fail in general.

Take
\[
A=\operatorname{diag}(0,1),\quad
x=(1,1)^T/\sqrt2,\quad
P=|-\rangle\langle-|,\quad
|-\rangle=(1,-1)^T/\sqrt2,\quad t=\pi.
\]
Then \(p(t)=1\), \(p(0)=0\), \(g(t)=0\), and \(g(0)=1\).

A corrected holomorphic function is
\[
g_{\mathrm{corr}}(z)=\langle x,e^{izA}v\rangle.
\]
This restores both required relations and allows the proposed damping estimate.

**Fix:** Replace the function and give the complete multiplier boundary estimates. Section 4 verifies that the stated constants can be retained.

---

**P0.10 — Several reported numerical statements do not have the meaning assigned to them.**

**Locations:** `main.tex`, Tables `tab:clock_energy` and `tab:obstructions`, Theorem `thm:bell` (d), Figure `fig:obstructions`. `model_results.py`, `model_engine.py`, `model_results.json`.

The clock table calls its column “Max MSE.” The engine computes the largest value on 81 sample times. The exact continuous maximum for \(n\ge2\) is \(2/n\), as derived in Section 4.

| \(n\) | Printed maximum | Actual continuous maximum |
|---:|---:|---:|
| 32 | 0.05653 | 0.06250 |
| 64 | 0.02827 | 0.03125 |
| 128 | 0.01413 | 0.015625 |

The Bell theorem has two upward-rounded lower bounds.

| Input visibility | Printed lower bound | Supplied JSON evaluation |
|---:|---:|---:|
| \(0.91\) | \(2.1231\) | \(2.123077296551724\) |
| \(15/16\) | \(2.1526\) | \(2.152584758620689\) |

The stated visibility premises alone therefore do not yield these rounded inequalities. Both weaker headline thresholds survive.

The early-hiding table calls its result \(\max_{[0,1]}|\Delta p|\). The engine evaluates only 41 points. The claimed continuum mean energy is based on a 200-frequency midpoint approximation. No quadrature or extrema error estimate is provided.

The figure labels the truncations “moments fixed,” although the supplied first moments change from \(0.8573\) to \(1.3469\), and the second moments from \(2.0165\) to \(6.0545\).

**Fix:** Use the exact clock maximum. Round certified lower bounds downward or use approximation signs. Distinguish sampled maxima, continuum estimates, and exact moment-preserving quadratures.

---

**P0.11 — Exhaustive companion verification is contradicted by the code and the supplied manifest.**

**Location:** `main.tex`, summary caption and appendix. `README.md`, `reproduce.py`, `check_paper.py`, `test_mutations.py`, `MANIFEST.txt`.

The appendix claims

> Every numerical value, inequality, matrix unitary verification, and table in this paper is independently recomputed from scratch

and

> verifies exact lockstep agreement on every table row, threshold, and inequality direction.

The checker does not do this.

Specific examples include:

- No parsing of the complete summary table or voyage schedule.
- No check of the Ward-residual column in the clock/mass table.
- No independent solution of the charged evolution or the finite-page convergence problem.
- No construction of the coupled autonomous clock Hamiltonian.
- No operation-level boosted voyage or notebook comparison.
- No Chebyshev pulse calibration calculation.
- No exact moment-preserving quadrature calculation.
- No check of the holomorphic argument in the early-count theorem.
- Numerous substring checks that accept an occurrence anywhere in `main.tex`.
- A default absolute comparison tolerance of \(10^{-6}\), which overwhelms quantities such as the \(1.214\times10^{-15}\) propagation threshold.
- No requirement that every expected table parameter appear exactly once.

The mutation called `test_mutated_clock_table_row_swap_rejected` replaces two cells in a row. It does not swap complete rows. The mutation called `test_flipped_inequality_sign_rejected` changes the sign of a number and leaves the inequality operator unchanged.

The supplied package also lacks the `SHA256SUMS` file required by `verify_manifest()`, the named directory layout, `model/fixtures.json`, `model/TESTS.txt`, and the manuscript style file. `MANIFEST.txt` has a different format and contents from the required manifest. The supplied files cannot run the advertised reproduction procedure as presented.

**Fix:** Supply a complete executable archive or an accurate reconstruction map and all required reference files. Publish a claim-by-claim verification inventory. Restrict the appendix to actual coverage and add tests that target the missing mathematics and numerical semantics.

### P1 — Important revision

**P1.1 — The coherence observable and the ordering argument need precise definitions.**

**Location:** `main.tex`, text following Theorem `thm:coherent`, Theorem `thm:cubature` (b).

\(K(t)\) is used without a precise definition at the point where its bound is introduced. At intermediate times the full matter-plus-radiation overlap of distinct translating packets can vanish through spatial separation alone, even when charges are arbitrarily small. An offset-aligned coherence observable is a different quantity.

Also, \(v^{(1)}=-v^{(0)}\) does not in general imply reversal of the spatial current. The factors \(e^{-i\sigma\kappa n\cdot X_i(t)}\) can differ because the trajectories differ. Exchanging oppositely charged particles with independent offsets introduces a similar issue.

A quadratic action is invariant under literal reversal of its entire argument. The manuscript needs to demonstrate that exact reversal for the branches to which it applies the argument.

**Fix:** Define the full current, the relevant overlap including its phases, and the chronological evolution operators. State the precise reunion or offset-alignment hypotheses and prove the reversal relation.

---

**P1.2 — The continuum visibility is introduced as a premise, and the spatial separation hypothesis is incomplete.**

**Location:** `main.tex`, Theorem `thm:commutator`.

The theorem begins

> Let \(V\in[\exp(-8\pi q^2),1)\) denote the exact continuum real visibility of the reversing pair.

This is an explicit hypothesis. The text supplies no complete continuum calculation deriving this particular visibility range for the specified experiment. It also does not fully parameterize the continuum directions and polarizations from \(u\in\mathbb R^4\).

The proof subsequently uses
\[
|(L+x_R)-x_L|>L-1,
\]
although the stated aperture condition concerns \(z_i\), with no corresponding horizontal offset bound.

Finally, the later hub application has \(L=0\), outside the theorem's stated \(L>T+1\) geometry. The normal-line overlap may be independent of the horizontal separation, but that transfer needs to be stated and justified.

**Fix:** Derive or explicitly tag the continuum target as an input, define the ray measure, impose the horizontal support condition, and separate the hub visibility corollary from the spacelike commutator result.

---

**P1.3 — Several operator and regularity conventions are implicit.**

**Location:** `main.tex`, charged generator and Theorems `thm:coherent`, `thm:cubature`, `thm:massive`.

The following details affect the proofs.

- The polarization vectors must be unit vectors for the quoted coefficient bounds.
- The Fourier measure or normalization must be supplied for the unit-norm packet assertion.
- Velocities are prescribed on \([0,T]\), whereas the radiation bounds are stated for every \(t\ge0\).
- The diagonal self term and ordered-pair transfer description need an explicit exclusion of double counting.
- In the massive vertex proof, \(a_{i,k}\) depends on the momentum transition. The summation argument needs a common majorant for all edges of a mode.
- The statement that vacuum gives \(W=0\) should specify zero expectation. The creation operator generally acts nontrivially on the vacuum.
- A packet compact in the relevant mixed coordinates \((x,p_y,z)\) is possible. The text should identify that representation to avoid suggesting compact support in both a coordinate and its conjugate momentum.

**Fix:** State these conventions and replace the edge-dependent \(S_k\) by a uniform bound, for example \(\sqrt{g_\ell/(2\kappa_\ell)}Q\).

---

**P1.4 — The general optical-ring device requires a defined dynamical model.**

**Location:** `main.tex`, Section `sec:ring`.

The main polynomial estimate is mathematically meaningful, but the passage from arbitrary pulse profiles and two boosted chart histories to the polynomial is sketched. In particular, the zero receiver probability in the reversed chart and the sender-control energy inequality require the initial state, allowed couplings, and free dynamics to be specified.

For a rectangular pulse \(H=H_0+C\), the simple inequality
\[
\langle H_0\rangle_{\rm final}\le\|C\|
\]
follows by conservation when the initial total expectation is zero and \(H_0\) is the relevant nonnegative free energy. That initial condition must be established.

The single-mode example calls \(2\sqrt2/3\) the coupling profile while the proved matrix has off-diagonal element \(\sqrt2\). The former is also the magnitude of the calculated transfer amplitude. No equation maps the profile to this matrix coupling.

**Fix:** Define the optical-ring Hamiltonians and chart prescriptions explicitly. Establish the transfer polynomial, energy ledger, and the normalization connecting the single-mode profile to its effective coupling.

---

**P1.5 — The Bell inequality and instrument assumptions need more exact scope.**

**Location:** `main.tex`, Theorem `thm:bell` (b)–(c).

The manuscript refers to the ceiling

> for any common setting-independent probability measure on the past.

Measurement independence alone is insufficient. The classical CHSH bound additionally requires local response functions or conditional factorization and bounded outcomes.

The efficiency criterion derives \(S_{\rm obs}>2\). A claim about \(|S_{\rm obs}|>2\) for unrestricted analyzer parameters requires the other sign or an explicit restriction to the positive-score regime. The reported numerical examples lie in that regime.

The zero-mean marginal calculation applies to the specified balanced entangled source. It should be distinguished from the separate statement about arbitrary prior states.

**Fix:** State the classical locality assumptions, the allowed analyzer domain, and which conclusions require the balanced source.

---

**P1.6 — The numerical lower-bound implementation silently turns positive theoretical floors into zero.**

**Location:** `model_engine.py`, `ring_discrepancy_floor` and `horizon_single_input_floor`. `model_results.json`, `ring_energy_tradeoff`, `horizon_ref`.

For \(E=8,16\) the ring probability floors are stored as zero. The horizon example stores `B_sq` as zero despite a finite `log_B`.

This is numerical underflow, with an additional explicit exponent cutoff in the horizon implementation. It cannot serve as a numerical verification of strict positivity or a constructive preset grid.

**Fix:** Store logarithmic floors and logarithmic mesh radii, with an explicit underflow flag. Distinguish mathematical existence from feasible measurement resolution.

---

**P1.7 — Provenance labels misclassify several inputs and numerical approximations.**

**Location:** `main.tex`, summary and numerical tables. `README.md`, `model_results.py`, `model_results.json`.

The following need different treatment:

| Item | Current treatment | Appropriate treatment |
|---|---|---|
| Continuum visibility lower endpoint | Calculated calibration result | Model input or separately derived bound |
| Chebyshev meeting-error formula | Calculated device result | Unproved bound with a calculated numerical quotient |
| Eight-node normal-line integration | Exact calibration language | Numerical approximation with error analysis |
| Clock and early-window sampled maxima | Maxima | Calculated sample maxima |
| Externally prescribed station and handoff operations | Part of a complete autonomous construction | Assumed protocol operations |
| Optical-ring reversed-order darkness | Hard-coded zero | Derived only after specifying the reversed protocol |

The companion's broad block-level tags do not resolve these distinctions. The paper also alternates between `[Model input]` and `[Model input / derived bound]`.

**Fix:** Attach provenance to individual numerical claims and distinguish theorem evaluation, numerical approximation, model premise, and unproved device bound.

---

**P1.8 — The clock and analytic conclusions are sometimes generalized beyond their proofs.**

**Location:** `main.tex`, abstract and final scope section.

The free-hand MSE theorem does not give the identical bound for an interacting hand. The coupled proof instead yields convergence on a fixed finite page system as \(n\) increases.

Likewise, finite-generator analyticity forbids silence on an open interval followed by a different response. A detector can be identically silent.

The final section says that removing the artifacts

> requires passing to a continuum of positive frequencies equipped with parity-respecting local even observables.

No necessity theorem of that scope is supplied. The finite-dimensional identity theorem and the specific ring counterexamples do not establish it.

**Fix:** State the free and interacting clock claims separately. Qualify delayed-response statements by a nonzero later signal. Present the proposed continuum construction as a research direction.

---

**P1.9 — Attribution of established results is incomplete.**

**Location:** `main.tex`, charged evolution, Bell analysis, optical-ring analysis, bibliography.

Carathéodory's theorem, earlier clock work, and Hegerfeldt's results receive explicit attribution. The Bell, CHSH, Garg–Mermin, and Eberhard entries are present in the bibliography but are never cited in the body. The coherent-state overlap machinery and Chebyshev extremal-profile assertion also lack direct supporting references.

Several elementary identities are derived explicitly, which is adequate for those identities. The missing Chebyshev device derivation is a more substantial issue than attribution alone.

**Fix:** Cite the relevant established results at their use and identify which results are being reproved or extended. Supply a source or proof for the claimed optimal profile.

### P2 — Minor polish

**P2.1 — Schedule and counting inconsistencies.**

**Location:** `main.tex`, carrier subsection and Figure `fig:voyage`.

The described “complete 37-turn laboratory schedule” runs from \(-1\) to \(37\), a duration of 38 turns including launch and inverse launch. The reunion relays add another 20 turns. The figure's return-flight endpoint corresponds to turn 36 on the plotted scale but is labeled 37.

The charged generator is introduced as having four terms and is then enumerated in three items.

**Fix:** Specify which interval is being counted and align the figure and enumeration.

**P2.2 — Residual development commentary and inconsistent documentation.**

**Location:** `model_engine.py`, `README.md`, appendix.

The engine contains references to unavailable `BOUNDED.md`, `BUDGET.md`, `HORIZON.md`, `CANCEL.md`, and `TAILS.md`, along with exploratory comments such as “Wait” and “OH!! THAT DERIVATION IS 100% EXACT TO EVERY SINGLE FACTOR OF 2!!”

The early-hiding docstring describes a cosine-fourth-power pulse. The implementation uses an exponential bump. The relay comments assign a negative sign where the displayed matrices give a positive intermediate amplitude.

References to webpage fixtures, a mechanism film, and distributed referee reports are extraneous to the supplied verification material.

I found no explicit Lean or proof-assistant references and no explicit AI attribution in the supplied source. No prohibited-brand list was provided, so compliance with such a list cannot be assessed.

**Fix:** Replace the exploratory comments with concise derivations, document the actual algorithms, and remove references to unavailable project materials.

## 4. What is solid

### 4.1 Coherent-state calculation, reworked from scratch

Consider one mode with prescribed continuous drive \(D(t)\), positive frequency \(\kappa\), vacuum initial condition, and coherent amplitude satisfying
\[
i\dot\alpha=\kappa\alpha+D.
\]
After removing the translating matter character, write
\[
c_m=e^{-i\Phi}e^{-|\alpha|^2/2}\frac{\alpha^m}{\sqrt{m!}}.
\]

For \(\alpha\ne0\), logarithmic differentiation gives
\[
\frac{i\dot c_m}{c_m}
=
\dot\Phi-\frac i2\frac{d|\alpha|^2}{dt}
+m\kappa+\frac{mD}{\alpha}.
\]
The oscillator Hamiltonian gives
\[
\frac{(Hc)_m}{c_m}
=
U+m\kappa+\frac{mD}{\alpha}+\alpha\overline D.
\]

Now
\[
\frac{d|\alpha|^2}{dt}
=2\operatorname{Re}(\overline\alpha\dot\alpha)
=-2\operatorname{Im}(\alpha\overline D).
\]
Thus
\[
-\frac i2\frac{d|\alpha|^2}{dt}
=i\operatorname{Im}(\alpha\overline D),
\]
and equality requires
\[
\boxed{\dot\Phi=U+\operatorname{Re}(\alpha\overline D)}.
\]

The same identity holds at zeros of \(\alpha\) by differentiating the polynomial coefficients directly. Independent modes add their phase contributions.

A direct check with constant nonzero \(D\) gives
\[
\alpha(t)=\frac D\kappa(e^{-i\kappa t}-1),
\]
so
\[
\operatorname{Re}(\alpha\overline D)
=\frac{|D|^2}{\kappa}(\cos\kappa t-1).
\]
The omitted term is genuinely nonzero.

The Fourier recoil signs and the coefficient \(mD\alpha^{m-1}/\sqrt{m!}\) are correct. The creation and annihilation factors introduce no additional missing square root.

For two normalized coherent states over finitely many modes,
\[
\langle\alpha|\beta\rangle
=
\exp\left(
-\frac{\|\alpha\|^2+\|\beta\|^2}{2}
+\langle\alpha,\beta\rangle
\right).
\]
Taking the modulus gives
\[
\boxed{|\langle\alpha|\beta\rangle|
=e^{-\|\alpha-\beta\|^2/2}}.
\]

**Assessment:** Every factor in the overlap modulus holds. The differential equation fails with the stated phase and works with the corrected phase. With unitary Fourier normalization, a normalized smooth compact-offset packet, and the corrected offset-dependent phase, the rigid-density argument by Plancherel is sound for the prescribed affine dynamics.

### 4.2 Radiation resource estimates and cubature

Take finitely many real charges, continuous velocities of norm at most one on the interval of interest, finitely many positive-frequency lines, nonnegative line weights, normalized transverse polarizations, and the stated positive smoothing moments.

Variation of constants gives
\[
|\alpha_k(t)|
\le\sqrt{\frac{g_\ell}{2\kappa_\ell}}Qt.
\]
Four polarization-sign modes per line yield
\[
\sum_k|\alpha_k|^2
\le2Q^2t^2\sum_\ell\frac{g_\ell}{\kappa_\ell}.
\]

In four dimensions the radial volume element is \(2\pi^2r^3\,dr\). Consequently,
\[
\int_{\mathbb R^4}e^{-\varepsilon r^2/2}\,d^4u
=\frac{4\pi^2}{\varepsilon^2},
\]
and
\[
\int_{\mathbb R^4}\frac{e^{-\varepsilon r^2}}{r^2}\,d^4u
=\frac{\pi^2}{\varepsilon}.
\]

The resulting bounds are
\[
\mathbb E N_{\rm ph}\le\frac{8Q^2t^2}{\pi\varepsilon^2},
\quad
\mathbb E H_{\rm light}\le\frac{16Q^2t^2}{\pi\varepsilon^3},
\quad
|U|\le\frac{Q^2}{\pi\varepsilon}.
\]
At the benchmark these give \(\pi/128,\pi/64,\) and \(1/(16384\pi)\), respectively. These agree with the supplied JSON.

The cubature argument is valid for a finite-dimensional measurable integrable vector of overlap exponents and resource moments. The supporting-functional argument justifies relative interior in the essential span, and the quoted Carathéodory counts are sufficient. The binary count of five is conservative.

There is also a route to recovering the printed coherence bound after correcting the phase. With orthonormal polarizations, define
\[
A^2=Q^2\sum_\ell g_\ell/\kappa_\ell.
\]
The drive vector has norm at most \(A\), so each branch's radiation phase has magnitude at most \(A^2t^2/2\). The two-branch phase difference is bounded by \(A^2t^2\), and the coherent-overlap exponent has magnitude at most \(2A^2t^2\). Since \(A^2\le4Q^2/(\pi\varepsilon^2)\), the combined radiation contribution is at most \(12Q^2t^2/(\pi\varepsilon^2)\), within the printed allowance of \(16Q^2t^2/(\pi\varepsilon^2)\).

This repair applies to the offset-aligned overlap with the prescribed common initial packet, including at reunion. The original proof does not give this argument.

### 4.3 Clock calculation, reworked from scratch

Let \(n\ge2\), \(T>0\), and let the clock start in its localized pointer state. Put
\[
\theta=\pi t/T,\qquad \phi_d=2\pi d/n.
\]
The geometric sum gives
\[
|\psi_d|^2=
\frac{\sin^2(n\theta/2)}
{n^2\sin^2((\phi_d-\theta)/2)}
\]
away from removable singularities.

Using
\[
(\cos\phi_d-\cos\theta)^2
=4\sin^2((\phi_d+\theta)/2)
 \sin^2((\phi_d-\theta)/2)
\]
gives
\[
\mathrm{MSE}
=\frac{4\sin^2(n\theta/2)}{n^2}
\sum_d\sin^2((\phi_d+\theta)/2).
\]
The sum equals \(n/2\), since \(\sum_d e^{i\phi_d}=0\). Hence
\[
\boxed{\mathrm{MSE}(t)
=\frac2n\sin^2\left(\frac{n\pi t}{2T}\right)}.
\]

The exact maximum is \(2/n\). The manuscript's weaker \(4/n\) is therefore valid for \(n\ge2\), and separately valid for \(n=1\).

The launch energy also checks:
\[
\frac1n\sum_{k=0}^{n-1}\frac{\pi k}{T}
=\frac{\pi(n-1)}{2T}.
\]

For \(T=2r\), the local rotor is zero in the first half of the interval. In the second half,
\[
2\cos\theta\sin\theta(2\cos^2\theta-1)
=\frac12\sin4\theta
=\frac12\sin\left(\frac{2\pi(t-r)}r\right).
\]
The sign and factor are correct.

For a fixed finite charged matrix whose pointer dependence is continuous on the compact pointer domain, the residual argument in part (c) is valid. It compares the coupled evolution to free hands times a prescribed charged evolution and uses unitarity to integrate the residual. The constants may depend on the charged page box and probe operators.

The proof gives convergence, not an exact finite-\(n\) returning trajectory. For example, the rotor is identically zero on the pointer grids of \(n=4\) and \(n=8\).

### 4.4 Massive current, form bound, and energy budget

For \(m>0\), let \(P=(E_m(p),p)\), \(Q'=(E_m(q),q)\), with the timelike-positive Minkowski convention. They satisfy
\[
P^2=Q'^2=m^2.
\]
For a normalized in-span current \(\lambda P+\mu Q'\), conservation gives
\[
0=(P-Q')\cdot(\lambda P+\mu Q')
=(\lambda-\mu)(m^2-P\cdot Q').
\]
For different spatial momenta the last factor is nonzero. Therefore \(\lambda=\mu\). Normalization fixes their common value to \(1/(E_m(p)+E_m(q))\). When \(p=q\), time normalization alone selects the same current.

Thus
\[
J_m(p,q)=\frac{p+q}{E_m(p)+E_m(q)}
\]
is uniquely established under the span and normalization hypotheses. Conservation by itself leaves transverse freedom, which the manuscript acknowledges.

The rescaling by \(\beta h\) in the large-mass limit is correct, including the endpoint \(\|v\|=1\). Uniform matrix convergence for a fixed finite page list and fixed dial size follows.

For the vertex bound, choose uniform majorants
\[
A_{ik}=\sqrt{\frac{g_\ell}{2\kappa_\ell}}|k_i|,
\qquad S_k=\sum_i A_{ik}.
\]
The matched-edge inequality with \(s_k=2S_k/\kappa_\ell\) gives the per-mode remainder
\[
\frac{2S_k^2}{\kappa_\ell}
=Q^2\frac{g_\ell}{\kappa_\ell^2}.
\]
Summing both polarizations and both propagation signs gives exactly
\[
C=4Q^2\sum_\ell g_\ell/\kappa_\ell^2.
\]

The pair potential is a positive Gram form if self contributions are included exactly once. The injective page condition supplies the required partial matchings.

With four charges, vacuum light, four initially localized hands, initial kinetic expectation below \(K\), at most two active charges, \(\|v\|^2\le1/4\), \(T=4\pi\), and the guarded smoothing moments at \(\varepsilon=1\), the stated upper budget follows:
\[
K+\frac m3+\frac{n-1}{2}+\frac5{16384\pi}.
\]
For \(K=0.01,\ m=12,\ n=32\), this is \(19.510097140468\ldots\), consistent with the JSON.

### 4.5 Affine instability, transverse band, and shared oscillator

On the unrestricted zero-total-momentum two-account sector, unequal velocities permit
\[
p_1=-\lambda(v_1-v_2),\qquad p_2=-p_1,
\]
giving kinetic expectation \(-\lambda\|v_1-v_2\|^2\). Fixed self terms cannot prevent divergence. This is a valid obstruction to a uniform affine energy floor.

Clipping the kinetic energy below at \(-B\) and distributing photon energy among finitely many matched transitions gives the asserted semibounded quadratic form for finite-support states with positive light frequencies. Strictly transverse kicks preserve \(p_y\). With \(|p_y|\le B\) and \(|v_y|\le1\), clipping is inactive on that invariant band.

For the specified shared oscillator and real coupling amplitudes,
\[
\langle0|\widetilde V_A(s)\widetilde V_B(t)|0\rangle
=2a(s)a(t)\cos(z_A-z_B)e^{i(t-s)}.
\]
Hermitian reversal complex-conjugates the expression. Therefore
\[
\operatorname{Im}\langle0|[\widetilde V_A(s),\widetilde V_B(t)]|0\rangle
=4a(s)a(t)\cos(z_A-z_B)\sin(t-s).
\]
At the prescribed probe points,
\[
v_y(s)=v_y(t)=\sqrt2/4,
\]
so the result is
\[
\frac{|G|q^2}{4}\cos(z_A-z_B).
\]
The sign is positive for \(G\ne0\) throughout the specified aperture. At \(G=1\) and coincident \(z\) coordinates, the value is \(9.5367431640625\times10^{-7}\), in agreement with the JSON.

This establishes noncommutation for the shared-mode interaction. Its spacelike interpretation additionally requires the horizontal support condition in P1.2.

### 4.6 Source circuit, Bell statistics, and boost geometry

The reflection generator \(I-U\) implements a Hermitian involution \(U\) at duration \(\pi/2\), since its eigenvalues are zero and two.

For the two source matrices, direct multiplication gives
\[
U_0U_1=
\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad U_0^2=U_1^2=I.
\]
These identities verify the five-turn preparation: the \(|000\rangle\) branch is preserved by the final pair of reflections, while the minus sign on the \(|111\rangle\) branch is canceled as its momentum returns to zero. The five-turn relay also implements the stated XOR on the zero-flow sector.

For normalized \(w_0,w_1\), the balanced source
\[
\frac{|00\rangle|w_0\rangle+|11\rangle|w_1\rangle}{\sqrt2}
\]
has zero single-wing means for the specified real \(X,Z\) observables. Its \(ZZ\) correlation is one, its \(XX\) correlation is \(V=\operatorname{Re}\langle w_0,w_1\rangle\), and the mixed correlations vanish.

With independent fair settings, the ideal joint probability therefore has the printed denominator 16. Bob's reflection yields
\[
Z'=\frac{1-t_B^2}{1+t_B^2},\qquad
X'=\pm\frac{2t_B}{1+t_B^2}.
\]
The CHSH combination becomes
\[
S=\frac{2(1-t_B^2+2t_BV)}{1+t_B^2}.
\]
The stated maximizing ratio and maximum \(2\sqrt{1+V^2}\) follow by differentiation.

For independent click and flip channels, with misses assigned \(+1\),
\[
\mathbb E[\widetilde a\mid a]=(1-\eta)+\eta(1-2\delta)a.
\]
Multiplication and zero ideal marginal means give
\[
\boxed{S_{\rm obs}
=2(1-\eta)^2+\eta^2(1-2\delta)^2S}.
\]

At the benchmark settings this simplifies to
\[
S_{\rm obs}
=0.02+0.777924\,\frac{42+40V}{29}.
\]
It reproduces the supplied JSON values, including \(2.2195443\ldots\) at the assumed continuum lower endpoint and \(1.14664855\ldots\) for \(V=0\).

The kinematic calculation is independently correct. The maximum interval is
\[
4^2-32^2=-1008
\]
in units of \(d^2\). At \(v=3/5\), multiplication of the shifted station endpoints by \(5/4\) gives \([8,13]\) and \([32,37]\) in units of \(d\). The strict endpoint gap is 19, and the opposite boost interchanges the windows.

These are model-level circuit and spacetime calculations under the listed premises. They do not settle physical carrier locality.

### 4.7 Fourier leakage, optical-ring polynomial bound, and the single mode

For an isolated \(n\)-component coherent Fourier coordinate launched at the origin and evolved with the printed dispersion, the common energy offset drops out of position probabilities. At half-ticks,
\[
P_n(\ell,t)=\frac{4}{n^2|1-z|^2}
\ge\frac1{n^2}.
\]
At integer ticks Fourier orthogonality gives a single-cell shift. Integer-tick commutation follows for the conventional algebra of operators supported on disjoint cell subspaces under that shift, absent wrap-around. The manuscript should specify that algebra.

For the optical-ring polynomial, assume unit comparison vectors \(X,Y\), nonnegative integer mode degrees, a calibration \(|P(1)|\ge\eta>0\), and a launch degree moment bounded by \(E\). The normalized polynomial then satisfies \(|P|\le1\) on the disk. Cauchy–Schwarz gives
\[
|P(1)-P(\rho)|^2
\le\sum_j|X_j|^2(1-\rho^{k_j})^2
\le(1-\rho)E.
\]
The stated \(\rho\) implies \(|P(\rho)|\ge\eta/2\).

The fractional linear map in the proof has positive imaginary part in the disk and boundary argument \(\pi\) on the indicated reversal arc. With the corresponding logarithm branch, the multiplier has the desired boundary moduli. The maximum principle gives a point with \(|P|>D\). The estimate
\[
|P(-e^{-iu})-P(-e^{-iv})|^2\le2E|u-v|
\]
then transfers the result to the prescribed grid.

Thus the \(D\)-dependent floor is sound for this polynomial problem. Its physical application needs the protocol identification described in P1.4.

For the explicit single-mode matrix,
\[
H=\begin{pmatrix}0&\sqrt2\\ \sqrt2&1\end{pmatrix},
\]
the eigenvalues are \(2,-1\). At pulse duration \(\pi/3\), the relative eigenphase is \(-1\), yielding surviving hand amplitude \(e^{i\pi/3}/3\) and transferred mode amplitude \(-2\sqrt2e^{i\pi/3}/3\). The transfer probability is \(8/9\) and sequential receipt gives \(64/81\).

A normalized environment tag on the unique transmitting intermediate mode cannot change that probability. This immunity applies to the specified energy-basis tagging operation, without population changes. The noisy expression evaluates to \(0.5625679\ldots\).

Finally, the supplied Chebyshev recurrence and quotient values check arithmetically:
\[
4(4000\cdot30)^2/T_{30}(2)
\approx7.99882\times10^{-7},
\]
and the weaker recurrence bound gives approximately \(4.19639\times10^{-4}\). Both are below \(1/2000\). Their status as actual meeting-error bounds remains unresolved.

### 4.8 Analyticity, corrected early-count proof, and energy-tail separation

For any finite Hermitian generator and fixed detector matrix, the response is a finite combination of exponentials of energy differences. The real-analytic identity theorem establishes part (a) of `thm:horizon`, including its matrix-commutator version.

For part (b), retain \(A\ge0\), \(\|x\|\le1\), \(\langle x,Ax\rangle\le W\), \(\|P\|\le1\), and \(p(t)\ge\eta>0\). Use the corrected function
\[
g(z)=\langle x,e^{izA}P^\dagger PU(t)x\rangle.
\]
It is bounded by one in the upper half-plane. On the real axis,
\[
g(s)=\langle PU(s)x,PU(t)x\rangle,
\]
so \(g(t)=p(t)\) and \(|g(s)|\le\sqrt{p(s)}\).

Moving the damping factor onto \(x\) gives
\[
|g(t+iy)-g(t)|
\le\|(I-e^{-yA})x\|
\le\sqrt{yW}.
\]
The printed \(y\) ensures \(|g(t+iy)|\ge\eta/2\).

Set \(K=4/(\eta m)\) and use the manuscript's multiplier
\[
M(z)=\exp\left(\frac K{a-i(z-c)}\right).
\]
If \(|g|\le B=e^{-K/a}\) inside the early interval, then \(|gM|\le1\) there. On its real complement,
\[
\log|M|\le Ka/d^2\le Km/2.
\]
At \(t+iy\),
\[
\log|M(t+iy)|
=K\frac{a+y}{(a+y)^2+(t-c)^2}\ge Km.
\]
Consequently,
\[
|g(t+iy)M(t+iy)|
\ge\frac\eta2 e^{Km}
>e^{Km/2}.
\]
The final inequality uses \(Km=4/\eta\) and \(0<\eta\le1\). A sufficiently large upper semicircle supplies the contradiction by the maximum principle.

The replacement proves the intended positive early-count result with the printed constants. The supplied proof itself fails as documented in P0.9.

For `thm:hiding`, take \(a<b<t\), \(R=(t-b)/2\), and a real normalized smooth compact pulse. Parseval and even Fourier power yield
\[
\operatorname{Re}C(u)=\int f(x+u)f(x)\,dx.
\]
Disjoint support gives zero for \(|u|\ge2R\). The orthogonal zero-energy reference produces
\[
p_+-p_-=\operatorname{Re}C(t-s),
\]
with unit contrast at arrival. The nonnegative Fourier-power measure has all polynomial moments finite. Matching a finite delay cover, normalization, and the first \(d+1\) stated moments by positive quadrature is legitimate. The common first absolute frequency moment gives the required Lipschitz extension from the cover.

The preparation/reflection norm argument requires the auxiliary port \(e\) to be a fresh unit vector orthogonal to the target state. This is available by adjoining a level and should be explicit.

For `thm:bandwidth`, the levelwise bound
\[
|e^{-ihE}-1|\le\frac1{16}e^{16h|E|}
\]
holds for \(h\ge0\). Each finite difference of a sesquilinear detector response splits into two terms, accounting for the factor \(2^n\). With \(h=w/(2n)\), the maximum exponential budget used is \(16nh=8w\). Thus
\[
|\Delta_h^n f|\le2R^2(1/8)^n.
\]

The recurrence coefficients also check:
\[
2^{k+1}+2^k=3\cdot2^k,
\qquad
4^{-(k+1)}+4^{-k}=\frac54\,4^{-k}.
\]
At \(j=2n,k=0\) the top-row contribution becomes
\[
2^{-n}(5/4)^{2n}=(25/32)^n.
\]
The resulting bound is precisely
\[
|f(s_0+w)|\le9^nd+(25/32)^n\,2R^2.
\]

Taking all possible predecessor grid points gives a finite branching construction. Every backward jump has length between \(w/2\) and \(w\), so it reaches the early window in finitely many steps. A positive minimum threshold exists over the resulting finite list.

For the consequence concerning every \(\alpha>0\), use a positive-width subinterval of the original early window with width at most \(\alpha/8\).

The benchmark \(R=2,\eta=0.5\) gives \(n=15\), \(d=1.2142339\ldots\times10^{-15}\), and reconstructed upper bound \(0.4472152\ldots\). These agree with the JSON.

This is the strongest complete mathematical component of the submission.

## 5. Confidence

The probabilities concern the claims as formulated in Section 2, including their stated scope. They express mathematical judgment from the supplied texts, not experimental frequencies.

| ID | Probability | Reason |
|---|---:|---|
| C1 | 0.1% | The stated phase fails direct substitution. The isolated coherent-state modulus is correct. |
| C2 | 10% | The basic resource estimates work, but literal vector-norm convergence to the displayed character is ill-defined. |
| C3 | 99.8% | The geometric-series, rotor, energy, and fixed-finite-system residual arguments all hold. |
| C4 | 99.5% | The current identity and upper energy budget survive direct rederivation. The positive spectral-floor interpretation does not. |
| C5 | 15% | The commutator is correct, while the same-preparation calibration and ordering claims have unresolved phase and support problems. |
| C6 | 99.8% | The conditional circuit and noisy CHSH formula agree with independent calculation. The reported rounded inequalities need correction. |
| C7 | 3% | The reciprocal-reference state has maximally mixed carrier marginals, and the required local measurement construction is absent. |
| C8 | 0.1% | The stronger normalized-profile floor has an explicit counterexample. The conditional \(D\)-dependent polynomial result independently merits 99% confidence. |
| C9 | 45% | The single-mode witness is sound for the displayed matrix. The Chebyshev device-level estimates are largely unsupported. |
| C10 | 99.5% | The submitted quantitative proof is false, but a corrected matrix element restores the argument with the advertised constants. |
| C11 | 99.5% | The autocorrelation, positive quadrature, and finite-difference arguments withstand rederivation under the stated minor qualifications. |
| C12 | 0.1% | The code directly contradicts the claimed exhaustive coverage, and required reproduction files are absent. |

**Overall confidence: 1%.** This is my probability that the complete advertised result, including the charged preparation, calibrated visibility, physically local relativistic transport, optical-ring conclusions, and claimed verification coverage, is established by the submitted material as written.

It is not an estimate of the fraction of individual equations that are correct. A substantially narrower mathematical paper could retain considerable value.

## 6. What would change my mind

### Toward acceptance

The most consequential revision would provide an uninterrupted mathematical construction from the initial state to the final local measurement statistics.

Specifically, I would require:

1. A corrected coherent solution with the complete branch-dependent phase and a verified packet-overlap calculation.
2. A rigorous finite-page approximation theorem with a common comparison space, explicit error decomposition, and weighted-cost convergence.
3. A carrier-reference model establishing locally accessible reception, station interaction, return transport, and the precise transformation of these operations between charts.
4. A corrected energy interpretation separating semiboundedness from the preparation-dependent upper budget.
5. An explicit continuum visibility derivation and a controlled recalculation of the normal-line calibration.
6. A corrected early-count proof and aligned-profile hypothesis for the stronger optical-ring floor.
7. A derivation of the Chebyshev pulse and meeting-event estimates, accompanied by an actual finite-device calibration calculation.
8. A complete run-ready companion with independent numerical checks, certified or accurately labeled approximations, and mutation coverage corresponding to its claims.

A narrower submission centered on the clock approximation, massive-current algebra, conditional circuit statistics, and energy-tail separation would have a considerably lower burden of repair.

For a physical rather than purely mathematical interpretation, independently measured recoil, radiation spectra, interference phase, local carrier observability, and all-trials joint detection statistics would materially strengthen the case.

### Toward a stronger negative judgment

I would reduce confidence in the salvageable components if a full physical implementation showed that the stations require nonlocal access to the hub reference, if the corrected radiation phases prevent the proposed same-preparation calibration, or if controlled finite-page approximations fail to preserve the asserted visibility and energy margins.

I would also downgrade the verification package if a complete archive reproduced the present numerical values only through reused constants while an independently implemented Hamiltonian evolution produced materially different results.

## 7. Not checked

I inspected the inline `MANIFEST.txt`, `main.tex`, `README.md`, `reproduce.py`, `check_paper.py`, `model_engine.py`, `model_results.py`, `model_results.json`, `test_model.py`, and `test_mutations.py`.

The following could not be verified from the supplied room:

- **Execution and deterministic reproduction.** No execution environment was used. A complete package with the expected paths, `SHA256SUMS`, fixture JSON, and stored test report would be needed.
- **File integrity.** I did not independently recompute the manifest digests or byte counts.
- **PDF rendering and compilation.** No extracted PDF or `recognitionphysics-paper.sty` was supplied. Layout, resolved cross-references, and successful compilation remain unchecked.
- **External references.** Bibliography entries and citation keys can be inspected internally. DOI resolution, contents of the cited works, priority, and the precise historical attribution of the mathematical results require the referenced texts. I found no unresolved explicit `\cite` key in the supplied manuscript.
- **Missing supporting material.** The internal Markdown files mentioned by the engine, prior derivations, independent referee reports, fixtures, and claimed distributed license text were unavailable.
- **Full numerical reruns.** The high-dimensional calibration integral, all individual spectral convergence rows, sampled bump transforms, and floating-point behavior were inspected through formulas and reported outputs. They were not independently executed.
- **Continuum operator theory.** No self-adjoint infinite-dimensional interacting Hamiltonian, removal of smoothing, or controlled continuum-local carrier construction was supplied.
- **Experimental validity.** Laboratory implementation, detector independence, setting independence, physical energy units, and actual relativistic locality require observations or a more complete physical model. The inline mathematical and numerical material does not establish them.
