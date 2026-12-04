# QA: Care Plan Pricer and Recurring Revenue Forecaster

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 152 formulas, zero formula errors
- Independent Python recalculation of tier costs and prices, margins, bundle totals, MRR for months 1, 3 and 12 (clients 27.6, MRR 3,395.45, cumulative 25,021.82), capacity result and terms text
- Data validation on inputs

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real client or hosting costs

Test script: tools/sheets/d20261205/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
