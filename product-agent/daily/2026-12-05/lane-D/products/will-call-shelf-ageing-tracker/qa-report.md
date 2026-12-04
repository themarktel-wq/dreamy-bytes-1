# QA report: Will-Call Shelf Ageing Tracker

Result: PASS (delivered)

## What was tested
- 32 automated checks (Playwright + Chromium): 15 bags with hand-computed ages on 2026-12-10, nudge list (age >= 3 and no contact or last contact >= 3 days ago: boundary gap 2 no, gap 3 yes), return list at exactly the 10-day deadline, ageing buckets 2/3/2/2, weekly abandonment 0% then 50%, next-day changes, logging a contact removes the bag from the list, deadline 9/15/16 and nudge-start changes, closing a bag updates the week to 40%, name-like entry detection, bulk add, duplicate bag rejected
- Tab moves between settings fields without losing focus; no horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors

## What was NOT tested
- Safari, Firefox, real phones, real printer output of the shelf sheet
- Pharmacy law and payer rules: the tool counts days only and the user sets the deadline
- The name-like entry guard is simple (spaces or over 14 characters) and cannot catch every personal detail
- Restore-from-JSON through the file picker
- Not a compliance, HIPAA or GDPR tool

Test command: `node tools/tests/d20261205_shelf_tracker.test.js <html>`
