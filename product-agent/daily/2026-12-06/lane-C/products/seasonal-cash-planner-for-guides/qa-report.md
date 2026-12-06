# QA: Seasonal Cash Planner for Guides

**Tested**
- Built with openpyxl (tools/sheets/d20261206c4/lanec4.py). Recalculated with LibreOffice headless: 162 formulas, zero errors, 58 value checks computed independently in Python (revenue, net from tours, surplus, set-aside, reserve draw, spendable income, reserve and both cash balances for five months, year totals, lowest balances, months below zero, deficit months, reserve at year end, buffer months and the buffer message, year-end cash).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- Only the sample set-aside % (30%) and sample seasonal pattern were value-checked
- Taxes are not modelled; not tax or accounting advice
- Sample numbers are made up and are not a forecast for any place; the chart on the Plan tab was left out

State: pass
