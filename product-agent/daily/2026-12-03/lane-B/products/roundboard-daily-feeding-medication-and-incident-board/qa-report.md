# QA: RoundBoard

Tested (Playwright, Chromium, mocked date 2026-12-03 and time 13:30, 29 checks pass):
- Task counts for the sample (16 tasks, 7 overdue); a dog arriving later is not shown today
- Check-off is refused without initials; with initials the time and initials are recorded and persist after reload; unchecking restores overdue
- Overdue logic with grace minutes (60 and 240), past days all overdue, future days none
- Handoff note persistence, add dog and medication (new tasks appear), incident log add, medication record lists doses given
- Shift sheet and medication record print views, JSON export and import, bad file rejected, reset, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones, tablets used as wall boards, many dogs (50 or more)
- Any specific state's record-keeping rule; the fields are common examples

Test script: tests/test_roundboard.js (outside the product folder)

State: pass
