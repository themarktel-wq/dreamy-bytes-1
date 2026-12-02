# QA: Holiday Peak Booking and Deposit Planner

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 937 formulas
- 11 value checks against an independent Python model all match: stay revenue booked, deposits held, expected cancels, revenue lost, kept by policy, refilled from waitlist, net revenue at risk, and the net at risk for each of the three compared policies

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real kennel data; the example cancel rates and deposit effects are made up
- Whether a given deposit or fee is allowed where the business operates

State: pass
