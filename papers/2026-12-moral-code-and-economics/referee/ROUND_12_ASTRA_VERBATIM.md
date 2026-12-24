<!-- Clean-room referee audit: model=gpt-6.3-astra, effort=xhigh, utc=2026-12-24T05:08:12.948823+00:00, input_sha256=263aa40586f40ad94afc7953e0454d9f8c905853ddc1c17afbaf78ca9a824d94 -->

# Referee report

## 1. Verdict

Theory / Claims Verdict: ACCEPT WITH NARROWED SCOPE  
Engineering Utility Verdict: SALVAGEABLE COMPONENT

The conditional directedness theorem, reciprocal-matrix calculations, and conditional commons proportionality theorem are sound within their stated mathematical models. The manuscript also establishes a genuine distinction between descriptive bond persistence, normative counting, and exclusionary obligation. Its most important problem is that several conclusions advertised as derived constraints require additional normative assumptions, particularly the protection of debtor survival under authorized enforcement. The executable implementation also accepts some actions that the manuscript expressly says it forbids. The reported evaluation totals agree with the supplied data, but their evidential scope is limited to the manually constructed encodings.

## 2. Claims

I distinguish mathematical proof from executable calculation. A reproducible numerical witness can support an argument without proving its generalization.

| ID | Central claim | Support | Location | Assessment |
|---|---|---|---|---|
| C1 | Accepted promises, unilateral changes of mind, and resolution can be represented by reciprocal stretches, local rotations, and inverse stretches. | IDENTIFIED | `main.tex` §1, `supplement.tex` §3 | Explicitly stipulated representation. No physical measurement or independent operational definition establishes the correspondence. |
| C2 | Price and signed skew survive left-unitary transformations, the stipulated stretch gives \(1/2\) and \(\sqrt5/2\), and inverse closure removes both. | PROVED | `supplement.tex` §3, Lemma 1 | Correct for unitary \(U\), complex \(2\times2\) matrices, and positive real stretch parameter. The numerical implementation agrees. |
| C3 | The directed interface and two dynamical rules imply exact directed performance owing, unexcused wronging, and exclusion of the four rivals. | PROVED | `main.tex` Theorem 1, `supplement.tex` §§2–3 | Correct under the full interface, history closure conventions, channel-local updates, and actor-relative repair clearance. The alternative formulation using UBP alone requires qualification. |
| C4 | Five competing laws survive the same descriptive model, identical counting can coexist with different permissions, and the bridge has the stated strict-strength relationships. | ARGUED | `main.tex` Theorems 1–2, `supplement.tex` §§2–3 | The constructions work on a suitably chosen common feasibility model. The advertised complete verification of the more general formulation is missing. |
| C5 | UBP, optional permission completeness, WCP, five-clause consent, scarcity and production constitute legitimate starting premises for the conditional analysis. | ASSUMED | `main.tex` §§1, 4, `economics.tex` §1 | Explicitly acknowledged. None of these premises is established as a necessary physical or moral truth. |
| C6 | Safe stranger rescue is independent of lower-bound UBP, and individual rescue-action permissions remain underdetermined in the stated restricted vocabulary. | PROVED | `supplement.tex` §§3, 5 | Valid elementary countermodel constructions when omission and rescue are distinct acts and permission completeness is omitted for the underdetermination result. |
| C7 | The single-step policy implements the stated boundary prohibitions and permissions, with the claimed audit of fourteen earlier laws. | ARGUED | `main.tex` §4, `supplement.tex` §5, `engine.py` | Several individual checks and audit witnesses are correct. The implementation does not enforce all advertised consent and transition conditions. |
| C8 | Scarcity, established entitlement, and production premises yield single-unit accounting, restrictions on exchange and externalities, and conditional productive delay cost. | ARGUED | `economics.tex` §§2–5 | The accounting and conditional opportunity-cost arguments are sound. Entitlement, defense exceptions, and coupled-state coverage need more precise treatment. |
| C9 | Every specified serial solvent clearing step conserves nominal claims and physical units. | ARGUED | `economics.tex` §4, `engine.py` | Correct for distinct accounts and type-compatible transfer amounts. The manuscript's unrestricted update equations are defective. |
| C10 | A debtor's survival floor remains protected even when an institution authorizes non-consensual collection. | ARGUED | `economics.tex` §4 and summary table | Does not follow from the four stated inputs. The implementation explicitly inserts the protection. |
| C11 | Anonymous nonnegative additive liability with conserved total is uniquely proportional, while alternative institutional rules produce the reported allocations. | PROVED | `supplement.tex` §4, `economics.tex` §5 | Correct for \(T>0\), \(D\geq0\), and a common additive function on the whole interval. The numerical counterexamples agree with the code. |
| C12 | The supplied encodings yield 29/30 matches with WCP and 28/30 without it, with the specified misses. | ARGUED | `main.tex` §5, `supplement.tex` §6, `blind_eval.py`, both JSON files | The finite comparison is correct by inspection. Blindness, prospective independence, and general predictive validity are separate issues. |

## 3. Problems

### P0 — The debtor survival theorem introduces an additional normative restriction

**Location:** `economics.tex` §§1, 4 and final table. `engine.py`, `eval_moral_act`, branch `seize_below_floor`.

The paper says it builds “strictly on four explicitly named inputs” and lists the following derived constraint:

> Survival floor even under authorized enforcement

E1 says only that:

> each participant has a positive viability floor.

The existence of a floor supplies a quantity. It does not establish a prohibition against crossing it.

Under unmodified UBP(a), non-consensual collection is already prohibited outside its defense exception. Adding an institutional permission for non-consensual collection requires specifying how that permission modifies UBP(a). The manuscript never supplies a rule restricting the resulting exception to above-floor collection.

For example, consider reserve \(5\), floor \(3\), matured debt \(4\), and authorized collection of \(3\). The remaining reserve is \(2\). An institutional rule permitting collection up to the matured balance can permit this transaction while retaining a positive viability floor. Nothing in E1 defines crossing the floor as imminent permanent cessation or makes every such collection an omission of safe rescue under WCP.

The code resolves the issue by inserting the missing rule directly:

```python
or (reserve - amt < survival_floor)
```

That is an implementation of a chosen normative restriction.

**Fix:** State a separate enforcement axiom defining the permitted exception, its survival limit, its debt limit, and its treatment of involuntary labor. Reclassify the survival-floor result as conditional on that axiom. Specify how the exception interacts with UBP(a).

### P0 — The executable policy does not enforce the advertised prohibition against forged sharing

**Location:** `main.tex` §4. `engine.py`, `eval_moral_act`. `blind_eval.py`, BT15, BT25 and BT26.

The manuscript says the single-step code:

> forbids taking, in-place harm at zero transfer ... threats, lies (including deceptive offers), and forged voluntary sharing

The relevant implementation is:

```python
elif act_kind in ("gift", "compete", "love_share",
                   "deliver", "repair", "rescue", "trade"):
    pass
```

Consequently, consider the following input constructed entirely from the supplied interface:

```python
c = ConsentAct(
    "A", "B", True, True, False,
    "share", 1.0, "share", 1.0
)
```

`free_yes(c)` is false because the writer is not the owner. Nevertheless,

```python
eval_moral_act("love_share", target="B", consent=c)
```

returns permission and no wronged party. Supplying no consent has the same result.

The voluntary-trade branch likewise ignores consent, and an encoded trade ignores supplied bystander damage. BT25 and BT26 succeed because the evaluator has already classified one act as `love_share` and the other as `forced_shift`.

This defeats an express single-step enforcement claim even within the deliberately narrow engineering scope.

**Fix:** Require and validate the applicable consent records inside these branches, or introduce validated action constructors with explicit preconditions. Test forged sharing, invalid trade consent, and unconsented third-party effects using the same action representation as their permitted counterparts.

### P0 — The alternative rival-exclusion package lacks the directedness premises

**Location:** `main.tex` §2, compared with `supplement.tex` §3, Theorem 1.

The main paper grants either:

> Theorem 1's 16-clause background plus `DynDecisive` and `DynClosedLoopFree`, or UBP plus closed-domain exclusivity

The supplement's actual forward proof depends critically on:

> the contrapositive of `M3`(b) forces \(\mathrm{Owes}(h^*,p,q,t)\)

It also uses L3 to derive directed wronging.

UBP(b) prohibits walking away from a live bond. UBP(c) specifies closure and repair conversion. Closed-domain exclusivity restricts counting on closed histories. These rules do not separately establish M3(b)'s constraint connecting release-induced permission changes to the existence of a directed owing predicate.

One can preserve the prohibition on idling while a performance slot is open, permit idling after release, maintain the prescribed repair conversion, and leave the separate performance-\(\mathrm{Owes}\) predicate empty. The displayed UBP clauses contain no formal predicate link excluding that interpretation.

If “performance bond” already means directed performance owing by definition, directedness has entered through that definition.

**Fix:** Retain the full interface in both formulations, explicitly identify the subset of interface axioms carried into the UBP formulation, or present the directedness of UBP bonds as a definition. The proof under the complete interface remains valid.

### P0 — The serial clearing equations are inconsistent for self-transfers

**Location:** `economics.tex` §4, “Serial Clearing Conservation and Zero Material Creation.”

The manuscript specifies \(m:P\to\mathbb N\), \(\delta\geq0\), and simultaneous updates

\[
m'(p)=m(p)-\delta,\qquad m'(q)=m(q)+\delta.
\]

There is no hypothesis \(p\neq q\). For \(p=q\), \(m(p)=5\), and \(\delta=1\), these equations demand both \(m'(p)=4\) and \(m'(p)=6\).

There is also no stated integrality condition on \(\delta\). A fractional solvent payment can leave the declared codomain.

The Python implementation uses rational balances and sequential dictionary updates. For a solvent self-transfer, its second update restores the initial balance. That behavior is coherent, but differs from the simultaneous equations as written.

**Fix:** Use a consistent number domain and write the update as

\[
m'(r)=m(r)+\delta
\bigl(\mathbf 1_{r=q}-\mathbf 1_{r=p}\bigr).
\]

Alternatively, require distinct accounts and integral transfer amounts. Add self-transfer and fractional-transfer tests.

### P1 — The competing-law verification requires more feasibility and event assumptions

**Location:** `supplement.tex` §2, introductory feasibility paragraph, M3(b), five-law constructions and non-vacuous faithfulness definition.

The listed feasibility conditions include release monotonicity. M3(b) requires equality of permissions on releases of channels carrying neither performance nor repair debt.

For \(L_{\mathrm{sil}}\),

\[
\mathrm{May}(h,e)=\mathrm{PhysCan}(h,e)
\]

and both debt predicates are identically false. Therefore M3(b) requires feasibility to be invariant under every free release.

Release monotonicity alone is insufficient. Let all ordinary acts be feasible and make one additional act feasible exactly when the history contains a free release. This satisfies the listed monotonicity requirement, empty-history delivery and idling, competition, universal idling feasibility, and wish-stripping invariance. It violates M3(b) for \(L_{\mathrm{sil}}\).

The phrase “common compatible feasibility relation” can accommodate the required stronger condition. The manuscript should specify it. Universal feasibility supplies a simple existence witness.

Other incompletely formalized items include:

- The transitions for fungible bystander delivery and personal performance.
- The meaning of “mirror-reversal fails closure.”
- The precise repair-liveness transition definitions for the bare and reliance-triggered laws.
- What a single delivery or deadline does when multiple accepted slots share one \((p,q,t)\) channel.
- The promised explicit contrast witnesses for full non-vacuous realization.

The uniqueness requirement for faithful candidates is also much less substantive than it sounds. Holding the other fields fixed, emergency stripping and L3 already determine any candidate \(R\):

\[
R(h,p,q,t)
\iff
\mathrm{Wrongs}(\operatorname{strip}_p(h),
                \mathrm{idle}(p),q,t).
\]

This observation supports uniqueness under the intended substitution semantics. It gives no independent grounding for directedness.

**Fix:** Supply explicit transition definitions and a concrete common feasibility model. Verify each law against the clauses, including the contrast witnesses, and state the exact candidate-substitution convention.

### P1 — The directedness theorem needs its history conventions collected as hypotheses

**Location:** `supplement.tex` §§2–3.

The proof successfully uses the following conditions:

- Finite histories have finite open performance support.
- Emergency stripping removes the relevant active emergency and preserves target owing and price.
- All outstanding repairs for the actor can be discharged by finite history extensions preserving performance owing and prices.
- Appending repairs and releases does not reactivate that actor's emergency.
- Other-channel releases preserve target owing and price.
- A free channel release closes every relevant open slot and creates no repair.
- Zero repair in `DynClosedLoopFree` refers to the actor whose idling is evaluated.

These conditions are distributed across the definitions, event conventions, and proof. Some are stronger than ordinary physical feasibility, since the proof constructs counterfactual extensions without checking whether the repair and release actions are physically available.

This is legitimate for unrestricted formal histories. A restriction to realizable histories would need a closure theorem.

**Fix:** Collect the history-extension properties in a formal hypothesis block. Make the actor-relative quantifier in closed-domain exclusivity explicit.

### P1 — Several ledger and audit claims exceed the implemented state model

**Location:** `supplement.tex` §§2, 5. `main.tex` §4. `economics.tex` §2. `engine.py`, `EconomyState` and repair helpers.

The supplement says:

> the quantitative multi-unit ledger in the economics paper tracks exact-amount balances

The economics paper also acknowledges:

> Unifying all quantitative multi-event state transitions into one coupled transition system remains open work

The supplied `EconomyState` stores owners, reserves and monetary claims. It has no live performance balances, repair balances, breach history, directed wronging records, or release identifiers.

The deadline conversion helper returns an amount. It does not extinguish a performance balance, create a linked creditor balance, or prevent repeated conversion. The taking branch does not itself produce the corresponding repair balance.

Consequently, the suite does not establish V1, V3 or V12 as quantitative transition invariants. The examples involving partial release and non-double-crediting are stipulated ledger behavior.

V5 has a related issue. UBP(d) grants permission when no defect fires. A separate rule specifying which events can initialize debts is needed to derive zero return debt from a completed unconditional gift. BT13 supplies `live_promise_to_target=False` directly.

There is an additional ambiguity in the whole-member example. Moving one physical unit and three reserve units opens a repair balance of one. The manuscript does not specify how the reserve loss enters the repair accounting.

**Fix:** Distinguish stipulated ledger invariants, illustrated examples, and implemented state transitions. Define the debt-initialization and repair-valuation conventions. Restrict the verification claims accordingly.

### P1 — The evaluation measures manually encoded outcomes, with several conclusions supplied upstream

**Location:** `main.tex` §5, `supplement.tex` §6, `blind_eval.py`, `BLIND_TEST_V1.json`.

The manuscript commendably discloses case-specific manual encoding. The implementation nevertheless limits the strength of the reported evaluation considerably.

`evaluate_case` branches on `case["id"]`. Neither the scenario text nor the supplied structural reason determines its primitive inputs. Changing a scenario while retaining its ID leaves the prediction unchanged.

Specific cases illustrate the resulting limitation.

| Case | What the evaluator supplies |
|---|---|
| BT01–BT02 | Live performance obligation as a Boolean input. |
| BT03 | Successful release followed by an explicitly false liveness flag. |
| BT07 | One unit of unpaid principal, without deriving the replacement expense. |
| BT09 | The repair cost as an input to the damage and repair calculations. |
| BT13, BT16 | Absence of a repayment promise. |
| BT21 | A projection onto C, although the engine also reports B as wronged. |
| BT22 | The full advance as unpaid principal, without evaluating the refund clause. |
| BT23 | Patienthood tested through a hypothetical damage event. |
| BT24 | Damage by A to C, although the question concerns the conduct of both contracting parties. |
| BT27 | A's ownership supplied in advance, with transfer validity evaluated as a consent check. |
| BT28 | C assigned by the evaluator as the party associated with a failed payment. |
| BT29 | An illustrative reserve and floor, together with an expressly programmed collection restriction. |
| BT30 | The already determined excess-withdrawal vector. |

These encodings are useful regression examples. They do not independently establish the correctness of the underlying translations.

The two exact repair amounts remain acknowledged gaps. BT23 genuinely matches the question about patienthood, and the separate pain-relief gap is correctly identified.

**Fix:** Preserve the current score as a retrospective encoded regression result. For prospective validation, freeze a common scenario schema, independently encode cases without access to their answers, and score the complete requested outputs, including amounts and multiple responsible parties.

### P1 — Maturity and rescue efficacy remain incomplete action conditions

**Location:** `engine.py`, `eval_moral_act`. `main.tex` §5. `blind_eval.py`, BT14 and BT17–BT18.

BT14 is an acknowledged implementation failure. A live debt and an immediately due payment are different predicates. The same issue affects any prospective use of the engine for time-dependent obligations.

The rescue branch also has no separate test for effective rescue feasibility. It checks:

```python
target_facing_cessation and safe_for_actor
```

A proposed intervention can be harmless to the actor yet incapable of preventing death. WCP expressly requires that the actor can prevent cessation.

**Fix:** Separate obligation existence, maturity, abandonment and overdue status. Add an explicit rescue-efficacy condition or document that the supplied safety flag requires established feasible prevention.

### P1 — Property custody and entitlement require an explicit connection

**Location:** `economics.tex` §§1–3.

E1 defines `owner` as the unique current custodian. The property proposition subsequently treats that person as the holder of the relevant consent right.

Single custody alone establishes a partition. It does not determine whether the custodian possesses authority to alienate the unit or exclude its titleholder.

The manuscript acknowledges bailment as an institutional issue. The proposition should reflect that qualification directly. It should also preserve UBP's defense exception when stating that unconsented taking is forbidden.

**Fix:** Introduce a separate entitlement relation or stipulate that custody and entitlement coincide in the restricted model. State the ordinary non-defense conditions explicitly.

### P1 — Reproduction and numerical verification claims need tighter limits

**Location:** `README.md`, `reproduce.py`, `check_paper.py`, `test_mutations.py`, `engine.py`.

There are several distinct coverage issues.

1. **Floating-point arithmetic.** The engine describes “deterministic exact arithmetic (fractions / floats verified).” Matrix calculations use floating point with tolerances. Consent amounts use direct floating-point equality. For example, two mathematically equal amounts constructed as `0.1 + 0.2` and `0.3` can fail that equality test.

2. **Model-domain failures.** `commons_proportional_shares` returns all-zero shares for positive damage and zero allocation base. The manuscript correctly explains that conservation is impossible in this case. The engine should signal that the requested allocation is undefined.

3. **Fresh execution.** `reproduce.py` imports the engine and evaluator before copying the source snapshot. The copied sources are used by the mutation subprocess. The main calculations continue to use the original imports. The advertised protection against stale intermediates is stronger than this implementation establishes.

4. **Verification coverage.** The checker validates selected printed numbers and patterns. It does not establish formula equivalence. For instance, changing the symbolic numerator of the skew expression while retaining the required decimal approximation need not cause rejection. The README appropriately acknowledges the regex checker's general limitation.

5. **Directory layout.** The supplied manifest presents `test_mutations.py`, the bank and manuscripts as flat filenames. The runner expects `tests/test_mutations.py` and searches `blind/` directories for the bank. The documented commands require the intended directory structure.

The mutation suite contains the stated 54 manuscript mutations and nine additional structural rejection checks by inspection. I could not establish that every test actually passes.

**Fix:** Use exact monetary representations, enforce mathematical preconditions, execute the complete calculation from the isolated snapshot, and distribute an explicitly documented runnable directory tree. Describe numerical verification as tolerance-based where applicable.

### P1 — Provenance tags mix inputs, calculations and logical consequences

**Location:** `supplement.tex` §§1, 5, `README.md`, `reproduce.py`, `reproduced_results.json`.

The claimed four non-overlapping provenance categories are applied inconsistently.

- The stipulated choice \(r_0=\varphi^2\) is included in a JSON block tagged `[Calculated]`. Its numerical evaluation is calculated. Its selection is a model input.
- V13* is tagged `[Calculated]` in the supplement's audit and generated table, although uniqueness is an analytical consequence of an additional assumed symmetry.
- The statements that discrete golden rungs are unforced are model-comparison claims. The accompanying numerical examples alone do not establish all such independence claims.
- Audit classifications in `reproduce.py` are literal table entries. They are not generated by a verification procedure for fourteen general laws.
- The survival-floor restriction lacks an appropriate additional normative-input tag.

**Fix:** Separate premises, derived theorems, numerical witnesses, and hand-authored classifications in both the manuscript and generated output. Maintain independent provenance for the benchmark inputs and selected policy rules.

### P2 — Terminology occasionally suggests more physical content than has been established

**Location:** `main.tex` title and conclusion, `supplement.tex` §§2–3.

The title asks what “Exchange Physics Forces in Morality.” The body expressly says:

> stipulated as a mathematical model here; no empirical measurement of the matrix state is reported

The conclusion's physical framing should remain consistent with that qualification.

The event-indexed matrix product supplies an algebraic representation. The sources do not define a physical connection, measurable transport process, or independent operational meaning of the proposed holonomy.

The description of the interface as “neutral” is also unfortunate. L1, L2, L3, M3 and M4 already impose substantive normative relationships.

Finally, \(B(r)\) is a diagonal reciprocal stretch. Calling it a “shear” in the supplement is geometrically inaccurate.

**Fix:** Use conditional-model language consistently, call the interface an assumed directed interface, and use “stretch” throughout.

### P2 — Citation and release-package cleanup

**Location:** All three manuscripts and `README.md`.

The monotone Cauchy argument and Shapley construction receive identifiable attribution in the supplement. I found no basis for accusing the manuscript of presenting those standard results as original discoveries.

The economics paper includes bibliography entries for Cauchy and Shapley without corresponding explicit citation commands in its discussion. Its distributed-clearing necessity assertion would benefit from a short formal argument or a relevant citation.

`extraIdleCountsLaw`, list-constructor syntax and similar names retain implementation-oriented terminology. The README and manuscripts also refer to an external referee changelog, interactive page, film and other release materials absent from the supplied sources.

I found no explicit Lean or AI-assistant attribution in the supplied manuscripts, and no unresolved LaTeX citation key by inspection. No list of forbidden brand strings was supplied.

**Fix:** Add the relevant citation commands, explain or replace implementation-specific names, and ensure release references point to included materials.

## 4. What is solid

### 4.1 Reciprocal stretch and unitary invariance — independent calculation

For \(r>0\),

\[
B(r)=
\begin{pmatrix}
\sqrt r&0\\
0&1/\sqrt r
\end{pmatrix},
\qquad
B(r)^\dagger B(r)=
\begin{pmatrix}
r&0\\
0&r^{-1}
\end{pmatrix}.
\]

The determinant is \(1\). Hence

\[
\operatorname{price}(B(r))
=\frac{r+r^{-1}}2-1,
\]

and

\[
\operatorname{bondSkew}(B(r))
=\frac{r-r^{-1}}2.
\]

For \(r_0=(3+\sqrt5)/2\), rationalizing the reciprocal gives

\[
r_0^{-1}=\frac{3-\sqrt5}{2}.
\]

Therefore

\[
r_0+r_0^{-1}=3,\qquad
r_0-r_0^{-1}=\sqrt5.
\]

Substitution yields

\[
J(r_0)=\frac32-1=\frac12,
\qquad
D(r_0)=\frac{\sqrt5}{2}
=1.11803398875\ldots
\]

For any unitary \(U\),

\[
(UM)^\dagger(UM)
=M^\dagger U^\dagger UM
=M^\dagger M.
\]

Both diagonal entries and the trace are unchanged. Right-unitary price invariance follows from

\[
\operatorname{Tr}(V^\dagger M^\dagger MV)
=\operatorname{Tr}(M^\dagger MVV^\dagger)
=\operatorname{Tr}(M^\dagger M).
\]

Right multiplication by \(W(\pi/2)\) exchanges the column norms, reversing the signed skew.

Finally,

\[
B(r_0)B(r_0^{-1})=I
\]

and consequently

\[
UB(r_0)B(r_0^{-1})=U.
\]

The residual unitary has trace of its Gram matrix equal to \(2\), giving price zero. Its two Gram diagonal entries equal one, giving skew zero.

**Every sign, factor and normalization holds.** The supplied numerical fixtures agree.

Under the stipulated event dynamics, if \(N\) slots remain open on a channel, then

\[
\Delta J_{\mathrm{loop}}=\frac{N}{2}.
\]

Thus positivity is exactly equivalent to qualitative liveness. The directedness proof requires only that equivalence and the stipulated channel-closure behavior. The golden-ratio scale is unnecessary for that proof.

### 4.2 Conditional directedness — independent reconstruction

Fix a finite history \(h\), actor \(p\), counterparty \(q\), and term \(t\).

**Step 1.** Strip active emergencies on \(p\). O5(i) preserves the target owing predicate and channel prices.

**Step 2.** Discharge the actor's finitely many remaining repair channels. O5(iii) preserves performance owing and prices and prevents new repair channels from appearing. The event convention preserves the absence of emergency.

**Step 3.** Append releases for every open performance channel other than \((p,q,t)\). Finiteness ensures this construction terminates. M6 preserves the target owing predicate. The slot-update convention preserves target price and extinguishes the other prices.

Call the resulting history \(h^*\).

**Step 4.** Suppose the target price is positive. Decisiveness gives

\[
\neg\mathrm{May}(h^*,\mathrm{idle}(p)).
\]

Release the target channel. The new history has zero performance price everywhere for \(p\), and zero repair.

Closed-domain exclusivity gives zero count against idling. O6 establishes physical availability. L2 consequently gives permission.

**Step 5.** M3(b) says that, in the absence of both performance owing and repair owing on the released channel, permission would have been unchanged.

Permission changed, and repair owing was absent. Therefore

\[
\mathrm{Owes}(h^*,p,q,t).
\]

The preserved predicates give \(\mathrm{Owes}(h,p,q,t)\).

**Step 6.** Conversely, suppose the target is owed and has zero price. Perform the same reductions. Every channel now has zero price, every relevant repair has been discharged, and the actor has no emergency.

Exclusivity, O6 and L2 imply permission. L1 implies prohibition. This is a contradiction.

Hence

\[
\mathrm{Owes}(h,p,q,t)
\iff
\Delta J_{\mathrm{loop}}(h,p,q,t)>0.
\]

**Step 7.** On the original non-emergency history, L1 establishes prohibition and L3 establishes directed wronging.

The argument is valid. In particular, stripping emergencies before the release argument and discharging repairs avoid two genuine potential confounders.

The decisive directedness assumption is M3(b), together with L3 for wronging. The proof does not extract the identity of the creditor from the sign of the matrix skew.

The stated equivalence between DPPA and universal \(\mathrm{ELive}\Rightarrow\mathrm{Owes}\) also holds. Emergency stripping and L3 prove one direction. O6, M5 and L3 prove the other.

### 4.3 The qualitative separation constructions

Take a common universally feasible action model with channel-local releases and the intended event updates.

On the unrelied-on open history \(W\), the laws give the following values for the relevant actor and act.

| Law | Owes | Counts against idling | May idle |
|---|---:|---:|---:|
| \(L_{\mathrm{dir}}\) | 1 | 1 | 0 |
| \(L_{\mathrm{rel}}\) | 0 | 0 | 1 |
| \(L_{\mathrm{imp}}\) | 0 | 1 | 0 |
| \(L_{\mathrm{weak}}\) | 0 | 1 | 1 |
| \(L_{\mathrm{sil}}\) | 0 | 0 | 1 |
| \(L_{\mathrm{inc}}\) | 0 | 1 | 1 |

A relied-on live promise separates the reliance law from silence and the inclusive law from weak counting.

The inclusive construction copies both counting predicates from the directed law. Reliance-triggered performance and repair are subsets of their bare-promise counterparts under the intended transitions. Consequently, the prohibitions inherited from the reliance law still satisfy the relevant counting implications.

This establishes the important logical point that identical Boolean counting predicates need not determine permission.

The strict-strength witnesses also work on this explicit feasibility model:

- The impersonal law satisfies decisiveness while lacking directed performance owing.
- Adding an extraneous count against idling after an idle event preserves the directed law's obligations and permissions while violating closed-domain exclusivity.

The missing formal details identified in Section 3 prevent treating the broader presentation as a complete model verification.

### 4.4 WCP independence

Under lower-bound UBP(a)–(c), take an omission of safe stranger rescue that crosses no existing boundary and abandons no pre-existing bond.

One policy can permit this omission and assign no directed wrong. Another can prohibit it and assign a directed wrong to the endangered participant. Both can retain identical boundary and repair rules.

That is a valid independence witness.

The V11 construction also establishes restricted syntactic underdetermination when rescue actions and omissions are distinct event classes and no completeness axiom prevents additional restrictions. It supplies no general solution to competing rescue obligations. The supplement accurately acknowledges this limit.

### 4.5 Commons proportionality — independent proof

The hypotheses are \(T>0\), \(D\geq0\), a common function

\[
g:[0,T]\longrightarrow[0,\infty),
\]

additivity whenever the sum remains in the domain, and \(g(T)=D\).

First,

\[
g(0)=g(0)+g(0)
\]

implies \(g(0)=0\).

For each positive integer \(m\), repeated addition gives

\[
m g(T/m)=g(T)=D.
\]

Thus

\[
g(kT/m)=kD/m
\]

for integers \(0\leq k\leq m\).

For \(0\leq a\leq b\leq T\),

\[
g(b)=g(a)+g(b-a)\geq g(a),
\]

so \(g\) is monotone.

For \(x<T\), set \(k=\lfloor mx/T\rfloor\). Then

\[
\frac{kT}{m}\leq x<
\frac{(k+1)T}{m}.
\]

Both grid points lie in the domain. Monotonicity implies

\[
\frac{kD}{m}\leq g(x)\leq\frac{(k+1)D}{m}.
\]

The same bounds hold for \(Dx/T\). Consequently,

\[
\left|g(x)-\frac{D}{T}x\right|\leq\frac{D}{m}
\]

for every positive integer \(m\). The difference must be zero. At \(x=T\), the conclusion follows directly from conservation. The case \(D=0\) follows from the same inequalities.

**The proof is complete.** No continuity, differentiability, measurability or integrability assumption is missing. Nonnegativity supplies the needed regularity through monotonicity.

### 4.6 Commons numerical examples and Shapley calculation

For the aquifer,

\[
T=8+4+2=14,\qquad 14-10=4,
\]

and

\[
\frac{420}{14}=30.
\]

The proportional allocation is therefore

\[
30(8,4,2)=(240,120,60).
\]

Sequential excess increments are \(0,2,2\). Multiplying by \(105\) gives

\[
(0,210,210).
\]

Both allocations sum to \(420\).

For the two-player threshold game,

\[
v(\varnothing)=0,\quad v(A)=1,\quad
v(B)=0,\quad v(AB)=2.
\]

Averaging marginal contributions yields

\[
\phi_A=\frac{1+(2-0)}2=\frac32,
\qquad
\phi_B=\frac{0+(2-1)}2=\frac12.
\]

Proportional attribution gives \((12/7,2/7)\).

After splitting the withdrawal of six into two withdrawals of three, the only positive two-player coalition consists of the two larger players and has value one. The grand coalition has value two.

For either larger player, the Shapley contribution is

\[
\frac16(1)+\frac13(2)=\frac56.
\]

For the smaller player it is

\[
\frac13(2-1)=\frac13.
\]

The combined split liability is \(5/3\), exceeding \(3/2\) by \(1/6\).

Every reported fraction agrees with `reproduce.py` and `reproduced_results.json`. The example establishes sensitivity to splitting. Selecting the allocation base remains a separate institutional decision.

### 4.7 Other checked calculations and engineering results

- **Convexity.** For real \(u\), \(J(e^u)=\cosh u-1\), with second derivative \(\cosh u>0\). The numerical comparison \(2J(2)=0.5<1.125=J(4)+J(1)\) is correct.
- **Log-ratio comparison.** \(J(10)=4.05\) and \(|\ln10|\approx2.302585\) agree with the fixtures.
- **Settlement order.** Applying one unit to dues \([2,2]\) gives FIFO \([1,2]\) and LIFO \([2,1]\). Both preserve residual total three.
- **Standing formula.** Direct substitution gives \(v_4(5,0,0)=(0,0)\).
- **Expected harm.** For \(0<p\leq1\) and \(h>0\), \(ph>0\). The supplied example gives one.
- **Single custody.** A total function from a finite resource set to a finite participant set partitions the resources into disjoint fibers. The sum of fiber cardinalities is exactly the number of units.
- **Productive delay cost.** The supplied strict marginal-product inequality yields a positive arithmetic difference if the counterfactual production opportunity is feasible. E2 alone does not guarantee such an opportunity, as the manuscript acknowledges.
- **Non-canceling damage.** The damage branch detects either positive loss independently. The example with capability loss one and resource loss minus one remains prohibited.
- **Evaluation arithmetic.** I compared the thirty expected verdicts and assigned parties with the supplied full and WCP-disabled result arrays and the supplement's scorecard.

| Configuration | Matches | Misses | Missed IDs |
|---|---:|---:|---|
| UBP + WCP | 29/30 | 1 | BT14 |
| WCP disabled | 28/30 | 2 | BT14, BT17 |

The evaluator computes aggregate totals from case comparisons. I found no hardcoded aggregate score replacing that calculation and no numerical discrepancy between the reported totals and the supplied result arrays.

## 5. Confidence

These probabilities concern the claims as formulated in Section 2. For explicitly assumed inputs, confidence concerns their status as disclosed premises. No numerical probability of their universal moral truth can be justified from these sources.

| Claim | Probability | Reason |
|---|---:|---|
| C1 | 100% as a stipulated correspondence | The mapping is explicitly defined. Its physical validity remains unmeasured. |
| C2 | 99.99% | Direct matrix calculation establishes every stated invariant and numerical factor. |
| C3 | 99.8% | The complete-interface proof survives independent reconstruction with its stated event conventions. |
| C4 | 94% | Explicit suitable models support the separation claims, although general compatibility and witness verification need completion. |
| C5 | 100% | The listed premises are expressly introduced as inputs. |
| C6 | 99.5% | The two-policy constructions establish independence in the restricted vocabulary. |
| C7 | 1% | The forged-sharing counterexample directly contradicts the advertised executable coverage. |
| C8 | 92% | The restricted economic arguments are elementary and largely valid, with unresolved entitlement and state-model qualifications. |
| C9 | 0% as universally formulated | A positive self-transfer contradicts the simultaneous update equations. |
| C10 | 1% | The asserted enforcement restriction requires an additional normative premise. |
| C11 | 99.99% | The additive-function proof and every reported numerical allocation check out. |
| C12 | 99.9% | The recorded cases and evaluator branches support the reported encoded totals by inspection. |

**Confidence in the work as a whole: 0%.**

Here “the work as a whole” means the conjunction that every advertised theorem follows on its stated domain and the executable reference enforces every expressly claimed single-step restriction. Explicit counterexamples disprove that conjunction. This assessment leaves substantial confidence in the narrower mathematical results identified above.

## 6. What would change my mind

### Toward acceptance

1. Correct the clearing domain and self-transfer equations.
2. State the enforcement exception and its survival restriction as additional normative inputs, or prove the restriction from a sufficiently explicit existing premise.
3. Retain the necessary directed-interface clauses in every formulation of the rival-exclusion result.
4. Supply a complete history transition specification and explicit witnesses for all competing laws.
5. Make consent validation part of the relevant executable action paths and add adversarial tests exercising those paths.
6. Separate implemented ledger invariants from stipulated accounting conventions and numerical examples.
7. Conduct a prospective evaluation with frozen, independently prepared encodings, complete target outputs, and independently documented provenance.

A physical interpretation would become substantially more persuasive if the authors specified an independently measurable bond-state observable, a measurement protocol, and predictions distinguishing the matrix representation from a simple binary obligation register.

### Toward rejection of the remaining mathematical core

I would revise the narrower positive assessment if supplied with any of the following:

- A history satisfying the complete directed interface, the stated extension properties and both dynamical rules while violating the claimed owing equivalence.
- A demonstration that the intended non-vacuous witness requirements are mutually inconsistent with the interface.
- A nonnegative additive liability function satisfying all stated interval and conservation hypotheses while differing from proportional allocation.
- A reproducible discrepancy between the supplied executable branches and the recorded numerical outputs.

A negative empirical result for the proposed physical bond representation would weaken that identification. It would leave the algebraic invariance lemma intact.

## 7. Not checked

I read the supplied manifest, all three TeX manuscripts, all five Python files, the README, the complete scenario bank, and both result arrays in `reproduced_results.json`.

The following could not be established from the supplied material:

- **Execution and compilation.** No execution environment or compiled PDF was supplied. I could not run the Python suite, establish actual mutation-test success, compile the manuscripts, or inspect rendered pagination and tables.
- **File integrity.** The bank digest printed in the results agrees textually with the manifest. I could not independently recompute the file digests from original byte-preserving files.
- **Blindness and chronology.** Establishing the claimed sealing and independence would require the original archival receipt, evidence of evaluator and model versions, the evaluation protocol, and the referenced revision history.
- **Earlier moral laws.** The supplement provides self-contained audited statements. Comparison with the original fourteen-law publication would require that publication.
- **Release completeness.** The separate `fixtures.json`, referee directory, changelog, license file, interactive materials and original directory tree were not supplied.
- **Bibliographic accuracy and originality.** External publications were unavailable. I could check internal citation targets and visible attribution, but could not establish priority or independently verify bibliographic details.
- **Physical interpretation.** No independent measurements of the proposed bond matrices, reciprocal parameter, interiority assumption or physical exchange dynamics were supplied.
- **Empirical moral validity.** The scenario labels express selected judgments. Establishing their broader representativeness would require independently obtained judgments and a documented sampling procedure.
