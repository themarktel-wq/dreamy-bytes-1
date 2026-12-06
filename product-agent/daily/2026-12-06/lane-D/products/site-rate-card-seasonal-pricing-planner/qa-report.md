# QA report: Site Rate Card and Seasonal Pricing Planner

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 189 formulas, 0 formula errors
- 45 value checks against a hand computation in Python (10 sites, 3 seasons, 3 holidays): nights per season, weekday and weekend rates with half-up rounding, 7-night prices, holiday prices (including the season lookup by date), revenue now and new per site type and in total: all match

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice); print layout not reviewed on paper
- Protection has no password
- Occupancy and demand response are the user's assumptions: the scenario cannot predict how guests react to prices
- Season date ranges must not overlap (the sheet does not check)
- Taxes, fees and posted-rate rules are not covered

Test command: `tools/sheets/d20261206/laneD_b1.py + verify.py`
