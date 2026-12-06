# QA: LinenPar Planner: Linen Sets, Laundry Cost per Guest Night

**Tested**
- Built with openpyxl (tools/sheets/d20261206c3/lanec3.py). Recalculated with LibreOffice headless: 50 formulas, zero errors, 27 value checks computed independently in Python (guest nights, stays, changes per stay, sets and kg washed, wash cost, sets owned, replacement cost, total, cost per guest night and per stay, par needed and its parts, enough-stock message, in-house and contract cost per guest night, saving, cheaper method, five scenario cells).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- The Contract method choice was not value-checked (only the default In-house selection)
- All defaults (price per set, kg per set, wash cost per kg, 3 sets per bed) are placeholders, not measured or market figures: enter your own
- Excludes taxes, linen loss, equipment purchase and repairs; not accounting advice

State: pass
