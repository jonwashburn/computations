# The Inverse-Square Law from Ordered Exchanges

Jonathan Washburn, 23 December 2026. Version 1.0. Companion with review materials.

[Paper](https://doi.org/10.5281/zenodo.25580615) · [Pith](https://doi.org/10.67347/pith.preprint.2026.000144) · [Interactive demonstration and film](https://recognitionphysics.org/papers/inverse-square/) · [Reading notes](READING.md) · [Reports](referee/CHANGELOG_REFEREE.md)

**Scope of version 1.0.** The title overstates the role of ordering. A single exchange can supply the same source signal. The exterior ratio follows from local equilibrium, a common metric and the spherical weak-field assumptions. [Read the report and response](referee/CHANGELOG_REFEREE.md).

Two exterior test bodies are released at radii R and 2R. In this model the second acceleration has a quarter of the magnitude of the first. The ratio survives a reversal of the coupling. Where does the exponent come from, and which part of the construction chooses a direction?

## Reproduce the calculation

Use a clean Python environment with the versions in `requirements.txt`. The reference run used Python 3.10.12. From the directory containing this file, with a new output path outside the checkout, run

```sh
python3 -m venv /tmp/inverse-square-env
/tmp/inverse-square-env/bin/python -m pip install -r requirements.txt
/tmp/inverse-square-env/bin/python reproduce.py --from-scratch /tmp/inverse-square-results
```

The calculation runs offline once the two packages are installed. It verifies the input hashes in `SHA256SUMS`, copies the inputs into the new directory and runs seven tests, including deliberate changes to signs, order, table entries and the exponent. It rejects an existing output directory and optimized Python.

* `results.json` gives the weights after two and three exchanges, exterior ratios, the two solution curves and a list of assumptions.
* `exterior.csv` compares background areas and acceleration magnitudes at relative radii 1, 2 and 4 for a nonzero exterior field.
* `profile.csv` samples the signed acceleration divided by the positive gain at 181 radii for the extended density in section 7. This density has matter outside every finite radius.

## What the calculation establishes

**[Calculated]** `optics.py` multiplies the exchange matrices, forms the coherent difference, expands the determinant identity, evaluates the crossing Jacobian and minimizes the local work. It tests the stencil on quartics, computes the null-direction constraint and the linearized Ricci tensor, subtracts two ray equations, and integrates the example density. The two signs give equal magnitudes with opposite directions.

**[Assumed]** The comparison uses a common phase reference, a bilinear detector, additive responses and a specified population of straight streams. The choice of local work, the conversion sign, equilibrium and the common metric interpretation are physical premises. The spherical calculation uses a static weak field in three spatial dimensions, geodesic motion of slow bodies in that metric, a prescribed source with negligible pressure, regularity at the center and the stated falloff. No observation is fitted. The calculation cannot select attraction or determine Newton's constant.

`check_paper.py` compares the table and both figures with the computed data and checks all 21 numbered equations against fixed typeset expressions. It verifies a hash for the rest of the text. Symbolic calculations and text comparisons serve different purposes. The text comparison cannot establish an equation's physical interpretation. The arguments for general smooth fields and the boundary conditions are in the paper.

## Make a reading copy

The [published calculations](https://github.com/jonwashburn/computations/tree/2026-12-inverse-square-v1.0/papers/2026-12-inverse-square) and this folder use identical `main.tex`, Python sources, tests and package versions. The calculations run without TeX. To typeset the source in a directory containing `main.tex` and the portable `recognitionphysics-paper.sty`, use a standard TeX Live installation with LuaLaTeX and the packages listed in the style file. Run the second pass to resolve references.

```sh
lualatex -no-shell-escape -halt-on-error main.tex
lualatex -no-shell-escape -halt-on-error main.tex
```

The portable style uses standard fonts and marks the PDF as a reading copy. Use the linked paper for the original typography and registered file. The [review history](referee/CHANGELOG_REFEREE.md) defines the scope of each report.

The software is licensed under the [MIT License](LICENSE). The paper is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
