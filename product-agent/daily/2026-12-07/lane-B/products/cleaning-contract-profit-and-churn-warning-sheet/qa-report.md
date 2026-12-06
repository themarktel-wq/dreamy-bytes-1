# QA: Cleaning Contract Profit and Churn Warning Sheet

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 383 formulas, zero formula errors
- Independent Python recalculation for all 8 sites (revenue per hour, margin, hours overrun, flags, complaint change, rating), RED and AMBER counts and the actions list
- Data validation on inputs

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real contracts, or whether the flags predict real client loss

Test script: tools/sheets/d20261207/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
