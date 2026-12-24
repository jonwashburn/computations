<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T06:47:38.444882+00:00, input_sha256=1f5b1628e0e8c4a22bbdba10c0ed57063ecc52b09c71e25bd79bba097f9ee43f -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: BUILD ON

The manuscript establishes sound conditional bounds on finite conserved webs, a conditional rigidity theorem for an axial strip, an explicit family of yo-yo solutions, and several exact obstructions to generating their energy profile. The principal proofs survive independent reconstruction, and I found no numerical discrepancy between the three marked tables and the supplied computational results. The most important qualification is that the ordinary-web theorem excludes sustained **positive time-averaged light energy**, while spatially confined light of indefinitely diminishing energy remains possible even within the stated ordinary class. The manuscript also leaves the physical identification of its mathematical carriers and the mechanism selecting successive tensions unresolved. The verification package is useful for developing and testing these conditional models, subject to the coverage limitations below.

## 2. Claims

The classifications distinguish mathematical implications from the physical premises on which they depend.

| No. | Claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | The exposure-deficit calibration determines invariant mass, the Gram matrix represents physical energy-momentum, determinant weights govern contacts, and the standing response measures darkness at the specified optical scale. | IDENTIFIED | `main.tex` §§1, 3.1–3.3, Eqs. (1), (12)–(15) | The mass formula assumes \(W,\Delta\ge0\). The optical response assumes \(q=m^2>0\). The Gram identification assumes a finite two-column holding, with positive determinant for the probability law. The algebra is consistent. The physical identifications are imported, with no independent evidence supplied here. Independent mass, momentum, contact-frequency and intensity measurements would test them. |
| C2 | The exact web identities imply the negative-moment floor, ordinary bound, stress-ratio bound and separate-cone bound. | PROVED | §2, Definitions 1–2, Lemma 1, Theorem 1 | Finite directed web in one flat frame, interior conservation, disjoint cuts at \(0,t\), boundary radius \(R\ge0\), future-causal signed boundary flows, designated null edges with \(p_e=c_e\Delta x_e\). The additional stress premise is \(A\ge-\kappa C\). The fraction result needs \(1+\kappa>0,\ Mt>0,\ C\ge0\). The ordinary result needs \(A\ge0\). Separate cones require future-causal flows and displacements on every edge. The calibrated substitution additionally requires zero total spatial momentum, \(t=TM\) and the imported mass identity. All implications hold. |
| C3 | Compatible displacement bundles obey the ordinary bound, and the ordinary and separate-cone bounds admit sharp witnesses. | PROVED | §2, Theorems 2–3 | Theorem 2 adds individual causality and a partition into equal-displacement bundles satisfying Eq. (10). Theorem 3 gives explicit constructions for positive diamond half-duration, positive repetition count, and arbitrary \(M>0,\ t>2R>0\), with separate zero-cut-radius cases. Conservation and saturation check out. The counterflow carrier is permitted by the algebraic definition. Its physical realization remains unspecified. |
| C4 | Spatially separated occupied accounts have positive cross-contact probability, with an exact general-frame formula and a center-frame lower bound. | PROVED | §3.1, Theorem 4 | Finite \(H\in\mathbb C^{V\times2}\) of rank two, determinant-weighted unordered pair selection, two occupied sites for positivity, and a partition for the cut formula. The branch extension assumes a normalized convex mixture with at least one positively weighted split branch. The reduced formula requires \(\mathbf p_1+\mathbf p_2=0\). The proof is complete under those premises. |
| C5 | A passive two-account observer cannot determine the mass-dependent first-dark scale, although distinct underlying readings survive swaps. | PROVED | §3.2, Theorem 5 | Positive determinant, full row swaps or unchanged rows, a common initial record, a common history-dependent joint event-bit kernel independent of the holding, and deterministic record updates using only the record and event-bit observations. Randomized decisions use a common independent seed. The joint mass-blindness premise carries the information-theoretic conclusion. Retention of distinct readings requires interpreting them as quantities permuted with the rows. |
| C6 | Bounded nominally dark schedules are exactly those with a uniform fractional timing and phase margin. | PROVED | §3.3, Definition 3, Theorem 6 | Fixed \(q>0\), \(r_0=0\), nonnegative \(r_n\), exact darkness for every \(n\ge1\), and the assumed two-arm diagnostic with all \(b>0\). The result is correct, including the strict threshold \(I<1/8\). It establishes an error-radius criterion and supplies no feedback dynamics. |
| C7 | Exact saturated integrated strip budgets force uniform axial tension. | PROVED | §4.1, Theorem 7 | \(m,D>0\), symmetric axial stress tensor with zero transverse stresses, finitely many positive-area constant cells totaling \(D^2/2\), pointwise \(e_i+p_i\ge2\lvert j_i\rvert\), exact energy and pressure budgets \(\pm mD/2\), and connectivity through nonzero-normal flux-matching interfaces. The budgets carry the saturation step. The remaining rigidity argument is complete. |
| C8 | Constant traction, the stipulated balance equations and null-tip condition determine the yo-yo solution and its integrated budgets. | PROVED | §4.2, Theorem 8 | \(m,f>0\), symmetric launch \(E(0)=P(0)=m/2\), center-cut energy and impulse balances and \(E=\lvert P\rvert\) throughout the specified interval. The converse assumes prescribed diamond geometry with \(D>0\), Eq. (21), the same launch and reversed return \(P(D)=-E(D)\). The pointwise and integral conclusions follow. The assumed interval deserves clarification. |
| C9 | The relevant on-shell action is additive, equals \(mD\), and contains no junction term or retained pinch state. | ASSUMED | §5, Theorem 9(2), `[Assumed]` in both JSON files | Explicitly stipulated. No variational derivation from an underlying microscopic or continuum action is supplied. The assumed linear dependence on duration already implies the timing degeneracy for fixed mass. |
| C10 | Pinch conservation leaves successive tensions free, fixed-mass trains obey \(2f_nr_{n+1}=1\), and reversible drift can escape. | PROVED | §5, Definition 4, Theorems 9–10 | Common fixed \(m>0\), successive positive tensions and durations, diamond geometry, cut laws, repeated mass initialization, null tips, reversed returns, \(r_0=0\), and \(D_{n+1}=2mr_{n+1}\). The action conclusion additionally assumes C9. The dark examples assume \(q=m^2\), and the reversible map requires \(\lambda>0\). The floor equivalence and infinite-time qualification are correct. |
| C11 | Closed row-unitary holdings cannot supply a separate positive strip, analytic finite Hermitian readouts cannot match a nonconstant affine segment, and differentiable empty amplitudes cannot generate the required onset. | PROVED | §6, Theorems 11–13, Corollary 1 | The holding result assumes finite row-unitary evolution and the stated trace energy. The analytic result requires finite, time-independent Hermitian \(A\) and fixed globally real-analytic \(\Phi\) nonnegative on unitary matrices. The onset result requires \(f,T>0\), norm right-differentiability at zero or finitely many initially empty differentiable amplitudes with fixed weights. The fold result requires \(D>0\) and differentiability of the readout at \(D/2\). All three proofs hold. |
| C12 | Nonanalytic readouts, translating step packets and discrete shifts provide exact triangular observables outside the restricted microscopic classes. | ARGUED | §6.1, `model/engine.py` | The explicit scalar readout and discrete shift are valid. The translation example is valid with an appropriate interval and observation region. The moving-readout and curved-geometry examples identify possible changes of premises. They establish no independent confinement mechanism. |

## 3. Problems

I found **no P0 defect in the numbered mathematical proofs or the reported numerical tables**. There are important scope and verification issues.

### P1. The title admits a stronger interpretation than the ordinary-web theorem establishes

**Location:** `main.tex`, title, abstract, §§1–2 and 7. Also `pdf_text.txt`.

The title says:

> Why Ordinary Flat Exchange Webs Cannot Confine Light

Theorem 1(3) proves the more specific statement:

> no family of ordinary webs can sustain a positive lower bound on time-averaged light energy \(L/t\ge E_0>0\) as \(t\to\infty\)

That distinction matters. Here is an explicit ordinary, individually causal example with light present throughout arbitrarily long confined histories.

Take \(R=1\), two opposite outgoing rays of initial energy one each, and two stationary auxiliary carriers at \(x=\pm1\), each initially carrying four-momentum \((2,0)\). Suppress the transverse coordinates.

At reflection number \(j\ge0\), let the incident ray energy be \(e_j=2^{-j}\). At the right side, make the transition

\[
( e_j,e_j)\longrightarrow (e_j/2,-e_j/2)
\]

and transfer the difference

\[
\Delta p_{\rm aux}=(e_j/2,3e_j/2)
\]

to the stationary carrier. Reflect the construction on the left.

Before reflection \(j\), the stationary carrier on the right has momentum

\[
p_{\rm aux}^{(j)}=(3-e_j,\,3(1-e_j)).
\]

It is future-causal because \(3-e_j-3(1-e_j)=2e_j\ge0\). All stationary auxiliary displacements have zero spatial component, so \(A=0\). The total energy is always \(M=6\). At the center cuts after \(k\) excursions,

\[
t=2k,\qquad
L=2\sum_{j=0}^{k-1}(e_j+e_j/2)
=6(1-2^{-k}).
\]

Every ray segment remains inside the prescribed ball and has strictly positive energy at each finite stage. Meanwhile \(L/t\to0\), exactly as the theorem requires.

This construction uses the same formal permission for stationary momentum-carrying edges that Remark 1 acknowledges. It supplies no realistic material law for such carriers. Its significance is that the stronger spatial interpretation of the title fails even in the manuscript's own mathematical class.

**Fix:** Define confinement operationally in the introduction to require a positive long-time average of designated light energy. A title referring explicitly to sustained light energy would remove the ambiguity.

### P1. The passive-record result is extended beyond the established connection between holdings and strip tips

**Location:** `main.tex`, §3.2, Theorems 5 and 11, §7 item 4.

The discussion states:

> Whenever the isolated passive two-account transition law remains mass-blind as in Theorem 5 and all energy sits in the strip at the fold (\(E(D/2)=0\)), identifying the mass-dependent scale and reading the confined distinction require operational access beyond that passive law.

Theorem 5 establishes equality of passive history distributions under an explicitly mass-independent kernel. Its second part establishes that a permutation preserves distinct underlying readings.

The manuscript supplies no identification of the full-swap holding with the evolving pair of energy-depleting tips. Such an identification would require care. A positive-mass two-row holding satisfies

\[
E(H)^2=m^2+|\mathbf p|^2\ge m^2>0,
\]

and row swaps preserve its Gram matrix. The complete tip sector in Theorem 8 has zero energy at the fold.

Furthermore, a passive record containing the swap bits can track the permutation of initially known labels. The inability to infer unknown calibrated values is a different claim from an inability to track a distinction.

**Fix:** Specify which quantities constitute the distinction, which are initially known to the observer, and how the passive holding relates to the tip and strip sectors. Until then, restrict the operational conclusion to mass inference from the stipulated passive observations.

### P1. The physical interpretation of the web sums needs a temporal-support qualification

**Location:** `main.tex`, abstract, Definitions 1–2 and the interpretation following Theorem 1.

The abstract describes \(L\) as:

> accumulated light energy-time when light edges are future-causal

The cut definition restricts boundary times. It does not require interior times to lie in \([0,t]\). Future causality of the designated light edges alone therefore does not make \(L\) the light-energy integral over that interval.

For example, in one spatial dimension, take the directed chain

\[
(0,0)\to(2,0)\to(3,1)\to(1,1)
\]

with constant flow \((1,1)\) on every edge. Designate only the middle edge as light. The web has valid cuts at \(0,1\), \(R=1\), conserves flow, and has \(A=0\). Its light edge is future-directed with \(L=1\), entirely outside the nominal cut interval. The final auxiliary displacement runs backward in time, which the ordinary algebraic class permits.

This does not invalidate the web inequality.

**Fix:** For an interval-integrated physical interpretation, impose temporal support of the counted light segments within the slab, or establish it under stronger causal assumptions. Retain the unrestricted algebraic result separately.

### P1. The free-boundary theorem assumes balance laws through the predicted return

**Location:** `main.tex`, §4.2, Theorem 8(1).

The theorem begins:

> Without prescribing any return duration in advance

and immediately assumes that the tip satisfies its equations

> during the first excursion \(t\in[0,m/f]\)

The equations indeed determine the algebraic trajectory uniquely wherever they hold. The current hypothesis already grants their validity through the predicted return time. It supplies no independent continuation theorem from initial data.

There is also a minor physical convention implicit in Eq. (21). At zero width, the center cut passes through both concentrated tips. The converse uses that cut to recover the right-tip initial and final values. The algebraic postulate is clear, but an actual half-space conservation argument needs a specified endpoint trace or assignment convention.

**Fix:** Start with an unspecified interval of validity, derive the unique nonnegative branch and its first positive zero, then state the continuation premise needed to reach that zero. Define the center-cut endpoint convention explicitly.

### P1. The manuscript verifier does not bind every advertised inline input

**Location:** `README.md`, Quickstart step 4, `check_paper.py`, `checks_inline` and subsequent parameter checks, `tests/test_mutations.py`.

The README advertises verification of the inline block:

> binding both input parameters and recomputed outputs dynamically

The implementation checks several inputs dynamically, but its coverage is incomplete. In particular:

- The momentum-split input \(0.6\) is not checked.
- The optical comparison sites \(r=a\) and \(r=7a\) are not checked.
- The combined optical output is compared against `combined_n1` alone.
- The coefficient and argument of the illustrative Hermitian curve in the inline block are not bound to the numerical calculation.

For example, changing the inline comparison from \(r=7a\) to \(r=6a\) would leave the listed regular-expression checks satisfied. The resulting optical statement would be false. A separate unchanged-file digest would detect an edit to a distributed file, but that is distinct from validating the mathematical content of a newly generated release.

**Fix:** Bind each advertised input and comparison location to the generated cases. Check both additive responses explicitly and add corresponding mutation tests.

### P1. The general claims of sharpness and escape from hypotheses need qualification

**Location:** `main.tex`, §§6.1 and 7.

The discussion concludes:

> The obstructions established here are therefore sharp within their explicit hypotheses

Sharpness of the two principal web bounds is demonstrated by equality witnesses. The same general claim has not been established for every assumption in every obstruction.

For example, Theorem 12 does not need nonnegativity of the readout in finite dimensions. A continuous real-valued function on the compact unitary group is bounded, so analytic continuation to a nonconstant affine function on all real time would already give a contradiction.

Likewise, moving the observation region or adopting continuum fields does not automatically remove Theorem 13's differentiability obstruction. That theorem already allows an infinite-dimensional Hilbert space.

**Fix:** Attribute sharpness specifically to the demonstrated bounds and explicit counterexamples. For each surviving mechanism, identify exactly which obstruction it avoids and which hypotheses may still apply.

### P2. Displacement compatibility is described as local without a spatial locality requirement

**Location:** `main.tex`, Theorem 2 and surrounding prose, `model/engine.py`, `test_translated_stationary_bundle_grouping_matches_theorem2`.

Equal displacements can belong to spatially remote edges. The supplied translated-stationary-bundle test expressly groups carriers at different positions into one compatible bundle.

The proof needs only the stated equal-displacement partition. Calling the condition local may suggest an additional spacetime coincidence restriction.

**Fix:** Use “bundle momentum-velocity compatibility” or explicitly distinguish locality in displacement space from locality at a spacetime event.

### P2. A few provenance descriptions are imprecise

**Location:** `model/results.py`, `model/results.json`, `model/fixtures.json`, `main.tex` §3.1.

The final `[Assumed]` entry says:

> Theorem 11 applies to any finite closed row-unitary holding funded externally

The issue in Theorem 11 is funding a separate external strip *from* the closed holding. The current wording reverses the apparent direction of funding.

The fixture keys `L_over_Mt` in the two \(\kappa\) curves contain computed upper bounds. They could be mistaken for attained fractions. The determinant-weighted selection law would also benefit from an explicit local `[Model input / derived bound]` label at its first presentation in §3.1.

**Fix:** Correct the funding description, use a field such as `L_over_Mt_upper_bound`, and locate the provenance tag immediately beside the imported contact law.

The main numerical tables and the optical diagnostic otherwise use the supplied provenance categories appropriately.

### P2. One test comment disagrees with its arithmetic

**Location:** `tests/test_model.py`, `test_mixed_sign_nonnegative_aggregate_A_obeys_ordinary_bound`.

The introductory comment says the auxiliary contributions are \(-1,+2\), yielding \(A=1\). The actual displacements produce \(-2,+4\), yielding \(A=2\). The edge-level comments and assertion are correct.

**Fix:** Correct the introductory comment.

### P2. Minor verification and presentation qualifications

**Location:** `README.md`, `check_paper.py`, `main.tex` §3.3 and Figure 2.

- The README calls the abscissa checks exact. The verifier accepts absolute differences up to \(10^{-6}\).
- Figure 2 highlights \(a,3a,7a,\dots\) among the dark zeros. The complete sequence of nonnegative dark zeros also contains \(5a,9a,\dots\). The formula in the text is correct.
- “Fractional timing drift breaks the aliasing cleanly” should specify that suitably chosen fractional errors separate the schedules. The theorem establishes an existence statement for each perturbation radius. It does not assert separation for every fractional error.

**Fix:** State the actual abscissa tolerance, label the marked zeros as selected escaping-schedule points, and use the theorem's perturbation quantifiers in the prose.

## 4. What is solid

### 4.1 Independent reconstruction of the web bounds

For a bilinear pairing \(\beta\), expand the edge sum:

\[
\begin{aligned}
\sum_e\beta(p_e,\Delta x_e)
&=\sum_e\beta(p_e,x_{\tau(e)})
-\sum_e\beta(p_e,x_{s(e)})\\
&=\sum_v\beta(b_v,x_v).
\end{aligned}
\]

Interior conservation removes all interior terms. Summing the unweighted vertex flows establishes equal incoming and outgoing total four-flow.

For the clock pairing, the initial boundary contribution vanishes and the final boundary contribution is \(Mt\). Consequently,

\[
L+C=Mt.
\]

For a light edge, proportionality and null displacement give

\[
\mathbf p_e\cdot\Delta\mathbf x_e
=c_e|\Delta\mathbf x_e|^2
=c_e(\Delta x_e^0)^2
=p_e^0\Delta x_e^0.
\]

This identity holds even for negative \(c_e\). The spatial summation therefore gives \(L+A=B\).

At each incoming vertex, future causality applies to \(-b_v\). At each outgoing vertex, it applies to \(b_v\). Both cuts have total energy \(M\), so

\[
|B|\le RM+RM=2RM.
\]

The negative-moment floor follows from

\[
N\ge-A=L-B\ge L-2RM.
\]

Under \(A\ge-\kappa C\),

\[
L-\kappa(Mt-L)\le L+A=B\le2RM,
\]

hence

\[
(1+\kappa)L\le\kappa Mt+2RM.
\]

No division by \(1+\kappa\) occurs until its positivity is assumed.

For individually causal edges,

\[
\mathbf p_e\cdot\Delta\mathbf x_e
\ge-|\mathbf p_e||\Delta\mathbf x_e|
\ge-p_e^0\Delta x_e^0.
\]

Thus \(A\ge-C\), giving \(2L\le Mt+2RM\) and \(C\ge Mt/2-RM\).

**Result:** Every sign, factor and inequality direction in Theorem 1 checks out. The proof requires no hidden continuum regularity or integrability hypothesis.

Theorem 2 also handles its potentially singular case \(d_i^0=0\) correctly. Future causality then forces the entire displacement to vanish.

### 4.2 Independent reconstruction of sharpness

In a counterflow diamond, each leg carries total four-flow

\[
(1,\sigma)+(1,-\sigma)=(2,0).
\]

The two legs leaving the center thus carry total energy four. Each tip receives and emits identical combined four-flow.

The four light legs contribute \(4s\) to \(L\). The four auxiliary legs contribute \(4s\) to \(C\) and \(-4s\) to \(A\). Therefore

\[
M=4,\quad t=2s,\quad L=C=4s,\quad B=0.
\]

The bundle has zero aggregate spatial momentum and nonzero spatial displacement, violating Eq. (10) as claimed.

For the finite-radius construction, the four end rays contribute

\[
4(M/2)R=2MR.
\]

The central diamonds contribute

\[
k(M/4)(4s)=M(t-2R)/2.
\]

Their sum is

\[
L=2MR+\frac{M(t-2R)}2
=\frac{Mt}2+MR.
\]

The quoted bound is attained exactly.

**Result:** Every sign and factor holds. The manuscript properly distinguishes zero boundary radius from zero radius throughout the web. The stored `all_vertices_within_R` flags correctly distinguish these cases.

### 4.3 Independent reconstruction of the contact formula

Separate the Cauchy–Binet sum into pairs internal to each side and pairs crossing the cut.

\[
M^2P_\times
=\det(G_1+G_2)-\det G_1-\det G_2.
\]

Using the specified Pauli representation gives

\[
\begin{aligned}
M^2P_\times
&=(E_1+E_2)^2-|\mathbf p_1+\mathbf p_2|^2\\
&\quad-E_1^2+|\mathbf p_1|^2-E_2^2+|\mathbf p_2|^2\\
&=2(E_1E_2-\mathbf p_1\cdot\mathbf p_2).
\end{aligned}
\]

In the center frame, \(\mathbf p_2=-\mathbf p_1\). Hence the numerator becomes

\[
2E_1E_2+2|\mathbf p_1|^2.
\]

For \(M=2\), the three reported examples give

\[
\frac{2}{4}=0.5,\qquad
\frac{2+2(0.6)^2}{4}=0.68,\qquad
\frac{2(0.5)(1.5)}4=0.375.
\]

The code's Pauli convention gives \(p_2=-\operatorname{Im}G_{01}\), consistent with the usual matrix form of the specified decomposition.

**Result:** The determinant normalization, cross-pair count, center-frame restriction and numerical examples agree. The strict positivity argument using rank collapse is valid. The branch result depends essentially on convex probability mixing.

### 4.4 Passive inference and optical perturbations

The passive-history probability factors as

\[
\Pr_H(h_k)=\prod_{j=1}^{k}K(e_j,b_j\mid h_{j-1}).
\]

The right-hand side contains no holding parameter. A common deterministic record update preserves this equality. The correlated-bit example correctly demonstrates why separate fair marginals cannot establish joint mass blindness.

For a nominal dark point, the diagnostic reduces to

\[
I=\frac{1+b^2-2b\cos(2qr\delta+h)}
{8(1+b^2)}.
\]

Strictly positive cosine suffices for the intensity inequality for every \(b>0\). The stipulated perturbation radius bounds the argument by \(\pi/4\). For an unbounded schedule, choosing \(\delta=\pi/(2qr)\) produces the opposite cosine and maximum brightness for balanced arms.

At turn eight,

\[
I_{\rm fix}
=\frac{1-\cos(\pi/255)}8
=\frac14\sin^2\!\left(\frac{\pi}{510}\right)
\approx9.48624\times10^{-6}.
\]

Its six-decimal table entry is correctly rounded.

**Result:** The optical normalization, perturbation quantifiers and fractional-drift example hold. The distinction between a uniform perturbation radius and a uniform intensity gap is explicitly and correctly maintained.

### 4.5 Independent reconstruction of strip rigidity and dynamics

The two budgets give

\[
\sum_iw_i(e_i+p_i)=0.
\]

Every summand is nonnegative, with strictly positive weight. Consequently \(e_i+p_i=0\), and the null inequality gives \(j_i=0\).

Across an interface the remaining equations are

\[
a(e_i-e_k)=0,\qquad -b(e_i-e_k)=0.
\]

A nonzero normal forces equality of the densities, including for null interfaces. Connectivity propagates equality throughout the tiling. Dividing the integrated energy by the area gives

\[
e=\frac{mD/2}{D^2/2}=\frac mD.
\]

For the separate dynamical theorem,

\[
P(t)=\frac m2-ft,\qquad
E(t)=\left|\frac m2-ft\right|.
\]

Substitution into the energy equation gives

\[
X(t)=
\begin{cases}
t,&0\le t\le m/(2f),\\
m/f-t,&m/(2f)\le t\le m/f.
\end{cases}
\]

The momentum decreases continuously through zero. The spatial derivative changes sign at zero tip energy.

With \(D=m/f\),

\[
\int_0^D X(t)\,dt
=2\int_0^{D/2}t\,dt
=\frac{D^2}{4}.
\]

It follows that

\[
\int_0^D S(t)\,dt
=2f\frac{D^2}{4}
=\frac{mD}{2}.
\]

The signed spatial force moment of both tips is \(-2Xf\). Its inward magnitude is \(2Xf\), agreeing with the manuscript's positive payment convention.

An independent virial check on the two open legs gives

\[
\frac{d}{dt}(2XP)
=2\dot XP+2X\dot P
=2E-2Xf.
\]

The endpoint product vanishes at both pinches and is continuous at the fold. Integration therefore yields

\[
\int_0^D2E\,dt=\int_0^D2Xf\,dt.
\]

Combining this with \(2E+S=m\) reproduces

\[
\int_0^D(S+2Xf)\,dt=mD=Tm^2.
\]

**Result:** The interface signs, trajectory, force sign convention, factor of two, fold behavior and integrated budgets all hold. The energy and force-moment terms are distinct terms in this virial accounting, despite being equal pointwise for this particular solution.

### 4.6 Pinch equations and reversible drift

At collapse the two tip energies are \(m/2\) and the opposing spatial momenta sum to zero. A new excursion with any positive tension matches the incoming four-momenta after exchanging the tip labels.

The action calculation is immediate under C9:

\[
\frac{d}{du}[mu+m(T_{\rm tot}-u)]=m-m=0.
\]

For each initialized excursion,

\[
f_nD_{n+1}=m,\qquad D_{n+1}=2mr_{n+1},
\]

so \(2f_nr_{n+1}=1\). The indexing is correct throughout Table 3 and the corresponding JSON fields.

The escaping cumulative duration is

\[
\sum_{k=1}^n(2^k-1)D_{\rm ref}
=(2^{n+1}-2-n)D_{\rm ref}.
\]

The eight reported cumulative multipliers end at \(502\), correctly.

For the reversible map,

\[
I(F(I(r,\lambda)))=(r/\lambda,\lambda)=F^{-1}(r,\lambda).
\]

The reported amplification

\[
(4097/4096)^{4096}\approx2.7179500812
\]

rounds to \(2.7180\). The geometric-drift example is a valid train and is not claimed to remain nominally dark.

The finite-time accumulation qualification follows directly from \(D_{n+1}=m/f_n\).

### 4.7 Microscopic obstructions and the continuous numerical maximum

The row-unitary invariance follows exactly from left multiplication by an embedded unitary matrix.

The analytic proof correctly applies the real-analytic identity theorem on the connected domain \(\mathbb R\). The negative-value contradiction at \(t_*=(-1-b)/k\) is valid for either sign of the nonzero slope.

The onset proof uses norm right-differentiability, which supplies the required \(O(t^2)\) estimate after squaring an initially empty amplitude. The midpoint obstruction uses unequal one-sided derivatives \(+2f\) and \(-2f\). Both are exact.

For the illustrative two-level discrepancy, set

\[
g(x)=2x-\sin^2(\pi x),\qquad 0\le x\le\frac12.
\]

Then

\[
g'(x)=2-\pi\sin(2\pi x).
\]

There are two critical points on this half interval,

\[
x_*=\frac{\arcsin(2/\pi)}{2\pi},
\qquad \frac12-x_*.
\]

Since \(g(1/2-x)=-g(x)\), their absolute deviations coincide. The endpoints have zero deviation. Reflection about \(1/2\) covers the full cycle.

The resulting maximum is

\[
\frac{\arcsin(2/\pi)}{\pi}
-\frac{1-\sqrt{1-4/\pi^2}}{2}
\approx0.1052568312.
\]

**Result:** The continuous maximum, its location and the printed rounding are correct. The supplied grid maximum \(0.1045084972\) is correctly distinguished from the continuous maximum. This is a discrepancy for the selected illustrative curve, with no established universal approximation-error floor for all finite Hermitian models.

### 4.8 Computational consistency and attribution

I compared the supplied manuscript, extracted PDF text, engine, generator, stored results, fixtures, verifier and test sources.

| Check | Finding |
|---|---|
| Table 2, seven web witnesses | Rational entries, conservation flags and ordinary flags agree. |
| Table 3, eight dark excursions | Indices, tension ratios, cumulative durations and intensity rounding agree. |
| Table 4, five onset cases | Rational \(z\), calculated smooth ratios, upper bounds and square-root examples agree. |
| Inline contact and optical examples | Agree with the stored values at the stated precision. |
| Rational yo-yo cells | \(m=5/3\), tractions \(5/6,5/18,5/42\), and budgets \(10/3,10,70/3\) agree. |
| Marked curve blocks | Their scaling conventions and inspected coordinates agree with the generating formulas. |
| Test inventory | The supplied test sources contain 16 model tests and 14 mutation tests, consistent with the stored inventory of 30. |
| Provenance | All three principal tags appear in both generated JSON documents. The important imported assumptions are substantially disclosed. |

The code correctly uses exact rational modular reduction for large odd dark indices before floating-point trigonometric evaluation. The explicit non-center-frame test and ill-conditioned Gram example address meaningful numerical risks.

The mathematical text names Cauchy–Binet, Lagrange's identity and the real-analytic identity theorem. It credits the historical negative-stress argument and the classical yo-yo string construction. I found no demonstrable attempt to claim those standard results as original.

I found no unresolved manuscript citation keys, Lean references, proof-assistant residue or AI-production language in the manuscript or extracted PDF. The README contains release and isolated-review workflow terminology, and the style file contains intentional institutional branding and optional asset paths. These are separate from the scientific argument.

## 5. Confidence

Probabilities below concern the claims at the scope stated in Section 2. For physical identifications and constitutive assumptions lacking empirical evidence in the supplied material, 50% denotes suspended judgment for their application to a real system.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 50% | The physical calibration and contact identifications are imported without independent supporting observations. |
| C2 | 99.99% | Direct finite-sum reconstruction establishes the identities and inequalities. |
| C3 | 99.9% | The bundle proof and sharpness constructions survive explicit calculation. |
| C4 | 99.99% | Rank collapse and the determinant decomposition establish the result under the selection law. |
| C5 | 99.9% | The common joint kernel makes the history laws identical by induction. |
| C6 | 99.99% | Both directions follow from explicit trigonometric inequalities with correct quantifiers. |
| C7 | 99.99% | Positive weights, exact saturation and connected flux matching force uniformity. |
| C8 | 99.9% | The prescribed equations uniquely determine the stated solution on their assumed domain. |
| C9 | 50% | Additivity and the linear on-shell action are explicit premises with no independent physical derivation here. |
| C10 | 99.9% | Algebraic substitution, geometric sums and direct inversion establish the train results. |
| C11 | 99.99% | Unitary invariance, analytic continuation and differentiability give independent complete proofs. |
| C12 | 99% | The explicit observable constructions work with the indicated domain and normalization conventions. |

**Work as a whole: 98%.**

This is my probability that the principal conditional mathematical conclusions and the published numerical examples are correct under their stated hypotheses, allowing the scope clarifications identified above. It is not a probability that the imported physical framework describes nature or that a self-confined light body exists.

## 6. What would change my mind

### Toward unrestricted acceptance

- An explicit definition of sustained confinement that resolves the diminishing-energy example and specifies temporal support of the designated light energy.
- A precise separation between the passive holding, the energy-depleting tip sector and any retained information-bearing state at the fold.
- A free-boundary formulation with an initially unspecified interval and explicit continuation and endpoint conventions.
- Expanded mutation tests covering every advertised inline parameter and both sides of each numerical comparison.
- Independent derivations or measurements supporting the imported calibration, contact law and action assumptions would strengthen the physical interpretation substantially.

### Toward rejection

- A finite conserved web satisfying the exact cut and ordinary hypotheses with \(L>2RM\), or satisfying individual causality with \(2L>Mt+2RM\).
- A connected positive-area tiling satisfying every hypothesis of Theorem 7 while retaining nonuniform stress.
- A counterexample within the precise differentiability or analyticity classes of Theorems 12–13.
- A reproducible discrepancy between the manuscript's numerical outputs and the supplied generation procedures.
- A claim that the present calculations independently establish a universal physical impossibility of light confinement, or derive the selected tension from the specified conservation laws alone.

The diminishing-energy construction in Section 3 resolves a scope question. It does not contradict Theorem 1.

## 7. Not checked

- **Execution and file integrity.** I did not execute Python, run the tests, recompute SHA-256 digests or regenerate the JSON documents. A runnable copy of the original files and a Python interpreter would be required. The 30 passing tests are a supplied record, not an independently observed run.
- **Compilation and rendering.** I inspected the LaTeX and extracted PDF text. I did not compile the manuscript or inspect the rendered PDF for clipping, typography, figure overlap or visual correspondence of every plotted coordinate. The original PDF or a LuaLaTeX environment would be required.
- **External references.** The two imported preprints and the three historical publications were not supplied in full. I could not verify the DOI targets, bibliographic metadata, priority claims or whether the cited works actually establish every imported premise.
- **Empirical calibration.** No independent observations of \(W,\Delta\), invariant masses, standing-probe responses, contact frequencies, axial traction or the assumed action are supplied. Testing those claims requires operational definitions, measurement protocols and independent data.
- **Physical realization.** The material supplies no microscopic constitutive dynamics implementing counterflow, maintaining an observable distinction through zero tip energy, or selecting tension across successive pinches. Those questions require an additional physical model.
- **Forbidden terminology.** No list of forbidden brand strings was supplied. I could inspect for apparent production leakage and identify the visible institutional branding, but I could not certify compliance with an unspecified exclusion list.
