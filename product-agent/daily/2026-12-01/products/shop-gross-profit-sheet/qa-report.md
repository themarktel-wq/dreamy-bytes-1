# QA report: Shop Gross Profit Sheet (2026-12-01)
## Tested
- Built with openpyxl (`tools/sheets/d20261201/shop_gp_sheet.py`), recalculated by LibreOffice (independent engine): 3,686 formulas, 0 error values.
- Compared with an independent Python model: every RO row (labor GP and %, parts GP and %, total sales, total GP and %, effective labor rate, flag), 12 weekly rows (Monday-based), 12 monthly rows and month keys, the ticket-type table with best and worst type, and the whole-log Summary (counts, sales, GP, GP %, labor and parts GP %, hours, effective rate, flagged counts by reason): 0 mismatches. Default example: 58 ROs, $24,257 sales, 47.6% GP, labor GP 64.9%, parts GP 26.0%, effective labor rate $116.70.
- Edge workbooks verified: zero-sales and zero-hour orders, an order outside both windows, a window crossing the year end, an unused ticket type, an unknown-type-free empty log.
- Viewed the rendered Weekly tab; example targets were adjusted so the sample does not flag almost every order.
## NOT tested
- Not opened in Microsoft Excel or Google Sheets (LibreOffice only): WEEKDAY(date,3), EDATE and TEXT(date,"yyyy-mm") are standard but only run in LibreOffice here. Data validation and conditional formatting not clicked through.
- Model simplifications: tech labor cost is entered by the user (no pay-plan logic); sublet, shop supplies, tax and discounts are not modelled; weeks start on Monday. Capacity: 300 orders, 8 ticket types.
- The example data is generated and fictional; no benchmark is applied or claimed.
