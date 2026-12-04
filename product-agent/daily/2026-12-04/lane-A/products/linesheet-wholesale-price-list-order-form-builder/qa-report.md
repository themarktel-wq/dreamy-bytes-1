# QA report: LineSheet (d20261204-A03)
Test file: `tools/tests/d20261204a_linesheet.test.js` (26 checks, all pass).

**Logic (node):** keystone retail 32 gives wholesale 16.00; custom and cost-plus (default and per-product multiplier); case pack 6 enforced (5 rejected, 12 accepted, round-up 5 to 6 and 7 to 12); minimum quantity above the pack; three-line order = 316.00; minimum order 150 flagged (96.00 is short by 54.00, exactly at minimum passes); invalid lines excluded from the subtotal and block submitting; margin warning cases; junk inputs without NaN; summary text and CSV formula-cell neutralised.

**Browser (Playwright, Chromium only, 390 px):** no horizontal page overflow on 4 tabs; example wholesale prices; live margin warning; image and logo upload (resized by canvas); line sheet; order form messages, round-up button, minimum flag, totals; copy summary; print emulation for the order form and the line sheet with PDFs generated, HTML escaped; persistence after reload; CSV export; JSON backup/restore; invalid file rejected; reset, add, delete; localStorage blocked; zero console errors. Cover and phone screenshot viewed.

**Not tested:** Firefox and Safari; real printers (the A4 print layout was checked by PDF generation only, not visually inspected page by page); real phones; very large images or many products against the browser storage limit (the tool shows a warning if saving fails, which was not triggered in tests); real buyer orders.
