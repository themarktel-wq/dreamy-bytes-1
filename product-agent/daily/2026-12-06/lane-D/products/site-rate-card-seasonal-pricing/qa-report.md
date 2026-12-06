# QA report: Site Rate Card and Seasonal Pricing Planner

Result: PASS (delivered in backfill)

## What was tested
- Recalculated in LibreOffice (independent engine): 189 formulas, 0 formula errors
- 45 value checks against hand computations in Python for the sample (10 sites, 3 seasons): nightly rates, weekend and holiday prices, weekly price, scenario revenue current vs new: all match
- Built by the lane's build-1 session (tools/sheets/d20261206/laneD_b1.py); re-verified here in the backfill by a second recalculation

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- Season multipliers, weekend uplift, holiday surcharge and weekly discount are labelled examples from public guides (plan evidence C5, medium) that disagree with each other. Occupancy in the scenario is the user's assumption, not a forecast
