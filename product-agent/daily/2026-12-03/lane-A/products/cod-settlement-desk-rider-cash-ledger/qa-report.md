# QA report: COD Settlement Desk (d20261203-A03)
Date: 2026-12-03. Everything under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 28 assertions, 0 failed. Hand-calculated: a rider with 10 orders (7 delivered 1,000 to 4,000 = 17,500 due, 2 failed, 1 returned) who hands in 17,000 gives a shortage of 500 and a balance of 500 owed; a second day with nothing new owed keeps the 500 carried; a third day with two payments (1,500 + 1,000) against 2,000 due gives an excess of 500 that clears the balance; a payment on a day with no orders carries forward (firm owes rider 100); other riders untouched; partial orders count the collected amount capped at the order amount; per-delivery and per-day pay with bonus and deductions; failed and returned orders give no cash; merchant totals; bulk paste (comma, space, semicolon, Rs prefix, thousands separators, bad lines reported by line number); slip text; CSV quoting and formula-injection guard; empty state.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): 18 checks, no page errors: empty state, add rider, bulk paste (3 added, 1 bad line reported and left in the box), "orders still out" warning, marking statuses, cash due, handing in 2,500 gives shortage 500 and balance 500, slip shows the shortage and pay (1,040), a deduction lowers pay to 940, next day shows 500 brought forward, merchant totals, no horizontal overflow, HTML in a ref is escaped, sample data (17,500 due, shortage 500), clear all.

## Not tested
- Safari/Firefox, real phones, an actual printed slip (print CSS only), the CSV download click (content unit-tested only).
- Reload persistence was exercised but not asserted beyond the page loading without errors.
- Multi-user use: data is per browser, one device. Large volumes (thousands of orders) not tried.
- Not payroll or legal advice; no market testing (evidence confidence medium per plan).

Result: PASS (shippable).
