# QA: TourBreakEven: Guided Tour Break-Even and Commission Calculator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261206_tourbreakeven.test.js: 32 checks pass (break-even rounding up and exact division, zero fixed cost, price at or below variable cost, break-even above capacity, blank, 100%, negative and non-numeric commissions, invalid capacity, price and costs, scenario rows, 2/3 target price, tip-model income, cost, loss and needed tip with per-head fee, zero guests and zero tip rate; UI edits, add and delete channels, currency, escaping, CSV, print media, persistence, reset, no overflow at 390 px, no console errors).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a real phone
- Actual paper printing was not tested (print media emulation only)
- It is arithmetic only: no taxes, licences, seasonality or demand; commission rates are whatever you enter (marketplace rates were only seen in snippets)
- Sample numbers are made up

State: pass
