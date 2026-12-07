# QA report: Proof Approval and Revision Tracker

Result: PASS (delivered)

## What was tested
- 31 automated checks (Playwright + Chromium): 6 jobs with statuses, revision counts and charges (4 rounds, 2 free, $25 each = $50; free rounds 4 and 0), due dates from approval in working days (Mon + 5 = Mon, Wed + 5 = Wed, Fri + 3 = Wed, Saturday + 1 = Monday, year end), waiting alert boundaries at 2, 3 and 4 days, approval needing who, how and when, an approval made stale by a newer proof, change requests only on a waiting proof, CSV rows, job, proof, change request and approval through the UI
- Tab moves between policy fields without losing focus; the first click on a button right after typing works; no horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors

## What was NOT tested
- Safari, Firefox, real phones, printing the approval form
- Public holidays (only weekends are skipped)
- Whether an approval is legally binding: the tool records what you enter and says it is not legal advice
- Restore-from-JSON through the file picker

Test command: `node tools/tests/d20261207_proof_tracker.test.js <html>`
