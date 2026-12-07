# Brief: LessonGrid (d20261207-A11)
- Lane A, niche: ski and surf schools. Type: html tool (software). Price USD 35 / PKR 9,800.
- Unique concept: daily lesson grid assigning instructors to sessions, enforcing the school's own maximum group size and minimum to run, flagging double-booking, availability and daily-hours conflicts, with fill rate, weekly instructor hours and a weather-cancel export.
- Evidence (research-ski-surf-schools.md): S2 and S4 (scheduling in chats and sheets; group sizes and safety rules set by the school and regulators). No safety or ratio figure is used in the product.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV import and export, JSON backup and restore.
- Spec followed: instructors, session templates, bookings, day grid with conflict, capacity and fill checks, weekly hours export, wait-list, weather cancel with affected-bookings CSV, tests for conflicts, capacity and hours sums.
- Deviations: capacity = max group x instructors assigned (the plan's "per instructor" check); under-minimum is flagged for any non-cancelled session below the minimum, including empty ones; the wait-list is a simple list (no automatic assignment); weather restore also restores any session of that day already cancelled.
