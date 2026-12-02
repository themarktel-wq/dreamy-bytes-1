# QA report: RateCard Pro (2026-12-03, lane A)
## Tested
- `tools/tests/d20261203a_ratecard.test.js`: 21 checks PASSED.
- Unit (node), against the spec and hand calculation: base 35 including 10 miles with 14 miles at 2.50 beyond = 45.00; 20 min wait with 15 min grace at 1.00/min = 5.00 (exactly at grace adds nothing); 14 miles + 20 min wait + 5% fuel = 52.50 with estimated cost 35.90 and margin 31.6%; all options (weekend, urgent, return, after-hours, holiday, 2 stops) = 221.00 with both legs costed (61.80, margin 72.0%); printed lines always add up exactly; below-cost warning; blank, negative, junk and zero-speed inputs without NaN.
- Browser (Playwright Chromium, 390x844): no horizontal page overflow; wait-rate suggestion; default and all-options quotes match hand calculation; red below-cost warning; copy quote text with the working; rate card content; print view shows items and total only (no costs or margin) with HTML escaped, and a PDF is produced; presets (save/load/delete, empty name rejected); persistence after reload; JSON backup/restore with a real invalid-file dialog; reset and blank rates; works with localStorage blocked; zero console errors. Viewed the quote screenshot.
## NOT tested
- Only Chromium; not Safari, Firefox, a real phone or printer.
- Cost estimate is simple (distance x cost per unit + time x hourly target); it ignores tolls, parking, driver pay differences and empty return legs unless "Return trip" is ticked. No tax, discounts or multi-currency.
- Reference figures in the tool come from public rate cards seen in research (not re-verified); no claim that these prices win business.
