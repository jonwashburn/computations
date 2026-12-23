Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: SALVAGEABLE COMPONENT

## Assessment

For one explicitly specified infinite matrix, the paper proves three things. The atom has a unique ground state, its essential spectrum over all J_z sectors starts at the dressed ion energy plus m, and a matched receiver fed by a bare 2p electron gains at least 499k/2000 beyond the mean switching work. I rechecked each estimate in the proofs and found no error, so acceptance covers Theorem 1 and Propositions 4 and 6 as stated, for that matrix; the paper does not claim more for hydrogen in free space or in a real cavity. Whether the bounds survive a larger set of orbitals and light modes remains open. The most important issue lies there: the paper omits the reverse wave of the other circular polarization and flags this only in words, yet by my estimate it would cut the ideal transfer at time T from 1 to 0.24, just below the stated floor of 1/4.

## Central claims

Symbols follow the paper:
- k is the bare 2p–1s spacing.
- a is the 2p–1s emission amplitude.
- σ is the single-photon coupling scale.
- T is the transfer time.
- P is the probability that the receiver is excited.
- W is the mean switching work.

Results are numbered by the LaTeX counter (Theorem 1, Lemmas 2, 3 and 5, Propositions 4 and 6). Equations are cited by source label.

| Claim | Location | Status | Support |
|---|---|---|---|
| Selected orbitals have levels e_n; negative trial energies lie below −m | §2.1, `eq:negative` | Proved | Radial equations and ⟨1/r⟩ rederived |
| The current maps 1s to a state of mean energy below −m | §2.2, `eq:image` | Proved | Both moments rederived |
| Couplings c_j are positive and square-summable; σα/12 ≤ a ≤ σα | §2.3–2.4, `eq:links`, Lemma 2 | Proved | Spin products, signs and constants rederived |
| Off-diagonal row sums are at most a quarter of the diagonal excitation energy plus k/2 | §3.1, Lemma 3 | Proved | Move count and constants checked |
| Unique ground states and unitary dynamics without occupation caps | §4, `eq:anchor`, `eq:window`, `eq:motion` | Proved | Localization and overlap arguments checked |
| Essential spectrum over all J_z starts at I + m; binding within 180α³k of m − g | §5, Prop. 4, `eq:binding` | Proved | Both directions checked |
| Each joint outcome has probability at least 1/4 | Theorem 1(2), Lemma 5, §6.3 | Proved | Reworked below |
| The ground state can click, with kP ≤ W ≤ k/2000 | Theorem 1(1), `eq:click`, `eq:work` | Proved | Work bound reworked below; click argument checked |
| Excited surplus kP − W ≥ 499k/2000 at T | Theorem 1(2), `eq:net`, §7.3 | Proved | Follows from the transfer and work bounds |
| The joint outcomes are impossible from the dressed ground state | Theorem 1(2), §7.1 | Proved | J_z conservation |
| Subtracting the free filled energy fails as matter modes are added | §8, Prop. 6 | Proved, for a separate free model | Spinors, overlap and trial energy checked |
| Table 2 and the N = 3 figures | §9 | Calculated | My estimates agree at printed precision |
| Omitted modes and orbitals would matter in an implementation | §2.3, §9 | Prose argument | Supported by my estimate in P2-1 |
| Fixed source, one orbital per J_z, two modes, mode volume (2π/k)³, lossless receiver of strength exactly a, sudden switching, bare 2p start | §1–§3 | Assumed premises | Declared, not derived |
| "Hydrogen", "hole", "binding" and "cavity" stand for the physical objects | Title, §1–§2, §5 | Physical identification | Argued in prose; limits mostly stated |

## Independent reworking

### 1. The transfer floor (§6)

Let w(t) evolve from x, the bare 2p electron with no photons and a ready receiver. The norm of (H − E\*)w is conserved and at most 3σ.

- **Exits that create a hole.** In a row next to x, y or z with one hole, the diagonal cost is at least 9m/5 and the off-diagonal sum at most 9σ. The amplitude there is below 7σ/m. These rows couple back with total strength at most 3σ, so they drive each resonant amplitude by at most 21σ²/m ≤ 0.0252a.
- **Exits without a hole.** The only others lead from y and z to 2p with an added reverse photon. They cost 2k, and their amplitude is at most (3.45/40 + 6/4000)/2 = 0.044.

This reproduces `eq:force`, and the three combinations S₊, S₋ and S₀ then give the stated floors.

The same lemma gives more than the paper claims. S₀ is not driven by f_y, so its error at T is at most 0.097aT, whereas the paper assigns 2aT/9 to all three combinations. Keeping that distinction gives |w_z(T)| ≥ 1 − (π/√2)(2·0.1974 + 2·0.097)/4 = 0.673. Hence P_z(T) ≥ 0.45, and the guaranteed surplus rises to about 0.45k. The half-time floor becomes 0.30.

### 2. Switching work (§7.3)

The contact term couples only (p, ready) to (p−1, fired), with entry a√p. Therefore ‖V_c v‖² ≤ a² Σ(p+1)|v|². Since k(p+1) ≤ D − g + k ≤ 2(H − g + k) by `eq:reserve`, a state of mean energy at most g + k satisfies ‖V_c w‖ ≤ 2a ≤ k/2000. A ready state has zero mean contact energy, so all the work is done at disconnection and |W| ≤ 2a.

After disconnection the energy is at least A + kP, which gives kP ≤ W for the ground state. That inequality is general: it needs only that A is the lowest energy of the isolated atom and field. The model-specific content is the existence of the ground state, the bound on W and the floor on P(T).

### 3. The N = 3 figures, without the code (§9)

I estimated these by second-order perturbation theory at the inputs of Table 2. The levels of x, y and z shift by −5.57, −3.99 and −2.19 × 10⁻⁸ eV. The contributions are c₀²/2m and c₃²/2m from virtual pairs (c₀ ≈ σ = 0.19633 eV, c₃ ≈ 0.6906σ) and a²/2k from the added reverse photon. The x–z difference is Δ = −3.38 × 10⁻⁸ eV.

| Quantity | My estimate | Paper |
|---|---|---|
| a | 2.8307622 × 10⁻⁴ eV | 0.00028307622 eV |
| 1 − P_z(T) | (Δ/2a)² + (a/2k)² + small = 3.76 × 10⁻⁹ | 3.76 × 10⁻⁹ |
| W(T)/k | −Δ/k = 3.31 × 10⁻⁹ | 3.31 × 10⁻⁹ |
| P_y(T/2) | 0.5 + 1.2 × 10⁻⁹ | 0.500000001 |

The agreement is strong evidence that the printed figures follow from the stated matrix.

## Checks I could make

- **By derivation:** the algebra and constants of the displayed estimates, Table 1, and Table 2 to eight digits.
- **By counting partitions in a box:** the N = 3 matrices have 39, 24 and 62 labels and 92, 48 and 160 links. These match the README and `tests/test_window.py`.
- **By reading:** the orbital, current, matrix, work and manifest code against the paper's definitions.
- **Not done:** I executed no code.

## Cross-examination

- **Hypotheses.** The numerical inequalities hold throughout 0 < α ≤ 1/100. The proof uses σ only through upper bounds and the ratio a/σ, so Theorem 1 holds unchanged for any mode volume of at least (2π/k)³.
- **Circularity.** I found none. The receiver strength and T are both set from a, so full transfer in the three-state comparison is by design. The theorem's content is the bound on leakage, which is derived.
- **Alternatives.** The main rival explanation of a click is energy supplied by the switch. The balance kP − W answers it, and the bare 1s control limits the same quantity to η.
- **Conventions.** σ matches standard field quantization with charge √(4πα). For small α, a tends to 16σα/81, the usual 2p–1s dipole value.
- **Measurements.** The floors refer to projective tests of bare occupations, in separate runs, while matter and light still interact. The energy claim refers to ensemble means. The paper states both.
- **Error control.** The analytic bounds are uniform in the window. At N = 3 and time T, `eq:motion` bounds the squared error only by about 2 × 10⁵, against a trivial bound of 4. The finite figures therefore have no useful truncation bound, as the paper concedes.
- **Code against paper.** The moves, energies, signs and definition of work agree. The notation digests in `check_paper.py` detect edits and are not evidence for the mathematics, as the README says.

## Problems, in order of severity

**P0:** none found.

**P1:** none found.

**P2-1. The nearest omitted light mode is not quantified** (§2.3, last paragraph; Theorem 1(2)).
- *Problem:* The paper notes that a reverse wave of the other circular polarization could compete at resonance. It couples 2p to 1s with the same strength a. Adding it to the three-state comparison gives four states in a row with equal links. Then P_z(T) = (1/5)[cos(φaT) − cos(aT/φ)]² = 0.24, where φ is the golden ratio.
- *Consequence:* Neither the 1/4 floor nor the 499k/2000 surplus holds in that enlarged comparison. Both depend on suppressing this mode.
- *Remedy:* Print the number and a tolerance. A competing coupling a′ adds at most a′ to |f_x|, and a receiver detuning enters |f_z| the same way. The final step of §6.3 has room for about 0.019a, or 0.078a with the bookkeeping above.

**P2-2. The orbital selection shapes more than the text says** (§2.1; §9, Reproducibility).
- *Problem:* The chain keeps almost all of the current image of 1s, since c₀ ≥ (1 − 3α²)σ. It keeps only about 2 × 10⁻⁶ of the squared norm of the corresponding image of 2p, because 1s occupies that J_z slot. Section 2.1 disclaims the discarded part of h_D v_j but does not mention this discarded current.
- *Consequence:* The N = 3 deficit and work are governed by c₀²/2m, a pair channel open to 2p and blocked for 1s. Giving 2p a comparable channel would cancel most of both, so these figures are not estimates for hydrogen.
- *Remedy:* Say so. Also consider restoring the positive 3d orbital at j = 2 and filling only j < 0. The new exit from 2p has strength about 0.75a and detuning about 1.2k, which I estimate adds 0.05a to |f_x|. The pair exits through site 2 disappear, so the method appears to give the same floor for this more natural chain.

**P2-3. The size of the ground-state click is not given** (abstract; Theorem 1(1); §7.2).
- *Problem:* At the inputs of Table 2, the component of the dressed ground state that feeds the receiver has amplitude about 1.1 × 10⁻⁹. Leading-order perturbation theory then keeps the click probability near or below 10⁻²⁷. The proved ceiling is 5 × 10⁻⁴.
- *Consequence:* The effect that opens the paper is real in the model but far too small to observe. A reader may mistake the ceiling for its scale.
- *Remedy:* Give the estimate beside the ceiling.

**P2-4. The printed finite binding energy does not test the interaction** (§9, Reproducibility).
- *Problem:* I₃ + m − A₃ ≃ 13.613054 eV equals the bare m − g of Table 2 in every printed digit. The second-order shift is about −3.4 × 10⁻⁸ eV.
- *Consequence:* This figure would look the same with the off-diagonal entries removed, so it does not support the statement that these figures "test the entries".
- *Remedy:* Print the shift, which `window.py` already computes as `B3_minus_bare_eV`.

**P2-5. The package may reject its own distribution** (`reproduce.py`, `SHA256SUMS`).
- *Problem:* `comparison.csv` is supplied beside the sources but appears in neither the manifest nor the fixed file list. The command also refuses every interpreter except CPython 3.10.12.
- *Consequence:* If the file ships in that directory, the documented command stops with "unexpected file or cache comparison.csv".
- *Remedy:* Move or list the file, and accept a range of Python versions with a numerical tolerance.

**P2-6. The explanation of the NIST mismatch is misleading** (§9).
- *Problem:* The text attributes the mismatch to "the fixed source, rounded inputs and restricted set of modes". With textbook constants, about 0.0072 eV of the 0.0146 eV excess comes from rounding m and α, and about 0.0074 eV from neglecting recoil. Radiative effects are of order 3 × 10⁻⁵ eV.
- *Consequence:* The mode restriction is presented as a comparable cause when it is not.
- *Remedy:* Give the two numbers.

**P2-7. H is defined through one sequence of windows** (§4.3).
- *Problem:* The text does not say whether another exhaustion would give the same operator.
- *Consequence:* A reader may doubt that the dynamics is unique.
- *Remedy:* By `eq:row`, the interaction is form-bounded by the diagonal with relative bound 1/4. The KLMN theorem then defines H directly as a form sum, and the windows are its compressions. One sentence settles the point.

**P2-8. Presentation.**
- The floors in §6.3 can be raised as shown above.
- "At a common time define" in §2.1 looks like a leftover.
- T, B and V each carry two meanings.
- Quoting T ≈ 5.2 ps would help readers.
- The threshold proof in §5 is of HVZ type and could say so.

## Mathematical status and practical use

The proofs do not depend on the numerics, which serve as consistency checks on the matrix entries and agree with my separate estimates. Nothing in the paper is tested against experiment, and the NIST comparison is only context.

The reusable parts are the four-component current integrator, the occupation-number matrix builder with its second adjacency check, and the leakage-plus-work argument as a template for resonant transfer. The package is not a design tool. N = 3 and the input constants are fixed in the finite-window code, and the receiver is lossless and perfectly matched.

## What is solid, and at what scope

- **Theorem 1** holds for 0 < α ≤ 1/100, the stated chain, modes and receiver, and sudden switching.
- **Proposition 4** holds as a comparison across J_z sectors. At fixed J_z the spectrum is discrete, so B is not the energy of any ionization process in the model.
- **The impossibility of the joint outcomes** from the dressed ground state rests only on J_z conservation and a ground state at J_z = 1/2.
- **Proposition 6** holds for the free axial model. It says nothing about the interacting atom–ion difference.
- **Table 2 and the printed N = 3 digits** are sound as values for this model.

## Confidence

| Claim | Confidence | Reason |
|---|---|---|
| Theorem 1, within the model | About 97% | Every step rechecked; the finite figures agree with a separate estimate |
| Proposition 4 | About 95% | Both directions rechecked; standard type of argument |
| Proposition 6 | About 99% | Short explicit calculation |
| Printed numbers | About 97% | Reproduced by separate estimates, but the code was not run |
| The floors in a realistic cavity | Low | One omitted resonant mode already breaks them in the comparison |

My four-state and second-order results are leading-order estimates, not bounds.

## What would change this assessment

**Upward:**
- the same theorem with the omitted reverse polarization included, or with an explicit suppression tolerance
- a version with both 1s spin states and the positive 3d orbital
- control of the atom–ion difference that is uniform as matter modes are added
- a clean run of the package by an independent party

**Downward:**
- a configuration that violates `eq:row`
- a near-resonant exit missing from the list in Lemma 5
- program output that disagrees with the printed digits

## What I could not verify

- that the programs run, that the tests pass, or that the hashes match
- the claimed agreement of the two propagation methods within 10⁻¹²
- the content of `results.json`, which was not supplied
- the cited literature, the quoted NIST values at source, and the novelty of the results