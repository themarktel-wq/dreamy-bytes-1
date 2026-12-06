# QA: Private-Pay Fee Ledger and Monthly Income Sheet

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 1,835 formulas
- 11 value checks against an independent Python model all match: sessions (fee lines excluded), fees billed, income received, no-show and late-cancel fee income, outstanding, two monthly totals, two client balances, net and set-aside
- Bugs found and fixed during QA: the Monthly tab pointed at the wrong Ledger column; the month key is now numeric so SUMIFS cannot read it as a date

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real practice data; all rows are made up
- Years other than the example year; more than 500 ledger rows or 60 client codes (not supported)

Plan note: confidence low-medium.

State: pass
