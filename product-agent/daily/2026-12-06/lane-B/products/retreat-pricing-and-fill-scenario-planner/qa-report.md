# QA: Retreat Pricing and Fill-Scenario Planner

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 42 formulas
- 8 value checks against an independent Python model all match (fixed costs, variable cost, price, break-even guests, profit at three fill levels, profit after cancellations)

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real business data; all numbers are made-up examples
- Market prices or demand (no market testing)

State: pass
