# QA: HomeworkStreak: Client Practice Tracker for Dog Trainers

Tested:
- Playwright (Chromium) with a mocked date (2026-12-03): compliance for all 6 sample clients checked by hand (100, 78, 58, 56, 40, 0 percent)
- Traffic-light counts, ordering, reach-out list, 6 trend lines, tap and undo, threshold change
- Add/remove drill, add/delete client, print sheet checkbox count (4 drills x 7 days), JSON roundtrip, persistence
- Print CSS shows the sheet and hides the dashboard; no page-level horizontal overflow at 390 px width

NOT tested:
- Safari/Firefox, real phones
- Real client data
- Printing to a physical printer

Test script: tests/test_homework.js (kept outside the product folder)

Deviation from spec: none

State: pass
