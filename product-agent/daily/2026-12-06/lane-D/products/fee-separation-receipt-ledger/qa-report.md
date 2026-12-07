# QA report: Fee Separation and Receipt Ledger

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 1,420 formulas, 0 formula errors
- 90 value checks against a hand computation in Python for 5 sample cases (totals, paid, balance, overdue, next installment date, status, per-category paid, refunds, receipt numbers, receipt sheet lookups, day-end cash-up, monthly totals by category and net, overdue list), all match
- Variant test on a changed copy: payment split not equal to amount, unknown case ID, refund larger than paid, refund with missing fields, and a blank As-of date each give the right warning or no errors
- Receipt sheet viewed as a PDF render (layout fixed after the first look)

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- Not used by a real desk. The workbook does not say what fees are allowed or what a receipt must contain: plan evidence V3 (medium) only shows that application centres publish service fees separately from official fees. Check local rules
