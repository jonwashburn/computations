# Changes made after independent review

The reviewer is automated, the model gpt-6.3-astra. In each round it received the manuscript and the calculation files. It had no tools, no access to anything else and no information about the author. The reports are printed word for word in `round1.md` and the later rounds. Section, theorem and table numbers below are those of version 1.0.

## Round 1

Verdict: accept with narrowed scope. The reviewer derived the main results again and found no wrong number in a table. Three statements in the text were wrong or too broad.

**P0.1, entropy normalization.** The introduction dropped a factor two and the factor 2m². It now gives the whole rule and works it out for two rays. Section 9 prints the complete formula for the gain, equation (42). Section 7.2 says that the area is signed and gives the reviewer's example of an early reversal that costs more.

**P0.2, growth of the count.** The abstract and Section 7.3 now state the two conditions: one spectrum for every delay, and a change with Γ > 0. The increase per doubling is given with its error bound. Section 7.3 says that the difference of two spectra takes both signs, adds the reviewer's fixed-frequency example, which satisfies the energy law without the logarithm, and separates an ideal vacuum overlap from what a real detector registers.

**P0.3, physical scope.** The abstract speaks of light whose energy ends up spread differently over the sky. Γ is defined at first use as a normalized memory strength, with its relation to the metric change. The abstract lists the premises of the return theorem and says that beams of finite width are not excluded. The text after Theorem 13 says that the theorem equates two energies and does not follow individual quanta.

**P1.1, uniqueness.** The abstract and Section 6 state the pairwise form as a premise and give a comparison outside it.

**P1.2, crossing rate.** Section 2 now speaks of relative flux, names the cross section and the common factors that cancel, and cites a standard text.

**P1.3, rates and initial values.** Section 7.1 assumes absolute continuity. (R3) and (R5) define the initial value as the limit of the continuous representative.

**P1.4, the tension history.** Equation (38) gives the source. The proof of Proposition 16 checks its conservation, including the ends of the strip, and its causal flux. Section 8.2 states that (R2) limits the tension to the energy density.

**P1.5, the multipole series.** The proof now uses convergence in the mean with a remainder that is the same for every axis. The frame has a fixed handedness.

**P1.6, tests.** The descriptions say what is tested. New tests integrate the pulses directly, compare the tension signal with its sign, remove the strip, test conservation with a trial function, and use five cone angles. The manuscript program requires exact rounding of plotted points and fixed column counts, and compares ten displayed formulas.

**P1.7, arithmetic.** Added: products taken from the complex pairs for nearly parallel rays, a bound on the error of the series tail, equation (14), limits on the cone angle, an honest upper limit in the frequency integral, and a purely relative tolerance for values in laboratory units.

**P1.8, provenance.** The laboratory and Planck scale sentences carry their label. The laboratory figure is called a lower bound for a model change. The README lists the premises of the return theorem. The gravitational flux law and the vacuum probability have their own references.

**P2.** All points of wording were corrected. Exchange Physics is still named and cited where the ray variables come from.

One result is new. While checking the numbers for a cone of launch axes, the reviewer found a closed form for the price. It is now equation (37), with a proof.

## Round 2

Verdict: accept with narrowed scope. The reviewer had the revised manuscript and the calculation files, but not the first report. The numbered results were derived again and found correct. Three statements in the text or the program were wrong.

**Beams of finite width.** The text said that every beam of finite width has a finite price in the tension family. That holds for an axis spread evenly over a cone. Section 8.3 now gives the exact condition, the convergence of a series, and the reviewer's construction of a launch without beams whose price is infinite.

**Complete return.** The reviewer proved that the premises already decide which launches can return in full: only the uniform one. This is now Theorem 17, with its proof. The abstract, Section 9 and the README follow it. What a launch between beam and uniform can bring back is marked as open.

**The bound on the series tail.** The program merged directions that differed by less than one part in 10¹² and could then report a bound of zero. It now merges directions only when they agree exactly. The tests go down to a turn of p = 2⁻⁴² and compare the exact error with the bound.

**Growth of the count.** Section 7.3 said that the count rises with each doubling. The increment equals a positive term plus a bounded error, and it can be negative for a while. The text gives a condition under which the count always increases and the reviewer's example in which it falls. The program tests the example.

**Smaller points.** Products of complex pairs are now exact, and input that nearly parallel rays make unreliable is refused. The signal is computed without a cutoff near the ray. The formula for the gain and the laboratory bound state that the apparatus leaves no lasting signal of its own. The program compares whole formulas with their prefactors and the full sequence of plotted points, and new deliberate errors test this. The integrability needed for the low-frequency limit is stated. The caption of Table 2 names the term that is added. The reports have their own list of checksums, so the calculations can be repeated without them.

## Round 3

Verdict: accept with narrowed scope. The reviewer had the revised manuscript and the calculation files, but not the earlier reports. The theorems, the constants and the printed numbers were derived again, with no error found. One function of the program was wrong, and several statements needed a sharper scope.

**Very small changes.** The program evaluated the difference of three entropies in ordinary double precision. For a tiny change with exactly equal totals, all three round to the same number and the result was zero. It now works with exact products and adds digits until the difference is settled. When the totals agree only up to rounding and that could matter, it refuses. The reviewer's example, a family of smaller and larger turns in three units, and the refusals are tests.

**The cost of the launch.** The bill in the return theorem starts at the launch. The abstract, Section 8 and Section 9 now say so. Section 8.1 adds what follows if the launch is included: a sudden launch out of silence with a finite bill would have to be uniform. A launch of finite duration is listed as open.

**The reversal.** Section 7.2 marks as a separate assumption that the reversal repeats the signal at the same delay in every direction. It gives the plateau, the area and the coefficient of the logarithm for a reversal at another place.

**Mean number and distinguishability.** The abstract states the growth of the mean number. The chance of finding nothing is given for an ideal coherent record alone, and Section 7.3 says why the mean does not decide it in general.

**The count near twenty pulse lengths.** The spline lost digits there, about 7 × 10⁻¹¹ at a delay of 19. The program now changes to the expansion at two pulse lengths and is compared with 90 digits on both sides. Stored results are compared to 10⁻¹¹ instead of 10⁻⁹. No printed digit changed.

**What the manuscript program shows.** It reports table entries, numbers in sentences, plotted points, formula strings and formula evaluations separately. The cone price is now compared with the multipole series. The README says that the program does not understand TeX.

**Smaller points.** Section 5 states when the first tail term is enough. The proofs of Theorem 8, Proposition 16 and Theorem 17 and the formula behind equation (29) give the missing regularity steps. Section 7.1 writes out the two polarizations and cites the energy loss of a whole burst. Section 7.3 says in what sense the net number comes from frequencies of order 1/s. Section 8.4 speaks of a uniform launch.

## Round 4

Verdict: accept with narrowed scope. The reviewer had the revised manuscript and the calculation files, but not the earlier reports. All theorems were derived again and found correct, and no printed number was questioned. Two promises about the program's arithmetic were false.

**Unequal totals.** The routine that reads four-momenta accepted packets whose totals differ by a part in a billion, and could then return a small negative number. It now requires equal totals to a part in 10¹², adds the effect of any difference to its error estimate, and refuses a result that is not positive. The reviewer's example is a test.

**Very unequal energies.** The routine for complex pairs failed when one ray was weaker than the others by a factor beyond the range of double precision. Logarithms are now taken of exact fractions. The reviewer's example is a test. The README calls the error estimate an estimate, and 400 random changes with damaged totals are compared with a calculation in 60 digits.

**Table 2.** Two zeros in the entropy column came from a shortcut for identical skies. The column now evaluates the three entropies of the printed formula term by term, and a test compares them with ln 2, ln 4 and ln 8 for the split rays.

**The return theorems.** The abstract now says that the energy that escapes must cover all energy radiated after the launch, and that the launch is described by its signal. Section 8.1 and the caption of Figure 3 follow it.

**The mixing parameter.** The abstract calls p the squared modulus of the off-diagonal entries of the mixing matrix. The web page follows it.

**Smaller points.** The count is compared with 90 digits at each of the 74 plotted delays. The multipole series and the quadrature state their range of angles and refuse others. Section 7.3 limits a sentence on the difference of two spectra to delays beyond T. The README describes the coherent state and the coverage of the programs more exactly.

## Round 5

Verdict: accept with narrowed scope. The reviewer had the revised manuscript and the calculation files, but not the earlier reports. All theorems, constants and printed numbers were derived again or compared and found correct. One caption was wrong.

**Figure 3.** After round 4 the caption applied Theorem 13 to the tension history of a single axis. That history has an infinite price and violates (R4), so the theorem does not cover it. The caption and the text now say that the return under tension and the escape along the rays are histories that exclude each other.

**The end of the bill.** Section 8.1 and the abstract now say that the bill runs from the launch to the gathering, and that the cost of ending the signal is not counted. Counting more would strengthen the premise, so the theorems hold for a longer bill too.

**Unequal totals.** The reviewer gave an example in which a tiny difference of the totals is a large energy for the observer who measures the given energies. The estimate used after round 4 missed it. The program now computes the exact difference between the entropy formula and the sky average, which the proof of Theorem 4 supplies, and refuses when it matters. A test compares the formula plus this difference with a calculation in 60 digits.

**Large intermediate numbers.** The routine for complex pairs no longer converts m² to double precision. The reviewer's example is a test.

**Coincident directions.** The signal of a ray seen exactly along itself is now zero by an explicit comparison of the two directions, also for slanted ones.

**The launch.** The abstract, Section 9 and the README say that the launch is described by its signal.

**Smaller points.** Proposition 16 excludes the angle zero from the finite formula. Table 3 gives the direction of the first outgoing ray. The stored values for the web page name their units and the premises behind them.

## Round 6

Verdict: accept with narrowed scope. The reviewer had the revised manuscript and the calculation files, but not the earlier reports. All theorems were derived again and found correct, and the printed tables agree with the stored results. The program failed at extremely short delays.

**Short delays.** For a delay below about a billionth of the pulse the exported energy came out as zero, because two nearly equal numbers were subtracted. The energy now uses the difference taken by hand, 16s²(1 − s), and the count uses an expansion for short delays. Both have a stated range and refuse other delays. A test compares them with exact fractions and with up to 388 digits, down to 10⁻¹⁴⁹ pulse lengths. No printed number changed.

**The same slip elsewhere.** We compared the kernel, the binary entropy and the cone price with long decimal arithmetic. The cone price lost its digits within about a millionth of a degree of 90 degrees. It now uses a form that does not, and a test covers it. The web page uses the same forms.

**The settings of the tables.** The manuscript program accepted a rounded angle or speed in the first column of a table, which would describe another calculation. These must now be printed exactly, and six deliberate changes are tested.

**The stored values for the web page.** Each group now says what it contains. The crossing group gives the incoming rays, the mixing and the energies of the outgoing rays, and explains the sign of its cross term.

**The reversal.** Section 7.2 and the README now say that the reversal must repeat the course of the signal in time, with the sign reversed, and that the same place alone does not ensure this. The web page follows them.

**The energy law at short times.** Section 1 separates the linear signal from the quadratic energy, and says that the law at arbitrarily short times after a point launch is a separate assumption. Section 9 adds that we know of no derivation of it for a launch that a physical source could perform.

**Smaller points.** (R1) defines the event of escape as the moment of release. Section 7.3 marks the coherent state as assumed and excludes the zero change from one sentence. Section 8.3 says where the factor G is left out, and the caption of Table 5 says that the infinite price is not a numerical sum. The README says that the entropy formula generally differs from the sky average when the totals differ. Figures and tables stay with their captions.

## Round 7

Verdict: accept with narrowed scope, with no error found that stops release. The reviewer had the revised manuscript and the calculation files, but not the earlier reports. All theorems were derived again and found correct, and no difference was found between the printed tables and the stored results. The changes below were made after this last review. They correct promises about the program and sharpen wording. No theorem and no printed number changed.

**Answers near the smallest number a computer can hold.** A result there could be rounded by up to half its size. The program now refuses any answer that double precision cannot hold to a part in 10¹². The reviewer's example is a test.

**The cone price.** The README claimed more than the tests showed. It now gives the errors that were observed and the angles at which they were observed. The closed form is compared with 400 digits at 15 angles, and the two second calculations are tested at the ends of their ranges. Half-angles between zero and 10⁻¹⁵⁰ degrees are refused.

**The survivor bound.** The helper now reads the list of beam energies once and refuses energies that are negative or not finite.

**The settings of the tables.** Delays and plotted positions are now compared as exact decimal numbers too.

**The crossing table.** A test compares each row and column with Lemma 1, for unequal energies and for a moving observer.

**The return theorem.** The reviewer stresses again that (R4) at arbitrarily short times is an assumption. The abstract, Section 1, Section 8.1 and Section 9 say so, and that wording stands.

**Wording.** The abstract says that the count grows without bound when the averaged square of the change is not zero. Section 6 says how the average is taken when the totals differ. Section 7.3 gives the condition on the delay for a displaced reversal. Section 7.4 gives the integral behind the constant in equation (29). (R3) says explicitly that the measure is carried to the line of retarded times.
