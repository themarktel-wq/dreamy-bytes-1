# QA report: Trip Planning Fee and Hourly Rate Sheet (2026-11-29)
## Tested
- Built with openpyxl (`tools/sheets/d20261129/trip_sheet.py`), recalculated by LibreOffice (independent engine): 153 formulas, 0 error values.
- Year summary (trips, fees, commission, income, hours, average hourly, chasing hours and share, net, net per hour, capacity share, vs target, trips below target) and every trip row (total hours, income, true hourly, hourly without chasing, fee needed, fee gap, flag) compared with an independent Python model: 0 mismatches. Default example: average hourly $35.02, chasing 19 h (10% of hours), net $4,760, 6 of 7 trips below the $40 example target.
- Edge workbooks verified: zero-hour rows, a chasing-only trip, a loss-making trip, zero fees/costs/capacity, and a 100% payment fee (no division errors; fee-needed left blank).
- Viewed the rendered Trips tab. During the build the verifier caught wrong Trips-column references in my Settings formulas; they were fixed and re-verified.
## NOT tested
- Not opened in Microsoft Excel or Google Sheets (LibreOffice only). Data validation and conditional formatting not clicked through.
- Model simplifications: income before tax; commission counted when received (no timing or clawbacks); yearly costs spread across the trips you list. Capacity: 20 trips.
- No earnings benchmark is used or claimed.
