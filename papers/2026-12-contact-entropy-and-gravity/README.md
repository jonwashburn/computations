# Contact Entropy and Gravity When Light Changes Direction

Jonathan Washburn, 24 December 2026. Preprint, version 1.0. ORCID 0009-0001-8868-7497.

[Paper, interactive page and film](https://recognitionphysics.org/papers/contact-entropy-and-gravity/) · [Reports and responses](referee/)

Turn two equal, opposed pulses of light by an angle θ. Unless they leave along the line they came in on, the energy is spread differently over the sky afterwards. In linear gravity that leaves a permanent change in the signal far away. Let Γ be the normalized strength of the change: the squared signal, with the detector's geometry and distance removed, averaged over every viewing direction. Then Γ = 4m²h(p), where p = (1 − cos θ)/2, m is the rest energy of the light and h(p) = −p ln p − (1 − p) ln(1 − p).

For any number of rays with the same total energy and momentum before and after, and with m² > 0, Γ = 2m²[2S(A,B) − S(A,A) − S(B,B)], where S is the Shannon entropy of a table of ray crossings. The paper then follows what happens when the turn is undone later, and asks whether light sent out from a point can be brought back.

## Run it

Python 3.10 or later. No packages, no network. Choose a new directory for the output.

```sh
python3 reproduce.py --from-scratch /tmp/contact-entropy-results
```

This takes between fifteen seconds and a minute. The program compares every file listed in `SHA256SUMS` with its checksum, copies the inputs, recomputes the tables and curves without looking at the stored results, compares the two, compares the marked numbers and main formulas in `main.tex`, and runs the tests.

## What is here

* `model/engine.py` holds the formulas. The main closed forms have a second, slower calculation beside them.
* `model/results.py` builds Tables 1 to 5, the numbers in the marked sentences and the values used by the web page.
* `model/results.json` and `model/fixtures.json` are the stored output. `model/TESTS.txt` lists the tests that passed.
* `check_paper.py` reads `main.tex` and counts four kinds of comparison separately.
  * 89 table entries and 6 numbers in three marked sentences must be the model's values rounded to the printed digits. The angles, speeds and delays they are calculated for must be printed exactly.
  * 185 plotted points in three curves must be the model's values, at the listed positions and in order.
  * 13 strings from the displayed formulas, two of them from equation (27), must stand in the manuscript exactly as typed in the program, prefactors included. The program does not understand TeX.
  * A person wrote each of these formulas a second time in Python. That version is compared with a separate calculation, at 29 points in all.
  The rest of the manuscript is not read by it.
* `tests/test_model.py` tests the mathematics on examples. `tests/test_mutations.py` alters digits, signs, rows, formulas and the model, and requires `check_paper.py` to reject each alteration. Two tests at its end show only that a common slip changes a number.
* `model/TESTS.txt` records which tests passed. It is no evidence for the proofs.
* `referee/` holds the independent reports, word for word, and the changes made in response. It has its own list of checksums. The calculations do not need it.

## What is compared with what

| Result | First calculation | Second calculation |
|---|---|---|
| Average product of two signals | closed form with a logarithm | numerical integral over rings of viewing directions |
| Entropy formula | Shannon entropies of crossing tables | direct average of the squared signal over the sky |
| Expansion in powers of direction | power sum and its tail, with a bound on the tail's error | the arrays written out in full at third order |
| Agreement of observers | Lorentz boosts of balanced packets | the same boosts with a tenth of one ray missing |
| Overlap of two pulses | cubic spline | integral over time of the pulses themselves |
| Exported energy and number of quanta | closed forms | integrals over frequency of the pulse spectrum |
| Conservation in the tension history | integral over fronts and strip for a test function | values of that function at launch and return |
| Signal of the tension history | closed form, with sign | sum over the two fronts and the strip |
| Price of turning light around | closed form for a cone | multipole series, and an integral over viewing direction and time |

These are tests on examples. They do not test Theorems 13 and 17, which are proofs about all histories that satisfy the premises. The general statements are proved in the paper.

Limits of the arithmetic:

* For a small change the three entropies agree in many digits. `gamma_from_pairs` reads the complex pairs as exact binary numbers, forms exact products and adds digits until the difference is settled. A result that double precision cannot hold to a part in 10¹² is refused, for example one below about 10⁻³¹¹.
* The entropy formula needs equal totals. When they differ, by rounding or otherwise, it generally differs from the sky average. The proof of Theorem 4 gives their difference exactly. `gamma_from_pairs` computes it for the observer who measures the given energies, and refuses when its terms add up to more than a millionth of the result. On 400 random changes, some with damaged totals, the formula plus this difference equals the double sum over the kernel in 60 digits to 10⁻¹², and every answer given lies within 2 × 10⁻⁶ of that sum.
* `gamma_entropy` does the same for four-momenta. These are rounded already, so it adds an allowance for that and refuses sooner. It also refuses totals that are nearly light-like.
* `gamma_three_entropies` evaluates the printed formula term by term in double precision. The entropy column of Table 2 comes from it. `gamma_pairs`, `gamma_sky` and `gamma_moments` are second calculations, in double precision or by quadrature. All four are meant for changes that are not tiny.
* `tail_error_bound` gives the possible error of the estimate 4Σ/N for the rest of the power series. It treats directions as different unless they agree exactly. Two directions a small distance 1 − t apart, with net energies comparable with the rest, make it large until N is large compared with 1/(1 − t).
* The energy and the number of quanta take a delay of zero or one between 10⁻¹⁵⁰ and 10³⁰⁰ pulse lengths, and refuse others. The energy uses a form that loses no digits at short delays.
* The number of quanta is evaluated from an expansion up to a quarter of a pulse length, from a spline up to two, and from another expansion beyond. The terms left out are below 10⁻²⁰. Below one pulse length, down to 10⁻¹⁴⁹, its error in the tests is less than 10⁻¹³ of the number itself. At the 74 delays plotted in Figure 2 and at eight others, up to a billion pulse lengths, the count before rounding agrees with the same formula in 90 digits to better than 10⁻¹³.
* A cone angle is zero or lies between 10⁻¹⁵⁰ and 90 degrees. At 15 angles over that range, some of them very close to 90 degrees, the closed form agrees with equation (37) in 400 digits to 10⁻¹⁴ of the price. The multipole series is a second calculation for angles from 0.1 degree. It stops after finitely many terms, and at the 12 angles tested it is within 10⁻⁶ M²/D of the closed form. Near 90 degrees that is not small compared with the price. The quadrature is a rougher one for angles from 1 degree, within one percent at the seven angles tested from 1 to 80 degrees. These are observed errors and no proved bounds. Both refuse smaller angles.

## What is assumed

**[Calculated]** The entropy formula, the expansion, the agreement of observers, the level energy and the growing count are consequences of the definitions and the premises listed here.

**[Assumed]** Each ray contributes the linear memory response. Outgoing energy is a gain G times the squared rate of the summed signal, at every time scale. The reversal sends the same total signal as the change with the opposite sign and the same course in time, later by the same delay in every direction. The same place alone is not enough for that. A change run backwards has a reflected course, and the area between the level energy and the exported energy need not be GΓ. Section 7.2 also says what changes when the reversal takes place elsewhere. Quanta of angular frequency ω carry energy ħω. One spectrum serves every delay, with nothing at zero frequency. The logarithmic growth needs that common spectrum and a change with Γ > 0. It concerns the mean number of quanta. In an ideal coherent state with mean N the chance of finding none is e⁻ᴺ. For an unrestricted state the mean does not fix that chance.

**[Assumed]** The return theorem needs more, listed as (R1) to (R5) in the paper: a launch from one point with zero total momentum, a conserved source inside the region light can cross, energy and momentum flowing no faster than light, the linear signal law with no incoming field, and an energy bill after the launch, under the same law at every time scale, that the escaping energy covers. No derivation of that last premise is known to us for a launch that a physical source could perform. The launch is described by the signal it sends in the first instant. The premises do not ask separately that energy flows out of the point in the same directions. The bill runs from the launch to the gathering, and the cost of starting the signal and of ending it is not counted. A sudden launch from no signal would have no finite cost under the same law, unless it is uniform. Under those premises the energy that the launch signal assigns to exactly sharp beams escapes along them, and a launch returns in full only if it is uniform over all directions. How much of a launch between the two can return is not settled here.

**[Model input / derived bound]** The laboratory and Planck scale numbers use the general relativity value G = G_N/c⁵ with CODATA 2018 constants. The paper does not derive G.

## Typeset the paper

The published PDF was set with the institute's own style and fonts. The style file here uses standard TeX Live fonts, breaks pages differently and prints “Reading copy” on the first page. The text and the numbers are the same.

```sh
lualatex -no-shell-escape -halt-on-error main.tex
lualatex -no-shell-escape -halt-on-error main.tex
```

Software: [MIT License](LICENSE). Paper: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
