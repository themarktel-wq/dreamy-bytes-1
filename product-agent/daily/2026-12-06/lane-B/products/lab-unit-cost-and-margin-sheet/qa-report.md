# QA: Lab Unit Cost and Margin Sheet

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 344 formulas
- 8 value checks against an independent Python model all match (cost and margin for three products, margin per hour, monthly contribution, break-even units, rush fee and overtime cost)

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real business data; all numbers are made-up examples
- Market prices or demand (no market testing)

State: pass
