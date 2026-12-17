# Computational supplement

**Fermion mass ratios and electroweak masses**

The muon and electron have the same charge index. Their masses therefore share a factor
that cancels in the ratio. The remaining eleven steps give φ¹¹ ≈ 199.005025, about
3.75% below the tabulated ratio. For the tau and muon, six steps give a ratio about
6.70% above the tabulated value. Changing the common mass scale cannot fix either difference.

## Running

Use Python 3.10 or newer. The standard library is enough. From this folder, run

```sh
python3 mass_table_ratios.py
python3 mass_table_ratios.py --write-outputs
shasum -a 256 -c SHA256SUMS.txt
```

The first command prints the report. The second also writes the three files in `outputs/`.
To compare a fresh run without changing the reference files, use
`python3 mass_table_ratios.py --write-outputs my-run` and then `diff -r outputs my-run`.

## What the mass table supplies

One step multiplies a mass by φ = (1 + √5)/2. The table supplies the step numbers
(rungs) and the scaled charge q = tildeQ for each sector. The charge index Z is
q² + q⁴ for charged leptons, 4 + q² + q⁴ for quarks and zero for neutrinos.

| Sector | Particles and rungs | q | Z |
|---|---|---:|---:|
| Charged leptons | e (2), mu (13), tau (19) | -6 | 1332 |
| Up quarks | u (4), c (17), t (28) | +4 | 276 |
| Down quarks | d (4), s (10), b (18) | -2 | 24 |
| Neutrinos | nu1 (0), nu2 (11), nu3 (19) | 0 | 0 |

The common scale is one. The masses at this scale have no assigned value in MeV.

```text
gap(Z) = ln(1 + Z/phi) / ln(phi)
massAtAnchor = phi^(rung - 8 + gap(Z))
             = phi^(rung - 8) * (1 + Z/phi)
```

Within a sector the ratio is φ raised to the difference in rungs. For positive n,
the exact identity φⁿ = Fₙ φ + Fₙ₋₁ follows by multiplying by φ and using φ² = φ + 1,
with F₀ = 0 and F₁ = 1. For example, φ¹¹ = 89φ + 55.

| Ratios in order | Exponents of φ |
|---|---|
| c/u, t/c, t/u | 13, 11, 24 |
| s/d, b/s, b/d | 6, 8, 14 |
| mu/e, tau/mu, tau/e | 11, 6, 17 |
| u/d, c/s, t/b | δ, 7 + δ, 10 + δ |

Here δ = gap(276) − gap(24). Even though u and d have equal rungs, their ratio
is (φ + 276)/(φ + 24) = 10.836820425434 to twelve decimal places.
The program compares the quotient of the anchor masses, the exponential formula
and the exact expression evaluated numerically. It uses 16 guard digits and
reports 50 significant digits in the data files.

## Comparison with the tabulated masses

The supplied Particle Data Group (PDG 2022) lepton values in MeV are 0.51099895 for e,
105.6583755 for mu and 1776.86 for tau. The electroweak boson references below also
come from PDG 2022. Each signed residual is the calculation minus the reference. The
last column divides that difference by the reference.

| Quantity | Calculation | Reference | Signed residual | Relative error |
|---|---:|---:|---:|---:|
| mu/e | 199.005025 | 206.768283 | -7.763258 | -3.754569% |
| tau/mu | 17.944272 | 16.817029 | +1.127243 | +6.702983% |
| tau/e | 3571.000280 | 3477.228280 | +93.772000 | +2.696746% |
| (W/Z)² | 0.769672331 | 0.776941293 | -0.007268961 | -0.935587% |
| Z (MeV) | 91075.098248 | 91187.6 | -112.501752 | -0.123374% |

The mixing formula gives sin² θ_W = (3 − φ)/6 and cos² θ_W = (3 + φ)/6.
The latter falls below (80377/91188)², using integer masses in MeV.
The separate Z comparison uses **91187.6 MeV**. Its formula takes the prefactor 2,
the exponent −5 + 55 + 1 = 51 and the conversion from eV to MeV.

```text
z_pred = 2 * phi^51 / 10^6             = 91075.098248 MeV
w_pred = z_pred * sqrt(cos² theta_W)   = 79901.068250 MeV
```

The absolute relative Z error is 0.0012337395874, below 0.0013.
The W/Z ratio follows by construction. The opposite signs of the lepton residuals
and the shortfall in the squared W/Z ratio remain unexplained.

## Reference files

| File | Contents |
|---|---|
| [`mass_table_summary.txt`](outputs/mass_table_summary.txt) | All twelve fermions, ratio identities and empirical comparisons |
| [`fermion_ratios.csv`](outputs/fermion_ratios.csv) | The twelve ratios with charge indices, exponents, exact expressions and decimals |
| [`empirical_residuals.json`](outputs/empirical_residuals.json) | Inputs, masses, exact signed differences, relative errors and electroweak values |

Python 3.14.6 produced the reference files. The program exits with a nonzero status if
the three evaluations disagree by more than 10⁻⁵⁰ in relative terms or a stated bound fails.
`SHA256SUMS.txt` covers every file in this folder except itself.

## Licence and citation

MIT, as for the whole repository (see [LICENSE](../../LICENSE)).
Cite this supplement as given in [CITATION.cff](CITATION.cff).

Questions: jon@recognitionphysics.org
