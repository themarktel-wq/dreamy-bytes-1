# QA report: Material Price Shock Sheet (2026-12-04, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless and compares 225 cells with values computed independently in plain Python (`qa/build_xlsx.py`): the unit cost of all 12 materials (price / (quantity x (1 - waste))); for all 8 products the materials, labour, overhead, packaging, total cost, retail and wholesale margin, price needed, flag and 2 x cost reference; and, with the sample wax shock of +20%, each product's cost and margin before and after, the change, the price needed, the increase, the flags, the reprice list (4 products, in order) and the counts. 2,332 formulas scanned: no error values. 0 value failures.
- 12 scenarios edit the workbook, recalculate and check the result: shock cleared; a new pack price instead of a percentage (silver wire 40 -> 50); two shocks at once; the plan's candle (wax 2.00 + wick 0.30 + jar 1.50 + 10 minutes at 18/hour = 3.00 -> 6.80, plus overhead 0.50 and packaging 0.70 = 8.00); waste raised from 5% to 10%; an unknown material ID in a recipe ("Check material ID", excluded from the sum); batch yield 0; retail price 0; wax doubled (reprice list complete and in product order); a lowered target margin; a product with no recipe lines; a pack price changed on the Materials sheet.
- The Shock sheet was rendered to PDF through LibreOffice and viewed; a truncated label found there was fixed.

## Not tested
- Microsoft Excel (any version), Excel for Mac, Excel Online and Google Sheets: not opened in this build, including the dropdown lists and conditional formats there.
- Real makers' recipes, suppliers or prices: no maker has used it; all sample data is fictional. Currency, taxes, price breaks by quantity, multi-batch yields that differ by size and seasonal prices are not modelled.
