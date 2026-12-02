# QA report: True Cost per Dozen and Egg Price Calculator

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 61 formulas, 0 formula errors
- 15 value checks against a hand computation in Python for the sample flock (21.28 dozen/month, feed $43.78, cost per dozen with and without labor, channel net prices, blended margin, break-even hens, suggested price, feed +20% and +30% scenarios): all match
- Data validation and sheet protection with unlocked input cells are set in the file

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice); layout and column widths not reviewed on screen
- Protection has no password, so a user can unprotect a sheet
- The $3.37 and 4.5 lb reference figures come from search summaries of an extension budget and were not re-verified; they are labelled reference only and are editable
- No advice on egg-selling rules or pricing

Test command: `tools/sheets/d20261203/laneD_b1.py + verify.py`
