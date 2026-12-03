# QA report: Jewellery Pricing and Keystone Sheet

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 721 formulas, 0 formula errors
- 15 value checks against a hand computation (materials $12, 1.5 h at $30, 20% overhead, 40% margin): full cost 68.40, retail 114, keystone 57, triple keystone 38, margin at keystone -20%, retail needed 183, fees 11.28, take-home 102.72, profit 34.32, pay per hour 52.87, line sheet lookup: all match
- Rounding uses ROUND before CEILING so 68.4 / 0.6 does not round up to 115 by floating-point noise (found and handled while building)
- A column-reference bug in my first draft (take-home subtracted the wrong column) was caught by the checks and fixed

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice); on-screen layout not reviewed
- Protection has no password
- Marketplace fee defaults (listing, transaction, processing, ads) come from search summaries and may be out of date; the user must check current fees. Shipping, taxes, refunds and currency fees are not modelled
- Jewellery marking and description rules are not covered

Test command: `tools/sheets/d20261204/laneD_b1.py + verify.py`
