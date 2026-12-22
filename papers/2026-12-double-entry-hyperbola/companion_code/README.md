# The Double-Entry Hyperbola: programs and numbers

One exchange is entered twice. You call its ratio `z`, the other side calls it `1/z`. Two numbers come out of the ratio:

    J = (z - 1)^2 / (2 z)              the cost, the same on both sides
    W = (z - 1) (z + 1) / (2 z)        the skew, with the opposite sign on the other side

They satisfy `(1 + J)^2 - W^2 = 1`, and together they give the ratio back: `1 + J + W = z`. Give two and get one, and the cost is 1/4 for
both of you. Your skew is 3/4, and the other side's is -3/4.

The paper lets `z` be complex and reads the pair in four places: the collision of gluons and of gravitons, a clock at rest near a mass,
the energy of a moving body, and a process beside its reverse. The ingredients are standard, and every number agrees with general
relativity and with the tree-level amplitudes. These programs compute the numbers in the paper. Wherever they can, they do it twice:
once from `J` and `W`, and once by a route that does not use them.

## Run it

    python3 -m venv /tmp/python_for_it
    /tmp/python_for_it/bin/pip install -r requirements.txt
    /tmp/python_for_it/bin/python reproduce.py --from-scratch /tmp/double_entry

You need Python 3.9 or newer and one package, `mpmath`, which computes with fifty digits. The first two lines put it in a folder of its
own. If your Python has it already, the third line is enough, with `python3`. The run takes about half a minute on a laptop. It was tried
on macOS and on Linux, and both gave the same numbers byte for byte.
The LaTeX source of the paper has to lie beside this folder, as `../paper/main.tex`; `--paper` names another place. If you have only
this folder, add `--without-paper`: everything else runs, and the report says that the manuscript was not compared.

The run copies the programs and the manuscript into the new folder, computes every number there twice, and compares the result with the
published numbers and with the manuscript. It copies no earlier result. It refuses a folder that already holds something, a package in
which a file was changed or added, and optimized Python (`-O`), which would switch the checks off. The last line has to begin with
`EVERYTHING PASSED`.

Afterwards the new folder holds

| Path | What is in it |
|---|---|
| `out/TESTS.txt` | every test, with the expected value written to the file before the test was run |
| `out/fixtures.json` | every number, with a tag that says where it comes from |
| `out/tables/` | the tables and the data behind the figures, as CSV files |
| `out/figures/` | plain drawings of the figures |
| `REPORT.txt` | what passed, on which machine |

## What is compared

| Statement | How it was tested | Cases | Result |
|---|---|---|---|
| `(1 + J)^2 - W^2 = 1`, and on the other side `J` is the same and `W` has the other sign | random complex fractions, nothing rounded | 500 | no exception |
| A real cost needs `z > 0`, `z < 0` or `abs(z) = 1` | a grid of sizes and angles, with fifty digits; a cost counts as real when its imaginary part is below 1e-45 | 625 | no exception |
| When `J` goes once round both ends of the segment from -2 to 0, `J` and `W` return and `dJ/W` adds up to `2 pi i` or `-2 pi i`, by direction and side. Once round one end, `W` changes sign | the square root followed step by step along the path | 6 | misses below 1e-14 |
| The cost of two exchanges in a row, and the sum of two such costs at opposite angles | the product of two matrices of random complex fractions, nothing rounded | 300 | no exception |
| The turn that three boosts leave when they end at rest | the product of the matrices, the angles of the triangle, and its area added up | 10 | misses below 1e-14 |
| Two gluons of equal helicity: the amplitude has the size `2/abs(J)` in one order of colors and `2/abs(J + 2)` in another | spinor products built from the momenta | 18 | misses below 1e-14 |
| Two gravitons of equal helicity: the amplitude has the size `4 kappa^2 abs(s) / abs(W)^2` | spinor products, by two formulas from the literature | 18 | misses below 1e-14 |
| The field in which a clock at rest at the distance `(2 + J) GM/c^2` runs at the rate `J/W` solves Einstein's equations for empty space | the whole curvature, worked out from the metric in fractions | 24 | no exception |
| The mean cost equals the mean skew, and the mean entropy produced lies between 0 and twice the mean cost | random pairs of distributions: the equation in fractions, the two limits on the entropy with fifty digits and a slack of 1e-40 | 2,000 | no exception |

The limits stand in the programs, and a run does not change them.

The displayed formulas and the theorems of the paper are tried one after another in `tests/test_formulas.py`, in fractions where they
are algebraic. Each test names the labels of the formulas it checks and writes them as the paper prints them, without the functions of
the engine. The statement on quantum states is tried on random density matrices with two to four levels, once by the integral that the
paper prints and once by eigenvalues.

The same file works out the [Calculated] numbers a second time, and every row of the tables in `fixtures.json`, whether the paper prints
them or not. It has its own formulas for this and calls no function of the engine. For the Sun it takes the textbook's first-order
formulas, which agree with the integrals to two parts in a hundred thousand. Two kinds of number are not worked out again: counts of
cases, which have to fit the rest of the file, with none that failed; and the misses that rounding leaves, each of which has to lie below
the limit beside it.

The paper reads the angle between two exchanges off their two matrices. The programs give each exchange a phase of its own, and they
write a turn as the rotation of a spinor, whose phase is a quarter turn ahead of the paper's. For two boosts or two turns this changes
nothing. For a boost and then a turn, `loop_deg` in `fixtures.json` is a quarter turn behind the angle in the paper, and for a turn and
then a boost a quarter turn ahead. The tests check both.

## Where a number comes from

Every number in `fixtures.json` and in the tables has one of four tags.

- **[Calculated]**: computed here from the formulas in the paper. Many simple fractions were worked out by hand first and typed into
  `build_fixtures.py`, and the file holds them as they were typed. The run fails if the programs compute anything else.
- **[Model input]**: a setting, such as a ratio, a seed or a limit, or a value taken from the source named beside it. From outside come
  the Sun's `GM` and its radius, the distance of Mars and the orbit of Mercury, five measurements near the Sun with their errors,
  and the fine-structure constant, which occurs in one example.
- **[Estimated]**: a judgment about size. No number here has this tag.
- **[Assumed]**: put in and not derived. No number here has this tag. The paper gives it to one premise: that the actual state on a
  horizon and the vacuum are described by a common finite set of records, with probabilities `P` and `Q`, and that the excess entropy
  is `D(P||Q)`.

The paper starts from known physics. This is what goes in:

| Subject | What goes in |
|---|---|
| the three lines, the loops, the Schwarzian derivative of the cost | the number `z`, nothing else |
| two exchanges in a row | an exchange is a linear map between two amplitudes whose units are free |
| collisions, boosts, moving bodies | special relativity |
| gluons and gravitons | the tree-level amplitudes of gluons, and the relation of Kawai, Lewellen and Tye with `kappa^2 = 8 pi G` |
| clocks near a mass | Schwarzschild's solution |
| processes and their reverse, quantum states | the definitions of entropy production and of relative entropy |

## How far a conclusion can be pushed

Wrong rules were put in on purpose. How far they miss shows what the tests can tell apart.

- **There and straight back.** Give two for one, then one for two. Together that is an even exchange, and the law gives it the cost 0.
  Average over the angle between the two exchanges, as a rule for costs alone has to, and the answer is 9/16. Read the skew off the
  cost, so that it is never negative, and the answer is 9/8. Keep only one of the two entries, and it is -9/16.
- **Gravitons.** At 60 degrees the square of one order of colors misses the size of the graviton amplitude by 200 percent, and one order
  alone misses it by 25 percent. The product of the two orders agrees at all 18 points.
- **The Sun.** Light that passes its edge is bent by 1.7512 arcseconds. The measured value lies 0.67 of its error away. If clocks slowed
  down and space stayed flat, the bending would be 0.8756 arcseconds, 8,333 errors away. If clocks and rulers changed alike, as in
  Nordström's scalar theory, light would not be bent at all. If the field did not act on itself, the bending would still be right, but
  Mercury's orbit would turn by 57.31 arcseconds in a century, and 42.98 are measured. These tests confirm Schwarzschild's geometry,
  which goes in. They cannot tell the pair from general relativity, because both give the same numbers.
- **Entropy.** The mean entropy produced is at most twice the mean cost, and no smaller factor will do: when one record of two has the
  probability 1/1000 in the reversed process and never occurs in the process itself, the factor is 1.9990. Close to equilibrium the
  factor tends to one: in an example in which no ratio `p/q` is farther from one than 3/1000, it is 0.99933.

## What the programs do not show

- That gravity attracts, and how strongly. `G` goes in. Multiply it by any positive number, and every identity stays true.
- The value of the fine-structure constant. It is quoted, and nothing here fixes it.
- What gravity does at short distances. The amplitude is the first term of an expansion, for four particles, and its size is compared,
  not its phase.
- Bodies that spin, and clocks that move. The rate `J/W` belongs to a clock at rest outside a body that does not spin.
- That general relativity and the amplitudes are right. They go in. Agreement with them is no evidence for the pair against the
  textbook.
- The proofs. They are in the paper. The programs try the statements on numbers and check the algebra with letters.
- The measured values. They are quoted from the papers named in `fixtures.json`, and nobody has analyzed them again here.
- The reading for horizons. It is [Assumed], and no program tests it.
- The radar echo to second order. Its path is taken as straight, as the paper says.
- That every word of the paper is right. `check_paper.py` compares the numbers that have a key, the tables, the displayed formulas and
  the formulas inside theorems. It does not compare the words of the theorems, short formulas in running text, or what is lettered in
  the drawings.
- The six figures of the paper. A script of their own draws them, `paper/figures/make_figures.py`, from the same file of numbers. The run
  does not draw them again.

## The files

| File | What it does |
|---|---|
| `yinyang_engine.py` | cost and skew, the three lines, laps, two exchanges in a row, amplitudes, clocks, moving bodies, probabilities |
| `exact_algebra.py` | complex fractions, and formulas with letters |
| `build_fixtures.py` | all tests, and the file of numbers |
| `make_tables.py`, `make_figures.py` | CSV files and plain drawings |
| `check_paper.py`, `paper_map.json` | reads the LaTeX source and compares it with the computed numbers and with a list of its tables and formulas, as described below |
| `tests/test_formulas.py` | the formulas and theorems of the paper on random numbers, and every calculated number a second time |
| `tests/` | the other tests damage the manuscript, the programs, the numbers and the run on purpose, and ask that every damage is noticed. Each file here also runs by itself and takes the manuscript beside this folder |
| `reproduce.py` | runs all of it in a new folder |
| `published/` | the numbers that paper, page and film use |
| `SHA256SUMS`, `.gitattributes` | a checksum for every file, and one line that stops git from changing line ends, so that the sums fit on every system |

In the manuscript a computed number is written `\val{key}{printed text}`, where the key is a path into `fixtures.json`. `check_paper.py`
compares each of them with the computed one: value, sign, rounding and inequality. It reports a decimal, a power of ten, a whole number of
three or more digits and a fraction with a number above twelve when they stand in the text without a key; years and whole angles are
excepted. Smaller whole numbers and fractions without a key are not compared with anything.

The tables, the displayed formulas and the formulas inside theorems are compared, sign for sign, with the list in `paper_map.json`. That
notices any change. It does not show that a formula is true. For that the formulas stand a second time in `tests/test_formulas.py`, typed
as programs, each beside the label it has in the paper.

MIT License, see `LICENSE`.
