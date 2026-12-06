# QA: Route Day Profit Sheet: Pickups, Drive Time and Revenue per Truck Hour

**Tested**
- Built with openpyxl (tools/sheets/d20261207c/lanec1.py). Recalculated with LibreOffice headless: 1,408 formulas, zero errors, 44 value checks (stops, revenue, truck hours, dump fees, revenue per hour, cost, profit and the on-target flag for all 5 sample days, plus weekly totals, computed independently in Python and matched).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- The $58 truck cost per hour and $140 target are placeholders, not benchmarks
- Drive time home and between dump and next stop must be entered by the user
- Capacity: 300 stops, 100 days, 12 weeks
- No real route data

State: pass
