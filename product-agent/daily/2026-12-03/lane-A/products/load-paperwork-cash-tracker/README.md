# Load Paperwork and Cash Tracker (Rate Con, POD, Invoice, Factoring)

An Excel / Google Sheets workbook for small carriers and dispatchers who handle the paperwork for 1 to 10 trucks. List each load with its paperwork (rate confirmation, bill of lading, proof of delivery), invoice date, payment terms and paid date. It shows which delivered loads are not invoiced yet and why, which invoices are past terms or 30, 45 and 60 days old, the cash you can expect each week, the fee on loads you factored, and how many days each broker really takes to pay. No macros, no add-ins, no subscription.

## What you get
- **Loads sheet:** one line per load (ref, truck, broker, pickup and delivery dates, gross, Y/N for rate con, BOL and POD, invoice date, terms in days, factored Y/N, paid date and amount). Grey columns fill themselves: status (In transit, Missing POD, Ready to invoice, Invoiced, Paid), what paperwork is missing, due date, days outstanding, days past due, factoring fee, net cash expected, days to pay and the week the cash is due. Red and amber highlights for missing POD, past terms and aged invoices.
- **Dashboard:** delivered-but-not-invoiced loads (and how many are held up by a missing POD), open invoices, past-terms invoices, invoices at your 30 / 45 / 60 day limits (editable), paid totals, factoring fees, an optional advance figure, and expected net cash by week.
- **Brokers sheet:** loads, gross, paid loads, average days from invoice to paid, open invoices, open gross and open invoices past terms for each broker you list. Brokers also feed the dropdown on the Loads sheet.
- **Settings:** as-of date (clear it to use today), factoring fee % and advance % (both blank until you enter yours), aging limits.
- 15 fictional sample loads and 4 sample brokers (marked SAMPLE). Delete the yellow sample cells before entering your own.

## Who it is for
Small carriers and dispatchers handling the paperwork for 1 to 10 trucks who lose time and cash to missing PODs, late invoices and slow-paying brokers.

## Good to know
- **No fee or payment terms are assumed.** The factoring fee percent is blank until you enter your own, and terms are per load. The sample dates are fictional and the As-of date is set to a sample date: clear that cell on the Settings sheet to use today's date.
- Expected cash is placed in the week of each invoice's due date; it is a simple view and does not model a factor's advance timing.
- This is a record-keeping tool, not financial, legal or accounting advice.
- Verified by recalculating in LibreOffice; not opened in Excel, Excel for Mac or Google Sheets in this build. Holds 60 loads and 16 brokers as built; to add more, insert rows inside the table ranges and copy the grey formulas down.

Price: Rs 6,720 (USD 24)
