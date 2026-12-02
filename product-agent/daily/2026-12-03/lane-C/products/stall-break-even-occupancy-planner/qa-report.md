# QA: Stall Break-Even and Occupancy Planner

**Tested**
- Built with openpyxl (tools/sheets/d20261203/lanec2.py). Recalculated with LibreOffice headless: 143 formulas, zero errors, 17 value checks (weighted price and cost, contribution, net fixed costs, break-even stalls and occupancy, target-profit stalls, profit now, all-in cost per stall, simple method, two scenario-grid cells and break-even occupancy at a price change) computed independently in Python and matched.

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- All default numbers (24 stalls, prices, costs) are made-up illustrations, not market benchmarks: replace them
- Fixed and variable cost split is a simplification; real barns have step costs (a new employee at 80% occupancy)
- Not tested with a real barn's books. Planning tool, not financial advice

State: pass
