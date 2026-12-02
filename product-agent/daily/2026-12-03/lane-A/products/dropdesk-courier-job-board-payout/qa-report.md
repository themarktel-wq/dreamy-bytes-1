# QA report: DropDesk (d20261203-A05)
Date: 2026-12-03. Everything under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 30 assertions, 0 failed. Hand-calculated: 30% of a 40 fee = 12; flat 8; 0.5 per km x 14 km = 7; failed and undelivered jobs earn nothing; blank, negative and unknown rule inputs; rounding to 2 decimals; status transitions (cannot assign without a driver, delivered and failed are final); weekly payout rows and totals (excluding unassigned and out-of-range jobs); client statement totals, paid and due; unpaid list per client oldest first; statement text; CSV quoting, injection guard and driver-pay column; JSON import validation.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): 20 checks, no page errors: empty board; adding clients and drivers with rules; a job starts as new, cannot advance without a driver, moves to assigned when a driver is picked, then picked up, delivered; payout shows 12 for the 30% driver and fees 40; statement shows the POD note and due 40.00; unpaid list and mark paid; mark failed; HTML in fields is escaped; backup export-import round trip restores 3 jobs and a bad import is rejected; persists after reload; no horizontal overflow; sample data board.

## Not tested
- Safari/Firefox, real phones, printing (print CSS only), the CSV and JSON download clicks (content unit-tested; the JSON round trip used the state object, not a downloaded file).
- More than a handful of jobs (hundreds of jobs per day) and multiple devices (data is per browser; backup/import is manual).
- Tap-to-advance on a physical touch screen. Evidence is medium confidence; no market testing.

Result: PASS (shippable).
