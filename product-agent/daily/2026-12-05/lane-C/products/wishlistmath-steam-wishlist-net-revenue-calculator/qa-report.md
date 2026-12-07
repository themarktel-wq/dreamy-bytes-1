# QA: WishlistMath: Steam Wishlist to Net Revenue Calculator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261205_wishlistmath.test.js: 24 checks pass (units, gross, net for all three scenarios against an independent calculation; rows add up; net per unit; wishlists needed and the round trip back to the target; no-deduction case; 100% discount; validation of negative, over-100 and empty values; chart drawn; CSV; persistence; reset; corrupted data; disclaimer shown; no overflow at 390 px; no console errors).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or a real phone
- The conversion presets (6%, 22%, 27%) are illustrative placeholders from public discussion, NOT predictions or verified benchmarks: results vary hugely and most games earn little
- Platform share (30) and tax (25) are placeholders: verify your current store agreement and your own tax situation. Not tax or financial advice
- No ongoing sales, bundles, currency conversion or fixed costs are modelled
- Not tested with real launch data

State: pass
