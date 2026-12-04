# QA: ScopeSheet: No-Code Project Scoping and Quote Builder

**Tested**
- Playwright (Chromium) suite tools/tests/d20261205_scopesheet.test.js: 31 checks pass (hours with multipliers and quantities, low/high/mid prices with contingency, discovery credit, milestones, maintenance, validation, add/remove feature, persistence, print quote content, print CSS, HTML escaping, JSON export/import, bad import, reset, no console errors, no overflow at 390 px). Expected values were computed by hand.
- One test expectation typo of mine was corrected (the product maths was right).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a phone
- No real printing on paper (print CSS checked by emulating print media)
- All defaults (rate, hours, multipliers, 15% maintenance) are examples, not market benchmarks
- Not tested with real client quotes

State: pass
