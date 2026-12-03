# QA: Open-to-Buy Season Planner

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 266 formulas, zero formula errors
- Hand checks of planned purchases (Jan 1,043,048.50; Feb 1,639,867.20), open-to-buy for Jan (-34,951.50, OVER-COMMITTED) and Feb (913,867.20), markup 54.5% and maintained margin
- Actuals check OK / CHECK; drop-down validation on month and status

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real buying plans or real PO data

Test script: tools/sheets/d20261204/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
