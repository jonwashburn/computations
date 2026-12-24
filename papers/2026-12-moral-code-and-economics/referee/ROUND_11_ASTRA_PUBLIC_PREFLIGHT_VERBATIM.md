<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T04:25:14.990629+00:00, input_sha256=701cf3ae05ded0ca3c14a7ecf4030f3954630cf4c5f855670656baea52535d9f -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: REJECT  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The manuscript establishes a sound conditional directedness theorem, elementary matrix invariants, a useful formal separation between counting and permission, and a correct conditional proportional-attribution theorem. The supplied numerical results are substantially consistent with the equations and executable calculations. The most important problem is that the manuscript repeatedly treats lower-bound normative prohibitions as sufficient to derive a complete permission system, although its own independence arguments demonstrate the freedom to add further prohibitions. The physical interpretation, the claimed exactness of the normative gap, and several economic necessity claims exceed the proofs. The executable primitives are worth preserving, but the reported blind-test agreement does not establish independent predictive performance or validate an arbitrary-history moral ledger.

## 2. Claims

| ID | Central claim | Support | Location and assessment |
|---|---|---|---|
| C1 | Real conscious exchanges create permanent physical two-ended structures represented by the proposed bond dynamics. | IDENTIFIED | `main.tex`, abstract and opening section. The event-to-matrix assignment is stipulated. No physical measurement, derivation, or independent observational test is supplied. |
| C2 | The stipulated bond has price \(1/2\), directional skew \(\sqrt5/2\), invariance under local unitary changes, and zero residual price and skew after inverse closure. | PROVED | `supplement.tex`, Bi-Unitary Price and Left-Unitary Skew Invariance lemma. Requires positive \(r\), the specified matrix definitions, unitary left factors, the stipulated \(r_0\), and the specified closure operation. The mathematics and numerical code agree. |
| C3 | The directed interface plus decisiveness and closed-domain exclusivity forces \(\mathrm{Owes}\iff\Delta J_{\rm loop}>0\), with directed wronging outside emergencies. | PROVED | `supplement.tex`, Conditional Directedness Reduction on Arbitrary Multi-Bond Histories. Valid on its finite qualitative history model under the full interface and structural hypotheses detailed in Section 4 below. Directed release sensitivity carries essential normative content. |
| C4 | Five distinct laws can coexist over common descriptive dynamics, and a sixth law can preserve both counting fields while changing permission. | ARGUED | `supplement.tex`, competing laws and identical-counts construction. The constructions work with suitable common feasibility and event conventions. The manuscript omits some required verification of full non-vacuous realization. |
| C5 | The two additional dynamical rules identify the exact remaining gap between description and binding, removing owing and wronging from the bridge. | ARGUED | `main.tex`, Theorem 1 and following paragraphs. Sufficiency is established. Exact necessity fails by the manuscript's own extra-counting example. The repair condition also retains normative vocabulary. |
| C6 | UBP, WCP, `FreeYes`, single-custody scarcity, bounded production and the commons symmetry are legitimate starting premises of this model. | ASSUMED | `main.tex`, Definitions 1–2, `economics.tex`, Four Explicit Inputs, and `supplement.tex`, commons theorem. Explicitly admitted as premises. Their adequacy as universal moral or physical principles remains unestablished. |
| C7 | Safe stranger rescue is independent of lower-bound UBP. | PROVED | `supplement.tex`, WCP independence paragraph. Requires a distinct rescue-omission action, an otherwise unobjectionable feasible stranger-rescue situation, and no additional axiom connecting omission to boundary crossing. The two policy extensions establish independence in this language. |
| C8 | The premises derive the advertised moral code and support the classifications of the fourteen earlier laws. | ARGUED | `main.tex`, moral-code section and audit table, `supplement.tex`, V1–V14. Several classifications are correct. Others restate inputs, assume permission completeness, or rely on illustrative calculations without establishing the advertised general conclusion. |
| C9 | Four inputs suffice to derive the stated necessary economic structure, including ownership, clearing requirements, enforcement constraints and whole-member accounting. | ARGUED | `economics.tex`, all sections after the inputs. The counting and conditional opportunity-cost calculations are sound. The stronger institutional and accounting conclusions require additional definitions or axioms. |
| C10 | Anonymous nonnegative additive commons liability with fixed total damage must be proportional, and alternative baselines can produce different shares. | PROVED | `supplement.tex`, Proportional Attribution Without Continuity theorem and benchmark. Requires \(T>0\), finite \(D\ge0\), a common univariate \(g\) on \([0,T]\), restricted additivity, nonnegativity and \(g(T)=D\). Complete proof and correct numerical examples. |
| C11 | The supplied encoded case outputs give 29/30 matches with WCP and 28/30 without it. | ARGUED | `blind_eval.py`, `reproduced_results.json`, and both scorecards. Independently confirmed by static inspection and recounting the supplied arrays. The actual bank and execution are unavailable. |
| C12 | The sealed exercise provides independent evidence of what the named premises decide across the original thirty scenarios. | IDENTIFIED | `main.tex`, blind-test section, `blind_eval.py`, README. The identification of encoded agreement with successful independent adjudication is inadequately supported. Testing it requires the original scenarios, authenticated freeze history, independent encoding and prespecified scoring. |

## 3. Problems

### P0 — Stop-ship

**P0.1 — The lower-bound premises do not derive the advertised permissions.**

`main.tex`, Definition 1 and “The Moral Code and Audit of 14 Earlier Moral Laws”; `supplement.tex`, WCP independence and V11; `engine.py`, `eval_moral_act`.

Definition 1 supplies prohibitions, exceptions, and closure rules. The manuscript subsequently claims to obtain:

> “permission for validly consented gifts (creating zero return debt), honest competition, voluntary shared sacrifice, and necessary proportionate defense without bystander harm”

The logical gap is visible in the supplement's construction:

> “Let \(L_{\mathrm{UBP}}\) forbid exactly boundary defects”

The word “exactly” adds a substantive completeness condition. UBP's lower bound does not entail it.

For a countermodel, start with a policy satisfying UBP and WCP and add a prohibition on otherwise harmless voluntary gifts. Leave every existing prohibition, rescue obligation, consent condition and ledger transition intact. Both stated premises still hold. The advertised gift permission fails.

The same issue affects positive permissions elsewhere. Competition is expressly permitted by M4 if that interface is imported, which makes it an input in that setting.

The engine chooses completeness through `len(wronged) == 0`. It also equates absence of a recorded directed wrong with permission. L4 supplies only the implication from permission to absence of wronging.

**Fix.** State an exhaustive permission rule and the additional connection between prohibitions and directed wronging as separate axioms. Alternatively, describe the executable policy as one selected extension of UBP and WCP. Reclassify every affected conclusion.

**P0.2 — The claimed exact normative gap exceeds the reduction theorem.**

`main.tex`, abstract, Theorem 1 and the paragraph beginning “Strict ground-responsive deliberation”; `supplement.tex`, exact scope note.

The manuscript states:

> “the remaining gap between descriptive physics and promissory binding is therefore exact”

It includes closed-domain exclusivity in that gap. Yet the supplement explicitly constructs `extraIdleCountsLaw`, which:

> “preserves full non-vacuous realization and DPPA while violating \(\texttt{DynClosedLoopFree}\)”

This is a direct counterexample to necessity. Indeed, adding the extraneous reason leaves the original directed owing relation unchanged, so even the full performance equivalence can survive failure of that exclusivity premise.

Furthermore, the dynamical rule described as avoiding owing contains the condition “no repair is owed.” The proof implements that condition through \(\mathrm{OwesRepair}\). It successfully eliminates explicit performance-\(\mathrm{Owes}\) and \(\mathrm{Wrongs}\) from the two added rules, subject to an already directed background. A more comprehensive elimination claim requires further work.

**Fix.** Present the pair as sufficient conditions. Reserve “exact” for a proved necessary-and-sufficient characterization. Define zero repair independently through descriptive ledger state if the intended claim is elimination of all normative debt predicates from the added rules.

**P0.3 — The physical interpretation is asserted without a physical derivation or measurement.**

`main.tex`, title, abstract, opening section and conclusion; `supplement.tex`, complex bond section.

The abstract states:

> “every event writes permanent two-ended structure: an origin end and a receipt end that are never erased”

The actual construction says:

> “each performance-offer slot ... initializes \(M_s=B(r_0)\) on joint acceptance”

It also stipulates which transformations count as unilateral withdrawal and closure. These conventions already encode persistence, direction and authorized termination.

A binary live-slot variable would support the directedness proof equally well. Neither the matrix structure nor the value \(\varphi^2\) is required for that argument. Likewise, the opposite channel has zero price because no slot was initialized on it. The sign of the skew does not independently prove that fact.

No state variable, evolution equation or observation representing the advertised dual-aspect interiority is supplied.

**Fix.** Restrict the physical language to a proposed representation, or supply an independently measurable physical state, an event-to-state derivation, and predictions distinguishing this representation from an ordinary directed ledger. A relevant test would measure the proposed invariant before and after independently classified unilateral changes and authorized releases, with the scale fixed independently of the measured result.

**P0.4 — The qualitative reduction, broader UBP ledger and executable policy are not one established arbitrary-history system.**

`main.tex`, Definition 1 and abstract; `supplement.tex`, O5 and history definitions; `economics.tex`, accounting section; `engine.py`.

The abstract claims development of the moral code:

> “for arbitrary populations and histories”

The supplement restricts active repair support to:

> “only channels with past deadline breaches”

UBP(c) also opens repair balances for unconsented taking and in-place damage. A history containing unconsented damage and no deadline breach exposes the incompatibility if these predicates are identified across the two systems.

There are further unresolved differences.

- The reduction uses emergency as the exception to decisiveness. UBP and the executable policy also recognize scarcity or conflict excuses.
- The qualitative history closes a performance channel on free release. The claimed quantitative system requires amount-specific partial closure.
- The supplement distinguishes performance idling from ignoring repair. The executable policy combines them.
- `EconomyState` contains owners, reserves and claims. It contains no live directed promises, repair balances, deadlines, breach history or release allocation.
- `eval_moral_act("take")` records a wronged party without creating a repair balance. The damage and deadline helpers return numbers without updating a conserved ledger.

The supplement refers to a quantitative multi-unit ledger in the economics paper, but that paper does not define its complete transition system.

**Fix.** Define a common state and event semantics, or explicitly separate the restricted promissory theorem from a broader proposed policy. Supply the missing transition rules and prove conservation and correspondence, including debt conversion, partial discharge, simultaneous obligations, scarcity, and unauthorized releases.

**P0.5 — The score is materially overinterpreted as evidence of engine adjudication.**

`main.tex`, sealed-test section; `supplement.tex`, scorecard; `blind_eval.py`, `evaluate_case`.

The authors disclose manual encoding, and the numerical totals are correct for the supplied outputs. The difficulty goes substantially beyond manual translation.

The prediction branches use `case["id"]` to select individually written computations. Scenario text never enters the computation. Several branches insert the very intermediate conclusion that would need to be established.

| Case | Actual computation |
|---|---|
| BT03 | Checks a consent object, then supplies `live_promise_to_target=False` directly. |
| BT13, BT16 | Supplies the absence of a return promise directly. The gift result in BT13 is discarded. |
| BT10, BT15, BT25 | Calls action categories that the engine permits unconditionally. |
| BT21 | The engine reports both B and C as wronged. The evaluator selects C and discards B. |
| BT22 | Supplies an unpaid principal of 100 and tests its conversion. Neither competing promises nor the fire are represented. |
| BT23 | Tests patient standing through a hypothetical damage action. It does not adjudicate the actual rescue action. |
| BT27 | Assigns A as owner beforehand and tests a B-authored consent object against A. No custody-and-title distinction is computed. |
| BT28 | Assigns C as the predicted party whenever the second payment fails. |
| BT30 | Calls proportional attribution directly on a manually selected excess vector. |

BT07 and BT09 are candidly disclosed qualitative matches. They cannot establish agreement on exact reimbursement questions. The original prompts are needed to determine whether the BT21 projection is appropriate.

These findings do not show that aggregate scores were hardcoded. They show that the evaluation mixes engine decisions, supplied conclusions, selected output projections and independent modeling choices. Calling the second configuration “under the boundary rule alone” also obscures the unchanged economic and commons inputs.

**Fix.** Describe the present score as agreement of thirty case-specific executable encodings. Publish the original prompts and frozen mappings. Separate tests of input interpretation, policy inference, party identification and numerical remedies. Use a common scenario schema and independent, prespecified adjudication for a new blind evaluation.

**P0.6 — Several claimed necessary economic conclusions require additional institutional premises.**

`economics.tex`, abstract, solvent clearing section and debtor-survival proposition.

The abstract claims derivation:

> “directly from the exchange-physics moral code ... combined with two explicitly named economic inputs”

The following passage makes a false necessity claim:

> “preventing concurrent double-spend across disconnected sites requires a single-writer clearing serialization protocol”

For example, partition a balance of 100 into independently spendable allocations of 60 and 40 before disconnection. Each site enforces its own allocation. Concurrent aggregate spending cannot exceed 100, without a global single writer. This design sacrifices some payment availability. No premise in the paper requires unrestricted availability at every site.

The debtor-survival proposition also goes beyond E1. A positive viability floor defines a threshold. It does not establish a special normative enforcement exemption or a right to seize above that threshold. Ordinary nonconsensual seizure is already excluded by UBP(a). The code introduces `authorized_enforcement`, an additional institutional switch.

**Fix.** Separate safety requirements from proposed clearing implementations. State any availability requirements. Introduce explicit enforcement authority and its limits, and specify their relationship to UBP(a). Classify the floor-specific enforcement policy accordingly.

### P1 — Important revision

**P1.1 — Full non-vacuous realization is incompletely demonstrated.**

`supplement.tex`, Non-Vacuous Faithfulness definition and competing-law constructions.

The manuscript requires explicit witnesses for fungible bystander delivery, personal promises, revocability, emergency-defeasible counting and deadline repair. The constructions declare full realization without supplying all those histories or defining the delivery semantics sufficiently to check them.

The common `PhysCan` relation must also admit the required empty-history actions and competition, respect wish stripping, and avoid destroying permission monotonicity under release. O6 alone does not supply all of this.

Under the natural reading in which a candidate relation replaces `Owes` while the other fields remain fixed, uniqueness follows immediately from L3 on emergency-free histories and O5 invariance elsewhere. It is therefore a weak additional faithfulness test.

**Fix.** Specify the common feasibility model, write the witnesses, and give the uniqueness argument. Clarify what independent constraint the candidate condition is intended to impose.

**P1.2 — The directedness and identical-counts conclusions need tighter semantic wording.**

`main.tex`, Theorem 2; `supplement.tex`, M5 and \(L_{\mathrm{inc}}\).

The construction preserves exactly the two Boolean counting fields. `CountsFor` is a channel-indexed predicate that implies `CountsAgainst`. It is not a general representation of positive reasons favoring the action, their strengths, rankings or preferences.

The claim of agreement on “every reason for and against every act” is broader than the supplied semantics. Likewise, “Strict ground-responsive deliberation,” “Recency,” “Solipsistic,” and “Inclusive deliberators” receive no sufficient formal definitions or proofs anywhere in the supplied material.

**Fix.** State the counting result in terms of the two defined predicates. Supply the missing deliberation model or remove those conclusions.

**P1.3 — The four rival arguments are conditional exclusions.**

`main.tex`, “Why Four Rivals Fall Once the Bridge Enters”; `supplement.tex`, four-rival proofs.

The arguments work once the full bridge and closure assumptions are granted. Rival 1's individually listed premises do not themselves force a permission-flipping release. The reliance-only law permits idling both before and after release on the unrelied-on history.

Rival 2 directly denies an instance of decisiveness. Rival 3 is excluded by directed assumptions and the reduction. Rival 4 is excluded by the channel construction and reverse implication.

**Fix.** Identify the complete premise set of each contradiction. Avoid implying that these are independent refutations of positions that decline the bridge.

**P1.4 — The fourteen-law audit mixes inputs, definitions, witnesses and general deductions.**

`main.tex`, audit table; `supplement.tex`, V1–V14; `reproduce.py`, `fourteen_laws`.

- V1 and V3 are substantially contained in the conserved, non-double-crediting ledger premise.
- V12's conversion rule is explicitly included in UBP(c).
- V5's zero return obligation requires a debt-generation convention or an applicable exclusivity result.
- V6 is established only in the restricted safe-rescue sense acknowledged in the supplement.
- V11's two policies establish syntactic freedom over separate action predicates. They do not establish coherent feasible choice when rescue and omission exhaust the alternatives.
- V7 and V14 contain correct arithmetic. A numerical example of convexity does not by itself prove the universal inequality or establish a normative risk penalty.

The Python audit table is a literal list of fourteen classifications. The code evaluates selected witnesses but does not generate those classifications from the premises.

**Fix.** Provide a dependency table distinguishing premises, definitions, proved implications and computational examples. Give formal countermodels for purportedly unforced laws where applicable.

**P1.5 — Several economics results lack complete definitions or proofs.**

`economics.tex`, Single-Resource Counting, Whole-Member Visibility, property, clearing and productive-cost propositions.

The unique-custodian function immediately gives a partition. Identifying its values with exclusive legal ownership requires an additional convention, especially given the acknowledged bailment issue.

The whole-member theorem gives aggregate numbers without defining the two coupled example states, their reserve updates or the magnitude-to-repair mapping. Recoverability of fields stored in a state is straightforward. Recoverability after the actual proposed transitions remains unproved.

The clearing proposition specifies rejection before update but leaves the successful update to inference from the code. Finite holdings or appropriate summability conventions should accompany numerical aggregate claims over arbitrary populations.

The debtor proposition uses \(\mathrm{amt}\) both as the owed balance and the amount seized, making the condition \(\mathrm{amt}>\mathrm{repairBal}\) ambiguous.

**Fix.** Define the state space, successful transitions, aggregation domains and separate variables for outstanding debt, attempted seizure and accepted payment. Supply the promised coupled examples and proofs.

**P1.6 — Exact arithmetic, consent and state-transition coverage are overstated.**

`engine.py`, module description, `ConsentAct`, `eval_moral_act`, commons allocation and `EconomyState`; `test_mutations.py`.

The engine calls its arithmetic exact, although consent amounts, damage, principal conversions and matrix operations use binary floating point. Exact equality between floating-point values cannot guarantee equality of underlying monetary amounts. Distinct integer amounts above the exact integer range of binary64 can become identical on conversion.

Other substantive limitations include the following.

- Gift, trade, sharing, delivery, repair and rescue labels bypass validation.
- The actor parameter is unused in `eval_moral_act`.
- Unit transfers enforce existence of the unit without checking authorization.
- The damage helper adds capability and resource losses without specifying comparable units.
- Positive damage with zero total extraction silently produces zero shares. This lies outside the commons theorem and should produce an explicit domain error or unresolved result.

The tests exercise useful isolated boundaries. They do not test a conserved multi-event debt ledger.

**Fix.** Use exact monetary representations, specify applicable units, enforce or document action preconditions, distinguish invalid inputs from permission, and add transition-level invariant tests.

**P1.7 — Reproduction and blind provenance cannot be established from the supplied package.**

`MANIFEST.txt`, `README.md`, `reproduce.py`, `blind_eval.py`.

The bank required by `reproduce.py` is absent. So are the referenced referee changelog and archival commitment evidence. The supplied manifest lists `test_mutations.py` without the `tests/` directory required by the runner.

The evaluator computes a bank digest but does not compare it with an independently authenticated reference. The manuscript acknowledges evaluator revisions after audit rounds. Their effect on scoring cannot be assessed here.

**Fix.** Supply the complete runnable directory structure, bank, original and revised evaluator versions, independent freeze evidence and change history. Treat retrospective corrections separately from prospective validation.

**P1.8 — The manuscript checker has narrower guarantees than parts of the verification description imply.**

`check_paper.py`, `test_mutations.py`, `reproduce.py`, `README.md`.

The checker correctly recomputes equality from stored verdicts and parties. It does not require the ground-truth verdict and party for a given ID to agree across the two configuration arrays. Coordinated changes to expected and predicted fields in a matching UBP-only row can preserve all recomputed totals and evade this check.

The reproduction runner exercises the checker on synthetic manuscripts through the mutation suite. Checking the actual manuscripts is a separate command, as the README's later instructions acknowledge.

**Fix.** Bind both result arrays to the same authenticated expected records. Run the actual manuscript check as part of the claimed comprehensive reproduction workflow, or describe the two stages consistently.

**P1.9 — Provenance categories are inconsistent.**

`main.tex`, model-input paragraph and audit table; `supplement.tex`, provenance legend; `README.md`; `reproduce.py`; `reproduced_results.json`.

The main paper uses `[Model input / Calculated]`, absent from the declared four-category legend. The calculated holonomy block contains the stipulated scale. The calculated blind block combines benchmark labels, human-selected inputs and computed comparisons. The fixture writer omits provenance from its blind summary despite the README's universal tagging claim.

V13's conditional theorem is classified as calculated alongside an explicitly assumed symmetry. Several other audit classifications combine logical and numerical claims under `[Calculated]`.

**Fix.** Label inputs, conventions, logical consequences and numerical evaluations separately. Preserve those distinctions in the generated JSON.

**P1.10 — Standard results and earlier claims need source attribution.**

All three manuscripts, especially the commons theorem, Shapley examples, classical-rival descriptions and earlier-law audit.

The restricted additive-function argument is a standard monotonic Cauchy-equation argument. The cooperative-game allocation is identified by name as the Shapley value. Both labels are honest, but no scholarly references are provided. The earlier fourteen laws likewise lack source citations allowing confirmation that the audit reproduces them faithfully.

**Fix.** Add suitable references for the established mathematical results, the positions characterized as classical rivals, and the exact earlier-law sources. I found no basis for alleging unattributed copying.

### P2 — Minor polish

**P2.1 — Stale mutation-count descriptions.**

`test_mutations.py`, module and checker-test docstrings.

Both describe thirty manuscript corruptions. The list and explicit length assertion specify 54. Together with eight additional checker rejection cases, this accounts for the README's 62. Update the docstrings.

**P2.2 — Internal implementation terminology remains in the manuscripts.**

`supplement.tex`, reduction and strict-strength discussion.

`extraIdleCountsLaw`, `otherReleases`, `::`, and `++` retain implementation-oriented notation. Define the list-order convention expressly or replace these with standard mathematical notation. The diagonal matrix \(B(r)\) would also be described more precisely as a reciprocal diagonal stretch.

I found no explicit Lean references, AI-generation disclosures, or identifiable forbidden brand strings. No forbidden-string list was supplied.

**P2.3 — Clarify output precision.**

`reproduced_results.json`, local unitary sweep.

The displayed `-0.0` closure values are harmless floating-point rounding artifacts. Normalize them for presentation and distinguish tolerance-based verification from symbolic equality.

## 4. What is solid

### 4.1 Independent reconstruction of the matrix calculation

The hypotheses are \(r>0\), \(M\in\mathcal M_2(\mathbb C)\), unitary \(U\), and the manuscript's definitions of price and skew.

First,

\[
(UM)^\dagger(UM)=M^\dagger U^\dagger U M=M^\dagger M.
\]

Thus both the trace and each diagonal entry of the Gram matrix remain unchanged.

For a right unitary factor \(V\),

\[
\operatorname{Tr}((MV)^\dagger MV)
=\operatorname{Tr}(V^\dagger M^\dagger MV)
=\operatorname{Tr}(M^\dagger M).
\]

Right multiplication preserves price. It need not preserve skew because it can exchange the two columns. The stated quarter-turn does exactly that.

For the specified initialization,

\[
B(r)^\dagger B(r)=
\begin{pmatrix}r&0\\0&r^{-1}\end{pmatrix}.
\]

Consequently,

\[
\mathrm{price}(B(r))=\frac{r+r^{-1}}2-1,\qquad
\mathrm{bondSkew}(B(r))=\frac{r-r^{-1}}2.
\]

Now

\[
r_0=\frac{3+\sqrt5}{2},\qquad
r_0^{-1}=\frac{3-\sqrt5}{2}.
\]

Their product is one, their sum is three, and their difference is \(\sqrt5\). Hence

\[
J(r_0)=\frac32-1=\frac12,\qquad
D(r_0)=\frac{\sqrt5}{2}=1.1180339887\ldots
\]

Finally,

\[
UB(r_0)B(r_0^{-1})=U.
\]

Its Gram matrix is \(I\), giving price \(2/2-1=0\) and skew \((1-1)/2=0\).

**Every sign, factor, normalization and multiplication order checks out.** The code implements these formulas correctly. The result concerns the stipulated state representation.

### 4.2 Independent reconstruction of conditional directedness

The theorem assumes the finite event-history model, renaming and positive-scale invariance, all sixteen clauses L1–L4, M2–M6 and O1–O7, the specified independent slot dynamics, counterparty-controlled channel closure, and both dynamical rules.

The operative hypotheses are particularly important.

- O5 preserves owing and price under emergency removal and repair discharge, with finite repair support.
- Repair and release events do not reactivate emergencies.
- M6 preserves target-channel owing under other-channel release and prevents new repair obligations.
- The slot conventions preserve the target price and close unrelated slots independently.
- O6 makes idling physically possible everywhere.
- L2 permits physically possible actions that have no count against them.
- L1 forbids unexcused idling when a performance obligation exists.
- M3(b) preserves permission under release of a channel bearing neither obligation nor repair.
- L3 identifies unexcused directed wronging with owing.
- Decisiveness excludes idling on positive-price channels outside emergencies.
- Closed-domain exclusivity removes counts against idling when all performance prices and repair obligations vanish.

Fix \(h,p,q,t\). Strip the emergencies on \(p\), discharge its finitely many active repair channels, and release every other open performance channel.

Write the resulting history as \(h^*\). The hypotheses yield

\[
\begin{aligned}
\mathrm{Owes}(h^*,p,q,t)&\iff\mathrm{Owes}(h,p,q,t),\\
\Delta J_{\rm loop}(h^*,p,q,t)&=\Delta J_{\rm loop}(h,p,q,t).
\end{aligned}
\]

There is no remaining emergency or repair obligation on \(p\), and all other performance prices vanish.

**Positive price implies owing.** Suppose the target price is positive. Decisiveness forbids idling at \(h^*\). Release the target channel. All prices now vanish and repair remains absent. Exclusivity eliminates counts against idling. O6 and L2 therefore permit idling.

Permission has changed. M3(b) says it could not have changed if both target owing and target repair had been absent. Repair was absent. Target owing must therefore have been present before release. Invariance transports it back to \(h\).

**Owing implies positive price.** Suppose owing holds but target price is zero. At \(h^*\), every price is zero and repair is absent. Exclusivity, O6 and L2 permit idling. L1 forbids it. Contradiction.

The reverse direction is exhaustive because the constructed slot prices are nonnegative. L3 supplies directed wronging on the original history whenever no emergency is active.

**Every logical step holds under the qualitative model's stated closure conventions.** No continuity, differentiability or measure-theoretic assumption is needed.

The theorem depends essentially on M3(b). That clause supplies the inference from a counterparty's permission-changing release to the existence of an obligation directed to that counterparty.

### 4.3 The DPPA equivalence and separation constructions

The DPPA equivalence is sound. Strip emergency events, use the directed-wronging conjunct and L3, then transport owing back using O5. Conversely, O6 and M5 produce counting even under emergency, while L3 produces unexcused directed wronging.

The basic separation is also sound under a common compatible feasibility assignment.

On the unrelied-on history \(W\),

\[
\mathrm{ELive}=1,\qquad \mathrm{EReliedLive}=0.
\]

Thus the bare-promise law forbids idling while the reliance-only law permits it. The inclusive law copies the first law's counting fields and the second law's permission and obligation fields. The inclusions of reliance-triggered performance and repair states in the corresponding bare-promise states support M5.

The impersonal law's release-invariant live predicate allows it to satisfy decisiveness while carrying no directed performance obligations. This correctly separates decisiveness from DPPA over the admitted vacuous laws.

The extra-counting construction also correctly demonstrates that the combined dynamical rules are stronger than DPPA in the intended non-vacuous class.

These are useful formal results within the specified vocabulary.

### 4.4 Independent reconstruction of commons proportionality

Assume \(T>0\), \(D\ge0\), a finite-valued common function \(g:[0,T]\to[0,\infty)\), additivity whenever the sum lies in the domain, and \(g(T)=D\).

Additivity first gives

\[
g(0)=g(0)+g(0),
\]

so \(g(0)=0\).

For any positive integer \(m\), repeated application of additivity gives

\[
m g(T/m)=g(T)=D.
\]

Hence

\[
g(kT/m)=kD/m,\qquad 0\le k\le m.
\]

For \(0\le a\le b\le T\),

\[
g(b)-g(a)=g(b-a)\ge0.
\]

Thus \(g\) is monotone.

For \(x<T\), set \(k=\lfloor mx/T\rfloor\). Then

\[
\frac{kD}{m}\le g(x)\le\frac{(k+1)D}{m}.
\]

The proposed linear value \(Dx/T\) lies in the same interval. Therefore,

\[
\left|g(x)-\frac{D}{T}x\right|\le\frac Dm.
\]

Taking arbitrarily large \(m\) proves equality. The endpoint \(x=T\) follows from normalization. The case \(D=0\) follows immediately from monotonicity.

**The proof is correct.** Nonnegativity supplies the regularity needed to exclude pathological additive solutions. No independent continuity assumption is missing.

### 4.5 Numerical benchmarks

I independently recovered the following values. They agree with the relevant manuscript formulas, code and supplied result fields where present.

| Calculation | Recomputed value |
|---|---|
| \(J(10)\) | \(4.05\) |
| \(\lvert\ln 10\rvert\) | \(2.302585\ldots\) |
| \(2J(2)\) | \(0.5\) |
| \(J(4)+J(1)\) | \(1.125\) |
| Expected harm | \(0.25(4)=1\) |
| FIFO and LIFO residuals | \([1,2]\), \([2,1]\) |
| \(v_4(5,0,0)\) | \((0,0)\) |
| Gross aquifer extraction and overdraw | \(14,\ 4\) |
| Gross-base proportional shares | \((240,120,60)\) |
| Chronological shares | \((0,210,210)\) |
| Two-player Shapley shares | \((3/2,1/2)\) |
| Two-player proportional shares | \((12/7,2/7)\) |
| Split-player Shapley shares | \((5/6,5/6,1/3)\) |
| Combined split share | \(5/3\) |
| BT30 excess-base shares | \((3/4,1/4,0)\) |

For the Shapley counterexample, the two-player coalition values are \(1,0,2\). Averaging the two possible orders gives

\[
\phi_A=\frac{1+2}{2}=\frac32,\qquad
\phi_B=\frac{0+1}{2}=\frac12.
\]

After splitting the six-unit player, each three-unit player receives a marginal contribution of one in one ordering and two in two orderings, with zero in the remaining three. Its average is

\[
\frac{1+2+2}{6}=\frac56.
\]

The one-unit player contributes one in two orderings, yielding \(1/3\). The combined split share \(5/3\) differs from \(3/2\). The counterexample is correct.

The general geometric-mean inequality also holds for positive \(x,y\), since \(J(e^u)=\cosh u-1\) is strictly convex in \(u\). This independently establishes the generalization illustrated by the manuscript's numerical pair.

### 4.6 Accounting and rescue results of limited scope

The ownership function partitions the represented units into disjoint owner fibers. Summing their cardinalities counts each represented unit once.

The code's successful serial money transfer subtracts and adds the same nonnegative `Fraction` amount. The total claims remain unchanged. An insufficient-balance attempt returns before mutation. This is a correct serial accounting primitive.

The productive-cost inequality follows directly once the additional positive marginal-output hypothesis is granted. E2 alone supplies no positive-return guarantee, which the paper correctly acknowledges.

The WCP independence construction works because safe stranger omission can be assigned different verdicts while all UBP-regulated actions retain their prior assignments. This establishes independence for the deliberately separate action vocabulary.

### 4.7 Scorecard reconciliation

Both supplied result arrays contain the thirty distinct expected IDs.

| Configuration | Recomputed matches | Recomputed misses |
|---|---:|---|
| UBP + WCP | 29/30 | BT14 |
| UBP alone | 28/30 | BT14, BT17 |

The stored match flags agree with the supplied verdict-and-party fields. The printed supplementary scorecard agrees with the full configuration. BT17 changes as described when WCP is disabled.

I found no numerical score discrepancy. The limitations concern what the score measures.

## 5. Confidence

These are subjective probabilities for the claims as formulated in Section 2. For explicit premises, the assessment concerns their stated status as model inputs.

| ID | Probability | Reason |
|---|---:|---|
| C1 | 0.02 | The proposed physical correspondence has no independent measurement or derivation in the supplied material. |
| C2 | 0.9999 | Direct matrix algebra confirms all stated identities. |
| C3 | 0.995 | The finite reduction proof closes under its stated qualitative axioms. |
| C4 | 0.94 | The constructions are workable, with incomplete presentation of feasibility and non-vacuity witnesses. |
| C5 | 0.01 | The manuscript supplies a counterexample to the necessity of its own proposed pair. |
| C6 | 1.00 | The premises are explicitly introduced as assumptions. |
| C7 | 0.995 | The two extensions establish independence in the restricted action vocabulary. |
| C8 | 0.04 | Positive permissions and several audit conclusions require additional assumptions. |
| C9 | 0.03 | Some conditional accounting results hold, but the collective necessity claim has explicit counterexamples. |
| C10 | 0.9999 | The additive-function proof and benchmark calculations check independently. |
| C11 | 0.999 | Direct recounting confirms both supplied score arrays and their reported miss IDs. |
| C12 | 0.10 | Case-specific conclusion insertion and unavailable freeze evidence substantially limit the proposed interpretation. |

**Overall confidence: 0.01.** This is my probability that the combined physical, normative, economic and independent-validation claims are established at their advertised scope by the supplied material. It is not a probability that the individual mathematical calculations are correct.

## 6. What would change my mind

### Toward acceptance

- A revised central claim confined to the finite qualitative reduction and formal separation, with complete competing-law constructions and explicit feasibility hypotheses.
- A precise distinction between sufficient conditions and necessary-and-sufficient characterizations of binding.
- An explicit permission-completeness axiom, with a revised dependency analysis for the moral code and fourteen-law audit.
- A common quantitative ledger with specified transitions, conservation proofs and executable tests for interacting histories.
- Corrected economic necessity claims, including the distinction between clearing safety and implementation architecture.
- A physical measurement model with independently testable consequences, or removal of the unsupported physical universality claim.
- A genuinely independent prospective evaluation with published scenarios, authenticated commitments, frozen general-purpose rules, independent translation and prespecified scoring.

The conditional mathematical paper could merit acceptance with narrowed scope before the empirical and broader policy program is completed.

### Toward a more adverse verdict

- A valid finite-history counterexample to the directedness theorem satisfying every stated interface and slot condition.
- Evidence that the reported bank, evaluator or expected answers were modified after inspection without preserving the original evaluation.
- Discovery that the original prompts systematically demand conclusions excluded by the reduced scoring criteria.
- Reproducible failures of the stated numerical or mutation checks on the complete distributed package.
- Evidence that the bookkeeping primitives silently lose or duplicate obligations when extended to the claimed quantitative histories.

The existing findings do not establish any undisclosed alteration or intentional misrepresentation.

## 7. Not checked

I inspected all eleven supplied source blocks, including the manifest, three manuscripts, five Python files, README and complete result JSON. No external sources or execution tools were used.

The following could not be verified from the room.

- **Execution and packaging.** I would need the runnable directory structure, Python environment, original blind bank and ability to execute the reproduction, mutation and manuscript-checking commands.
- **Blind-test provenance.** I would need the original bank, archival commitment receipt, frozen engine and evaluator versions, revision history, referee changelog and evidence of independent case preparation.
- **English-to-engine fidelity.** I would need every original scenario and exact question, particularly the repair amounts, multiple affected parties, conflicting promises, custody and rescue cases.
- **Physical validity.** I would need operational definitions of the proposed physical observables, independently obtained measurements and competing predictions.
- **Historical attribution.** I would need the original fourteen-law publications and the relevant references for the claimed classical positions.
- **Rendered publication quality.** No PDF or extracted PDF text was supplied. Compilation, pagination, table overflow, hyperlink resolution and rendered mathematical typography remain unchecked.
- **File integrity and auxiliary artifacts.** I could not authenticate the manifest digests, independently generated fixtures, referenced external page, film, license or referee archive.
- **Forbidden terminology compliance.** No list of prohibited strings was supplied, so exhaustive compliance cannot be certified.
