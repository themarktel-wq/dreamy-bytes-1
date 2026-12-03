# QA: RTO Reason Log and Courier Scorecard

Tested:
- Playwright (Chromium): scorecard percentages for all 3 sample couriers checked against an independent count
- Total failures (12 of 60), cost of failures by hand, 6 cities, weekly rows
- Date filter, add parcel, CSV import with a quoted comma and a bad row skipped, CSV export, template, reload persistence, reset
- Print CSS hides the entry form; no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones
- Large CSV files (thousands of rows)
- Real courier exports (column names differ: map them to the template first)

Test script: tests/test_rtolog.js (kept outside the product folder)

Deviation from spec: none

State: pass
