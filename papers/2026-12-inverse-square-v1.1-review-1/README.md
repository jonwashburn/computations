# The Inverse-Square Law in an Exchange Model of Gravity

Jonathan Washburn, 23 December 2026. Preprint, version 1.1.

[Paper](https://doi.org/10.5281/zenodo.25582363) · [Interactive demonstration and film](https://recognitionphysics.org/papers/inverse-square/) · [Reading notes](READING.md) · [Review of version 1.1](referee/v1-1.md) · [Response and additional proofs](referee/RESPONSE.md) · [Earlier reports](referee/CHANGELOG_REFEREE.md)

Release two test bodies from rest outside an isolated sphere at radii R and 2R. The outer body's acceleration is a quarter as large. A change in the sign of the coupling reverses both accelerations. A change of detector leaves both unchanged. These are three different tests of what the model explains.

## Light and falling bodies

The [referee's alternative metric](referee/RESPONSE.md) predicts the same acceleration at every exterior radius. It gives zero bending. The common geodesic model in the paper gives an angle of magnitude $4b|a_r(b)|/c^2$ to first order at impact distance $b$ beyond the source. The response also derives a condition for comparing rays on two planes and shows how invariance under all splits of a body at rest selects a linear detector up to a free gain.

## Reproduce the calculation

Use a clean Python environment with the versions in `requirements.txt`. The reference run used Python 3.10.12. From the directory containing this file, with a new output path outside the checkout, run

```sh
python3 -m venv /tmp/inverse-square-env
/tmp/inverse-square-env/bin/python -m pip install -r requirements.txt
/tmp/inverse-square-env/bin/python reproduce.py --from-scratch /tmp/inverse-square-results
```

The calculation runs offline once the two packages are installed. It verifies the input hashes in `SHA256SUMS`, copies the inputs into the new directory and runs sixteen tests, including deliberate changes to signs, order, table entries and the exponent. It rejects an existing output directory and optimized Python.

* `results.json` gives one-turn and ordered readings, the signed variation, two curvature matrices, the boundary contribution, the projected tide, exterior ratios, both solution curves and the physical assumptions.
* `exterior.csv` compares background areas and acceleration magnitudes at relative radii 1, 2 and 4 for a nonzero exterior field.
* `profile.csv` samples the signed acceleration divided by the positive gain at 181 radii for the extended density in section 7. This density has matter outside every finite radius.


## What the calculation establishes

**[Calculated]** `optics.py` multiplies the exchange matrices and compares the two meters at general complex input. It evaluates the crossing Jacobian, minimizes the local work and evaluates the effect of charging the whole shear price. It tests the four-neighbor limit on quartics. It computes the null-direction constraint, Christoffel symbols, the linearized Ricci tensor and the individual tidal components. It solves the exterior flux condition for each radius and tests the signed field for either coupling. It integrates the example density and checks both the extra homogeneous solution and an alternative test-body law.

For the exterior example the program differentiates the inverse-radius potential before restricting to a line. It checks the derivative of an antiderivative, both infinite limits and the full Hessian of the logarithmic potential. Proposition 6 proves the condition on an open rectangle. The program checks the constant example and the varying longitudinal derivative in the exterior case.

**[Assumed]** The choice of detector and flux measure, the mixed work, local equilibrium, one metric interpretation, geodesic motion of test bodies, the static spherical weak-field assumptions and the conditions at the center and infinity enter the calculation. The projected example uses a straight ray outside the source. No measurement of the gravitational coupling enters the ratios.

## Repeat the supplementary examples

Once the environment above is available, run

```sh
/tmp/inverse-square-env/bin/python -B referee_checks.py
```

The four calculations compare two rest splits, check the alternative metric, test the plane normalization and differentiate the projected potential. They supplement the arguments in the [response](referee/RESPONSE.md). The [original six source files](https://github.com/jonwashburn/computations/tree/6ab634178502317da961f0caaec8c031ce997fcc/papers/2026-12-inverse-square-v1.1) used by the referee have the same bytes here. The original reproduction command also verifies the new files against the expanded manifest. It runs the original calculations. Run the separate command above for the four additions.

## What the manuscript comparison tests

`check_paper.py` compares all 26 numbered displays against a fixed transcription and verifies the manuscript digest. Separately it compares the detector example, Table 1 and the data and instructions for both figures with regenerated values. The program does not infer equations from LaTeX. The symbolic calculations run in `optics.py`. The test suite also injects wrong powers, signs, a trace-preserving error and a false primitive with correct endpoint limits.

## Typesetting

The calculations run without TeX. To typeset the source in a directory containing `main.tex` and the portable `recognitionphysics-paper.sty`, use a standard TeX Live installation with LuaLaTeX and the packages listed in the style file. The second pass resolves references.

```sh
lualatex -no-shell-escape -halt-on-error main.tex
lualatex -no-shell-escape -halt-on-error main.tex
```

The portable style uses standard fonts and marks the PDF as a reading copy. Use the linked paper for the original typography and registered file. The [review history](referee/CHANGELOG_REFEREE.md) defines the scope of each report.

The software is licensed under the [MIT License](LICENSE). The paper is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
