# QA: Kennel Run Profit and Add-On Mix Sheet

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 86 formulas
- 6 value checks against an independent Python model match: revenue, profit, break-even occupancy, base what-if equals P&L, price +5% and occupancy 60% scenarios

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real kennel data; all inputs are examples
- Seasonal staffing changes (labor is modelled as fixed)

State: pass
