# What the Second Step Reveals

Jonathan Washburn, December 2026

Two local rules give exactly the same prepared first move. Which has the greater probability two links up? Which gets more probability back to the launch point at step four? This package follows the amplitudes along every route.

Read the [paper and try the experiment](https://recognitionphysics.org/papers/the-second-step/). The source here is the text edition for tag `2026-12-second-step-v1.0`.

## Run once in a new directory

From this folder with standard CPython and a new output path outside the repository, run

```sh
python3 -B reproduce.py --from-scratch "$HOME/second-step-results"
```

Use an existing parent directory and a different final name each time. There is no installation, network access or input dataset. The tested interpreter is CPython 3.10.12 on Linux. The runner verifies the complete package manifest, creates a fresh directory and copies four source inputs. It starts a separate interpreter without site packages, with deterministic hashing and single-thread settings. Optimized Python and existing destinations are rejected. The calculations have no random draws.

The outputs are as follows.

* `results.json` gives five phase choices, positions at steps zero through four, the 24 directed square routes for each phase, spin coincidences, the turn-dependent part of the leading loss from the launch space, the three rotation examples and two examples of the spin-flip test.
* `positions.csv` gives the whole nonzero position distribution. A missing site has weight zero. Coordinates are integer link counts.
* `figures.csv` gives both bar heights in Figure 1, the complex sum and its squared length for unit arrows in Figure 2, the straight amplitude and probability in Figure 3, the four paths ending upward and their complex contributions on A in Figure 4, the three routes and their combined position probability in Figure 5, and both columns of Table 1. Path indices 0 through 5 mean positive x, negative x, positive y, negative y, up and down. Figure 5 uses x for right and y for forward. Path amplitudes in Figures 4 and 5 and their JSON counterparts omit a common divisor of the square root of six. An ordered pair lists the real part first.
* `light.csv` compares a separate finite two-tick calculation with each leading factor. It prints nine decimal places for comparing implementations. The floating-point digits can vary across math libraries. Fractions and limiting factors in the paper are exact.

The script reads `main.tex` directly. To typeset a portable text copy, run LuaLaTeX twice on that file in a separate directory with a full TeX Live installation. This optional step uses standard fonts and omits the institute mark when the print style is absent. Page breaks may differ.

## What a successful run establishes

**[Assumed]** The grid, handedness, two spin patterns, simultaneous shifts, probability rule, stationary launch and finite light table are inputs. The examples of light emission use one mode, occupations zero and one, unit frequency, wave number and coupling. The point pulse has vertical spin up. For the light comparison the initial charge momentum is along x, the photon along z and the electric field along x. These are separate experiments.

**[Calculated]** For the point pulse, complex numbers with rational components suffice after setting aside one common square root. The program regroups amplitudes by position and direction after each tick. A second pass enumerates all 1,296 paths at four steps and postpones addition until the end. Both start from the same matrices. They agree on every site for each basis spin and phase in the example set. A path that starts in a dark slot contributes zero. Counting routes as if they were equally likely would give the wrong result.

**[Calculated]** The photon factors use a twelve-entry state, expanding two steps to second order in amplitude. A separate implementation evolves the two occupations in each direction by the exact two-by-two exponential formula in floating point. At tick duration 1/4096 its scaled probabilities must lie within 0.02 of their limiting factors. This is a numerical cross-check at one duration, with no uniform error claim. The spin-flip and rotation comparisons use the exact matrix entries and fourth moments, respectively.

**[Model input / derived bound]** The manuscript gives the hypotheses and proofs of the dimension and symmetry results, the smooth limit, its spin recovery condition, the sampling bound, the response classification and the boundary identity. The program checks their concrete coefficients or signs and the specified examples. It does not prove the general statements, establish a physical grid, derive the input data of a photon or identify amplitudes with energy-momentum flows.

**[Estimated]** No measured or fitted quantities enter these tables. A leading term at short times alone does not predict detector precision at a physical tick. In particular halving an already short tick reduces the leading same-spin probability by a factor of sixteen at fixed input data. Higher-order terms matter away from this regime. The coincidence factors use the exact point response. A change in the response proportional to the tick duration can alter those factors even when the limiting generator agrees.

## Sensitivity and source checks

For A and B the two-step tip probabilities differ by 4/27. The four-step home probabilities differ by 56/729. Absolute errors in each reading strictly below half the corresponding gap preserve the ordering, even if the two errors have opposite signs.

The opposite quarter-turns agree on those two tests. On step three at (2,1,0) the probabilities are 7/486 and 13/486. Their gap is 1/81, so absolute errors below 1/162 per reading preserve the ordering. The tip and this side reading together determine the entire phase in the ideal model. The home and light predictions can then be tested independently. The opposite turns differ by 48 in each scaled same-spin channel, so errors below 24 per scaled reading separate those two ideal values. Continuously varying the phase allows arbitrarily small differences between nearby settings. The detection arguments assume known inputs, independently prepared runs and probabilities at the specified times.

`check_paper.py` compares the exact table cells, figure values, spin rows, ratios, slopes, numerical formulas, signs and bounds with the regenerated examples and the stated analytic formulas. A separate byte lock covers every remaining literal and drawing instruction. That lock detects transcription drift only. It cannot detect a false statement already present in an edition. The adversarial tests disable the lock for their substantive mutations. They change a spin sign, swap table rows, alter a scale, replace exact fractions by rounded values and reverse inequalities. There is no iterative solver or saddle-point search. Invalid phases, unbounded step counts and nonfinite durations are rejected.

The release adds the independent reports and responses under `referee/` and extends `SHA256SUMS` to cover those files. Each independent reader receives the scientific material without prior reports. The accompanying software is available under the MIT license.
