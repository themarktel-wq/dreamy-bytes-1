# QA: Dentist Account Statements and Aging Sheet

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless) with a fixed As-Of date of 2026-12-06: zero formula errors across 3,272 formulas
- 9 value checks against an independent Python model all match: the five aging buckets, total receivables, dashboard total, DSO, and the printed statement total for one account

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real lab data; all accounts and invoices are made up
- Leaving the As-Of date blank (uses TODAY(); the formula is simple but only the fixed date was verified)
- More than 50 accounts or 500 invoices (not supported)

Plan note: confidence low-medium (no lab-specific receivables guide was found; the 10% target is adapted from dental-practice advice).

State: pass
