# QA: SizeRun: Broken Size and Markdown Tracker

Tested (Playwright, Chromium, 31 checks, all pass), with values computed by hand before the test was written (as-of 2026-12-04):
- Wrap Dress: sell-through 25/30 = 83.3%, 64 days = 9.1 weeks, run health 1/3 = 33%, GMROI 1000/350 = 2.86, leftovers L:3 XL:2, action MARK DOWN LEFTOVERS
- Linen Shirt: 80.0%, 3.4 weeks, run health 100%, GMROI 2.67, cover 0.9 weeks, action REORDER
- Rule outputs for CLEAR (two styles), HOLD (too young to clear; broken run but under 8 weeks), MARK DOWN (second style), REORDER (second style)
- Summary: stock at cost on broken runs = 261 (100 + 36 + 125); counts per action
- Changing core sizes and editing a line recalculates; no NaN/Infinity for a new empty style
- CSV export (50 lines), edit-and-reimport roundtrip, re-import of the original, persistence after reload; no horizontal overflow at 390px wide; no console errors
- A deliberate formula mutation (GMROI average inventory) made 3 checks fail, so the tests detect errors

NOT tested:
- Firefox, Safari, mobile browsers
- Real store data; rule defaults are generic rules of thumb
- Time zones (all dates are plain calendar dates; weeks are counted from the as-of date you set)

Test script: daily/2026-12-04/lane-B/tests/test_sizerun.js (kept outside the product folder)
Deviation from spec: as-of date is a setting (not today's date automatically); CLEAR takes precedence over MARK DOWN when both would apply

State: pass
