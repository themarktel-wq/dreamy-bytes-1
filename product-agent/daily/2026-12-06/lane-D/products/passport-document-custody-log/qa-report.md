# QA report: Passport and Document Custody Log

Result: PASS (delivered in the S4b backfill; replacement for planned D13 (a spreadsheet instead of an HTML tool; plan evidence V1))

## What was tested
- Recalculated in LibreOffice (independent engine): 638 formulas, 0 formula errors
- 24 value checks against hand computations in Python for the sample data, all match
- Edge test on a changed copy (blank date or cleared rows): no formula errors

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- Built as a spreadsheet, not the HTML tool in the plan. The workbook asks users not to type full ID numbers. Rules on holding identity documents differ by place and are not covered.
- Not used by a real customer: no buyer feedback exists
