# Verbatim Independent Clean-Room Referee Report (Round 1)

# Independent referee verdict: HOLD

**The package is not ready for public release.** The two strongest mathematical calculations are sound. The central moral derivation, the claimed completeness of the 14-law audit, and the reproducibility of the blind test exceed the evidence supplied.

I audited only the supplied directory. No outside research, author explanations, or private project materials informed this verdict.

## Verification results

| Check | Result |
|---|---|
| SHA-256 manifest | **PASS**, 13/13 files |
| Mutation tests | **PASS** |
| From-scratch reproduction | **BLOCKED** by read-only sandbox |
| `check_paper.py` using results generated in memory | **PASS**, with serious limitations |
| Independent comparison of printed predictions against bank | **29/30**, BT14 sole mismatch |
| Cross-piece claim alignment | **FAIL** |
| Stated Input 1 on physical page 1 | **UNVERIFIED**, likely overflows |
| Publication hygiene | **FAIL** |

## P0. Publication blockers

### P0.1. The blind-test scores are hardcoded

`verification_suite/reproduce.py:113–143` initializes the results directly to 29/30 and 28/30, including the missed case IDs.

The optional evaluator is absent from the package. Its lookup also points outside the supplied directory. The provided bank is hashed, but the supplied engine never evaluates its 30 scenarios.

I independently confirmed that calling `compute_all_tables(None)` produces both advertised scores.

The printed full-model predictions agree with the bank on 29 cases. That establishes the arithmetic of the printed table. It does not establish that the frozen engine generated those predictions, that the evaluation was blind, or that it occurred once without modification.

**Required correction:** Supply the frozen evaluator, case encodings, scoring rules, per-case outputs for both configurations, and contemporaneous sealing evidence. Otherwise withdraw the reproducibility and independently verified blind-test claims.

### P0.2. The principal directedness theorem has no supplied proof

`main.tex:62–70` and `supplement.tex:53–63` assert the reduction and separation theorems.

Neither document supplies:

- The actual 16 clauses.
- Formal definitions of the competing normative laws.
- The derivation from undirected decisiveness to directed owing.
- The five countermodels or the identical-reasons construction.

The missing inference is substantive. One can forbid idling whenever a bond is open, permit idling when closed, and still describe the prohibition as an impersonal duty. The release mechanism alone does not exclude that interpretation.

The supplement additionally calls decisiveness plus closed-loop exclusivity incomparable with full binding while saying that combination derives binding. Those statements require distinct, explicitly defined conclusions to coexist.

The claimed **sole irreducible residual** is therefore unestablished.

### P0.3. The closure rules contradict one another

| Source | What ends the bond |
|---|---|
| Core, lines 45 and 126 | Delivery or free release |
| Supplement, line 51 | Delivery, free release **or deadline expiry** |
| Economics, line 52 | Only free release |
| Website, line 137 | Only free release |
| Film, lines 29 and 61 | Only free release |
| Film, line 52 | Delivery resolves it |

Deadline expiry is especially consequential. If expiry makes the bond price zero, the paper must construct the surviving repair obligation and explain how it escapes closed-loop exclusivity.

The current account does not do so.

### P0.4. The claimed derivation of the complete moral code exceeds UBP

`main.tex:74–85` and `supplement.tex:91–99` present several additional rules as consequences.

Permanent event history does not by itself imply that a breached performance obligation becomes a repair obligation. A history can permanently preserve the breach while imposing no subsequent remedy.

Likewise, the stated prohibition on unconsented harm needs an explicit defensive-force exception to yield the advertised permission for proportionate self-defense.

These are substantive missing premises or derivations.

## P1. Major scientific and reporting corrections

### P1.1. The 14-law partition is numerically consistent but insufficiently established

The classification counts sum correctly to fourteen. My assessment of the individual classifications follows.

| Laws | Referee assessment |
|---|---|
| V1, V3 | Conservation and exclusive crediting are already imposed on the ledger. |
| V2 | FIFO/LIFO counterexample is valid. |
| V4 | Numerical counterexample works. Original definitions and justification are missing. |
| V5, V8 | Broadly consistent with UBP, subject to explicit definitions. |
| V6 | Safe rescue does not establish a general priority ordering among competing duties. |
| V7 | Continuous convexity is correct. The complete discrete-law rejection needs its original statement. |
| V9* | Correctly treated as a repaired definition in the core. Website and fixtures overstate derivation. |
| V10 | Directly covered by WCP under its stated conditions. |
| V11 | Plausible underdetermination, without constructed rival models. |
| V12 | Breach-to-repair rule remains unproved. |
| V13* | Correct conditional theorem. |
| V14 | Positive expected harm alone does not derive restitution or a moral risk rule. |

The original fourteen published laws are neither reproduced precisely nor sourced in this package. An exact audit against their original formulations is consequently impossible.

### P1.2. The matrix calculation is correct within its stipulated model

The supplement correctly establishes

\[
(UM)^\dagger(UM)=M^\dagger M.
\]

Consequently, both price and signed skew are invariant under left-unitary multiplication. The numerical values are correct:

\[
J(\varphi^2)=\frac12,\qquad D(\varphi^2)=\frac{\sqrt5}{2}.
\]

Price is also right-unitarily invariant. Signed skew is not. I independently confirmed that right multiplication by the stated quarter-turn reverses its sign.

The papers must identify as model inputs the choice of \(\varphi^2\), the restriction of unilateral actions to left-unitary operations, and the allocation of inverse-release authority. The matrix calculation does not establish their physical necessity.

### P1.3. V13* is sound, with a baseline ambiguity

The non-continuity-assuming Cauchy proof at `supplement.tex:67–86` is valid. Nonnegativity supplies monotonicity, rational linearity follows from additivity, and rational squeezing establishes the result.

Both aquifer allocations and the Shapley counterexample are numerically correct.

However, the aquifer calculation allocates damage according to **gross withdrawals totaling 14**, while physical overdraw totals 4. The theorem repeatedly calls \(T\) total excess extraction. Define the allocation base explicitly and distinguish it from aggregate physical overdraw.

### P1.4. The economic necessity claims require additional premises

`economics.tex:35–80` contains valid elementary accounting results concerning unique custody, disjoint counting and sequential balance conservation.

Several stronger conclusions remain unsupported:

- Unique custody does not establish legal ownership or transfer authority.
- Whole-member adequacy is stated essentially as a definition.
- Finite life and scarcity do not guarantee strictly positive cost for every delay. A surplus unit unused during the delay is a counterexample.
- The universal debtor survival constraint needs explicit enforcement and conflict rules.
- Production E2 does little demonstrated work in the stated derivations.

### P1.5. Blind-test reporting overstates what the cases establish

BT14 is correctly disclosed. BT23 correctly distinguishes patienthood from an affirmative pain-relief duty.

BT17 demonstrates a difference between two executable configurations. That difference alone cannot prove logical independence.

BT07 and BT09 ask about specific monetary reimbursement. A general repair obligation does not establish those amounts.

The core abstract, supplement and website all lead with the success rate before describing the misses, despite their “misses first” labeling.

### P1.6. The automated manuscript checker admits material errors

I performed three independent in-memory alterations. **All three still passed** `check_paper.py`.

| Deliberate alteration | Checker |
|---|---|
| Reversed the aquifer shares to 60/120/240 | PASS |
| Changed the core’s 28/30 to 17/30 | PASS |
| Changed BT14’s predicted answer from yes to no | PASS |

The checker searches for isolated substrings anywhere in each manuscript. It does not verify the semantic association between numbers, equations, rows and conclusions.

Its advertised lockstep guarantee is false.

### P1.7. Page-one placement is not established

Stated Input 1 is explicitly present at `main.tex:28–30`, following the abstract and two introductory paragraphs.

There is no supplied PDF. Compilation was blocked by the environment. Font-metric estimates indicate substantial risk that the definition extends onto page two.

Move both stated inputs immediately below the title and verify the rendered first page before making the page-one assertion.

## P2. Hygiene and presentation

- **Theorem-prover jargon:** No prohibited occurrences found in the three manuscripts or website.
- **Film:** Line 5 explicitly mentions computer verification and AI-related terminology. Remove that internal production instruction from any public copy.
- **Authorship and paths:** No AI authorship attribution or private absolute filesystem paths found in the five presentation pieces.
- **Verification suite:** The checker itself contains prohibited terminology and internal exclusion lists. A package-wide zero-occurrence assertion would be false.
- **Provenance:** The core, website and film contain no explicit bracketed provenance tags. Economics has one calculated benchmark tag. The supplement has a legend but does not consistently tag its assumptions. Several hardcoded classifications are incorrectly labeled `[Calculated]`.
- **Typesetting:** Estimated table widths exceed the available text width in all three manuscripts. The supplement scorecard is particularly vulnerable to clipping.
- **Website:** Its referenced film and poster files are absent. Its displayed scientific values and classifications are hardcoded independently of `fixtures.json`.

## Final assessment

The strongest defensible result is narrower than the advertised thesis. The package establishes a conditional matrix invariant, a valid proportional-allocation theorem, several elementary accounting identities and useful examples of institutional underdetermination.

It does **not** yet establish the complete directed moral derivation, the claimed exhaustive classification, or an independently reproducible blind evaluation.

**HOLD until the P0 findings are resolved and the corresponding claims are aligned across all five pieces.**
