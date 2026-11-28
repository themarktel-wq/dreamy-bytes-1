# QA report: Recurring Plan Pricer (d20261129-02)
Date: 2026-11-29. Everything listed under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 44 assertions, 0 failed. Hand-calculated expectations for: hourly cost 45, visit cost 43.50, initial cost 75; quarterly annual cost 191.40 (174.00 with no callbacks, 208.80 at 20%); price at 35% margin 294.46 (73.62 per visit) with the margin coming back as exactly 35%; rounding the per-visit price up to the next 5 (75, annual 300, margin 36.2%) including exact multiples, floating-point safety and no rounding when the step is 0; margin and profit at a price you already charge; break-even callback % (72.4% at a 300 annual price); sensitivity at 0 / 10 / 20% callbacks; first-year revenue, cost and profit with the initial fee; 35% margin for 4, 6 and 12 visits; zero visits, margin clamped at 95%, zero margin, fractional visits, blank inputs without NaN.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): no console/page errors; example inputs show 45.00 per hour, 43.50 per visit, quarterly 191.40 annual cost, 74.00 per visit and 296.00 per year at 35.3% margin; callback test rows computed correctly; entering today's price 250 shows 23.4% margin and a 44% break-even callback; changing the callback allowance and rounding updates the table; a custom plan row works; blank labor shows no NaN; no horizontal overflow; the print view shows only the price sheet, and the sheet contains no cost, margin or profit words; inputs persist after reload.

## Not tested
- Safari/Firefox, real phones, an actual printed or PDF price sheet (only print CSS visibility was checked).
- Accuracy of any cost for a real pest company; all numbers are examples. No callback or retention benchmark exists in the tool by design.
- No market testing.

Result: PASS (shippable).
