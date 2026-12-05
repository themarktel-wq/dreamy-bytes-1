# QA: Turnover Board: Room Status and Housekeeping Checklist

**Tested**
- Playwright (Chromium) suite tools/tests/d20261206_turnoverboard.test.js: 43 checks pass (state rules: cannot ready a dirty room, cannot inspect without cleaning, name required, 0/6 and 5/6 ticks refused, 6/6 passes; failed inspection back to cleaning; ready; guest-left reset; full log; controlled clock for day summary, average clean time with rework and a new-day reset; checklist template edits; escaping; room edit and delete; sample hostel counts; print board and per-room checklist sheets; backup, restore and bad file; persistence; no overflow at 390 px; no console errors).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a real phone
- Actual paper printing was not tested (print media emulation only)
- One device and browser only: no sync between staff phones; use the JSON backup to move data
- It records who and when but does not enforce your cleaning standards or any health and safety rules

State: pass
