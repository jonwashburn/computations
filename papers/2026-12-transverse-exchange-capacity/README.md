# Transverse Exchange Capacity and the Limits of Area Counting

Jonathan Washburn, 31 December 2026. [Preprint and editable source](https://doi.org/10.5281/zenodo.25855872).

Start in this directory on a machine with Python 3.10 or later. Use a new output directory outside the repository. No installation, network, datasets, or random samples are needed.

```sh
python3 reproduce.py --from-scratch "$HOME/transverse-count-run"
```

The command verifies the files against SHA256SUMS, copies the calculation inputs into the new directory, runs the arithmetic and compares the output to main.tex. It also runs the negative tests. A successful run exits with status zero. Reusing the output directory or enabling optimized Python fails. To typeset the article, run pdfLaTeX on main.tex twice with the standard packages named in its preamble.

## What changes in the two examples

* **[Assumed]** Assign the full set area na² + D and both restrictions area na². These assignments test what a density limit implies. They supply no rule selecting states in a physical experiment.
* **[Calculated]** Table 1 starts with 4K messages. The two restrictions leave fractions 1/2 and 1/4 for every positive K. Those fractions give losses of one and two bits. The code regenerates the complete ordered table, including the assigned areas. It also checks the integer rounding estimate by remainder modulo four.
* **[Model input / derived bound]** Lemma 2 of the article proves the two volume inequalities. The script checks their algebra at four block lengths and four message counts, including both singleton cases. It compares directions, powers and normalization with the displays. The proof for arbitrary lengths, including the measurable decoder and the order of limits, is in Section 2.
* **[Assumed]** Take the two passes and the phase response in Section 5 as specified. Comparing one reference pair with two changes the probability of selecting the first pair.
* **[Calculated]** At y = 1/2 the selection probabilities are 1/3 and 1/5. The script uses the squared amplitudes to avoid rounding square roots. It propagates the linear terms of the logarithm and arctangent at the origin. With h reference pairs the leading capacity is 4A²/(hB) times the squared probe strength. Dividing the squared phase by capacity gives 4hE²/B in the limit.
* **[Model input / derived bound]** The conversion to Newton's constant uses the optical and calibration assumptions of [Gravity from Recognition and Exchange, Section 7](https://doi.org/10.5281/zenodo.25855308). No value of the constant is fitted or computed.

## Precision and scope

All numeric comparisons use integers or fractions with zero tolerance. The loss difference is exactly one bit. Multiplying a remaining fraction by a positive factor t shifts its loss by minus log base two of t. A factor of two in the second fraction erases the example's difference. Likewise the two weak-probe coefficients differ by exactly a factor of two for positive E and B with the same phase response. Changing the phase slope by a factor t changes its coefficient by t squared.

The script checks the displayed formulas against the article, tests the exact arithmetic and separately rejects all source drift by digest. The mutation tests disable the digest comparison when testing signs and rows. No numerical solver or simulation is involved. The calculations do not establish the analytic theorems, the physical interpretation of a message, the observation law, the area per use or the finite transition.

Software is under the MIT license. The article is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
