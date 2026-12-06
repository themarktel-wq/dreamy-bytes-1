# QA: Dumpster Rental Ledger: Overdue Days, Tonnage Overage and Profit per Haul

**Tested**
- Built with openpyxl (tools/sheets/d20261207c/lanec1.py). Recalculated with LibreOffice headless: 5,971 formulas, zero errors, 126 value checks (days on site, overdue days, overage tons, total to bill, status and profit for all 20 sample rentals, plus dashboard totals, computed independently in Python and matched). Dashboard lists read from the recalculated file.

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- The size table (included days and tons, fees) is made up: use your contract terms. Public price pages show wide ranges
- Capacity: 200 rentals and 300 tickets; multiple tickets per rental are summed
- No real operator data

State: pass
