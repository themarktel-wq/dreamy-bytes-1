# QA report: PlatformMath (2026-12-05, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 15 tests, hand-calculated): cost at 1,500 a month with a 100 average sale (Starter example 39 + 112.50 + 48.00 = 199.50; the other plans 167, 162, 97); annual billing fee and fallback; the plan example (39 + 7.5% vs 119 + 0% cross at 80 / 0.075 = 1,066.67, also with identical card processing); the plans cost the same at the crossover and the pricier plan wins above it; no crossover when rates are equal or one plan is always cheaper; the fixed fee per order through the average sale (and ignored at an average price of 0); ranking; crossovers sorted; winning ranges checked against a brute-force scan every 0.5 up to 6,000 and for the sample (Starter to 120, Mover to 140, then Own); annual-billing crossover (90 / 0.075); single or no plans; blank fields (no NaN); CSV quoting.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; the cheapest-plan verdict and table; the ranges and crossover tables; typing digit by digit in revenue, average price, months, revenue levels, plan fee and plan name fields keeps focus and updates results (regression); the slider; annual billing; adding plans up to 8 and the limit alert, deleting plans; the decision sheet and print media; CSV; persistence after reload; example-row removal and empty states; zero console errors.

## Not tested
- Safari, Firefox, real phones, real printers / PDF output; JSON restore with a real file.
- Real platform prices, fees and rules: the example rows are labelled examples from conflicting third-party articles and are not verified. No course creator has used it.
- Features, support, trial periods, refunds, taxes and currency conversion are not modelled.
