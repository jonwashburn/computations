# Round-7 Independent Clean-Room Public Bundle Referee Report (OpenAI `gpt-6.3-astra xhigh`, `clean_room: true`)

*(Verbatim report delivered 23 Dec 2026, 9:11 PM CT.)*

---

# Round 7 independent clean-room referee report

**Final disposition: `HOLD`**

The BT09 repair rule and V11 scope corrections succeed. One P1 checker defect and one P2 publication defect remain open.

I audited exclusively the supplied bundle. Executable reproduction and adversarial modifications ran in memory. No bundle files were changed.

## Verification results

| Verification | Round 7 result |
|---|---|
| SHA-256 manifest | PASS, 32/32 |
| Independent blind-bank checksum | PASS |
| Executable reproduction | PASS |
| Supplied manuscript corruptions | PASS, 34/34 rejected |
| Production subset rejection | PASS |
| Round-6 demonstrated corruptions | PASS |
| Actual three-manuscript checker | PASS |
| Compiled PDF scorecard | PASS, 30/30 |
| Regenerated webpage fixtures | PASS, byte-identical |
| Webpage controls and offline fallback | PASS |
| Film defense exception and unit conservation | PASS |
| Page-one definitions and PDF overflow | PASS, 16/16 pages |

## Findings

### P1 — CLOSED — BT09 repair duty

`engine.py:133–137` implements explicit damage-to-repair conversion consistent with Definition 1(c) on physical page 1. `blind_eval.py:70–79` requires both wronging and prohibited idling on the resulting repair balance.

Independently disabling either condition eliminates the BT09 match. All 64 additional damage, consent and excuse combinations passed.

The unsupported “27 fully derived” characterization is removed from current presentation materials. The reproduced scores are correctly qualified.

- **UBP + WCP:** 29/30 encoded matches, missing BT14.
- **UBP alone:** 28/30, missing BT14 and BT17.

BT07 and BT09 retain their explicit reimbursement-formula caveats.

### P1 — OPEN — Checker false acceptances

Every specified Round-6 corruption is rejected, and README line 3 is appropriately narrowed. However, the following additional corruptions **passed** against the actual manuscripts and reproduced results.

| Deliberate corruption | Result |
|---|---|
| V14 probability `- 0.25` | Accepted |
| Overdraw `14 - 10 = 4\times2` | Accepted |
| Overdraw `14 - 10 = 4\cdot 2` | Accepted |
| Negative abstract score `-29 verdict-and-party matches` | Accepted |
| Contradictory BT01 in a second `longtable` | Accepted |
| Empty `cases_ubp_only` result array | Accepted |

The first two are typographically equivalent to rejected Round-6 corruptions. The numerical boundary repair therefore remains incomplete.

Sources include `check_paper.py:43–44,70–77,89,139–152`.

**Required correction:** Validate complete mathematical expressions, enforce scorecard uniqueness across tables, validate both result arrays and add regression tests.

### P1 — CLOSED — V11 rescue scope

The manuscripts, webpage fallback and generated fixtures consistently restrict V11 to individual rescue-action permission underdetermination.

`supplement.tex:171` explicitly distinguishes WCP’s `omitRescue` constraint from a multi-target rescue-capacity scheduler. The stronger scarce-rescue result is no longer advertised.

### P2 — PARTIALLY CLOSED — Prose and publication qualifications

The following corrections pass.

- `main.tex:68` includes closed-domain exclusivity.
- `supplement.tex:73` separately establishes the `ignoreRepair` implication.
- `supplement.tex:98` restricts shear initialization to performance offers.

Unreferenced publication labels remain visible.

| Location | Residual wording |
|---|---|
| `main.tex:84`, compiled PDF page 3 | “published omitted deception” |
| `reproduce.py:174,179` | “Published standing formula” and “published omitted deception” |
| `fixtures.json:67,98` | Both labels |
| `index.html:220,225` | Both offline fallback labels |

Remove these labels or supply bibliographic identification. Regenerate the affected artifacts and manifest.

## Visual and integrity confirmation

Both definitions remain complete on physical page 1. All 7,682 extracted PDF word boxes lie within page boundaries. Independent raster inspection confirms zero page-edge overflow.

The film remains 84 seconds, 1920×1080, 24 fps and silent. All 288 Movement 6 frames preserve synchronized unit counts totaling nine.

Historical blind-bank sealing time remains independently unauthenticated. The read-only environment permitted in-memory reproduction without an on-disk output-directory run.

**ROUND_7_VERDICT: `HOLD`**

Clearance requires resolving the remaining checker false acceptances and unsupported publication labels.
