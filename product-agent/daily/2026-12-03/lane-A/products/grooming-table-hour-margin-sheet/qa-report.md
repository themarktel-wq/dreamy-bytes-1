# QA report: Grooming Table-Hour Margin Sheet (2026-12-03, lane A)
## Tested
- Built with openpyxl (`tools/sheets/d20261203a/tablehour_sheet.py`), recalculated by LibreOffice (independent engine): 3,091 formulas, 0 error values.
- Compared with an independent Python model: every ticket row (net price, revenue, table-hours used and blocked, groomer pay, supplies, margin, revenue per table-hour, no-show cost), all 19 Summary values, the By Service table (tickets, average price, average minutes, revenue and margin per table-hour) and best/worst service: 0 mismatches. Spec check: price 90 for 90 minutes = 60 per table-hour. Default sample: 32 tickets (4 no-shows), utilisation 30.6%, revenue $1,460, $47.74 per used table-hour, margin after overhead -$291, empty-slot estimate $3,210.
- Edge workbooks verified: Percent pay with supplies %, zero tables, blank actual minutes (falls back to booked), a no-show with deposit, a service not on the list (ignored in By Service), an unused service, and an empty ticket log.
- Viewed the rendered Summary tab; sample settings were adjusted so the example shows realistic utilisation.
## NOT tested
- Not opened in Microsoft Excel or Google Sheets (LibreOffice only). Data validation (Hourly/Percent, Y/N, service list) and conditional formatting not clicked through.
- Model simplifications: no-shows are unpaid for the groomer; overhead is a flat weekly amount; weeks covered is entered by the user, not detected from dates. Capacity: 300 tickets, 10 services.
- No industry benchmark is applied or claimed.
