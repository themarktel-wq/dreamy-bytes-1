# QA report: Upfront Written Quote and Job Ticket

Result: PASS (delivered)

## What was tested
- 31 automated checks (Playwright + Chromium): 5 hand-computed jobs (196 = 49 + 85 + 62; after-hours 25% + 6.40 travel = 251.40; tax 8% on 100 = 108; five key copies + service call = 69; a 0.333 quantity rounds to $28.31), invalid lines and approvals rejected, price lock (approved items cannot be removed, after-hours and distance cannot change, price-list edits do not change an approved quote), a pending change that leaves the approved total at 196 with a proposed 216, withdrawing a change, second approval locking 216 with two approval records, price list, job, items, approval and invoice through the UI
- Tab moves between fields without losing focus; no horizontal overflow at 390px on all 6 tabs; reload persistence; no console errors

## What was NOT tested
- Safari, Firefox, real phones, printing invoices
- Any local licensing, record-keeping or consumer rule: the user enters the details their area requires and the tool is not legal advice
- Payment taking: the tool records quotes and approvals only
- The typed-name approval and timestamp are a record, not a verified signature
- Restore-from-JSON through the file picker

Test command: `node tools/tests/d20261207_job_ticket.test.js <html>`
