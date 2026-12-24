# Companion Verification Package: Autonomous Clocks, Charged Trajectories, and Relativistic Bell Violation in Exchange Physics

Author: Jonathan Washburn (Recognition Physics Research Institute, Austin, Texas; ORCID `0009-0001-8868-7497`)

This self-contained, MIT-licensed pure Python 3.10+ standard-library package reproduces the paper's explicit finite-matrix unitaries, partial traces, RK4 phase check, quadrature comparisons, numerical tables, and closed-form theorem evaluations from scratch and checks `main.tex` against the recomputed JSON outputs.

## One-Command From-Scratch Reproduction

```bash
python3 reproduce.py --from-scratch /tmp/clocks-bell-verify
```

Requirements and numerical portability:
- Python 3.10 or newer (tested on CPython 3.10--3.13, standard library only; zero third-party dependencies).
- Run without `-O` / `PYTHONOPTIMIZE` so runtime assertions remain active.
- Choose a fresh output directory outside this folder; `reproduce.py` verifies every distributed package file against `SHA256SUMS`, copies only source inputs and `main.tex`, regenerates `model/results.json` and `model/fixtures.json` from scratch (comparing mathematically nonzero floats with `rel_tol=1e-9, abs_tol=0.0` and theoretically zero numerical residuals against an explicit `1e-12` absolute accuracy floor for cross-platform float64 portability), runs `check_paper.py` against `main.tex`, and executes all unit and adversarial mutation tests (`tests/test_model.py`, `tests/test_mutations.py`).

## Package Contents

- `main.tex`: LaTeX manuscript source (checked directly by `check_paper.py`; compiling the published PDF additionally uses the Institute's local house style file and fonts, which are not bundled in this code-only verification package).
- `model/engine.py`: pure-stdlib deterministic mathematical engine.
- `model/results.py`: regenerates `model/results.json` and `model/fixtures.json`.
- `check_paper.py`: automated LaTeX-to-code checker combining parsed numerical comparisons (Tables 2 and 4 at printed precision, plus displayed margins and quotients) with source-presence checks for key inequalities, schedule rows, probe definitions, and provenance tags.
- `tests/test_model.py` and `tests/test_mutations.py`: unit checks and diagnostic-specific adversarial mutation tests.
- `model/TESTS.txt`: deterministic test report verified by `reproduce.py`.
- `SHA256SUMS`: SHA-256 manifest covering every file of this self-contained verification package.
- `LICENSE`: MIT license.

## Exact Verification Inventory (What the Code Does and Does Not Check)

1. **Direct matrix-exponential, partial-trace, RK4 ODE, and unitary checks (`[Calculated]`):**
   - Five-turn `Z_2` zero-momentum source preparation and five-turn XOR relay on the 8-state sector (`< 1e-15` error).
   - Coupled autonomous clock-charge unitary evolution `exp(-i t H_auto)` on a fixed momentum block at `n = 12, 24, 48`, confirming monotonic convergence to the target product state.
   - Direct complex-valued check of Theorem 2(c)'s forward-shift spatial Fourier probe `(T_q psi)(p) = psi(p + q)` at `q . X = pi/2`, confirming negative phase `-i` vs. wrong sign `+i`.
   - Independent RK4 ODE integration of Theorem 1's resonant oscillator verifying the dynamical radiation phase `-(3 pi / 16) G q^2 |S|^2`.
   - 64-cell Householder launch reflection, explicit `n x n` partial trace `rho_C = Tr_R |Omega(t)><Omega(t)|` over orthogonal reference states, and Fourier-dual site probabilities `= 1/n`.
   - Full 3-state (`|h_L>, |m>, |h_R>`) single-mode optical-ring sequential unitaries (`-S` and `+S` orderings) plus explicit intermediate energy-basis Kraus dephasing (`K_0 = diag(1,0,1), K_1 = diag(0,1,0)`), verifying `64/81` vs. `0` and noisy gap `0.56257 > 1/2`.
   - Direct polynomial check of Theorem 9(b)'s abstract extremal unit-calibration identity `Q(z) = e^{-i phi} z^{-1} P(z)` across even, odd-only (`j = 1`), and mixed-parity supports.
2. **Numerical quadrature and discrete-spectrum interpolation (`[Calculated]`):**
   - Phase-corrected `C_c^infinity` bump normal-line calibration `K(G_*) = exp(-8 pi q^2)` cross-checked at 16 vs. 24 midpoint nodes per coordinate (`5.13e-10` difference in `K(2)`).
   - Spectral truncations `m = 6, 12, 24, 48` of the `C_c^infinity` bump with 20,001-node sampled maxima, float64 continuous-time Lipschitz interpolation upper bounds, and exponential tail norms `B_0.5(x)`.
3. **Closed-form theorem evaluations (`[Calculated]` / `[Model input / derived bound]`):**
   - Exact continuous free-clock max MSE `2/n` (`n >= 2`), massive transition-current Ward identity and offset convergence, spectral lower form bound `H >= -(P_* + C)` and all-time positive-observable upper budget, Lorentz boost reversal intervals, stored 16-row noisy CHSH table with all four no-signaling marginals, half-tick Dirichlet leakage, logarithmic optical-ring and horizon floors (with explicit `exp(-700)` suppression flags), exact integer Chebyshev recurrence `T_30(2) = 72010600134783751` and conditional quotients, and finite-difference propagation bounds.
4. **Not checked by the code:**
   - Full multi-particle Fock-space finite-page convergence (proved analytically in Theorem 2(c)), validated interval-arithmetic enclosures of continuum integrals, independent simulation of the full multi-stage Bell circuit, analytical derivation of imported continuum visibility targets or Chebyshev device prefactors, laboratory hardware feasibility, or any `[Assumed]` physical premise.
