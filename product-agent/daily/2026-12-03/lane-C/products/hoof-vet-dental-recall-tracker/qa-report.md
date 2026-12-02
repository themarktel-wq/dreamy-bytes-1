# QA: Hoof, Vet and Dental Recall Tracker

**Tested**
- Built with openpyxl (tools/sheets/d20261203/lanec2.py). A twin build with a fixed as-of date (2026-12-03) was recalculated with LibreOffice headless: 6,463 formulas, zero errors, 23 value checks (per-item status and days left, counts of OVERDUE, NO RECORD and DUE SOON, planned yearly cost, actual 12-month and monthly cost, the recall list for one owner and the barn recall list) computed independently in Python and matched. The shipped file differs only in the As-of cell (=TODAY()); it was also recalculated: 6,464 formulas, zero errors.

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- The shipped file uses =TODAY(); sample statuses drift as time passes (type 2026-12-03 in Settings to see the sample as designed)
- Intervals and costs are placeholders, not veterinary or market guidance
- Capacity: 40 horses, 8 services, 600 log rows; not tested with a real barn's records

State: pass
