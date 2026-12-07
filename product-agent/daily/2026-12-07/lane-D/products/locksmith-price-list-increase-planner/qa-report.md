# QA report: Locksmith Price List and Annual Increase Planner

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 187 formulas, 0 formula errors
- 53 value checks against a hand computation in Python (lockout = (35 + 20) minutes x (35 + 2.60 overhead) + 25 km x 0.55 = 48.22 cost, price 85 at a 40% margin rounded up to $5), all four job types, margins, the weighted average price and cost, the increase scenario, the price needed to keep margin, variable cost and contribution, break-even jobs per month and per week, print sheet: all match

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice); layout not reviewed on screen
- Protection has no password
- The market prices are placeholders, not data; no consumer price ranges are included
- Break-even assumes your job mix and volume stay the same
- Not legal or tax advice; licensing and record rules are not covered

Test command: `tools/sheets/d20261207/laneD_b1.py + verify.py`
