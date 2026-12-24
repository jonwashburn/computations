# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes substantial exact results for the matched infinite line, a genuine uniform-in-time weak-coupling approximation, and a conditional escape criterion for the discrete delay model. The most important mathematical defect is Corollary 6(3), whose assertion about simultaneous positive currents across every cut is false under the stated hypotheses. The general statements about the necessity of escape also exceed the theorems, including in the manuscript's own delay model. The numerical companion implements much of the mathematics faithfully, but its sampling interval disagrees with Table 4 and its verification coverage is overstated. The retained results justify further work on the mathematical models, while leaving the feasibility of a physical hydrogen receiver unresolved.

## 2. Claims

I inspected all six supplied sources, including the manifest, both representations of the paper, and all three Python files. The theorem numbers below follow the extracted PDF.

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The proposed device has matched couplings, fixed supports, restricted photon bands, three participating levels, excitation-conserving interactions and a protected intermediate level. | ASSUMED | §§2, 5, 7, 9 | Explicit premises. They remove important physical loss mechanisms and impose a special propagation architecture. No construction of such a host is supplied. |
| C2 | The uniform infinite line transfers energy with the stated early signs, a quarter-probability floor and a limiting half-share. | PROVED | Theorem 1, Lemma 2 | For \(N\ge1\), \(D=N+1\), \(J>0\), \(0<\Delta<E\), all links equal to one, the specified one-excitation configurations and initial state \(\lvert0\rangle\). The proof is sound. |
| C3 | A single weakened link in either red arm produces the exact exit law, including independence of the transmitted amplitude from mirror position. | PROVED | Theorem 3, equations (6)–(14) | Under C2's preparation and geometry, with exactly one modified link \(0\le\kappa\le1\), at \(m\ge D\) or its reflected left-arm counterpart. The other arm remains open. The amplitude and probability results hold. The scattering convention needs clarification. |
| C4 | Finite closed devices recur, and finite arms approximate the unlimited line for a bounded observation interval. | PROVED | Proposition 4 | Part 1 requires a fixed self-adjoint Hamiltonian on a finite-dimensional space and norm-bounded observables. Part 2 requires the open matched line, both arms truncated after \(M\) cells, the original initial state and \(x\ge0\). The stated error compares against the restricted infinite-line state. |
| C5 | Allowing both transitions in each mode preserves the matched solution uniformly for all time in the weak-coupling limit. | PROVED | Theorem 5, Corollary 6(1),(2),(4) | Fixed \(N,E,\Delta\), fixed real continuous \(r_{cd}\) on a common detuning interval with \(r_{cc}(0)=1\), the specified contact and photon operators, initial \(\lvert A;0\rangle\), open arms or one fixed mirror with \(\kappa<1\). The argument establishes state-norm convergence uniformly in time, with a threshold depending on the fixed data. The floor, limsup and energy conclusions follow. |
| C6 | At any fixed early scaled time, sufficiently weak coupling preserves all the strict derivative signs of Theorem 1(2), including every \(Q_n\). | ARGUED | Corollary 6(3) and its attempted proof | False for simultaneous control over all \(n\ge0\). The proof establishes the claim for each fixed cut, and jointly for any prescribed finite collection of cuts. The atomic derivative conclusions survive. |
| C7 | The discrete delay model has a sharp first response, an explicit positive escape floor, and the stated conditional sealed-exit behavior. | PROVED | Theorem 7, equations (25)–(30) | Common real contact angle with \(s\ne0\), \(P,R>0\), \(2P+R\le1\), positive integer delays, unit-modulus phases, \(0\le\beta_i\le1\), initially empty paths, only A excited, and orthogonal outgoing packets. Part 3 additionally needs \(Q>0\) or \(\beta_A<1\). Part 4 includes emptying of B's upper level in the property being characterized. All four parts hold. |
| C8 | The selected Dirac hydrogen states have strictly positive, continuous transverse current matrix elements for both transitions. | PROVED | Proposition 8, equations (31)–(34) | Fixed Coulomb center, specified stretched states, axial circular polarization, centered standing wave, \(0<\alpha\le0.01\), \(0<k\le0.01\), and the stated radial normalization. The positivity estimates work. |
| C9 | These hydrogen currents give the proposed host coupling ratios and the quoted weakly relativistic branching comparison. | IDENTIFIED | §7, equations (32), (35), Table 5 | The matrix elements support a conditional coupling model. Effective mode normalization, spatial profiles, polarization and the frequency dependence of mode volumes are physical inputs. Spectrally resolved coupling measurements and partial emission rates would test the identification. |
| C10 | Electron antisymmetrization leaves the site-resolved predictions unchanged. | PROVED | Proposition 9 | For orthogonal site spaces, one electron per site, identical site-preserving one-electron couplings, a common field term, and site-preserving symmetric observables. The proof works for the bounded model operators. The general unbounded formulation needs domain qualifications. |
| C11 | Lasting receiver energy requires an escaping red photon, including the introductory exclusion of two-level receivers. | ARGUED | §§1, 9 | False as a general statement. The manuscript proves narrower results under specified dynamical conditions. There are counterexamples involving persistent dark states, including one within its own delay equations. |
| C12 | The numerical companion reproduces the stated numerical experiment and checks every calculated number against the paper. | ARGUED | Reproducibility paragraph, `engine.py`, `fixtures.py`, `check_paper.py` | Many formulas and numerical evaluations agree structurally. The Table 4 sampling interval is demonstrably wrong, some quantities are supplied constants, and many mathematical checks are finite probes or arithmetic identities. Execution was unavailable. |

## 3. Problems

### P0 — Corollary 6(3) makes a false simultaneous sign assertion

**Location.** `main.tex`, §5, Corollary 6(3) and its proof. Extracted PDF, pp. 10–13.

The corollary imports the signs of Theorem 1(2), which explicitly include

> \(\dot Q_n>0\ (n\ge0)\).

Its proof obtains, after division by \(J\), an error bounded by

\[
2(2+\tfrac52b)\|\psi-\phi\|+2\delta.
\]

This tends to zero uniformly in the projection. The matched positive current at a fixed early \(x\) is

\[
F_n(x)=2\mathcal J_n(2x)\mathcal J_{n+1}(2x).
\]

Its infimum over \(n\ge0\) is zero. The proof therefore cannot choose a common \(J_*\) from the strict positivity of the individual limits.

There is an actual counterexample, even with polynomial frequency dependence.

Take \(N=1\), \(D=2\), open arms, and

\[
r_{00}=1,\qquad r_{01}=r_{10}=0,\qquad
r_{11}(y)=1+(y/\Delta)^2.
\]

These functions satisfy every mathematical hypothesis of Theorem 5. The matched configuration subspace remains invariant.

Number the cells of B's red arm locally by \(1,2,\ldots\), and write \(A=S-S^\dagger\), where \(S\) is the unilateral forward shift. The free scaled propagation generator is \(A\). Since \(h/J=iA\),

\[
r_{11}(h)e_1=(1+\lambda)e_1-\lambda e_3,
\qquad \lambda=(J/\Delta)^2.
\]

The negative sign follows from \(A^2e_1=e_3-e_1\).

Let \(b(x)\) be B's upper amplitude after removal of the central phase. Its short-time expansion is

\[
b(x)=x^2/2+O(x^4),\qquad b'(x)=x+O(x^3),
\]

uniformly for small \(\lambda\). The leading coefficient follows from the two guide hops. The generator is bounded and bipartite.

Define

\[
T_{n,a}(x)=\int_0^x
(e^{(x-u)A})_{na} b(u)\,du.
\]

The amplitude in arm cell \(n\) is

\[
z_n=(1+\lambda)T_{n,1}-\lambda T_{n,3}.
\]

For \(m=n-a\ge0\), the shortest propagation path has \(m\) positive hops. A path with \(2j\) extra hops has at most \(\binom{m+2j}{j}\) possibilities. Consequently, uniformly at small \(x\),

\[
T_{n,a}(x)=
\frac{x^{m+3}}{(m+3)!}
\left[1+O\!\left(\frac{x^2}{m+1}\right)\right],
\]

\[
T'_{n,a}(x)=
\frac{x^{m+2}}{(m+2)!}
\left[1+O\!\left(\frac{x^2}{m+1}\right)\right].
\]

The derivative estimate follows by moving the derivative onto \(b\), using \(b(0)=0\).

Fix a sufficiently small \(x_0>0\). For a large arm index \(L\), set \(d=L+2\) and choose

\[
J=\frac{\Delta x_0}{d-1}.
\]

These couplings tend to zero. At \(x=x_0\),

\[
\frac{z_L}{x_0^d/d!}
=-\frac1{d-1}+O(x_0^2/d),
\]

\[
\frac{z'_L}{x_0^{d-1}/(d-1)!}
=\frac1{d-1}+O(x_0^2/d).
\]

The leading product is negative. The sum of the absolute products \(|z_nz'_n|\) for \(n>L\), divided by the same two factorial prefactors, is \(O(x_0^2/d^2)\), from the extra factorial suppression at each successive cell. Thus

\[
\frac{Q'_{D+L-1}(x_0)}
 {2(x_0^d/d!)(x_0^{d-1}/(d-1)!)}
=
-\frac1{(d-1)^2}+O(x_0^2/d^2)<0
\]

for sufficiently small fixed \(x_0\) and large \(L\).

This contradicts the simultaneous assertion at arbitrarily weak couplings. It does not contradict Theorem 5.

**Fix.** State that \(x\) and the cut \(n\) are fixed before choosing \(J_*\), or restrict the assertion to finitely many cuts, such as \(0\le n\le D\). Preserve the atomic derivative results. Add a regression test with a quadratic frequency-dependent contact.

### P0 — The unconditional escape criterion is stronger than Theorem 7 and fails in its own model

**Location.** `main.tex`, §§1, 6, 9. Extracted PDF, pp. 2, 14–15, 18–19.

The introduction states

> “The second atom has a lasting gain exactly when its red light has a way out.”

The conclusion states

> “The gain goes entirely to B when only B has an exit, and it fades completely when B's exit is sealed.”

Theorem 7(4) proves a different equivalence, with the explicit condition

> “B's \(3p\) level empties while \(S_B\) has a positive limit”.

Part 3 requires an additional outlet to prove complete drainage.

The distinction matters. Consider the admissible delay parameters

\[
\begin{gathered}
c=0,\quad s=1,\quad P=\tfrac14,\quad
R=\tfrac12,\quad Q=0,\\
D=\ell_A=\ell_B=1,\quad
\beta_A=\beta_B=1,\quad
\xi=1,\quad \eta_A=\eta_B=-1.
\end{gathered}
\]

Both red exits are sealed. The internal state consists of \((e_i,a_i,b_i)\) at the two atoms. A stationary solution has

\[
z_A=1,\quad z_B=-1,\qquad
e_i=z_i/2,\quad a_i=-pz_i,\quad b_i=-rz_i/2.
\]

Substitution into (25) and (27) verifies every sign. Both exterior outputs vanish. This eigenvector has squared norm \(5/4\) and overlap \(1/2\) with the specified initial state, giving projection coefficient \(2/5\).

For completeness, the finite internal evolution is a contraction by (26). A unit-modulus eigenmode must have zero exterior output. For an eigenvalue \(\mu\), the guide equations then give \(z_{\bar i}=-\mu z_i\), so a mode with nonzero \(z\) requires \(\mu^2=1\). Here \(z_i=e_i+e_i'\), which excludes \(\mu=-1\) for nonzero \(z\). The remaining \(-1\) modes are local \(z=0\) modes, and the one at B has zero initial projection. All other components decay.

The resulting receiver limits are

\[
|e_B|^2\longrightarrow\frac1{25},
\qquad
S_B\longrightarrow\frac1{50}.
\]

B retains energy despite its sealed red exit. Its upper level remains occupied, precisely the case excluded by Theorem 7(4).

Moreover, the universal half-share wording cannot cover the delay model. The manuscript's own fully open example gives \(S_B\) approximately \(0.0325\).

**Fix.** Define the escape criterion as positive limiting intermediate-level storage **with an empty receiver upper level**. State the extra-outlet hypothesis wherever complete drainage is claimed. Restrict the exact fractions and source-closure design rule to the matched line. Distinguish energy trapped in a persistent mode from completed transfer after radiative relaxation.

### P0 — Table 4 reports the wrong sampling interval

**Location.** `main.tex`, Table 4 caption and subsequent drift statement. `fixtures.py`, `full_row`. `check_paper.py`, `formulas`.

The caption says

> “The equations were integrated for \(0<Jt\le40\) and read at \(640\) times. Extremes are over those readings.”

The code uses

```python
fine = 2 * math.pi / inverse / 8
for k in range(1, 81):
    v, x = host.advance(v, 0.5 * k - x), 0.5 * k
    for j in range(8):
        if j:
            v, x = host.advance(v, fine), x + fine
```

The final seven readings lie beyond \(40\). The actual maximum scaled time is

\[
x_{\max}=40+\frac{7\pi}{4(\Delta/J)}.
\]

| \(\Delta/J\) | Actual maximum \(Jt\) |
|---:|---:|
| 20 | 40.274889 |
| 40 | 40.137445 |
| 80 | 40.068722 |
| 160 | 40.034361 |

There are 633 readings within the stated interval. The distance maximum, storage minimum, interaction maximum and drift all include the extra readings.

The checker also applies an early-time bound evaluated at \(x=40\) to the overall computed distance maximum.

I could not determine whether any displayed rounded extrema change after correcting the grid. The discrepancy in the stated experiment is certain.

**Fix.** Use a grid wholly within the claimed interval and regenerate the table and drift results, or report the actual sampling scheme and its coupling-dependent endpoint. Record and test the complete grid, including its maximum. State the finite-arm length of 130 cells used in this calculation.

### P0 — The blanket exclusion of autonomous two-level storage is false

**Location.** `main.tex`, §1, second paragraph.

> “If each atom has only two levels, the answer is no.”

Reversibility of an exchange does not imply decay of every initially accessible excitation. The manuscript supplies no hypothesis excluding dark or bound states.

An elementary counterexample uses two identical two-level atoms with equal coupling to a common semi-infinite chain. Write

\[
|+\rangle=(|eg\rangle+|ge\rangle)/\sqrt2,\qquad
|-\rangle=(|eg\rangle-|ge\rangle)/\sqrt2.
\]

Let the symmetric state be the endpoint of a matched semi-infinite chain, with hopping \(J\), and let the antisymmetric state be decoupled at the same central energy. The original atomic couplings to the common endpoint are equal.

The endpoint survival amplitude is the manuscript's own \(g_1(x)\), which tends to zero. From \(|eg\rangle\), the amplitude at \(|ge\rangle\), up to the common phase, is

\[
\frac{g_1(x)-1}{2}.
\]

B's excitation probability tends to \(1/4\), while every fixed photon position empties.

**Fix.** Restrict the opening assertion to a specified two-level model with decaying atomic amplitudes, or explain that a third level provides one mechanism for irreversible-looking storage in a reversible system. Remove the general impossibility claim.

### P1 — The physical interpretation of the weak-link scattering parameter needs qualification

**Location.** `main.tex`, §4, equations (6)–(7) and surrounding prose.

For the basis used in (1), a plane wave \(e^{ikn}\) has dispersion

\[
E+2J\sin k.
\]

The band center occurs at \(k=0,\pi\). The transmission formula using \(\sin^2 k\) and the center \(k=\pi/2\) use the conventional real-hopping gauge. Rephasing by \(i^n\) gives that gauge and shifts the wave number accordingly.

The positive center reflection amplitude also depends on the chosen phase reference. The reflected probability and its uniform average are well defined.

The further statement

> “So \(\rho\) is the fraction of B's outgoing red light that the mirror returns when that light first reaches it.”

needs a definition of the incident state or flux. The rigorous calculation establishes the net final share for the initial site state. It does not separately define a first-arrival measurement in the coherent evolution, especially when \(m=D\) modifies the atomic contact itself.

**Fix.** State the gauge and reflection reference plane, derive or cite the scattering amplitudes, and define \(\rho\) through its spectral average. Either derive the incident-pulse interpretation or omit the first-arrival phrasing.

### P1 — The hydrogen and positive-frequency claims require narrower physical scope

**Location.** `main.tex`, abstract, §§5, 7, 9.

The abstract says

> “In hydrogen both transitions couple to every mode.”

Proposition 8 establishes positivity for one specified family of axial, circularly polarized standing waves. Other polarizations, nodes, and angular configurations are outside its hypotheses. The restricted family is acknowledged later, but the abstract's universal assertion is inaccurate.

Equation (32) additionally requires the assumed frequency normalization, effective mode-volume behavior, and identification of the mode's spatial wave number with its frequency in the chosen units. A structured host need not have the free-space relationship between these quantities.

The claim that the line has positive-frequency bands also requires

\[
2J<E-\Delta
\]

for the full red photon band to be strictly positive. The mathematical line theorems allow arbitrary \(J>0\).

**Fix.** Qualify the mode family in the abstract, state the additional host assumptions leading to (32), and separate the mathematical parameter range from the positive-frequency physical range. An experimental test would measure the two transition matrix elements at each selected band, together with the contact spectral densities and bandwidths.

### P1 — The lifetime discussion does not establish an operational parameter window

**Location.** `main.tex`, §7, “How long is lasting?”, and §9.

The comparison of the quoted lifetime with the transit time is arithmetically reasonable. For the supplied rate, requiring \(2(N+2)/J\) to be much shorter than the lifetime gives \(J\gg16.458(N+2)\) per second. The manuscript's rounded comparison with \(20(N+2)\) is reasonable.

The additional assertion that the plateau opens at the same delay in a host with unsuppressed decay is heuristic. Neither Hamiltonian includes that decay.

There is also a large quantitative gap between Theorem 5's existence proof and the illustrated coupling values. Using its printed sufficient constants for \(N=4\), \(\varepsilon=1/16\), even \(b=1\) requires

\[
L\ge16384,\qquad
x_1\ge[1024L(5+2L)]^2>3\times10^{23}.
\]

The early bound then demands a sufficient \(J/\Delta\) of order \(10^{-27}\) or smaller. This is a measure of the proof's conservatism. It gives no evidence that the actual system requires such a small coupling.

**Fix.** Label the lifetime comparison as a conditional scale estimate. Supply a quantitatively useful perturbation bound or a controlled finite-time calculation including decay before asserting an operating window.

### P1 — The verification script checks substantially less than its description suggests

**Location.** `check_paper.py`, especially `formulas`, `enclosure`, `examine`, and `compare`. `fixtures.py`, `full_row` and `circuit_rows`.

The companion has useful independent calculations, but several purported checks are weak.

- The early-error test is vacuous over the listed coupling grid. Even at \(\Delta/J=160\), its right-hand bound exceeds \(4.7\), while two unit vectors have distance at most two.
- The contact-norm test checks sampled interaction expectations. These cannot establish an operator-norm bound.
- The pulse-integral test evaluates `2 * 4 * 2 == 16`.
- No supplied test checks Corollary 6(3)'s derivative signs. `FullHost.readings` even restricts its position cuts to \(0,\ldots,D\).
- The full-host fixtures use frequency-independent ratios. The main uniform approximation theorem allows arbitrary fixed continuous detuning dependence.
- The circuit fixtures contain no \(Q=0\) example with both exits sealed. They also share one contact angle, guide phase and pair of channel weights.
- The fully open circuit's quoted limit is a finite-step result without a reported residual-weight enclosure.
- The comparison routine enforces the documented factor-of-ten tightness requirement only for `cut`, despite its general description of ceilings.

The companion's internal comparisons are useful consistency checks. They cannot certify the all-time statements or every hypothesis in the manuscript.

**Fix.** Add nonvacuous numerical comparisons, operator-action checks, derivative tests, frequency-dependent contacts, closed-loop persistent-mode cases, and residual bounds for claimed numerical limits. Describe the tests according to what they actually verify.

### P1 — Input provenance and reproducibility are overstated

**Location.** `main.tex`, §§1, 7, Reproducibility. `engine.py`, `fixtures.py`, `check_paper.py`.

The manuscript says

> “The numerical companion evaluates every number in the tables, the text and Figure 3 from the equations above.”

The supplied code includes hard-coded observational or conventional inputs, including `TABULATED`, `PROTON`, the conversion factor `1239.841984`, the two decay-rate quotations, and the limiting dipole fractions.

Some are correctly identified as inputs in the manuscript. Others are covered only indirectly by a caption or code comment. `fixtures.py` assigns a single calculated provenance mark to the entire output, including its input block. `check_paper.py` largely checks the number of provenance macros rather than the provenance of each quantity.

The reduced-mass wavelength adjustment is a leading approximation, and the air and vacuum wavelengths are different observational quantities. Their distinction is stated, but the precision and provenance of the mass correction should be specified.

The branch-rate identification in (35) also needs the frequency-dependent mode density and angular integration appropriate to the emission problem. Equation (32) alone describes a normalized individual mode.

**Fix.** Separate calculated quantities, measured inputs, exact unit conventions, asymptotic formulas and quoted literature values. Give the provenance of each dimensional constant. Describe the assumptions behind the branching-rate factor and state that the wavelength adjustment is approximate.

### P1 — Proposition 9 needs operator-domain hypotheses in its general formulation

**Location.** `main.tex`, §8, Proposition 9.

The orthogonality and exchange argument is correct. For general unbounded \(\mathsf h,\mathsf f,\mathsf O\), however, formal commutation and site preservation do not by themselves establish that the sum is self-adjoint, that its unitary evolution reduces the required subspaces, or that the stated expectations exist.

**Fix.** State the proposition for bounded operators as used here, or require self-adjointness of the full Hamiltonian, invariant reducing subspaces and exchange-compatible domains. Specify that the observable expectations are taken on their domains.

### P1 — Some numerical accuracy claims lack the necessary error accounting

**Location.** `engine.py`, `chain`, `Line`, `FullHost.distance`. `fixtures.py`, `full_row`.

The chain integrator's comment says that order eight leaves \(h^9/9!\) per step. The leading remainder includes the ninth power of the generator norm. For the specified chains, \(\|A\|\le2\), so a safe bound is based on \((2h)^9/9!\), with the appropriate remainder estimate.

The `Line` implementation truncates both the Bessel recurrence and infinite tails. `FullHost.distance` compares against the line restricted to its retained cells and omits the omitted line probability from the full-space norm. The terminal edge-weight check in `full_row` is useful evidence of small truncation effects, but it is not an all-window norm-error bound for the full host.

No specific displayed rounded number is shown wrong by these observations.

**Fix.** Correct the Taylor-remainder comment, document the restricted-state comparison, and supply convergence checks under enlargement of the arms, Bessel cutoffs and propagation order.

### P2 — Normalization, terminology and packaging

**Locations.** `main.tex`, §§5 and 7. `engine.py`, `fixtures.py`, `check_paper.py`.

- The blue hydrogen estimate exceeding \(5.99\) is for the integral after stripping its positive factor \(\alpha/(1+\gamma)\). State this explicitly. The companion's `current_floor` already describes the stripped quantity.
- The open-arm comparison pulse in §5 is written without the common phase \(e^{-iEt}\). The estimates use absolute values and remain correct. State the rotating-frame convention.
- The small component of \(3p\) is unnecessary for the angular numerator but necessary for its normalization. The code supplies it. Including it in the manuscript would make Table 5 easier to reproduce.
- The code retains internal terminology such as “page”, “central price of a page” and `page_probes`. These have no defined physical meaning in the manuscript. Use configuration and central energy.
- The delay code calls the returned amplitude `rho`, while the manuscript uses \(\beta\) for that quantity and \(\rho\) for the line's averaged reflected probability. The formulas are implemented consistently, but the names invite confusion.
- The manifest presents the Python files at one level, while the checker defaults to a `model/fixtures.json` location. Supply the intended directory layout and regeneration instructions.

I found no Lean or proof-assistant references and no clear AI-generated project commentary in the manuscript. The house-style package and institutional names are explicit. No list of forbidden brand strings was supplied, so I cannot classify those names as violations.

## 4. What is solid

### 4.1 Independent rederivation of the open-line solution and quarter floor

Removing \(e^{-iEt}\) from (1) gives

\[
\frac{d u_n}{dx}=u_{n-1}-u_{n+1}.
\]

The two factors of \(i\) in the Schrödinger equation give the positive left-neighbor term and negative right-neighbor term. The derivative identity for \(\mathcal J_n(2x)\) gives precisely this equation, including the factor two from its argument. The initial condition and bounded generator give uniqueness.

The normalized probability outside \([-D,D]\) is

\[
1-b_D,\qquad
b_D=u_0^2+2\sum_{k=1}^D u_k^2.
\]

Reflection symmetry therefore gives \(p^B_{2s}=(1-b_D)/2\).

For the decay lemma, put \(q_n=u_{n+1}^2-u_nu_{n+2}\). The recurrence gives

\[
x(q_n-q_{n+1})=u_{n+1}u_{n+2}.
\]

Consequently,

\[
\begin{aligned}
f_n&=xq_n+\tfrac14(b_n+b_{n+1}),\\
f_{n+1}-f_n
&=\tfrac12(u_{n+1}-u_{n+2})^2\ge0.
\end{aligned}
\]

At fixed \(x\), square summability gives \(q_n\to0\) and \(b_n\to1\). Thus \(xq_n\le1/2\). Eliminating \(u_{n+2}\) yields

\[
q_n=u_n^2+u_{n+1}^2-\frac{n+1}{x}u_nu_{n+1}
\ge\frac12(u_n^2+u_{n+1}^2)
\]

when \(x\ge n+1\).

Summing the resulting pair bounds gives

\[
b_D=
\sum_{n=0}^{D-1}(u_n^2+u_{n+1}^2)+u_D^2
\le\frac{D+1}{x}.
\]

For \(x\ge2(D+1)\), this gives \(p^B_{2s}\ge1/4\). For fixed \(D\), it also proves the limiting half-share.

The current identity is

\[
(u_n^2)'=2u_{n-1}u_n-2u_nu_{n+1}.
\]

The alternating-series bounds on the specified early interval make the rightward currents positive. At A the two outgoing currents have equal magnitudes, so \(E_A'=-(2E-\Delta)F_0\). At B, \(u_{D-1}>u_{D+1}>0\) gives the claimed positive derivatives.

**Finding.** Every sign, index, normalization and factor in this proof checks out. The exact scope is the uniform, matched, infinite line.

### 4.2 Independent rederivation of the mirror share

Write \(q=\kappa^2<1\). The manuscript's geometric construction gives

\[
v_k+qv_{k+2}=g_k,\qquad
u_m=v_{m+1},\qquad
u_{m+1}=\kappa v_{m+2}.
\]

At the modified link the outgoing probability current is therefore

\[
2\kappa u_mu_{m+1}
=2qv_{m+1}v_{m+2}.
\]

I checked the matching equations at \(m,m+1,0\), the interior alternating sums, and the negative-index reflection. The boundary terms have the required signs.

The decay lemma implies \(|g_k(x)|\le kx^{-3/2}\) for \(x\ge k+1\). Together with boundedness on finite intervals, this makes each \(g_k\) integrable. The weighted geometric sums converge in \(L^1\) for \(q<1\), and boundedness supplies \(L^2\) as well. This justifies the boundary Laplace transforms and Plancherel calculation.

The bounded solution of the transformed recurrence is

\[
\widehat g_k=\mu^k,\qquad
\mu=\frac{\sqrt{s^2+4}-s}{2},
\qquad
\widehat v_k=\frac{\mu^k}{1+q\mu^2}.
\]

Taking the root continuous from positive real \(s\), the boundary value inside the band is \(\mu=e^{i\varphi}\), with \(\omega=-2\sin\varphi\). Outside the band its real part vanishes.

The required integral becomes

\[
\begin{aligned}
I
&=\int_0^\infty v_{m+1}v_{m+2}\,dx\\
&=\frac1\pi\int_{-\pi/2}^{\pi/2}
\frac{\cos^2\varphi}
{1+2q\cos(2\varphi)+q^2}\,d\varphi\\
&=\frac1{4\pi}\int_{-\pi}^{\pi}
\frac{1+\cos\theta}
{1+2q\cos\theta+q^2}\,d\theta\\
&=\frac{1}{2(1+q)}.
\end{aligned}
\]

The factors \(1/(2\pi)\) from Plancherel, \(2\cos\varphi\) from the frequency Jacobian, and \(1/2\) from the final angle substitution are all accounted for.

Therefore

\[
S=2qI=\frac{q}{1+q}
=\frac{1-\rho}{2}.
\]

The open endpoint \(q=1\) is covered separately by Theorem 1, avoiding an invalid use of absolute geometric convergence at that endpoint. Reflection gives the left-mirror complement.

**Finding.** The exact exit law and its mirror-position independence survive detailed checking. They apply to the specified one-defect Hamiltonian.

### 4.3 The all-time weak-coupling argument is substantive

Theorem 5 deserves particular credit on mathematical grounds.

A wrong emission changes central energy by \((d-c)\Delta\). Multiplying the channel by \(1/((c-d)\Delta)\) gives the required negative commutator. With \(R=Y-Y^\dagger\),

\[
[Z,R]=-(X_{\mathrm{wr}}+X_{\mathrm{wr}}^\dagger).
\]

The two endpoint errors contribute \(4bJ/\Delta\). The remaining product estimate is

\[
(\|V\|+\|W\|)\|R\|
\le (12b+5b^2)J^2/\Delta.
\]

These reproduce (21).

The late-time comparison is the crucial additional step. On matched photon configurations the operator \(F\) cancels the absorption error by the real functional calculus of \(h\). The restriction \(\delta\le1/10\) guarantees invertibility, and the matched emission residual satisfies

\[
\max_{0.9\le r\le1.1}|r-r^{-1}|<1/4.
\]

The remaining residual is controlled by the two upper-state amplitudes.

For the open line, the translated comparison pulse cancels the slow leading tail. Summing the four-step recurrence yields

\[
|u_n-u_{n+4j}|
\le(2nj+4j^2)x^{-3/2}.
\]

The integrated residual is then at most

\[
16bL(D+2L)x_1^{-1/2}.
\]

The choice order \(L\), then \(x_1\), then \(J_*\) is legitimate. No exchange of nonuniform time and coupling limits is hidden here. For a fixed mirror with \(\kappa<1\), the previously proved integrability suffices directly.

**Finding.** Theorem 5 is valid as a uniform state approximation. Its assumptions are restrictive but explicit. Corollary 6(1),(2),(4) and the fixed-cut version of (3) follow. The manuscript correctly disclaims an exact fixed-\(J\) limiting half-share.

### 4.4 The discrete delay theorem

The local conservation identity follows by rotating the bright component and leaving its orthogonal complement unchanged. The outgoing bright-channel weights sum to \(2P+R+Q=1\).

At the first arrival, \(a_B=p\xi s\), \(b_B=0\). Hence

\[
e'_B=-s^2P\xi,\qquad
y_B=r(c-1)P\xi s.
\]

Squaring gives both printed first-response probabilities with the correct step offset.

For the escape floor,

\[
s(z_i+j_i)=e_i-ce_i'
\]

is exact. The geometric test sequence \(sc^n\) has unit squared norm because \(s^2=1-c^2\). The return-path shift supplies \(c^{\ell_i}\), and the round trip supplies \(c^{2D}\). Eliminating the weighted amplitudes yields exactly the numerator and denominator powers in (29).

In the sealed resonant case, the alternating transformation gives

\[
s(\mathsf e_{n+1}-\mathsf e_n)=-(1+c)\mathsf z_n.
\]

The change of the moving sum of \(\mathsf y\) equals \(r\mathsf z_n\) at resonance. The proposed conserved combination therefore has zero increment. Its initial value at B is zero. The coefficient

\[
(1-c)r^2+(1+c)\ell
\]

is strictly positive under \(s\ne0\). This establishes the drainage result under Part 3's outlet condition.

The open example's lower bound is independently reproduced as

\[
\frac{(1/4)(1/4)^2}{(1+(1/4)^2)^2}
=\frac4{289}\approx0.0138408,
\]

consistent with the printed \(0.0138\).

**Finding.** The theorem, including its conditional converse and resonance argument, is sound. The broader prose needs correction.

### 4.5 Hydrogen positivity and limiting coefficients

The spin lowering operation contributes \(\sqrt2\), and the relevant angular component contributes \(\sqrt{2/3}\), giving \(2/\sqrt3\). The angular density produces

\[
w(y)=\frac32\int_0^1(1-v^2)\cos(yv)\,dv,
\]

with \(w(0)=1\). Its quadratic lower bound has coefficient \(1/10\), as stated.

The moment recurrence follows from the gamma integral. The polynomial with two sign changes in the \(2s\) calculation is treated correctly by bounding the positive terms below and the negative term above. The printed interval estimates suffice for strict positivity.

I also rederived the limiting normalization constants using the supplied radial functions. At \(\alpha\to0\), with \(k=O(\alpha)\),

\[
\mathcal N_{1s}\to\tfrac14,\qquad
\mathcal N_{2s}\to32,\qquad
\mathcal N_{3p}\to\tfrac{19683}{2}.
\]

The two radial numerator integrals after division by \(\alpha\) tend to

\[
I_1=\frac12\int_0^\infty r^3(12-2r)e^{-4r/3}\,dr
=\frac{729}{128},
\]

\[
I_2=\int_0^\infty r^3(2-r/2)(12-2r)e^{-5r/6}\,dr
=\frac{186624}{3125}.
\]

Substitution gives

\[
\frac{4I_1^2}{3\mathcal N_{1s}\mathcal N_{3p}}
=\frac9{512},
\qquad
\frac{4I_2^2}{3\mathcal N_{2s}\mathcal N_{3p}}
=\frac{147456}{9765625}.
\]

The quoted frequency-weighted ratio is correspondingly

\[
\frac5{32}\frac{147456}{9765625}\frac{512}{9}
=\frac{2^{18}}{5^9}
=0.134217728.
\]

**Finding.** The radial signs, angular factor, limiting normalization and rational arithmetic hold. The free-emission interpretation needs its stated physical qualifications.

### 4.6 Other checked results and source correspondence

- The compactness proof of finite-dimensional recurrence is correct. The finite-arm Duhamel estimate has the right boundary indices and factorials. At \(N=4,M=130,x=40\), it gives approximately \(2.7\times10^{-13}\), consistent with the printed ceiling.
- The early \(N=4,x=1/2\) tail begins with \(\mathcal J_5(1)^2\). Including the next orders gives approximately \(6.28\times10^{-8}\), consistent with the printed figure.
- The orthogonal-site antisymmetrization is an isometry with the correct \(1/\sqrt2\) factor. The cross terms vanish under the stated site-preservation assumptions.
- `engine.py` implements the line amplitudes, central detunings, Hermitian contact terms, field hopping signs, delay storage weights, and hydrogen moment recurrence consistently with the displayed formulas.
- The line integrator uses a separate propagation method, and the hydrogen radial quadrature provides a useful independent evaluation of the radial numerator. The two current calculations share the same radial states and normalization.
- The manuscript and extracted PDF agree on the substantive theorem statements, formulas and displayed tables inspected. I found no unresolved internal citation key or missing theorem reference by inspection.
- The standard Bessel identities and Dirac radial solutions are expressly attributed. The manuscript also identifies weak-link scattering as textbook material. A specific scattering citation would improve the attribution. I found insufficient evidence to allege misappropriation of a standard result.

## 5. Confidence

The probabilities concern the claims as stated in Section 2. For stipulated assumptions, the probability concerns whether the manuscript actually imposes them. It does not estimate the chance of constructing the device.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 100% | The central idealizations are expressly imposed. |
| C2 | 99.9% | Independent solution, current and decay-bound checks agree. |
| C3 | 99.8% | Boundary matching and the full spectral integral check out. |
| C4 | 99.9% | Compactness and the integrated boundary-source estimate are straightforward and correct. |
| C5 | 99% | The early intertwining estimate and integrable late comparison close the uniform-time argument. |
| C6 | 0% | The polynomial-contact counterexample defeats simultaneous positivity over infinitely many cuts. |
| C7 | 99.8% | The conservation law, weighted-sequence bound and resonant invariant hold with the stated hypotheses. |
| C8 | 99.7% | Independent angular, interval and limiting radial calculations support the proposition. |
| C9 | 95% | The conditional coupling and branching calculations are consistent, provided the necessary mode and emission assumptions hold. |
| C10 | 99.9% | The bounded orthogonal-site statement follows directly from exchange symmetry and orthogonality. |
| C11 | 0% | Explicit persistent-mode counterexamples defeat the general necessity claim. |
| C12 | 0% | The actual Table 4 grid contradicts the printed sampling interval. |

**Work as a whole — 0%.** This number means the probability that all central scientific assertions and numerical experiment descriptions in the supplied version are correct simultaneously. The explicit counterexamples and the sampling discrepancy settle that question. The narrowed acceptance verdict concerns the independently surviving theorems.

## 6. What would change my mind

### Toward full acceptance

1. Correct Corollary 6(3) with explicit cut-dependent quantifiers and retain the genuine atomic sign results.
2. State the escape criterion with its upper-level and outlet conditions. Include the fully sealed persistent-mode case and remove the universal two-level exclusion.
3. Correct the numerical grid, regenerate the results, and provide the generated fixtures and a reproducible execution procedure.
4. Add meaningful tests of frequency-dependent contacts, derivative signs, finite-arm convergence, circuit resonance and residual storage.
5. Qualify the hydrogen mode identification and supply the missing physical normalization and rate assumptions.
6. For an engineering upgrade, demonstrate a feasible combined bandwidth, coupling, propagation-loss and protected-level lifetime regime, with quantified tolerances for mismatch and additional decay channels.

### Toward rejection of the retained theory

- A failure of the mirror amplitude matching equations or an independent spectral calculation producing a different asymptotic share under exactly the same one-link hypotheses.
- A counterexample to Theorem 5 with fixed continuous contact functions and fixed geometry, exhibiting a nonvanishing state-norm discrepancy along \(J\to0\).
- A delay-model trajectory satisfying every hypothesis of Theorem 7 and violating its positive escape floor or its conditional drainage conclusion.
- An independent radial calculation demonstrating a normalization error or a zero of either selected hydrogen matrix element inside the claimed rectangle.

Experimental failure of a proposed host would principally change the engineering assessment. It would undermine the mathematical results only if the experiment actually implemented their stipulated Hamiltonian and preparation to controlled accuracy.

## 7. Not checked

- I could not execute the Python files, regenerate fixtures, or independently reproduce all 78 tagged entries and 966 plotted coordinates. This requires a Python runtime and the intended file layout. No generated `fixtures.json` or README was supplied.
- I could not determine whether correcting Table 4's seven extra samples changes any displayed rounded extremum.
- I could not certify the numerical truncation and floating-point error of the full-host propagations, the reported \(10^{-12}\Delta\) drift, or the resonant circuit's \(10^{-30}\) ceiling. These require execution, convergence studies and preferably higher-precision comparisons.
- I could not verify the manifest hashes or inspect the rendered PDF graphics. The supplied extracted text permits comparison of content, but it does not preserve all graphical and typographical information.
- I could not verify external DOI targets, bibliographic accuracy, the exact content of the cited publications, the quoted NIST entries, decay-rate measurements, or the specific attribution to Lee. The underlying publications or accessible source records would be required.
- I could not establish historical novelty or priority for the Bessel bound, mirror amplitude formulas, uniform approximation technique or delay-model invariant. That requires a literature review beyond the supplied sources.
- I could not verify that a passive physical host can simultaneously realize the required hydrogen mode profiles, matching, long arms, suppressed competing transitions, negligible loss and protected \(2s\) lifetime. A specified host design, electromagnetic mode analysis and experimental characterization are needed.