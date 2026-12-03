# QA: COD Truth: Profit per Placed Order Calculator

Tested:
- Playwright (Chromium): load, no console errors
- Hand-computed profit for 2 sample products (earbuds 523.00, phone case 34.50), revenue/cost cross-check
- Break-even RTO for all 5 products plugged back in: profit is zero
- Scenario values by hand (RTO +10 = 264, -10 = 782, prepaid mix = 651.40)
- Edit, currency switch, add, reload persistence, JSON roundtrip, print CSS, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones
- Real store or courier data
- Accuracy of COD fee or freight assumptions for any real courier

Test script: tests/test_codtruth.js (kept outside the product folder)

Deviation from spec: none

State: pass
