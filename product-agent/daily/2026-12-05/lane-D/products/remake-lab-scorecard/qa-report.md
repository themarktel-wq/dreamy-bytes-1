# QA report: Remake and Lab Scorecard

Result: PASS (delivered)

## What was tested
- 31 automated checks (Playwright + Chromium): 30 orders and 4 remakes with hand-computed rates (Lab A 2/20 = 10%, Lab B 2/10 = 20%, overall 13.33%, staff 2/15 each), reasons 25% each, cost 360, credit by window (30 days 100%, 60 days 100%, 90 days 50%, 91 days 0%) = 190, net 170, boundaries 0/59/60/61/90/91 and a negative-days case, custom windows, warning only strictly above the threshold, unknown order number flagged without credit, trend by order month, CSV import skipping bad rows and adding a new lab, duplicate order number rejected
- Tab moves between settings fields without losing focus; no horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors

## What was NOT tested
- Safari, Firefox, real phones
- Real lab agreements: the credit windows are examples the user must replace
- Credit is computed on the remake cost the user enters; it does not model partial-remake credits
- Restore-from-JSON and CSV import through the file picker UI (import logic is tested)
- Not a compliance, HIPAA or GDPR tool; keep patient names and prescriptions out of it

Test command: `node tools/tests/d20261205_remake_scorecard.test.js <html>`
