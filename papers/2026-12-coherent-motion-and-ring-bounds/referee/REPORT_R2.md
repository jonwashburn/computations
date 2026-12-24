<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:43:28.586637+00:00, input_sha256=38f4621cb5f70847839ef7ad98dc75d0afec902fa8d59a9e02eab12eeaa32e4c -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes several useful conditional mathematical results, particularly the storage-ring inequalities, the continuum representation theorem, and the distinction between spin response and physical transport speed. The proposed scalar-flight ceiling and clock discriminators also appear substantially correct, although their printed proofs contain errors. The most serious problem is the false calibration-transfer assertion in Theorem 14(c), which purports to remove an important ambiguity in the interpretation of the proposed measurements. The advertised sharp dark-fringe bound is also incorrect, and the verification package explicitly certifies that incorrect sharpness claim. The experimental exclusions remain conditional on physical identifications and sensitivity allowances that cannot be independently established from the supplied material.

## 2. Claims

I read all ten listed source files and the supplied manifest. The classifications below distinguish complete proofs from proposed proofs that fail as written. I use ARGUED for the latter when the underlying conclusion remains supportable.

| No. | Central claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | Sequential Pauli transport gives leading kinetic coefficient \(1/3\). Two radar observers with a common speed cap require \(a\ge(r-1)/(r+1)\). | ARGUED / PROVED | `main.tex`, §§1–2, Theorem 1 | The leading generator follows for the intended spin-conditioned translation operators. Those operators are insufficiently specified in the introduction. The radar theorem is complete and sharp for \(r\ge1,\ t>0,\ |z|\le at,\ |z'|\le at'\), with the displayed boost. |
| C2 | The finite-lattice node cancels recoil to first order. At \(a=1/3,r=2\), a bare second-observer law incurs a dark response with allegedly sharp minimum \(4/33\). | PROVED / ARGUED | §2, Lemma 2, Theorem 3, Proposition 4 | The cancellation and \(11/4\) sum inequality are correct for the specified finite Hamiltonian, joint node, finite labels and local slope equations. The claimed sharp individual-setting share is false. The material-frame escape is exact. The common-receiver result requires the strong uniform late-region stability hypothesis stated there. |
| C3 | The three-arm interference score separates \(a=1\) and \(a=1/3\) with margin \(t/80\). | PROVED | §3, Theorem 5 | Correct for integer \(n,K\ge0\), the stated axial spin-up preparation and projections, real \(|b|\le1\), and \(0\le t\le\pi/2\). The stated common finite mixtures and error tolerance follow. |
| C4 | Recoil populations and a positive-spectrum four-count score separate the two rates without a supplied elapsed time. | ARGUED / ASSUMED | §3, Theorem 6 | The probability bounds survive correction of the amplitude proof. The spectral floor is proved for the stated positive branch, offset \(-1/16\), \(a\ge1/3\), and \(|b|\le1\). The four-count response needs a specified measurement rule, matched preparations and controlled duration ratio. The physical contact realization is insufficiently derived. |
| C5 | Finite scalar-flight networks satisfying joint Gram conservation have exact small-probe ceiling \(|a|\le1/3\), with the stated finite error floor. Removing cross-momentum conservation permits \(1/\sqrt3\). | ARGUED / PROVED | §4, Theorems 7–8 | Theorem 7 contains a false matrix identity, but a short correction repairs the conclusion under its displayed finite-network hypotheses. The eight-diagonal construction and merger excess are correct. The equivalence concerns the specified probes and readouts. |
| C6 | Complete-turn chord sums exclude slow single-frame transport and sufficiently short ordered axial strides. | PROVED | §5, Theorem 9 | Correct given four nonnegative laboratory and background durations, nonnegative distances, the quadrant and complete-turn Lorentz interval identities, return tolerance, and the stipulated cap or stride inequalities. The coherent extension requires the stated routewise support factorization. |
| C7 | A current meter bounds transport in any one inertial frame, with additional incoherent and six-port distance floors under the MLS budgets. | PROVED | §6, Theorems 10–11 | Correct with the stated regularity, positivity, boundary, loss, geometry, causal-current and common-frame assumptions. The six-port consequence uses the equal-split embedding and the identification of its densities and currents with the boosted physical current. The distance interpretation needs clarification. |
| C8 | The E821 and MLS observations actually instantiate the mathematical transport bounds. | IDENTIFIED | §§5–6, §9, `physical_identifications` | The reported central values support these comparisons conditional on the stated assumptions. The sources for the experimental measurements are absent. The MLS integration window and calibration transfer are especially consequential. Independent tagged circulation or contemporaneous calibrated current and inventory measurements would test the identifications. |
| C9 | Coupled spinors have the stated sharp uniform propagation cone. Tilted-box conservation forces a unique unit-speed Hermitian representation under local openness. | PROVED | §7, Theorems 12–13 | Correct for finite \(C^1\) spinor families, constant real speeds, common pointwise Hermitian potential for solution pairs, and \(c>0\). The representation requires a complex linear history space, surjective evaluation at each event and the stipulated unit-coefficient current. Its physical limitation is correctly demonstrated by the single-mode example. |
| C10 | A five-row encoding imitates the slower free wave, while direct grouping and duplicate-cloud contacts produce different signals. | PROVED | §7, Theorem 14(a), (b), first part of (c), (d) | Correct for \(0\le a\le1\), the specified encoding, contact grouping and nonzero denominators. The general direct-grouping limit uses a \(C^1\) conserved pulse with the prescribed node derivatives and approach along the bright direction. The twin test requires copies with the same total current and \(|\mathbf J|=a\rho\). |
| C11 | Calibration on one row propagates to connected mixing pairs through the four equal-weight controls. | ARGUED | §7, Theorem 14(c) | False under the stated hypotheses. A nonzero additive readout deviation can be invariant under every unitary mixing exchange and vanish on the calibrated row. |
| C12 | Recoil curvature, cumulative deficits, screen costs, the moving-plane identity, reference odds and donor thresholds constrain hidden-sector implementations. | PROVED / ASSUMED | §8, Theorems 15–16 | Most of the algebra holds under the explicit energy and momentum steps, appropriate causal inequalities, matched visible matrices, conserved box current, wall condition and freely prepared partner hypotheses. The total dispersion premise is explicitly assumed. The five-reading formula conflates ideal and measured odds. |

## 3. Problems

### P0 — Stop-ship

#### P0.1 — The calibration-transfer theorem is false

**Location:** `main.tex`, Theorem 14(c), second assertion and proof.

The theorem concludes that a readout deviation satisfying additivity, mean mixing invariance, and one initial calibration must vanish on connected rows.

The proof asserts that the equal-weight controls yield

\[
2(4F(X)+F(Y))=0,\qquad
2(F(X)+4F(Y))=0.
\]

No preceding hypothesis establishes that either expression is zero.

Here is an explicit counterexample using a physically admissible linear readout on the row density matrix. Let the direct opposite-hand response be \(|x_1|^2\), and replace it by

\[
R(x)=\frac12\bigl(|x_0|^2+|x_1|^2\bigr).
\]

Its deviation is

\[
F(x)=\frac12\bigl(|x_0|^2-|x_1|^2\bigr).
\]

This deviation has all the relevant properties.

1. It is linear in the row density matrix and additive across rows.
2. Every unitary mixing of two rows preserves their total \(F\), exactly, hence also in mean.
3. For \(X_0=(1,1)/\sqrt2\), one has \(F(X_0)=0\).
4. For \(Y=(0,1)\), one has \(F(Y)=-1/2\).
5. The calibrated row and \(Y\) have nonzero pair weight, \(|X_0\wedge Y|^2=1/2\). All four proposed controls consequently have the same positive pair weight.

The asserted conclusion fails.

The proof also treats “linear” as permitting quadratic scaling \(F(2X)=4F(X)\). This makes sense for a linear functional on density matrices, which is precisely the interpretation used in the counterexample.

**Required correction:** Delete the calibration-transfer claim or supply additional independently justified calibration conditions strong enough to exclude this counterexample. Direct grouping can still be imposed as an experimental assumption. The demonstrated single-pulse consequence then remains valid.

#### P0.2 — The advertised tight dark-fringe share is incorrect

**Location:** `main.tex`, abstract, Table 1, Theorem 3 and §9. Also `model/engine.py`, `model/fixtures.json`, `model/TESTS.txt`, and `check_paper.py`.

The abstract calls \(4/33\) the “tight bound.” The proof establishes

\[
S_{\rm ref}\le \frac{11}{4}(S_{\rm mov}+S_x+S_y).
\]

It then divides the lower bound on the sum by three. That operation gives a valid lower bound on the largest dark setting, but does not establish sharpness.

In fact the exact optimal individual-setting bound is

\[
\boxed{\max(S_{\rm mov},S_x,S_y)\ge \frac4{25}S_{\rm ref}.}
\]

A full derivation and saturating example appear in Section 4 below.

The distinction is quantitative.

| Quantity | Value |
|---|---:|
| Conservative stated share | \(1/9\approx0.11111\) |
| Claimed tight share | \(4/33\approx0.12121\) |
| Actual tight share | \(4/25=0.16\) |

The companion code computes

```python
tight_dark_share = Fraction(1, 3) / up_sq_sum
```

and labels the result tight without optimizing the actual maximum-setting objective. The checker subsequently requires this incorrect value.

The abstract also says that the “bright-to-dark ratio vanishes continuously as \(a\to1\).” The displayed calculation is \(|M|^2/|B|^2\), the dark-to-bright ratio. Its reciprocal has the opposite limiting behavior.

**Required correction:** Preserve the sharp \(11/4\) sum inequality, distinguish the two optimization problems, replace the individual-setting optimum throughout the manuscript and package, and include an exact saturation test.

#### P0.3 — A matrix identity in the scalar-flight proof is false

**Location:** `main.tex`, Theorem 7(b), paragraph following the scalar-block approximation.

The proof defines

\[
A_0=F_0,\qquad A_j=e^{ix\sigma_j}F_j
\]

with the rotation acting on each output block. It then asserts

\[
\cos x\,\operatorname{tr}(\sigma_jF_0^\dagger F_j)
+i\sin x\,\operatorname{tr}(F_0^\dagger F_j)
=\operatorname{tr}(\sigma_jA_0^\dagger A_j).
\]

The actual expression on the right is

\[
\cos x\,\operatorname{tr}(\sigma_jF_0^\dagger F_j)
+i\sin x\,\operatorname{tr}(\sigma_jF_0^\dagger\sigma_jF_j).
\]

The second terms generally differ.

For a single output block, take \(F_0=F_j=\sigma_z\) and \(j=1\). These are admissible outputs from a momentum-independent unitary with waiting flights. The asserted left side is \(2i\sin x\), while the right side is \(-2i\sin x\).

This is a false proof step in a central theorem. Fortunately, it is repairable without changing the final bound.

Define instead

\[
\widehat A_j=F_j e^{ix\sigma_j}.
\]

Each block satisfies

\[
\widehat A_j=e^{-ix\sigma_j}A_j e^{ix\sigma_j},
\]

so the distance from its scalar part is unchanged. Cyclicity of the trace now establishes the desired identity with \(\widehat A_j\). The remaining estimates follow.

**Required correction:** Make this substitution, explicitly distinguish input and output rotations, and add a noncommuting matrix regression test. The existing network tests do not exercise this proof step.

#### P0.4 — The recoil amplitude proof has two sign errors

**Location:** `main.tex`, Theorem 6 proof, first-order integral preceding `eq:duhamel-third`.

The manuscript uses the energy gaps

\[
d=E_i-E_f
\]

and writes the first-order amplitude as

\[
-ig e^{-itE_f}\int_0^t e^{ids}\,ds,
\qquad g=|b|/256.
\]

For the specified \(x\)-polarized transitions, direct expansion gives

\[
\boxed{
-i\frac b{256}e^{-itE_f}
\int_0^t e^{-ids}\,ds .
}
\]

Both the sign of the phase and the signed coupling matter for the complex-amplitude error estimate.

For \(b>0\) and \(d\neq0\), the difference between the printed and correct first-order amplitudes already has an \(O(gt^2)\) term. For \(b<0\), the coupling error can enter at \(O(gt)\). Consequently, the printed \(O(g^3t^3)\) remainder estimate relative to the displayed first-order amplitude is false.

The Python evolution uses the signed Hamiltonian entries and the correct \(-itH\) evolution. Its sampled probabilities do not diagnose this error because the leading absolute amplitude is insensitive to both changes.

The final probability inequalities survive the correction.

**Required correction:** Use signed \(b/256\) and the negative gap phase in the amplitude formula. Restrict the phrase “any projection/truncation” to projections preserving the photon-parity structure and relevant free eigenstates used in the proof.

#### P0.5 — The five-reading score uses incompatible meanings of the same variables

**Location:** `main.tex`, Theorem 16(c) and proof. Compare `model/engine.py`, `recoil_passing_partners_transfer()`.

The theorem states

\[
S_5=6(H-L)-5U+V+4Z=c(3a-2)(U+V).
\]

Here \(H,L,U,V\) have already been defined as ideal first-partner odds. The gain \(c\) is not properly defined in the formula, and the same symbols appear to denote measured and ideal quantities simultaneously.

For ideal odds the identity is

\[
6(H-L)-5U+V=(3a-2)(U+V).
\]

For measured odds satisfying \(\widehat O=cO+Z\), with \(c>0\), the correct formula is

\[
\begin{aligned}
S_5
&=6(\widehat H-\widehat L)-5\widehat U+\widehat V+4Z\\
&=c(3a-2)(U+V)\\
&=(3a-2)(\widehat U+\widehat V-2Z).
\end{aligned}
\]

The code correctly implements this distinction using `c_gain`, `d_bg`, `u_odds` and `v_odds`. The manuscript does not.

**Required correction:** Introduce separate measured and ideal variables, an independently measured background reading and a common positive gain. Retain the valid \(22\varepsilon\) perturbation bound.

#### P0.6 — A claimed calibration-independent contact probability is missing its measurement law

**Location:** `main.tex`, Theorem 6(a)–(b), and §7 reversible-pair definitions.

The stated determinant-one weights give

\[
\frac{4-1/4}{4+1/4}=\frac{15}{17}.
\]

The manuscript then claims that symmetrization produces

\[
\Pr(\mathrm{yes})=\frac12+\frac{15}{34}(U-V).
\]

The weights alone do not determine this unconditional probability. In particular, they do not specify what happens to the remaining population \(1-U-V\), how the contact is selected, or which normalization is applied when both tested populations are small.

An explicit diagonal binary measurement with yes-probabilities \(16/17\), \(1/17\), and \(1/2\) on the forward, backward, and remaining sectors would give the desired expression. The reversible-pair rule stated later does not, by itself, establish that measurement.

The distinction affects the claimed physical meaning of “single-contact” and “four frequencies.” The code directly multiplies population differences by \(15/34\). It does not simulate the proposed contact mechanism.

**Required correction:** Define the complete measurement instrument and prove its realization from the exchange rules, or designate the affine response as an additional measurement assumption. The population inequalities can stand independently.

### P1 — Important revision

#### P1.1 — Sequential stepping alone does not specify the Pauli generator

**Location:** `main.tex`, §1 and the discussion following `eq:ham-emit`.

The opening argument requires a particular spin-conditioned translation on each axis. The paper should display, for example,

\[
U_h(p)=e^{-ihp_y\sigma_y}
e^{-ihp_x\sigma_x}
e^{-ihp_z\sigma_z}.
\]

Then

\[
U_h(p)=I-ih\,\boldsymbol{\sigma}\cdot p+O(h^2),
\]

and division by the cycle duration \(3h\) yields \(1/3\) for fixed momentum.

Three sequential light-speed steps do not uniquely determine these spin matrices. Nor does this first-order calculation establish the photon coupling \(b=1/3\).

The sentence “The case \((a,b)=(1/3,1/3)\) is the averaged sequential-stride law” needs either a derivation of the interaction averaging or an explicit model-input qualification.

#### P1.2 — The radial stride argument invokes Cauchy–Schwarz in the wrong direction

**Location:** `main.tex`, §2, immediately preceding and following `eq:stride-radial`.

The inequality \(\sum_j|x_j|\le\tau\) does not give the asserted upper bound on \(3\sum_jx_j^2\) by Cauchy–Schwarz. The direct Cauchy–Schwarz inequality goes in the opposite direction.

The desired result is true using cyclic timing. Write \(\tau=3qh+s\), \(0\le s<3h\). For any starting phase, each axis receives at most

\[
qh+\min(s,h)\le\frac{\tau+2h}{3}
\]

of travel time. Squaring and summing proves the result.

**Required correction:** Replace the current justification with this argument or an equivalent per-axis budget proof.

#### P1.3 — Exact matching at unit speed is stated too broadly

**Location:** `main.tex`, abstract and §2 following Theorem 3.

The abstract says “whereas \(a=1\) matches identically.” The proof establishes the node derivative and observes that the moving direction remains null under the boost.

For the same two-mode preparation the boosted reference derivative at \(a=1\) actually has half the amplitude of the unboosted one. A different normalized second preparation, with momentum separation two instead of one, restores the leading reference signal. Such modes are available on the specified grids.

For the free Hamiltonian, doubling both momenta gives exact matching of the corresponding Fourier phases. The cancellation lemma for the interacting Hamiltonian establishes only the leading response. Higher-order photon contributions need not cancel.

**Required correction:** State precisely whether the claim concerns leading-order signals, exact free evolution, or full interacting evolution. Give the appropriate second preparation and restrict the assertion to what is demonstrated.

#### P1.4 — The experimental identifications carry substantial parts of the empirical conclusions

**Location:** `main.tex`, abstract, §§5–6 and §9. `model/fixtures.json`, `physical_identifications`.

The manuscript properly flags several experimental premises. Their consequences deserve equal prominence in the abstract and conclusions.

For E821, the theorem requires a sequence of four quadrant crossings belonging to the transported signal, with the specified return tolerance. A recurrence of intensity at one or more fixed monitors does not alone provide that sequence.

For MLS, the decisive step is the identification of calibrated optical estimates with actual throughput of the initially counted charge during a sufficiently long no-injection interval. The text expressly acknowledges missing run-specific integration duration, losses and uncertainty information.

The title is acceptable. The abstract's wording “confronting universal transport speed caps with published storage-ring observations ... excludes” should explicitly attach the corresponding measurement and geometry assumptions.

**Required correction:** Present the numerical exclusions as conditional sensitivity results. Supply the source excerpts, measurement logs and uncertainty propagation needed for a stronger empirical conclusion.

#### P1.5 — The six-port distance requires an actual projection

**Location:** `main.tex`, Theorem 11(c), explanatory paragraph following the theorem, and Figure 3.

The manuscript says

> “\(N(f_l-g_l)\) is the squared Euclidean distance of the six-port vector \(f_l\) from the equal-split Pauli subspace.”

For arbitrary \(g_l\) in the subspace, this is the squared distance to that particular vector. The squared distance to the subspace is the infimum over all such vectors.

The theorem's universal inequality is strong enough to recover the intended conclusion. With the embedding \(C\) implemented in `encode_six_port`, one has \(C^\dagger C=3I\), so choose

\[
g_l=\frac13CC^\dagger f_l.
\]

This is the orthogonal projection. The integrated lower bound follows.

**Required correction:** Display the embedding in the manuscript, specify the projection, and distinguish the integrated ratio from a pointwise lower bound on every local \(\eta\).

#### P1.6 — The direct-grouping limit needs an approach direction

**Location:** `main.tex`, Theorem 14(c).

The proof evaluates the fields at distance \(u\) along \(z\). The theorem says the fraction “near the zero” converges, without defining \(U(u)\), \(D_-(u)\), or their path.

First-order node information controls bright directions. Along a direction with vanishing first derivative, higher-order contributions can determine a different limiting spin fraction.

For example, add an independent spin-up row \(x^2e_0\) to an admissible pulse depending on \(z-at\). Its density \(x^4\) and axial current \(x^4\) satisfy conservation. It changes none of the specified first derivatives at the node, yet along the transverse \(x\)-axis its opposite-hand fraction is zero.

**Required correction:** Define the limit along the bright \(z\)-direction, or specify the class of approach curves with nonvanishing first-order amplitude.

#### P1.7 — Several compressed proof steps need their actual hypotheses and derivations

**Location:** `main.tex`, Theorem 11, end of §7, and Theorem 16(d).

- Theorem 11(a) invokes “Minkowski convexity” without deriving the central integrated inequality. It follows from an integrated Euclidean norm triangle inequality and the reverse Lorentz norm inequality for a future-causal total slow current. Both steps should be displayed.
- Theorem 11(b) should state future causality of the total current explicitly in its common hypotheses. The numerical budgets alone do not supply that hypothesis.
- The assertion that histories of length zero through four span all row values is given as a structural observation with a one-sentence Cayley–Hamilton argument. It needs a complete proof, including the occupied-row restriction. Empty rows cannot participate in a positive-weight contact.
- The single-donor construction with two contacts needs an explicit choice of intermediate row and both freely prepared partners. The conclusion is supportable, as shown in Section 4.

These changes would separate the elementary consequences from the less immediate reachability claims.

#### P1.8 — The verification package overstates its coverage

**Location:** `main.tex`, Reproducing the calculations. `README.md`, `model/TESTS.txt`, `model/engine.py`, `check_paper.py`, `tests/test_adversarial.py`.

The manuscript claims the package

> “regenerates all numerical tables, exact rational bounds, numerical truncated-Taylor coupled Hamiltonian evolutions”

and describes the numerical evolutions as

> “cross-checked by step-doubling to \(<10^{-12}\).”

The actual coverage is narrower.

| Advertised verification | Actual implementation |
|---|---|
| Step-doubled numerical evolutions | Step doubling occurs for the three-arm calculation at \(t=1\), \(L=12\), for the two tested rates. |
| Two-grid numerical comparison | The \(L=24\) calculation checks the sign at \(t=1\). It does not assert agreement of the two computed scores or evolve every discriminator on both grids. |
| Recoil and four-count numerical convergence | No step-doubling checks for these calculations. |
| Exact sharp dark share | Computed from a non-sharp averaging operation, with no matching optimizer. |
| Network theorem verification | Checks selected constructions and the final numerical inequality. The false general trace identity is untested. |
| Calibration transfer | No test of the calibration inference or its hypotheses. |
| Moving-plane and donor calculations | Several results are assigned from formulas or literal constants. No current integration or two-contact history is constructed. |
| Theorem and table provenance verification | Header extraction and global tag counts. No complete table-by-table or experimental-premise validation. |

The checker mainly searches for literal patterns anywhere in the manuscript. It can confirm that a required expression occurs while missing a contradictory expression elsewhere.

The mutation tests have value, but most exercise the same textual anchors required by the checker.

**Required correction:** Narrow the verification claims, add independent identity tests, exercise the full numerical sample set with convergence comparisons, and include explicit counterexamples to the erroneous assertions identified here.

#### P1.9 — The provenance inventory is incomplete

**Location:** `main.tex`, §1, §9. `model/engine.py`, `physical_identifications()`. `README.md`.

The manuscript promises that every experimental confrontation and corresponding dataset block carries the appropriate provenance, including explicit external physical identifications.

The dataset's five-item assumptions list omits several consequential premises, including:

- physical realization of the affine binary contact measurement;
- identification of the total energy step with the visible dispersion step;
- the operational meaning of the reference contact odds and common gain;
- direct spin calibration across hidden tags;
- the identification of the averaged photon coupling with the sequential kinetic coefficient.

Some of these appear elsewhere in the manuscript, especially the total dispersion premise. Their inconsistent treatment prevents the assumptions block from functioning as the promised complete inventory.

**Required correction:** Add these premises where applicable and distinguish a calculated conditional consequence from the experimental availability of its input observables.

### P2 — Minor polish

#### P2.1 — Numerical presentation errors

**Location:** `main.tex`, Theorem 6 proof and following paragraph.

The positive four-count estimate evaluates to

\[
\frac{289}{576}(0.9)^4-\frac{961}{5760}-\frac{11}{90}
=0.0401265625,
\]

which rounds to \(0.0401\), rather than the printed \(0.0402\). The strict inequality against \(1/30\) is unchanged.

At \(b=1,\ t=\pi/4\), one has \(g^2t^4\approx5.81\times10^{-6}\). The quoted order \(10^{-7}\) describes the guaranteed score margin more accurately than the unscaled factor.

#### P2.2 — Threshold and zero-case notation

**Location:** `main.tex`, Theorem 3 proof, Theorem 6 proof, §5 experimental comparison.

The strict comparison \(4S_{\rm ref}/33>S_{\rm ref}/9\) requires \(S_{\rm ref}>0\). The normalized four-count proof divides by \(g^2t^4\), requiring the zero cases to be separated first. The E821 allowance should consistently use \(T\le46\) light-metres for the actual turn.

#### P2.3 — Positive-branch implementation has an avoidable boundary ambiguity

**Location:** `model/engine.py`, `build_axial_sector()`.

The `positive_free_only` branch excludes `kin_eff < 0.0`, retaining zero. For the tested \(-1/16\) offset this does not change any result. The function name and theorem describe strict positivity, so the boundary should be excluded explicitly or the function's semantics documented.

#### P2.4 — Distribution and editorial hygiene

**Location:** `main.tex`, preamble and bibliography. `README.md`, `referee/CHANGELOG_REFEREE.md`, `MANIFEST.txt`.

The manuscript depends on `recognitionphysics-paper`, which is absent from the supplied manifest. The README lists two complete referee reports, `requirements.txt`, and `SHA256SUMS`, none of which appears among the supplied sources. The revision log contains an explicit `gpt-6.3-astra xhigh` identifier. The manuscript metadata also retains program-specific branding.

The arXiv macro constructs a URL without the conventional `/abs/` path. Its resolution could not be checked.

I found no Lean or proof-assistant references in the manuscript, no unresolved TODO-style placeholders, and no obvious unmatched bibliography keys. No explicit list of prohibited brand strings was supplied.

**Required correction:** Reconcile the distribution inventory, provide the necessary style file and verify external links. Keep referee-generation metadata separate from the scientific manuscript.

## 4. What is solid

The following are independent algebraic and analytical checks. They also identify which conclusions survive correction of the printed proofs.

### 4.1 Dark-fringe cancellation and the actual optimal contrast

The interaction terms shift momentum by a permutation independent of the incoming momentum, with coefficients depending on occupation and spin. Summing over output momentum therefore multiplies each incoming spin-occupation sum by a fixed coefficient. Every such sum vanishes at a joint node.

For the normalized two-mode preparation, the remaining derivative is

\[
\frac{i}{\sqrt2}(2-1)(z-at).
\]

The inclusive origin probability thus has leading coefficient

\[
\lim_{u\to0}\frac{V}{u^2}\Pr(\mathrm{origin};u)
=\frac{(z-at)^2}{2}.
\]

The normalization and recoil cancellation are correct.

For the boosted contrast, write \(X_s=\partial_x\psi_s\), \(Y_s=\partial_y\psi_s\), and collect hidden labels into vectors. Eliminating the time derivatives from the two Pauli equations gives

\[
B_0=\frac32M_0+\frac12X_1-\frac i2Y_1,
\]

\[
B_1=\frac9{10}M_1+\frac15X_0+\frac i5Y_0.
\]

Both signs and all coefficients agree with the manuscript.

The squared coefficient sums are \(11/4\) and \(89/100\). Consequently the stated sum inequality follows by Cauchy–Schwarz.

For the largest individual dark response, define

\[
D=\max\{\|M\|,\|X\|,\|Y\|\}.
\]

The three coefficient matrices in the combined spin-vector equation have operator norms \(3/2,1/2,1/2\). The triangle inequality gives

\[
\|B\|\le\frac32\|M\|+\frac12\|X\|+\frac12\|Y\|
\le\frac52D.
\]

Squaring gives \(D^2\ge4S_{\rm ref}/25\).

For equality, choose one label with the following derivatives:

| Component | \(\partial_t\) | \(\partial_x\) | \(\partial_y\) | \(\partial_z\) |
|---|---:|---:|---:|---:|
| 0 | \(-5/3\) | \(0\) | \(0\) | \(3\) |
| 1 | \(0\) | \(1\) | \(i\) | \(0\) |

The first local equation becomes

\[
-\frac53+\frac13(3+1-i^2)=0.
\]

The second is zero identically. The resulting amplitudes obey

\[
M_0=1,\qquad B_0=\frac52,\qquad M_1=B_1=0,
\]

and \(S_x=S_y=1\). The ratio is exactly \(4/25\).

**Finding:** The node calculation and both local identities hold. The sharpness claimed for the individual-setting response does not.

### 4.2 Three-arm score

For free evolution,

\[
P_0=\frac{1+\sin((1-a)t)}3,\quad
Q_0=\frac{1+\sin 2t}3,\quad
R_0=\frac{1-\cos 2t}3.
\]

The signs follow directly from
\(\left|1+i e^{-i\theta}\right|^2=2+2\sin\theta\).

The three prepared arms have no first-order mutual interaction because the transverse couplings flip spin. Their off-diagonal column norms are bounded by \(1/16\). The twice-iterated Duhamel term between any two arms is consequently bounded by

\[
\frac{t^2}{2}\left(\frac1{16}\right)^2=\frac{t^2}{512}.
\]

Adding the three initial contributions bounds the individual amplitude error by \(3t^2/512\). For a two-arm probability, the combined amplitude error is at most \(6t^2/512\). Expanding the squared modulus and dividing by six gives the claimed \(5t^2/512\) bound over the specified interval.

The resulting score coefficients recompute as

\[
\frac1{64}-\frac{5/12-1/32}{13}
=-\frac{35}{2496}<-\frac1{80},
\]

\[
\frac5{36}-\frac1{64}-\frac{4/3+1/32}{13}
=\frac{137}{7488}>\frac1{80}.
\]

Finally, the absolute coefficient sum is \(15/13\), so an error \(t/100\) changes the score by at most \(3t/260<t/80\).

**Finding:** Every sign, normalization and factor checked here holds. The common-mixture extension is valid by affinity of the score.

### 4.3 Recoil and positive-spectrum score after correcting the amplitude

The corrected first-order amplitude has magnitude

\[
g|S_d(t)|,\qquad S_d(t)=\frac{2\sin(dt/2)}d.
\]

Photon parity eliminates the second-order vacuum-to-one-photon matrix element. The three norm factors used in the corrected remainder are bounded by \(2g,6g,6g\). Thus

\[
\frac{t^3}{6}(2g)(6g)(6g)=12g^3t^3
\le\frac{gt^3}{384}.
\]

For the recoil bit, the resonant and off-resonant amplitude bounds yield

\[
\begin{aligned}
&g^2\left[\left(t-\frac{t^3}{384}\right)^2
-\left(t-\frac{5t^3}{1152}\right)^2\right]\\
&\qquad=\frac{g^2t^4}{576}
\left(2-\frac{t^2}{144}\right)
>\frac{g^2t^4}{1200}
\end{aligned}
\]

for positive \(t\le\pi/2\) and \(g>0\). The resonance swaps between the two specified rates as claimed.

For the strict positive branch,

\[
E_{\rm diag}\ge N+\frac1{48},\qquad
R_{\rm off}\le\frac{N+2}{128}.
\]

Their difference is minimized at \(N=0\), giving

\[
\frac1{48}-\frac1{64}=\frac1{192}.
\]

The double-duration cancellation is exact:

\[
4S_d(t)^2-S_d(2t)^2=d^2S_d(t)^4.
\]

The remainder bound for each deficit is \((4+16)/180=1/9\) in units of \(g^2t^4\). Combining the deficits gives respective limiting bounds approximately \(-0.092813\) and \(+0.040127\). Both clear \(1/30\) in magnitude with the required signs.

Under the specified affine response,

\[
\frac{15}{34}\frac1{30}=\frac1{68},
\qquad
68\frac{11}{2}=374.
\]

The fixture values at \(t=\pi/4\) are consistent with the stored \(D(P)\) and \(D(Q)\) values.

**Finding:** The final mathematical population and conditional frequency bounds are sound after the amplitude correction. Their experimental contact realization remains unproved.

### 4.4 Scalar-flight ceiling with the repaired trace argument

The duration-weighted Gram telescope gives the budget \(2\) for each probe. The stated difference estimate reduces to

\[
X_j^2\le2\sqrt2hX_j+2h^2.
\]

Its positive root is \((\sqrt2+2)h\), whose square is less than \(12h^2\).

The rank-one Bloch identity and the three velocity components bound the linear Pauli-trace contribution by \(2h\). The two remainder terms are bounded by \(\sqrt{72}h^2\) and \(3h^2\), safely below \(15h^2\) together.

Using the corrected input-side rotation from P0.3, the scalar-block distance argument supplies the stated error term. Thus

\[
6(1-h)|\sin(ah)|\le2h+15h^2+30\delta.
\]

At \(h=0.1\), \(a=1\), \(\delta=1/160\), the two sides are approximately \(0.53910045\) and \(0.5375\). Therefore one wrong-spin probability exceeds

\[
\frac13\left(\frac1{160}\right)^2=\frac1{76800}.
\]

Taking \(\delta=h^2\) and then \(h\to0^+\) gives \(6|a|\le2\). The proposed three-stage device attains all four probe rotations exactly for \(|a|\le1/3\).

For the eight-diagonal device, projector completeness gives launch isometry and the output factors into the stated ordered product. The incoming cross term vanishes by the final \(z\)-projector in each corner operator. The outgoing excess is

\[
2\Re\left[i(-i\sin(h/\sqrt3))\right]
=2\sin(h/\sqrt3).
\]

**Finding:** The claimed ceiling, finite floor and counterexample survive independent reconstruction. The general theorem needs the matrix correction.

### 4.5 Complete-turn and axial-stride ring inequalities

For a cap \(m_i\le a\tau_i\), interval invariance gives

\[
d_i^2+(1-a^2)\tau_i^2\le t_i^2.
\]

The exact difference of squares is

\[
d_i^2+(1-a^2)\tau_i^2-
[ad_i+(1-a^2)\tau_i]^2
=(1-a^2)(d_i-a\tau_i)^2.
\]

Summing the resulting tangent inequality and using
\(\sum\tau_i\ge T-\varepsilon\) yields

\[
aD\le a^2T+(1-a^2)\varepsilon.
\]

For the stride case, with \(w=\tau_i-3h_i>0\),

\[
(w+3h_i)^2-\frac13(w+5h_i)^2-\frac{16}{25}w^2
=\frac2{75}w^2+\frac83h_iw+\frac23h_i^2.
\]

All coefficients are positive. Applying the same tangent argument at \(a=3/5\) gives the manuscript's stride inequality.

The principal numerical comparisons recompute as follows.

| Calculation | Independent result | Fixture |
|---|---:|---:|
| E821 cap left side | \(0.85(39.2)=33.32\) | 33.32 |
| E821 cap right side | \(0.85^2(46)+(1-0.85^2)0.1=33.26275\) | 33.26275 |
| E821 stride ceiling | \(2846/75=37.94667\ldots\) | 37.9467 |
| Conservative cap root | Approximately 0.851472 | 0.851472 |
| Bertozzi stride expression | Approximately 141.447 | 141.447 |

The monotonic exclusion of smaller physical caps by testing the single cap \(0.85\) is correct.

**Finding:** The analytical inequalities and quoted principal numerical margins hold on the stated inputs.

### 4.6 MLS current meter and hidden-sector floors

Integrating the weighted divergence identity gives, for the selected weights,

\[
\int K^s\ge L(W-Q),\quad
\int\rho\le TQ,\quad
\left|\int\mathbf J\right|\le2DQ.
\]

The first bound includes the initial inventory subtraction with the correct sign.

For a single cap frame, define \(U=\gamma\rho-\mathbf h\cdot\mathbf J\). The tangent inequality gives

\[
a|\mathbf J|+(1-a^2)U\le\rho.
\]

The integrated boost bound supplies \(\int U\ge\int\rho-2DQ\). Combining the inequalities gives

\[
a\alpha L(W-Q)\le[a^2T+(1-a^2)2D]Q.
\]

Using the supplied allowances,

\[
I_{\max}(a)=27500\left[
\frac1{30000}+
\frac{a^2+(1-a^2)/300}{40a}
\right]\mathrm{pA}.
\]

Consequently,

\[
I_{\max}(1/3)=236.19444\ldots\ \mathrm{pA},
\]

\[
I_{\max}(0.7)=483.8363\ldots\ \mathrm{pA}.
\]

Both agree with the fixtures. The high root of the \(500\) pA comparison is approximately \(0.723746\). The conservative \(241\) pA ceiling follows.

For the incoherent split, let \(S_s=\int\rho_s\), \(\mathbf j_s=\int\mathbf J_s\), \(U_s\) the slow-frame density, and \(q=\int Y^0\). The pointwise slow cap and integrated triangle inequality give

\[
S_s^2\ge
\left(\int|\mathbf J_s|\right)^2+
\frac89\left(\int U_s\right)^2.
\]

Meanwhile,

\[
\left(\int U_s\right)^2\ge S_s^2-|\mathbf j_s|^2.
\]

Using \(\int|\mathbf J_s|\ge F-q\) and
\(|\mathbf j_s|\le d+q\) produces the manuscript's integrated inequality. Its endpoint comparison is correct:

\[
0.15340278\ldots>0.15013333\ldots.
\]

For the boosted mean-speed argument, the two boost regimes have sufficient numerical slack. In the lower-boost case the tightest displayed budget comparison at \(S=TQ\) is

\[
\frac{11}{25}\frac{299}{300}
=0.438533\ldots
>
\frac{79}{50}\frac{11}{40}
=0.4345.
\]

The higher-boost argument also closes because \(S\ge F\ge29TQ/40\).

Finally, the six-port witness satisfies

\[
7\frac{81}{49}
=3\frac{153}{49}+18\frac6{49}
=\frac{567}{49}.
\]

Replacing 18 by 17 strictly fails. The integrated distance coefficient correctly evaluates to

\[
\frac{7(14/25)-3}{18}=\frac{23}{450}.
\]

**Finding:** The storage-ring analytical results are among the strongest components of the paper. Their physical force depends on the observational and representation assumptions already identified.

### 4.7 Continuum representation, imitation and recoil identities

The \(C^1\) domain-of-dependence proof correctly eliminates the common Hermitian potential in the difference field. Its shrinking-ball weight has the required sign. The converse uses the permitted choice \(V=0\), so the uniform quantifier resolves the irregular-potential issue.

For the tilted-box theorem, the coordinate derivatives are

\[
\partial_{y_0}=\partial_t+\frac53\sum_j\partial_{x_j},
\qquad
\partial_{y_j}=-\frac43\partial_{x_j}.
\]

The density-gradient terms cancel exactly in the transformed divergence.

With the pointwise maps \(F(\psi)=\psi(x)\) and \(R(\psi)=i(\partial_t+\boldsymbol{\sigma}\cdot\nabla)\psi(x)\), conservation gives real \(F(\psi)^\dagger R(\psi)\). Complex polarization implies

\[
F(\varphi)^\dagger R(\psi)=R(\varphi)^\dagger F(\psi).
\]

Surjective evaluation implies \(\ker F\subseteq\ker R\), so \(R=VF\) for a unique Hermitian \(V\). The slower single-mode family has exactly the displayed residual \((a-1)k\sigma_z\).

The five-row embedding, its direct down share \((1-a)/2\), and its twin ratio \((1-a^2)/2\) agree with the supplied code. None requires the false calibration-transfer assertion.

For the recoil ladder, expanding \(E(j)^2-P(j)^2\) gives quadratic coefficient \((a^2-1)g^2\), hence the correct curvature \((1-a^2)(rg)^2\). Starting- and ending-point causal inequalities give the stated cumulative deficit and energy lower bound.

The moving-plane computation also has the correct sign. Conservation and integration by parts give

\[
f\int_B(z+L)(\partial_t+a\partial_z)\rho
=P-aE-fL\int_{z=0}(J_z-a\rho).
\]

The factor \(1-a^2\) follows only after the additional total-energy identification is inserted.

For the donor construction, let \(x\) be the initial donor and \(z\) the desired nonzero final donor. If \(z\) is independent of \(x\), one can choose

\[
y=\frac{z-U_{00}x}{U_{01}}
\]

for an active mixing matrix with \(U_{01}\neq0\). The initial contact weight is positive. If \(z\) is parallel to \(x\), choose a nonzero intermediate row \(w\) independent of \(x\) and prepare two partners

\[
y_1=\frac{w-U_{00}x}{U_{01}},\qquad
y_2=\frac{z-U_{00}w}{U_{01}}.
\]

Both required contacts then have positive weight. This proves the existential sufficiency of the two-contact branch. Null residual kinematics gives precisely the stated alternatives \(a=1,\ p>g\) and \(|a|<1,\ p=(1+a)g/2\).

**Finding:** These identities are sound within the stated algebraic models. Their general interpretation as experimental probes requires the additional preparation and readout identifications.

## 5. Confidence

These probabilities express my assessment of the stated propositions conditional on the supplied mathematical definitions. For compound claims containing a false qualification, I separate that qualification explicitly.

| Claim | Probability | Reason |
|---|---:|---|
| C1 — Pauli averaging and radar minimax | 99.8% | Direct first-order expansion for the intended operators and complete elementary radar proof. |
| C2 — Node cancellation and \(4/33\) lower bound | 99.9% | Direct cancellation and independently verified local identities. |
| C2 — Sharpness of \(4/33\) | 0% | A stronger universal inequality and exact \(4/25\) optimizer disprove it. |
| C3 — Three-arm score | 99.8% | The Duhamel budget, trigonometric bounds and rational margins recompute correctly. |
| C4 — Recoil and conditional four-count bounds | 99.5% | Corrected amplitude expansion establishes the probability estimates. |
| C4 — Claimed contact realization from the stated rules alone | 10% | The full selection, normalization and measurement instrument are absent. |
| C5 — Scalar-flight ceiling, finite floor and diagonal construction | 99.5% | The incorrect trace step admits a direct repair. The remaining construction and estimates hold. |
| C6 — Complete-turn inequalities | 99.9% | Exact difference-of-squares calculation and numerical margins checked. |
| C7 — Current-meter and conditional leakage bounds | 99.5% | Independent integral derivation, endpoint checks and exact six-port witness. |
| C8 — E821 empirical identification | 80% | The reported ring dimensions and recurrence are consistent with the required interpretation. The underlying measurements were unavailable. |
| C8 — MLS empirical identification | 55% | The decisive low-current transfer and run-specific metering premises lack independent support in the supplied sources. |
| C9 — Cone and Hermitian representation | 99.9% | Complete energy and polarization arguments with an explicit counterexample to stronger identification. |
| C10 — Five-row imitation and structural discriminators | 99.8% | Explicit algebra, subject to the bright-path qualification. |
| C11 — Calibration transfer | 0% | Explicit admissible counterexample. |
| C12 — Recoil, screen, moving-plane, ideal reference and donor identities | 99% | The displayed algebra holds under the identified premises. The gain/background formula requires corrected notation. |
| C12 — Five-reading equality literally as printed | 0% | Ideal and measured odds are conflated. |

**Confidence in the work as a whole: 0%.**

Here “the work as a whole” means that all central mathematical assertions, advertised sharpness results and stated measurement deductions are correct as submitted. Explicit counterexamples rule out that conjunction. This number does not measure the fraction of useful mathematics in the manuscript.

## 6. What would change my mind

### Toward acceptance

1. Remove or replace the calibration-transfer theorem with a result whose hypotheses exclude the explicit counterexample.
2. Correct the dark-fringe optimum to \(4/25\), retaining the separate \(11/4\) sum inequality and adding a saturation witness.
3. Repair the scalar-flight trace identity, recoil amplitude signs and five-reading measurement notation.
4. Specify the complete binary measurement law and establish its relationship to the reversible-pair dynamics, or mark it explicitly as an experimental measurement assumption.
5. Restrict the unit-speed matching claim to its demonstrated order and apparatus conditions.
6. Extend the verification suite to test these identities and counterexamples independently, and accurately document which numerical evolutions receive convergence checks.

Those revisions would support **ACCEPT WITH NARROWED SCOPE** for a paper presenting conditional mathematical discriminators and storage-ring sensitivity bounds.

A stronger empirical verdict would require the E821 measurement documentation and an MLS run with independently established inventory, actual throughput, calibration transfer, geometry, integration interval, injection status and uncertainty budget.

### Toward a more negative assessment

I would lower my assessment of the salvageable components if independent computation found discrepancies in the periodic Hamiltonian entries, numerical convergence or fixture regeneration, or if the corrected network estimate failed for an admissible joint-Gram network.

I would also withdraw the corresponding empirical exclusions if the underlying experimental records failed to support the assumed circulating-charge interpretation, metering interval or calibration transfer. Such findings would leave the abstract transport inequalities intact.

## 7. Not checked

- **Executable reproduction.** No execution tools were available. I inspected the Python sources, fixtures, checker, adversarial tests and reproduction runner statically. I could not verify runtime success, the reported convergence error, the random-trial outputs or the claimed exact SHA-256 regeneration.
- **Manifest integrity.** I could not independently calculate file hashes or byte counts.
- **Experimental sources.** The cited E821, Bertozzi, MLS and calibration publications were not supplied. I could not verify the quoted pages, figures, numerical inputs, measurement procedures or provenance against the originals.
- **Experimental implementation.** No apparatus specifications, detector response matrices, raw monitor signals, current logs or calibration-transfer records were available.
- **External exchange theory.** The cited reversible-pair preprint was absent. I checked consequences of the definitions actually printed here. I could not verify that they reproduce the external theory or that it supplies the missing measurement assumptions.
- **Novelty and attribution.** The manuscript credits Trotter and Friedrichs and names several standard mathematical tools. I found no demonstrable misattribution from the inline material. Establishing priority for the claimed new results would require access to the relevant literature.
- **Compilation and links.** No extracted PDF or supporting paper style file was supplied. I could not check compilation, rendered equations, figure layout, hyperlink resolution or external DOI validity.
- **Referee archive.** The two reports described as complete and verbatim were absent from the supplied manifest. The revision log is insufficient to verify those archive claims independently.
