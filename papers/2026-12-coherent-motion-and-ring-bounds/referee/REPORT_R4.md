<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T08:10:55.761174+00:00, input_sha256=010f004a736118f67a2303bb60c4a92ed3aa211aeef5b7b171b3cacc1fbbc607 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes substantial conditional mathematics, including sharp dark-fringe inequalities, finite-Hamiltonian discrimination bounds, a scalar-flight network obstruction, and useful storage-ring transport inequalities. The principal numerical margins survive independent recalculation. The experimental exclusions depend on physical identifications that the supplied material does not independently establish. The most important problem is the extension of results about specified energy-momentum preparations to the five-row imitation model, for which those preparations and their physical energy-momentum assignments have never been constructed. The verification package is useful for regression testing, although several advertised checks are weaker than their descriptions suggest.

## 2. Claims

The theorem numbers below follow the shared theorem, lemma, and proposition numbering in `main.tex`.

| # | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| 1 | Sequential Pauli translations produce a leading kinetic coefficient \(1/3\) relative to light. | ARGUED | §1, `eq:trotter-step` | Valid at fixed momentum with the specified three operators, each assigned duration \(h\), total duration \(3h\), and a common light calibration. The microscopic operators and durations are premises. Sequential motion alone does not determine the spin operators or photon coupling. |
| 2 | A common two-observer speed cap obeys the radar minimax bound. The bare slow spin equation incurs sharp dark-fringe penalties. | PROVED | Theorem 1, Lemma 2, Theorem 3 | Radar requires the stated boost with \(r\ge1\), \(t>0\), and both endpoint inequalities. Recoil cancellation requires a finite periodic grid, the specified Hermitian Hamiltonian, real couplings, and a joint node in every spin-occupation slot. The \(11/4\) and \(4/25\) sharp bounds require \(r=2\), \(a=1/3\), finitely many labels, the bare local equations at a joint zero, and inclusive quadratic signals. Both witnesses work. The sharp bounds concern leading coefficients. |
| 3 | Carried material coordinates evade the observer comparison, while a uniformly stable common receiver with sufficiently many expanding sources forces unit speed. | PROVED | Proposition 4 | Part (a) uses positive co-transforming null coordinates and evaluates the apparatus in their invariant relative coordinates. Part (b) requires uncountably many Lorentz-related source charts, a second-countable state space, a common region family, a common \(a\in[0,1]\), asymptotic exterior decay, a positive source-specific forward weight uniform over the stated cone openings, and stability uniform over regions. The proof works. The late-front and stability assumptions are substantial. |
| 4 | Three finite-apparatus scores distinguish \(a=1\) and \(a=1/3\) without entering the elapsed exposure into the score. | PROVED | Theorems 5–6 | Requires the stated periodic Hamiltonian, \(n,K\ge0\), real \(|b|\le1\), specified preparations and readouts, and \(0\le t\le\pi/2\) for the first two tests. The last test requires the positive-free-energy compression, offset \(-1/16\), common conditions and \(0\le2t\le\pi/2\). Strict separation requires positive exposure and, for the last two tests, nonzero coupling. Mixture and error claims require the stated common mixtures and error budgets. The spectral floor separately holds for \(a\ge1/3\). |
| 5 | Cross-momentum Gram-preserving scalar flights have an exact small-probe spin-response ceiling of \(1/3\). A weaker merger permits \(1/\sqrt3\). | PROVED | Theorems 7–8 | Requires finite networks, common identity input, duration one, nonnegative edge durations, velocities of norm at most one, the scalar phase law, all joint Gram identities, four specified probes, and the specified three spin tests per probe. The characterization uses arbitrarily small error at each sufficiently small fixed \(h\). The eight-diagonal construction satisfies the weaker single-momentum requirement and has the stated merger defect. |
| 6 | Four return segments and a finite-window current meter constrain transport in an arbitrary single inertial background. | PROVED | Theorem 9(a,b), Theorem 10 | The return result requires nonnegative durations, Lorentz interval identities for each segment and the whole return, bounded return offset, and the corresponding cap or stride constraints. The meter requires the stated piecewise-smooth tube, \(C^1\) nonnegative-density flux, matching ends, zero lateral flux, nonpositive divergence, periodic bounded \(C^1\) embedding, positive longitudinal factor, and one future unit timelike frame satisfying the cap. Both inequalities follow. Theorem 9(c) needs a logical qualification discussed below. |
| 7 | The E821 recurrence and geometry exclude a universal cap \(a\le0.85\) and the specified axial strides. | IDENTIFIED | §5, E821 confrontation | The numerical contradiction follows from the adopted geometry and duration allowances. The physical step identifies recurrent intensity peaks with one transported bunch traversing the four quadrants. A synchronized multi-azimuth charge measurement establishing the ordered passage and return would test it. The reported recurrence alone does not establish those events. |
| 8 | The MLS readings exclude a universal \(1/3\) transport cap and force \(a>0.70\). | IDENTIFIED | §6, MLS confrontation | Requires the meter hypotheses, \(D\le50\) m, \(\alpha L\ge40\) m, \(T\ge30000\) light-metres, \(fQ\le550\) pA, \(f\ge6\) MHz, \(IT\le vW\), \(0<v\le3\times10^8\) m/s, and a defensible \(I\ge500\) pA. The optical transfer and initial-inventory identification carry the experimental conclusion. An independently calibrated through-current measurement over the same logged inventory window would test them. |
| 9 | Under the MLS budgets, a causal slow-plus-remainder decomposition requires a remainder exceeding \(TQ/3\), and a six-port representation requires integrated squared distance exceeding \(23/450\). | PROVED | Theorem 11 | Requires the meter budgets, future causality and \(TQ>0\). Part (a) requires two future-causal summands and one fixed slow frame. Part (b) concerns arbitrary single inertial frames. Part (c) requires the specified six-port density and signed-axis current, finite hidden labels, integrated amplitudes with \(U=\sum N\) and \(m\le\sum|\mathbf J|\), and the displayed embedding. The coefficient 18 is sharp. The integrated distance is a representation-dependent mathematical quantity. |
| 10 | Continuum propagation has the stated sharp speed, while tilted-box conservation determines a Hermitian representation and restricted preparations admit the five-row imitation. | PROVED | Theorems 12–14 and `eq:slower-counter` | The propagation theorem requires finite \(C^1\) solution families with real constant coefficients, the same pointwise Hermitian potential per pair, and uniform quantification over permitted potentials. The representation theorem requires a complex linear history space, the stipulated unit current, all tilted boxes, and surjective evaluation at every event. The five-row construction requires \(0\le a\le1\). Direct grouping further requires the joint node, three dark directions, a bright longitudinal derivative, and the specified readout. The twin formula requires nonzero density and identical copies with \(|\mathbf J|=a\rho\). These results hold within those scopes. |
| 11 | Recoil ladders, hidden-current identities, reference odds and single-donor kinematics impose the displayed algebraic restrictions. | PROVED | Theorems 15–16 | Requires the specified energy and momentum increments, index range, positive photon quantum, and the respective causality conditions. The screen test requires equal visible Gram matrices, positive scales and causal hidden terms. The plane identity requires the specified conserved \(C^1\) current, boundary conditions, moving-stationary visible density and common conversion scale. The reference test requires identical unit-rest references, opposing controls, specified total increments and common gain. The donor result requires freely chosen partners, positive-weight contacts, active unitary turns and zero transverse change. The conditional identities and existential thresholds hold. |
| 12 | The stipulated detectors, exchange records, current assignments and extending preparations are physically available and apply to the proposed rival. | ASSUMED | §§2–3, 7–9, `physical_identifications` | Many of these premises are individually acknowledged. The complete connection between the five-row histories and the later recoil and donor experiments is missing. Tests would require independent measurements of momentum increments, energy increments, reference reset, detector calibration and transfer histories on the same realization. |

## 3. Problems

### P0 — The claimed exposure of the five-row rival exceeds the construction

**Location:** `main.tex`, abstract, §7 immediately before Theorem 14, §8, §9 item 2.

The abstract describes an

> “exact five-row tag-sorted imitation rival at \(a=1/3\) that is exposed by ... recoil ladders ... moving dark planes ... velocity-independent first-partner references, or single-donor energy thresholds”

Theorem 14 actually establishes that the embedding has

> “total unit-coefficient density \(\rho=\|r\|^2\) and total spatial current \(\mathbf J=a\,r^\dagger\boldsymbol\sigma r\).”

The later theorems introduce additional preparations satisfying, among other things,

> “\(P(j+1)-P(j)=g\), and phase-clock energy step \(E(j+1)-E(j)=ag\)”

and, separately,

> “the additional total energy-momentum identification \(\Delta E=a\Delta P\).”

The five-row map supplies no such ladder, partner-control apparatus or donor dynamics.

There is a direct illustration of the gap. Feed the map normalized spin-up modes
\[
r^{(j)}=(e^{ij(z-at)},0).
\]
Every mode has the same \(\rho=1\) and \(J_z=a\). With the stipulated row-unit energy and momentum, each has \(E=1/2\) and \(P_z=a/2\), independently of \(j\). Their Fourier labels differ, but the physical momenta defined by the row rule do not advance by \(g\).

Likewise, multiplying the two-mode wave by a common shifted-mode phase preserves its density and current. The moving-plane conclusion can then reduce to \(0=0\), even under \(\Delta E=a\Delta P\).

Theorem 14(c,d) genuinely distinguishes the rival under its additional readout premises. Theorems 15–16 constrain extensions satisfying separately imposed preparation laws. A finite recoil ladder even has an explicit slow, causally admissible saturation construction.

**Fix:** Restrict the abstract and §9 to that distinction. Alternatively, construct a common extended model of the five-row states, physical energy-momentum, controls and exchange dynamics, and demonstrate the requisite nonzero increments and incompatibilities.

### P0 — The coherent-route assertion has an incorrect literal disjunction

**Location:** `main.tex`, Theorem 9(c).

The theorem allows route support of

> “(a) or (b)”

and concludes that the integral vanishes if the circuit

> “violates \(\eqref{eq:ring-cap}\) or \(\eqref{eq:ring-strides}\)”.

These alternatives must correspond to each other. A route satisfying the speed-cap hypothesis need not satisfy the stride hypothesis.

For example, take a square in the laboratory background with four durations \(t_i=\tau_i=1\), four chord lengths \(d_i=m_i=0.8\), and zero return offset. The cap \(a=0.8\) holds exactly. The cap inequality holds with equality. But with \(h_i=0.01\), the stride bound would require
\[
3.2\le 2.4+0.128=2.528,
\]
which fails. A single nonzero cap-supported route obeys all its applicable support requirements despite that violation of the other bound.

The proof is valid under the natural corresponding-hypothesis reading.

**Fix:** State two separate implications. For mixed route classes, require violation of the applicable bound for every contributing route. The E821 numerical application already violates both tested bounds, so its stated numerical exclusion survives this correction.

### P1 — The sharp dark-fringe fraction must be explicitly confined to leading order

**Location:** `main.tex`, abstract, Table 1, §2.

The abstract says the experiment

> “forces at least \(4/25=16\%\) ... of the bright reference response into one of three dark settings”.

The theorem defines its signal from first derivatives. Its subsequent compactness argument supplies a different finite-displacement exclusion with leakage allowances. It does not extend the exact \(4/25\) fraction to finite displacements.

This matters even for arbitrarily small displacement on a fixed free grid. Consider the following second-observer initial spinor, up to normalization,
\[
\psi(0,\mathbf x)=
\begin{pmatrix}
3\sin z+\cos x-\cos z\\
\sin x+i\sin y
\end{pmatrix}.
\]
All its momenta have norm one and belong to the supplied grids. Choose \(a=1/3,\ b=0\). Its node derivatives are precisely the sharp individual-setting witness.

Free evolution gives, on the longitudinal axis, the upper amplitude
\[
3\sin(z-t/3)-2\sin(t/3)+\cos(t/3)-\cos(z-t/3).
\]
The lower amplitude there vanishes. At the boosted moving and reference settings scaled by \(u\), the respective amplitudes are
\[
M=u+\frac7{72}u^2+O(u^3),\qquad
B=\frac52u+\frac{15}{32}u^2+O(u^3).
\]
Both transverse intensities are \(u^2+O(u^4)\). Hence for sufficiently small positive \(u\),
\[
\frac{\max(S_{\rm mov},S_x,S_y)}{S_{\rm ref}}
=\frac4{25}\left(1-\frac{13}{72}u+O(u^2)\right)
<\frac4{25}
\]
when the \(S\)'s here denote actual finite intensities.

The theorem itself remains correct.

**Fix:** Insert “of the leading quadratic bright response” in the abstract and summary. State the finite-displacement result separately.

### P1 — Two summary-table statements omit decisive quantifiers

**Location:** `main.tex`, Table 1.

The network row says

> “4-probe small-\(h\) error \(\to0\iff |a|\le1/3\)”.

The theorem says

> “arbitrarily small at every small \(h>0\)”.

The former admits a false reading. The identity network, with waiting channels, has error bounded by \(\sin^2(ah)\to0\) as \(h\to0\) for every fixed \(a\). The theorem's stronger fixed-\(h\) approximation statement avoids this counterexample.

The representation row says

> “Open prep \(\Rightarrow\) unique Hermitian \(V\)”.

Openness alone does not give that result. The locally open space \(\psi_b=e^tb\) would require \(V=iI\), which is not Hermitian. It fails the box-conservation premise.

**Fix:** Write the network claim as \(\inf_{\mathcal N}\max P_{\rm wrong}=0\) for every sufficiently small fixed \(h\). Include complex linearity, the stipulated current and box conservation in the representation summary.

### P1 — The experimental identification remains unverified

**Location:** `main.tex`, §§5–6 and §9, `model/fixtures.json`.

The text appropriately admits that E821 lacks four tagged individual crossings and that the MLS comparison lacks the exact integration window, loss budget and uncertainties for the relevant run. Its sensitivity allowances are explicitly post hoc.

Two further distinctions deserve emphasis.

- E821 requires a causal transport connection between the successive quadrant events. Periodic intensity at a monitor does not independently prove that connection.
- MLS requires the low-current optical calibration to remain proportional to actual signed through-current. The reported high-current transformer calibration and low-current optical electron counting do not, by themselves, establish that proportionality in the alternative transport model being tested.

The arithmetic gives meaningful conditional exclusions. There is no supplied raw experimental basis for assigning those exclusions a statistical confidence level.

**Fix:** Preserve the qualifications whenever quoting the exclusions. Supply the actual synchronized transport records, simultaneous inventory and measurement window, independent low-current calibration, and uncertainty propagation.

### P1 — “Clock-free” has a narrower operational meaning than some prose suggests

**Location:** `main.tex`, abstract and §3 opening.

The manuscript says

> “\(a\) is directly measurable without supplying any elapsed time \(t\) as an input.”

The proved tests separate two specified candidate values over restricted exposure intervals. They do not establish general identification of an arbitrary continuous coefficient from unknown mixtures, unknown coupling and unknown exposure.

The last two tests give identical zero transition scores when \(b=0\). The four-count experiment requires a controlled exposure ratio. All three require preparation and error assumptions that are additional to the Hamiltonian.

**Fix:** Describe these as binary discriminators using an internal photon-energy reference. State the nonzero-coupling requirement and exposure restrictions in the abstract summary.

### P1 — The compression regression test does not construct the claimed counterexample

**Location:** `tests/test_adversarial.py`, solver invariant 11.

The code assigns four proposed matrix elements, then never uses them. Its effective test is

```python
cubic_coeff = abs(2.0 + 1j * math.sqrt(b_large + 2) / 4.0)
assert cubic_coeff > 72.0
```

This verifies a numerical inequality about a supplied expression. It does not construct a parity-preserving compression, verify free-energy degeneracy, establish that the compressed matrix elements have the advertised values, or compute the cubic transition from a compressed Hamiltonian.

The restriction to photon-number-preserving compressions in the current proof is mathematically sensible. The test does not independently verify the reason given for that restriction.

**Fix:** Construct an admissible finite example, check its projection and commutation properties, compute the compressed matrix and evaluate the cubic element directly.

### P1 — Several numerical checks are circular or materially weaker than advertised

**Location:** `model/engine.py`, `model/TESTS.txt`, `README.md`.

Examples include the following.

- `recoil_passing_partners_transfer()` obtains the curvature and moving-plane coefficients by setting both to \(1-a^2\). It never computes three independent values of \(D(j)\) or evaluates a moving-plane current integral.
- The twin calculation uses the aggregate current identity directly. It never independently sums cross-copy determinants.
- The network numerical test constructs the three-stage response only at \(a=1/3\) and the three nonzero axes. The test inventory describes the whole interval and all twelve settings.
- In the recoil and four-count benchmarks, \(K=1\) implies that the charge momentum representatives already fit within the smaller grid. The two grid sizes therefore yield identical sector matrices for these preparations. Agreement is a weak test of periodic wrapping.
- Several checks grouped under “Exact rational & algebraic checks” in the README use floating-point witnesses and tolerances.

These limitations do not refute the corresponding analytical proofs.

**Fix:** Compute the independent sides of the identities, test nontrivial projected spectra and wrapping transitions, exercise negative couplings and additional cutoffs, and distinguish exact rational verification from floating-point witness checks.

### P1 — The consistency checker and reproduction claims need narrower descriptions

**Location:** `check_paper.py`, `reproduce.py`, `README.md`.

The checker largely searches for expected text fragments while separately asserting expected fixture constants. It does not derive a general comparison between the displayed expressions and the engine.

For example, a theorem whose optional heading is removed entirely is omitted by the header regex. The minimum count of twelve headings can still pass. The table-tag claim is not comprehensively checked. Numerical assertions for several analytically derived quantities are effectively fixed reference values.

The exact SHA-256 comparison also includes unrounded floating-point diagnostics. The broad Python-version requirement does not establish bitwise equality across all supported platforms and mathematical libraries.

**Fix:** Separate a reference-environment hash test from portable numerical tolerance tests. Check every theorem environment, including absent optional headings, and compare structured manuscript values with regenerated data where practicable.

### P1 — The inventory of physical premises is incomplete as an operational specification

**Location:** `main.tex`, §§1, 7–9, `model/engine.py::physical_identifications`.

The ten listed assumptions are present and substantially improve transparency. They omit several independent connections needed for the broader interpretation, including the mapping from Fourier momentum to row momentum, extension of the contact law to the proposed experimental preparations, preparation of independent identical clouds, and the relation between charge transport and the particular spinor current when transferring ring exclusions to spin dynamics.

The text does discuss some of these limitations elsewhere. The description of the inventory as complete is too strong.

**Fix:** Add the missing bridge assumptions or describe the inventory as a selected list.

### P1 — The supplied package does not contain all advertised release assets

**Location:** `README.md`, `MANIFEST.txt`, `recognitionphysics-paper.sty`, `main.tex` reproduction section.

The README lists four complete referee reports and `SHA256SUMS`. The supplied manifest lists neither those reports nor that checksum file. The style file requires local font files and `brand/recognition-physics-mark.pdf`, which were also absent from the supplied sources.

The manuscript's reproduction section asserts that the complete reports are archived. That assertion cannot be confirmed from this package.

**Fix:** Supply the advertised assets and a matching manifest, or distinguish the numerical verification distribution from the complete typesetting and archival distribution.

### P2 — Minor notation, attribution and presentation issues

**Location:** `main.tex`, `recognitionphysics-paper.sty`.

- Theorem 11(b) says “integrating the first bound” when the displayed low-boost argument uses the second pointwise inequality.
- In the meter proof, explicitly require the cut jump \(\Delta g\) to be constant when writing its contribution as \(\Delta g\,W\). All weights actually used satisfy that condition.
- In the contact-statistics paragraph, \(C/(C+1)\) is the probability that the reference's first participation is a crossing. The probability that the very first global event is a crossing is \(C/(R+S+C)\). Name the event unambiguously.
- If negative kinetic coefficients are allowed, relativistic characteristic speed requires \(|a|=1\). The positive convention should be stated when asserting \(a=1\).
- The style comment “Official Recognition Science loop in cyan, from wubbushi.com/logo” is a leftover branding and production note. No supplied rule establishes that any particular brand string is forbidden.
- The manuscript uses the same letter \(g\) for a dimensionless transverse coupling in §3 and a photon momentum quantum in §8. Their definitions are separate, but different symbols would prevent accidental identification.

I found no visible Lean or proof-assistant references, unresolved citation keys, or explicit AI-model references in the scientific manuscript. Trotter and Friedrichs are credited for the principal standard analytical results. The elementary matrix and inequality arguments are recognizable standard mathematics. I found no demonstrable misattribution from the supplied texts.

## 4. What is solid

### 4.1 Independent derivation of the dark-fringe constants

Write \(t_s,x_s,y_s,z_s\) for the derivatives of one spin component. At the joint zero,
\[
t_0=-\frac{z_0+x_1-iy_1}{3},\qquad
t_1=\frac{z_1-x_0-iy_0}{3}.
\]

Define
\[
B_s=\frac34t_s+\frac54z_s,\qquad
M_s=\frac32t_s+\frac76z_s.
\]

For the upper component,
\[
\frac32M_0-B_0
=\frac32t_0+\frac12z_0
=-\frac12x_1+\frac i2y_1.
\]
Consequently,
\[
B_0=\frac32M_0+\frac12x_1-\frac i2y_1.
\]

For the lower component,
\[
\frac9{10}M_1-B_1
=\frac35t_1-\frac15z_1
=-\frac15x_0-\frac i5y_0.
\]
Thus
\[
B_1=\frac9{10}M_1+\frac15x_0+\frac i5y_0.
\]

The squared coefficient norms are
\[
\frac94+\frac14+\frac14=\frac{11}{4},
\qquad
\frac{81}{100}+\frac1{25}+\frac1{25}
=\frac{89}{100}.
\]
Componentwise Cauchy–Schwarz and summation give the claimed sharp sum inequality.

For the individual-setting result, the operator norms of the three coefficient matrices are \(3/2,1/2,1/2\). Therefore
\[
\|B\|\le\frac52
\max(\|M\|,\|X\|,\|Y\|),
\]
and squaring gives \(4/25\).

The sum witness gives \(M_0=3,\ B_0=11/2\), hence
\[
\frac{121/4}{9+1+1}=\frac{11}{4}.
\]
The individual witness gives \(M_0=1,\ B_0=5/2\), hence
\[
\frac1{25/4}=\frac4{25}.
\]

**Every sign, factor and sharpness step checks.** The exact node cancellation also holds because the finite periodic shift is a permutation for each fixed occupation transition. The interaction disappears from the summed first derivative before any probability is taken.

At \(a=1\), \(z'-t'=(z-t)/2\). Doubling both free preparation momenta restores their original phases exactly. This establishes the claimed free matching.

### 4.2 Independent derivation of the finite-Hamiltonian margins

For three free arms, the relevant phase differences give
\[
P_0=\frac{1+\sin((1-a)t)}3,\quad
Q_0=\frac{1+\sin2t}3,\quad
R_0=\frac{1-\cos2t}3.
\]

The positive sine signs follow directly from expanding \(|f_X+if_Y|^2\) and \(|f_X+if_Z|^2\). The denominator six includes both the three-arm preparation normalization and the two-arm projection normalization.

The interaction has no direct link between the three spin-up arms. The stated column bound \(1/16\) gives a second-order matrix-element remainder at most \(t^2/512\). Summing three initial amplitudes introduces \(3t^2/512\) per evolved arm.

If the error of a two-arm amplitude is at most \(6t^2/512\), its free magnitude is at most two. The probability error is bounded by
\[
\frac{4(6t^2/512)+(6t^2/512)^2}{6}
\le\frac{5t^2}{512}\le\frac t{64}
\]
on the stated interval.

The final rational coefficients are
\[
\frac1{64}-\frac{5/12-1/32}{13}
=-\frac{35}{2496}<-\frac1{80},
\]
and
\[
\frac5{36}-\frac1{64}
-\frac{4/3+1/32}{13}
=\frac{137}{7488}>\frac1{80}.
\]
The error amplification is \(1+2/13=15/13\), making \(t/100\) sufficient.

For the recoil test the final free energies are \(1\) and \(1-2a\). The signed gaps are consequently \(a-1\) and \(3a-1\), exactly as stated. First-order evolution gives
\[
-i\frac b{256}e^{-itE_f}
\int_0^t e^{-i(E_i-E_f)s}\,ds.
\]
The sign of \(b\) belongs in the complex amplitude. Its absolute value enters the probability bound.

With the number-preserving compression requirement, the third-order estimate is
\[
\frac{t^3}{6}(2g)(6g)(6g)=12g^3t^3
\le\frac{gt^3}{384}.
\]
The second-order transition vanishes by photon parity.

Subtracting the squared amplitude bounds gives
\[
\begin{aligned}
&(t-t^3/384)^2-(t-5t^3/1152)^2\\
&\qquad=\frac{t^4}{576}(2-t^2/144),
\end{aligned}
\]
which exceeds \(t^4/1200\) throughout the positive exposure range.

For the strict-positive branch, the Gershgorin lower estimate is
\[
N+\frac1{48}-\frac{N+2}{128}
=\frac{127}{128}N+\frac1{192}.
\]
The minimum is \(1/192\).

Finally,
\[
4S_d(t)^2-S_d(2t)^2=d^2S_d(t)^4
\]
follows from the double-angle identity. The probability error contributes \(20/180=1/9\) per deficit, giving \(11/90\) after combining them. The two resulting dimensionless bounds are approximately \(-0.09281\) and \(+0.04013\). Both clear \(1/30\) in the required directions. Multiplication by \(15/34\) gives \(1/68\), and the score's coefficient norm \(11/2\) gives the error denominator \(374\).

**The signs, normalizations, gap factors and conservative margins hold.**

### 4.3 Independent check of the network obstruction

The equal-probe weighted telescoping sum gives a total duration-weighted squared norm of two for each probe. The remaining-time-weighted difference estimate gives
\[
X_j^2\le2\sqrt2\,hX_j+2h^2,
\]
whose positive root is \((\sqrt2+2)h\). Thus \(X_j^2<12h^2\).

For the first-order Pauli trace, a row \(r\) satisfies
\[
\sum_j(r\sigma_jr^\dagger)^2=\|r\|^4.
\]
The velocity norm bound therefore permits at most \(2h\) in the summed first-order traces. The two remainder estimates add at most
\[
(\sqrt{72}+3)h^2<15h^2.
\]

The crucial rotation is correctly placed on the right,
\[
\widehat A_j=F_je^{ix\sigma_j}.
\]
Its scalar-part approximation error is preserved under conjugation from the experimentally undone block. Cyclicity now yields
\[
\operatorname{tr}(\sigma_jF_0^\dagger\widehat A_j)
=\cos x\,\operatorname{tr}(\sigma_jF_0^\dagger F_j)
+i\sin x\,\operatorname{tr}(F_0^\dagger F_j).
\]
This identity does not require \(F_0\) to commute with \(\sigma_j\).

The Frobenius estimate gives \(4\sqrt2\,\delta<10\delta\) per axis. Summation produces the stated finite inequality. At \(h=0.1\), \(a=1\), \(\delta=1/160\),
\[
0.53910045>0.5375.
\]
Consequently one setting exceeds
\[
\frac{(1/160)^2}{3}=\frac1{76800}.
\]

Taking approximation error \(\delta=h^2\) and dividing by \(h\) yields \(6|a|\le2\). The three-stage construction attains every coefficient in that interval on the specified probes.

The eight-diagonal example also works. Its rank-one corner operators can be factored into scalar channels with fixed output directions. The launch Gram sum telescopes to the identity. The merger cross term is \(-i\sin(h/\sqrt3)\), giving the positive intensity difference \(2\sin(h/\sqrt3)\) for the stated relative input phase.

**The mathematical network obstruction and its counterexample are sound.** They concern the specified vertex conservation rule and probe family.

### 4.4 Independent recalculation of the storage-ring bounds

For one segment, interval invariance and the cap give
\[
t_i^2\ge d_i^2+(1-a^2)\tau_i^2.
\]
The exact tangent remainder is
\[
d_i^2+(1-a^2)\tau_i^2-
[ad_i+(1-a^2)\tau_i]^2
=(1-a^2)(d_i-a\tau_i)^2.
\]
The sign is nonnegative. The return identity gives \(\sum\tau_i\ge T-\varepsilon\). Summation therefore produces
\[
aD\le a^2T+(1-a^2)\varepsilon.
\]

At \(a=17/20\), the conservative E821 numbers give
\[
aD=0.85(39.2)=33.32,
\]
\[
a^2T+(1-a^2)\varepsilon
=0.7225(46)+0.2775(0.1)=33.26275.
\]
The contradiction margin is \(0.05725\) m. Any smaller cap implies the tested \(0.85\) cap, so the small quadratic root creates no escape.

The stride expansion has coefficients \(2/75,\ 8/3,\ 2/3\), all positive. The resulting numerical upper bound is
\[
\frac35(46)+\frac{16}{15}(0.1)+\frac{16}{5}(3.2)
=\frac{2846}{75}<39.2.
\]

For the meter inequality, the three weight arguments give
\[
\int K^s\ge L(W-Q),\quad
\int \rho\le TQ,\quad
\left|\int\mathbf J\right|\le2DQ.
\]
The future-causal current permits the integrated estimate
\[
\int U\ge\int\rho-2DQ.
\]
Combining the pointwise tangent bound with these inequalities yields the stated meter theorem, including the \(W-Q\) endpoint correction.

For positive \(a\), the adopted allowances give
\[
I\le27500\left[
\frac1{30000}+\frac a{40}+
\frac{1-a^2}{12000a}
\right]\ {\rm pA}.
\]
At \(a=1/3\), this is
\[
27500\left(\frac1{30000}+\frac1{120}
+\frac1{4500}\right)
=\frac{8503}{36}\ {\rm pA}
\approx236.1944\ {\rm pA}.
\]
The looser \(240.625\) pA bound is also valid. At \(a=0.70\), the formula gives approximately \(483.836\) pA. The monotonicity of the underlying cap hypothesis excludes all slower caps when \(I\ge500\) pA.

**The analytical inequalities, conversions and displayed exclusion thresholds check.** Their empirical premises remain separate issues.

### 4.5 Hidden-sector and six-port bounds

The incoherent argument correctly uses the Euclidean integral triangle inequality followed by the reverse Lorentz inequality. Its critical endpoint comparison is
\[
\left(\frac{47}{120}\right)^2
=0.15340277\ldots
>
\frac4{81}+\frac89\left(\frac{101}{300}\right)^2
=0.15013333\ldots.
\]
The strict contradiction survives the quoted precision.

For the mean-speed proof, the low-boost case has a positive endpoint margin
\[
\frac{11}{25}\frac{299}{300}
-\frac{79}{50}\frac{11}{40}
=0.00403333\ldots>0.
\]
In the high-boost case,
\[
1.01(S-TQ/300)>S
\]
follows from \(S\ge29TQ/40\). Both branches establish the required strict inequality.

For the six-port theorem,
\[
(3-w)(6+2w+w^2)=18+w^2(1-w)
\]
has the correct sign on the required domain. The weighted quadratic inequality and Pauli embedding yield
\[
7|\mathbf J(f)|\le3N(f)+18N(f-g).
\]
The saturation witness has one port of squared magnitude \(81/49\), four of squared magnitude \(18/49\), and one zero port. Hence \(N(f)=153/49\), \(|\mathbf J(f)|=81/49\), and \(N(f-g)=6/49\).

The projection \(CC^\dagger/3\) is correct because \(C^\dagger C=3I\). Integrating gives
\[
\frac{7(14/25)-3}{18}=\frac{23}{450}.
\]

The coefficient 18 is sharp in the stated local inequality. No sharpness of the final empirical distance floor follows from that fact.

### 4.6 Continuum and exchange results

The following additional checks succeeded.

- Hermitian mixing cancels from the density divergence. The cutoff proof works on the centered slab and requires no independent regularity of \(V\) beyond the existence of the specified \(C^1\) solution pairs. The converse correctly uses uniform quantification over potentials.
- The tilted transformation gives \(\partial_{y_0}=\partial_t+(5/3)\sum_j\partial_{x_j}\) and \(\partial_{y_j}=-(4/3)\partial_{x_j}\). The extra density derivatives cancel exactly. The constant Jacobian does not affect the zero-flux equivalence.
- Polarization gives \(F(\varphi)^\dagger R(\psi)=R(\varphi)^\dagger F(\psi)\). Surjectivity of \(F\) then gives \(\ker F\subseteq\ker R\), proving existence and uniqueness of the pointwise Hermitian map. The slower single-mode example has the correct residual sign \(V=(a-1)k\sigma_z\).
- The five-row embedding preserves density because \(a+2c^2=1\). The direct grouping limit follows from \((1-a)U_z=(1+a)D_{-,z}\). The twin ratio is \((1-a^2)/2=4/9\) at the slow coefficient.
- The ladder curvature follows from the quadratic coefficient \((a^2-1)g^2\). The starting-point causality assumption is essential to the bounded-starting-energy conclusion.
- In the screen test, the hidden momentum balance with visible ratio \(a\) gives \((1-a^2)g=r-au+av-s\le(1-a)u+(1+a)v\). The supplied \(17/15\) witness saturates the inequality.
- Integration by parts in the moving box gives \(V=P-aE-T\) with the stated transverse boundary condition. The additional total energy step is used in exactly the place claimed.
- The odds difference is \(H-L=2g(a\gamma-h_z)\). At the specified boost, the two ratios to the laboratory difference are \(1/2\) and \(-1\), respectively. The five-reading background coefficients sum to zero and their absolute values sum to 22.
- The single-donor necessity follows from \(p-ag=|p-g|>0\). The active-contact determinant identity excludes a nonzero null change in one contact. The two explicitly prepared partner rows achieve the forward case in two contacts, while an independent backward final row needs one.

### 4.7 Manuscript and companion consistency

I found no substantive mismatch among the printed principal numerical values, the supplied fixtures, and the corresponding visible engine formulas.

| Quantity | Manuscript | Fixture | Finding |
|---|---:|---:|---|
| Three-arm \(S(1)\) | \(-0.059645\) | \(-0.05964487\) | Correct rounding |
| Three-arm \(S(1/3)\) | \(+0.146460\) | \(+0.14645981\) | Correct rounding |
| Four-count \(F_4(1)\) | \(-5.827\times10^{-7}\) | \(-5.82728687\times10^{-7}\) | Correct rounding |
| Four-count \(F_4(1/3)\) | \(+8.614\times10^{-7}\) | \(+8.61357455\times10^{-7}\) | Correct rounding |
| Computed Gershgorin floor | \(0.013021\) | \(0.01302083\) | Correct rounding |
| Maximum step-doubling difference | \(1.25\times10^{-15}\) | \(1.24796598\times10^{-15}\) | Correct rounding |
| E821 threshold | \(0.851472\) | \(0.851472\) | Agrees |
| MLS formula bound | \(236.19\) pA | \(236.194\) pA | Agrees |
| MLS threshold | \(0.7237\) | \(0.723746\) | Agrees |
| Six-port fraction | \(23/450\) | \(23/450\) | Exact agreement |

The sparse Hamiltonian code implements the single occupation ladder factors, centered momentum wrapping, and the correct opposite imaginary entries of \(\sigma_y\). The displayed numerical agreement is a static comparison with the supplied fixture values. Independent execution was unavailable.

## 5. Confidence

These are subjective probabilities for the stated claims within their specified scopes. The experimental probabilities concern the adequacy of the physical identifications, rather than the arithmetic conditional on them.

| Claim | Probability | Reason |
|---|---:|---|
| 1. Sequential kinetic coefficient | 99.9% | Direct first-order expansion with explicit cycle duration. |
| 2. Radar and quadratic dark-fringe results | 99.8% | Independent derivations and both exact saturation witnesses agree. |
| 3. Carried-frame and common-receiver propositions | 98% | The invariant products and countability contradiction work under the strong uniform hypotheses. |
| 4. Three finite-Hamiltonian discriminators | 99% | Independent checks of perturbative bounds, signed gaps, spectral floor and score coefficients. |
| 5. Scalar-flight characterization and counterexample | 99% | The duration budgets, trace orientation, limiting argument and construction check. |
| 6. Return and meter inequalities | 99.5% | Direct rederivation confirms both inequalities, excluding the ambiguous coherent-route extension. |
| 7. E821 physical exclusion | 80% | The numerical margin is established, with an unverified transport interpretation of the recurrence. |
| 8. MLS physical exclusion | 55% | The conditional numerical separation is large, but calibration transfer and the actual metering interval remain unverified. |
| 9. Conditional hidden-sector bounds | 98% | The Lorentz estimates, endpoint inequalities and local sharpness witness agree. |
| 10. Continuum representation and five-row results | 99% | The polarization argument, counterexample and explicit embeddings are independently checkable. |
| 11. Conditional ladder, reference and donor results | 98% | The algebra and existential constructions work under their respective premises. |
| 12. Physical realization and applicability of the combined tests to the rival | 15% | The supplied material does not construct a common dynamics or establish the required energy-momentum and instrument identifications. |

**Confidence in the work as a whole: 92%.**

By this I mean the probability that the central conditional mathematical results survive detailed independent review after the scope corrections identified above. This number does not represent confidence that the proposed microscopic model describes nature, that either storage-ring confrontation independently establishes the physical kinetic coefficient, or that the complete software package has passed execution.

## 6. What would change my mind

### Toward a stronger verdict

- A precise correction of Theorem 9(c), the network summary quantifiers and the leading-order dark-fringe language.
- A construction connecting the five-row histories to physical momentum increments, energy differences, reference controls and allowed donor histories, or an explicit restriction of those later results to independent conditional extensions.
- Experimental records establishing the relevant ordered E821 transport events and an MLS comparison with simultaneous inventory, through-current, timing, loss and calibration information.
- Independent numerical reproduction in a specified environment, including a genuine compressed-Hamiltonian counterexample, direct determinant sums, nontrivial periodic wrapping and independent evaluation of the moving-plane identity.
- A complete distribution containing its advertised typesetting and archival assets.

### Toward rejection

- An admissible cross-momentum Gram-preserving scalar-flight network exceeding the proved ceiling under the actual fixed-\(h\) approximation quantifiers.
- A finite periodic Hamiltonian satisfying the stated normalization and cutoff conditions that reverses either signed recoil inequality.
- A causal meter current satisfying every stated geometric, divergence and calibration hypothesis while violating the meter inequality.
- A verified index, normalization or compression error in the Hamiltonian that changes the analytical estimates.
- Evidence that the experimental values or calibration relationships have been materially misrepresented.
- Continued presentation of the separate conditional tests as established exclusions of a single physical rival without the missing connections.

## 7. Not checked

I read all twelve supplied source blocks, including the manifest, manuscript, style file, engine, fixtures, test inventory, checker, adversarial tests, reproduction driver, README, dependency statement, license and revision log. The revision log's descriptions of previous judgments were not used as evidence for mathematical correctness.

The following could not be independently verified from the supplied room.

- **Actual execution.** I could not run the engine, regenerate the fixture file, execute the mutation tests, inspect runtime diagnostics or confirm the advertised hashes. This would require an execution environment and the original files.
- **Experimental sources.** The cited E821, MLS, Bertozzi and calibration publications were not supplied. Their numerical quotations, page references, measurement interpretations and underlying uncertainties require the original publications and relevant records.
- **Bibliographic accuracy and priority.** Internal citation keys appear consistent. DOI resolution, exact bibliographic metadata, the contents of the cited exchange preprint and broader novelty claims require access to the referenced literature.
- **Typesetting.** No extracted PDF, compiled document, bundled fonts or logo asset was supplied. Compilation, figure rendering, pagination and claims about overfull boxes remain unchecked.
- **Archival completeness.** The named prior reports and separate checksum distribution were unavailable. Their existence, contents and verbatim status cannot be verified.
- **Physical implementation.** The material supplies no independent experimental realization of the Fourier-phase detector, affine binary instrument, resettable exchange reference, duplicate-cloud preparation or common extension of the five-row model to all proposed transfer experiments. Establishing those claims requires additional dynamics and observational evidence.
