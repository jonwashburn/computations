<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T08:33:45.794153+00:00, input_sha256=47d4ba291feb1bc5168a767eccc442c110f916f5fd124a0126c10a81e53a1ff6 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes a substantial collection of mathematical results about finite quantum generators, coherent radiation, spectral bounds, scheduled Bell circuits, and analytic obstructions to signal localization. The principal calculations survive independent reconstruction, including the radiation phase, the clock error identity, the energy-accounting constants, and the noisy CHSH scores. The most important limitation is that the relativistic interpretation of the Bell circuit rests on a prescribed spacetime schedule and a relative-coordinate measurement interface whose physical implementation remains unproved. The manuscript acknowledges this limitation, although the title and some summary statements give it insufficient prominence. The companion package contains useful numerical checks, with several discrepancies between its advertised verification coverage and its actual checks.

## 2. Claims

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | The simultaneous affine charged-motion generator admits an exact coherent radiation solution, including its dynamical phase and reunited visibility. | PROVED | `main.tex`, Theorem 1 | Correct for finitely many positive-frequency lines, real charges, continuous prescribed velocities of norm at most one, vacuum initial radiation, and the specified recoil coefficients. The normalized packet construction additionally requires a normalized smooth compactly supported offset amplitude. The individual Fourier characters are generalized states. |
| 2 | Positive cubature reproduces the central overlap exponents, guarded samples furnish radiation bounds, and finite pages approximate the central character and selected observables. | PROVED | Theorem 2 | Correct for a finite family of reunited alternatives, positive smoothing, the stated continuum measure and transverse frame, and the specified moment constraints. The approximation requires a fixed finite ray list, finitely many probes, nonnegative finite-total mode weights, and finite observation duration. The five-ray statement concerns a binary pair. |
| 3 | A finite Fourier clock has the stated exact free-pointer error and launch energy, and its coupled autonomous dynamics approximate prescribed motion. | PROVED | Theorem 3 | Correct for \(T>0\), the specified ladder and localized initial hands, \(n\ge2\) for the exact \(2/n\) formula, continuous pointer lifts, and fixed finite pages for coupled convergence. Exact free-clock tracking statistics and approximate coupled motion are distinct results. |
| 4 | The conserved in-span massive current is unique, has a continuous large-mass limit, and provides the advertised lower form bound and positive-observable budget. | PROVED | Theorem 4 | Correct under time-component normalization, equal positive mass, the span restriction, injective finite pages, and the given transition rules. The benchmark budget additionally requires the specified four charges, smoothing moment, duration, initial vacuum and clock readings, at most two active velocities bounded by \(1/2\), and initial kinetic expectation below \(K\). |
| 5 | The successive finite-page, large-clock, and large-mass approximations preserve the strict guarded visibility and radiation margins for some finite realization. | ARGUED | Remark following Theorem 4 | Valid consequence of the preceding convergence results at fixed smoothing and fixed finite probe requirements. The positive margins permit sequential choices. No concrete sufficient triple of cutoff, clock size, and mass is supplied. |
| 6 | Affine dispersion is unbounded below, while transverse band clipping permits exact rigid translation and distance-independent visibility calibration despite a nonzero spacelike commutator. | PROVED | Proposition 5 and Theorem 6 | Correct for the specified unbounded momentum sector and, separately, for the single normal line, invariant momentum band, resonant returning pulse, symmetric packet, aperture, \(q=1/512\), and \(G\in[0,2]\). The visibility target is supplied externally. Strict commutator positivity holds at the specified pair of pulse times for \(G>0\) and \(L>T+1\). |
| 7 | The five-turn source, relative-coordinate scheduled circuit, and specified independent readout noise yield the quoted all-trials CHSH scores and reversed station order. | PROVED | Section 5.1, Theorem 7 | Correct as finite circuit algebra with normalized balanced branches, fresh independent settings, specified real analyzer axes, disjoint wing operations, independent click and bit-error channels, and misses reported as \(+1\). The geometric reversal uses the stipulated 64-cell schedule and boosts. |
| 8 | The carrier-only site distribution is uniform, the launched carrier marginal is maximally mixed, and half-tick relative-coordinate propagation reaches every cell. | PROVED | Proposition 8 | Correct for the momentum-correlated carrier-reference sector, orthogonal reference labels, standard Fourier-site measurement, and stated dispersion. Maximal mixing requires equal momentum magnitudes. The site-uniformity result is more general. |
| 9 | Bounded emitted energy and fixed causal calibration impose a mode-independent polynomial discrepancy floor. The single-mode instance gives \(64/81\) versus zero, and the conditional Chebyshev bounds force energy divergence. | PROVED | Theorem 9 and Proposition 10 | Correct for the stated one-excitation transfer polynomial with \(\|X\|,\|Y\|\le1\), \(0<T<1\), \(0<\eta\le1\), and emitted energy at most \(E\). The unit-calibration sharpening is abstract. The divergence result requires a fixed positive calibration, fixed reversal window, and the imported device upper bounds. |
| 10 | Finite-generator analyticity forbids exact delayed onset. Finite collections of matched power moments admit arbitrarily small early contrast, while two-input exponential-tail caps impose a positive early contrast floor. | PROVED | Theorems 11–13 | Correct for fixed finite Hermitian generators and fixed detectors. The quantitative count floor requires a nonnegative generator, contraction detector, bounded input norm and mean energy. Hiding uses a real normalized smooth compact pulse, the specified reference, and quadrature. The tail obstruction requires bounds on both inputs at \(8w\). |
| 11 | The imported continuum target, Chebyshev device estimates, detector parameters, independent settings, cutoff, and external switching are available model premises. | ASSUMED | Theorem 6, Proposition 10, Section 8, `model/results.py` | Explicitly admitted. The target interval and device prefactors receive no independent derivation in the supplied material. The detection and reporting parameters are stipulated. |
| 12 | The scheduled relative-coordinate station operations and the optical-ring chart rules represent physically accessible relativistic measurements. | IDENTIFIED | Sections 5, 6 and 8 | Supported by the chosen kinematics and circuit definitions alone. A physical test would require independent localized receivers, demonstrable access to the designated observables, synchronized event records, and consistent predictions for the same experimental trials across frames. The paper leaves these obligations open. |

## 3. Problems

I found **no established P0 mathematical error or numerical mismatch in the central formulas at their stated mathematical scope**. Several important qualifications are necessary before treating the work as a physical or engineering demonstration.

### P1-1. The relativistic Bell interpretation exceeds the demonstrated transport mechanism

**Location:** `main.tex`, title, abstract, Theorem 7(b), Proposition 8(a), Section 8(3). The extracted PDF carries the same qualification and headline.

The title promises “Relativistic Bell Violation in Exchange Physics.” The abstract describes “order-independent reunited notebooks and statistics under boosts.”

The actual theorem explicitly limits this to

> order independence of the scheduled circuit statistics under the boost-reversed event ordering, not a full Lorentz transformation law on the carrier-reference Hilbert space.

Proposition 8 establishes that the freely launched carrier alone has density matrix \(I_C/n\) throughout flight. Consequently, no carrier-only measurement can identify the relative-coordinate arrival from that marginal.

The proof of order independence is valid because the station operations are assigned to disjoint tensor factors. This assignment supplies the requisite commutation. The invariant phase of a lightlike classical four-momentum does not establish the transformation of the finite carrier Hilbert space or physical availability of the joint carrier-reference measurement at a distant station.

**Fix:** Qualify the title and headline result as a scheduled Bell circuit with relativistic event ordering. A physical transport claim requires an explicit local reception mechanism and a transformation law for the relevant dynamical and measurement observables.

### P1-2. The clock-driven trajectory claim needs its approximation quantifiers in the abstract

**Location:** `main.tex`, abstract, Table 1, Figure 1, Theorem 3(c), remark following Theorem 4.

The abstract says that equipping each charge with a finite clock

> drives returning charged trajectories without external time-dependent switching during the charged motion.

Theorem 3's proof provides the essential qualification

> this establishes convergence as \(n \to \infty\) for fixed \(S\) rather than an exact finite-\(n\) trajectory.

It also identifies \(n=4\) and \(n=8\) as cases where the rotor vanishes on every pointer grid point. Those clocks do not drive the proposed pulse at all.

The autonomous matrix is exact. Its reproduction of the desired motion is an approximation theorem. The successive limiting choices also increase the bare clock cost and potentially the scalar mass offset.

The example \(m=12,n=32,K=0.01\) evaluates an energy budget. It supplies no witness that this particular finite realization meets the trajectory, visibility, and radiation tolerances simultaneously.

**Fix:** State in the abstract that arbitrary prescribed accuracy is attainable through successive finite-page, large-clock, and large-mass choices. Distinguish illustrative energy-budget parameters from certified operating parameters.

### P1-3. The optical-ring discrepancy theorem includes analytically continued negative delays

**Location:** `main.tex`, Section 6 opening paragraph, Theorem 9(a), abstract.

The theorem proves a discrepancy somewhere on the signed interval \([-T\pi,T\pi]\). The setup explicitly says

> \(u<0\) extends the comparison polynomial analytically across the zero-lag midpoint \(u=0\).

The abstract instead refers broadly to “any device meeting a causal calibration \(\eta\) at bounded emitted energy” hitting the discrepancy floor.

For general complex coefficients, the magnitude of the transfer polynomial need not be symmetric under \(u\mapsto -u\). A witness on the signed interval therefore need not be a physically forward sequential delay.

The abstract polynomial theorem is sound. The operational reading requires an additional argument.

An available repair follows directly from the manuscript's harmonic-measure method. The nonnegative half of the reversal arc has harmonic measure \(\theta/(2\pi)\) at the real point \(\rho\). If its amplitude were everywhere at most \(D^2\), the two-constants estimate would give

\[
|P(\rho)|\le (D^2)^{\theta/(2\pi)}
=\eta/4,
\]

contradicting \(|P(\rho)|\ge\eta/2\). This yields a positive-delay version with a weaker preset-menu probability floor \(D^4/4\).

**Fix:** Supply that one-sided result or restrict the operational claim explicitly to the analytically extended comparison. Retain the separate assumption relating sequential orderings to observer charts.

### P1-4. The manuscript checker does not enforce printed precision

**Location:** `main.tex`, Appendix A, `README.md`, `check_paper.py`, particularly `check_rel` and the Table 2 and Table 4 parsers.

The appendix says

> printed numbers are parsed and checked at printed precision

The README makes the same claim.

The checker uses relative tolerances as large as \(0.003\) for many table entries and \(0.06\) for Ward residuals. These tolerances are substantially wider than the rounding intervals of several printed numbers.

For example, Table 4 prints \(17{,}731.18\), while the stored value is \(17731.182870283094\). Changing that table entry alone to \(17{,}700.00\) would remain within its \(0.003\) relative tolerance despite changing the result by more than thirty units.

Some other checks compare hard-coded numerical literals with the computed output and separately inspect source substrings. That method cannot validate every numerical occurrence or every inequality direction.

**Fix:** Derive numerical acceptance intervals from each parsed mantissa, exponent, and final printed place. Evaluate certified lower and upper bounds using directed rounding. Add mutation tests that alter the final displayed digit and tests that preserve the required substring while corrupting another occurrence.

### P1-5. The advertised cross-platform residual policy is implemented incompletely

**Location:** `reproduce.py`, `ZERO_RESIDUAL_SUFFIXES`, `_is_zero_residual_path`, `compare_tree`; `model/fixtures.json`; Appendix A and README.

The package says that theoretically zero residuals receive an absolute tolerance of \(10^{-12}\).

The implementation recognizes selected suffixes and stored exact zeros. It misses several theoretically zero quantities, including:

- `probe_sign_check.error_vs_exact_box`, stored as approximately \(8.33\times10^{-17}\).
- Individual offsite entries of `carrier_leakage.n64_tick1_probs`, stored around \(10^{-34}\) to \(10^{-30}\).
- Some rotor samples whose exact values vanish but whose stored floating-point values are tiny and nonzero.

Such entries can instead receive a relative tolerance of \(10^{-9}\) with zero absolute tolerance. A more accurate recomputation returning exact zero could fail the comparison.

The numerical evidence supplied does not establish that the reproduction command fails on any particular platform. The discrepancy in the comparison policy follows directly from the source.

**Fix:** Use an explicit schema for exact zeros, numerical residuals, physical nonzero quantities, and exact integers. Classify arrays by their mathematical meaning and indices. Test the comparator itself against perturbations representative of floating-point portability.

### P1-6. Several verification claims are broader than the independent checks

**Location:** `main.tex`, Theorem 7 proof and Appendix A; `README.md`; `model/engine.py`; `model/results.py`; `tests/test_model.py`.

Theorem 7 says its reported margins were

> independently checked from the 16-row joint table in the companion code.

The stored 16-row table is constructed at the calibrated lower visibility only. The unit test constructs another table at \(V=0.96\). The guarded, uncalibrated, and retained-copy benchmarks are evaluated directly through the scalar formula.

Additional coverage limitations include:

- The coupled clock computation uses a single momentum eigenvalue, one hand, no photons, and one observation time.
- The commutator routine evaluates the proposed closed formula directly. It does not independently construct the two oscillator interaction operators.
- The spectral energy routine evaluates constants without constructing or testing a corresponding massive multiparticle Hamiltonian.
- The polynomial test samples 201 reversal-arc points. Its internal comment mentions interior points, which the implementation does not sample.
- `results.json` and `fixtures.json` share the same generating functions and intermediate objects. Agreement between their shared values supplies regression evidence only.

The appendix appropriately admits several broader exclusions, including the absence of a complete Bell circuit simulation.

**Fix:** Add joint-table reconstructions at every quoted visibility, direct small-matrix commutator and energy-form tests, and explicit checks for the stated polynomial domains. Describe formula evaluation, numerical experiments, and independent operator verification separately.

### P1-7. The bump experiment needs a clearer distinction between spectral discretization and continuum convergence

**Location:** `main.tex`, discussion preceding Figure 3 and Table 4; `model/engine.py`, `smooth_bump_early_hiding`.

The manuscript says the direct truncations “approach the continuum moments.”

The code fixes a 400-point spatial midpoint grid, fixes \(\Delta k=0.05/R\), constructs 200 spectral samples, and renormalizes every truncated distribution independently. The four reported spectra provide an illustrative trend. They do not establish continuum convergence.

There is a specific reason to avoid extrapolating the fixed-grid calculation. For \(R=1/2\), the spatial grid points are \(x_i=-1/2+(i+1/2)/400\). Raising a sampled frequency by 400 cycles per unit changes the sign of each sampled cosine. Its squared transform therefore repeats. Extending that fixed spatial discretization indefinitely would produce spectral aliasing.

The text correctly acknowledges that the computation does not implement the exact moment-matching quadrature of Theorem 12(b). The numerical table consequently cannot serve as empirical verification of exact matched moments.

**Fix:** State explicitly that the spectra approach a finite numerical reference over the reported range. Add independent spatial-grid and frequency-grid refinement studies before claiming continuum numerical convergence.

### P1-8. The numerical calibration example requires a joint packet distribution

**Location:** `main.tex`, Theorem 6 proof; `model/engine.py`, `_bump_nodes_and_weights` and `_normal_line_full_overlap`.

The manuscript describes a one-dimensional bump density. The numerical routine uses its fourfold independent product over the four charge offsets.

Exchange symmetry alone does not imply independence. Different symmetric correlated distributions can give different expectations in equation (14), hence different calibrated couplings.

The analytic existence theorem remains valid for the stated symmetric packet class.

**Fix:** Specify the fourfold product density for the numerical witness \(G_*\approx1.31148\), with the remaining coordinates integrated out. Mark this packet choice as a model input.

### P1-9. Dephasing immunity and the classical reporting gap require precise channel definitions

**Location:** `main.tex`, Proposition 10(a); `README.md`; `model/engine.py`, `ring_single_mode_64_81`.

The implemented dephasing has projectors

\[
K_0=\operatorname{diag}(1,0,1),\qquad
K_1=\operatorname{diag}(0,1,0).
\]

The claimed immunity holds for these projectors and for tags that preserve the intermediate hand and mode populations.

There is a potential ambiguity because the two hand states share a degenerate free energy. Dephasing in an arbitrary eigenbasis within that degenerate subspace can change localized hand populations. For example, dephasing in the symmetric and antisymmetric hand basis converts an initial left-hand state into an equal mixture of left and right hands. The reversed-order zero-click conclusion then need not survive.

The reporting-gap calculation also presumes a common reporting channel of the form

\[
p_{\rm reported}=h+(\eta-h)\,\lambda p_{\rm click}.
\]

The supplied rate inequalities yield a lower bound under this channel, with equality at the quoted limiting parameters.

**Fix:** Specify the allowed dephasing channels and the common reporting map in the proposition itself. State the numerical gap as a lower bound when only parameter inequalities are given.

### P2-1. Summary statements omit important local qualifications

**Location:** `main.tex`, abstract, Table 1 and Figures 1–3.

- Affine unboundedness requires an unbounded momentum domain. Every fixed finite Hermitian matrix is semibounded.
- The strictly positive commutator requires the designated witness times. It vanishes during the inactive pulse interval.
- Figure 1's caption should carry the \(n\ge2\) qualification for the exact \(2/n\) maximum.
- Table 1's phrase “integer ticks commute” should specify disjoint translated cell observables.
- The Table 4 propagation threshold is a one-step example with a separately imposed tail cap. It is not a threshold certified for the displayed bump spectra.

**Fix:** Include these restrictions in the corresponding summary entries.

### P2-2. Some numerical displays use equality or implied upper rounding too freely

**Location:** `main.tex`, Table 2 and Proposition 10(b).

The electromagnetic budget is printed with an equality to \(9.714\times10^{-5}\). Its exact value is \(5/(16384\pi)\), and the printed decimal is approximate.

The elementary Chebyshev denominator estimate gives

\[
\frac{4(4000\cdot30)^2}{2\cdot3^{29}}
=0.0004196392487670696.
\]

The displayed \(4.196\times10^{-4}\) is its rounded approximation, slightly smaller than the elementary quotient. The actual exact-recurrence quotient is much smaller, so the printed inequality chain and the \(1/2000\) conclusion are true.

**Fix:** Use approximation signs for rounded decimal identities and \(4.197\times10^{-4}\) if a certified upper rounding of the elementary quotient is intended.

### P2-3. Attribution, provenance, and presentation

**Location:** `main.tex`, Sections 2, 5 and 7, Appendix A; companion source.

The manuscript attributes the standard coherent-state method, quantum-clock framework, cubature method, Bell inequalities, harmonic-measure argument, and analytic spreading obstruction. I found no demonstrated instance of an unattributed published theorem being claimed as original.

The elementary analyzer optimization and normalized mass-shell current could benefit from more explicit discussion of their relation to standard results. Their direct derivations are sufficient for the restricted mathematical claims.

The provenance tags generally distinguish assumptions and calculations honestly. The checker verifies global tag presence more strongly than it verifies the correct assignment of tags to individual claims.

The Figure 3 curves are schematic TikZ coordinates. They should be identified as schematic or generated from the numerical data.

I found no Lean or proof-assistant references, conspicuous AI-generation residue, or unexplained software-development instructions in the scientific argument. The source contains institutional branding and specialized vocabulary, but no forbidden-brand list was supplied.

## 4. What is solid

### 4.1. Independent reconstruction of the coherent-state phase

For one radiation mode, write

\[
c_r(t)=e^{-|\alpha|^2/2}\frac{\alpha^r}{\sqrt{r!}},
\qquad
i\dot\alpha=\kappa\alpha+D.
\]

A creation transition into occupation \(r\) samples the matter character at the incoming momentum displaced by \(+\sigma\kappa n\). Its phase is therefore \(e^{-i\sigma\kappa n\cdot X}\), producing \(D\). An annihilation transition produces \(\overline D\).

Differentiating the polynomial factor gives

\[
ir\alpha^{r-1}\dot\alpha
=r\kappa\alpha^r+rD\alpha^{r-1}.
\]

These are exactly the free photon term and creation term after including the factorial normalization.

For the Gaussian factor,

\[
\frac{d}{dt}|\alpha|^2
=2\operatorname{Re}(\overline\alpha\dot\alpha)
=-2\operatorname{Im}(\alpha\overline D).
\]

Consequently,

\[
-\frac{i}{2}\frac{d}{dt}|\alpha|^2
=i\operatorname{Im}(\alpha\overline D).
\]

The remaining annihilation contribution is \(\alpha\overline D\). Its real part must come from the derivative of the common factor \(e^{-i\Phi}\). This gives

\[
\dot\Phi=U_{\rm pair}
+\sum_k\operatorname{Re}(\alpha_k\overline{D_k}).
\]

The sign is correct. Direct polynomial differentiation also covers zero amplitude and vacuum occupation.

The product overlap follows from summing the exponential series,

\[
\langle\alpha|\beta\rangle
=\exp\left[-\frac{\|\alpha\|^2+\|\beta\|^2}{2}
+\langle\alpha,\beta\rangle\right].
\]

Its magnitude is \(e^{-\|\alpha-\beta\|^2/2}\). The relative phase convention is consistent with the stated inner product.

**Finding:** Every sign, factorial, and normalization in Theorem 1 checks out. For finite mode count, smooth compact offset dependence and bounded coherent amplitudes on the finite time interval justify the packet integration and differentiation. This does not construct the unrestricted continuum Hamiltonian.

### 4.2. Independent reconstruction of the resonant phase and commutator

Set

\[
A=\sqrt{G/2}\,\frac q2 S,\qquad
D(\tau)=A\sin\tau,\qquad 0\le\tau\le2\pi.
\]

The forced solution is

\[
\alpha(\tau)
=-iA\int_0^\tau e^{-i(\tau-u)}\sin u\,du.
\]

Its relevant real product is

\[
\operatorname{Re}(\alpha\overline D)
=-|A|^2\sin\tau
\int_0^\tau\sin(\tau-u)\sin u\,du.
\]

The convolution evaluates to

\[
\int_0^\tau\sin(\tau-u)\sin u\,du
=\frac{\sin\tau-\tau\cos\tau}{2}.
\]

Using \(|A|^2=Gq^2|S|^2/8\), the single-sign phase becomes

\[
-\frac{Gq^2|S|^2}{16}
\int_0^{2\pi}
(\sin^2\tau-\tau\sin\tau\cos\tau)\,d\tau.
\]

The two integrals are \(\pi\) and \(-\pi/2\), respectively. Thus

\[
\Phi_{\rm single}=-\frac{3\pi}{32}Gq^2|S|^2,
\qquad
\Phi_{\rm both}=-\frac{3\pi}{16}Gq^2|S|^2.
\]

The final amplitude is \(\alpha(2\pi)=\pi A\). Summing both propagation signs gives the exponent

\[
-\frac{Gq^2\pi^2}{8}|S_+-S_-|^2.
\]

The two conjugate propagation directions cancel the imaginary coherent-state cross term. Exchange symmetry cancels the remaining odd radiation-phase contribution in the packet average.

For the commutator, the vacuum two-point product is

\[
2a(s)a(t)\cos(z_A-z_B)e^{i(t-s)}.
\]

Subtracting the reversed product gives the claimed imaginary part,

\[
4a(s)a(t)\cos(z_A-z_B)\sin(t-s).
\]

At the specified witness times this reduces to

\[
\frac{Gq^2}{4}\cos(z_A-z_B)
\ge\frac{Gq^2}{4}\cos1>0.
\]

The horizontal aperture bound ensures spacelike separation independently of the unbounded spatial extent in the \(y\) coordinate.

**Finding:** The phase sign, both factors of two, calibration exponent, commutator sign, and aperture estimate all hold. The companion RK4 figures agree with this derivation. The calibration is a result for the separate normal-line model.

### 4.3. Clock identity and autonomous convergence

With \(\theta=\pi t/T\) and \(\phi_d=2\pi d/n\), the squared geometric sum gives

\[
|\psi_d|^2=
\frac{\sin^2(n\theta/2)}
{n^2\sin^2((\phi_d-\theta)/2)}.
\]

Multiplying by the squared pointer error cancels the denominator. For \(n\ge2\),

\[
\sum_{d=0}^{n-1}\sin^2((\phi_d+\theta)/2)=\frac n2,
\]

so the exact MSE is

\[
\frac2n\sin^2(n\theta/2).
\]

The supremum is attained at \(t=T/n\). The launch energy is the arithmetic mean of the ladder,

\[
\frac1n\sum_{k=0}^{n-1}\frac{\pi k}{T}
=\frac{\pi(n-1)}{2T}.
\]

For the coupled evolution, compactness supplies the stated bound on the squared generator residual. Duhamel integration then gives a uniform state-error estimate of at most

\[
T\sqrt{\eta+\frac{2NM_\eta}{n}}.
\]

Taking \(n\) large for fixed \(\eta\), followed by arbitrarily small \(\eta\), proves convergence at fixed finite pages.

**Finding:** The proof requires continuity of the lifted velocity, which the manuscript supplies. A derivative bound on the pointer lift is unnecessary.

### 4.4. Cubature and finite-page approximation

The radial measure after integration over \(S^3\) is \(\pi^2\kappa\,d\kappa\). Hence the smoothing moments are exactly

\[
\pi^2\int_0^\infty \kappa e^{-\varepsilon\kappa/2}\,d\kappa
=\frac{4\pi^2}{\varepsilon^2},
\]

and

\[
\pi^2\int_0^\infty e^{-\varepsilon\kappa}\,d\kappa
=\frac{\pi^2}{\varepsilon}.
\]

The near-zero singularity in the second density is integrable. The stated positive cubature dimension counts are sufficient, including the binary conjugate-symmetric reduction.

For the finite-page construction, the shifted progression estimate controls each constituent recoil. A pair transfer can be decomposed into two such shifts and bounded by the triangle inequality. For an occupation-changing edge, the taper difference is at most \(\varepsilon_{\rm cut}\). Squaring its occupation-weighted residual introduces only a first photon-number moment.

The probe convention is consistent:

\[
\Psi(p+q,m;t)=e^{-iq\cdot X(t)}\Psi(p,m;t).
\]

The stored 64-point probe gives \(-63i/64\), as expected.

**Finding:** The frozen-mesh and finite-box limits are sufficient for the selected observables. The weighted cost receives the required upper control despite the cutoff-dependent operator norm. The manuscript correctly excludes arbitrary smooth-packet norm convergence from this claim.

### 4.5. Massive current and energy accounting

The current formula follows from

\[
(p-q)\cdot(p+q)
=E_m(p)^2-E_m(q)^2.
\]

The equal-mass shell difference is spacelike for distinct momenta and positive mass, establishing uniqueness with the imposed span and normalization conditions.

The large-mass rescaling remains valid at \(\|v\|=1\), because the rescaled energy at the limiting point is still one.

For the transverse form estimate, one mode contributes

\[
|\langle W_k\rangle|
\le\frac{\kappa_\ell}{2}\langle m_k\rangle
+\frac{2S_k^2}{\kappa_\ell}\|u\|^2,
\qquad
S_k^2=\frac{g_\ell Q^2}{2\kappa_\ell}.
\]

Four polarization-sign combinations give

\[
C=4Q^2\sum_\ell\frac{g_\ell}{\kappa_\ell^2}.
\]

The pair-term grouping is a positive Gram form when self terms are included as specified.

For two active charges,

\[
P(x)\le2m\left(\frac2{\sqrt3}-1\right)<\frac m3.
\]

The initial electromagnetic contribution to the upper budget is

\[
C+\frac C4=\frac5{16384\pi}.
\]

At the tabulated example, these yield

\[
H\ge-4.000077712374557,
\]

and

\[
0.01+4+15.5+\frac5{16384\pi}
=19.510097140468194.
\]

Both agree with the stored results.

**Finding:** The powers of \(\kappa_\ell\), charge normalization, polarization count, and factors in the energy budget are correct. Uniformity applies to ray count and photon ceiling at fixed smoothing and the stated velocity restrictions.

### 4.6. Bell source, noise law, and spacetime arithmetic

Writing the two momentum reflections as \(U_0,U_1\), direct multiplication gives

\[
U_0U_1=
\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

This verifies the sign conversion in the entangled source and the conditional momentum excursion in the XOR relay. The auxiliary relay can be reset coherently provided the controls remain unchanged during the intervening controlled evolution.

For the balanced source, tracing the unread states gives

\[
\langle ZZ\rangle=1,\qquad
\langle XX\rangle=V,\qquad
\langle ZX\rangle=\langle XZ\rangle=0.
\]

The ideal analyzer observables therefore yield the stated joint probabilities, including the factor \(1/16\) for both setting choices and both binary outcomes.

Let \(\lambda=\eta(1-2\delta)\). The reported conditional mean at either wing is

\[
\mathbb E[\tilde a\mid a]=(1-\eta)+\lambda a.
\]

The zero ideal marginal means and independent channels give

\[
\mathbb E[\tilde a\tilde b]
=(1-\eta)^2+\lambda^2\mathbb E[ab].
\]

The four CHSH coefficients sum to two, yielding

\[
S_{\rm obs}=2(1-\eta)^2+\eta^2(1-2\delta)^2S.
\]

At the benchmark settings,

\[
S_{\rm obs}
=0.02+0.777924\,\frac{42+40V}{29}.
\]

| Visibility | Reconstructed \(S_{\rm obs}\) | Printed claim |
|---|---:|---:|
| \(0.91\) | 2.12307730 | \(\ge2.1230\) |
| \(15/16\) | 2.15258476 | \(\ge2.1525\) |
| \(e^{-8\pi/512^2}\) | 2.21954430 | \(\ge2.2195\) |
| \(0\) | 1.14664855 | \(\approx1.1466\) |

All four numerical claims hold. The critical efficiency is approximately \(0.848269\) for the calibrated lower endpoint.

The spacetime separation satisfies

\[
\Delta s^2\le(4d)^2-(32d)^2=-1008d^2.
\]

The boosts produce the stated windows \([8d,13d]\) and \([32d,37d]\), giving separation \(19d\).

**Finding:** The source signs, reporting normalization, threshold inequality, all-trials margins, spacelike signature, and boost arithmetic are correct. The Bell result is conditional on the specified circuit and noise model.

### 4.7. Carrier-reference leakage

Orthogonality of the reference states removes every off-diagonal carrier momentum entry. The carrier-only Fourier-site probabilities are therefore uniform for arbitrary normalized sector coefficients.

At a half-tick, \(z^n=-1\), giving

\[
P_n(\ell,t)=\frac4{n^2|1-z|^2}\ge\frac1{n^2}.
\]

For even \(n\), the nearest available points to \(z=-1\) give

\[
P_{\min}=\frac1{n^2\cos^2(\pi/(2n))}.
\]

At \(n=64\), this agrees with the stored minimum \(0.00024428775264830245\).

**Finding:** The marginal obstruction and half-tick floor are exact within the designated sector. They also explain why perfect integer-tick translation does not certify continuous local reception.

### 4.8. Optical-ring bounds and single-mode calculation

The polynomial satisfies \(|P|\le1\) on the disk by Cauchy–Schwarz. The radial estimate follows from

\[
|P(1)-P(\rho)|^2
\le\sum_j |X_j|^2(1-\rho^{j+1})^2
\le(1-\rho)E.
\]

For the multiplier in Theorem 9, the Möbius ratio on \(z=-e^{-iu}\) reduces to

\[
\frac{\tan(u/2)+a}{\tan(u/2)-a}.
\]

It is negative precisely on the open reversal arc. Consequently the chosen logarithm produces the required boundary modulus \(e^{K\pi}\) there. The contradiction and subsequent mesh estimate have the correct signs.

At unit calibration, equality in Cauchy–Schwarz fixes the relative phases. Dividing \(P(z)\) by \(e^{i\varphi}z\) leaves the positive-coefficient polynomial claimed in the manuscript. Its derivative at one is \(E_{\rm em}-1\). The limiting harmonic-measure estimate gives the stated exponential floor.

The single-mode diagonalization also checks. The eigenvalues are \(2,-1\) and

\[
e^{-i(\pi/3)H_{\rm pulse}}
\binom10
=e^{i\pi/3}
\binom{1/3}{-2\sqrt2/3}.
\]

One pulse transfers probability \(8/9\), and the receiving pulse transfers that fraction again. The resulting \(64/81\) is unchanged by the specified intermediate energy projection. Reversed sequential order gives zero.

The recurrence gives

\[
T_{15}(2)=189750626,
\]

so

\[
T_{30}(2)=2(189750626)^2-1
=72010600134783751.
\]

The exact-recurrence quotient is approximately \(7.99882238\times10^{-7}\).

**Finding:** Both polynomial bounds and the single-mode witness are mathematically sound. The conditional divergence conclusion follows by excluding any bounded-energy subsequence. Whether actual devices satisfy the assumed Chebyshev estimates remains unestablished.

### 4.9. Analyticity, hiding, and exponential tails

Theorem 11(a) is a direct, correctly attributed finite-dimensional analyticity argument. The upper-half-plane multiplier in part (b) is bounded in the requisite region, and the damping estimate uses the mean-energy assumption correctly.

For Theorem 12, reality of the pulse implies an even spectral density. Parseval therefore identifies the real part of the positive-frequency correlation with the compactly supported autocorrelation. At separation \(2R\), the supports intersect at most on a measure-zero set.

The reference superpositions yield

\[
\frac{|1+C|^2-|1-C|^2}{4}=\operatorname{Re}C.
\]

The mean-energy factor \(1/2\) in the input moments is correct. Positive finite quadrature preserves the selected moments and the Lipschitz constant needed to extend control from a finite mesh.

For Theorem 13, each discrete difference generates two sesquilinear terms and a factor \(1/16\) in each term. Thus

\[
|\Delta_h^n f|\le2R^2(1/8)^n,
\qquad16nh=8w.
\]

The induction coefficients satisfy

\[
2^{k+1}+2^k=3\cdot2^k,
\qquad
4^{-(k+1)}+4^{-k}=\frac54\,4^{-k}.
\]

After \(2n\) steps,

\[
2^{-n}(5/4)^{2n}=(25/32)^n.
\]

The backward iteration terminates because each step decreases the relevant observation time by at least \(w/2\) until it enters the early interval. If the specified arrival already lies in that interval, it can be included directly.

For the reference example, \(n=15\) and

\[
d=\frac{0.5}{2\cdot9^{15}}
=1.2142339374\times10^{-15}.
\]

The 48-mode numerical interpolation also checks directly from the stored values,

\[
4.8735946404\times10^{-5}
+\frac{2(1.3468940434)}{40000}
=1.1608064857\times10^{-4}.
\]

**Finding:** The distinction between absolute early counts and early message contrast is mathematically substantive. The finite-moment hiding construction and the two-input exponential-tail obstruction are compatible and sound. The extremely small theoretical thresholds limit their immediate experimental utility.

## 5. Confidence

These probabilities express my assessment of the claims at the scopes specified in Section 2.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Coherent radiation solution | 99.8% | Direct reconstruction confirms the phase, occupation coefficients, normalization, and overlap. |
| 2. Cubature, bounds and finite pages | 98% | The integrability and finite approximation arguments work. The multiparticle residual calculation is compressed but reconstructible. |
| 3. Fourier clocks | 99.8% | Exact geometric-sum identity and finite-dimensional residual convergence are convincing. |
| 4. Massive current and energy bounds | 99.5% | The mass-shell algebra and form inequalities check independently. |
| 5. Sequential margin transfer | 99% | The strict margins permit successive finite approximation choices without exchanging limits. |
| 6. Single-line repair and commutator | 99.5% | Independent reconstruction confirms the resonant phase, visibility exponent, and positive witness. |
| 7. Scheduled Bell circuit | 99.5% | The circuit algebra, CHSH scores, and boost arithmetic check within the prescribed schedule. |
| 8. Carrier marginal and leakage | 99.99% | Both conclusions follow directly from orthogonality and the geometric series. |
| 9. Optical-ring results | 98.5% | The harmonic-measure proof, unit-calibration identity, and single-mode calculation hold under the stated comparison rules. |
| 10. Analyticity and spectral-tail results | 99% | The autocorrelation, moment quadrature, multiplier argument, and difference induction are sound. |
| 11. Model premises are imposed as described | 99.9% | The manuscript and companion explicitly identify these inputs. Their physical adequacy cannot be estimated from the supplied evidence. |
| 12. Physical identification of the scheduled and chart-based measurements | 5% | The required local reception and common-apparatus transformation rules are missing. The chart comparison produces different predictions for identical nominal outcomes. |

**Overall confidence: 96%.**

Here the work as a whole means the conditional mathematical construction and obstruction results, with the approximation and measurement qualifications stated in this report. It excludes physical realization, empirical calibration of Exchange Physics, and verified cross-platform execution of the companion.

## 6. What would change my mind

### Toward acceptance at broader scope

1. An explicit, finite guarded realization specifying the ray list, momentum support, photon cutoff, clock size, and mass, accompanied by certified trajectory, visibility, radiation, and energy tolerances for the same preparation.
2. An explicit station-local receiver capable of coupling to the intended relative-coordinate observable, with a physical account of access to the hub reference.
3. A consistent transformation law for the generator, states, and measurement observables that reproduces the scheduled Bell statistics in different inertial coordinates.
4. A forward-delay optical-ring theorem or a physically defined implementation of the signed comparison.
5. Derivations of the imported continuum visibility target and device-level Chebyshev prefactors under exactly the hypotheses used here.
6. Independent small-Hamiltonian checks of the energy forms and commutator, stricter numerical parsing, and demonstrated reproduction across the claimed Python versions.

### Toward rejection

1. A counterexample to the finite-page residual estimate in which recoil matching or the occupation taper produces an uncontrolled cutoff-dependent contribution.
2. A failure of the positive pair-transfer Gram representation on an allowed injective page list.
3. An omitted branch-dependent kinetic, pair, or radiation phase that invalidates equation (14) for the stated branch construction.
4. Evidence that the imported Chebyshev estimates apply to a different quantity, normalization, or reversal window from the one assumed in Proposition 10.
5. A claim that the present construction already establishes reference-free relativistic reception, exact finite-clock trajectory reproduction, or a completely autonomous multistage Bell experiment. The supplied results do not support those claims.

## 7. Not checked

I inspected all 15 supplied inline files, including the manifest, manuscript, extracted PDF text, README, license, requirements, checksum list, reproduction and checking scripts, engine, result generator, both JSON files, stored test report, and both test modules.

The following remain unverified:

- **Execution.** I could not execute the Python package, regenerate the JSON, run the 25 reported tests, or validate Python-version portability. The stored test report is supplied evidence.
- **File integrity.** I could compare the listed checksum strings across the supplied manifests. I could not recompute the hashes or certify byte-for-byte correspondence with an external distribution.
- **PDF rendering.** The extracted text agrees substantively with the manuscript portions examined. Mathematical extraction loses some conjugation bars and fraction layout. I used the TeX as the authoritative mathematical source. The PDF binary, local style file, and fonts were unavailable.
- **Numerical quadrature accuracy.** I checked the formulas and supplied numerical consistency. Independent high-precision quadrature or validated error enclosures would be needed to certify the continuum calibration value and spectral integrals.
- **External references and priority.** The citation keys resolve to supplied bibliography entries. I could not verify DOI resolution, bibliographic accuracy, external theorem hypotheses, research priority, or the content of the two cited program preprints.
- **Physical implementation.** No experimental data, detector characterization, local reference-access protocol, or independently specified relativistic measurement apparatus was supplied.
- **Forbidden terminology.** No explicit forbidden-brand dictionary was provided, so compliance with an undisclosed list cannot be certified.
