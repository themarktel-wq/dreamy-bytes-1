# QA report: Brand Deal Pipeline and Payment Chaser

Result: PASS (delivered)

## What was tested
- 31 automated checks (Playwright + Chromium): 6 deals with date maths including month ends and a leap year (2028-01-31 + 1 month = 2028-02-29, 2028-02-20 + 30 days = 2028-03-21, 2027-01-31 + 1 month = 2027-02-28), net from invoice vs from publish, overdue days, late fee 2000 x 1.5% x 17/30 = 17.00 only when the contract flag is on, paid deals never overdue, exclusivity overlap including the end date and case-insensitive categories, cash forecast buckets, draft wording and tone thresholds, deal added through the UI
- No horizontal overflow at 390px on all 6 tabs; reload persistence; no console errors

## What was NOT tested
- Safari, Firefox, real phones; the clipboard copy of drafts (drafts are selectable text, copy is manual)
- Time zones: dates are plain calendar dates
- Whether a late fee is enforceable: no legal advice; the user must check their own contract
- Restore-from-JSON through the file picker

Test command: `node tools/tests/d20261204_dealpipe.test.js <html>`
