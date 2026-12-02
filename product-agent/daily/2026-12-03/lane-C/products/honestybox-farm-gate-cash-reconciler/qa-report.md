# QA: HonestyBox: Farm Gate and Egg Sales Cash Reconciler

**Tested**
- Playwright (Chromium) suite tools/tests/d20261203_honestybox.test.js: 39 checks pass (calculation cases: over, short, float, rounding, nothing sold, stock-left-greater-than-put-out, negative or blank cash, non-numeric stock; Monday week start across month, year and leap boundaries; sample-stand totals and tiles against an independent calculation; weekly totals; visit saved through the UI; bad visits refused; CSV content and formula-injection protection; deleting a visit; persistence after reload; price change leaves saved visits unchanged; HTML escaping; backup and restore round trip; bad backup refused; no horizontal overflow at 390 px; no console errors).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a real phone
- Browser storage can be cleared by the browser: use the JSON backup regularly
- A shortfall can have many causes (wrong change, free samples, miscount, theft): the tool shows size and trend, not cause
- Offline use was not tested on a real phone without a connection

State: pass
