# QA: Accessory Margin and Bundle Pricer

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 444 formulas, zero formula errors
- Hand checks: case margin 75%, gross profit 27,000, two bundles (discount 13.73%, margin 60.45%, lowest safe 1,740, break-even discount 65.88%; kit below target, lowest safe 5,020), total revenue and a what-if cell
- Drop-down validation present on category and bundle items

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real shop data

Test script: tools/sheets/d20261204/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
