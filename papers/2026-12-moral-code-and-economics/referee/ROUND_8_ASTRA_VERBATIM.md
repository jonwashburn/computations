# Round-8 Independent Clean-Room Public Bundle Referee Report (OpenAI `gpt-6.3-astra xhigh`, `clean_room: true`)

*(Verbatim report delivered 23 Dec 2026, 9:16 PM CT.)*

---

# Round 8 independent clean-room referee report

**Final disposition: `HOLD`**

All six demonstrated Round 7 corruptions are rejected. The publication wording is corrected. However, equivalent corruptions still pass the production checker.

## Verification results

| Verification | Round 8 result |
|---|---|
| SHA-256 manifest | PASS, 33/33 |
| Independent blind-bank checksum | PASS |
| Live reproduction | PASS |
| Manuscript corruption rejections | PASS, 39/39 |
| Production subset rejection | PASS |
| Empty `cases_ubp_only` rejection | PASS |
| Combined regression checks | PASS, 41/41 |
| Actual three-manuscript checker | PASS |
| Compiled PDF scorecard | PASS, 30/30 |
| Regenerated webpage fixtures | PASS, byte-identical |
| Offline fallback | PASS, all 14 laws |
| Page-one definitions | PASS, both complete |
| PDF overflow | PASS, 16/16 pages |

Live evaluation reproduced **29/30** under UBP + WCP, missing BT14, and **28/30** under UBP alone, missing BT14 and BT17.

## Findings

### P1 | OPEN | Checker boundaries

The checker correctly rejects `- 0.25`, `4\times2`, `4\cdot 2`, `-29`, the original contradictory second `longtable`, and an empty `cases_ubp_only` array.

Independent mutations against the actual manuscripts and reproduced results exposed these remaining false acceptances.

| Deliberate corruption | Result |
|---|---|
| V14 negative probability with two spaces after the minus sign | Accepted |
| V14 negative probability with a newline after the minus sign | Accepted |
| Negative abstract score with two spaces after the minus sign | Accepted |
| Supplement scores `-29 / 30` and `-28 / 30` | Accepted |
| Overdraw `4\,\times2` and `4\,\cdot 2` | Accepted |
| Contradictory BT01 in a second `\begin {longtable}` | Accepted |
| Swapped BT01/BT17 UBP-only outcomes preserving aggregate totals but contradicting the reported missed IDs | Accepted |

Relevant locations include `check_paper.py:45–46,76–86,102,152–160`.

**Required correction:** Normalize mathematical spacing, validate signed expressions consistently, recognize equivalent table delimiters, and reconcile each result array with its reported missed IDs. Add regression tests for these cases.

### P2 | CLOSED | Publication wording and presentation

The unsupported publication labels are removed from all five requested artifacts. The remaining internal function identifier and the webpage’s `NOT PUBLISHED` draft notice make no publication assertion.

Both definitions match their manuscript source completely on physical page 1. All 7,683 extracted PDF word boxes remain within page boundaries. Independent raster inspection confirms zero page-edge overflow across all 16 pages.

## Scope

I audited exclusively the supplied bundle. Reproduction and adversarial modifications ran in memory because the workspace is read-only. No bundle files changed. Historical blind-bank sealing time remains independently unauthenticated.

**ROUND_8_VERDICT: `HOLD`**

The exact Round 7 regressions pass. Sign-off remains withheld because equivalent checker false acceptances persist.
