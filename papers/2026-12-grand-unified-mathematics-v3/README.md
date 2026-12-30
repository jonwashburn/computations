# A Grand Unified Theory of Mathematics

Two points stay fixed at 5 and two at 7. Are they the same two? The
permutations in the first example give two common fixed points for X
and none for Y. This companion computes both intersections and reproduces
the numerical examples in Jonathan Washburn's paper.

## Run the calculations

From this folder, with Python 3.10 or later, run

```sh
python3 reproduce.py --from-scratch /tmp/grand-math-v3-results
```

Choose a path that does not exist, outside the checkout, under an existing
directory. The command verifies the files listed in `SHA256SUMS`, copies only
the manuscript, computation scripts and tests, and starts a fresh interpreter
without site packages. It writes `results.md` after all comparisons and mutation
tests pass. It refuses optimized Python and existing output directories.
The standard library suffices. No network access, random sampling, cached
tables or TeX installation is required.

To see the comparisons directly, run `python3 check_paper.py`. It reads
`main.tex`, compares every cell of the eight tables and arrays in order,
and matches numerical expressions in the text, including signs and strict
inequalities. Exact fractions must match as printed. A separate source
digest detects any other change, including changes to symbolic equations.
A digest establishes file identity only. The tests change entries, swap rows,
reverse an inequality, round the noise threshold, and present invalid data
and tied readings. They exercise the comparisons independently of the digest.

## What the calculations establish

| Sections | Scope |
| --- | --- |
| 1, 3, 8 and 9 | [Calculated] Enumerate the two permutation actions on words of lengths 1 to 4. Compare stabilizer counts, test all three two-point auxiliaries and evaluate the trace on the three sign lines. Recover the orbit multiplicities for every Klein four-group action through size 30 from its character and the admissible ranks. Verify the square witnesses at 13 and 17 and compute the two Frobenius signs at 3 and 5. |
| 1 to 3 | [Calculated] Construct both actions. Compare the sharp product at the displayed primes and lengths with the two signed orbit masses, proper marks and polynomial values. Evaluate all eight dihedral elements. Enumerate biquadratic products and test lists in dimensions 0 through 6, including the four separate witnesses at 6. The paper gives the padding argument for larger dimensions. |
| 3 | [Calculated] For the Klein four-group, enumerate all five orbit multiplicities at every size from 0 to 30. Build the three nonidentity marks by translating cosets. Group the actions by their marks and compute the histogram of fibre sizes. Compare the number of distinct tables with the difference in action counts at sizes n and n minus six. Compare the largest fibre with one plus the integer part of n/6. Verify that dividing the global mark by two, discarding the fractional part and reducing modulo that largest size identifies the action in its fibre. |
| 4 to 6 | [Calculated] Evaluate the three specified image predicates at sizes zero and two. The classification and reconstruction arguments are in the paper. |
| 7 | [Calculated] Invert the two denominator polynomials to get the coefficient prefixes. Compute the degree-two capacity constraint and compare the three calibrations. Recover all four-entry lists with counts from zero through six at the endpoint 1/7, before applying the signed response. |
| 8 | [Calculated] Evaluate the direction comparisons, two-wire construction, local input columns, a one-copy equal-distance construction and the three antisymmetric projections. Recover the quadratic charge from three block sizes. Evaluate the dimensions and bounds on both sides of several changes in block size. |
| 8 | [Calculated] Test the Euclidean inequality on diagonal sums with trivial wires at sizes 2 and 4, assigning each included term to a site. Test the floor estimates for the reserve argument through n = 30. Repeat the opening pair up to six times with one to three addresses and compare the answers to every distinguishing challenge. |
| 8 | [Calculated] Extract one half from each nonintegral coefficient of height at most five. Test exact conversion and the integer obstruction through n = 30, using integer sums and shifts from −4 through 4. These finite tests do not decide the general statements about all capacities or subrings. |
| 8 | [Model input / derived bound] The lower bound with both errors uses [*Arithmetic tensor geometry*, 11 December distribution](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/f0a646a3f3e5a4e1214f78ce7cbe647ce76b752f/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), Theorem 1.1, inequality (1.1) and Corollary 1.2, pp. 2 to 3. The unit triangle, permitted wires, local maps and errors define the model. Its price need not describe a physical device. |
| 9 and 10 | [Calculated] Count cubic roots modulo 31, 5 and 7. Obtain the cycles, signed response, trace and determinant, and compare with coefficients at each prime and its square by multiplying the eta product through degree 961. Average the six-point actions to recover the projector trace. |

[Calculated] At gain two the smaller gap between adjacent readings is
twice 7805/44928. An error strictly below 7805/44928 permits unique nearest
decoding. At equality a midpoint can belong to two rows. Thus 1/8 suffices
and 1/4 fails. At gain one every signed difference vanishes. No rounding
tolerance enters the calculation.

The program evaluates finite examples. It does not prove the general
theorems, the imported modularity and planar results, or the assertions
about all primes. It does not estimate a physical cost. There are no
empirical inputs, numerical optimizers or figures to regenerate.

The verification software and its documentation use the MIT license.
