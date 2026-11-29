# QA report: Daycare Tuition Ledger (2026-11-30)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 16 tests) with 3 hand-calculated families: week start on Monday; tuition weeks and due dates (Monday and Friday due days); late pick-up fee (17:52 = 22 minutes -> $17; within grace, at grace and early pick-ups -> $0); cap, rate and grace as user settings; credits only for excused absences; late-payment fee timing (grace day payment counts as on time, current week not yet late); family A balance 1000 + 17 + 15 - 10 - 800 = $222; family B prepaid owes $0; family C $215; a family that stays behind is charged each week; credits count when judging lateness; fee set to 0 disables it; statements (opening/closing, ordering, counts); CSV; missing times give no NaN.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"; sample balances ($637, $320, $315; total $1,272); attendance fee preview and row; excused absence credit; payment clears a balance; changing the per-minute fee updates a balance; typing in the family rate and a rule field digit by digit keeps focus and value (regression test); adding a family; statement content and print media; CSV; persistence; sample removal; zero console errors.

## Not tested
- Safari, Firefox, real phones, real printers / actual PDF output; JSON restore with a real file; clipboard permission paths.
- Legal validity of any fee or rule: none is claimed. No daycare provider has used it; sample data is fictional.
- Holidays, part-week enrolment, sibling discounts, subsidies and taxes are not modelled.
