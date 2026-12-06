# QA: Box Curation and Order Planner

**Tested**
- Built with openpyxl (tools/sheets/d20261204/lanec2.py). Recalculated with LibreOffice headless: 1,402 formulas, zero errors, 26 value checks (boxes to build, units needed, MOQ and pack rounding, order cost, leftover units and value, HIGH LEFTOVER flag, monthly cost per box and margin, totals, supplier totals) computed independently in Python and matched.

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- Sample suppliers, prices, MOQs and themes are made up
- Leftover stock is counted as a cost in the month it was bought (no carry-over of unused stock)
- Capacity: 12 months, 150 item lines, 10 suppliers; not tested with real supplier quotes

State: pass
