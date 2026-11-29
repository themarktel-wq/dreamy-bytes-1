# QA report: Fee Compare (d20261130-08)
Date: 2026-11-30. Everything listed under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 32 assertions, 0 failed. Hand-calculated expectations for a 60-hour project at 100 per hour with a 6,000 flat fee, 20,000 product spend at 25% markup and a 40,000 budget at 12%: fees 6,000 / 6,000 / 5,000 / 4,800 and effective rates 100 / 100 / 83.33 / 80; at +20% hours (72 h) flat 83.33, hourly 7,200 at 100, cost-plus 69.44, percentage 66.67 and the change per hour; best model at the estimate (tie goes to the first listed, flat) and at the overrun (hourly); hourly billing cap (+10% cap: 6,600 billed and 91.67 per hour; cap not reached at +5%; cap 0% bills the estimate only); hours that pay the target rate (66.67 for the flat fee); zero hours, blank inputs without NaN, negative overrun treated as 0, bad hours ignored, and a large budget making the percentage fee best.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): no console/page errors; 60 total hours; comparison rows match the hand values; best row highlighted; no horizontal overflow; the cap changes the hourly row (6,600 / 91.67); overrun 0% removes the change; adding a phase updates the total and the flat-fee rate (85.71 at 70 h); blank rate shows no NaN; inputs and phases persist after reload; print view hides the header and buttons and keeps the table.
- A first version showed "hours that pay your target" for the hourly row, which is meaningless; it now shows "any hours, if billed".

## Not tested
- Safari/Firefox, real phones, an actual printed or PDF page (only print CSS visibility was checked).
- Whether the example fees or the marketplace ranges suit any real market; the ranges are context text only. No market testing.

Result: PASS (shippable); evidence for the concept is Low-Med (marketplace/guide data).
