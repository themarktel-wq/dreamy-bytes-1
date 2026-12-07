# QA report: Camp Store Margin and Reorder Sheet

Result: PASS (delivered in the S4b backfill; planned D07 (plan evidence C2, C6))

## What was tested
- Recalculated in LibreOffice (independent engine): 664 formulas, 0 formula errors
- 23 value checks against hand computations in Python for the sample data, all match
- Edge test on a changed copy (blank date or cleared rows): no formula errors

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- Reference ranges (15-30% ancillary share, ice as top seller, ~7% store COGS) come from vendor blogs and a template (plan evidence C2, C6, low to medium) and are labelled directional. Stock is not reduced by sales automatically.
- Not used by a real customer: no buyer feedback exists
