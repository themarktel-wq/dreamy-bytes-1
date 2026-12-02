# QA report: LoadCheck (2026-12-03, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 17 tests, hand-calculated): fixed 1,500 per week over 3,000 miles = 0.50 per mile, break-even 1.70; the plan example (cost 1,530, dispatch 160, net 310, 2.222 per total mile, 15.5% margin); a thin (amber) load; a losing load under 25% deadhead (-490); a load that looks fine at 2.40 per loaded mile but pays 1.80 per total mile; deadhead after delivery; break-even gross gives net exactly 0 and the counter-offer gives exactly the target margin (including with fuel surcharge and detention); per-loaded-mile versus flat rates; driver pay per mile (break-even 2.20) and percent of gross; built variable cost; missing weekly miles; dispatch or margin percentages that leave nothing (counter-offer "not possible"); zero miles (null ratios, no NaN); reference-cost comparison; CSV quoting.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; profile line; the plan example typed digit by digit (verdict, cost, dispatch, rate per total mile vs break-even, break-even and counter-offer line-haul $1,663.04 and $1,865.85, reference comparison); thin, losing and per-mile rate cases; tolls; validation; save, open, edit and delete in history; the five sample statuses (3 take it, 2 thin, 1 pass after adding mine, then removed); typing digit by digit in the weekly miles and driver pay fields keeps focus; variable cost built from mpg ($0.733); missing weekly miles message; CSV; persistence after reload; sample removal; zero console errors.

## Not tested
- Safari, Firefox, real phones; JSON restore with a real file.
- Real loads, brokers or carriers: no dispatcher has used it; sample loads and costs are fictional examples.
- Taxes, factoring, broker credit, multi-stop loads, time value of waiting, and any regulation or contract rule are not modelled.
