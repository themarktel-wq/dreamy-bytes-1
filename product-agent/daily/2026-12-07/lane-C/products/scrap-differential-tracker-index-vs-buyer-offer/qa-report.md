# QA: Scrap Differential Tracker: Index Price vs Buyer Offer and Payout per Load

**Tested**
- Built with openpyxl (tools/sheets/d20261207c/lanec1.py). Recalculated with LibreOffice headless: 2,158 formulas, zero errors, 81 value checks (differentials, net weight, payout, profit and profit per lb for all 14 loads, summary totals and a buyer average computed independently in Python and matched).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- All prices are made up and per lb: no live feed, no real market data; convert ton or kg quotes yourself
- Taxes, scale tolerances, moisture deductions and grading rules are not modelled
- Capacity: 400 price rows and 200 loads
- No real yard data

State: pass
