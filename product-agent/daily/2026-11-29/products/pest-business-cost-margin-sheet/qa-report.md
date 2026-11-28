# QA report: Pest Business Cost and Margin Sheet (2026-11-29)
Result: PASS (spreadsheet logic). No market validation.

## Tested (`qa/verify.py`, LibreOffice recalculation, run on this build)
- 156 formulas recalculated with LibreOffice: 0 errors (#REF!, #DIV/0!, #NAME?, Err:).
- 69 value checks against an independent Python calculation: overhead per item and total; technician-days; loaded labor per technician and in total; overhead, labor and fully loaded cost per technician-day and per paid minute; for every sample service minutes, cost, profit, margin, status, price needed, typical-day revenue and minutes; typical-day revenue, materials, profit, margin, minutes, capacity used, break-even revenue, annual revenue and profit; break-even customers, route capacity and break-even as % of capacity. All match.
- Scenarios: setting a service's price to its "price needed" gives exactly the target margin and "On target"; wages +10% raise labor cost exactly 10%; a technician with zero working days is not counted and does not divide by zero; no services entered gives zero revenue without errors; an overloaded day shows capacity above 100%; doubling the plan price changes contribution and break-even customers as computed independently; a 100% target margin is guarded (blank price needed).
- Rendered to PDF with LibreOffice and looked at the Results page.

## Not tested
- Opening in Microsoft Excel, Excel Online or Google Sheets (formulas use common functions: SUM, SUMPRODUCT, COUNTIF, IF, ISNUMBER, AND).
- Dropdown behaviour and conditional-format colours checked only in the LibreOffice render.
- Sample numbers are fictional; no real pest control company data was used. Seasonality, taxes, callbacks and unpaid time are not modelled.
