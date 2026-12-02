# QA report: Broiler Batch Profit Planner

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 90 formulas, 0 formula errors
- 26 value checks against a hand computation in Python for the sample 100-bird batch: birds processed, dressed weight, feed lb and cost, total cost, cost per bird and per lb dressed, revenue, profit, margin, price for target margin, feed sensitivity at +$100 and +$300 per ton, three processor quotes and the best option, season totals: all match
- Edge case: 0 chicks gives "n/a" and a warning, with no formula errors
- Visual check of the PDF render of the Start Here sheet

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- The 3:1 feed conversion, the $2-$5 processing range and the $0.20 per lb per $100/ton rule come from search summaries of extension pages (plan evidence P8) and were not re-verified; they are labelled reference only and are editable
- No processing, licensing or selling rules are covered

Test: `tools/sheets/d20261203/laneD_b3.py` + `tools/sheets/verify.py`
