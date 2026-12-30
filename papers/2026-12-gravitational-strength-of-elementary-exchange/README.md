# The Gravitational Strength of Elementary Exchange

Jonathan Washburn · December 2026

[Read the paper](main.pdf) or [inspect the source](main.tex).

The model connects the focusing of a radial light beam to a count of transverse states. One binary channel per elementary area and a proposed phase for the electron give a value of Newton’s constant 18.20 parts per million above the 2022 CODATA reference. The reference value was known during model selection. This calculation tests the consequences of those assumptions. It cannot establish them.

## Reproduce the calculations

Use Python 3.10 or later with the pinned dependency. From this folder, choose a new output directory outside the checkout.

```sh
python3 -m pip install -r requirements.txt
python3 reproduce.py --from-scratch "$HOME/gravity-strength-output"
```

The command verifies the distributed files against SHA256SUMS, copies the source inputs to the unused directory, runs the arithmetic at 80 decimal digits, compares the results to the LaTeX and runs 14 tests. It refuses an existing output path or optimized Python. No network access is needed after dependency installation.

* **table.csv** gives the phase, length and equivalent coupling for each truncation in Table 1.
* **figure.csv** gives the radii in the two views of the same three sections in Figure 1. The drawing is schematic.
* **results.txt** gives inputs, phase bounds, the scale comparison, the gas estimates and the margins in the three-mode exclusion.
* **check_paper.py** compares the numbered equations, signs, numerical table, quoted values and bounds with the source. To run just that comparison use `python3 check_paper.py`.

## What changes the result

[Assumed] Equations (4) and (20), one binary channel per elementary area and the gravitational normalization of Section 8 specify the model. Doubling the channels leaves the clock phase alone and halves the coupling. With the channel count fixed, multiplying the phase by a factor multiplies the coupling by its square.

[Model input / derived bound] The SI constants, mass ratios and comparison value come from [NIST, 2022 CODATA](https://physics.nist.gov/cuu/Constants/Table/allascii.txt). The gas inputs come from [Gravity from Exchange, v0.2](https://github.com/jonwashburn/exchange-gravity/tree/v0.2/verification), including the two rounded pressures of 6.76 and 8.96 times 10⁻⁸ Pa.

[Estimated] The two pressures give a range of illustrative contrasts. The script uses those inputs directly. It does not solve the scattering problem or demonstrate convergence of the electronic basis.

[Calculated] The positive phase tail bounds truncation error only. The two-term sum lies closer to the reference than the twelve-term sum. The determinant test uses the mass intervals and singular-value bounds of Section 10. The two slack values in results.txt give the distance from each outward bound on the squared scale to its exclusion threshold. Changing the mixing range or the quantization rule requires a new argument.

The checks cover numerical consistency. They do not prove the physical balance law, choose the state density, establish a continuum limit or verify a universal theory of gravity. The charged-lepton exclusion applies to the specified three-mode extension.

## License

The programs are under the [MIT License](LICENSE). The paper and its LaTeX source are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
