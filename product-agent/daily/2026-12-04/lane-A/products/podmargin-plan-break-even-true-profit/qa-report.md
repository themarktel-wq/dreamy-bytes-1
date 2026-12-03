# QA report: PODMargin (2026-12-04, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 14 tests): the plan's example (24.99 tee, base 8.11 free vs 6.04 paid, fee 29 -> 15 orders); order total, fees, base, shipping and margin; free shipping; ad cost per sale and the remake allowance on base plus shipping; the offsite-ads share; a remake allowance raising the saving to (8.11 - 6.04) x 1.1; monthly profit = orders x net - fee - design costs; the best plan flipping at the break-even order count; paid plans that do not lower the base ("never"); baseline, cheaper, "wins below N orders" (checked against monthly profits at N-1 and N) and missing-base states; store totals across products and plans and a flag for a missing base cost; zero price and blank orders (no NaN); CSV.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px): expected values come from an independent model written in the test. No horizontal overflow, no "undefined"/"NaN"/"Infinity"; the per-plan net per sale and monthly profit for the sample tee, mug and poster; best plan at 60 orders and at 10 orders; typing digit by digit in the orders, base cost, plan fee, offsite-share, product name and notes fields keeps focus (regression); the slider; changing the baseline; whole-store totals and the "highest" mark; adding a plan with no base costs (missing note) and deleting it; a typed plan fee changes the break-even (14 orders at fee 29); adding and deleting a product; CSV; persistence after reload; sample removal and empty states; zero console errors.

## Not tested
- Safari, Firefox, real phones; JSON restore with a real file.
- Real provider prices, shipping rates or plan rules: the defaults are labelled examples from public reports and are not verified here. No seller has used it; sample data is illustrative.
- Tax, currency conversion, multi-item orders, volume discounts and customer-service time are not modelled.
