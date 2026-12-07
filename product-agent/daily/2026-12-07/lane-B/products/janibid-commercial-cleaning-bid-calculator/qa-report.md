# QA: JaniBid: Commercial Cleaning Bid Calculator

Tested:
- Playwright (Chromium): 3-area sample checked against an independent hand model (8.9 hours per week, 38.57 per month, cost 791.93, price 989.91, 0.165 per sq ft per month)
- Margin formula check (price x (1 - margin) = cost), frequency scaling, margin change, dropping an area, range flags, itemised amounts adding to the total, empty-area case
- JSON roundtrip, reload persistence, print, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones
- Real building takeoffs or local labour rules

Test script: tests/test_janibid.js (kept outside the product folder)

Deviation from spec: The 0.10 to 0.20 range can be applied per sq ft per month or per visit (switchable), because public sources do not say which basis they use.

State: pass
