# QA: WaxMath: Candle and Soap Batch Calculator with Cost per Unit

**Tested**
- Playwright (Chromium) suite tools/tests/d20261204_waxmath.test.js: 30 checks pass (wax and fragrance split for both bases, both percentages shown, batch cost, retail, wholesale and wholesale margin against an independent calculation, basis conversion gives the same batch, no-fragrance and zero-waste cases, soap mode numbers, validation, recipe save, overwrite, load, delete, escaping, persistence, print sheet in print media, corrupted data fallback, no overflow at 390 px, no console errors). A bug found by the test run (saved data was ignored after reload) was fixed before delivery.

**NOT tested**
- Chromium only: not tested in Safari, Firefox or a real phone
- No real printing on paper tested
- Lye amounts are NOT calculated (use a lye calculator); no safety, labeling or regulatory guidance; fragrance maximums are your own responsibility
- Does not model wax shrinkage or fragrance oil density; weights only
- Not tested with a real maker's recipes

State: pass
