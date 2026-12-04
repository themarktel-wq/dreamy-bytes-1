# QA: BoxMargin: Subscription Box Unit Economics and Payback Calculator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261204_boxmargin.test.js: 34 checks pass (cost, contribution, margin, shipping share, LTV, LTV/CAC, payback and price-for-margin all matched against an independent calculation; guide change; zero churn, 100% churn, zero CAC, loss-making box, impossible target margin; validation of negative, empty and over-100 values; add/remove/escape of item names; chart series closed form and non-blank canvas; chart horizon; Copy A to B; persistence; CSV export; reset; corrupted saved data; no overflow at 390 px; no console errors).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or a real phone
- Model is simple: constant churn, no taxes, returns, free boxes, discounts or fixed overhead
- The 15% shipping guide is a default from vendor articles, not a rule; set your own
- Results are only as good as your inputs; not financial advice
- Not tested with a real box business's numbers

State: pass
