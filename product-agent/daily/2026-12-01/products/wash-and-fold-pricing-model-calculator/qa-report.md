# QA report: Wash-and-Fold Pricing Model Calculator (d20261201-06)
Date: 2026-12-01. Everything listed under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 34 assertions, 0 failed. Hand-calculated expectations for a 15 lb order with 1 bag, 20 garments, 1 bulky item and 50% delivered: revenue 47.75 per pound (15 x 2.25 = 33.75 above the 30 minimum, plus 10 bulky and 4 delivery), 46.00 per bag, 44.00 per item; minimum order, overweight-bag charge (26 lb on one 20 lb bag adds 9.00; two bags no charge), no delivery/bulky, delivered share capped at 100%; cost parts (labor 10.80, utilities 4.50, supplies 0.75, bulky 2.00, delivery 3.00, card fee 1.4325, total 22.4825); machine hours 0.6; a two-type mix with weekly revenue 967.50, weekly profit 505.175, profit per order and per machine hour (14 machine hours); per-bag and per-item revenue for a heavy order (72.00 and 90.50); best model; no orders, blank inputs without NaN, no machine capacity (no divide by zero), zero revenue (margin n/a).
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): no console/page errors; the three models and per-order-type table render with the expected structure; the highest-profit row is highlighted; no horizontal overflow; lowering the per-pound rate to 1.50 lowers its profit; zero machine capacity shows "n/a"; adding an order type adds a row; blank wage shows no NaN; the price sheet for the per-bag model shows prices only (no cost, margin or profit words); in print view only the price sheet shows; inputs persist after reload.

## Not tested
- Safari/Firefox, real phones, an actual printed or PDF price sheet (only print CSS visibility was checked).
- Whether any model wins in a real shop or how customers react; the reference prices were taken from public pages and not verified. No market testing.

Result: PASS (shippable); evidence is Low-Med.
