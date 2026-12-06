# QA: Retreat Alumni Rebooking Tracker

Tested (Playwright, Chromium, mocked date 2026-12-06, 31 checks pass):
- Metrics on the example data against hand calculation: 6 unique, 3 repeat, 50% repeat rate, average score 3.9, per-retreat table, rebook counts
- Invite list filters (consent required, yes or maybe, minimum score, month, tag, waitlist), message merge in English and Roman Urdu
- Mark contacted sets last contacted today and next touch +30 days; reminders list; add guest with per-retreat scores updates the rate to 57.1%; a guest with no retreats is not counted as attended; add retreat; edit guest
- CSV export and import roundtrip keeps the metrics; a wrong file is rejected without losing data; persistence after reload; print view hides the form

NOT tested:
- Safari/Firefox, real phones, hundreds of guests
- Real guest data or the Roman Urdu wording with native-speaker review (wording is simple and editable)

State: pass
