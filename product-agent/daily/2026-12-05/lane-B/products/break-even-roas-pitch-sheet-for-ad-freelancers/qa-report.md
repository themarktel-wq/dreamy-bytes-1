# QA: Break-Even ROAS Pitch Sheet for Ad Freelancers

Tested:
- Playwright (Chromium): public-example check (40% gross margin, 8% other costs: break-even ROAS 3.125x), 5 products by hand including negative margin and unreachable target
- Orders needed by hand (94 and 137 on a 3,000 budget; 157 on 5,000), review dates from the start date, editing days and conversions
- Zero price and zero margin cases, currency switch, add product, JSON roundtrip, reload persistence
- One-pager prints on 1 A4 page; editor hidden in print; no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones
- Real client accounts
- Platform-specific attribution differences

Test script: tests/test_roas.js (kept outside the product folder)

Deviation from spec: none

State: pass
