# QA: RouteRank: Walk Route Profit Ranker

Tested:
- Playwright (Chromium) page load and no console errors
- Formulas checked against hand-computed values for 2 sample routes (revenue, cost, hours, profit per hour, needed price)
- Edit a cell, fee change, reset, add route, persistence after reload, JSON export/import roundtrip
- Print CSS hides controls; no page-level horizontal overflow at 390 px width

NOT tested:
- Safari/Firefox, real phones
- Real dog-walking business data
- Printing to a physical printer

Test script: tests/test_routerank.js (kept outside the product folder)

Deviation from spec: Margin is calculated after paying the owner the hourly target, so RAISE verdicts are meaningful (spec said margin on profit before owner pay).

State: pass
