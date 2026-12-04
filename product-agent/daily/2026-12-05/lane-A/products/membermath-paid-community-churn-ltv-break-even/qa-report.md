# QA report: MemberMath (2026-12-05, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 16 tests, hand-calculated): price 49, churn 5%, fees 5% -> lifetime 20 months, LTV 49 x 0.95 / 0.05 = 931 (980 with no fees); churn computed from cancels and starting members and a typed churn taking priority; zero or missing churn (no lifetime or LTV, no Infinity); steady state 400 and break-even members 1,500 / 46.55; the first projection months by hand (210, 219.5, 228.525 members; MRR 10,290; fees 514.50; profit 8,275.50); month 12 against the closed form 400 - 200 x 0.95^12; cumulative profit; retention uplift for -1 and -2 points (closed form) and churn never going below zero; cohort of 100 with no early cancels (95, 90.25...) and with early cancels of 15%, 8% and 5% (100, 85, 77, 72, then 5% a month); annual price blend; blank form (no NaN); losing months; CSV.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; the example KPIs and projection rows; typing digit by digit in churn, price, fixed cost, annual price and early-cancel fields keeps focus and updates results (regression); computed churn and the "use computed" button; the above/below break-even message; annual blend ($46.30); the uplift table and cohort table (with and without early cancels); notes typing; CSV; persistence after reload; clearing the example and the empty state; zero console errors.

## Not tested
- Safari, Firefox, real phones; JSON restore with a real file.
- Real communities: no owner has used it; example numbers are fictional and the reference notes are unverified context. Price changes, refunds, seasonality, upgrades between plans and taxes are not modelled.
