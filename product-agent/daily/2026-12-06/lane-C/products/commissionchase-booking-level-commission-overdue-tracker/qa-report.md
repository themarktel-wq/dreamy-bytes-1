# QA: CommissionChase: Booking-Level Commission and Overdue Tracker

**Tested**
- Built with openpyxl (tools/sheets/d20261206c/lanec1.py). Recalculated with LibreOffice headless: 2,377 formulas, zero errors, 74 value checks (expected commission and share, outstanding, days overdue for every overdue row, and dashboard totals computed independently in Python and matched). Chase list and summary-by-supplier output read from the recalculated file.

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- Supplier payment days are placeholders: real triggers differ by supplier (final payment, departure, return)
- Host agency splits, chargebacks and cancellation clawbacks are not modelled beyond the split %
- Capacity: 200 bookings, 25 suppliers
- No real agency data

State: pass
