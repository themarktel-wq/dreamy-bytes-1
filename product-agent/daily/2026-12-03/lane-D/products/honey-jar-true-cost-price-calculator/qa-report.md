# QA report: Honey Jar True Cost and Price Calculator

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 79 formulas, 0 formula errors
- 12 value checks against a hand computation in Python for the sample harvest (100 lb, four jar sizes): jars per size, oz bottled, all-in cost per jar, market / retail / wholesale price, margin at the current price, market-day fixed cost, break-even jars and expected profit: all match

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- The 40-60% margin range comes from a search summary of a beekeeping guide and was not re-verified; it is labelled reference only
- Honey labeling, licensing and sales rules are not covered and differ by place

Test command: `tools/sheets/d20261203/laneD_b1.py + verify.py`
