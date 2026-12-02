# QA: FeedBoard: Barn Feed Chart and Daily Care Sheet Generator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261203_feedboard.test.js: 26 checks pass (sample barn, add, edit, delete, persistence after reload, unnamed rows left off with a warning, numeric stall sort, print media shows only the chart, text size at least 18 px for the large setting, A4 landscape and portrait page rules, Letter paper and blank date, HTML escaping of horse and barn names, tick boxes and meds lines on the checklist, JSON export then import identical, bad import rejected, no horizontal overflow at 390 px, no console errors). Print layouts were checked by screenshot in emulated print media.

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a phone
- Actual paper printing and printer margins not tested (only print media emulation and @page rules)
- Browser storage can be cleared by the browser: use Export JSON regularly
- Feeding amounts are whatever you type: the tool gives no nutrition or veterinary advice
- Not tested by real barn staff

State: pass
