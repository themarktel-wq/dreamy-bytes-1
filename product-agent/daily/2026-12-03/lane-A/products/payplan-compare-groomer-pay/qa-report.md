# QA report: PayPlan Compare (2026-12-03, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 14 tests, hand-calculated): the plan's example (30 h x 17.5 = 525; 50% of 1,000 = 500; greater-of 525; 14 dogs - 9 = 5 x 4 = 20 -> 545); the second groomer (384 / 423 / 423 / 393); salon keeps and pay percent; changes versus the current plan (Sam B -25, C 0, D +20; Alex +39 / +39 / +9) and with another current plan or an invalid one; salon totals (909 / 923 / 948 / 938 on revenue 1,940); tips excluded from the commission base by default and included on request; greater-of by day (125 + 105 + 105 + 210 = 545, versus a weekly 525) and a strong-day case; the week boundaries (Sunday in, next Monday and previous Sunday out); bonus at or below the threshold and blank fields; no hours or no revenue (null ratios, no NaN); latest week; CSV.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; the sample week and salon KPIs ($1,940, 25 dogs, 54 h, $35.93 per hour); every plan row for the salon, Sam and Alex including the red row; previous / next week and the date picker; adding and deleting a ticket (typed digit by digit) and its effect; typing digit by digit in the commission, name, currency and reference-note fields keeps focus (regression); changing the current plan; adding and removing a groomer with blank fields; tips and day-mode settings ($512.50 and $587.50 for Sam); print media; CSV; persistence after reload; sample removal and the empty state; zero console errors.
- A phone screenshot was viewed.

## Not tested
- Safari, Firefox, real phones, real printers / PDF output; JSON restore with a real file.
- Real salons or groomers: no owner has used it; sample data is fictional. Local pay rules (minimum wage, overtime, tip treatment), other salon costs, points-based bonuses and multi-week averages are not modelled.
