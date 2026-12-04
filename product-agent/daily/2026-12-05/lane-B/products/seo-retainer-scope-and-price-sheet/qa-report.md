# QA: SEO Retainer Scope and Price Sheet

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 96 formulas, zero formula errors
- Independent Python recalculation of all 3 packages (hours, minimum price 977.68 / 2,396.68 / 4,154.92, effective hourly, status), tool share, scope text and client P&L flag
- Data validation on inputs

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real retainers or client data

Test script: tools/sheets/d20261205/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
