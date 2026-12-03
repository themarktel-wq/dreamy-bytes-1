# QA: ThriftBasis: Per-Item Cost Basis, Platform Fees and Sell-Through Tracker

**Tested**
- Built with openpyxl (tools/sheets/d20261204c/lanec1.py). Recalculated with LibreOffice headless: 1,760 formulas, zero errors, 34 value checks (fees, profit, days to sell, totals, margin, aged count, cost tied up, sell-through cohort and sold-within-window per category computed independently in Python and matched).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- Fee values are examples, not checked against any platform fee page: the owner must check current fees (tiers and exceptions are not modelled)
- Capacity: 200 items before formulas must be copied down
- No real seller data

State: pass
