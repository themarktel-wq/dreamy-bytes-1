# QA report: Lodging Tax and License Calendar

Result: PASS (delivered in the S4b backfill; replacement for planned D05 (a spreadsheet instead of an HTML tool; plan evidence B4))

## What was tested
- Recalculated in LibreOffice (independent engine): 267 formulas, 0 formula errors
- 24 value checks against hand computations in Python for the sample data, all match
- Edge test on a changed copy (blank date or cleared rows): no formula errors

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- The workbook contains no tax rules or rates: the 9% rate and all dates are fictional examples and the user enters their own. Not tax or legal advice.
- Not used by a real customer: no buyer feedback exists
