# QA: Counselling Practice Fee and Break-Even Calculator

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 49 formulas
- 5 value checks against an independent Python model all match (minimum fee, standard fee, revenue and take-home at 25 sessions a week, income lost to no-shows)

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real business data; all numbers are made-up examples
- Market prices or demand (no market testing)

State: pass
