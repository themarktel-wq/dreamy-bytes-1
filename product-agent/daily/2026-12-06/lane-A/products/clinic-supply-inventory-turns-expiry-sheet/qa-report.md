# QA report: Clinic Supply Inventory Turns and Expiry Sheet (admin only) (d20261206-A03)
Date: 2026-12-06. Everything under Tested was actually run.

## Tested
- LibreOffice headless recalculation compared with an independent Python model (`qa/v03.py`): 3,118 formulas, 0 formula errors, 385 checks, 0 failed: per item value, annual cost, days on hand, reorder, days to expiry, expiry and overstock flags, margin; per category count, value, annual cost, turns, days on hand and flag counts; totals; the order of the expiring, overstocked and reorder lists.
- Edge file (`qa/edge03.py`): the spec example value 400 and annual cost 2,400 gives 6 turns and 60 days on hand; an item with no usage has no days on hand; zero price has no margin; expired yesterday, expiring today and exactly at the window edge flag correctly and sort by days left; blank rows stay blank; no errors.
- Functions used (INDEX/MATCH, RANK, SUMIFS, COUNTIFS, IFERROR) exist in Excel and Google Sheets; no dynamic arrays.

## Not tested
- Opening in real Excel or Google Sheets; phone spreadsheet apps.
- Sheets above 200 items; sorting the Items sheet by the user (the helper rank columns must stay intact).
- Whether the benchmark ranges are right (unverified, shown as context only). No market testing; evidence is low.

Result: PASS (shippable, evidence low).
