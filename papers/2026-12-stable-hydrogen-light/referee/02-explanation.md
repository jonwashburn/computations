Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE
Engineering Utility Verdict: N/A (pure theory)

## Summary

For one explicitly defined matrix model, the paper proves that the atom and the ion each have a unique ground state and bounds the atom's binding energy. It also proves that a matched receiver, started from a bare 2p electron, ends with at least 0.2495k of mean energy beyond the work done at its switch. I reworked the main inequalities by hand and found no error in Theorem 1 as stated; whether any of it survives more orbitals, other light polarisations or a radiation continuum remains open. The most important problem is one of explanation: the paper, film and web page credit the lowest energy to filling the negative levels, but in the selected chain a lone electron has an energy floor even with those levels empty. Two other limits also need stating: the ionisation threshold lies in angular-momentum sectors the atom cannot reach by itself, and the 25% figure at time T depends on leaving out a light mode that is exactly degenerate and equally coupled.

## 1. Central claims and their support

Equation labels are those in the LaTeX source, since I had no compiled PDF. Theorem numbers follow the source's shared counter.

| Claim | Location | Kind | Support |
|---|---|---|---|
| Ion and atom each have a unique ground state | Theorem 1; §4.2–4.3, `eq:anchor`, `eq:window` | Proved, for the model | Follows from Lemma 3. Checked. |
| Binding differs from m−g by at most η=180α³k, and k<B | Theorem 1, `eq:binding`; `eq:price`; end of §5 | Proved, for the model | I get 178.2α³k before rounding. |
| Atomic essential spectrum starts at I+m | Proposition 4 in §5, `eq:penalty` | Proved over all angular momenta together | Checked. Reading it as the cost of removing the electron is a physical identification (P1.2). |
| Joint outcomes have probability at least 1/4 at T/2 and T | Theorem 1(2); Lemma 5, `eq:force`; §6.3 | Proved, for two modes | Rederived (3B). |
| From the ground state, P(t)>0 at short times and kP≤W always | Theorem 1(1); §7.2–7.3, `eq:click`, `eq:work` | Proved, for the model | Checked, including the domain argument. |
| Net gain at least 499k/2000, with work at most k/2000 in magnitude | `eq:net`, `eq:switch`, `eq:work` | Proved, for the model | Checked. |
| The joint test never succeeds from the ground state | §7.1, `eq:axial` | Proved | Exact, given that a fired receiver is assigned one unit of J_z. |
| The 1s current has weight below −m | §2.2, `eq:image` | Proved identity | Rederived. |
| Subtracting the free filled energy gives no uniform floor | Proposition 6 in §8 | Proved, for a separate free model | Checked, with its summability criterion. |
| Filling the negative levels provides the floor | §1 first bullet; §2 opening; end of §2.2; script L09–L14; page, "Why there is a bottom" | Prose argument | Not true of this model (P1.1). |
| One orbital per J_z, a negative trial state at j=2, filled reference, two modes with V=(2π/k)³, k equal to the bare spacing, receiver strength a, no force between mobile charges | §1, §2.1, §2.3, §3 | Assumed premises | Declared. Consequences only partly stated (P1.3, P2.3). |
| "Hydrogen", "cavity", "detector" | Title, §1, §9, script, page | Physical identification | Supported only for the bare 1s and 2p energies and one optical matrix element. |
| Table 2 | §9 | Calculated | All six entries reproduced by hand. |

## 2. How the parts fit together

**Hypotheses.** The condition α≤1/100 enters through k≤2mα²/5, σ≤k/40 and similar small-parameter bounds. The stability proof needs orbital energies in a bounded range, a finite Σc_j² and a fixed k>0. All three come from the choice of orbitals and modes.

**Circularity.** I found none in the proofs, but much of the outcome is put in by design. Binding is close to m−g because the bare orbitals are Dirac–Coulomb states. The comparison transfer is perfect at T because the receiver's gap and strength are set to k and a. The theorem adds that the remaining couplings do not spoil this, so it is a robustness result.

**Alternative explanation.** The two preparations differ in two ways: one is excited and undressed, the other is the dressed ground state. I checked whether the undressed start could itself produce the surplus, and it cannot. The argument of §7.3 applied to a bare 1s start gives kP−W ≤ g−A ≤ η ≤ 1.8×10⁻⁴k.

**Conventions and measurements.** The block convention, phases, mode normalisation and sign of W are consistent throughout. Readings are ideal projective counts of bare occupations, and the readings at T/2 and T belong to separate runs, as stated.

**Error control.** Every rounding I checked goes in the safe direction. The tightest margins are:
- 178.2 against 180 in η
- 0.0439 against 0.045 for the configurations with an extra reverse photon
- 0.494 against 0.5 in the amplitude error at T

**Script and page.** Their physics numbers agree with the paper, including 52.9%, 39.7% and 7.5% at 0.35T and the 24.95% net figure. Two of their explanations do not hold up (P1.1, P1.3).

**Executable material.** None was supplied.

## 3. Independent rework

**A. The optical matrix element.**
- From the spinors in §2.1, r²v₀†Cv₁ = 2iF₁G₂(1−μ²) before normalisation, which reproduces a=σβ₁f₁.
- At leading order f₁=32/81, so a=(16/81)σα, inside the range given in Lemma 2.
- With the relativistic and retardation corrections I get a=2.8307622×10⁻⁴ eV and T=7847.5029 eV⁻¹, as printed.

**B. The transfer bound.** In the paper's notation, x is the 2p start, y is 1s with a forward photon, and z is 1s with the receiver fired.
- Without a hole, x has no further exit. Each of y and z has one, at an extra cost of 2k.
- I recover amplitudes of at most 0.0439 there, and a drive through pair states of at most 21σ²/m ≤ 0.0252a. Both are inside Lemma 5.
- With T=2.2214/a, the printed constants give errors of at most 0.439 for S₊ and S₋ and 0.215 for S₀.
- Hence the amplitude of z at T is at least 0.67, so the paper's 1/2 is safe.

**C. The floor with no levels filled.**
- By `eq:negative`, ε = −m(1+s)/√(1−s) with s=α²/n², so n=1 is lowest.
- A lone electron has one move each way, each of strength at most σ. Its row sum is at most 2σ(√(p+1)+√(u+1)).
- With σ≤k/40 this gives H ≥ −m(1+α²)/√(1−α²) − k/10.

**D. The spectrum at fixed J_z.**
- In `eq:axial`, only the reverse photons and a hole at site 2 (which contributes −5/2) enter negatively.
- If the diagonal energy D is bounded, then so are the numbers of holes and photons. With J_z fixed, the occupied sites are then bounded too.
- So finitely many configurations lie below any energy, and by `eq:reserve` the spectrum in each fixed-J_z sector is purely discrete.

**E. The omitted polarisation.**
- Add the reverse wave with J_z=+1. The resonant states form a four-site chain with equal links a, starting on the second site.
- With τ=at and φ=(1+√5)/2, the amplitude of the fired state is [cos(φτ)−cos(τ/φ)]/√5.
- At T this is −0.490, a probability of 0.240.

**F. The size of the ground-state click.** Let ψ be the ready ground state, H₁ the connected Hamiltonian and V_c the contact term.
- (H₁−A)ψ = V_cψ, whose squared norm is at most a²·8η/k by `eq:price`.
- By `eq:isolate`, the rest of the spectrum of H₁ lies at least k/4 above A.
- Hence P(t) ≤ 64(a/k)²(8η/k) ≤ 5.8×10⁻³α³ at every t.

## 4. Checks made

By hand I rederived:
- the orbitals and their energies, `eq:image` and every entry of `eq:links`
- Lemmas 2, 3 and 5
- the convergence and domain arguments of §4
- Propositions 4 and 6
- the work bound in §7.3 and both tables

I also compared the physics numbers in the script and page with the paper. I ran no code, compiled nothing, diagonalised no finite window and opened no cited source.

## 5. Problems, in order of severity

**P0.** None found.

### P1

**P1.1 The stated reason for the energy floor does not apply to this model.**
- *Where:* §1 first bullet; opening of §2; last paragraph of §2.2; script L09–L14; page, "Why there is a bottom".
- *Problem:* The full Dirac operator has no floor, but the selected chain does.
  - Its energies never fall below about −1.00015m, and one electron on it has a floor with every negative site empty (3C).
  - The floor comes from the orbital selection, the finite Σc_j² and the fixed k.
  - Filling does a different job. It makes the 1s-based state the lowest in its charge sector and puts pair creation at a cost near 2m.
  - Proposition 6 shows that filling is not sufficient for a floor in general. Here it is not necessary either.
- *Consequence:* Theorem 1 is unaffected. It does not, however, test whether filled negative levels stabilise a relativistic atom, which readers of all three files will conclude.
- *Remedy:* Say after `eq:negative` that the chain's energies are bounded, and state what filling contributes. Correct the bullet, script lines and page section to match.

**P1.2 The ionisation threshold is not in the atom's own angular-momentum sector.**
- *Where:* Theorem 1; title and proposition of §5; page, "The binding energy compares the atom with a separated electron and ion".
- *Problem:* The trial states that reach I+m have J_z=N+7/2, which grows without limit. The atom has J_z=1/2, the 2p start has 3/2, and J_z is conserved. At fixed J_z the spectrum is purely discrete (3D), because an electron on a distant site j must be balanced by about j reverse photons costing k each.
- *Consequence:* B is a correct spectral difference, but no process inside the model removes the electron at that cost. An outside supply of unlimited angular momentum is needed. The paper disclaims outgoing flux but does not mention this.
- *Remedy:* State the fixed-J_z result and qualify the phrase "cost to remove the electron". The same result shortens §4. Once H is defined, discreteness in each sector together with `eq:isolate` gives existence and uniqueness directly.

**P1.3 The 25% figure at T depends on an omitted mode that is resonant and equally coupled.**
- *Where:* first sentence of §2.3; Lemma 5; Table 1; script L07 and L23.
- *Problem:* The retained reverse wave carries J_z=−1. Its other circular polarisation carries J_z=+1 at the same energy. The 2p to 1s strength of that mode is exactly a, because only the cosine survives in the integral. Including it lowers the comparison value at T from 1 to 0.240 (3E), already below 1/4.
- *Consequence:* The theorem stands for its two modes but does not carry over, at the same T, to an ordinary pair of counterpropagating waves. Script L23 credits to angular momentum what is really a choice of polarisation.
- *Remedy:* State that both retained modes have the same helicity, that this is an assumption, and what would enforce it. Alternatively, include the third mode. A receiver coupled with strength a to both J_z=+1 waves restores the three-state comparison, with a replaced by √2a and T by π/(2a). The error bounds would need redoing.

### P2

**P2.1 The size of the ground-state click is not given** (abstract; §7.1–7.2; script L01, L15; page). The only bound is 1440α³. The paper's own inequalities give less than 6×10⁻⁹ at every time (3F), and leading-order perturbation theory suggests about 10⁻²⁷ at α=1/137. The work accounting is right in principle, but in this model it is hardly needed to tell the preparations apart. State the scale wherever the click is featured.

**P2.2 The bounds are far from the values they bound** (§6, Table 1, η). Give the following beside the bounds, with the last two labelled as estimates:
- The printed constants of Lemma 5 already give P(T)≥0.45 if S₀ is charged only its own drive.
- Second-order level shifts are about σ²/m≈7.5×10⁻⁸ eV against a≈2.8×10⁻⁴ eV. The true loss at T should therefore be of order 10⁻⁷ at α=1/137.
- The leading-order binding shift is about −3.4×10⁻⁸ eV, some 2×10⁴ times smaller than η.

**P2.3 The replaced 3d orbital is not disclosed prominently, and the trial states are not quantified** (§2.1).
- The paper calls this replacement "a substantial model assumption", yet the abstract and film omit it.
- The trial states are not eigenfunctions. The norm of (h_D−ε_j)v_j is about 2mα²≈5.3k at j=−1. At j=2 it is about 0.30mα, or roughly 110k at α=1/137.
- These discarded one-body terms far exceed the light–matter entries that are kept (σ≈0.02k).
- State these sizes. Consider restoring 3d, where the new exit from 2p would cost about 1.19k and have strength about 0.75a.

**P2.4 The comparison changes two things at once** (Theorem 1, §7.3). Add the bare 1s control given in Section 2.

**P2.5 Numerical support** (§4.3, Reproducibility). At the tabulated values the right side of `eq:motion` is about 6.4×10⁵ at T. It therefore says nothing until N exceeds about 1.6×10⁵. The 1/4 bounds do not need it, since Lemma 5 is uniform in N. Any finite-window computation needs its own error control.

**P2.6 Notation.** R, L, h, w and x, y, z each carry several meanings. The tags "[Assumed]", "[Calculated]" and "[Model input / derived bound]" are never defined.

## 6. Mathematical status and practical use

**Status.** This is a set of proofs about a defined operator, with no empirical claim. §9 says openly that the illustrative binding interval excludes the measured hydrogen value and that the printed digits do not express physical accuracy.

**Use.** The explicit matrix, the row-sum estimates and the treatment of sudden contact through an unbounded vertex (§7.3) could be reused in other few-mode models. Table 2 is reliable for its stated inputs. None of this is a design guide. At those values kT≈8×10⁴, so keeping photon loss during transfer under 10% would need a quality factor near 2×10⁵ in one cubic wavelength near 121 nm. The paper does not claim such a device.

## 7. What is solid

- Theorem 1 in full, for 0<α≤1/100 and the stated two-mode chain.
- The inequality kP≤W for a ready receiver and a start at the lowest energy. It needs only a floor and a receiver that decouples, so it is much more general than the chain.
- `eq:image` and Proposition 6, at their stated scope.
- The three-state solution, Table 1 and the page's comparison values.
- Table 2, for its round inputs.

## 8. Confidence

| Claim | Confidence | Reason |
|---|---|---|
| Theorem 1 for the defined model | About 95% | Each step rederived by hand. A slip in the long counts is possible and was not machine-tested. |
| Floor without filling; discrete spectrum at fixed J_z | About 97% | Short arguments from the paper's own inequalities. |
| 0.240 at T with the omitted mode | About 95% | Exact in the four-state comparison; much smaller couplings neglected. |
| Proposition 6 | About 97% | Short explicit trial state. |
| Table 2 | About 99% | Hand evaluation agrees in every printed digit. |
| Same numbers in real hydrogen | Very low | Nothing in the files supports it, and the paper does not claim it. |

## 9. What would change this assessment

**Upward:**
- a version of Theorem 1 that includes both reverse polarisations and the positive 3d orbital
- control of the binding difference and the net signal under one common enlargement of the orbital set
- a certified finite-window computation of B and P(T)
- corrected explanations in all three files

**Downward:**
- a move missing from the count in Lemma 3, or an exit missing from Lemma 5
- a finite-window calculation that violates any stated bound
- a flaw in the domain argument of §7.3, which would undercut the work bound
- disagreement between the companion code and Table 2

## 10. What I could not verify

- The numerical companion, its tests and its instructions.
- The compiled PDF, the film and the page's interactive figures.
- The content of the cited papers and the NIST values quoted in §9.
- Novelty. The paper itself credits an existence result for a related cutoff model to its reference `bdg`. I cannot judge from the files how new the explicit constants and work accounting are.