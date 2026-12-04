# QA report: Front-End Margin and Reorder Sheet

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 527 formulas, 0 formula errors
- 14 value checks against a hand computation in Python from the 40 sample lines: category margin, stock-weighted and blended margin, cash tied up, dead stock value, reorder line count and cost, supplier reorder count and cost, item status and days since sold: all match
- Two build mistakes (formula columns offset by one, a wrong status column reference) were caught by the checks and fixed

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice); on-screen layout not reviewed
- Filtering and sorting on the protected Items sheet is enabled but was not exercised in Excel
- The as-of date is typed (or =TODAY() entered by the user); with =TODAY() results change daily
- The 2014 reference figures were not verified at the source and are old
- Not a compliance, HIPAA or GDPR tool; no prescription data belongs in it

Test command: `tools/sheets/d20261205/laneD_b1.py + verify.py`
