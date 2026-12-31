# Gravity from Recognition and Exchange

Jonathan Washburn · 31 December 2026 · [Gravity series](https://recognitionphysics.org/gravity/#grav-paper-gravity-from-recognition-and-exchange)

Run from this folder with Python 3.10 or newer. Choose a new directory outside the repository. All dependencies belong to the standard library.

```sh
python3 reproduce.py --from-scratch /tmp/gravity-numerical-examples
```

The program verifies the distributed files, copies the inputs to the chosen directory and calculates the examples with no network calls. The numerical comparisons read the article in `main.tex`. The source digest also detects changes to equations outside the numerical comparisons. The test suite alters signs, precision, table order and inequalities. The shell calculation uses direct quadrature and rejects invalid profiles. There is no iterative search or saddle selection.

## How to read the examples

* **[Calculated]** Section 2.3 computes the three contact probabilities from squared minors. Section 5.5 integrates the shell from radius 2 to 1 at two resolutions, compares the inner clock to the analytic integral and checks the outer receiver separately. Section 5.9 integrates the trial polynomial exactly. Sections 4 and 7 have separate modules.
* **[Model input / derived bound]** The threshold table in Section 4 summarizes analytic results. The numerical checks do not prove compactness, long-time localization, the geometric classification or the existence of a physical particle. The gas estimate and observations use quoted inputs. The references in the article give their provenance.
* **[Assumed]** The phase weights and the binary channel per elementary area are physical hypotheses. Holding the clock fixed and doubling the channel density halves the coupling. Holding the density convention fixed and multiplying the inferred phase by a factor multiplies the coupling by the square of that factor.
* **[Estimated]** The scale of the hydrogen interaction is conditional on the dilute-gas approximation. Ordinary refraction and stresses in the apparatus must be assessed independently for an experiment.

The 18.20 parts per million comparison uses a previously known gravitational target. The two-term truncation comes closer to the reference central value than the full sum does. Numerical precision provides no evidence that this physical prescription is unique.

The software uses the MIT license. The paper uses [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
