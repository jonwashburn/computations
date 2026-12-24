# When Does Clock Order Change Detector Predictions?

Jonathan Washburn, Recognition Physics Institute, 2026.

These are calculations for a theoretical preprint. There are no measured detector counts.
The portable manuscript is in [main.tex](main.tex). For typesetting, copy it to a different directory and compile twice there with LuaLaTeX.
The optional institute style affects typography. The plain article fallback has the same text.

## Reproduce

Use a clean copy of this directory, CPython 3.10.12 and an output path that does not yet exist, outside the checkout.

    python3 -B reproduce.py --from-scratch /tmp/detector-results-new

Standard library only. No network requests, cached data, randomness, package installation or compiled extensions beyond the Python distribution. The command verifies every distributed file against SHA256SUMS (which excludes itself), copies only the source inputs into a new directory and runs with bytecode caching off, isolated numerical environment variables and one thread. Optimized interpreters are refused. On other Python versions the last digits of floating-point diagnostics can be platform dependent. The table calculations use exact rational arithmetic. Reports document what an independent reader could and could not verify. The public release includes the reports in the manifest under referee/. For a separate review copy without earlier reports, omit referee/ and omit the matching rows from that copy of SHA256SUMS. The same command works in that directory. The review material also includes the eight generated tables outside the input directory. Reports do not enter the computation. All eight CSV files belong in the new external output directory, never in the distributed folder.

## What to look for

* windows.csv uses the event times in equation (1) with rational Lorentz factors. masks.csv exchanges a single excitation in both orders, then masks the two local marks with one common fair bit.
* controls.csv specifies each area pair in units of pi/2, with a slash separating A from B. In echo.csv the left and right columns name which station acts first. Both give probabilities of the same B-up event. parameters.csv contains the setup, powers, arrival and zero-delay overlap.
* model.py expands the trace recurrence and evaluates the sine of an odd multiple using the binomial expansion. bounds.csv includes the positive-width allowance at eight slots. Its final row is the width at which this sufficient strict guarantee above 0.919 would run out, with everything else fixed. This need not be where the actual probability crosses that value. The separate timing margin requires width plus writing time below pi/3. parameters.csv also contains the ideal 2π/3 delay, outside the order-reversible interval. With the same calibrated three modes it gives 25/49 even though all admitted clocks put A first. The threshold pertains to the order error. It supplies no bound on the error against an exactly causal dynamics.
* consistency.py applies every ideal pulse directly to both hands and the complex field vector. It also tests complex profiles, the two quadratures, finite samples of the Chebyshev response, and the sign and separated bound of the two Gaussian integrals in Section 5. The tolerance of 2e-12 is for these floating-point cross-checks only. crosschecks.csv is a diagnostic file, with t denoting signed time separation at spatial distance five in its final rows.
* diagnostics.py writes diagnostics.csv. The numerical checks below use the paper's formulas at finite regulator and fixed controls. Decimal places in this file are for comparison between runs. They do not imply matching physical precision.
* Numerical tests compare each CSV with regeneration, reconstruct all four table bodies, evaluate the printed example and reject invalid clocks, mode powers, nonfinite values, widths and contact. These are direct formulas. There is no iterative fitting or root solver.
* Text checks in check_paper.py and tests/test_checks.py detect edits to signs, inequalities, assumptions and precision. A separate digest detects any other text change. These checks compare the files. They cannot tell whether a theorem is true.

## Finite settings

[Assumed] For the eight slots use zero lab delay in each pair and widths 0.00001 at speeds ±1/3, then widths 0.3 at speeds ±0.04 for overlap. Use the optimal three or nine modes for S=1/3, and as a control use equal power in the first three modes. The bound for flat powers uses a maximum modulus of 1/3 in the reversible band. In this case the centered response is (1−2 cos y)/3. All three choices give unit arrival.

[Calculated] In each clock use a single free Hamiltonian between consecutive switch boundaries. In the clock units of Section 3.2, the two constant couplings have field profiles f and g with the latter multiplied componentwise by exp(ijπ(v−1)). Exponentiate their sum with the free generator on each subinterval. Remove free propagation between slots. Subdivide the exponent into steps with norm at most 1/2 and 1/4, using 18 Taylor terms after the constant each time. Require norm and probability consistency to 2e-12 in the two computations and compare to the analytic bounds. The sum bound can exceed one in the three-mode case. There the width bound gives the useful comparison to ideal pulses.

[Assumed] For the prescribed paths take two charges of +1 at axial coordinates 0 and 5. This is a numerical choice in the paper's Gaussian units with ℏ and c set to one. The charge is not the elementary charge. Over 0 ≤ t ≤ 2 the reference history H has both at transverse position zero. In P only the first moves, in Q only the second. Each moving charge takes one transverse coordinate h(1+f(t−1)) sin²(πt/2), with (h,f) = (0.27,0.35) at A and (0.32,−0.35) at B. The derivative has magnitude less than one and vanishes at the endpoints. Use the laboratory seed in Section 5. At the three positive damping values 1, 1/2 and 1/4 set the additional phases to zero. The last two settings of Section 5.3 give the displayed port probabilities for equal contributions of P and Q.

[Calculated] Use the two Gaussian factors of Section 5.2 to evaluate each current pair. For the preparation factor 1/κ, integrate the damping weight from ε to infinity, changing variables to ε+(1−u)/u for 0 < u ≤ 1. Use 64, 128 and 256 midpoint panels for time and twice that number for u. Split the diagonal time squares equally. Require the final two grids to agree to 1e-4 in absolute value. This comparison is a sensitivity diagnostic. There is no certified quadrature error. At each resolution verify unit diagonals, the three-history identity and the bounds for an order change. Each cross rectangle has area four and the absolute velocity factor is bounded by two. The code reports a bound on total absolute probability change. It does not assign physical significance to tiny differences below quadrature precision.

[Calculated] With 256 time panels, the in-phase probabilities and the complex multiplier are

| Damping | A first | B first | Real part | Imaginary part |
|---:|---:|---:|---:|---:|
| 1 | 0.9864043838 | 0.9864043839 | 0.9998459250 | -0.0000048094 |
| 0.5 | 0.9544420735 | 0.9544420729 | 0.9998243343 | -0.0000027932 |
| 0.25 | 0.9092794168 | 0.9092794152 | 0.9998183977 | -0.0000014511 |

Compare the two columns horizontally. At each damping the orders give very similar answers. Read either column down. The prediction changes substantially as damping decreases. The extra digits identify the computed rows, well beyond the precision of the grid comparison. The theorem controls the order difference. It allows both answers to move together. The multiplier has a small imaginary part at positive damping. Its limit is real and positive. That statement alone does not give a limiting port probability. Points close together on one path have no positive separation margin. Choosing zero extra phase does nothing to cancel their accumulated phase. The two histories have different motions, so there is no reason to assume those phases agree. A phase which grows with reciprocal damping would make interference oscillate if contrast persists. We have not established a phase law for these paths. These three calculations offer no test for unbounded phase winding at smaller damping. The grid and its permitted damping range are for this finite comparison alone. No individual probability at zero damping is assigned.

The bounds need not estimate the actual errors closely. The general sum bound exceeds one in the three-mode cases. The separate, narrow-width argument in the paper is what makes the eight-slot example informative. For nine ordered modes the bound is about 0.0047 against a computed gap of about 0.00000023. For the prescribed paths the probability bound at damping one is about 0.23. The diagonal and three-history tests check assembly of the terms. They can pass for other Hermitian kernels too. Use the separate analytic arguments for the physical signs and convergence statements.

## Scope

[Calculated] denotes arithmetic from the displayed equations. [Control] identifies a pulse sequence supplied to the model. [Assumed] identifies a physical or numerical choice. No output uses [Estimated]. The numbers for the three-mode pulse table refer to the zero-width limit. The finite-width error comes from the analytic norm inequality. Positive-width and overlap calculations are separate diagnostics. The scripts do not numerically extrapolate a continuum, validate an apparatus, prove the minimax or convergence theorems by sampling, derive the mode law from detector dynamics or determine what nature chooses. The manuscript gives the arguments and limitations. The example is sensitive to coherent delays, pulse areas and the distinction between an unread degree of freedom and an erased one.

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The verification software and its documentation use the accompanying MIT license. The reports are supplied verbatim for examination.
