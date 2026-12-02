# QA report: Coat-Interval Rebooking Sheet for Groomers (d20261203-A14)
Date: 2026-12-03. Everything under Tested was actually run.

## Tested
- Recalculated in LibreOffice headless and compared with an independent Python model (`qa/verify.py`, results in `qa/verify.txt`): 4,565 formulas, 0 formula errors, 456 checks, 0 failed. Checked per dog: interval used, next due, weeks overdue, and status for all 40 sample dogs and 260 blank rows; the Due list contents and order (most overdue first, ties by row, booked dogs excluded); the summary line counts; message text; the 12 monthly visit, rebooked, percent and on/below-target values; overall totals.
- Edge cases (`qa/edge.py`, as-of override blank so TODAY() is used): coat not set shows "Set coat type"; override interval wins over the coat table; a booking date in the past does not hide an overdue dog; a future booking shows Booked and leaves the Due list; due 4 days ahead shows Due this week; due 3 days ago is Due now (within the grace week); a visit with no Y/N is not counted in the rebooking rate; empty months show a blank rate. Hand-checked against dates.
- Functions used are available in both Excel and Google Sheets (INDEX/MATCH, RANK, COUNTIFS, EDATE, TEXT, IFERROR); no dynamic arrays or macros. Data validation (coat type list, Y/N), conditional formatting and frozen panes were present after recalculation.
- The shipped file is the LibreOffice-recalculated workbook, so cached values appear in previewers.

## Not tested
- Opening in real Microsoft Excel or Google Sheets (not available here), and in a phone spreadsheet app. Google Sheets' TEXT format codes may differ slightly by locale.
- Behaviour with more than 300 dogs or 500 visits (capacity limits), and sorting or filtering by the user inside the Clients sheet (the Due list relies on the Rank helper column staying intact).
- Whether the example intervals suit any salon: they are editable examples, evidence is Low, no market testing.

Result: PASS (shippable, evidence low).
