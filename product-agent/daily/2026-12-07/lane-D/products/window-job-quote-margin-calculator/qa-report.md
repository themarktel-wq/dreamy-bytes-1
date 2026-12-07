# QA report: Window Job Quote and Margin Calculator

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 246 formulas, 0 formula errors
- 26 value checks for a 12-opening sample job against a hand computation in Python (opening area, labor and cost, job cost with setup, permit and disposal, overhead, price at a 35% margin, no surcharge, margin at the bid and bid vs recommended price, quote allocation, actuals variance), plus a separate 2-opening variant (21 checks) that exercises the small-job surcharge and a below-target warning: all match

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice); print layout of the quote not reviewed
- Protection has no password
- Permit and code rules, taxes and warranty are not covered
- The $600 reference comes from a search summary and was not re-verified

Test command: `tools/sheets/d20261207/laneD_b1.py + verify.py`
