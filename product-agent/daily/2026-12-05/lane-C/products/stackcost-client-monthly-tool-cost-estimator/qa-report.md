# QA: StackCost: Client Monthly Tool Cost Estimator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261205_stackcost.test.js: 32 checks pass (editor vs member seat logic, operation tiers incl. boundary at 1,000 / 1,001, missing tier price warning and incomplete totals, above-last-tier, monthly vs annual billing, flat tool, add/remove tool, zero seats, currency, HTML escaping, persistence, print content and CSS, JSON export/import, bad file, reset, no console errors, no overflow at 390 px).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a phone
- The seeded prices come from public comparison pages that conflict and change: they were NOT verified on vendor pages, and Zapier and the paid Make tiers are deliberately blank
- Taxes, add-ons and overage charges are not modelled
- Not tested with real client stacks

State: pass
