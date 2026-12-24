# Six Gravity Reciprocity and Cyclic-Work Preprints

Exact algebraic verifications, CSV tables, adversarial lockstep tests, source LaTeX manuscripts, and verbatim clean-room referee reports accompanying the six preprints listed on [recognitionphysics.org/gravity](https://recognitionphysics.org/gravity/#papers):

| # | Manuscript | What the calculations verify |
| --- | --- | --- |
| 1 | [Two Pressure Tests for the Sign of Gravity](papers/TwoPressureTestsForGravity/main.tex) | Exact rational Table 1 particle preparations, free-field Maxwell and scalar stress cancellations with compensating beams, Theorem 2 sum rule `C = (100/81)P + (25/16)D` and `L = (100/81)P - (25/16)D`, one-cycle work integral, Bloch-sphere shear realization, and all three independence counterexamples. |
| 2 | [Nine Light Directions and the Gravitational Wave Equation](papers/NineLightDirections/main.tex) | Exact spinor-to-covector table for all nine optical directions, rank-9 exact rational elimination forcing `Q = Q_00 eta`, `L_D M_D = -(det D)I` and `det D = k_0^4 k^T adj(C) k`, Table 1 mode ranks, both false-positive counterexamples (`k_x k_y` skewed cone and degenerate `diag(0,1,1,0)`), and static spherical profile. |
| 3 | [Ten Light Trials for the Linearized Einstein Equation](papers/TenLightTrialsForGravity/main.tex) | Invertible 8-step commutator shear return, coherent three-contact unitary ratio `P/P_0 = |beta|^6 |tau|^2`, exact Table 1 ten-trial integer minors with rank-10 uniqueness, three-clock tidal reconstruction `D = -M_S(T_s)/det S`, oscillating massive scalar drive, static spherical Einstein tensor signs, and the extra-clock `C_delta` wave-speed counterexample. |
| 4 | [Five Exchange Responses and Four Tests for Gravity](papers/FiveExchangeResponsesForGravity/main.tex) | `GL(2, C)` covariance weight `delta^3`, nonsingular `5 x 5` evaluation table for `{I, A, C, D, W}`, outside-clock `d^2` counterexample, 24-row three-contact matching ratios, exact Gram determinant identity `E = -det G`, fourth-zero `H(k,T,T)` decomposition, and the shift-test selection of `-2 G^(1)`. |
| 5 | [The Sign of Gravity from Cyclic Work](papers/SignOfGravityFromCyclicWork/main.tex) | Leading drive `f(t) = e^t - e^(2t)` work `1/(20b)`, Pick kernel and even-polynomial annihilation, `n+1` sign cycle and `n+3` null-wave completion, divided-difference two-interpolant error bounds and `c`-inversion sign tolerance, sharpness counterexamples at `n` and `n+2` rates, non-additive bounded counterexample, and sharp two-actuator controller bound `z <= k/4 + delta`. |
| 6 | [The Wave After the Source Stops](papers/WaveAfterTheSourceStops/main.tex) | Zero-work four-rate probe `g(x) = 2e^x - 15e^(2x) + 30e^(3x) - 17e^(4x)`, exact post-source sinusoid `y(t) = -(c/10)(3 cos t + sin t)`, higher-order probes, `2D <= n` switch-regularity obstruction, frozen-state countermodel, and compactly supported future probe `p_z` reconstruction on `(a, a+T)`. |

These are institute preprints that have not undergone journal peer review. Complete, unedited clean-room referee reports and a resolution log are included under [`referee/`](referee/).

## Run from scratch

Use Python 3.10 or newer with no external packages installed, pointing `--from-scratch` to a brand-new directory outside this repository:

```sh
python3 reproduce.py --from-scratch /tmp/gravity-reciprocity-check
```

The script checks every listed file against `SHA256SUMS`, refuses `-O` / `PYTHONOPTIMIZE` and existing output folders, pins single-threaded deterministic execution, copies only the source files into the fresh directory, regenerates all 21 CSV tables from scratch, runs `check_paper.py` against all six LaTeX manuscripts, runs the adversarial mutation suite in `tests/test_lock.py`, and writes `RESULTS.sha256`.

## Provenance tags and scope

Every generated CSV row carries an explicit provenance column:

- **[Calculated]**: directly evaluated by exact rational, Gaussian-rational, symbolic, or checked numerical computation from the equations stated in the manuscript.
- **[Model input / derived bound]**: imported parameter, reference construction, or bound taken from cited prior work.
- **[Assumed]**: physical or operational premise stated explicitly in the manuscript (for example, common massless response, minimal metric coupling, passivity of the complete work account, or restriction to specified data).
- **[Estimated]**: scaling or order-of-magnitude estimate (none are treated as exact identities).

What this code does **not** check: it verifies the finite algebraic, combinatorial, linear-algebraic, and analytical examples and identities in the six manuscripts; it does not establish empirically that nature satisfies the stated physical premises, fix Newton's constant, or replace reading the analytical proofs in `papers/*/main.tex`.
