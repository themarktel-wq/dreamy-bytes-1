# QA report: Fleet Utilization and Cost-per-Vehicle Sheet (2026-12-07, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless: 1,740 formulas, zero error values; 532 value checks against independently computed Python values (depreciation and fixed cost for 8 vehicles; revenue, variable cost, fixed cost, profit, utilization, revenue per rental day and contribution for all 48 sample vehicle-months; per-vehicle months, days, utilization, revenue, costs, profit, profit per month, break-even days and utilization and status; Dashboard totals, vehicles with a loss, the five weakest vehicles and the six months of trend) with 0 failures.
- 12 edit-and-recalculate scenarios: hand examples (V01 depreciation 7,000 / 36 and fixed cost; V01 January 22 days rented, revenue 1,056, variable cost 126); a vehicle with no data; damage recovered above damage cost; expected months blank; utilization target blank; both targets blank; zero days available; an unknown vehicle ID; all monthly lines removed; target raised to 75%; finance raised by 100 moves profit by exactly 600 over six months.
- Rendered to PDF and viewed the Calc and Dashboard pages; a first version of the utilization line chart dropped to zero for empty months and was replaced by a profit-by-month bar chart.

## Not tested
- Opening in real Microsoft Excel, Excel for Mac, Excel Online or Google Sheets (only LibreOffice).
- Any real fleet: all sample vehicles and figures are fictional.
- Printing on paper (only PDF rendering); the 150-line Monthly limit with more than 150 vehicle-months (the sheet would need more rows).
