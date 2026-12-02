# QA: Puppy Class Cohort and Waitlist Board

Tested (Playwright, Chromium, 29 checks, all pass):
- Date math with fixed dates: exactly 8 weeks (56 days) is allowed, 55 days is too young; exactly 21 weeks at the last class flags age-out, 20 weeks 6 days does not; a leap-year case
- Vaccine deadline = start minus lead days; a vaccine date after it is flagged
- Class full: offer refused. After a withdrawal: offer skips ineligible waitlist entries and picks the first eligible one; waitlist positions renumber
- No eligible entry: clear message. Fixing a vaccine date makes the puppy eligible
- Editing the age window updates flags; CSV export has header and one row per puppy with flags
- Add, delete, persistence after reload, Reset, print shows the roster only, no horizontal overflow at 390px wide, no console errors

NOT tested:
- Firefox, Safari, mobile browsers, Internet Explorer
- Real class data or time zones other than the browser's date inputs (dates are plain calendar dates)

Test script: daily/2026-12-03/lane-B/tests/test_puppycohort.js (kept outside the product folder)
Deviation from spec: none

State: pass
