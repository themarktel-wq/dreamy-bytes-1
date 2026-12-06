# QA report: Room Revenue and Channel Take-Home Sheet

Result: PASS (delivered in backfill)

## What was tested
- Recalculated in LibreOffice (independent engine): 762 formulas, 0 formula errors
- 68 value checks against hand computations in Python for the sample data (4 rooms, 3 months): occupancy, ADR, RevPAR by month and room, channel revenue, commission, take-home and blended rate, what-if shift: all match
- Built by the lane's build-1 session (tools/sheets/d20261206/laneD_b1.py); re-verified here in the backfill by a second recalculation

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice)
- Protection has no password
- Benchmarks (plan evidence B2) are public figures that vary a lot between sources; they are labelled reference only. Fixed channel fees and lodging tax are not modelled. A booking is counted in its check-in month
