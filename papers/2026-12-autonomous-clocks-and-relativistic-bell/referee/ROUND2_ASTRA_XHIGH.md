<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:57:44.676954+00:00, input_sha256=c0f5316827562e5e654c5ecf9bd231cab6fe6d05d5c7abb40a4e90a4480ff4fc -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several substantial results about finite quantum models, including an exact coherent radiation solution, a finite-clock approximation theorem, a massive-current energy bound, and useful distinctions between early detection and early information. The scheduled Bell calculation gives the claimed violations under its stated statistical assumptions. The most important problem is that the manuscript combines results for different charged generators and different preparations without establishing the advertised combined realization. There are also definite mathematical errors in the optical-ring refinement, the signed-coupling calibration, and the quantification of finite-page convergence. The companion contains useful numerical components, but its advertised reproduction and verification coverage are overstated.

## 2. Claims

I examined all the supplied texts, including both numerical JSON files, both test files, the stored test report, the manifests, the reproduction and checking scripts, the manuscript, and the style file. No extracted PDF was supplied.

The theorem numbers below follow the common numbering of the theorem and proposition environments in `main.tex`. Where a purported proof fails, I classify its remaining support as ARGUED and identify the failure.

| No. | Claim | Support | Location and assessment |
|---|---|---|---|
| C1 | Simultaneous affine charged evolution has an exact coherent radiation solution, including its dynamical phase, and explicit smoothed radiation and coherence bounds. | PROVED | Theorems 1 and 2(b). Requires finitely many charges and rays, real charges, continuous velocities of norm at most one, positive frequencies, nonnegative line weights, orthonormal transverse polarizations, photon vacuum, and the stated normalized compact smooth packet for the Hilbert-space result. The bounds additionally require positive smoothing and both guarded moments. The overlap requires aligned or reunited alternatives. The equations and constants check. |
| C2 | Positive continuum cubature and finite-page unitary evolution reproduce the specified observables to arbitrary tolerance with the stated construction. | ARGUED | Theorem 2(a,c). Requires a finite family of alternatives, positive smoothing, a common finite ray and probe list, and bounded nonnegative occupation costs. The cubature argument is essentially sound for a specified measurable, integrable ray model. The continuum direction map is missing. The finite-page proof supports an appropriately quantified existence result, but the theorem as written permits choices that contradict its error bound. |
| C3 | Finite Fourier clocks give the stated exact free-pointer error and launch energy, implement the returning pulse algebraically, and approximate prescribed charged dynamics autonomously. | PROVED | Theorem 3. Requires \(T>0\), localized initial pointers, the specified energy ladder, \(n\ge2\) for the exact error formula, continuous pointer couplings reproducing the desired velocities, and a fixed finite page space for coupled convergence. The rotor identity uses \(T=2r\), \(r>0\). This is a uniform finite-time approximation theorem. |
| C4 | The normalized in-span conserved massive current is unique, approaches the affine model, and gives the stated lower and upper energy bounds. | PROVED | Theorem 4. Requires \(m>0\), time component one, four-vector span membership and the displayed conservation equation. The limit uses the specified dial shift and fixed finite pages and clocks. The form bound requires injective page labels, the symmetric recoil matrix elements and positive clock and photon energies. Its ray-independent constant requires guarded moments. The numerical budget additionally requires the specified four charges, two active charges per branch, speed at most \(1/2\), initially stationary localized hands, photon vacuum and initial kinetic expectation below \(K\). The span restriction carries the uniqueness conclusion explicitly. |
| C5 | Affine dispersion can be repaired by transverse recoil and clipping, with calibrated normal-line visibility, the advertised signed-coupling range, and a spacelike commutator despite completed-history agreement. | ARGUED | Proposition 5 and Theorem 6. The affine instability, clipped form bound, nonnegative-coupling calibration and nonzero-coupling commutator are sound. The assertion for all \(\lvert G\rvert\le2\) conflicts with the displayed overlap. The completed-history comparison across charts is missing. |
| C6 | The five-turn source and relay, followed by the scheduled Bell circuit, yield the stated all-trials CHSH scores and kinematic order reversal. | PROVED | Section 5 and Theorem 7, as an abstract circuit calculation. Requires the stated bit-sector reflections, blank ancillas, normalized branch states of equal weight, disjoint wing operations, independent fair settings, independent clicks and flips, missed reports assigned \(+1\), the specified analyzer axes, and the stipulated flight and station schedule. The Bell calculation does not derive these inputs. |
| C7 | The launched carrier has a maximally mixed carrier-only marginal and its relative position leaks everywhere at half ticks. | PROVED | Proposition 8. Requires the displayed equal-amplitude momentum-correlated state, orthogonal reference labels, the prescribed linear dispersion, and the Fourier-dual cell basis. The marginal conclusion does not extend to every state in the correlated sector. |
| C8 | The scheduled relative-coordinate operations constitute physically accessible spacelike wing operations in a relativistic experiment. | IDENTIFIED | Title, abstract, Section 5 and Section 8. The support is a coordinate assignment, a Lorentz calculation and assumed access to relative-coordinate sectors. Section 8 explicitly admits the reception limitation. An operational test would require independently controlled receivers at the designated stations, with their actual access to reference degrees of freedom specified, together with spacelike setting and reporting records. |
| C9 | The calibrated optical-ring polynomial has a mode-independent discrepancy floor, including the stated phase-aligned refinement, with a single-mode \(64/81\) witness. | ARGUED | Theorem 9 and Proposition 10(a). The basic floor holds for unit comparison vectors, the stated polynomial, \(0<T<1\), \(0<\eta\le1\), bounded emitted energy, and the assumed reversed-order readout rule. The single-mode witness holds for the stated pulses and passive intermediate energy tagging. The refinement contains a sign error in its coefficient representation. |
| C10 | The imported continuum target and Chebyshev device bounds apply to the proposed physical devices. | ASSUMED | Theorem 6, Proposition 10(b), Section 8 and the JSON provenance lists. Explicitly admitted. The arithmetic and conditional divergence implication can be checked independently. The target derivation and device-level ripple estimates cannot. |
| C11 | Finite fixed generators forbid exact delayed onset, and positive energy with a bounded first moment gives a dimension-independent early-count floor. | PROVED | Theorem 11. Requires a fixed finite Hermitian matrix, fixed detector and states for analyticity. The quantitative result additionally requires \(A\ge0\), \(\|x\|\le1\), \(\langle x,Ax\rangle\le W\), a contraction \(P\), late probability at least \(\eta>0\), and an earlier window of positive half-width. The result concerns absolute counts. |
| C12 | Arbitrarily many fixed polynomial moments can coexist with arbitrarily small early contrast at a specified port, whereas bounded exponential tails force early contrast. | PROVED | Theorems 12 and 13. Requires a real normalized compact smooth pulse, a separated early interval and arrival, the positive-frequency construction and reference level, any fixed finite list of its moments, and a fixed passive port. The converse requires finite Hermitian generators, a contractive detector, positive window width, fixed late contrast and both \(B_{8w}\) bounds. The separation is mathematically meaningful. The noise corollary needs a minor strictness clarification. |

## 3. Problems

### P0 — 1. The combined autonomous calibrated Bell preparation has not been established

**Location:** `main.tex`, abstract, Table 1, Theorems 2–7 and Section 8.

The abstract says:

> “We construct an autonomous, time-independent, reciprocal momentum-exchange generator for the continuous charged-trajectory and radiation stage of an interferometric experiment, couple that preparation into a scheduled relativistic Bell circuit”

and subsequently reports the calibrated and uncalibrated violations, radiation constraint and energy accounting together.

The actual approximation theorem says:

> “this establishes convergence as \(n\to\infty\) for fixed \(S\) rather than an exact finite-\(n\) trajectory”

The calibrated normal-line theorem instead uses a prescribed sinusoidal velocity, an invariant transverse band and a continuous packet. The massive autonomous theorem uses finite pages, a different dispersion and a large-mass approximation. The ray-independent budget uses guarded smoothing moments.

There is a concrete incompatibility between the ray hypotheses of the displayed numerical examples. For a single normal line with \(\kappa=1\), \(\varepsilon=1\) and \(g=G\), the second guarded moment requires

\[
Ae^{-1}=\pi^2,\qquad G=\frac{Ae^{-1}}{\pi^3}=\frac1\pi.
\]

The first requires \(Ae^{-1/2}=4\pi^2\). These cannot both hold, since they would require \(e^{1/2}=4\). The reported calibrated \(G_*=1.31148\) also differs from \(1/\pi\).

Consequently the guarded-sample energy constants do not transfer by the supplied proof to the calibrated single-line experiment. The general form estimate would instead use \(C=4Q^2G\) for that line.

There is a second missing connection. The finite-page construction approximates a particular Fourier character and selected probes. The normal-line calibration averages over independent continuous spatial offsets. No theorem constructs the corresponding calibrated finite autonomous packet and transfers its overlap through all three approximation stages.

The strict CHSH and radiation margins leave room for a valid approximation argument. Indeed, the guarded central-character construction already gives a promising route to a weaker existential Bell result. I found no obstruction to that narrower project.

**Fix:** State separate device results, or prove a common construction specifying the rays, packet, pages, clock size, mass, initial kinetic allowance, control registers and error tolerances. Transfer the final visibility and radiation inequalities with explicit error margins. Use the energy constants appropriate to that construction.

### P0 — 2. The phase-aligned optical-ring polynomial has the wrong signs

**Location:** `main.tex`, Theorem 9(b), immediately after equation `eq:ring_floor`.

The manuscript claims

\[
P_0(z)=\sum_{k=0}^{n}|f_k|^2(-z)^k
\]

and consequently

\[
P_0(1)=1,\qquad P_0'(1)=\sum_k k|f_k|^2.
\]

Both consequences are false in general. Direct substitution gives

\[
P_0(1)=\sum_k(-1)^k |f_k|^2,\qquad
P_0'(1)=\sum_k k(-1)^k |f_k|^2.
\]

For \(f=g=(0,1)\), the stated alignment condition holds, but \(P_0(z)=-z\), with value and derivative both \(-1\) at \(1\). The symbols \(f,g\) are also never properly connected to the preceding \(X,Y\).

The desired exponential bound appears recoverable. Under genuine unit calibration \(\lvert P(1)\rvert=1\), equality in Cauchy–Schwarz enforces the required alternating phase alignment of the original transfer coefficients. After removing an overall phase and a factor of \(z\), one obtains

\[
Q(z)=\sum_{k=0}^{n}|X_k|^2z^k,\qquad
Q(1)=1,\qquad Q'(1)\le E-1.
\]

The subsequent radial argument then works.

The companion's `ring_passband_floor` simply evaluates the final exponential formula. It never constructs the polynomial or checks these identities.

**Fix:** Specify the alignment convention in terms of \(X,Y\), correct the polynomial, and test odd and mixed parity coefficient supports.

### P0 — 3. Negative \(G\) is inconsistent with normalized coherent-state overlap

**Location:** `main.tex`, abstract, Theorem 6(a,b), equation `eq:normal_full_K`, Theorem 7(d), and `model_engine.py`.

The initial model requires \(g_\ell\ge0\). The normal-line theorem subsequently claims validity “across all \(\abs{G}\le2\).”

Its exact overlap contains

\[
\exp\left[-\frac G2\left(\frac{q\pi}{2}\right)^2
|S_+-S_-|^2\right].
\]

At negative \(G\) this is an amplifying exponential. The commutator formula instead uses \(\sqrt{|G|/2}\).

The inconsistency is observable without any numerical integration. At \(G=-2\), the aperture bound gives \(|S_+-S_-|\ge7/2\), while the absolute cosine argument is at most \(3\pi q^2/2\). Therefore

\[
K(-2)\ge
\exp(49\pi^2q^2/16)\cos(3\pi q^2/2)>1.
\]

This is impossible for the overlap of normalized states. The companion reproduces the inconsistency in `_normal_line_full_overlap` and `shared_mode_commutator_im`.

The strictly positive commutator also vanishes at \(G=0\). It is positive at the calibrated \(G_*>0\).

**Fix:** Restrict intensity to \(0\le G\le2\), with \(G>0\) for strict noncommutation. Alternatively introduce a signed amplitude parameter and derive all intensity-dependent expressions consistently.

### P0 — 4. The finite-page theorem has false quantifiers

**Location:** `main.tex`, Theorem 2(c), and the corresponding claim of analytical coverage in `README.md`.

The theorem allows the reader to

> “Choose \(\varepsilon_{\mathrm{cut}}\in(0,1]\)”

and then asserts that sufficiently fine time meshes yield

\[
\|\Psi_{\rm steps}(t)-\Psi_{\rm box}(t)\|
\le (R_{\rm gen}+1)t\varepsilon_{\rm cut}<\delta.
\]

A finer time mesh cannot make the displayed right-hand side smaller when the cutoff is fixed. Choose \(\varepsilon_{\rm cut}=1\) and \(\delta<T\). The final strict inequality already fails at \(t=T\).

There is also an elementary initial-time probe counterexample. Choose a probe direction independent of the recoil directions, a progression of length two in that direction, and the allowed cutoff one. Its normalized amplitude has shift overlap of magnitude \(1/2\), whereas the target character has unit modulus. Time refinement cannot repair this initial discrepancy.

The proof ends with the substantially different instruction:

> “Choosing \(\varepsilon_{\mathrm{cut}}\) small first, then \(L_{\mathrm{prog}}\ge2/\varepsilon_{\mathrm{cut}}^2\), and finally \(N_{\mathrm{steps}}\) large”

That order of quantifiers is appropriate.

**Fix:** Require sufficiently small cutoff depending on the desired tolerance and uniform residual and cost bounds. Specify the initial vector, the interpolation of the product between mesh points, the action of \(T_q\), and \(w_k\ge0\). The last condition is necessary for the square-root cost argument.

### P0 — 5. Reversing the transverse drive does not imply invariance of the longitudinal potential

**Location:** `main.tex`, paragraph immediately following Theorem 1.

The manuscript states that when

> “\(D_k^{(1)}(t)=-D_k^{(0)}(t)\) for all \(k\) and \(t\)”

both \(U_{\rm pair}\) and the radiation phase are even and cancel in the branch phase difference.

The radiation conclusion follows. The longitudinal conclusion does not follow from that hypothesis.

Take a single line along \(z\) and two opposite charges. In one branch keep both at the same longitudinal coordinate. In the other move one charge out and back along \(z\), maintaining subluminal speed. Both transverse drives vanish identically, so the displayed reversal condition holds. The first longitudinal potential vanishes, while the second generally contains

\[
\frac{gq^2}{\kappa^2}|1-e^{i\kappa z(t)}|^2>0.
\]

One can add a reversing transverse motion of the other charge to obtain a nonzero transverse-drive example.

**Fix:** Require reversal of the longitudinal charge-density amplitudes as well, or explicitly require equality of their squared moduli. The examples involving full charge negation at fixed trajectories satisfy the stronger condition.

### P0 — 6. Completed-history agreement across boosts is asserted without the required comparison

**Location:** `main.tex`, Section 4 introduction, Theorem 6(b) and its following remark.

The introduction promises a model in which agreement across moving observers and noncommutation hold

> “simultaneously on the very same wavepacket and rates.”

Theorem 6(a) proves that \(K(G)\) is independent of horizontal distance \(L\). Theorem 6(b) evaluates a commutator in the free photon picture. Neither calculation provides the evolution of that shared oscillator under two different chronological prescriptions.

Independence of \(L\) follows immediately from the absence of horizontal momentum in the normal-line drive. It does not establish invariance under a reordering of interactions.

The distinction matters even for these pulses. In the simultaneous laboratory evolution, \(|S_\pm|^2\) contains a cross-station term \(2\cos(z_{L\pm}-z_{R\pm})\), which enters the dynamical phase. If the two complete station pulses are instead applied serially in the same oscillator interaction picture, their integrated displacements have a real inner product after summing the opposite propagation signs. Their displacement composition contributes no such imaginary cross phase. A comparison of the two prescriptions therefore requires an actual derivation.

The disjoint-factor commutation in Theorem 7 concerns a different stage, with the charged interaction confined to the hub.

**Fix:** Define the chart-dependent oscillator evolution and calculate both completed probabilities. Alternatively retain the demonstrated result that matching a target visibility does not establish microscopic commutation.

### P0 — 7. The supplied package cannot perform its advertised from-scratch reproduction

**Location:** `SHA256SUMS`, `MANIFEST.txt`, `reproduce.py`, `README.md`.

The reproduction script calls `verify_manifest()` before regenerating any results. That function requires every listed file to exist and match its digest.

`SHA256SUMS` contains two files absent from the supplied source inventory:

- `referee/CHANGELOG_REFEREE.md`
- `referee/ROUND1_ASTRA_XHIGH.md`

Furthermore, the supplied model and test filenames are flattened, whereas the scripts require `model/engine.py`, `model/results.py`, `tests/test_model.py` and related paths. Flattening may be a property of the submission process. Restoring the corresponding directories still leaves the two absent manifest entries.

The stored report says “22 tests passed.” Its text is consistent with the inventory of test methods. It cannot establish that the advertised reproduction command works on the supplied package.

**Fix:** Distribute a self-contained tree, regenerate the checksum list over exactly its distributed files, and demonstrate reproduction from a fresh copy. Remove dependencies on internal referee records.

### P1 — 8. The continuum ray construction is incomplete

**Location:** `main.tex`, Theorem 2(a).

The prescription \(u\in\mathbb R^4\setminus\{0\}\), \(\kappa=\|u\|^2\) leaves the propagation direction \(n(u)\) unspecified. The transverse polarization convention or an equivalent polarization projector is also needed. Thus the angular continuum model whose overlaps are reproduced is underdetermined.

Once a measurable ray assignment is supplied, integrability is plausible and readily checked. The pair term has radial majorant proportional to \(e^{-\varepsilon\kappa}/\kappa\), and the radiation terms have Gaussian decay. The four-dimensional radial measure is proportional to \(\kappa\,d\kappa\).

The minimal-subspace argument is a reasonable way to address the possible nonclosure of a conical hull. The stated ray counts are conservative.

**Fix:** Define the complete ray measure and map, verify integrability, and specify which overlap exponents constitute the finite-dimensional moment vector. Give an appropriate reference for positive quadrature of integrable vector-valued functions on noncompact domains.

### P1 — 9. The zero-momentum source and the control-reset interface need explicit momentum conventions

**Location:** `main.tex`, Section 5.1.

The source uses a sector in which “both momenta equal a common bit \(f\)” and calls it zero-total-momentum. This is consistent with addition in \(\mathbb Z_2\), or with opposite physical orientations for the two labels. It is inconsistent with ordinary equal signed momenta taking the values zero and one.

The five-turn XOR identity is proved on the \(f=0\) input sector. Applying it again after charged recoil requires a flow register still in that sector, or a separate auxiliary relay register decoupled from the continuous recoil momentum. The construction does not exhibit that interface.

**Fix:** Specify the momentum group and signs, name each relay's auxiliary degrees of freedom, and exhibit the tensor-factor embedding through the charged stage. Verification of the eight-state relay alone does not establish this embedding.

### P1 — 10. The claim about the carrier marginal is too broad in the abstract

**Location:** `main.tex`, abstract, Table 1, Proposition 8(a).

The abstract says that

> “on the \(n\)-cell momentum-correlated carrier-reference sector, tracing out the hub reference leaves the carrier marginal maximally mixed”

The proposition actually starts from the particular state

\[
|\Omega(t)\rangle=n^{-1/2}\sum_k e^{-iE_kt}|k\rangle|-k\rangle.
\]

For a general normalized state in the same sector,

\[
\operatorname{tr}_R\left|\sum_k c_k|k,-k\rangle\right\rangle
\left\langle\sum_j c_j|j,-j\rangle\right|
=\sum_k |c_k|^2|k\rangle\langle k|.
\]

In particular, the manuscript's own \(e_0\) has a pure carrier marginal.

The actual launched state satisfies the required equal-weight hypothesis. The obstruction remains valid for the proposed flight.

**Fix:** Restrict the abstract and summary to equal-amplitude launched states. Specify the ordinary rank-one site measurement when claiming uniform position probabilities.

### P1 — 11. The physical interpretation of the ring discrepancy requires additional dynamical assumptions

**Location:** `main.tex`, Section 6 introductory paragraphs and Theorem 9.

The transfer polynomial is a well-defined mathematical object. Its identification with a received click probability requires sender and receiver couplings that leave the opposite hand inactive, no direct hand-to-hand channel, a specified lag prescription, and the assumed receiver-first empty-mode behavior.

The displayed condition \(\langle h_L,C_{\rm send}h_L\rangle=0\) alone does not impose this structure. It suffices for the energy-accounting identity.

Likewise, assigning two order-dependent products to boosted charts is a prescribed comparison rule. A Lorentz transformation law for the nonlocal finite-mode generator has not been derived.

**Fix:** State the allowed block structure and pulse chronology, derive the polynomial from those blocks, and mark the chart-to-product identification as a premise. The polynomial theorem can then be stated independently of that physical interpretation.

### P1 — 12. Numerical certification is overstated

**Location:** `main.tex`, Theorem 6 proof, Table 4 and Appendix A, `model_engine.py`, `tests_test_model.py`.

The normal-line description says:

> “24-node quadrature (certified against 16-node quadrature ...)”

Two midpoint quadratures provide a convergence comparison. Their difference is not an upper bound on the error against the exact integral.

There is a specific inconsistency. The `normal_line_bounds` docstring promises convergence “\((<1e-10)\).” Both JSON files give

\[
5.134258573846751\times10^{-10},
\]

and the corresponding test uses \(10^{-9}\). The manuscript reports the actual difference correctly.

The early-information examples have a better mathematical basis for their temporal interpolation bound. For a specified discrete spectrum, the maximum sampled value plus half a grid spacing times a derivative bound controls the continuous interval. The implementation uses ordinary floating-point arithmetic and numerically constructed spectral weights. It does not control rounding error or the error of the spectral quadrature against the original continuum pulse.

The summary's “certified early bound \(1.16\times10^{-4}\)” is also rounded downward from \(1.1608064857\times10^{-4}\). Table 4 uses the safe upward rounding \(1.161\times10^{-4}\).

**Fix:** Distinguish quadrature comparisons, rigorous temporal interpolation estimates for discrete spectra, and validated numerical enclosures. Use outward rounding for certified upper bounds and correct the conflicting docstring.

### P1 — 13. Verification coverage is materially narrower than advertised

**Location:** `README.md`, `main.tex` Appendix A, `check_paper.py`, `model_engine.py`, both test files.

The appendix describes direct unitary verification of the carrier marginal and the ring probabilities. The carrier check actually contains

```python
carrier_only_site_prob = 1.0 / n
```

and the ring check contains

```python
p_click = p_sent * p_sent
```

with the opposite chart returned as the literal `0.0`.

These evaluate consequences of the analytical argument. They do not independently compute a partial trace, execute both full sender-receiver orderings, or apply arbitrary dephasing tags.

Other limitations include:

- Table 3 is checked by counting nine rows. Its individual times and operations are not compared against the model.
- Table 1 is checked substantially through selected literal strings.
- Several numerical comparisons in `check_paper.py` use hard-coded expected values in place of parsing the corresponding manuscript expression.
- The provenance check requires the presence of three text fragments somewhere in the manuscript. It does not validate the classification of individual claims.
- `reproduce.py` uses an absolute JSON comparison tolerance of \(10^{-11}\), which can conceal changes many orders of magnitude larger than the reported tiny propagation threshold. The separate manuscript checker does use relative-only comparison for selected nonzero values.
- The code constructs the 16 Bell probabilities, but neither JSON file preserves their individual values. The test checks one representative no-signaling marginal equality.
- No companion test checks the phase-aligned polynomial identities of Theorem 9(b), the negative-coupling domain, the full charged generator, or the combined preparation and circuit.

The tests give useful regression coverage. Their shared mathematical engine limits their independence.

**Fix:** Narrow the inventory descriptions or implement the missing independent calculations. Add tests that would detect the substantive mathematical errors found above.

### P1 — 14. Several numerical routines accept parameter ranges for which their calculations are invalid

**Location:** `model_engine.py`.

`coupled_autonomous_clock_convergence` accepts variable \(T\) but fixes the target midpoint displacement to one. The rotor integral gives \(T/(4\pi)\), which equals one only for the benchmark duration.

`normal_line_bounds` accepts a duration parameter without using it in the resonant overlap. Its bisection also lacks a check that the requested upper endpoint brackets the target.

The logarithmic ring routine can lose the entire value of \(1-\rho\) through subtraction when the energy is large or the calibration is small. Its subsequent division by \(\theta\) can then fail. Both logarithmic-floor routines use \(-700\) as a conservative cutoff and label the resulting zero as floating-point underflow, although some smaller exponentials remain representable.

**Fix:** Enforce benchmark-only parameter restrictions or implement the general formulas. Check root brackets, compute \(1-\rho\) directly, and distinguish numerical suppression from actual underflow.

### P1 — 15. Standard results and imported targets need more precise attribution

**Location:** `main.tex`, Sections 2, 5–7 and bibliography.

The manuscript cites Bell, CHSH, detector-efficiency work, finite quantum clocks, Carathéodory and Hegerfeldt. These are relevant attributions.

The forced-oscillator coherent-state solution, coherent-state inner product, positive moment quadrature, and the complex-analytic two-constants argument for an arc would benefit from direct standard references. The finite-dimensional identity-theorem obstruction is elementary and correctly identified as such.

The visibility endpoint is labelled as input, but a precise source for its continuum derivation is missing. The Chebyshev prefactor is attributed to a named preprint without a theorem or equation locator.

I found insufficient evidence to accuse the manuscript of appropriating a published result or falsely claiming priority.

**Fix:** Add precise references or derivations, distinguish established methods from the particular constants and constructions contributed here, and identify the imported results by theorem or equation.

### P2 — 16. Exactness, notation and editorial inconsistencies

**Location:** `main.tex`, `model_results.py`, `model_engine.py`.

- Theorem 7(d) calls \(2.12308\) and \(2.15258\) “exact.” The stored results are \(2.123077296551724\) and \(2.152584758620689\). The downward-rounded headline inequalities are correct.
- The equations giving \(S_{\rm obs}=1.1466\), \(\eta_{\rm crit}=0.8483\), and \(T_{30}(2)=7.201\times10^{16}\) should use approximation signs.
- The exact clock supremum \(2/n\) requires \(n\ge2\). The theorem handles \(n=1\) correctly, but the abstract and figure caption need that qualification.
- Theorem 6 labels \(e^{iz}\) as the \(\sigma=+1\) drive factor, while Theorem 1 uses \(e^{-i\sigma z}\). The summed formulas are invariant under exchanging the two signs.
- Theorem 2(b)'s proof contains the unresolved punctuation “\(= A^2t^2\)?” The calculation itself is correct.
- The specific bump extended by zero has support \([-R,R]\). It belongs to \(C_c^\infty(\mathbb R)\), with support in that closed interval, rather than \(C_c^\infty(-R,R)\) in the strict usual meaning. Endpoint vanishing suffices for the autocorrelation argument.
- The Fourier convention using \(2\pi k\) in Section 7 should be declared explicitly alongside the earlier angular-frequency convention.
- Theorem 12(c)'s displayed estimate directly gives \(\ge0.78498\). Strictness follows from a strict cosine estimate for the nontrivial pulse and should be stated.
- `model_results.py` comments that the clock peak occurs at \(T/(2n)\). The computation correctly uses \(T/n\).
- The early-hiding docstring says 401 sampling points for the truncations. The calculation correctly uses 20,001.

**Fix:** Correct the prose, notation and comments without changing the valid benchmark calculations.

### P2 — 17. Provenance, internal material and manuscript assembly

**Location:** `main.tex`, `recognitionphysics-paper.sty`, `SHA256SUMS`, `README.md`.

The declared standard tags are not used consistently. Table 1 includes shortened `[Model input]` and `[Derived bound]` variants. The calculated single-mode example embeds externally chosen survival, hit and dark-rate assumptions. The conditional status of the Chebyshev device estimates is clearer in the body than in the abstract.

The style file references “Recognition Science,” `wubbushi.com/logo`, a brand PDF and several local font files. The brand PDF and fonts are absent from the supplied inventory. The checksum list exposes internal referee filenames. These are distribution and provenance issues.

I found no explicit Lean references, proof-assistant claims, AI-generated-text declarations or unresolved citation keys in the manuscript. No list of prohibited brand strings was supplied. Terms such as “accounts,” “pages,” “hands” and “light lines” are unconventional but substantially defined.

**Fix:** Standardize the provenance vocabulary, remove internal review dependencies, and supply the manuscript assets or a portable build configuration.

## 4. What is solid

### 4.1 Independent reconstruction of the coherent solution

For one mode suppress its index and write

\[
c_m=e^{-|\alpha|^2/2}\frac{\alpha^m}{\sqrt{m!}}.
\]

The recoil accompanying photon creation evaluates the matter character at momentum \(p_i+\sigma\kappa n\). Its phase multiplier is \(e^{-i\sigma\kappa n\cdot X_i}\). Thus the creation contribution is

\[
\sqrt m\,D c_{m-1}
=e^{-|\alpha|^2/2}\frac{mD\alpha^{m-1}}{\sqrt{m!}}.
\]

The annihilation contribution is \(\alpha\overline D\,c_m\). Both signs agree with the manuscript.

Differentiating the polynomial factor and using \(i\dot\alpha=\kappa\alpha+D\) gives the free photon energy \(\kappa m\) and exactly the above creation term.

For the Gaussian normalization,

\[
\frac{d}{dt}|\alpha|^2
=2\operatorname{Re}(-i\bar\alpha D)
=-2\operatorname{Im}(\alpha\overline D).
\]

Consequently,

\[
-\frac i2\frac{d}{dt}|\alpha|^2
=i\operatorname{Im}(\alpha\overline D).
\]

The real phase derivative must therefore supply \(\operatorname{Re}(\alpha\overline D)\). Including the longitudinal term gives precisely

\[
\dot\Phi=U_{\rm pair}+
\sum_k\operatorname{Re}(\alpha_k\overline{D_k}).
\]

The character derivative gives \(+\sum_i p_i\cdot v_i\). The ordered pair and sign sum gives the stated positive squared charge-density expression, with the self terms counted correctly.

Finally,

\[
\langle\alpha|\beta\rangle
=e^{-(\|\alpha\|^2+\|\beta\|^2)/2+\langle\alpha,\beta\rangle},
\]

so its magnitude is \(e^{-\|\alpha-\beta\|^2/2}\), and taking the bra of branch zero gives the stated sign \(+i(\Phi_0-\Phi_1)\).

**Finding:** Every sign and normalization in Theorem 1 checks. The polynomial calculation remains meaningful at \(\alpha=0\). The packet construction follows from vector-valued Plancherel and normalization of the coherent states. This establishes the finite-ray, affine-dispersion solution.

### 4.2 Radiation estimates and benchmark substitution

Four-dimensional polar coordinates give

\[
d^4u=\pi^2\kappa\,d\kappa
\]

after angular integration. Hence

\[
\int_{\mathbb R^4} e^{-\varepsilon\|u\|^2/2}\,d^4u
=\frac{4\pi^2}{\varepsilon^2},
\]

and

\[
\int_{\mathbb R^4}
\frac{e^{-\varepsilon\|u\|^2}}{\|u\|^2}\,d^4u
=\frac{\pi^2}{\varepsilon}.
\]

Both guarded moments are normalized correctly.

For each mode, \(|\alpha_k|\le Qt\sqrt{g_\ell/(2\kappa_\ell)}\). Four modes per line give

\[
\sum_k |\alpha_k|^2
\le2Q^2t^2\sum_\ell\frac{g_\ell}{\kappa_\ell}
\le\frac{8Q^2t^2}{\pi\varepsilon^2}.
\]

The energy-weighted version gives the manuscript's factor 16. Polarization orthogonality justifies the tighter drive estimate needed for the coherence proof.

At \(Q=1/128\), \(T=4\pi\), \(\varepsilon=1\), independent substitution gives

| Quantity | Recomputed bound |
|---|---:|
| Photon count | \(\pi/128=0.0245436926\) |
| Light energy | \(\pi/64=0.0490873852\) |
| Pair potential | \(1/(16384\pi)=0.0000194281\) |
| Coherence deviation | \(1/2048+\pi/64=0.0495756665\) |
| Real visibility | \(\ge0.9504243335\) |

All agree with the supplied JSON and support the weaker \(15/16\) visibility floor for the guarded model.

### 4.3 Independent reconstruction of the clock result

Put \(\theta=\pi t/T\) and \(\phi_d=2\pi d/n\). The Fourier amplitude gives

\[
|\psi_d|^2=
\frac{\sin^2(n\theta/2)}
{n^2\sin^2((\phi_d-\theta)/2)}.
\]

Multiplication by the squared reading error cancels the denominator:

\[
(\cos\phi_d-\cos\theta)^2|\psi_d|^2
=\frac{4}{n^2}\sin^2(n\theta/2)
\sin^2((\phi_d+\theta)/2).
\]

For \(n\ge2\), the roots of unity sum to zero. Therefore

\[
\sum_d\sin^2((\phi_d+\theta)/2)=\frac n2,
\]

which gives

\[
\mathrm{MSE}
=\frac2n\sin^2(n\theta/2).
\]

The maximum is attained at \(t=T/n\). For \(n=1\), the pointer is constant and the maximum error is four.

The initial energy is

\[
\frac1n\sum_{k=0}^{n-1}\frac{\pi k}{T}
=\frac{\pi(n-1)}{2T}.
\]

On the second half of the ideal motion the rotor reduces to

\[
2\cos\theta\sin\theta(2\cos^2\theta-1)
=\tfrac12\sin(4\theta),
\]

with the correct sign and period. On the first half it vanishes.

For coupled convergence the essential observation is compactness at fixed page dimension. A continuous residual that vanishes at the target readings can be bounded by

\[
\eta+M_\eta\sum_i(x_i-\cos\theta)^2.
\]

The exact free-clock estimate and Duhamel's inequality then prove uniform norm convergence over the finite time interval. Bounded observables on the fixed page space follow.

**Finding:** The clock proof is sound within its stated limiting regime. The companion's declining errors at \(n=12,24,48\) illustrate one momentum block at one intermediate time. They support that example.

### 4.4 Massive current and energy accounting

The conservation identity follows directly from

\[
(p-q)\cdot(p+q)
=E_m(p)^2-E_m(q)^2.
\]

Dividing by the sum of positive energies gives the stated current. For \(p\ne q\), the strict mass-shell inequality

\[
|E_m(p)-E_m(q)|<\|p-q\|
\]

forces equal span coefficients. At \(p=q\), normalization fixes the result. Conservation alone permits transverse additions, as the paper acknowledges.

The rescaling by \(\beta h\) is valid even at the limiting speed because the rescaled energy tends to one. Finite-dimensional continuity then establishes the large-mass limit on a fixed space.

For the transverse energy estimate, the contribution of one mode has remainder

\[
\frac{2S_k^2}{\kappa_\ell}
=\frac{g_\ell Q^2}{\kappa_\ell^2}.
\]

There are four polarization-sign combinations. The total remainder is therefore

\[
C=4Q^2\sum_\ell g_\ell/\kappa_\ell^2.
\]

I found no missing factor of two. The pair term is positive by the grouped-square representation. The clock drive is positive, and the scalar subtraction is bounded by \(m/3\) for the specified two-active-charge preparation.

Energy conservation yields

\[
\langle K_{\rm mov}+\tfrac12L+D+V\rangle_t
\le\langle H\rangle_0+P_*+C.
\]

Initially \(L\) and the expectation of \(W\) vanish, the scalar subtraction vanishes, and \(V\le C/4\). This gives the advertised electromagnetic constant \(5/(16384\pi)\).

At \(m=12,n=32,K=0.01\), the calculated bounds are

\[
H\ge-4.0000777124,\qquad
\langle K_{\rm mov}+\tfrac12L+D+V\rangle_t
<19.5100971405.
\]

The table and companion agree. These are finite-page bounds with the stipulated initialization. The upper budget itself does not imply the much smaller radiation bound \(1/16\).

### 4.5 Independent reconstruction of the resonant phase and commutator

Take \(G\ge0\), and put \(c=q\sqrt{G/2}/2\). For one sign the drive is \(D(\tau)=cS\sin\tau\), up to the conjugate convention for \(S\).

The endpoint amplitude is

\[
\alpha(2\pi)
=-icS\int_0^{2\pi}e^{iu}\sin u\,du
=\pi cS.
\]

Both signs together give

\[
\|\alpha_+-\alpha_-\|^2
=\frac{Gq^2\pi^2}{4}|S_+-S_-|^2.
\]

The overlap exponent has exactly the manuscript's additional factor \(1/2\).

For the phase, use

\[
\int_0^\tau\sin(\tau-u)\sin u\,du
=\frac{\sin\tau-\tau\cos\tau}{2}.
\]

The remaining integrals are

\[
\int_0^{2\pi}\sin^2\tau\,d\tau=\pi,\qquad
\int_0^{2\pi}\tau\sin\tau\cos\tau\,d\tau=-\frac\pi2.
\]

Thus the phase per sign is

\[
-\frac{Gq^2|S|^2}{16}\left(\pi+\frac\pi2\right)
=-\frac{3\pi}{32}Gq^2|S|^2.
\]

Both signs give \(-3\pi Gq^2|S|^2/16\). The cosine after symmetric offset averaging follows. The unchanged longitudinal coordinates make the pair term common to the two specified branches.

The calibration existence proof is valid on \(0\le G\le2\). Its endpoint comparison uses \(49\pi^2/16>8\pi\). One can also bound the derivative directly:

\[
|K'(G)|\le
q^2\left(2\pi^2+\frac{3\pi}{4}\right)
<0.000085,
\]

which is stronger than the claimed \(9/200\). The light-energy bound follows, for example, from \(\int|v_y|\,dt=2\), giving at most \(16Gq^2\le32q^2<1/16\) throughout the pulse.

For the commutator, the creation at \(t\) followed by annihilation at \(s\) gives

\[
2a(s)a(t)\cos(z_A-z_B)e^{i(t-s)}.
\]

Subtracting the reverse ordering gives imaginary part

\[
4a(s)a(t)\cos(z_A-z_B)\sin(t-s).
\]

The selected pulse values make this \(Gq^2\cos(z_A-z_B)/4\), strictly positive for \(G>0\). At the reported calibrated intensity its central value is approximately \(1.25073\times10^{-6}\), in agreement with the fixture.

**Finding:** The dynamical phase, commutator sign, factor four, aperture bound and nonnegative-intensity calibration check. This establishes a noncommuting shared oscillator with a calibrated overlap.

### 4.6 Source algebra, Bell statistics and carrier leakage

The two momentum reflections obey \(U_1^2=I\) and

\[
U_0U_1=
\begin{pmatrix}
0&-1\\1&0
\end{pmatrix}.
\]

After the first three turns the state is \(a|000\rangle-a|111\rangle\). The \(x=0\) component undergoes \(U_1^2\). The \(x=1\) component undergoes \(U_0U_1\), which sends its flow state \(|1\rangle\) to \(-|0\rangle\). This produces the desired plus sign in \(a|000\rangle+a|011\rangle\).

For the relay, the pre-CNOT reflections produce flow \(f=x\) from \(f=0\). The inverse reflections restore \(f=0\). The resulting XOR identity is correct.

For the Bell state with real overlap \(V\), the relevant correlations are

\[
\langle ZZ\rangle=1,\quad
\langle XX\rangle=V,\quad
\langle ZX\rangle=\langle XZ\rangle=0.
\]

Bob's reflection ratio produces axes

\[
\left(\frac{1-t_B^2}{1+t_B^2},
\ \pm\frac{2t_B}{1+t_B^2}\right).
\]

This gives the stated ideal score. Independent missed reports and flips give the conditional mean \((1-\eta)+\eta(1-2\delta)a\). Vanishing ideal single-wing means eliminate the mixed terms. The four-term CHSH sum leaves exactly

\[
S_{\rm obs}=2(1-\eta)^2+
\eta^2(1-2\delta)^2S.
\]

At the benchmark analyzer and noise settings this simplifies to

\[
S_{\rm obs}=0.02+
0.777924\,\frac{2(21+20V)}{29}.
\]

Independent substitution gives:

| Visibility | Observed CHSH |
|---|---:|
| \(0\) | 1.146648552 |
| \(0.91\) | 2.123077297 |
| \(15/16\) | 2.152584759 |
| \(e^{-8\pi/512^2}\) | 2.219544305 |

These agree with the fixtures. The critical-efficiency formula and the quoted calibrated value also check. The calculation counts all trials.

For the kinematics, the largest squared interval is \(16d^2-1024d^2=-1008d^2\). The boost factor \(5/4\) and the spatial offset \(48d/5\) produce the intervals \([8d,13d]\) and \([32d,37d]\), with a \(19d\) gap. Reversing the boost exchanges the intervals.

For the equal-amplitude launched state, the partial trace eliminates all off-diagonal momentum terms. The geometric-series numerator at a half tick has magnitude two. Since \(|1-z|\le2\),

\[
P_n(\ell,(j+1/2)d)\ge\frac1{n^2}.
\]

The actual even-\(n\) minimum is \(1/[n^2\cos^2(\pi/(2n))]\), consistent with the \(n=64\) fixture.

### 4.7 Optical-ring results that survive

The basic polynomial floor in Theorem 9(a) is sound under the stated polynomial and calibration assumptions. In particular,

\[
|P(1)-P(\rho)|^2
\le\sum_j |X_j|^2(1-\rho^{j+1})^2
\le(1-\rho)E.
\]

This gives the necessary interior lower bound.

The Möbius ratio in the multiplier maps the disk into the upper half-plane. The logarithm can be chosen with argument between zero and \(\pi\). Its boundary argument has the specified two values on the interiors of the complementary arcs. The two endpoints require a limiting boundary argument, which follows from boundedness of the multiplier and the assumed bound on the polynomial there. The contradiction and subsequent grid-transfer estimate work.

The result is extremely weak quantitatively at some of the chosen parameters. The fixture's basic probability floor near \(5.25\times10^{-142}\) is mathematically meaningful despite its limited experimental usefulness.

For the single mode, the eigenvalues of the stated pulse Hamiltonian are \(2,-1\). Their evolution factors over the pulse satisfy \(e^{-2i\pi/3}=-e^{i\pi/3}\). Projecting the initial hand state onto the two eigenvectors gives

\[
U|h\rangle=e^{i\pi/3}
\left(\frac13|h\rangle-\frac{2\sqrt2}{3}|m\rangle\right).
\]

The probabilities are \(1/9\) and \(8/9\). A second identical transfer gives \(64/81\). Passive normalized tagging of the sole transmitting intermediate energy component leaves its norm unchanged. The stated immunity has exactly that scope.

The assumed common classical reporting channel gives

\[
(0.90-0.01)(0.80)\frac{64}{81}
=0.5625679012.
\]

For the Chebyshev calculation, \(T_{30}(2)\) is approximately \(7.20106001348\times10^{16}\), and the direct quotient is approximately \(7.99882238\times10^{-7}\). The elementary recurrence bound gives approximately \(4.19639249\times10^{-4}\), below \(1/2000\).

If the imported discrepancy upper bounds apply on the entire required reversal menu with fixed calibration and slack, bounded emitted energy along any infinite subsequence contradicts Theorem 9(a). The rectangular-pulse conservation inequality then forces the sender control norm to diverge as well. This conditional conclusion survives the error in Theorem 9(b).

### 4.8 Analyticity, hiding and exponential tails

The finite-dimensional analyticity theorem follows immediately from the finite exponential expansion of each matrix element. The commutator extension follows entrywise.

The quantitative early-count proof uses the correct upper-half-plane sign. The damping factor is \(e^{-yA}\) for \(A\ge0\), and

\[
\|(I-e^{-yA})x\|^2\le yW.
\]

The multiplier's pole lies below the real axis. The central, complementary-boundary and large-semicircle estimates give the required strict contradiction. The final grid transfer follows from \(\|(U(s)-U(s'))x\|^2\le2W|s-s'|\).

For the hiding construction, using the cycles-per-unit Fourier convention gives

\[
\operatorname{Re}C(u)=\int f(x+u)f(x)\,dx.
\]

Disjoint translated supports imply zero real part throughout the specified early interval. The zero-energy reference and the two signs then give exactly

\[
p_+-p_-=\operatorname{Re}C,\qquad
p_\pm=\frac{1+|C|^2}{4}
\]

on that interval. Matched positive quadrature preserves normalization and the selected polynomial moments. The first moment supplies a common Lipschitz constant, so matching a finite sufficiently fine delay net is enough for uniform contrast control.

This establishes hiding at the specified port. The two global input states are orthogonal throughout the evolution. An unrestricted observer with access to the full system is not covered by the hiding theorem.

For the exponential-tail result, the difference estimate follows from

\[
|e^{-ihE}-1|\le h|E|\le \frac1{16}e^{16h|E|}.
\]

The discrete product rule gives at most \(2^n\) terms, each carrying \(16^{-n}\), with total exponential parameter expenditure \(16nh=8w\). Thus the bound \(2R^2/8^n\) is valid.

The propagation induction has the correct coefficients \(2+1=3\) and \(1+1/4=5/4\). After \(2n\) shifts its remainder becomes

\[
2^{-n}(5/4)^{2n}=(25/32)^n.
\]

Backward iteration requires only finitely many levels because each step moves back by at least half a window width.

At \(R=2,\eta=0.5\), the reported one-step choice \(n=15\) gives remainder approximately \(0.19721523\) and threshold \(1.21423394\times10^{-15}\). These agree with the supplied results.

The numerical bump truncations illustrate the separation. They are not an implementation of the exact moment-matching quadrature theorem, since their reported moments change with the cutoff.

## 5. Confidence

The probabilities refer to the claims as formulated in Section 2. For the physical identification and imported device estimates they express evidential confidence from the supplied material alone.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 99.9% | Direct reconstruction confirms the coherent solution and guarded estimates. |
| C2 | 0% | The stated cutoff quantifiers admit explicit counterexamples. A corrected existence theorem is highly credible. |
| C3 | 99.9% | Fourier identity, rotor substitution and finite-space residual argument all check. |
| C4 | 99.5% | The mass-shell algebra, transition counting and energy estimates are consistent under the stated restrictions. |
| C5 | 0% | Negative \(G\) contradicts normalization, zero coupling contradicts strict positivity, and completed-history agreement is unproved. |
| C6 | 99.9% | The abstract source algebra, noise transformation, CHSH arithmetic and interval reversal check independently. |
| C7 | 99.9% | Direct partial trace and geometric-series calculation establish the restricted result. |
| C8 | 10% | The assigned station geometry is correct, but physical access to the joint carrier-reference degree of freedom is unsupported. |
| C9 | 0% | The additional polynomial identities are demonstrably false. My confidence in the basic floor and single-mode witness separately is 99%. |
| C10 | 50% | The imported estimates are explicitly conditional and lack supporting source derivations in the supplied material. This is a neutral assessment, not numerical evidence for them. |
| C11 | 99.5% | The analytic continuation and positive-energy multiplier arguments withstand reconstruction. |
| C12 | 99% | The autocorrelation construction, finite moment matching and difference propagation are sound at the specified detector. |

**Confidence in the work as a whole: 0%.** Here the event being rated is that all principal mathematical claims are correct as submitted and that their advertised combined realization and verification package are established by the supplied material. Explicit counterexamples rule out that conjunction. This number is not an assessment of the proportion of useful mathematics in the paper.

## 6. What would change my mind

### Toward acceptance

1. A corrected statement and proof of Theorem 2 with explicit cutoff quantifiers, nonnegative cost weights and a complete continuum ray prescription.
2. A corrected phase-alignment derivation for Theorem 9(b), with tests covering odd-frequency supports.
3. A consistent nonnegative coupling convention, corrected longitudinal reversal hypothesis, and an explicit comparison of completed chart-dependent oscillator histories if that claim is retained.
4. A common realization theorem transferring the desired visibility, readout and energy margins through the page, clock and mass approximations, or a clear separation of the different device constructions throughout the abstract and summary.
5. A complete distributable source tree and independently reproducible numerical checks that match the narrowed coverage claims.
6. For the stronger physical interpretation, an explicit local receiver model, a consistent account of reference access, and a derivation of the dynamics assigned to boosted observers.

The analytical clock, energy, Bell-statistics and early-information results would support a substantially narrower manuscript without completion of the final physical program.

### Toward a more adverse assessment

My engineering assessment would fall if an independent implementation failed the clock-block calculation, the normal-line phase integral or the single-mode transfers under their corrected assumptions. It would also fall if the proposed control-reset interface required inaccessible reference operations or additional unaccounted momentum transfers even in the abstract finite model.

My assessment of the strongest mathematical components would change if a counterexample were supplied to the fixed-page residual estimate with properly ordered cutoffs, the injective-page energy form inequality, or the exponential-tail propagation theorem under its full stated hypotheses. I found no such counterexample.

## 7. Not checked

- **Execution and file integrity.** I could not execute Python, regenerate JSON, recompute file digests, or reproduce the reported test run. This requires the complete directory tree and an execution environment.
- **Typeset manuscript.** No PDF text, PDF, local font files or brand graphic was supplied. I could not verify compilation, page layout, figure clipping or agreement between a distributed PDF and `main.tex`.
- **Independent numerical integration.** I could not rerun the multidimensional midpoint quadratures or matrix exponentials. I checked their formulas, implementation structure and supplied outputs. Rigorous error certification would require independent numerical enclosures.
- **Imported continuum and device estimates.** The cited preprints establishing the target visibility and Chebyshev pulse bounds were unavailable. Their exact assumptions and applicability remain unchecked.
- **Bibliographic accuracy and priority.** All manuscript citation keys appear to resolve internally. Verifying external publication details, DOI destinations, historical priority and the precise scope of the cited results requires the cited sources.
- **Physical realization.** No apparatus design, detector calibration data, physical unit conversion, spacelike receiver-access protocol, trial records or experimentally derived coupling constants were supplied. The model calculations cannot establish laboratory Bell violation, physical microcausality or experimental resource feasibility.
- **Infinite-dimensional completion.** The supplied work does not construct the proposed autonomous self-adjoint continuum generator with the smoothing removed. Establishing that result would require separate domain, convergence and renormalization arguments.
