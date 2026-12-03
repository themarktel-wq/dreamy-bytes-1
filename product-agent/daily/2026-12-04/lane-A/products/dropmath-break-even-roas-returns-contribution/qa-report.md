# QA report: DropMath (2026-12-04, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 15 tests, hand-calculated): the plan's example (fees 2.9% + 0.30 on 40 = 1.46; loss per return 12 + 5 = 17; 10% returns = 1.70; contribution 19.84; break-even ROAS 40 / 19.84 = 2.016); 20% and 30% buffers; profit at a ROAS (3.84 at 2.5x, zero at break-even); platform fee and chargeback reserve; partial recovery on returns (lamp case 20.415); the full-refund model (17.04); COD (25% RTO, loss 10, confirmation 0.50 -> 14.25; the sample 7.70, ROAS 3.25); the return-rate table for card and COD products; losing products (no break-even ROAS, no NaN); blank fields; CSV quoting.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; the sample result panels and rate table; typing digit by digit in price, return rate, reserve, ROAS, RTO, name, currency and notes keeps focus (regression); the card/COD toggle shows and hides the right fields; a losing product's message; the list and opening from it; the full-refund setting and the buffer slider; CSV; persistence after reload; sample removal and empty states; zero console errors.

## Not tested
- Safari, Firefox, real phones; JSON restore with a real file.
- Real stores, real ad accounts or measured return / RTO rates: no dropshipper has used it; sample products are fictional, and the reference figures in the notes box are unverified context.
- Taxes, currency conversion, subscriptions, upsells and repeat purchases are not modelled.
