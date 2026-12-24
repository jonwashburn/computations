Theory / Claims Verdict: ACCEPT
Engineering Utility Verdict: SALVAGEABLE COMPONENT

## Summary

The paper proves two separate, conditional results. For one excitation on a ring with exchange-only coupling, the least possible peak response at delays whose order moving clocks can reverse is R = 1/T_n(1/sin(πS/2)). Two clock-order rules can then be made to agree uniformly over N pulse pairs exactly when NR → 0. For prescribed charge paths with a damped photon law, reversing the order of the two complete windows changes the joint probabilities by an amount that vanishes with the damping ε. I reworked both proofs by hand and found no error in any stated theorem; whether either model describes a real detector remains open, as the paper says. The most important issue is that the paper warns a self-action phase "could" stop each order's prediction from having a limit, while its own formulas show that this does happen in its worked example.

## Central claims

| Claim | Location | Kind of support | Finding |
|---|---|---|---|
| All allowed event orders agree exactly when every adjacent swap passes in context | §2, Prop. 1 | Proved | Correct |
| Masked records look fair separately while the match rate is 0 or 1 | §2.1, masks table | Calculated | Correct |
| Unread recoil reduces to phases; later bits repeat the hand readings | §3.1–3.3, Eqs. (3)–(4) | Proved for the assumed apparatus | Correct |
| Least peak response at reversible delays is R_n | §4 Thm 2, §4.1, Eqs. (6), (8) | Proved, classical ingredients | Correct, reworked |
| Order gap is at most 4R∑\|αβ\|, overlaps included | §4.2, Eq. (9) | Proved | Correct; constant can be halved |
| NR → 0 is also necessary | §4.3, Eqs. (10)–(11) | Proved by explicit sequence | Correct, reworked |
| Three-mode numbers, including 25/49 before light arrives | §4.4 | Calculated | Correct, reproduced exactly |
| The path law gives genuine probabilities | §5.1, Prop. 3, Eqs. (13)–(16) | Proved from the stated law | Correct |
| The difference between complete orders vanishes with damping | §5.2, Thm 4, Eqs. (17)–(19) | Proved from the stated law | Correct, reworked |
| The joint overlap carries a positive limiting multiplier | §5.3, Eq. (20) | Proved | Correct |
| Individual predictions might wind without limit | §5.2, after Thm 4 | Prose argument | Understated; see P1 |
| A later start needs the full state, including earlier radiation | §6 | Proved identity and example | Correct |
| Exchange-only coupling, lossless storage, updating in clock order | §3, §3.2 | Assumed premises | Disclosed, not derived |
| Light law, path amplitudes, common initial field | §5, Eqs. (12)–(14) | Assumed premises | Standard form for prescribed currents |
| Either rule describes a physical detector | §1, §7 | Physical identification | Neither claimed nor supported |

## Examination

**Mechanism and circularity.** I found no circular step. Both answers are fixed by whether the posited couplings commute at spacelike separation.
- On the ring, the commutator of the two drives has norm exactly |h(u−t)|, so the ripple is the largest spacelike commutator.
- In the path model, the order change is the imaginary part of G_ε, which is of order ε.
- The results quantify the consequences of each coupling. They are not evidence for which coupling nature uses.

**The exchange rule.** The two hand states have equal free energy, so the excluded terms oscillate at the same rate j as the retained ones. No rotating-wave argument could therefore justify the rule at any drive strength, and the paper is right to call it a premise. The converse also needs very strong pulses. In the example the drive is about 3×10⁵, against mode frequencies of 1 to 3.

**Alternatives.** The response h is a polynomial in the phase, so it cannot vanish on a whole band of delays. For this coupling the effect is therefore not purely a cutoff artifact, although it can be made exponentially small. A full coupling on the ring is not examined.

**Conventions.**
- The rate j/γ is what a boost gives along a station's worldline.
- Eq. (18) has the normalization of the photon vacuum correlation function in Gaussian units.
- The initial vector X equals the integrated current of charges at rest for all t < 0.

**Measurements and error control.** There are no empirical data. The ring bounds are rigorous. Successive differences in the path quadratures shrink by a factor of about 4, as expected at second order. This suggests remaining errors at 256 panels of about 6×10⁻⁷ (in-phase) and 6×10⁻⁶ (quarter-phase). These are estimates, not certified bounds.

## Independent rework

1. **Ripple.**
   - If the ripple were below R_n, T_n(x) − T_n(ζ)Q(ρx) would have n zeros in [−1,1] and one more at ζ, which is too many for its degree.
   - I also find the closed form R_n = 2τⁿ/(1+τ²ⁿ) with τ = tan(πS/4). At S = 1/3 it gives 1/2, 1/7, 1/26, 1/97 and 1/18817 for n = 1, 2, 3, 4, 8, matching `crosschecks.csv`.

2. **Necessity.**
   - D_aD_b is minus a rotation by 2ϑ. A round is therefore the identity when A goes first and a rotation by 4ϑ when B goes first.
   - With sin ϑ = 1/7, sin 5ϑ = 11041/16807 and sin 9ϑ = 38774593/40353607. Their squares are exactly the fractions in `echo.csv`.
   - The slot count satisfies 3k+2 < N, and the width error 8smJ gives 0.00192 and a gap of 0.9194.

3. **Order change.**
   - The mode integral factorizes to −G_ε/π. At time separation 2, distance 5 and ε = 0.1 it is 0.0151449 − 0.0002883i, as supplied.
   - Only Im G contributes, so the ε² term in the bound on ξ_i is unnecessary. The total-variation bound 4D_* can be 2D_*.

4. **Self-action phase.** This is new and is given under P1.

## Problems in order of severity

**P0.** None.

**P1. The individual predictions in the worked example have no limit (§5.2 after Theorem 4; README, "Finite settings").**

Nearby points on one path contribute to D_i the term

−(i q²/πε) ∫ g(v) dt, with g(v) = (1−v²) artanh(v)/v = 1 − (2/3)v² − (2/15)v⁴ − …

The relative phase of two histories therefore grows as 1/ε whenever their values of ∑q²∫g dt differ. At low speed this is the familiar divergent electromagnetic mass, 4q²/(3πε).

- *Check against the supplied data.* For the companion paths P and Q, I predict arg F_PQ ≈ −0.0172/ε plus a constant. The supplied rows give +0.00073, −0.00615 and −0.03521 at ε = 1, 1/2 and 1/4. Fitting A/ε + B + Cε to them gives A = −0.0171.
- *The contrast survives.* The velocities vanish at the window ends, so the radiated photon number is finite. A dipole estimate puts |F_PQ| near 0.65 in the limit. The in-phase probability must then keep oscillating, between roughly 0.18 and 0.82, in both orders.
- *Consequence.* Theorem 4 remains true. However, "if either probability converges, both share its limit" has a premise that fails in the only worked example, where the added phases are zero. The code's guard 0.25 ≤ ε ≤ 1 hides this, because the oscillation appears near ε ≈ 0.005.
- *Remedy.* State the asymptotic law and say that the individual limits fail without a history-dependent phase. Alternatively, choose c_i(ε) = (1/πε)∑_a q_a²∫g dt in both charts and prove convergence for twice-differentiable paths. I expect that to work, since the endpoint logarithms are common to all alternatives. This phase is not a pure mass term: it departs from √(1−v²) at order v⁴, because the damping is isotropic only in the laboratory.

**P2-1. The opening does not describe the sequence experiment (Abstract, first two sentences).** Slots are separated by whole ring periods, and light passes both stations between them. The detectors therefore do not "finish before light can travel between them" once N > 1. A reader could mistake NR → 0 for a condition on one spacelike pair of operations. *Remedy:* say that each pulse pair finishes before light can cross, and that only the order within pairs is reversed.

**P2-2. The preparation is held in laboratory order (§5, definition of X; Theorem 4).** In the v₊ chart, part of A's earlier static current comes after B's whole window, but it is not reordered. This is disclosed in the setup but not in the theorem or abstract. *Remedy:* state it in the theorem, or extend the proof. Reversed pairs satisfy |Δ⁰| < |v|L, so the same argument works with margin L²(1−v²). Also note that X is the field of the actual past only if the common initial velocity is zero.

**P2-3. The documented command cannot run on the review bundle (`reproduce.py`, `SHA256SUMS`).** The manifest lists four `referee/` files that the README says reviewers do not receive. `validate()` raises on the first missing one, before any calculation. *Remedy:* supply a reviewer manifest or validate only the computational inputs.

**P2-4. Several tests check wording, not science (`check_paper.py`, `tests/test_checks.py`).** Tests such as `test_wrong_inequality` and `test_assumptions` only confirm that a phrase is present, so they could not detect a false theorem. *Remedy:* label them as text checks and separate them from the numerical ones.

**P2-5. "Unit charges" is easy to misread (README).** In these units q² = 1, which is about 11.7 elementary charges. For elementary charges the exponents are about 137 times smaller. *Remedy:* say so.

**P2-6. Context (§1, §1.1).** From general knowledge, the commuting condition behind both halves is the textbook Tomonaga–Schwinger integrability condition, which should be named. "Exchange Physics" is introduced without a definition or reference and is not used again.

**Optional strengthenings**
- The criterion is equivalent to N·tan(πS/4)ⁿ → 0. At fixed S, exponentially many slots are allowed, not only polynomially many.
- The hypothesis M₀ ≥ π appears unnecessary. For fixed area 0 < μ < π, the round (μ,μ), (0,−μ), (−μ,0) is the identity when A goes first. When B goes first it moves amplitude h sin²μ from A to B. To leading order, repetition reaches probability cos⁴(μ/2). A remainder estimate is still needed.
- For the minimizing profile, |h(y)| = |T_n(ζ sin(y/2))|/T_n(ζ) at every delay. This gives 5/7 directly. It also shows that at fixed S the early response at any fixed delay below π decays with n.
- The multiplier's limit can be computed directly, because 1/Q is smooth on the windows. For the companion paths I get C₀/π ≈ −1.84×10⁻⁴. The tabulated real parts extrapolate to the same limit, 0.999816, so the limiting correction there is small but nonzero.

## Mathematical status and practical usefulness

The theorems stand on their analytic proofs, and the scripts neither prove nor claim to prove them. The four tables and the ring example use exact arithmetic. The path runs are floating-point demonstrations at three damping values.

Three parts are worth reusing when testing a truncated-mode detector simulation for order dependence:
- the exact mode weights;
- the echo sequence, which turns a 2% single-pair discrepancy into 92% in eight slots;
- the explicit bounds (9), (11) and (19).

My engineering verdict refers to these parts and does not imply faulty code. The package is not a device design. It assumes exact excitation exchange, no loss and unbounded drive strength.

## What is solid, and at what scope

- **Ripple and length criterion:** exact, for one excitation, exchange-only coupling, unit response at arrival, a clock-speed ceiling S < 1, separated slots, and unbounded peak strength and elapsed time.
- **Bound (9):** holds at finite n for all widths and overlaps.
- **Theorem 4:** holds for finitely many prescribed paths in windows with d < L and a common laboratory damping. It concerns differences only.
- **Probability structure and multiplier identity:** exact at every positive damping.

## Confidence

- **Theorem 2:** very high. I reworked each step, and the exact numbers agree.
- **Theorem 4 and Proposition 3:** very high. The arguments are short, and the signs and normalization check independently.
- **Ring example values:** very high, from exact fractions.
- **Path quadratures:** high. The convergence is clean, and hand estimates of the phase, contrast and multiplier agree with the output.
- **The phase growth in P1:** high, from the derivation, the textbook low-speed limit and the supplied data.
- **Relevance to real detectors:** low. The paper offers no evidence and makes no such claim.

## What could change this assessment

**Upward:**
- a proof that individual limits exist with a stated common phase;
- one dynamical detector with full coupling, treated in both orders with controlled error;
- runs at ε ≤ 0.02 confirming the predicted phase law.

**Downward:**
- a calibrated profile with ripple below R_n;
- a simulated gap exceeding (9);
- an order difference that does not shrink in proportion to ε;
- failure of the scripts to regenerate the supplied files.

## Checks performed and not performed

**Done by hand or by reading:**
- the algebra of every numbered equation;
- both directions of Theorem 2, and the proofs of Theorem 4 and Propositions 1 and 3;
- the entries of the four manuscript tables and most ring diagnostics;
- the README table against `diagnostics.csv`;
- the main formulas in the scripts against the paper.

**Not possible:**
- I ran no code and did not regenerate any output, including the overlapping-pulse results and the quadratures.
- I could not compute file digests. I only saw that the `main.tex` digest in `check_paper.py` matches the manifest entry.
- I did not check the references, the online companion, the institute style file or the typeset document.
- I have not seen the earlier referee reports named in the manifest.