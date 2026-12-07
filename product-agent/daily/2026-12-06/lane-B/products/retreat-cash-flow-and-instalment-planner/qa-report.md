# QA: Retreat Cash-Flow and Instalment Planner

Tested:
- Playwright (Chromium) with a mocked date (2027-01-15): instalment schedule checked by hand, monthly cash curve for all 6 months (balance -450, -150, 4,800, 8,450, 8,300, 6,300) and total cash in 21,600
- Late-payer scenario by hand (lowest -810), cancellation scenario by hand (ends at 3,600; no refund inside the window gives 6,300)
- Ledger: 4 overdue guests, paid-in-full, next payment, reminder text, add/remove, venue total and start-date changes, JSON/CSV export, reload persistence, print, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones
- Real venue contracts or real guest payments (nothing is connected to a payment provider)

Test script: tests/test_retreatcash.js (kept outside the product folder)

Deviation from spec: none

State: pass
