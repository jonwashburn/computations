# Referee reports and what they changed

The files `round1.md` to `round6.md` are the complete reports, unedited.
Each referee is an AI model, GPT-6.3 Astra, run in isolation. It received only
the text of the paper, the calculation code and its outputs, together with one
general review form. It had no tools, no web access and no sight of the other
reports. It knew the author only from the name on the paper. The connection
dropped and resumed several times during rounds 1 and 2. Both reports arrived
complete.

## Round 1

Verdict: accept with narrowed scope. The referee found no error in any numbered
theorem. The five defects marked P0 concerned the calculation code, the wording
of its log and one sentence of Section 10.

| Finding | Change |
| --- | --- |
| P0. The code called a lower bound on the pulse count the minimum. | Correct. The function is now `pulse_floor` and every label says lower bound. A tighter bound on the last pulse is included. At D = 1/8, u = 1/16 the bounds are 411 and 434, and the paper's sequence uses 907. Theorem 13 is about the leading order and is unchanged. |
| P0. The stray light calculator compared neighboring histories only, which can overstate the limit for a general family. | Correct. It now examines every ordered pair. A family where neighbors give 11/24 and the true limit is 17/48 is included as a test. The limits printed for the paper's families did not change. |
| P0. The pulse solver could step across the energy cutoff at large intensity. | Correct. The step is now halved until no trial point is near the cutoff. The result is compared with two sided sums up to intensity 1,000,000. The value 3.37428 is unchanged. |
| P0. Section 10 said that energy conservation fixes the thresholds. | Correct. The section now names the two properties that fix them together, exact payment by each store for its own pair and full gain exactly when the store ends at or above the usable zero, and asks for both to be verified first. |
| P0. The log said answers were correct at an endpoint where the code verifies a failure. | Correct. The log now says that just past the computed limit an answer is wrong. |
| P1. Underflow in the long test for very small deficits. | The functions raise an error outside their range. The README states the range. |
| P1. Descriptions of coverage went further than the tests. | The README, the log, the paper's Calculations section and `check_paper.py` now state what is compared. The plotted error curves are compared as well. |
| P1. The package given to the referee lacked the runner, the fixtures and separate logs. | Round 2 received them. `outputs/PLANTED_ERRORS.txt` and `outputs/SOLVER_TESTS.txt` are written by `reproduce.py` and compared. |
| P1. Some functions accepted letters or balances outside their definition. | Unknown letters and inadmissible starting balances are refused, with tests. |
| P1. The abstract omitted the restrictions on precision and contrast. | Added: worst case, a fixed range of costs, a floor on the ideal output, a given drive. |
| P1. One label covered both evaluated numbers and values from proved bounds. | A third label, [Model input / derived bound], is defined and used. |
| P1. The probability under a uniform supply error needed a qualification. | The paper says that it refers to the combined request, not to runs conditioned on a completed first history. |
| P2. Planted errors were counted without a reason. | Each line of the log names the calculation that failed or the exception raised. |
| P2. Presentation. | Wording narrowed. The paper also compiles without the style file. |

Before round 2 the scope of the ordering theorem was made explicit as well. It
covers sequences of p, q and r with dark outer ports and room in the left store.
Section 3 gives a counterexample for each condition that is dropped. The paper
also states how much light at the outer ports the plain histories survive, how
accurate the phase slope must be, and that other physical models with separate
finite supplies would pass the same test.

## Round 2

Verdict: accept with narrowed scope. The referee again found no error in the
theorems, including the optimal contrast proof. All five P0 findings concern
the calculation code.

| Finding | Change |
| --- | --- |
| P0. The long test lost its small energy reserve in floating point, so a word could cost more than its supply. | Correct, including the example at M = 256. `model/counts.py` now builds the spending plan in exact fractions with the reserve rounded up, then adds up the bill letter by letter and compares it with the supply. The example is a test. Every cut at n = 2 and 3 is tested as well. |
| P0. Large lower bounds on the pulse count could be off by a few units. | Correct. Counts now come from enclosures with outward rounding and are returned only when the enclosure contains a single integer. The referee's example gives 2^60 - 3 exactly. |
| P0. The largest stored count had wrong trailing digits. | Correct. It is now 3,103,857,050,182,813,752,539, with every digit certified. The counts 411, 434 and 907 did not change. |
| P0. Plain integers for the signals led to floating point balances. | Correct. Inputs are converted to exact fractions, with tests at a deficit of 2^-60. |
| P0. The log said 41 solver inputs. The number was 37. | Correct. The log now prints a counter. |
| P1. The documented command could fail its own scan for unlisted files. | Correct. The scan covers the package's own folders. The command is tested as documented. |
| P1. The two sided sums were called rigorous. | They are now described as a double precision comparison. |
| P1. Integer outputs were compared with a tolerance. | Integers and fractions must now agree exactly. |
| P1. The abstract omitted restrictions on the visible contrast. | It now names the two inner output intensities, a single fixed sequence of the three exchanges, the floor and a small supply gap. |
| P1. Coverage was narrower than some descriptions. | The README has a table of what is exhaustive, sampled, enclosed, run in floating point or compared as text. All 256 answers are now checked next to the quoted gain errors. |
| P2. The mixer was called necessary after Theorem 1. | The paper says that a further calibration is needed and that the mixer supplies one. |
| P2. Labels and locations. | The label in Appendix G.1 marks the coefficients only. Two locations in the log were corrected. |
| P2. The word projection. | Replaced by inner product. |

## Round 3

Verdict: accept with narrowed scope, with every numbered result confirmed under
its stated hypotheses. The single P0 concerned the description of one function.

| Finding | Change |
| --- | --- |
| P0. The description of `ceiling` called the infinite sum of the bounds in Eq. 42 the largest loss any test can reach. It is an upper bound, and at D = 1/8, u = 1/4 no test loses more than half of it. | Correct. The description, the log and the README now say upper bound, and the example is a test. The paper stated the bound correctly and is unchanged. |
| P1. The certified counts treated any unfamiliar response as the flat one. | Correct. The two responses in the package are accepted and every other one is refused, with tests. |
| P1. The abstract did not say which inner product gives the work. | It now names the returned positions and the derivative of the returned conjugate quadratures. |
| P1. The double precision drive cannot show a very small shortage. | Correct. The README and the code say so and direct the reader to the exact run. A supply of 2.999 against a bill of 3 is a test. |
| P1. The slope accuracy in Section 9 assumed a perfect detector. | Correct. The section now gives the allowance at any detector error, and says that the slope error shares it with every other phase error. |
| P1. The capped quadratic response has a corner at its cap. | Appendix E now asks for a continuous derivative near zero only, which is all the proof uses. |
| P1. Three checks proved less than their descriptions said. | The integer test uses bounds on both sides. The seven optima are checked again from the definition in separate 50 digit arithmetic. The log of planted errors counts failed calculations and exceptions separately. |
| P2. A rounded percentage, the factor of four between Y and X, a sampled test called exhaustive, a value entered by hand, a missing label on the bound 7/2, and the first lines of the README. | All corrected. |

## Round 4

Verdict: accept with narrowed scope. No invalid proof among the numbered
results. The single P0 again concerned the certified counts in the code.

| Finding | Change |
| --- | --- |
| P0. A subclass of the quadratic response could be passed to the certified counts with a different formula inside, and would receive wrong bounds. | Correct. The counts no longer accept a function. The response is chosen by a number, kappa, or is the smooth one of Eq. 9. The referee's example is a test, with its two totals 1/15 and 2/15 and its two counts 174 and 85. |
| P1. The response at a fixed deficit was described as the loss of a pulse. | Correct. The README and the code say that the loss of a pulse lies between the responses at its first and last deficits. |
| P1. The abstract omitted a condition on the 1/M precision result. | It now says that the later answers depend only on the supply left at that pair, and that all M histories are to be told apart. |
| P1. Some descriptions of coverage were too general. | The finite long tests now check the output at C alone as well as the product. Every entry that uses the quadratic response for Theorem 17 says so. `check_paper.py` and the README separate computed numbers from formulas that are only compared as text. |
| P1. The stray light helper said which store runs out. | It now says that no such pair completes, because the right store cannot pay the ideal bill, and that the left store can stop the run earlier. |
| P2. Wording near zero, the price sentence in Section 2, the interval in Section 7, a label in Section 9, and an inverse written without its exponents. | All corrected. |

## Round 5

Verdict: accept with narrowed scope. The report contains no P0 finding. It
confirms the numbered results under their stated hypotheses and rates the
calculations as a base to build on.

The changes below were made after this report, and round 6 read them. They
narrow wording, add tests or make the code refuse more. No theorem, proof or
computed value changed. `results.json` and `fixtures.json` are byte for byte
the files this referee read. The three text logs changed with the tests.

| Finding | Change |
| --- | --- |
| P1. The abstract left out that the test sequence must run in full at the higher supply. | Added in the abstract and in Section 9. Appendix E already stated it. |
| P1. The Calculations section described the coverage for Theorems 8 and 12 too broadly. | It now says what is run on every history and what is sampled, and at which depths. |
| P1. `long_test` could return a word outside the range where the proof gives the contrast. | It now enforces the remaining conditions of Appendix E.3, with a final floor of at most 1, and refuses other inputs. The referee's example is a test, and 100 random accepted words are run in full. |
| P1. A planted error called one repetition too few removed half of them. | It now removes one. A new calculation compares the number of repetitions with the inequality that defines it and detects the change. |
| P1. The comparison of stored outputs could accept an infinite value. | Values that are not finite are refused, with tests. |
| P2. A label on one calculated number, a comparison described as exact that holds at the printed precision, and two field names in the fixtures. | The label is added, the comparison is described correctly, and the fields are explained in the code. |

## Round 6

Verdict: accept, with the calculations rated as a base to build on. The report
contains no P0 finding and no error in a theorem. The paper, the code and the
stored outputs in this release are the ones this referee read. Nothing in them
was changed afterward, so the points below are open.

| Finding | Status |
| --- | --- |
| P1. The proposed experiment needs a bound on how strongly the fourth output responds to a small remaining difference between the returned signals. | Open. The theorem compares equal signals. A laboratory test must also show that the observed separation exceeds the calibrated response times the largest possible difference, plus twice the reading error. |
| P1. The floating point pulse solver may stop advancing at very large intensities, such as 2^60 and 2^57. | Open. The referee found this by reading the code and did not run it. The solver is tested up to intensity 1,000,000, and every number in the paper lies inside that range. |
| P1. The long comparison with outer light is run with the quadratic response, not with the flat response of Theorem 17. | Open. The README says so. The theorem rests on its proof in Appendix H. |
| P1. The phase decoder has no numerical margin at its threshold. | Open. It is tested with errors a relative 10^-9 inside the limit. Closer than that, rounding can decide the digit. |
| P2. The pulse counts in `fixtures.json` under `count_law` are rounded to six figures for plotting. | Open. The certified integers are in `results.json`. |
| P2. The fourth row of Table 1 is computed but not run letter by letter, the extrema of the example in Appendix A are entered and not derived, and long words in the random supply test are priced without being run. | Open. |
| P2. Four sentences need a qualifier. The README's opening sentence about the stores holds for the seed used here. In Section 3, "only q" and "only p" refer to the two active letters. The proof of Theorem 6 speaks of two possibilities, and at n = 0 there is one. In Section 10, "both q gains after X" means the two q pulses in Xq. | Open. |
| P2. The letter validator accepts input that is not an ordinary string. | Open. Every use in the package passes strings. |
