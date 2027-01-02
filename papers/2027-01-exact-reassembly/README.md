# Exact Reassembly and Renewal in a Finite Exchange Model

Jonathan Washburn, 1 January 2027

Run the following command from this directory with Python 3.10 or later. Supply a new directory outside the checkout.

```sh
python3 -B reproduce.py --from-scratch /tmp/exact-reassembly-fresh
```

The program verifies the file manifest, copies the inputs into the new directory, regenerates the table with rational arithmetic, compares the results with the article and runs the tests. It needs no network, packages, random numbers or cached output. The tests change signs, swap rows, reverse inequalities and change the numerical format. They exercise the arithmetic comparisons independently of the manuscript hash.

* **[Assumed]** Section 2 specifies the contact law, momentum rotations and writing rule. The example conditions on the ordered paid contact. No measured data enter it.
* **[Calculated]** The script evaluates the determinants, the two conditional probabilities, both planes and the common squared mass in Section 2.2. It checks the norm identities, the matrices in (16), the separation of their images and the rational factors used in (12) through (17).
* **[Model input / derived bound]** The estimates in Sections 3 through 7 depend on the mathematical proofs in the article. The script compares their directions and constants with the source. It also checks the complete article against its SHA-256 digest. This protects the version of the proof being read. It does not verify the logic of a proof.

The calculation has no rounding tolerance. In the separation argument each disk has radius 1/10 with center of magnitude 3/5. The margins to the imaginary axis and unit circle are 1/2 and 3/10. The program also prints the exact difference between 3/2 and the fourth power of 21/20. The physical meaning of a source space, the stability of near returns and the particle spectrum are outside the calculation. The positive constants from compactness have no numerical estimates here.

The code uses the MIT license. The article in [main.tex](main.tex) is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
