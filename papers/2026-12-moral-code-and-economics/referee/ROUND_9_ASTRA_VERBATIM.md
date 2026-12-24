# Round-9 Independent Clean-Room Public Bundle Referee Report (OpenAI `gpt-6.3-astra xhigh`, `clean_room: true`)

*(Verbatim report delivered 23 Dec 2026, 9:21 PM CT.)*

---

# Round 9 independent clean-room referee report

**Final disposition: `HOLD`**

All demonstrated Round-8 corruptions are rejected. Two reproducible P1 checker gaps remain.

## Verification results

| Verification | Result |
|---|---|
| SHA-256 manifest | PASS, 34/34 |
| Independent blind-bank checksum | PASS |
| Live reproduction | PASS |
| Supplied adversarial checks | PASS, 50/50 |
| Specific Round-8 regressions | PASS |
| Actual three-manuscript checker | PASS |
| Independent scorecard reconciliation | PASS, 30/30 |
| Regenerated fixtures | PASS, byte-identical |

Live evaluation reproduced **29/30** under UBP + WCP, missing BT14, and **28/30** under UBP alone, missing BT14 and BT17.

## P1 findings

**1. Mathematical spacing normalization remains incomplete.**

The production checker accepts these corruptions in the actual manuscripts.

- `-\quad0.25` and `-\qquad0.25`
- `-\quad29 / 30` and `-\quad28 / 30`

At `check_paper.py:34`, the regex word boundary prevents recognition of `\quad` and `\qquad` immediately before digits. These are valid TeX control-word boundaries.

**2. Exact missed-ID reconciliation remains conditional.**

At `check_paper.py:93,108,179`, independent production-mode mutations established that the checker accepts:

- Removal of either missed-ID list.
- Duplicate `BT17` in `ubp_only_missed_ids`.
- Swapped BT01/BT17 UBP-only outcomes with the corresponding missed-ID list removed, preserving 28/30 while contradicting the manuscript.

Both lists must be mandatory and duplicate-free, with exact reconciliation against their respective case arrays.

## Scope and disposition

The three unchanged manuscripts pass without regression. Reproduction and mutations ran in memory under read-only isolation. No bundle files changed.

**ROUND_9_VERDICT: `HOLD`**

Correct both remaining P1 boundaries and add regression tests for the demonstrated false acceptances before sign-off.
