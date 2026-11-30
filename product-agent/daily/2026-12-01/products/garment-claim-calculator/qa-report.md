# QA report: Garment Claim Calculator (d20261201-07)
Date: 2026-12-01. Everything listed under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 32 assertions, 0 failed. Hand-calculated expectations: depreciation (2 of 8 years keeps 75%; beyond life keeps the 10% floor; new item 100%; no life set, depreciation off and negative age give no depreciation); a suit (400 x 75% = 300 plus an 18.00 cleaning charge = 318.00); wash-and-fold cap (10 x 1 lb x 2.25 = 22.50 against a value of 45.00, rule named); old suit at the floor (40.00); per-order cap with 700 already paid (50.00) and with the cap used up (0.00); half-damaged item (150.00, cleaning charge not refunded); charge refund off; per-item cap; depreciation off; multiple 0 means no cap; the wash-and-fold cap not applying to dry cleaning; strictest of two caps wins; blank policy and claim without NaN; approval and denial letters (content, working lines, reason, policy wording, no undefined/NaN); CSV quoting and formula-injection guard.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): no console/page errors; the example claim gives 318.00 with four working steps; no horizontal overflow; the letter fills in customer, company and signer; 700 already paid reduces the result to 50.00 and names the order cap; a wash-and-fold shirt gives 22.50 limited by the wash-and-fold cap; Denied shows 0.00 and the letter becomes a denial; saving adds log rows; CSV export has the expected header and row; blank price shows no NaN; print view shows only the letter; settings, claim and log persist after reload.

## Not tested
- Safari/Firefox, real phones, an actual printed or PDF letter (only print CSS visibility was checked).
- Legal suitability of any policy or letter wording in any jurisdiction (not reviewed by a lawyer; the README and tool say so). No market testing; evidence is Low-Med.

Result: PASS (shippable) with prominent not-legal-advice notices.
