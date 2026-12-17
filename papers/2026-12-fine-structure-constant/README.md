# Computational supplement

**The Fine-Structure Constant from the Recognition Ledger**

Both evaluations of the inverse fine-structure constant fall below the CODATA 2022
central value of 137.035999177. The differences amount to 1.58 and 2.30 times
the respective propagated uncertainties.

Jonathan Washburn, [*The Fine-Structure Constant from the Recognition Ledger*](https://recognitionphysics.org/publications/fine-structure-constant/FineStructureFromTheLedger-v1.9.2.pdf),
preprint v1.9.2, 16 November 2026. This calculation covers the linear conversion
in Sections 2.5, 3 and 4 and the numerical content of Figures 1 and 2.

## Version scope (v1.9.2 and public v2.1)

This folder pins the exact numerical inputs and Figures 1 and 2 of preprint **v1.9.2**
(16 November 2026, preserved at [`FineStructureFromTheLedger-v1.9.2.pdf`](https://recognitionphysics.org/publications/fine-structure-constant/FineStructureFromTheLedger-v1.9.2.pdf)).
A newer public edition, **Version 2.1** (26 November 2026, 69 pages), is live at
[recognitionphysics.org/papers/fine-structure-constant/](https://recognitionphysics.org/papers/fine-structure-constant/),
[FineStructureFromTheLedger.pdf](https://recognitionphysics.org/publications/fine-structure-constant/FineStructureFromTheLedger.pdf),
Zenodo ([`10.5281/zenodo.24572236`](https://doi.org/10.5281/zenodo.24572236)), and
Pith ([`10.67347/pith.preprint.2026.000098`](https://pith.science/preprint/the-fine-structure-constant-from-the-recognition-ledger-3pnorp)).
Both headline evaluations of the inverse fine-structure constant are unchanged in Version 2.1
(`137.0246 ± 0.0072` and `137.0193 ± 0.0073`); the expanded Version 2.1 derivation scripts and
outputs are distributed alongside the paper in [`FineStructureFromTheLedger-code-v2.1.zip`](https://recognitionphysics.org/publications/fine-structure-constant/FineStructureFromTheLedger-code-v2.1.zip).

## Running

Use Python 3.10 or newer. The standard library is enough. From this folder, run

```sh
python3 fine_structure_v192.py
python3 fine_structure_v192.py --write-outputs
shasum -a 256 -c SHA256SUMS.txt
```

The first command prints the report. The second also writes the three files in `outputs/`.
To compare a fresh run without changing the reference files, use
`python3 fine_structure_v192.py --write-outputs my-run` and then `diff -r outputs my-run`.

## From the cell to the inverse coupling

The input count is 8 and the long-wave stiffness is K = 1.040396 ± 0.000002,
so the central cell value is 8K = 8.323168. When two stretches have the same
length, the paper gives two rules for where a contribution ends. Each rule
gives a different reference A at the cell.

| Alternative | Base | Addition | A | Cell uncertainty |
|---|---:|---:|---:|---:|
| 1 | 8.32381334 | 0.00026390 | 8.32407724 | 0.0005744 |
| 2 | 8.32381334 | 0.00067978 | 8.32449312 | 0.0005766 |

The cell references and their uncertainties come from the paper. They already
incorporate the running and matching calculation with hadronic input 0.027821.
The script takes these numbers as given. It uses the printed slope 0.0794553.
Dividing the rounded numbers 10.888 and 137.036 gives 0.079453574243265,
a different value.

```text
M           = 137.035999177
alpha_inv   = M + (8K - A) / 0.0794553
sigma_alpha = sigma_cell / 0.0794553
residual    = M - alpha_inv
ppm         = 10^6 * residual / M
z           = residual / sigma_alpha
```

The CODATA value enters the calculation itself. A positive residual means
that the calculated inverse coupling is low. The denominator of z is the
unrounded propagated cell uncertainty.

| Alternative | Inverse coupling | Propagated uncertainty | Residual | Relative error (ppm) | z |
|---|---:|---:|---:|---:|---:|
| 1 | 137.024555761646 | 0.007229221965 | +0.011443415354 | +83.506636 | +1.582939 |
| 2 | 137.019321623709 | 0.007256910489 | +0.016677553291 | +121.701986 | +2.298162 |

Exact fractions give 1.575 < z₁ < 1.585 and 2.295 < z₂ < 2.305. Rounding only at
the end gives 137.0246 ± 0.0072 and 137.0193 ± 0.0073. The rounding half-width
of 0.00005 is distinct from either uncertainty. Moving K by ±0.000002 shifts
8K by ±0.000016 and either inverse coupling by ±0.000201371085.
This is a sensitivity calculation. The quoted cell uncertainties already
include the stiffness contribution.

## Reading the two figures

Figure 1 expresses the two cell references as stiffnesses A/8, with half-widths
given by the cell uncertainties divided by eight. Figure 2 asks which hadronic
input would put the inverse coupling exactly at M. The paper's local derivative
of the cell value with respect to that input is −10.888. Solving the linear
equation gives 0.027821 + (8K − A)/(−10.888), or about 0.027905 and 0.027943.

The report draws both figures on fixed scales. A star marks a calculated
position. Circles show the supplied comparison points from the paper, including
the electron-positron input of 0.02760 ± 0.00010 in Figure 1 and the three
previously specified bands in Figure 2. The numerical columns give the positions
and half-widths before rounding to text columns. A point without a bar represents
a plotted position alone.

## Reference files

| File | Contents |
|---|---|
| [`fine_structure_report.txt`](outputs/fine_structure_report.txt) | The two conversions, sensitivity tables and numerical plots |
| [`fine_structure_table.csv`](outputs/fine_structure_table.csv) | Both alternatives at the central, lower and upper stiffnesses |
| [`fine_structure_results.json`](outputs/fine_structure_results.json) | Exact fractions, 50-digit decimal evaluations and the source of each plotted point |

Python 3.14.6 produced the reference files. The program exits with a nonzero status if
a rounding interval, residual bound or stiffness shift fails.
`SHA256SUMS.txt` covers every file in this folder except itself.

## Licence and citation

MIT, as for the whole repository (see [LICENSE](../../LICENSE)).
Cite the paper as given in [CITATION.cff](CITATION.cff).

Questions: jon@recognitionphysics.org
