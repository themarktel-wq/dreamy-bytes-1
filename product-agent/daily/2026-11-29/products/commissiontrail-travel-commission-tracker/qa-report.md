# QA report: CommissionTrail (2026-11-29)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 14 tests): expected commission rounding; pay date = travel end + supplier lag, override, blank and unknown supplier; overdue days (51 / 0 / 0 / 119 / paid 0 / 26 / 1) and the boundary at the pay date; outstanding for unpaid, paid and over-received bookings; short-paid shortfall and tolerance; ageing buckets and bucket edges (30/31/60/61/90/91) with counts and amounts (total $1,210); supplier summary; monthly summary grouping; chase list ordering; follow-up message content (confirmation, client, dates, expected, received, shortfall, days overdue, total, signature, no placeholders); CSV rows with computed columns; garbage input.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"/unfilled placeholders; sample KPIs (expected $1,680, received $820, outstanding $860, overdue $480); overdue and short-paid flags in the table; ageing table amounts; short-paid list; follow-up messages per supplier; your name and agency in the message; changing a supplier's pay lag changes pay dates and creates a new follow-up; editing a booking (typing digit by digit keeps focus, expected commission updates live, partial receipt shows the shortfall, marking paid zeroes the outstanding and warns about the shortfall); adding a booking; search and status filter; monthly summary; CSV; persistence; sample removal; zero console errors.
- Bug found by the browser test and fixed: tabbing between fields in the booking editor re-rendered the editor and lost what was typed next; the editor now only refreshes live figures (and the supplier table is not rebuilt while one of its fields has focus).

## Not tested
- Safari, Firefox, real phones; clipboard permission paths; JSON restore with a real file.
- Real advisors and real supplier behaviour: no advisor has used it; sample data, pay lags and rates are fictional. No effect on actual commission recovery is claimed or measured.
- Currencies other than a plain "$" label, taxes and per-supplier commission rules are not modelled.
