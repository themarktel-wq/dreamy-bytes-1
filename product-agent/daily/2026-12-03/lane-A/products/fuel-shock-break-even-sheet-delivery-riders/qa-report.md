# QA report: Fuel Shock Break-Even Sheet for Delivery Riders (2026-12-03, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless and compares 76 cells with values computed independently in plain Python (`qa/build_xlsx.py`): fuel per delivery, maintenance, variable and fixed cost, net per delivery, margin, take-home per day and month, break-even deliveries, required payouts, all four scenario rows and all 28 cells of the delivery grid. 88 formulas scanned: no error values. 0 value failures. Sample hand check: 8 km / 40 km per litre x 300 = 60 fuel + 20 maintenance = 80 per delivery; fixed 160; 25 x 70 - 160 + 300 bonus = 1,890 per day; break-even 160 / 70 = 2.29 deliveries.
- 11 scenarios edit the workbook, recalculate and check the result: petrol raised 30% typed directly equals the scenario row; payout below variable cost ("Not reachable", no errors); payout set to the break-even payout gives exactly 0; payout set to the needed payout gives exactly the target take-home; target deliveries 0; km per litre 0; no bonus; an edited scenario percentage flows into the table and grid; the grid at the target deliveries equals the scenario take-home; a spare grid row; zero payout and zero distance.
- The Scenarios sheet was rendered to PDF through LibreOffice and viewed (layout, red and green colours).

## Not tested
- Microsoft Excel (any version), Excel for Mac, Excel Online and Google Sheets: not opened in this build.
- Real rider incomes or real platform payouts: no rider has used it; all sample numbers are illustrative and no market data is used.
- Tax, bike purchase cost, waiting time and multiple bikes are not modelled.
