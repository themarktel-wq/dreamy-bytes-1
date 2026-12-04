# QA report: Course Launch Math Sheet (2026-12-05, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless and compares 135 cells with values computed independently in plain Python (`qa/build_xlsx.py`): for all three scenarios the visits, buyers, plan and full-price buyers, gross revenue, payments, refunds, revenue after refunds, fees, affiliates, costs, net profit, profit per buyer, margin, contribution, break-even buyers and conversion and the gap; and the 12-month cash timing table. 135 formulas scanned: no error values. 0 value failures.
- 12 scenarios edit the workbook, recalculate and check the result: the plan example (no ads, nobody on a plan: 100 buyers at 300, gross 30,000, refunds 8% = 2,400, platform fees 5% = 1,500, profit 23,020); profit exactly zero at the break-even purchase rate; a blank cost per visit; your time not counted; zero buyers (blank ratios, no errors); a 45-day refund window (refunds in month 2); one instalment at the full price; everyone on the payment plan; no affiliate sales; ad spend that does not pay back (loss, buyers below break-even); price 0 ("Not reachable"); a single scenario column edited.
- The Calc sheet was rendered to PDF through LibreOffice and viewed; a truncated label was fixed.

## Not tested
- Microsoft Excel (any version), Excel for Mac, Excel Online and Google Sheets: not opened in this build.
- Real launches: no creator has used it; all sample numbers are illustrative and no benchmark is asserted. Taxes, currencies, upsells, tiered pricing and refunds on part of a payment plan are not modelled.
