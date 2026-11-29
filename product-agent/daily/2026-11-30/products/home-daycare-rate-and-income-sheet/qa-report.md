# QA report: Home Daycare Rate and Income Sheet (d20261130-02)
Date: 2026-11-30. Everything listed under Tested was actually run.

## Tested
- Recalculated in LibreOffice headless and compared 121 result cells with an independent Python model (`qa/verify.py`): 0 mismatches. Covers all 23 Results measures with the sample inputs (FTE 4.50, revenue 50,960.00, fixed 6,840.00, variable 9,720.00, costs 16,560.00, income before tax 34,400.00, cost per child-hour 1.4720, break-even rate 75.10, rate needed for the 36,000 target 238.37, break-even enrolment 0.75, enrolment needed 4.70), the status text, all 12 enrolment scenarios and all 6 rate-increase scenarios including "children you could lose". Two round trips were checked: at the needed rate income equals the target exactly, and income at the break-even enrolment is zero.
- 119 formulas scanned: 0 error values.
- Edge cases recalculated: no children enrolled ("n/a" for per-hour measures, no errors); a weekly rate below the variable cost per child ("Rate does not cover variable cost", no errors); zero capacity, zero hours and 100% uncollected, and zero weeks open (these first produced divide-by-zero errors in three cells; the formulas were guarded and re-verified, now no errors).
- The Results sheet was rendered to PDF and checked by eye (one truncated status cell was widened). Sheets are set to landscape fit-to-width and carry a "Planning tool only, not tax advice" footer.

## Not tested
- Opening in real Excel or Google Sheets (LibreOffice only); the chart and conditional formatting were not inspected in Excel.
- Phone spreadsheet apps; more than 12 enrolment scenarios per table (the numbers are editable but there are 12 rows).
- Tax, subsidy and licensing rules (not modelled, by design). No market testing; evidence of willingness to pay is weak.

Result: PASS (shippable), low price because the evidence is weak.
