# QA report: Sign Quote Builder with Shop Rate

Result: PASS (delivered)

## What was tested
- 25 automated checks (Playwright + Chromium): 5 hand-computed quotes (banner: 31 x 1.1 x 2 = 68.20, subtotal 138.20, price 158.93 and $8.83 per sq ft below the floor; channel letters: subtotal 1,642.40, price 1,888.76; minimum charge; A-frame; vehicle lettering with the subcontractor check at $28.00 per sq ft), a strict floor boundary (exactly $20 per sq ft is not below), zero area, empty quote, CSV rows, lines and templates through the UI, live recalculation, customer quote hides cost details
- Tab moves between fields without losing focus; the first click on Save right after typing works; no horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors
- Two real UI bugs found by the tests and fixed (details in the product notes): results re-rendered on blur and swallowed the first click on a button, and the confirmation toast covered buttons for 2.4 seconds

## What was NOT tested
- Safari, Firefox, real phones, saving the customer quote as PDF on each browser
- Whether any markup or floor suits a shop: the numbers are placeholders from public advice that varies widely
- Restore-from-JSON through the file picker
- Terms text is a template, not legal advice

Test command: `node tools/tests/d20261207_sign_quote.test.js <html>`
