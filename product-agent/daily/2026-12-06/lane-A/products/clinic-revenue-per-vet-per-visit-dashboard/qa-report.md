# QA report: Clinic Revenue per Vet and per Visit Dashboard (admin only) (d20261206-A04)
Date: 2026-12-06. Everything under Tested was actually run.

## Tested
- LibreOffice headless recalculation compared with an independent Python model (`qa/v04.py`): 709 formulas, 0 formula errors, 92 checks, 0 failed: all per-month metrics for 24 months, year-over-year (only where the same month last year exists), the 3-month average (only from the third month), the latest-month lookup, every dashboard value, On target / Below target status and vs-target figure for each metric, the growth row in points, and all 12 trend rows.
- Edge files (`qa/edge04.py`): an empty Inputs sheet gives a blank dashboard with no errors; a month override works; zero vets, zero invoices, zero floor area or zero hours give blanks instead of divide-by-zero errors.
- Functions used (INDEX/MATCH, EDATE, SUMIFS-free lookups, IFERROR) exist in Excel and Google Sheets; no dynamic arrays.

## Not tested
- Opening in real Excel or Google Sheets; phone spreadsheet apps.
- Charts: the dashboard is tables and colours only, no charts. More than 60 months.
- Whether the benchmark figures are right (unverified context only). Sample numbers are made up. No market testing; evidence is low.

Result: PASS (shippable, evidence low).
