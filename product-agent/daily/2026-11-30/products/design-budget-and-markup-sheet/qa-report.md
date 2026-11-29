# QA report: Design Budget and Markup Sheet (2026-11-30)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless and checks 146 cells against values computed independently in plain Python (`qa/build_xlsx.py`): net cost, line cost, client price, profit, margin, price each and flag for all 11 sample lines; category cost, price, profit, margin, line counts, variance and status; category and project totals; budget variance; schedule amounts, running total and the 100% check. 373 formulas scanned: no error values. 0 value failures.
- 12 scenarios edit the workbook, recalculate and check the result: zero markup; blank markup flagged and priced at cost; quantity 0; a category not on the list shows as unallocated; overall budget blank falls back to the category sum; no budgets at all; a small budget flips status to over budget; schedule over and under 100% messages; 100% trade discount; all items deleted (no errors, blank margin); every markup raised by 10 points raises the total price by exactly 10% of total cost.
- The sheets were rendered to PDF through LibreOffice and the Items and Categories pages were viewed: layout, colours, status highlighting and the chart looked right.

## Not tested
- Microsoft Excel (any version), Excel for Mac, Excel Online and Google Sheets: not opened in this build. The data-validation dropdown that reads the category list from another sheet was not checked in them.
- Real designer pricing: no designer has used it; all sample figures are fictional and no market percentages were used.
- More than 40 item lines or 8 categories without manually extending the ranges; taxes, fees and currencies are not modelled.
