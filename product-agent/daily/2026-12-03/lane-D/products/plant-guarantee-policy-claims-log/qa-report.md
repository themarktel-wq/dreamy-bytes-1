# QA report: Plant Guarantee Policy and Claims Log

Result: PASS (delivered)

## What was tested
- 36 automated checks (Playwright + Chromium): 6 sample claims across 4 categories, day-30 of a 30-day window eligible and day 31 not (and day 14 / day 15 for a 14-day window), repotted rule, no-receipt plus replacement-once reasons, claim before purchase date, credit expiry = claim date + 180 days, outstanding credit 87 on 2026-12-02 and 80 plus 7 expired on 2026-12-20, cost of guarantee 116 = 2.9% of 4000 sales, override approve and deny, policy edits re-check all claims
- No horizontal overflow at 390px on all 6 tabs; claim logged through the form; reload persistence; no console errors
- One real bug was found by the tests (re-checking claims after a policy change reset used store credit) and fixed before delivery

## What was NOT tested
- Safari, Firefox, real phones, real printer output of the sign
- JSON restore through the file picker
- Not legal advice: consumer-protection rules on guarantees and store credit differ by country and state, and the tool says so

Test command: `node tools/tests/d20261203_plant_guarantee.test.js <html>`
