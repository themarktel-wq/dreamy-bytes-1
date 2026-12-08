# QA: Game Dev Runway and Budget Planner

**Tested**
- Built with openpyxl (tools/sheets/d20261205/lanec2.py). Recalculated with LibreOffice headless: 499 formulas, zero errors, 29 value checks (net income per scenario, per-month burn with start/end months and contingency, balances at months 1, 12, 20 and 36 under all three scenarios, runway months, months active and totals) computed independently in Python and matched.

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- All sample numbers are made up; units are placeholders, NOT forecasts: launch results vary enormously and many games earn little
- Platform share and tax percentages are placeholders: check your own store agreement and tax situation. Planning tool, not tax or financial advice
- Launch income arrives evenly over the payout period; no ongoing sales, grants or loans modelled; capacity 16 cost lines and 36 months

State: pass
