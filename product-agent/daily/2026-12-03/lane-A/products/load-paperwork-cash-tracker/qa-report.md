# QA report: Load Paperwork and Cash Tracker (2026-12-03, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless and compares 164 cells with values computed independently in plain Python (`datetime` arithmetic): for all 15 sample loads the status, missing-paperwork text, due date, days outstanding, days past due, days to pay and expected-cash week; the Dashboard counts and amounts (unbilled 4 loads, 2 held up by a missing POD, 6 open invoices, 4 past terms, aging 4 / 3 / 1 at 30 / 45 / 60 days, paid totals, the weekly cash table and its total); and the Brokers sheet (loads, gross, paid loads, average days to pay, open invoices, past terms). 709 formulas scanned: no error values. 0 value failures.
- 12 scenarios edit the workbook, recalculate and check the result: a 3% factoring fee (fees, net cash, open net cash); a blank As-of date (uses today and starts the weekly table on this week's Monday); POD received (Missing POD -> Ready to invoice); an invoice entered (Ready -> Invoiced, due date, week); a payment entered (Paid, 67 days to pay, broker average 51); an invoiced load with no terms (drops out of past-terms and the weekly view, stays in aging); advance rate; advance blank with the warning text; changed aging limit and its label; all loads removed; a new broker without loads; a removed delivery date (In transit).
- The Dashboard and Loads sheets were rendered to PDF through LibreOffice and viewed.

## Not tested
- Microsoft Excel (any version), Excel for Mac, Excel Online and Google Sheets: not opened in this build, including the dropdown lists and conditional formats there.
- Real carriers, brokers or factoring agreements: no dispatcher has used it; sample data is fictional. Factor advance timing, chargebacks, partial payments and multi-currency are not modelled.
