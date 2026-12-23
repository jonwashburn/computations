Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: SALVAGEABLE COMPONENT

# Referee report: "Stable Hydrogen and Observable Light in a Relativistic Cavity Model"

## Summary

The paper defines an infinite matrix model with one orbital per axial angular momentum, a filled negative-energy reference, two photon modes tuned to the bare 2p–1s spacing, and a receiver matched to one of them. For that matrix it proves a unique ground state, an essential spectrum starting at the dressed ion energy plus m, a resonant transfer probability of at least 1/4 at a stated time, and a mean switching work of at most 1/2000 of a line quantum. I re-derived these results by hand and found no error in the main theorem. It remains open whether they survive in a matter space resembling hydrogen, with both 1s spin states, the other orbitals, and electron and radiation continua. The most important issue is interpretation: uniqueness, the reading of B as the cost of removing the electron, and the exact zero in the separating test all result from keeping a single orbital per axial angular momentum. The paper does not tell the reader this.

## Notation

Equation labels are those in `main.tex`.
- **Energies:** g is the bare 1s energy, k the bare 2p–1s spacing, and η = 180α³k. I and A are the ground energies of ion and atom, and B = I + m − A.
- **Couplings and time:** a is the 2p–1s emission amplitude, σ the field scale, and T = π/(√2 a).
- **Configurations:** J_z is the conserved axial angular momentum. A configuration has h holes, p forward photons, u reverse photons and a receiver bit b.
- **Observables:** P is the probability that the receiver is excited, and W is the mean switching work.

## Central claims and their support

| Claim | Location | Type of support | Finding |
|---|---|---|---|
| Fixed source, filled reference, one orbital per axial angular momentum, both modes at energy k, receiver with gap k and strength a | §1, §2.1, §2.3, §3 | Assumed premises | Stated openly |
| Chosen orbitals solve the radial equation; trial states at j < 0 and j = 2 have mean energy below −m | §2.1, `eq:negative` | Proved | Correct. These are mean values, not eigenvalues, as the paper says |
| The current image of 1s has spectral weight below −m | §2.2, `eq:image` | Proved | Correct |
| Link coefficients, with σα/12 ≤ a ≤ σα | §2.3–2.4, `eq:links`, Lemma 2 | Proved | Correct |
| Light coupling lowers each ground energy by at most η | §3.1, Lemma 3, `eq:price` | Proved | Correct, very loose |
| Ion and atom each have a unique ground state | Theorem 1; §4.2–4.3, `eq:isolate`, `eq:window` | Proved | Correct for the chain; see P1-1 |
| Essential spectrum starts at I + m; B differs from m − g by at most η | Theorem 1, `eq:binding`; §5, Proposition 4 | Proved | Correct |
| B is what it costs to remove the electron | §5, heading and opening | Physical identification | Not supported within the model; see P1-2 |
| 1s with one forward photon at T/2, and 1s with the fired receiver at T, each have probability at least 1/4 | Theorem 1; §6, Lemma 5, Table 1 | Proved | Correct, not sharp; see P2-1 |
| The dressed ground state never gives h = 0, u = 0, p + b ≥ 1 | §7.1 | Proved from J_z conservation | Correct for the chain; see P1-1 |
| The receiver can fire from the dressed ground state, but kP ≤ W | Theorem 1; §7.2–7.3, `eq:click`, `eq:work` | Proved | Correct |
| At T the magnitude of W is at most k/2000 and kP − W ≥ 499k/2000 | `eq:net`; §7.3 | Proved | Correct |
| Subtracting the free filled energy gives no uniform floor at fixed light frequency | §8, Proposition 6 | Proved | Correct, and properly limited by the paper |
| Six tabulated scales | §9, Table 2; `physics.py` | Calculated | Reproduced by hand to all printed digits |
| The illustrative interval misses 13.598433 eV because of rounded inputs and neglected recoil | §9 | Prose argument | Adequate: I estimate about 0.007 eV from each, close to the 0.0146 eV gap |
| Chain, modes, holes and receiver bit stand for hydrogen, a cavity, positrons and a detector | Title, abstract, §1, §9 | Physical identification | Only partly justified |

## Steps reworked independently

1. **Optical coefficient (§2.3).**
   - Starting from the four-component spinors, I recover the scalar integral and sign of every link, including the crossing link c₀ and the altered links c₂ and c₃.
   - Expanding to first order in α² gives a ≈ (16/81)σα(1 − 0.1779α²). The leading term is the textbook electric dipole amplitude, σ(k/2)|⟨1s|x − iy|2p⟩|.
   - At the tabulated inputs this gives 2.8307622 × 10⁻⁴ eV, matching all eight printed digits. Neither routine in `physics.py` takes this route.

2. **Operator bound (§3.1, §4.3).**
   - I confirmed the count behind `eq:row`. One link changes the diagonal D by less than 3m.
   - Cauchy–Schwarz then gives ‖Yv‖ ≤ ¼‖(D − G)v‖ + (3m/4 + k/2)‖v‖ on finite vectors.
   - By the Kato–Rellich theorem, D + Y is self-adjoint on the domain of D, with or without the receiver. This confirms the paper's limiting construction by a separate argument.

3. **Threshold (§5).**
   - Both halves of Proposition 4 hold: the weakly null trial sequence, and the lower bound from grouping configurations by rightmost electron.
   - I also counted labels at fixed charge and fixed J_z. An upper bound on D bounds h, p and u. Each occupied positive site and each hole at j < 0 adds at least 1/2 to J_z, and only a hole at j = 2 subtracts.
   - Finitely many labels therefore lie below any given energy, so H has purely discrete spectrum in each J_z sector.

4. **Energy shift (`eq:binding`).**
   - Second-order perturbation theory in the same matrix gives B − (m − g) ≈ a²/(2k) − c₀²/(2m) ≈ −3.4 × 10⁻⁸ eV at the tabulated inputs.
   - The main term is the pair link from j = −1 to j = 0, which the 1s electron blocks in the atom but not in the ion.
   - This is consistent with η = 7.1 × 10⁻⁴ eV and about 20,000 times smaller.

5. **Transfer floor (§6).**
   - The identities for S₊, S₋ and S₀ and every constant in Lemma 5 check.
   - Lemma 5 bounds the drives of S₊ and S₋ by 0.1975a and that of S₀ by 0.097a.
   - Keeping these separate, instead of rounding all three up to 2a/9, gives |w_z(T)| ≥ 1 − (0.1975 + 0.097)π/(2√2) ≥ 0.672, hence P(T) ≥ 0.45.

6. **Work (§7.3).**
   - With initial energy at most g + k, `eq:switch` gives ‖(H₀ − H₁)w‖² ≤ (2a²/k)(2k) = 4a², so |W| ≤ 2a ≤ k/2000 as claimed.
   - In the three-state comparison W is exactly zero, because the product of the conjugated y amplitude and the z amplitude is imaginary.

## Problems in order of severity

### P0

None found.

### P1

**P1-1. Some stated properties of the atom are artefacts of keeping one orbital per axial angular momentum.**

*Location:* abstract, Theorem 1, §2.1, §7.1.

The slot J_z = −1/2 is given to a negative-energy trial function, so the chain contains only one of the two 1s spin states. The paper notes that the positive 3d orbital is missing, but not that this state is.

- **Uniqueness.** The source is fixed and spinless, time reversal exchanges the two modes, and the electron number is odd. In any time-reversal symmetric matter space, every level is then at least doubly degenerate. The proved uniqueness cannot survive that enlargement.
- **The exact zero.** §7.1 argues that without a hole the one positive electron contributes at least 1/2 to J_z. That holds only because the chain has no positive orbital with J_z < 0. The current connects 1s to its spin partner with emission of a forward photon, and I find the amplitude to be σk/(2m). With the partner restored, the dressed ground state contains the event h = 0, u = 0, p = 1 with probability of order (σ/2m)² ≈ 4 × 10⁻¹⁴ at the tabulated inputs, not zero.
- **Truncation.** The reference orbitals are not eigenfunctions. At j = −1, h_D v = −(e₁ + 2α/r)v, so the discarded residual has norm about 2mα² ≈ 54 eV, four times the binding energy. The allowance η therefore controls only the light coupling inside the chain. For the same reason a hole here is not a positron in a spectral sense, which limits the counters proposed in §7.1.

*Consequence:* readers will take uniqueness and an exact single-shot test as features of a relativistic atom, when they are features of the selection.

*Remedy:*
- Say in the abstract and Theorem 1 that both hold within the chain, and name the missing 1s state.
- State the test with the electron's orbital resolved, as Theorem 1 already does. In that form the zero does follow from J_z alone.
- Quote the residual norms.
- Consider restoring the positive 3d orbital, since its replacement at j = 2 looks avoidable. The strong pair link c₃ ≈ 0.69σ would disappear. The new exit from 2p would have strength about 0.75a at a cost of about 1.19k, the kind of exit Lemma 5 already handles.

**P1-2. The threshold I + m is not a removal cost within the model.**

*Location:* abstract, §5 (heading, opening, Proposition 4), `eq:binding`.

The trial states in Proposition 4 place the extra electron at j = N + 3, so their J_z grows without limit. J_z is exactly conserved (`eq:axial`), and by the count in step 3 each J_z sector has purely discrete spectrum. The essential spectrum appears only when infinitely many sectors are combined. The full Hamiltonian therefore has a complete set of normalizable eigenstates and no continuous spectrum, so no evolution in this model detaches the electron at any energy. In the ground state's own sector the next bare level, g + 2k, already lies above I + m. The paper concedes that its test implies no outgoing flux, but not that removal is impossible.

*Consequence:* the bound on B is correct, but B is the distance to an accumulation point of circular levels in ever higher sectors. Calling it a binding energy is an analogy. Existence of the ground state is also easier than the text suggests, since it follows from discreteness of one sector together with `eq:isolate`.

*Remedy:* state this in §5 and in the abstract.

### P2

**P2-1. The guaranteed numbers are far from sharp, and no actual value is given.**
- *Location:* abstract, §6.3, `eq:net`, README opening.
- *Problem:* Lemma 5 as stated already gives a net gain of about 45% of a quantum, not 24.95%. Perturbatively, the neglected level shifts are of order σ²/(2m) ≈ 4 × 10⁻⁸ eV and a²/(2k) ≈ 4 × 10⁻⁹ eV, against a ≈ 2.8 × 10⁻⁴ eV. The true loss at T is probably below 10⁻⁶.
- *Consequence:* 24.95% may be mistaken for a property of the system.
- *Remedy:* quote the sharper floor and add a direct calculation. The N = 3 window has only 210 × 16 × 2 = 6,720 labels for the atom with receiver, before reduction by J_z.

**P2-2. The receiver coupling has rotating-wave form, and the size of the ground-state click is never given.**
- *Location:* `eq:moves`, §7.2.
- *Problem:* the matter coupling keeps terms that raise both matter energy and photon number, while the receiver coupling drops them. My leading-order estimate of the click probability from the dressed ground state is about 10⁻²⁷ at the tabulated inputs. If the receiver could also be excited while a reverse photon is emitted, which conserves J_z, the estimate rises to about a²/k² ≈ 8 × 10⁻¹⁰.
- *Consequence:* kP ≤ W is unaffected. The false reading that motivates the introduction, however, depends on this choice by some eighteen orders of magnitude, and is negligible either way.
- *Remedy:* name the approximation and quote the size.

**P2-3. No tolerance is given for mismatch, timing or loss.**
- *Location:* §3, §6.
- *Consequence:* the result holds only at exact resonance and exact timing. Since a/k ≈ 2.8 × 10⁻⁵, very small detunings matter.
- *Remedy:* add a robust version. The slack found in step 5 would already cover a receiver detuning of about 0.07a at the stated floor of 1/4.

**P2-4. The operator statement can be shorter and stronger.**
- *Location:* §4.3, §7.3.
- *Consequence:* the paper leaves unstated whether its self-adjoint realization is the only one.
- *Remedy:* use step 2. It shows the realization is unique and makes the domain equality in §7.3 immediate.

**P2-5. The explicit rate in `eq:motion` is uninformative at time T.**
- *Location:* §4.3.
- *Consequence:* for the 2p input C_xT = 2kT ≈ 1.6 × 10⁵, so the bound says nothing until N exceeds about 6 × 10⁵. The theorem is safe because the probability floors are uniform in N.
- *Remedy:* add a sentence saying the rate is not a practical truncation error.

**P2-6. The companion software leaves the central objects untested.**
- *Location:* `physics.py`, `check_paper.py`, `reproduce.py`, `tests/test_companion.py`.
- *Problem:* no program builds the Hamiltonian. The two evaluations of a share the same analytic reduction from spinors to scalars. The scripts demand exactly CPython 3.10.12. `reproduce.py` needs a `SHA256SUMS` file that was not among those supplied.
- *Consequence:* a passing run would not test P(T), W(T), the ground energies or the spinor reduction. The documented from-scratch command would stop at validation on the supplied set.
- *Remedy:* add a direct spinor quadrature and a small-window diagonalization, relax the version pin, and ship the manifest.

## Circularity, conventions, measurement and alternatives

- **Circularity.** I found none in the proofs. The lower bound on a precedes the choice of T, and Lemma 5 relies on conservation and counting, not on the result.
- **What is built in.** Mode energy, receiver gap and receiver strength are set to the atom's bare values, so complete transfer in the three-state comparison is by design. The content is that the rest of the matrix does not spoil it. The Dirac energies sit on the diagonal of H, so closeness of B to m − g expresses weak coupling and does not derive hydrogen's levels.
- **Generality.** kP ≤ W is a variational statement for any system started in its ground state. Nothing relativistic enters.
- **Conventions.** The sign of W is consistent across `eq:balance`, `eq:work` and `eq:net`. The first switch costs nothing on average because the receiver starts ready.
- **Measurement.** After disconnection b is conserved, so the receiver reading is unambiguous. The joint outcome at T/2 refers to bare occupation numbers while the atom is still coupled to light. The difference from dressed counters is tiny here, but the definition should be stated.
- **Alternative reading of the joint test.** A positive result certifies J_z ≥ 3/2, a label fixed at preparation. It does not certify delivered energy. Only the averages in `eq:net` do that.

## Computations: status and usefulness

**Mathematical status.** The proofs do not depend on the code. On reading, `physics.py` implements the paper's scalar formulas correctly, and `budgets()` restates the constants of Lemmas 2, 3 and 5 in exact arithmetic. I checked those inequalities by hand, along with the README fractions 407/2000 and 337/18000. `check_paper.py` matches formula strings and digests taken from the manuscript. It detects edits, not errors, as the README acknowledges.

**Practical usefulness.** The companion is a careful reproducibility check for two small tables. The overlap evaluation and the phase estimate with explicit constants can be reused. It is not a simulator. The model has no loss, detuning or recoil, so neither the code nor the 24.95% figure should guide a device design.

## What is solid, and at what scope

- For the matrix of §§2–3 with 0 < α ≤ 1/100: Theorem 1 in full, with its constants.
- For the Dirac–Coulomb operator itself: the orbital energies, the mean values of the trial states, and the negative spectral weight of the 1s current image.
- For the free axial model of §8: Proposition 6, and the summability criterion within its one-pair compression.
- For m = 511000 eV and α = 1/137: both tables.
- Not established: stability, ionization, lifetimes or detection for hydrogen with a complete matter space.

## Confidence

| Claim | Confidence | Reason |
|---|---|---|
| Theorem 1 for the defined matrix | About 95% | Main estimates re-derived by hand; no numerical test of the full matrix |
| I + m as the bottom of the essential spectrum | About 95% | Both halves of the proof checked |
| Transfer and work bounds | About 97% | Checked with margin: Lemma 5 yields 0.45 where 0.25 is claimed |
| Proposition 6 | About 98% | Short explicit calculation |
| Tables 1 and 2 | About 98% | Reproduced by hand |
| Companion runs as described | About 85% | Read, not executed |
| Applicability to hydrogen in a real cavity | Low | P1-1 and P1-2; the paper itself disclaims much of this |

## What could change this assessment

**Upward**
- The same transfer, work and energy bounds in a space containing both 1s spin states and the positive 3d orbital.
- A threshold obtained at fixed J_z with genuine escape channels.
- A small-window calculation showing P(T) near one and W(T) near zero.

**Downward**
- A small-window calculation giving a ground energy below the bare value minus η, P(T) < 1/4, or |W(T)| > k/2000.
- A direct spinor integration that disagrees with `eq:links`.
- A link missed in the counts of Lemma 3 or Lemma 5.

## Checks performed and not performed

**Performed by hand**
- Orbital equations, trial energies and current moments.
- All link coefficients.
- The constants in Lemmas 2, 3 and 5.
- Window convergence, the evolution estimate and Proposition 4.
- The amplitude reconstruction, the work bound and Proposition 6.
- All printed table values.
- A line-by-line reading of the code and tests.

The perturbative sizes quoted above are my own estimates, not bounds.

**Not performed**
- I ran no program or test and did not compile the manuscript.
- I could not verify the manifest or the notation digests.
- I could not verify the NIST values or the linked repository.
- I could not check the cited literature, so I give no judgement on novelty.