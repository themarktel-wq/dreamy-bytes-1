# QA report: Fuel Burn and Surcharge Sheet (2026-12-07, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless: 373 formulas, zero error values; 124 value checks against independently computed Python values (fuel cost now and at baseline, margin per hour and %, change in margin, status, price needed for target, surcharge, break-even fuel price, highest fuel price that holds target, logged burn per hour, logged versus input burn, logged average price, every log line, the full scenario table for the first craft and the 3 x 7 margin matrix) with 0 failures.
- 12 edit-and-recalculate scenarios: the plan-style example (15 units/h x 1.50 = 22.50 fuel, margin 35.50, price needed 76.67); fuel now equal to baseline gives no margin change; fuel price doubled (break-even fuel price unchanged); target margin 100% leaves the price blank without errors; blank burn; craft removed; zero engine hours in the log; blank other cost; scenario craft switched; a log line for an unknown craft is ignored; hourly price zero; no craft at all.
- Rendered to PDF and viewed the Calc and Scenarios pages for truncated labels.

## Not tested
- Opening in real Microsoft Excel, Excel for Mac, Excel Online or Google Sheets (only LibreOffice).
- Any real operator's figures: sample craft, fuel prices and purchases are fictional. Real-world fuel burn depends on conditions the sheet does not model.
- Printing on paper (only PDF rendering).
