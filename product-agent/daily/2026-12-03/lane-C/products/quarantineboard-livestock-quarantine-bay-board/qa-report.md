# QA: QuarantineBoard: Livestock Quarantine Bay Board

**Tested**
- Playwright (Chromium) suite tools/tests/d20261203_quarantineboard.test.js: 32 checks pass (settings, add bay, day counting, daily check ok/concern, same-day replacement, release checklist, early-release rules, overdue, escaping of HTML, reload persistence, export/import round trip, bad import rejected, demo data, print cards and print CSS, no console errors, no horizontal overflow at 390 px width).
- Two defects found by the tests and fixed before delivery: the early-release box did not hide, and demo data did not fit a smaller board.

**NOT tested**
- Chromium only: not tested in Safari or Firefox or on a phone
- No real printing or print preview on paper (print CSS checked by emulating print media)
- Browser storage can be cleared by the browser: use Export JSON regularly
- Not tested with real shop workflow

State: pass
