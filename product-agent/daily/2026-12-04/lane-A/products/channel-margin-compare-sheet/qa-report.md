# QA report: Channel Margin Compare (2026-12-04, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless and compares 115 cells with values computed independently in plain Python (`qa/build_xlsx.py`): for all 6 sample products the net per unit in each channel, the margins, the best channel and best net, the craft-fair break-even units, the wholesale price used, the four ranks; and the Summary counts, averages and event costs. 779 formulas scanned: no error values. 0 value failures. Plan check: price 30, COGS 8 -> marketplace fees 3.30, net 18.70; wholesale 15 - 8 = 7.
- 12 scenarios edit the workbook, recalculate and check the result: the plan example; an own shop without ad cost (best channel flips); marketplace ads of 10%; 20 units per event; 0 units per event (no division by zero); 50% card share; a wholesale price override; a 70% wholesale share; a zero retail price and a loss-making product; all products removed; every channel equal (a tie goes to the first channel and ranks share a number); a product added in a spare row.
- The Compare sheet was rendered to PDF through LibreOffice and viewed.

## Not tested
- Microsoft Excel (any version), Excel for Mac, Excel Online and Google Sheets: not opened in this build, including conditional formatting and the RANK / CHOOSE behaviour there.
- Real makers, fees or sales: no maker has used it; all fee numbers are examples and sample products are fictional. Tax, buyer-paid shipping, returns, time and channel-specific volumes are not modelled.
