# QA: Lab Unit Cost and Margin Sheet

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 194 formulas, zero formula errors
- Independent Python recalculation of overhead per hour (14.2308), 3 products (zirconia cost 52.70, margin 42.30), rush fee vs overtime, volume totals and break-even 66 units
- Data validation on inputs

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real lab costs or real price lists

Test script: tools/sheets/d20261206/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
