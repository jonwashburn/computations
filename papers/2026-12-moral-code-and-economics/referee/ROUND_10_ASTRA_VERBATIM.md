# Round-10 Independent Clean-Room Public Bundle Referee Report (OpenAI `gpt-6.3-astra xhigh`, `clean_room: true`)

*(Verbatim report delivered 23 Dec 2026, 9:24 PM CT.)*

---

# Round-10 independent referee report

**Disposition: `HOLD`**

All demonstrated Round-9 regressions are fixed. Two additional false acceptances remain within the requested verification boundaries.

| Verification | Result |
|---|---|
| SHA-256 manifest | PASS, 35/35 |
| Live from-scratch reproduction | PASS |
| Supplied adversarial checks | PASS, 58/58 |
| Three-manuscript checker | PASS |
| Regenerated fixtures | PASS, byte-identical |
| Independent scorecard reconciliation | PASS, 30/30 |

Live evaluation reproduced **29/30** under UBP + WCP, missing BT14, and **28/30** under UBP alone, missing BT14 and BT17.

### P1 findings

**1. TeX spacing normalization remains incomplete.**

`check_paper.py:35` correctly implements `(?![A-Za-z])`. All 18 independently tested ordinary spacing corruptions were rejected. However, the production checker accepts nested spacing arguments in all three targets:

- `-\hspace{\stretch{1}}0.25`
- `-\hspace{\stretch{1}}29 / 30`
- `-\hspace{\stretch{1}}28 / 30`

The spacing regex stops at the first closing brace.

**2. UBP-only outcome reconciliation trusts stale match flags.**

Both missed-ID lists are mandatory, duplicate-free and order-sensitive. Removal, duplication, reordering and swapped match flags were rejected.

However, swapping the predicted verdict and party between BT01 and BT17 while retaining their original `exact_match` flags passes the production checker with zero errors. The actual misses become BT01 and BT14, while the reported misses remain BT14 and BT17.

Recompute match flags from verdict-and-party equality before reconciling missed IDs.

### Scope

Reproduction and mutations ran in memory under read-only isolation. No bundle files changed.

**ROUND_10_VERDICT: `HOLD`**

Correct both demonstrated false acceptances and add regression tests before final sign-off.
