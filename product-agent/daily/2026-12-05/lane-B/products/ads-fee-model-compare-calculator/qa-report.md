# QA: Ads Fee Model Compare Calculator

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 92 formulas, zero formula errors
- Independent Python recalculation of all 6 spend scenarios (hours, 3 fees, hourly income, management rate, best model), 3 breakpoints and the proposal inputs
- Data validation on inputs

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real client quotes or win rates

Test script: tools/sheets/d20261205/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
