Theory / Claims Verdict: ACCEPT

Engineering Utility Verdict: SALVAGEABLE COMPONENT

# Referee report: "Stable Hydrogen and Observable Light in a Relativistic Cavity Model"

## Summary

The paper defines one infinite matrix: a chain of Dirac–Coulomb trial orbitals (one per axial angular momentum), a filled negative reference, two photon modes and a two-level receiver. Within that model it establishes four things:
- unique ion and atom ground states;
- an atomic essential spectrum starting at I + m;
- the bound kP ≤ W ≤ k/2000 for the dressed ground state;
- net delivery of at least 499k/2000 from a bare 2p state.

I reworked the inequalities behind each of these and found no error. How far they carry over to hydrogen in a cavity remains open, because the paper gives no error estimate for the omitted orbitals and modes and no tolerance for detuning, loss or mismatch. That is also the most important issue: if the suppressed reverse mode of the same angular momentum is restored at equal strength, the resonant four-state problem gives P_z(T) = 0.240 instead of 1, just under the paper's floor of 1/4. The paper states the suppression as an assumption, so this limits its reach and does not falsify a claim.

## Central claims and their support

Locations use the labels in `main.tex`.

| Claim | Location | Status | Support, as I found it |
|---|---|---|---|
| Orbital energies e_n, and −e_n − 2αd_n/γ_n < −m for the negative trials | Sec. 2, `eq:negative` | Proved | Radial equations and expectations rederived |
| The 1s current image has spectral weight below −m | Sec. 2, `eq:image` | Proved | Norm and mean rederived; my −511031.76 eV matches `image_mean` |
| Current links c_j and their bounds | Sec. 2, `eq:links`, `lem:scale` | Proved | Every link family rederived from the spinors |
| Real links for both modes; no extra fermionic sign | Secs. 2–3, near `eq:links` and `eq:moves` | Prose arguments | Correct |
| Interaction floor with allowance η | Sec. 3, `lem:rows`, `eq:price` | Proved | All constants rechecked; η is far from sharp |
| Unique ground states and well-defined dynamics | Sec. 4, `eq:window`, `eq:motion` | Proved | Rechecked, and confirmed by a second route |
| Atomic essential spectrum starts at I + m | Sec. 5 proposition, `eq:penalty` | Proved | Trial sequence and localisation rechecked |
| B differs from m − g by at most η, and 0 < k < B | `thm:main`, `eq:binding` | Proved for the chain | Follows from the floor and the threshold |
| Dressed ground state: P > 0 at short times, kP ≤ W ≤ k/2000 | `thm:main` item 1, `eq:click`, `eq:switch`, `eq:work` | Proved | Rechecked, including domains |
| Bare 2p state: P_y(T/2) and P_z(T) at least 1/4 | `thm:main` item 2, `lem:drive`, `eq:force` | Proved | Exits enumerated and constants rechecked |
| Net delivery at least 499k/2000 | `eq:net` | Proved | Corollary of the two rows above |
| Joint outcomes impossible from the dressed ground state | Sec. 7, first subsection | Proved from J_z conservation | The larger event needs the missing 1s spin state |
| Subtracting the free filled energy can fail | Sec. 8, `prop:uv` | Proved for a separate free model | Leaves atom–ion differences open, as stated |
| The omitted reverse mode would compete at resonance | Sec. 2, "Two waves and their strengths" | Prose argument | Correct; quantified in problem 1 |
| Table `tab:scales` and the N = 3 readings | Sec. 9 | Numerical | Agrees with my hand calculation; no error bound for the infinite chain |
| Fixed source, orbital selection, filling, two modes at the bare gap, V = (2π/k)³, matched lossless receiver | Secs. 2–3 | Assumed premises | Openly stated |
| The chain represents hydrogen in a cavity | Title, Sec. 9 | Physical identification | No error estimate |

## Examination

**Hypotheses.** Four restrictions carry the argument:
- one orbital per J_z;
- removal of the other 1s spin state;
- a negative trial in place of the stretched 3d orbital;
- two modes fixed at the bare gap.

Only three links join filled and empty sites (−1 to 0, 1 to 2, 2 to 3), so the response of the filled reference is finite by construction. `prop:uv` shows what that choice avoids.

**Reasoning and circularity.** I found no circular step. The ground states, threshold and work bounds all rest on the row estimate in `lem:rows`. The resonance is a design input, since the mode energy, receiver gap and receiver strength are set to the model's own k and a. What is proved is that the other occupations do not spoil the transfer.

**Alternatives.** For the dressed ground state, the variational principle excludes the reading that the atom gave up ground-state energy. For the bare 2p state, switching supplies at most 2a. The threshold I + m is an accumulation of discrete levels over different J_z. No continuum exists at fixed J_z, so B is not an ionization energy, as Sec. 5 says.

**Conventions.** Energies are relative to the filled reference. W is the mean work done on the system at both switches. J_z includes p − u + b, with holes counted negatively. The code uses the same signs.

**Measurements.** The joint tests assume projective resolution of bare orbitals, holes and both photon numbers. The inclusive test needs only the receiver bit. Work and net delivery are ensemble means, and the paper keeps these apart from single events.

**Error control.** The theorem rests on hand inequalities, and `physics.budgets` repeats their scalar arithmetic in exact fractions. The integrals are compared across methods without interval enclosures. The paper's window bounds are uninformative at N = 3:
- `eq:window` allows 3k/2 ≈ 15.3 eV.
- The sandwich from `eq:price` allows η, still about 2 × 10⁴ times the printed shift.
- `eq:motion` needs N above about 6.4 × 10⁵ at time T.

The paper says the finite figures carry no such estimate.

**Executable material.** By reading, `window.py` builds the matrix of `eq:moves`, checks adjacency by a second rule and propagates by two methods. `check_paper.py` compares the manuscript with fresh numbers and with strings and digests stored in the checker. For the symbolic formulas, a pass shows agreement and not validity, as the README says.

## Steps I reworked

**1. Current links.** Between successive unrotated orbitals, r² v†_{j−1} C v_j equals 2iF_nG_{n+1}(1 − μ²)ⁿ, because the two terms in F_{n+1} cancel. With F_n = −β_nG_n and the factor i, this gives σβ_n f_n. I repeated the calculation at j = 0, 2 and 3 and for the reflected orbitals, and recovered every line of `eq:links` with positive sign. For small α, f_1 = (2/3)(6/1.5⁴)/2 = 0.39506, so a ≈ 2.8308 × 10⁻⁴ eV. The table prints 2.8307622 × 10⁻⁴.

**2. Transfer bound.**
- From x the only hole-free exit is y. The extra hole-free exits from y and z are (2p,1,1,0) and (2p,0,1,1), each 2k above resonance.
- Hole exits contribute at most 3σ·7σ/m ≤ 0.0252a. The other two amplitudes are at most 3.51/80 = 0.0439. Both fit within `eq:force`.
- Then 0.026 + 2.5 × 0.071 = 0.2035 < 2/9 and aT = 2.2214 < 9/4. The phase error is at most 1/4 at T/2 and 1/2 at T.
- Since S₊ − S₋ = 2√2 w_y and S₊ + S₋ − 2S₀ = 4w_z, the amplitudes are at least 0.530 and 1/2. The proof in fact gives P_y(T/2) ≥ 9/32.

**3. Floor and switching work.** The constants in `eq:price` and `eq:switch` are correct, and |W| ≤ 2a follows for initial energy up to g + k. The same inequalities give more for the dressed ground state. Contact links (p,0) to (p−1,1), so |W| ≤ a⟨p + b⟩ ≤ (a/k)⟨D − g⟩ ≤ 8aη/k. Hence P ≤ 36α⁴, at most 3.6 × 10⁻⁷ over the whole range of α.

**4. The generator by another route.** Let κ_i = 10σ√(h+1)(√(p+1) + √(u+1)). The proof of `lem:rows` gives y_i ≤ κ_i ≤ (D_i − G)/4 + k/2, and κ changes by at most a factor 2 along any link. Schur's test then gives ‖Yv‖ ≤ √2‖((D − G)/4 + k/2)v‖, a relative bound of 0.354.

By Kato–Rellich, H is self-adjoint on Dom(D) with or without contact, and finite vectors form a core. This confirms the domain equality in Sec. 7. It also shows that the limit in Sec. 4 does not depend on the chosen windows.

**5. Finite-window output.** Perturbation theory from the labels near each starting state reproduces the supplied file. The last row also needs the effective x–y link through a pair state and (2p,1,1,0).

| Quantity | By hand | `results.json` |
|---|---|---|
| I₃ (eV) | −5.57005 × 10⁻⁸ | −5.5700533 × 10⁻⁸ |
| A₃ − g (eV) | −2.19103 × 10⁻⁸ | −2.1910291 × 10⁻⁸ |
| Binding shift (eV) | −3.37902 × 10⁻⁸ | −3.3790242 × 10⁻⁸ |
| W(T)/k | 3.30958 × 10⁻⁹ | 3.3095811 × 10⁻⁹ |
| 1 − P_z(T) | 3.7589 × 10⁻⁹ | 3.7590 × 10⁻⁹ |
| P_y(T/2) − 1/2 | 1.2516 × 10⁻⁹ | 1.2516035 × 10⁻⁹ |

I also recounted the three blocks as partitions in a box. The counts are 39, 24 and 62 labels with 92, 48 and 160 links, matching the file.

## Checks performed

All checks were by hand and by reading:
- the derivations above and the remaining inequalities of Secs. 2–8;
- the scalar chain in `physics.budgets`;
- g, m − g, k and η in `tab:scales` to the printed digits, and a and T to about four;
- consistency among manuscript, README, code and supplied output.

I ran no code. A request for a second automated reading timed out, and nothing here relies on it.

## Problems in order of severity

I found no P0 or P1 problem. The following are all P2, ordered by consequence.

1. **No tolerance around the tuned point.**
   - *Location:* Sec. 2, end of "Two waves and their strengths"; Sec. 3, after `eq:moves`.
   - *Problem:* the delivery bound assumes exact resonance, equal strengths, no loss and complete suppression of the reverse +1 mode. With that mode restored at strength a, P_z(t) = (1/5)[cos(φat) − cos(at/φ)]² with φ = 1.618, which is 0.240 at T.
   - *Consequence:* no apparatus with a nonzero imperfection is covered.
   - *Remedy:* quote this number. Turn the unused margin 337a/18000 ≈ 0.0187a into a detuning tolerance, about 5 × 10⁻⁶ eV at the illustrated inputs once the exit constants are rechecked. For a standing-wave cavity, a receiver of strength √2a coupled to the symmetric combination of both +1 modes restores a three-state chain.

2. **Names broader than the model.**
   - *Location:* title; header and caption of `tab:transfer`.
   - *Consequence:* "Stable Hydrogen" and "Full two-mode model" can be read as hydrogen coupled to two modes, not as a chain with one orbital per J_z.
   - *Remedy:* name the chain in the title or a subtitle, and write "all chain occupations" in the table.

3. **Size of the ground-state click.**
   - *Location:* abstract; `thm:main` item 1; Sec. 7.
   - *Problem:* the opening question concerns this preparation, but the paper gives only P > 0 and P ≤ 1/2000. Its own inequalities give 36α⁴. My leading-order estimate of the maximum, which is not a bound, is about 9 × 10⁻²⁸ at the illustrated inputs.
   - *Consequence:* readers may imagine an observable effect where the model has one of principle only.
   - *Remedy:* state the sharper bound and an estimate. Add the 38-state block (2J_z = 1, receiver attached) to `window.py`.

4. **Loose headline constant.**
   - *Location:* `lem:rows`, proof of `eq:price`.
   - *Problem:* the step y_o ≤ 20σ replaces a few known exits by a generic count. Using c_0, c_2, c_3 for the ion and c_2, c_3, a for the atom gives η = α³k/3, 540 times smaller, by the same proof.
   - *Consequence:* the stated allowance obscures the scale of the effect.
   - *Remedy:* sum the actual exits.

5. **Meaning of the N = 3 figures.**
   - *Location:* Sec. 9, Reproducibility.
   - *Problem:* the printed shift and the printed work are the same second-order combination with opposite sign. Its value is −c₀²/2m + a²/2k = (−3.77 + 0.39) × 10⁻⁸ eV. The dominant term is the pair link between the trial orbital at j = −1 and 1s, which is open in the ion and blocked in the atom.
   - *Consequence:* the two figures are not independent tests, and the sign reflects a selection with no error estimate.
   - *Remedy:* say so in the text.

6. **Indirect operator theory.**
   - *Location:* Sec. 4; "Contact and disconnection" in Sec. 7.
   - *Consequence:* the argument is hard to follow and leaves uniqueness of the self-adjoint extension unstated.
   - *Remedy:* add the argument in step 4. Together with the finite label count at fixed J_z in Sec. 5, it also gives existence of the ground states directly.

7. **Overloaded notation.**
   - *Location:* throughout, especially Secs. 4–8.
   - *Problem:* G is both a radial function and the energy origin. The letter z is a coordinate, a configuration, a cutoff weight and a momentum index. B is both the binding and a row sum.
   - *Consequence:* checking is slower than it needs to be.
   - *Remedy:* add a symbol table and rename a few quantities.

8. **Rigid companion code.**
   - *Location:* `window.parameters`, `reproduce.version`, `reproduce.payload`.
   - *Problem:* the finite calculation accepts one calibration and N = 3 only, and the runner accepts only CPython 3.10.12. The manifest omits `generated/`, which would also stop a run if left beside the sources.
   - *Consequence:* convergence studies need edits, and the origin of the supplied output cannot be checked from the manifest.
   - *Remedy:* parameterise N and α, accept later interpreters, and publish output hashes.

## Mathematical status and practical usefulness

The theorem stands on its analytic proof and does not need the computations. Nothing is tested empirically. The NIST values serve only as a comparison, and the paper rightly infers no radiative correction from them.

In practice, the link integrals in `spinor.py` and `physics.py` and the block construction in `window.py` are reusable as reference code for an enlarged chain. They provide neither design numbers for a cavity nor a prediction for hydrogen.

## What is solid, and at what scope

- **The specified matrix, 0 < α ≤ 1/100:** the row estimates, unique ground states, threshold at I + m, binding bound, and both sets of receiver bounds.
- **Any system started in its ground state with a ready receiver:** kP ≤ W, by the variational principle.
- **The free axial family at fixed coupling:** no uniform lower bound after subtracting the free filled energy.
- **m = 511000 eV and α = 1/137:** the tabulated scales, and the N = 3 readings as properties of that finite matrix.

## Confidence

- **Theorem and Sec. 5 proposition, as statements about the matrix:** about 95%. I rechecked each inequality, the generator has a second proof, and hand perturbation theory matches the output.
- **`prop:uv`:** about 98%. The proof is short and fully checked.
- **N = 3 figures:** about 97%. They agree by hand to four or more digits, though I did not run the code.
- **Relevance to real hydrogen in a cavity:** low. No estimate supports it, and one omitted mode matters at leading order.

## What could change this assessment

**Downward:**
- a link missing from `eq:moves`, or a hole-free exit missing from `lem:drive`;
- a fresh run that disagrees with the supplied output;
- an enlarged chain, with the second 1s state or the positive 3d orbital, in which the binding difference or net delivery fails. This would lower the paper's relevance and leave the theorem intact.

**Upward:**
- the same bounds with those states restored;
- a proved tolerance for detuning, loss and residual coupling to the omitted mode;
- certified error bars connecting the finite window to the infinite chain.

## Not verified

- Execution of the programs and tests.
- The SHA-256 values and the origin of the `generated/` files.
- The NIST entries, the descriptions of cited literature and the linked repository.