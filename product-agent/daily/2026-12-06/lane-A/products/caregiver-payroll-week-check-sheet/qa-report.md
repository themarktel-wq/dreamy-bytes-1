# QA report: Caregiver Payroll Week Check Sheet (admin only) (d20261206-A08)
Date: 2026-12-06. Everything under Tested was actually run.

## Tested
- LibreOffice headless recalculation compared with an independent Python model (`qa/v08.py`): 2,519 formulas, 0 formula errors, 499 checks, 0 failed: worked hours including the overnight visit (22:00 to 02:00 = 4 h), workweek start for every visit, the Check flag for every visit, weekly worked hours, overtime (caregiver A: 44 h in week 1 gives 4 h over 40) and paid-minus-worked per caregiver per week, reconciliation counts and sums by caregiver and by client label, blank rows stay blank.
- Edge file (`qa/edge08.py`): workweek starting on Sunday, a threshold of 10, an overnight visit ending in the next workweek (flagged), a first week derived from the pay period; 17 h in one week gives 7 h overtime; no errors.
- Functions used (WEEKDAY, MOD, SUMIFS, COUNTIF, INDEX/MATCH) exist in Excel and Google Sheets; no dynamic arrays.

## Not tested
- Opening in real Excel or Google Sheets; phone spreadsheet apps.
- Overtime rules beyond a simple weekly threshold (daily overtime, break deductions, travel time, live-in rules) are not modelled. More than 300 visits or 25 caregivers or clients per sheet.
- Whether the sample matches any state's payroll rules. No market testing; evidence is low to medium.

Result: PASS (shippable, evidence low-medium).
