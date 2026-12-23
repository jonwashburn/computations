# Stable Hydrogen and Observable Light in a Relativistic Cavity Model

How much of a receiver's energy could come from changing its contact with the field? **[Model input / derived bound]** At the specified transfer time the excited preparation stores at least a quarter of a line quantum on average. The absolute value of the mean switching work is at most one two-thousandth of a quantum. **[Calculated]** The guaranteed difference is therefore **499/2000 of a quantum**, or 24.95%.

The [paper](main.tex) gives the physical assumptions and proof. The programs here reconstruct its numerical examples, the resonant comparison, and the arithmetic behind the bounds. A probability of one on the comparison curve at the transfer time has a different meaning from the lower bound of one quarter in the interacting system.

## Reproduce the numbers

Use **CPython 3.10.12** with its standard library. There are no downloads. Start from a clean copy without Python bytecode files. From this directory run the following command with an unused destination outside the repository.

~~~sh
python3 -B reproduce.py --from-scratch /tmp/hydrogen-example
~~~

The parent directory must exist. The program rejects an existing output path, optimized execution, unlisted files, caches, links, and any source whose SHA-256 digest differs from [the manifest](SHA256SUMS). The manifest covers all distributed files except itself. Only the manuscript and Python sources enter the fresh calculation. The program exits on the first failed test. A successful run writes the following files under the destination.

* **results/results.json** gives scales, exact fractions, and the comparisons with the manuscript.
* **results/comparison.csv** samples the three-state comparison at 101 times. The last four columns describe the full model only at the initial preparation and two observation times. Blank entries make no prediction.
* **sources/** contains the numerical sources, tests and manuscript used for the run.

For a direct reading of the numerical comparisons, run `python3 -B check_paper.py`. For the tests alone, run `python3 -B -m unittest discover -s tests -f`. These two commands use the current directory. The from-scratch command also validates the distributed files and isolates the calculation.

## What the entries mean

**[Assumed]** The external Coulomb source is fixed. The charged states follow the paper's occupation rule and filled reference on its selected orbital chain. In particular the other 1s spin state is absent, and a negative trial occupies the slot that could have held the positive stretched 3d orbital. Each of two counterpropagating waves has one chosen circular polarization. Their energy equals the bare gap. The ready receiver couples only to forward light with the specified strength.

**[Assumed]** The illustration in `tab:scales` uses exactly $m=511000$ eV and $\alpha=1/137$. They illustrate the formulas, without making a precision determination of either constant. **[Model input / derived bound]** The last column of `tab:transfer` follows from the bounds in [the paper](main.tex). Pair excitations and both photon counts are admitted there.

**[Calculated]** The scalar arithmetic evaluates those formulas and bounds. It also evaluates the comparison with all drives from outside three states set to zero. In the comparison, $x$ starts in 2p, $y$ is 1s with one forward photon and $z$ is 1s with the excited receiver. Unlisted occupation changes and counts vanish. The full-model probabilities refer to separate preparations. A forward photon or a fired receiver together with zero holes and no reverse photons is a joint event. A fired receiver alone can occur after attaching the device even to the dressed ground state.

**[Model input / derived bound]** The NIST handbook gives [13.598433 eV for ionization](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1.htm) and [1215.66824 Å for the vacuum wavelength](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable3.htm) of the $2p_{3/2}$ to $1s_{1/2}$ component of neutral hydrogen. The program uses these published digits offline, solely as references. **[Calculated]** Even the lower end of the illustrative binding interval exceeds the tabulated ionization energy. This model uses rounded inputs and neglects recoil. The prescribed mode energy does not locate a dressed spectral peak.

**[Estimated]** No fitted or estimated physical quantity enters either table.

Energies in the JSON example are in eV. The time `T` is in inverse eV with $\hbar=c=1$. The normalized overlap `shape` and probability ceiling `dark` are dimensionless. `image_mean` is the energy expectation of the normalized one-electron current image before filling. A mean below $-m$ detects spectral weight there without giving a decay rate. `g` denotes the bare 1s energy and `binding` denotes the **bare** $m-g$. The two illustrative endpoints `lower` and `upper` are $m-g\mp\eta$. The entries `stored`, `work` and `net` evaluate respectively $k/4$, $k/2000$ and $499k/2000$. They are values of bounds. Rounded decimal output is for reading, so use the exact formulas for one-sided inequalities.

## How to recover the optical coefficient

The first calculation in [physics.py](physics.py) uses 52 decimal digits internally. Let $x=m\alpha r$, $s=\gamma_1+\gamma_2$, $d=3/2$ and $w=k/(m\alpha)$. Here $\gamma_n=\sqrt{n^2-\alpha^2}$ and $\beta_n=\alpha/(n+\gamma_n)$. Write $M(s,d)=\Gamma(s+1)/d^{s+1}$. The two radial normalizations after rescaling are

$$
Z_1=(1+\beta_1^2) M(2\gamma_1,2),\qquad
Z_2=\tfrac23(1+\beta_2^2) M(2\gamma_2,1).
$$

Expanding the cosine of $wxu$ and integrating each term against $1-u^2$ on $0\le u\le1$ gives the numerator

$$
O_1=\sum_{j\ge0}\frac{2(-1)^j w^{2j}M(s+2j,d)}
{(2j)!(2j+1)(2j+3)}.
$$

The powers of $m\alpha$ cancel in $O_1/\sqrt{Z_1Z_2}$. Multiply by $\beta_1 k\sqrt{\alpha/(2\pi^2)}$ to obtain $a$. The code shifts each gamma argument to at least 64 and applies ten Stirling correction terms. It sums the first ten cosine moments. The next term before angular weighting must have magnitude below $10^{-38}$. The computation rejects $w/d\ge0.003$.

An independent binary64 evaluation uses direct radial integration with $y=\sqrt{x}$, composite Simpson quadrature on $0\le y\le10$ with 4096 panels, and the positive nodes of the symmetric eight-point Gauss-Legendre rule for the even angular integrand. It evaluates the line energy by rationalizing the difference of square roots. The six printed scales must agree between the two calculations to relative tolerance $5\times10^{-11}$ before rounding to eight significant digits. Agreement is a numerical diagnostic. Neither procedure produces interval enclosures.

## How to distinguish the two probability statements

Writing $s=t/T$ and $C=\cos(\pi s)$ gives comparison probabilities $((1+C)^2/4,(1-C^2)/2,(1-C)^2/4)$. The code uses exact fractions at $s=0,1/2,1$ and evaluates the cosine elsewhere. It separately propagates the initial state with the exponential series for the three-by-three matrix with unit nearest-neighbor entries and zero diagonal, at dimensionless time $\pi s/\sqrt{2}$. The maximum allowed absolute disagreement per comparison probability is $10^{-13}$.

For the full model the numerical inputs to the error estimate are the paper's bounds on the applied drives. The dimensionless combination $13/500+(5/2)(71/1000)$ is $407/2000$. It lies $337/18000$ below $2/9$. Increasing that combination by more than this margin removes this particular route to the stated phase estimate. Using $aT\le9/4$ gives phase errors at most $1/4$ and $1/2$ at the two times. The common probability floor is $1/4$. The work budget $1/2000$ leaves $499/2000$ of a quantum. With that probability floor fixed, a work allowance of $1/4$ would exhaust the guaranteed surplus.

## An independent calculation with the original current

[spinor.py](spinor.py) constructs all four spinor components at each integration point. It evaluates the signed current with the complex plane wave, including the reflected phases, and integrates it twice. The coarser integration uses 195 logarithmic radial intervals, 12 polar nodes and 16 azimuths. The finer one has 440 intervals, 20 polar nodes and 32 shifted azimuths. On the ten sites from $-4$ through $5$ it tests the angular selection rule, all nine links and their phases. In particular, all four calculations of $a$ must give the same printed digits.

## A finite example with both waves and holes

**[Assumed]** [window.py](window.py) sets $N=3$ at the illustrative calibration. It lists the allowed occupations, admits zero through three photons independently in each mode and constructs the matrix in the paper. The transfer calculation uses a fresh initial state for each time. The receiver is absent for the two minima. Results are under `N=3` in the JSON file.

**[Calculated]** The ion, atom and transfer matrices have dimensions 39, 24 and 62 at twice the respective axial angular momenta 0, 1 and 3. The code bounds the other sectors above the trial energy when finding each minimum. It checks the moves against a second construction, diagonalizes the matrices by Jacobi rotations, and compares the evolution with a power series and 40 time doublings. It also reruns the example with the directly integrated links. The two methods must agree on the printed readings within $10^{-12}$. The other residuals and numerical comparisons are available in the same file.

The event $z$ requires the excited receiver, the selected 1s electron and no photons or holes. The inclusive reading sums all configurations with an excited receiver. The code obtains work both from the contact term and by reading total energy after disconnection. Its finite binding comparison is a difference of minima plus the rest energy. A matrix this small can test the physical bookkeeping. It cannot locate an essential spectrum. Agreement between algorithms gives no error bound on enlarging this matrix. In particular a near-unit probability here does not replace the analytic lower bound.

## Scope

[check_paper.py](check_paper.py) reads both table captions, labels, headers, units, row order and cells. It compares the numbers to newly evaluated results at their printed precision. It also reads the two-row event array, the resonant matrix, the stated percentages, the two reference data and selected formulas for the energies, overlap, scales, probability bounds and work. The scalar estimates use [physics.py](physics.py). There are no inputs from a previous numerical run.

For symbolic formulas a separate guard compares the sequence of digits, signs and relations in the mathematical notation of each section with its digest. This detects typographical changes even in equations that have no numerical evaluation. It cannot prove those equations, detect every variable substitution or interpret arbitrary LaTeX macros. The tests deliberately change row order, units, precision, numerical values, signs, inequalities, joint outcomes and a matrix entry. They also exercise invalid numerical inputs and the source manifest.

The paper gives the analytic arguments for filling, stability, the essential threshold relative to the dressed ion, the domain of the generator and the estimates on all other occupations. Its convergence bounds concern the selected chain, fixed inputs and finite observation times. The comparison omits the other occupations. A separate free axial example tests enlargement of the matter space with fixed light frequency. Its obstruction concerns subtraction of the free filled energy and leaves the interacting atom–ion difference open. The programs do not simulate these infinite systems, predict a free-space lifetime or determine how an individual click was powered.

The [MIT license](LICENSE) covers the companion software and its documentation.
