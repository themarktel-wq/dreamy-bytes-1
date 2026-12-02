# QA: Trainer Capacity and Package Price Sheet

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 62 formulas, zero formula errors
- Hand check: revenue needed 96,521.74, minimum hourly rate 116.57, group price 167, board-and-train 1,515 and scenario 1 revenue 48,300 all match
- Data validation present on Inputs, Packages, Scenarios and Capacity

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real trainer data

Test script: tools/sheets/d20261203/laneb_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
