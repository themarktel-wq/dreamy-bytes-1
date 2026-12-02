# QA report: RideNet (2026-12-03, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 14 tests): the plan's example (4 h, gross 52, fees 6, 60 km at 15 km/l, fuel 3.5/l, 0.1/km -> fuel 14, vehicle 6, net 26, 6.5 per hour, 0.433 per km); overnight shifts, zero hours, zero distance, zero deliveries (null, never NaN); blank fuel economy; miles/gallons; a losing shift; totals of the 12 sample shifts (48.5 h, gross 578, fees 71, 660 km, 101 deliveries) checked against an independent calculation; grouping sums to the total; weekday and week-start helpers; worst-five ordering; the break-even fuel price makes the net exactly zero; a 1.00 higher fuel price lowers net by exactly litres used; CSV quoting.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; sample KPIs ($287.00 net, $5.92 per hour, $0.435 per km, $2.84 per delivery); typing digit by digit in the shift form and settings keeps focus (regression); live preview; add, edit and delete a shift; the summary tables and break-even sentence ($10.02 per litre); fuel price, unit, currency and reference-rate settings; missing fuel economy guard; CSV download; persistence after reload; sample removal; empty-state tables; zero console errors.
- A phone screenshot was viewed.

## Not tested
- Safari, Firefox, real phones; JSON restore with a real file; real printers.
- Accuracy against any app's real payouts: no rider has used it; all sample data is fictional and the starting settings are examples.
- Taxes, waiting time between shifts, multiple vehicles and GPS tracking are not modelled.
