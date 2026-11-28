# QA report: Repair Price and Margin Calculator (2026-11-29)
## Tested
- `tools/tests/repairprice.test.js`: 23 checks PASSED.
- Unit (node), against hand calculation: rounding rules incl. exact boundaries (up to next 5, next whole, .99, none, non-positive); screen repair (parts 60 + 45 min at 40/h: cost 94.50, raw 189.00, price 190, margin 50.3%, 48.8% after 3% returns, 195 to keep the target); battery (cost 32.90, price 70); SSD (price 200, 48.7% after returns, 210 to keep); zero reserve and zero returns; margin clamp below 100%; blank, negative and garbage inputs without NaN/Infinity; diagnostic credit (190 - 25 = 165, never below zero); CSV parser and import (quoted commas, bad numbers blanked, rows without device/repair skipped, errors); CSV export escaping and formula-injection guard.
- Browser (Playwright Chromium, 390x844): no horizontal page overflow; catalogue values and KPIs match hand calculation; red flag for margin below target; live recalculation; settings flow into prices; add/delete rows with HTML escaping; customer price list shows prices and diagnostic fee only (no costs or margins); print view and PDF; CSV import with skipped row and wrong-columns error; persistence after reload; CSV/JSON downloads; backup restore with a real invalid-file dialog; reset and empty catalogue; works with localStorage blocked; zero console errors. Viewed the price list screenshot.
- Several expectations in my own test file needed correcting (tests, not the product).
## NOT tested
- Only Chromium; not Safari, Firefox, a real phone or printer.
- No market price or markup benchmark is used or verified; results depend on user-entered numbers. Sales tax, discounts and bundled repairs are not modelled.
