# QA report: FeeStack (2026-12-04, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 14 tests, hand-calculated): the plan's example (price 30: listing 0.20 + transaction 1.95 + processing 1.15 = fees 3.30; offsite ads 15% adds 4.50); net 20.70 (16.20 with ads) with materials 5 and packaging 1; offsite share of orders; the per-order cap; shipping charged counted in percentage fees while the label is a cost; a small order with ad spend and refunds; listing fee spread over sales per renewal; the closed-form price for a target margin gives the target margin when plugged back (three margins x three offsite shares) and also in the capped regime; impossible targets give null; zero order total (no NaN); the squeeze table; CSV quoting.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; sample result and squeeze table values; typing digit by digit in the price, offsite share, target margin, currency, product name and other fields keeps focus (regression); switching products; the sorted list and opening from it; changing fee profile values updates results; adding and deleting a product; an impossible target message; CSV; persistence after reload; sample removal and empty states; zero console errors.

## Not tested
- Safari, Firefox, real phones; JSON restore with a real file.
- Current real marketplace fees or opt-out rules: the defaults are examples from third-party guides and are not verified here. No seller has used it; sample products are fictional.
- Sales tax, currency conversion, income tax, volume tiers and multi-item orders are not modelled.
