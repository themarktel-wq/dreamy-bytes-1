# QA report: Trade Availability List and Order Sheet

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 1,257 formulas, 0 formula errors
- 40 value checks against a hand computation in Python: 12 order lines (price tier, account discount, rounding), remaining stock and status, invoice numbers, due dates, amounts, balances, days overdue, bucket for each of 5 invoices (one each of paid, current, 1-30, 31-60, 61+), ageing totals, customer balance and order count, Invoice and Delivery Note lookups, Availability list
- Variant test (changed copy): oversold line, below-minimum line, unknown item ID and unknown customer each show the right warning in the Check column
- Print check: Invoice and Delivery Note fit on one page each in the PDF render

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- Evidence for this product is thin (plan evidence N7: nurseries publish weekly lists and some use deferred-payment trade accounts; confidence low-medium). Layout was not tested with a real nursery
- Invoices carry no tax lines and no legal invoice wording: the buyer adds what their country requires
