# QA: Content Chaser

Tested (Playwright, Chromium, 30 checks, all pass), with the launch maths computed by hand first:
- Sample (as of 10 Dec, planned launch 29 Dec, 18 build days): last required item is Photos on 15 Dec, 15 Dec + 18 days = 2 Jan 2027, a shift of 4 days; the cause is named
- Overdue list (3 items) and days-late values (4, 2, 2; received late 2 and 1; on time blank)
- Receiving photos moves the launch to 30 Dec (+1); receiving contact copy puts it back on time (the planned date has room); optional and designer-owned items never move the launch
- Chase messages: polite and firm, English and Roman Urdu, item name, due date, days late, deadline 2 days from the as-of date; shifted-launch wording only when the launch has moved; not-yet-due wording
- Client status page and print-only view; standard template adds 12 items with due dates from the planned start; export, import, reset, persistence, copy, no horizontal overflow at 390px wide
- Display of dates fixed during testing (leading zero removed)

NOT tested:
- Real projects, time zones (dates are plain calendar dates), business-day logic (build days are calendar days)
- Firefox, Safari, mobile browsers; real clipboard

Test script: daily/2026-12-05/lane-B/tests/test_contentchaser.js (kept outside the product folder)
Deviation from spec: sample project; client-facing page is the print view of the page (no separate link)

State: pass
