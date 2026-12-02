# QA report: Dispatcher Weekly Settlement Sheet (2026-12-03, lane A)
## Tested
- Built with openpyxl (`tools/sheets/d20261203a/settlement_sheet.py`), recalculated by LibreOffice (independent engine): 480 formulas, 0 error values.
- For all four truck/week selections in the sample (101 and 202, weeks 2026-11-23 and 2026-11-30) the Settlement tab was compared with an independent Python model: load count, gross, dispatch fee (percent and flat + tech fee), fuel, tolls, repairs, other, total deductions, net, loaded/deadhead/total miles, gross per mile, cost per mile with and without fee, net per mile, difference vs reference, and the load rows listed: 0 mismatches. Spec check: 8% of 6,000 = 480 (Truck 101, week 1; net 4,045).
- Edge workbooks verified: a zero-gross load, a truck not in the list, an unknown truck selection (all zeros, no errors), a flat fee of 0, and 17 loads in one week (statement lists the first 15; totals include all 17).
- Viewed the rendered Settlement page.
## NOT tested
- Not opened in Microsoft Excel or Google Sheets (LibreOffice only). Data validation lists were not clicked through.
- The statement prints on two pages in LibreOffice (summary below the load list).
- No dispute-reduction or profit claim. The reference cost per mile is not verified here and is only a user-editable comparison.
