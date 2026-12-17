# Computational supplement

**Gauge invariance and Maxwell equations on a spacetime lattice**

A gauge change alters the links around a square. At each corner the change
enters once with each sign, so the sum around the square stays the same.
The program follows this cancellation through the electromagnetic field
and the current at every site of a periodic spacetime lattice.

## Running

Use Python 3.10 or newer. The standard library is enough. From this folder, run

```sh
python3 lattice_maxwell_check.py
python3 lattice_maxwell_check.py --write-outputs
shasum -a 256 -c SHA256SUMS.txt
```

The first command prints the report. The second also writes the three files in `outputs/`.
To compare a fresh run without changing the reference files, use
`python3 lattice_maxwell_check.py --write-outputs my-run` and then `diff -r outputs my-run`.

## From links to fields

A site s has coordinates (t, x, y, z). Add one to coordinate a, wrapping modulo N,
to get s + e_a. The forward difference is Δ_a f(s) = f(s + e_a) − f(s).
The link A_a(s) starts at s. The oriented sum around an elementary square,
or plaquette, gives the field F.

```text
A'_a(s)  = A_a(s) + g(s + e_a) - g(s)
F_ab(s)  = A_a(s) + A_b(s + e_a) - A_b(s) - A_a(s + e_b)
dF_abc   = Delta_a F_bc + Delta_b F_ca + Delta_c F_ab
E_k      = F_tk
B        = (F_yz, F_zx, F_xy)
j^a      = sum over b of Delta_b F_ab
```

Forward shifts commute, including across the periodic boundary.
In dF, each second difference of a link therefore cancels another.
The sign convention E_k = F_tk gives Δ_t B = curl E.
The current is defined by the field divergence with all four directions
weighted equally. The inhomogeneous equations expand that definition.
There is no independent matter current or simulation of wave propagation.

## Coverage

The default N = 4 gives 256 sites, 1,024 positive-direction links, 1,536 plaquettes
with one orientation per plane and 1,024 elementary three-dimensional cells.
The program evaluates both orientations and the diagonal directly from the links.
It repeats the following comparisons on the original and transformed fields.

| Identity | Evaluations per configuration per pass |
|---|---:|
| F_ab + F_ba = 0 for all ordered pairs | 4,096 |
| F_aa = 0 | 1,024 |
| dF = 0 for every set of three axes | 1,024 |
| div B = 0 | 256 |
| Δ_t B − curl E = 0 | 3 × 256 |
| jᵗ = div E | 256 |
| j_spatial = curl B − Δ_t E | 3 × 256 |
| Sum of Δ_a jᵃ over all four directions = 0 | 256 |

For each seed, 17 and 2026, the program uses both integers and rational numbers.
It draws links in lexicographic site order, with t, x, y, z in that order at each
site, then draws g at every site. Each draw uses eight random bits minus 128.
A rational draw also uses two more bits plus two for its denominator.
The field and current must be nonzero somewhere. All comparisons use exact arithmetic.

The largest absolute link changes are 246 and 249 for integers, 117 and 255/2 for
rationals. In each case the largest changes in F and j are exactly zero.
The comparisons cover all sites of these four configurations. To use a different
period, run `python3 lattice_maxwell_check.py --size 5`.

## One plaquette and one site

For rational seed 17, at the origin, the four signed contributions to F_tx are
5/3, −102/5, −26 and −4. The gauge change adds −151/10, −88/5, 321/10 and 3/5.
Those additions sum to zero. Both oriented sums give **−731/15**.

At the same site the four terms of the continuity equation are −6763/60,
−116/3, 3709/10 and −13171/60. They also sum to zero. The report shows
the intermediate current components and one complete three-cell sum.

## Reference files

| File | Contents |
|---|---|
| [`lattice_maxwell_report.txt`](outputs/lattice_maxwell_report.txt) | Maxima, coverage and the term-by-term example |
| [`worked_plaquette_trace.csv`](outputs/worked_plaquette_trace.csv) | Link endpoints, corner values, signs and contributions at the origin |
| [`lattice_maxwell_results.json`](outputs/lattice_maxwell_results.json) | Counts and exact maxima for each seed and arithmetic type before and after transformation |

Python 3.14.6 produced the reference files. The program exits with a nonzero status if
any identity fails or a gauge transformation leaves every link unchanged.
`SHA256SUMS.txt` covers every file in this folder except itself.

## Licence and citation

MIT, as for the whole repository (see [LICENSE](../../LICENSE)).
Cite this supplement as given in [CITATION.cff](CITATION.cff).

Questions: jon@recognitionphysics.org
