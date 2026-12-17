# Computational supplement

**Thermal energy and Standard Model degrees of freedom**

At a common temperature, one relativistic fermion state contributes seven eighths
as much energy as a boson state. The difference comes from the even terms of a series.
With 28 boson states and 90 fermion states, the Standard Model total is
**g⋆ = 28 + (7/8) × 90 = 427/4 = 106.75**.

## Running

Use Python 3.10 or newer. The standard library is enough. From this folder, run

```sh
python3 thermal_dof.py
python3 thermal_dof.py --write-outputs
shasum -a 256 -c SHA256SUMS.txt
```

The first command prints the report. The second also writes the three files in `outputs/`.
To compare a fresh run without changing the reference files, use
`python3 thermal_dof.py --write-outputs my-run` and then `diff -r outputs my-run`.

## Where the factor 7/8 comes from

Expand the Bose and Fermi kernels as sums of exp(−nt) for n starting at 1.
The Bose terms all have the same sign. The Fermi terms alternate, starting
positive. Integrating each term with weight t³ gives 6/n⁴.

The sum of 1/n⁴ is ζ(4) = π⁴/90. Replacing n by 2n divides each term by 16,
so even indices contribute 1/16 of the total and odd indices contribute 15/16.
Reversing the sign of the even terms gives η(4) = (15/16 − 1/16) ζ(4).
The program calculates these weights as exact fractions.

The numerical calculation follows two paths.

1. Sum both series directly through N = 128 and 512. For the terms after N, use
   the Euler-Maclaurin expansion through N⁻¹¹. With x = 1/N the tail is approximated
   by R(N) = x³/3 − x⁴/2 + x⁵/3 − x⁷/6 + 2x⁹/9 − x¹¹/2.
   The alternating tail is R(N) − R(N/2)/8 for even N. The final sums and ratio
   must each agree with their analytic values to within 10⁻¹⁶.
2. Integrate both kernels directly with 24 and 48 Gauss-Legendre nodes.
   The substitution u = exp(−t) changes the integration limits to 0 and 1 after
   reversal. Setting u = x¹² softens the logarithmic singularity at zero.
   The quadrature never samples either endpoint.

```text
I_B = integral from 0 to infinity of t^3 / (exp(t) - 1) dt = pi^4 / 15
I_F = integral from 0 to infinity of t^3 / (exp(t) + 1) dt = (7/8) pi^4 / 15
```

The program evaluates both integrals separately using 90-digit working decimals and
rounds serialized decimal fields once to 50 significant digits. At 48 nodes their ratio
is 0.87500000000000, with absolute error about 7.82 × 10⁻²⁸. At 48 nodes both integrals
and their ratio must each agree within 10⁻¹³. These errors describe the numerical
evaluation for the stated integrands.

## What enters the count

The count assumes an ideal gas above the electroweak scale with T much greater
than the top mass, three generations, a common temperature and zero chemical
potentials. Each gauge field has two transverse polarizations. Each neutrino
flavour contributes a left-handed neutrino and its right-handed antiparticle.

| Species | Factors | States | Contribution to g⋆ |
|---|---|---:|---:|
| Gauge bosons | (8 gluons + 3 Wᵃ + 1 B) × 2 | 24 | 24 |
| Higgs doublet | 2 complex components × 2 real components each | 4 | 4 |
| Quarks | 6 flavours × 3 colours × 2 spins × 2 for antiparticles | 72 | 63 |
| Charged leptons | 3 flavours × 2 spins × 2 for antiparticles | 12 | 10.5 |
| Neutrinos | 3 flavours × 1 helicity × 2 for antiparticles | 6 | 5.25 |

The spectrum is an input. The result omits interaction corrections, mass
thresholds and any additional species.

## Reference files

| File | Contents |
|---|---|
| [`thermal_dof_report.txt`](outputs/thermal_dof_report.txt) | Series convergence, both quadratures and the total count |
| [`sm_species.csv`](outputs/sm_species.csv) | State counts and exact weighted contributions |
| [`thermal_dof_results.json`](outputs/thermal_dof_results.json) | Partial sums, corrected values, signed and relative errors, and species totals |

Python 3.14.6 produced the reference files. The program exits with a nonzero status if
a numerical tolerance or exact count fails.
`SHA256SUMS.txt` covers every file in this folder except itself.

## Licence and citation

MIT, as for the whole repository (see [LICENSE](../../LICENSE)).
Cite this supplement as given in [CITATION.cff](CITATION.cff).

Questions: jon@recognitionphysics.org
