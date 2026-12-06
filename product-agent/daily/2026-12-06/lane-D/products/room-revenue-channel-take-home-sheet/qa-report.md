# QA report: Room Revenue and Channel Take-Home Sheet

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice (independent engine): 762 formulas, 0 formula errors
- 68 value checks against a hand computation in Python from the 36 sample bookings (4 rooms, 3 months): available and occupied nights, occupancy, ADR, RevPAR, commission and take-home by month; by room; by channel; blended commission; the what-if (20% of OTA nights to direct): all match

## What was NOT tested
- Not opened in Microsoft Excel, Excel for Mac or Google Sheets (only LibreOffice); charts and layout not reviewed on screen
- Protection has no password
- Stays that cross a month end are counted in the month of check-in
- Fixed channel fees, card fees, lodging taxes and licence rules are not modelled
- The benchmark figures come from search summaries and conflict; they are labelled low confidence and are not targets

Test command: `tools/sheets/d20261206/laneD_b1.py + verify.py`
