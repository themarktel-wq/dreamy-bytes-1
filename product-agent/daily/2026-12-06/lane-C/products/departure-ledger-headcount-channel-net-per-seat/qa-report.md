# QA: Departure Ledger: Headcount, Channel and Net per Seat

**Tested**
- Built with openpyxl (tools/sheets/d20261206c4/lanec4.py). Recalculated with LibreOffice headless: 4,234 formulas, zero errors, 88 value checks computed independently in Python from the same 20 sample rows (guests, utilisation, direct and OTA revenue, commission, net, net per guest and per seat for sample rows; per-tour totals; all-tour totals; three months; per-guide fixed pay, tips and totals; blank row after the data).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- Only the sample date ranges were value-checked; other months and guide ranges use the same formulas
- Sample tours, prices, commissions and costs are made up; marketplace rates vary: enter your own
- Not tax or accounting advice; treatment of tips and guide pay depends on where you work

State: pass
