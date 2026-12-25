# The Invisible History

Three pairs have equal chances to meet next. A's first partner is B in two out of five runs. Among runs where B and C meet each other at both of the first two contacts, B is A's first partner in three out of five. The two snapshots give the same three immediate probabilities and the same distribution of the number of further contacts that A will miss.

[Read the paper](https://recognitionphysics.org/papers/the-invisible-history/paper/The-Invisible-History.pdf) or [explore the two encounters](https://recognitionphysics.org/papers/the-invisible-history/). The [manuscript source](main.tex) gives the proofs and specifies the contact law.

To typeset a copy, run `lualatex -no-shell-escape main.tex` twice in a copy of this folder with a full TeX Live installation. The numerical reproduction below works independently of the typesetting system. The code is MIT licensed. The bundled Inter, JetBrains Mono and Libertinus fonts use their respective licenses under `fonts/`. The institute mark in `brand/` identifies the paper's publisher.

## Reproduce the calculations

Use a fresh destination outside the repository. From the directory containing this file, run

```sh
python3 reproduce.py --from-scratch /tmp/invisible-history-run
```

Use the complete folder with its original paths, including `SHA256SUMS`, `tests/test_paper.py` and all files named in the inventory. The program requires Python 3.10 or later and uses only the standard library. No download, compiler, data file, random draw or numerical solver enters the calculation. All computations run on one thread. The program verifies the files listed in `SHA256SUMS`, copies only the calculation sources, manuscript and tests, and starts isolated Python processes with site packages and bytecode caching disabled. A pre-existing output directory, a modified input or Python optimization stops the run. Use a different destination for a second run.

The run generates four CSV files and one JSON file, then reads them back. It also verifies the five files distributed in `generated/` against the same independent expectations. The reader compares each numerical field with a separate calculation or a fixed expected value. It compares labels, the law description and the starting rows with exact text stored independently of the writer. The tests also inspect the rows passed into the calculation and the update in both orientations. They change the writer's phase, orientation and preparation descriptions one at a time and require the reader to reject each change.

The same run executes the [test of the theorem assumptions](referee/verify_scope.py) in the fresh directory. It requires eight statements at their intended locations in the paper and rejects eight alterations. In particular, the bound in Theorem 4 requires the same three immediate probabilities. Rows 1 and 3 of the interactive table show why matching only the BC probability would allow an error. Both have BC probability 1/3, yet the forecasts differ by 3/5, three times the bound for fully matching probabilities.

To compare a previously generated set of files, supply the directory containing those five files.

```sh
python3 -I -S -B check_paper.py --verify-data /tmp/invisible-history-run
```

To inspect the source comparisons without writing outputs, or to run the tests separately, use

```sh
python3 -I -S -B check_paper.py
python3 -I -S -B tests/test_paper.py
python3 -I -S -B referee/verify_scope.py
```

## What the files give you

| File | Content |
|---|---|
| `snapshots.csv` | [Calculated] Pair probabilities and first partners before and after two misses. |
| `orbit.csv` | [Calculated] Four positions of the two coordinates and the condition for a return to the same rates. |
| `waits.csv` | [Calculated] Probability of each residue of the wait modulo four, the conditional chance of B, and the contributions to both forecasts in units of 1/80. |
| `bound.csv` | [Calculated] The function \(L(q)=q(1-q)/(1+q^2)\) at steps of 1/600 and at its exact maximum. At 1 the curve gives only the continuous extension. A never participates there. |
| `results.json` | [Assumed] The row law and selected preparations. [Calculated] Exact fractions for both examples, the count comparison, the excluded alternative, the rounded interval endpoints and the values at the peak. |

[Assumed] After each history, use the current rows to determine the conditional probabilities of the next meeting. For each pair, divide the squared modulus of its two-row determinant by the determinant of the full Gram matrix. The two orientations are equally likely. The meeting applies the same symmetric unitary update with phase +i in either order. These assumptions specify a mathematical process. A physical experiment would need to establish how to prepare the rows and read the contacts.

[Assumed] The examples start with A at \((1,i)\) or \((1,1-2i)\). B and C start at the two coordinate vectors. The unrestricted alternative uses the second example's rates with \(v=c\).

[Calculated] In `encounters.py`, after n misses the entries of B and C have a common denominator \(\sqrt{2^n}\). The code advances their Gaussian integer numerators and verifies the full Gram matrix at each step. It reads the two-row determinants directly and compares these rates with the four-step cycle. Four terms divided by \(1-q^4\) sum the entire geometric tail. This supplies a separate comparison for the first-partner formula, both conditional probabilities and the total variation distances.

[Calculated] Let N count the misses before A participates. In the first example `N_ge_2` gives \(P(N\ge2)=1/9\). After that prefix the chance of B is \(3/5\). Requiring exactly two misses also specifies that A participates immediately afterward. This gives `N_eq_2` of \(2/27\) and `B_given_N_eq_2` of \(1/2\). The value `one_orientation` of \(1/36\) specifies both orientations of the two initial misses and leaves all later contacts unrestricted.

[Calculated] The code compares coefficients in the identity for the maximum of L using \(r^2=1-2r\) for \(r=\sqrt2-1\). It encloses each square root between adjacent rational numbers using an integer square root. Both endpoints must give the same printed rounding. The reader independently uses 80-digit decimal arithmetic to compare the rounded values. It computes \(L(i/600)=i(600-i)/(600^2+i^2)\) for every integer from 0 to 600 and inserts the irrational maximum in order. The final row, \(q=1\), gives the limiting curve value only.

The tests exercise the four return positions, rows for which no change is possible, and several phases of B with A and the full Gram matrix fixed. They include the degenerate product \(ab=0\), a zero miss rate, impossible conditioning and a vanishing Gram determinant. Rate and candidate probability inputs accept only integers and `fractions.Fraction` values. Counts must be nonnegative integers. Boolean and floating-point inputs are rejected.

## What a disagreement would mean

[Calculated] At \(a=5/7,\ b=q=1/7\), the four-position alternative has \(v^2=9/49\) while \(ab=5/49\). Their difference is \(4/49\). At fixed rates the nearest admissible two-contact probability to \(41/49\) is \((38+\sqrt5)/49\). Thus reducing the alternative by \((3-\sqrt5)/49\) reaches the boundary. The equal-thirds example lies exactly on its boundary. Even a small outward change would make it incompatible at those fixed rates.

These are exact model comparisons. The margin above treats the three rates as known. A test with sampled rates would need to account for uncertainty in all of them and in the two-contact frequency. Agreement with the determinant inequality also permits the classical cycle.

The source comparisons target this manuscript's notation and table order. They read the TeX without compiling it. The adversarial tests edit the source in memory, so a checksum mismatch cannot make a failed comparison appear successful. The code does not verify typography, infer meaning from arbitrary prose, establish the physical assumptions or replace the general proofs in the paper. The calculations and tests are distributed under the [MIT license](LICENSE).
