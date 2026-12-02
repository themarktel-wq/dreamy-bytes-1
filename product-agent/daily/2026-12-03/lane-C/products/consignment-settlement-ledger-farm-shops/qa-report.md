# QA: Consignment Settlement Ledger for Farm Shops

**Tested**
- Built with openpyxl (tools/sheets/d20261203/lanec3.py). Recalculated with LibreOffice headless: 2,499 formulas, zero errors, 45 value checks computed independently in Python (sales, commission, payout and net payout per supplier, deliveries, sales, returns and on-shelf counts, totals, statement lines, statement net payout). One sample sale dated outside the period checks that it is excluded.

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- Statement shows up to 40 sales lines; totals include all lines (a note appears above 40) - the more-than-40 case was not exercised
- Sample suppliers, prices and commission rates are made up, not market benchmarks
- Not tax, accounting or legal advice; sales tax and supplier-payment rules differ by place

State: pass
