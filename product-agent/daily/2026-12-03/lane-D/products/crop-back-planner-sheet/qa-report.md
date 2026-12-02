# QA report: Crop Back-Planner Sheet

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice headless and compared all 52 weeks (date, ISO week, propagation space, finishing space, OVER/ok status) with an independent Python calculation: 800 checks, 0 failed, across three scenarios
  - sample data (4 crops; 6 weeks over capacity, first OVER week matched)
  - year-wrap scenario starting 2026-12-09 with sale dates 2026-12-31, 2027-01-04 and 2027-01-10, 50% loss, tight capacity (ISO week 53 followed by week 1 present; 4 OVER weeks matched)
  - blank sheet (no errors, no OVER weeks)
- Start qty rounding up (200/0.90 = 223, 150/0.95 = 158, 300/0.85 = 353, 120/0.92 = 131), Monday snapping of sale date, weeks-over, peak use and first-OVER cells
- No #error cells in any sheet; chart and conditional formatting present; Calendar page rendered to PDF and looked at (SOW, POT, SELL markers correct for sample crops; sow before the window start is not shown, as documented)

## What was NOT tested
- Excel and Google Sheets directly (only LibreOffice recalculation; formulas used are standard)
- Charts printed across page breaks in LibreOffice PDF (screen layout fine, print layout of the chart not tuned)
- More than 20 crops (the sheet has 20 rows)
- Horticultural correctness: sample durations, losses and spaces are illustrative only

Test command: `python3 tools/sheets/d20261203_crop_backplanner_test.py <xlsx>` (needs soffice)
