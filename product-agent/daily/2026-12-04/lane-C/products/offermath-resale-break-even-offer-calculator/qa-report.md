# QA: OfferMath: Resale Break-Even and Lowest-Offer Calculator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261204_offermath.test.js: 26 checks pass (break-even, floor and target prices with percent and fixed fees, 1-cent boundaries for accept/counter/decline, margin mode, unreachable margin, 100% fees, buyer-paid shipping, editing the fee table, add/remove platform, best platform, persistence, HTML escaping, no console errors, no page overflow at 390 px). Expected values were computed by hand.

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a phone
- Fee defaults are illustrative and not verified against any platform: tiers, category rates and promotions are not modelled
- Not tested by real resellers

State: pass
