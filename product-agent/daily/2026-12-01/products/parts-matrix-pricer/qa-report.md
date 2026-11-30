# QA report: Parts Matrix Pricer (2026-12-01)
## Tested
- `tools/tests/partsmatrix.test.js`: 26 checks PASSED.
- Unit (node), against hand calculation: bracket lookup (lower bound inclusive, open-ended last bracket, below the first, empty matrix, list order irrelevant); markup prices (8 -> 16.00, 10 -> 17.00, 49.99 -> 84.98, 60 -> 90.00, 200 -> 270.00, 600 -> 750.00); margin method (8 / 0.60 = 13.33; 150 / 0.70; flat 40% of 60 = 100.00; margin above 95 treated as 95); rounding rules incl. exact boundaries; blank, negative and junk inputs without NaN; whole parts mix (matrix revenue 667, GP 225 = 33.7%; flat 50% revenue 663, GP 221 = 33.3%; matrix +4.00); empty list; parts parsing (header, optional quantity, $ sign, quoted comma, tab-separated, bad lines skipped); CSV export escaping and formula-injection guard.
- Browser (Playwright Chromium, 390x844): no horizontal page overflow; parts table and compare tab match hand calculation; flat % changes the comparison; method switch; rounding rule; bracket edit, add and delete with a duplicate-start warning; paste parts with counts and skipped lines; blank row, HTML escaping, live price; CSV import and a rejected empty file; persistence after reload; CSV and JSON downloads; backup restore with a real invalid-file dialog; reset and empty list; works with localStorage blocked; zero console errors. Viewed the compare screenshot.
- Several expectations in my own test file needed correcting (tests, not the product).
## NOT tested
- Only Chromium; not Safari, Firefox or a real phone.
- No market markup or margin benchmark is used or verified. Comparisons assume the same sales volume under both pricing methods (no demand effect). Sales tax, core charges and discounts are not modelled.
