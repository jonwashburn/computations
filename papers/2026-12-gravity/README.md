# Four questions about gravity

How much can one measurement tell us about the law that produced it? Each of these [four preprints](https://recognitionphysics.org/gravity/#papers) gives an exact answer for a specified class of problems. The calculations use no observational data. They illustrate deductions from the premises in the papers.

| Manuscript | What the calculation lets you inspect |
| --- | --- |
| [What One Light Beam Can Tell Us About Curvature](papers/CurvatureFromOneLightBeam/main.tex) | Compare two observers' pulse energies and pulse densities, the sign of the curvature contraction, five independent tidal changes and two opposite response branches. |
| [Four Angles in Graviton Scattering](papers/FourAnglesInGravitonScattering/main.tex) | Recover the four coefficients in a restricted scattering problem, bound the angular integrals with rational arithmetic and see why the inverse is sensitive to rounding. |
| [Radiation Entropy and Message Recovery](papers/RadiationEntropyAndMessageRecovery/main.tex) | Follow two packets in two orders and compare the entropy of their output with a separate reference experiment. |
| [Counting Horizon States and Measuring Gravity](papers/CountingHorizonStatesAndMeasuringGravity/main.tex) | Vary a binary split, rescale the area and Newton's constant together, then compare two stress assignments with identical heat and enthalpy. |

These are institute preprints. The [referee reports](referee/) document a separate technical audit. The papers have not undergone journal peer review.

## Run the calculations

From this folder, use a fresh destination outside your checkout. The reference interpreter is CPython 3.10.12. No imports outside the standard library are required.

```sh
python3 reproduce.py --from-scratch /tmp/gravity-calculations
```

The command verifies the distributed files against SHA256SUMS. It copies the four TeX sources, Python programs and tests into the new directory. It removes inherited Python settings for the child processes, fixes the hash seed and thread counts, and avoids bytecode files. There is no random sampling or network access. An existing directory, a Python optimization flag or a failed comparison stops the run. Choose another fresh path for a second run.

The new directory contains `source/`, `csv/` and `RESULTS.sha256`. The 15 UTF-8 tables have one provenance column each. You can also rerun the same calculation functions and compare their results with the generated files and the numerical statements in the manuscripts.

```sh
python3 -B check_paper.py /tmp/gravity-calculations/csv
```

The comparison reconstructs the printed rows, displayed precision, condition interval, figure coordinates and other numerical examples from the equations. Deliberate sign, order, inequality, label and rounding changes are exercised in [the tests](tests/test_lock.py). The program also compares every manuscript against a fixed SHA-256 digest to catch other transcription changes. The digest cannot determine whether a proof is correct. The TeX files contain the proofs and figures. For a plain reading copy, typeset each main.tex twice with LuaLaTeX using a standard TeX Live installation. Page breaks and typography differ from the institute edition.

## What the numbers mean

- **[Calculated]** identifies a direct evaluation or an enclosure from stated equations. The plotted curves between discrete points are visual guides. Diagrams of the apparatus are schematic.
- **[Model input / derived bound]** denotes a supplied result with its own conditions. For example, the stationary black hole area normalization comes from the Einstein gravity setting discussed by [Wald](https://arxiv.org/abs/gr-qc/9912119). The papers give the mathematical derivations of their other bounds.
- **[Assumed]** identifies physical or experimental premises, including the particular instrument, angular factors, accessible ports and identification of one horizon cut. Evaluating a consequence supplies no evidence for the premise.
- **[Estimated]** would identify a scaling estimate. No estimated data enter the tables.

### Light and curvature

The tables `observers`, `traffic`, `tidal` and `branches` use reference energy density one. The traffic drawing starts with eight pulses in a fixed length. Each height and the number per unit length scale with the Doppler factor. At factor one half, the new energy density is one quarter. For a fractional change h in that factor the fractional density change is 2h + h². The code checks exact rational slices of the volume calculation, the trace-free basis and curvature contractions. The continuous argument is in the paper. No error tolerance for its universal calibration follows from a finite sample. Arbitrary tidal additions, the same instrument in every frame and membership of the same connected branch are substantial conditions.

### A subtracted angular integral

The tables `binomial`, `matrix`, `cut` and `condition` give state weights, the sensitivity matrix, the pure-graviton differences and strict bounds on the infinity-norm condition number. The four rows use r = 1, 2, 3, 4. The columns run from spin 0 to 3/2. The matrix CSV gives decimal centers for inspection. Inversion uses exact rational centers with an error enclosure, never the printed decimals. A change of basis or units can alter the condition number.

[Calculated] The worst-case relative condition number lies strictly between 41,020,472,087 and 41,020,472,088. The displayed differences use nine decimal places. The program certifies each rounding by comparing the endpoints of a rational error interval. Rounding errors can be much too large for the inverse. An exact inverse in these four real coordinates cannot identify separate particles with equal total weight or justify the scattering assumptions. The contour calculation and the physical choice of intermediate states require separate scrutiny.

A separate test integrates the paired powers in the reduced integral with 40 and 56 Gauss–Legendre nodes. It evaluates the pure-graviton terms directly and computes the inverse by cofactors. The test compares all 16 matrix entries to 35 decimal places, the four pure-graviton differences to nine and both norm intervals to the rational calculation. This is a numerical comparison. The rigorous enclosures come from the rational remainder bounds.

### Where the message goes

The tables `schedules`, `reference` and `loss` describe different preparations. For the two-packet pure inputs the nonzero amplitudes in the chosen basis are equal and positive. The code constructs their exterior and interior supports, verifies that each connected block is a complete rectangle and reads its squared Schmidt coefficient from the relative size. This method only applies to those states. The product examples include a superposition on one qubit. For the Bell pair, a second calculation sums the entropies of the subsets in Section 3.1. The dephasing example averages the input matrix with its phase-reversed matrix. The reference calculation uses the analytical endpoint states of the two channels after decoding. A different experiment is necessary to distinguish an unknown state from a fixed preparation using correlations.

[Calculated] With two input qubits entangled with a reference, transfer gives four bits of quantum mutual information with the radiation. Swapping both inputs into an inaccessible memory gives zero. For independent uncoded erasures with residual probability r per packet, the chance L of any loss is 1 − (1 − r)ⁿ. The optimal worst-case recovery error is between L/2 and L. Correlated losses, hidden phases and encoding change the problem. The loss table samples the contact sequence after Proposition 3 with equal contact count and block length for illustration. The final two columns compare a separate example with residual probability 1/n² for block length n. No black hole emission law is inferred.

### A count and a scale

The tables `slots`, `odds`, `band` and `heat` accompany the horizon paper. The first evaluates ma/(4G ln 2) for two geometries. The odds calculation uses exact pairs of rational coefficients of 1 and √3. The last column gives the exponential of the binary cost. For δ = ln 2 the band table reports exp(D) from a product of reciprocal averages for eight slots. The k selected ratios are 1/2 and the others are 1. The product is (5/4)ᵏ. With total area tolerance ε, k such slots are excluded if ε < 4G k ln cosh δ. The tests exercise equality and a smaller tolerance, together with a change of scale in only one variable. The bound weakens without a positive bias threshold.

[Calculated] A pressure shift of −2 and energy density shift of +2 leave the chosen heat input and enthalpy density unchanged. Without a separate scale, simultaneous rescaling of the slot area and G leaves their ratio unchanged. Neither input is inferred from state counting alone.

## Scope of this edition

These are finite examples and numerical bounds accompanying four analytical arguments. They do not supply the physical law that realizes the premises, determine the coupling or vacuum term, select particles in nature, or reconstruct a gravitational evaporation process. Corrections to a released package belong in another versioned folder.
