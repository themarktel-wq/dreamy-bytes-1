# QA report: Authorized Visits Countdown Board

Result: PASS (delivered)

## What was tested
- 31 automated checks (Playwright + Chromium): 9 patients with hand-computed remaining visits, days to expiry and traffic lights including boundaries (3 visits left = amber, 4 = green; 14 days = amber, 15 = green; expires today; expired yesterday), overused visits, visit after the end date, re-authorization due date = end minus 14 days, pending and overdue logic, 5th visit beyond authorization flagged, approval adds visits and extends the end date, threshold change, denied-visit counts, CSV import skipping a blank ID, name-like IDs rejected in the form
- Tab moves between settings fields without losing focus; no horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors

## What was NOT tested
- Safari, Firefox, real phones, real printer output
- Any payer rules: the tool counts visits and days only and does not verify anything with a payer
- The name-like ID check is a simple guard (spaces or very long text), not a guarantee that no personal data is entered
- Restore-from-JSON and CSV import through the file picker UI (import logic is tested)
- Not a compliance, HIPAA or GDPR tool

Test command: `node tools/tests/d20261205_visits_board.test.js <html>`
