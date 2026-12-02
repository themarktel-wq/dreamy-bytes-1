# QA report: DetentionLog (A08)
Tested 2026-12-03 build run. Test file: `tools/tests/d20261203a_detentionlog.test.js` (21 checks, all pass).

**Logic (node, no browser):** spec case 08:00 to 12:30, 2 free h, 40/h = 2.5 billable h = 100.00; quarter-hour rounding (up 3.33 to 3.5, nearest 3.25, exact unchanged); under-free-time gives 0, never negative; per-load overrides; three clock-start options; missing or backwards times give no claim and no NaN; per-broker summary checked against hand calculation (A: paid 68.6%, 15.5 average days, 73.33 unpaid; B: 0%, denied and not-sent excluded); empty broker gives n/a; claim message; CSV formula-cell neutralised.

**Browser (Playwright, Chromium only, 390 px phone width):** no horizontal page overflow on all 4 tabs (wide table scrolls inside its own box); example claims 100.00 / 133.33 / 126.67 / 66.67; live update on edit; add and delete load; claim copy; print emulation shows only the claim sheet, HTML escaped, PDF generated; persistence after reload; CSV export; JSON backup and restore; invalid file rejected; reset; works with localStorage blocked; zero console errors. Cover and phone screenshot were viewed.

**Not tested:** Firefox and Safari; real printers; real iOS or Android devices; the datetime picker UI on mobile browsers (typed values only); use against real broker agreements. Time-zone and daylight-saving changes inside one stop are not handled (times are compared as entered).
