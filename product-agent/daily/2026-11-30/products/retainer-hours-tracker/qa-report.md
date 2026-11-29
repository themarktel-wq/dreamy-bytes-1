# QA report: Retainer Hours Tracker (2026-11-30)
## Tested
- Built with openpyxl (`tools/sheets/d20261130/retainer_sheet.py`), recalculated by LibreOffice (independent engine): 1,584 formulas, 0 error values.
- Compared with an independent Python model: the 12 month keys; all eight Monthly blocks for every client and every month (hours used, carried in with caps and opening balances, available, remaining, overage hours, overage billing, usage %, effective hourly rate); blank client rows are zero; the Month View for the chosen month (fee, used, available, remaining, usage %, alert text, overage, billing, effective rate) and its totals: 0 mismatches. Example month 2026-11: Pixel Forge at 113% (2.0 overage hours, $180), Northwind and Harbor Legal "Over 75%".
- Edge workbook verified: zero included hours, a rollover cap of 0, a rollover with no cap, opening carried hours, hours outside the 12-month window, hours for an unknown client, and a window starting in December crossing the year end.
- Viewed the rendered Month View tab; a truncated label column was widened afterwards.
## NOT tested
- Not opened in Microsoft Excel or Google Sheets (LibreOffice only): EDATE / TEXT(date,"yyyy-mm") / SUMIFS are standard but only run in LibreOffice here. Data validation lists and conditional formatting not clicked through. The "Month to view" cell must contain text such as 2026-11 (pick from the list).
- Model simplifications: rollover only carries positive remaining hours; unused hours beyond the cap expire; no proration for part months; no tax. Capacity: 10 clients, 300 log rows, 12-month window.
