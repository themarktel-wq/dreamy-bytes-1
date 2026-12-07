# QA: Retreat Pricing and Fill-Scenario Planner

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 66 formulas, zero formula errors
- Independent Python recalculation: fixed 10,600, per-guest 530, price needed 2,490.21 (rounded 2,500), all 5 scenarios (profit 10,444 / 3,076 / -608 / 3,076 / 9,329.50) and break-even 7 guests
- Data validation on inputs

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real venue contracts or real retreat data

Test script: tools/sheets/d20261206/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
