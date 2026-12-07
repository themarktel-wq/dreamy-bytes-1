# QA report: Case Document Checklist and Status Board

Result: PASS (delivered)

## What was tested
- 34 automated checks (Playwright + Chromium): 6 cases with hand-computed deadline flags (today and 7 days = due soon, yesterday = overdue, 8 days = ok, all submitted = done, none), stuck items (5 days inclusive, 3 and 4 days not), progress, passport validity boundaries (exactly 6 months after return is ok, one day short is flagged), month-end arithmetic (Aug 31 + 6 months = Feb 29 2028), per-destination rule, mismatch detection ignoring case, spacing and passport punctuation, board summary, name-like IDs rejected, CSV import rejecting blank and name-like IDs, checklist, case and documents through the UI
- Tab moves between settings fields without losing focus; no horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors

## What was NOT tested
- Safari, Firefox, real phones
- Any official requirement: no checklist content is shipped and none was checked against an official source
- The name-like ID guard is simple (spaces or length) and cannot catch every personal detail
- Dates entered in different formats are flagged as differences
- Restore-from-JSON and CSV import through the file picker UI (import logic is tested)
- Not legal or immigration advice, no eligibility or outcome claims

Test command: `node tools/tests/d20261206_case_board.test.js <html>`
