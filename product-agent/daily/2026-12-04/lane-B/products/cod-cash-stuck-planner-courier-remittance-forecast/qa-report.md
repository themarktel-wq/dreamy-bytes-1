# QA: COD Cash Stuck Planner: Courier Remittance Forecast

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 1,293 formulas, zero formula errors
- Daily cash-in, closing balance, lowest balance, days negative and peak cash stuck matched an independent Python simulation (days 20, 40, 80)
- Data validation on courier inputs; chart present

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real courier statements or settlement data

Test script: tools/sheets/d20261204/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: Weekly settlement is a weekday number (0 = any day) per courier, not a per-parcel rule; supplier payments list holds 40 rows.

State: pass
