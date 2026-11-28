# QA report: Repair Shop Daily Profit Sheet (d20261129-07)
Date: 2026-11-29. Everything listed under Tested was actually run.

## Tested
- Recalculated in LibreOffice headless and compared 420 result cells with an independent Python model (`qa/verify.py`, using the same sample data file): 0 mismatches. Covers every calculated column for all 33 sample tickets (labour cost, payment fee, return cost, total cost, profit, margin, status, week-start date, counted flag), all columns for the 6 repair types plus the unused type rows being blank, the ranked columns, best / worst / highest-return-rate type, the daily and weekly summaries (day 2026-11-24, week of 2026-11-23, checked to be a Monday) and the Monday-to-Sunday breakdown.
- 1,977 formulas scanned: 0 error values.
- Edge cases recalculated: all tickets blank (no errors; "Not enough tickets yet"); minimum tickets set above every type's count (no ranking, no errors); rows with zero price, missing type, zero minutes and missing date (rows without price, type or date are not counted, no errors).
- A first version of the "highest return rate" formula used an array trick that fails when type rows are blank; it was replaced with a helper column before release.
- The Repair Types sheet was rendered to PDF and checked by eye; sheets are set to landscape fit-to-width.

## Not tested
- Opening in real Excel or Google Sheets (LibreOffice only); drop-downs, conditional formatting and the chart were not inspected in Excel.
- Phone spreadsheet apps; more than 200 tickets or 10 repair types (not supported by design).
- No market testing. Sample tickets are generated, not real.

Result: PASS (shippable).
