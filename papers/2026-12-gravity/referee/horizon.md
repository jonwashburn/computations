# Referee report: Counting Horizon States and Measuring Gravity

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE

Engineering Utility Verdict: N/A (pure theory)

I found no release-blocking defect (P0), and no blocking objection remains against the supplied text. Its theorem, both propositions, both tables and its figure are correct under their stated hypotheses. I narrow the acceptance for two reasons:

- **Coverage.** The supplied manuscript begins mid-sentence, just before the definition of J. The title block, abstract, introduction, conventions and `area-scales` figure were missing, so this verdict does not cover them.
- **Verification claims.** The README and the "[Calculated]" label credit the code with more checking than it performs (P1-1, P1-2). This weakens the evidence offered for some results, not the results themselves.

The reviewer is Claude, an AI model, working from the supplied text alone. No code was run. Numerical checks described as mine were done by direct arithmetic.

## 2. What is established

A slot has outcome probabilities t and 1 − t, with x = √(t/(1−t)), J(x) = (x + 1/x)/2 − 1 and equal-weight log loss w(t). For m slots of area a, A = ma, B = m ln 2 and D = Σ ln(1 + p_i), where p_i = J(x_i).

| Result | Hypotheses | Finding |
|---|---|---|
| w(t) = ln 2 + ln(1 + J(x)) | 0 < t < 1 | Exact identity |
| `thm:scale`: every p_i = 0 and a = 4G ln 2 | A = 4G(B + D) and A/(4G) ≤ B, with the same slots, cut and G | Proved, conditional on both physical premises |
| One free scale remains in (a, G) at fixed μ | Same as above | Proved |
| `prop:thermal`: 4GD and 4G N_δ ln cosh δ are at most ε_w + ε_c | The two one-sided bounds, nonnegative tolerances | Proved and sharp |
| Heat proposition: the data fix (ρ, P) up to one constant shift | Known positive volumes, homogeneous region, stated balance | Proved |

These results do not show that the area response holds in nature, that a horizon supplies the slots, or that a fundamental area exists. The manuscript labels the necessary identifications as inputs, and I found none presented as derived.

## 3. Derivations and counterexamples

### Binary cost (`eq:J`, `eq:cost`)

Since x + 1/x = 1/√(t(1−t)), we have 1 + J = 1/(2√(t(1−t))), and the logarithm gives w. The excess w − ln 2 is the relative entropy of the fair law with respect to the actual law, in the stated order.

For t = (2−√3)/4, x² = (2−√3)/(2+√3) = (2−√3)², so J = 1 and w = 2 ln 2. The other two rows also check. A rotation has unit singular values for every t, so the manuscript is right that unitarity does not select this cost.

### Scale theorem (`thm:scale`)

The requirements give B + D ≤ B, while D ≥ 0. Hence D = 0, every p_i = 0 and a = 4G ln 2. The converse is immediate. Only the direction A ≥ 4G(B + D) of the area response is needed.

The argument is not circular, but nearly all its content sits in the premises. The chosen cost is never below m ln 2, and the capacity premise caps it at m ln 2. This limits what the theorem can be taken to show:

- Any per-slot cost with a unique minimum of ln 2 at t = 1/2 yields the same theorem, so it does not test the form of J.
- If area tracked the ordinary entropy instead, Σ H(t_i) ≤ B would hold for every bias and nothing would be excluded.

The hypotheses cannot be dropped:

- **No capacity premise:** one slot with t = 1/5 and a = 4G ln(5/2) satisfies the area response.
- **One extra accessible bit per slot:** the capacity becomes 2B, and t = (2−√3)/4 in every slot satisfies both requirements with D = B.
- **Different couplings:** with G_w in the area response and G_c > G_w in the capacity, D can reach (G_c/G_w − 1)B.

The capacity inequality has the right direction. The manuscript is also right that a bound on matter entropy by area cannot supply it. The scale family checks: a = d/μ² and G = d/(4μ² ln 2) satisfy a = 4G ln 2 for every d, while Gμ² = d/(4 ln 2) varies.

### Tolerance proposition and thermal split (`prop:thermal`)

Adding the bounds in `eq:slack` gives 4GD ≤ ε_w + ε_c. With x = exp(−z), 1 + J = cosh z, so D ≥ N_δ ln cosh δ. The first bound is attained for every pair of tolerances by D= (ε_w + ε_c)/(4G) and A = 4GB + ε_c. The manuscript's own example attains the second.

Detailed balance gives z = βE/2 > 0, so a single thermal slot has D > 0 and contradicts exact agreement, provided the detector odds are the slot odds. The manuscript states this proviso.

The finite-precision test is weak for small gaps, because ln cosh δ ≈ δ²/2. If the combined tolerance is a fraction η of the balanced area 4Gm ln 2, then N_δ/m ≤ η ln 2/ln cosh δ. At η = 1%, at most about 5.8% of slots can have βE ≥ 1. For thresholds below about βE = 0.24, the same tolerance excludes nothing.

### Heat proposition (`eq:heat`)

Setting P_k = u_k − ρ_k gives

Q_k = V_{k+1}(ρ_{k+1} − ρ_k) + u_k(V_{k+1} − V_k),

which is the manuscript's increment formula. Each increment is fixed because V_{k+1} > 0, leaving one free constant.

The result does not depend on using the initial pressure. With pressure (1−θ)P_k + θP_{k+1} and 0 ≤ θ ≤ 1, the coefficient of ρ_{k+1} − ρ_k becomes V_k + (1−θ)(V_{k+1} − V_k). This is still positive, and the same shift cancels.

Both table rows check: 15 − 8 + 1 = 8 and 21 − 12 − 1 = 8, each with u_0 = 5. The claim about unknown volumes also holds. Changing V_1 from 3 to 4 with the same data and ρ_0 = 4 gives ρ_1 = 7/2, and 14 − 8 + 2 = 8.

## 4. Audit of the calculation sources

### Horizon-count calculations

`area()` in `examples.py` uses exact rationals and exact pairs representing a + b√3, so its tables carry no rounding error.

| Block | What the code evaluates | Can the check detect a wrong value? | My result |
|---|---|---|---|
| `area-odds` | Reciprocal, t(1 + x²) = x², J and exp(w) | Yes | All three rows agree |
| `area-heat` | u_0 and Q_0 | Yes | Both rows agree |
| `area-budget` | The pairs [k, k] | Only in the drawing | Slope, endpoint and region labels are right |
| `area-scales` | Equal factors for a and G | Only in the drawing | Figure not supplied |

`test_heat_path` adds a real test of the increment formula under three shifts. `check_area()` does not test the "Allowed" and "Excluded" labels, but their coordinates place them on the correct sides of the line.

### Shared package

The error analysis in `angles.py` is sound on inspection:

- The logarithm's tail is bounded by a geometric series.
- The recurrence I_k = 1/k − r·I_{k−1} multiplies the error by r, as coded.
- Both bounds on the inverse norm follow from the identity in the code comment.
- A decimal is accepted only if both ends of its error interval round alike.

I also recomputed the README's condition number from the formula in `column()`. With c = r(r+1), set φ_0 = ln(1 + 1/r)/(r + ½) and φ_{k+1} = b_k − cφ_k for b = (1, 1/6, 1/30). Every matrix entry is then (2r+1)/(r+1)² times a fixed combination of φ_0 to φ_3. Each row of the inverse alternates in sign, so its norm follows from one linear solve.

I obtain 0.127664382 for the matrix norm and 3.21314931 × 10¹¹ for the inverse norm. Their product at full precision is 41,020,472,087.63, inside the published interval. This was long arithmetic, not a certified enclosure. The r = 1 and r = 4 differences quoted in the tests, −1.811419556 and −0.092649470, also agree.

### Not verifiable here

- The SHA-256 digests, `SHA256SUMS`, CSV outputs and test outcomes need execution or files I was not given.
- The other three manuscripts were not supplied. I did not review their physics or whether the code matches their text.
- I could not check the `area-scales` figure, TeX compilation or the content of the cited papers.

## 5. Findings

### P0

None.

### P1-1: Some "[Calculated]" checks cannot fail (confirmed)

- **Location:** entries `band` and `slots` in `area()`, `examples.py`; the matching tests in `check_area()`, `check_paper.py`; the `\compiled` caption of `area-budget`.
- **Reasoning:** `band` is the list `[[k,k] for k in range(9)]`, and the check asks whether its two columns are equal. `slots` assigns one number to both area and G, then checks that they match. No value of δ, D, G or a tolerance is evaluated, although the README defines "[Calculated]" as a direct evaluation or enclosure from stated equations. The `branches` table and the `dephasing` check have the same weakness.
- **Scope:** the code lends no support to the tolerance proposition or the scale freedom. Both stand on their proofs, which I rederived.
- **Remedy:** for rational x_i, exp(D) = ∏(x_i + 1/x_i)/2 is rational. The count bound can therefore be tested exactly, including an equality case and a case that must fail. Otherwise, label these entries as definitions.

### P1-2: The "independent comparison" is not independent (confirmed)

- **Location:** "Run the calculations" in `README.md`; `main()` in `check_paper.py`; `generate()` in `reproduce.py`.
- **Reasoning:** the generator and the checker call the same `calculate()` function. Agreement shows that the run is repeatable and the checked entries were transcribed faithfully. An error in the shared formulas would pass if the manuscript contained it too.
- **Scope:** the reproducibility claim for the whole package. I found no such error in what I could check.
- **Remedy:** describe it as a repeat of the same calculation, or add a second implementation.

### Clarifications requested

These are not defects in the results.

1. **Index range in the heat proposition.** For heat inputs Q_0 to Q_{N−1}, the final pressure P_N is determined only if u_N is also given. The proposition should say so. The one-step table correctly omits P_1.
2. **"If only part of the area contributed to the cost."** The text after `thm:scale` says the conclusion would then fail, but the outcome depends on the reading:
   - If capacity still applies to the whole area, the requirements have no solution.
   - If capacity applies to the same part, balance is still forced and only a changes.
   - If some slots carry no cost, those slots are free to be biased.
3. **Completeness of the source.** `check_paper.py` requires an `area-scales` block that my copy lacks, so a release cut the same way would fail its own check. I therefore treat the gap as a fault in my copy, which the authors should confirm. The opening should also state the units ħ = c = k_B = 1 that A/(4G) and a = d/μ² assume.

## 6. Blocking objections

None remains against the supplied text. The verdict can extend to the full manuscript only after its opening has been reviewed. P1-1 and P1-2 should be corrected, but neither changes a theorem, a table entry or a conclusion.