# QA report: VanDay Planner (A12)
Test file: `tools/tests/d20261203a_vanday.test.js` (21 checks, all pass).

**Logic (node):** 5 stops totalling 520 min (20 driving + 500 work) in an 8 h day warns, 40 min over; 4 stops (420 min) fit; profit 334.00 and 47.71 per van-hour checked by hand; timeline times (arrive 08:10, done 09:50, back 15:00); travel fee 12 min at 30/h = 6, 7 min rounds up to 4, 0 = 0 (a -0 bug found by the test and fixed); reorder saving 20 min on a hand-built route; empty day and junk inputs without NaN; day crossing midnight labelled.

**Browser (Playwright, Chromium only, 390 px):** no horizontal overflow on 3 tabs (stop table scrolls in its own box); example day income 352.00, profit 269.30 equal to the model; over-capacity warning appears and clears live; reorder buttons and message; add and delete stop; travel fee; print emulation and PDF; persistence after reload; JSON backup/restore and invalid-file rejection; reset; localStorage blocked; zero console errors. Cover and screenshot viewed. A negative-money display bug ("$-4.25") was found in the screenshot and fixed.

**Not tested:** Firefox and Safari; real printers; real phones; use with real client data. The route model (minutes from base along one line) is a simplification: it cannot represent a real road network, so reorder savings are only as good as the minutes you enter. Plan confidence for this product was low and the figures in the reference box are illustrative, not researched.
