# The Law on the Web: programs and numbers

When two charges exchange, each of them goes from its last entry `l` to its next entry `n`. An entry is a pair of complex
numbers, and the step weighs `g / <l, n>`, with `<l, n> = l0 n1 - l1 n0` and `g` the strength of the charge. An exchange
`[[a, b], [c, d]]` between two charges then weighs `g1 g2 / (b c)`. Its cost is `J = 2 b c / det`, so its chance is
`4 (g1 g2)^2 / J^2`: twice the cost, four times as rare. Where nobody recorded an entry in the middle, the histories that leave
the same record are added.

What comes out is massless quantum electrodynamics. The amplitudes are the textbook's, and no experiment at this order can tell
the two apart. The paper derives them from rules about a record in which nothing is overwritten. These programs compute the
numbers in the paper. Wherever they can, they do it twice: once from the law, and once with 4 by 4 Dirac matrices. The file with the
Dirac matrices holds no area, no act and no history. Both computations start from the same record: the same entries, totals and
strengths. Both were written for this paper.

## Run it

    python3 reproduce.py --from-scratch /tmp/weblaw

You need Python 3.9 or newer and no packages. The run takes less than a minute. The LaTeX source of the paper has to lie beside this
folder, as `../paper/main.tex` with its `preamble.tex`, `sections/` and `figures/`; `--paper` names another place. If you have only
this folder, add `--without-paper`: everything else runs, and the report says that the manuscript was not compared.

The run copies the programs and the manuscript into the new folder, computes everything there, and compares the result with the
published numbers and with the manuscript. It copies no earlier result. It refuses a folder that already holds something, a package in
which a file was changed or added, and optimized Python (`-O`), which would switch the checks off. It writes into the new folder and
into the system's folder for temporary files, and nowhere else. The last line has to begin with `EVERYTHING PASSED`.

Afterwards the new folder holds

| Path | What is in it |
|---|---|
| `out/TESTS.txt` | every test: first the expected value is written, then the programs are called, then their result is written. A result marked `(arithmetic)` calls no program and only puts together numbers from lines above |
| `out/fixtures.json` | every number, with a tag that says where it comes from |
| `out/tables/` | the tables and the data behind the figures, as CSV files |
| `out/figures/` | plain drawings of the figures |
| `REPORT.txt` | what passed, on which machine |
| `SHA256SUMS` | a checksum for every file in the new folder, the copy of the manuscript that was read among them |

The tests alone, without a new folder, take ten to thirty seconds: `python3 -B -m unittest discover -s tests -p 'test_*.py'`. They look for the
manuscript in `../paper/main.tex` as well. Without it two of them are left out.

Where nothing can be written, start `python3 -B reproduce.py --without-writing`. It computes every number in memory, compares it with the
published one, runs the tests that need no folder, compares the manuscript with the published numbers, and writes nothing. It makes no
tables and no figures. Its last line begins with `PASSED WITHOUT WRITING`.

## What is compared

| Question | Law | Second computation | Result |
|---|---|---|---|
| One exchange, 600 random events, own phases included | product of two acts and the factor in front | one photon between two Dirac currents | relative difference below 1e-11 |
| Two polarized electrons, 100 random angles | difference of two readings | Dirac matrices, both hands | relative difference below 1e-11 |
| Light of one hand, 240 events with up to three quanta left standing | short formula, and the sum over histories | all Feynman diagrams | relative difference below 1e-9 |
| 500 random webs in exact complex fractions, 132 of them with a loop | sum over 18,306 histories | all Feynman diagrams | equal, all 500 |
| 1,000 random webs with real momenta on record, 404 of them with a loop, 188,253 histories. In 933 webs the diagrams add to more than 1e-9 | sum over histories | all Feynman diagrams | relative difference below 1e-9 |
| In the other 67 the diagrams cancel | exactly 0 in all 67: no history has a weight | all Feynman diagrams | size of the difference below 1e-12 |

- **What is real and what is complex.** The entries on record belong to light-like real momenta that add up. A total that goes round a
  loop is any 2 by 2 matrix. In 212 of the 404 webs with a loop it is complex. The numbers compared are complex as well, and the relative
  difference is `|D - H| / |D|` of the complex numbers themselves, so a wrong phase counts like a wrong size.
- **The 67 webs.** In each of them one account meets two or three quanta and no partner, and all quanta are read on the same side of the
  books. In the textbook's words all light has one hand when every quantum is counted as going out. The single diagrams do not vanish
  there: the largest one in each web is at least 0.012. They cancel. A relative difference has no meaning for them, so the size of the
  difference is compared. The exact zero of the law comes from a rule: where a quantum acts, one of two areas is zero, and in rounded
  numbers `quantum_act` takes the smaller one for it. In the 500 webs of exact fractions it is zero exactly, and nothing is decided.
- **What was fixed before.** The diagrams are the sum over histories with `g = sqrt(2)` times the coupling, and a quantum in debt brings a
  factor of -1, which is the sign of its side. For one exchange, with plain spinors for every particle, the sign is +1 for a turn and
  -1 for a boost and a trade. No phase was adjusted afterwards.
- **Wrong rules.** Four were tried on the same 933 webs: no factor in front, that factor taken as a size, the finished entry beside a
  posting that passes, and the other sign for a strength in debt. A rule counts as agreeing on a web when its relative difference is below
  1e-6. They agree on 142, 142, 162 and 520 webs, the law on all of them. 142 webs hold no exchange, and there the first two change
  nothing. The limit does not matter: where a wrong rule agrees it does so below 1e-9, and where it fails it misses by 0.0027 or more.

`out/tables/random_webs_each.csv` holds all 1,000 webs with every digit: loops, histories, both complex numbers, and the two differences.
The figure of the random webs is drawn from this file and from nothing else.

The displayed formulas of the paper are tried one after another on random numbers, in exact fractions where they are algebraic. Each
test in `tests/test_formulas.py` names the labels of the formulas it checks and writes them as the paper prints them, without the
functions of the calculator.

Some expected values were found before by a separate program that is not in this folder. They stand in `build_fixtures.py`, and
`TESTS.txt` marks them with `[other program]`. This run computes each of them anew.

## Where a number comes from

Every number in `fixtures.json` and every row of every table has one of four tags.

- **[Calculated]**: computed here from the formulas in the paper.
- **[Model input]**: taken from the source named beside it, or a setting such as a seed or a limit. The inputs from outside are the
  fine-structure constant (CODATA 2022), the masses of the three charged leptons and `(hbar c)^2` (Particle Data Group), two beam
  polarizations (arXiv:1610.06083, table 3), and the measured growth of the coupling (arXiv:hep-ex/0505072). Three more results are
  quoted in the paper: pairs that become two quanta (arXiv:hep-ex/0612034), and the asymmetry of muon pairs (Phys. Lett. B 108, 140)
  and of left-handed and right-handed electrons (arXiv:hep-ex/0504049). Nothing is computed from them, except how many errors the first
  one lies from 1.
- **[Estimated]**: a judgment about size. No number here has this tag.
- **[Assumed]**: put in and not derived. Seven statements have it, all for the second order. They are listed below.

The square of the strength, `g^2`, and with it the textbook's `alpha`, grows by the fraction `alpha / (3 pi)` for each electron and
unit of `ln Q^2`. This does not follow from the paper's premises P1 to P9 alone. Seven more statements go in, S1 to S7:

- **S1:** an account may be its own partner, at another place in its book; giving out and taking back is one exchange, counted once;
- **S2:** a book may close on itself; one of its entries is any standing entry, counted evenly per unit, one half in credit and one
  half in debt; the others are middles; a closed book brings a minus sign;
- **S3:** histories are added at equal totals first, and then over the totals that go round;
- **S4:** where the other entry of a closed book could stand as well, a turn or a boost takes the principal value, and a trade reads
  the determinant from above;
- **S5:** what an account gives out and takes back before it meets anybody, or after it has met everybody, belongs to its entry and
  is not added; nor is a closed book that touches nothing on record;
- **S6:** large totals are cut in a way that singles out no frame; the energy of an entry in a closed book is read in the frame of
  the exchange beside it, in the same way for exchanges of every size; small crossings are cut off by a small squared energy;
- **S7:** what is left over as a constant goes into the strengths, which are read at one total; for turns and boosts it is another
  constant than for trades; a term that would be a pole of second order at `det P = 0` is left out.

The paper finds the same growth a second time, from a total chance of one, with other assumptions.

S1 to S7 fix the logarithm and not the constant beside it. Per squared strength `-5 pi^2 / 9` is left over beside a turn or a boost, and
0 beside a trade. For one electron the gap between the two is 0.0013. One strength cannot take up both. In the textbook one function
serves all three kinds, and there is one constant.

## How far a conclusion can be pushed

- **The square.** At a right angle two electrons of the same hand exchange at cost 1, two of opposite hands at cost 2. So the asymmetry
  of polarized electrons measures how much rarer the double cost is. Two instruments on one beam give the ratio 3.75 +/- 0.18; the law
  says 4. If the chance went as `1/|J|^p`, the same data would give `p = 1.91 +/- 0.07`.
- **The factor in front.** Without it the size of the asymmetry would be 1/3 and not 7/9. The two instruments give 0.765 +/- 0.010. One
  of them would have to be wrong by a factor of 2.3 to allow 1/3. A shift of 1.7 percent brings the value to 7/9.
- **What these two rest on.** No laboratory printed the ratio or the 0.765. They are worked out here from two printed polarizations of one
  beam, and they check that the numbers fit together. They are no direct measurement of the law. One instrument uses light, and it is taken
  to be right. The other uses electrons, and its polarization was worked out with the textbook's 7/9, averaged over the angles it accepts;
  that average is taken over as it is. The two errors are taken as independent. The sign of the asymmetry is put in and not measured.
- **One half, and the minus sign.** With three leptons and their masses `alpha` grows by 0.0020 between 1.81 and 6.07 GeV^2, as a
  fraction of its size. Strongly interacting matter adds 0.0026, known from other measurements. The measured change is 0.0044 +/-
  0.0008. A lepton share twice as large would miss it by 2.8 errors, one with the other sign by 4.9. The experiment gives the change of
  `Delta alpha`, which to first order is this fraction.

## What the programs do not show

- That the law follows from its premises. The proofs are in the paper. The programs test what follows from the law, and they show what
  goes wrong when a premise is dropped.
- That the premises are true. The law and the textbook give the same amplitudes, so their agreement is no evidence for one of them
  against the other.
- An error in the record itself. Both computations start from the same entries and totals. A fault in how these are drawn would reach
  both.
- What a middle weighs, and which histories are to be added. On the first road of the paper both are put in: one over the determinant
  of the total, with its sign, and one middle at a time. With sizes in place of signs the smallest loop would add to -17/96 and not to
  3/32. For an account that meets three partners there are in general four histories with two passing postings. Two of them give the
  whole answer, and so do the other two. All four together give twice the answer.
- The sum over the totals that go round a loop. Webs with a loop are compared at fixed values of these totals. The number 3/32 and the
  144 histories belong to two worked records with such values. The loops of the random webs run between accounts. None of them is a book
  that closes on itself.
- The rest of the second order. The numbers here are those of a pair that comes and goes beside one exchange. The formulas for an account
  that takes back what it gave out are only tried on random numbers, and the part with two quanta in the middle is not treated.
- Masses, the Z boson, the weak and the strong force, bound states. The lepton share above uses the textbook's formula with the
  known masses, because the law has no mass.
- Gravity. A quantum that counts four times per unit gives one exchange the shape `s^2 / t` and its strength the unit one over an
  energy. Where little crosses, this is how the textbook's gravity weighs two massless charges. Elsewhere it is not. One graviton
  between two Dirac lines gives `1 + 3J/8` times as much: at a right angle 5/8 for equal hands and 7/4 for opposite hands. Nothing
  more is computed.
- The laboratory data themselves. They are quoted from the papers named, and nobody has analysed them again here.
- Some numbers in the paper. `check_paper.py` compares every number that has a key, and every cell of the tables with computed numbers.
  It leaves alone: whole numbers below 100 and fractions with both parts up to 12 that stand without a key, which are the coefficients in
  formulas, years, whole angles, tables that hold only words, and what is lettered in a figure. The figures are drawn from the same
  `fixtures.json`. `paper_map.json` has a list for larger numbers without a key, each with its reason. It is empty. The last line of the
  program says how many tables it compared and how many it did not.

## The files

| File | What it does |
|---|---|
| `weblaw_engine.py` | the law: areas, acts, exchanges, webs, histories, light, strengths |
| `dirac_reference.py` | the textbook: Dirac matrices, propagators, all diagrams of a web |
| `web_check.py` | random events and random webs, and the comparison of the two |
| `build_fixtures.py` | all tests, and the file of numbers |
| `make_tables.py`, `make_figures.py` | CSV files and plain drawings |
| `check_paper.py`, `paper_map.json` | reads the LaTeX source and compares the printed numbers with the computed ones: sign, rounding, inequality, table cell |
| `tests/test_formulas.py` | the displayed formulas of the paper, on random numbers |
| `tests/` | the other tests damage the manuscript, the programs, the numbers and the run on purpose, and ask that every damage is noticed |
| `reproduce.py` | runs all of it in a new folder |
| `published/` | the numbers that paper, page and film use |
| `SHA256SUMS`, `.gitattributes` | a checksum for every file of this folder, not for the paper, and one line that stops git from changing line ends, so that the sums fit on every system |

In the manuscript a computed number is written `\val{key}{printed text}`, where the key is a path into `fixtures.json`. A decimal, a
power of ten, a whole number of three digits or a fraction with a part above 12 that has no key is reported as a defect, and so is a
table in which a heading, a word or a key has changed.

MIT License, see `LICENSE`.
