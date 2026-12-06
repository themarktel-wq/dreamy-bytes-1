# QA: TransferFare: Minimum Fare and Margin Calculator

Tested:
- Playwright (Chromium): cost per km 49.45 and route 1 cost 2,880.36, break-even fare 3,200.40, minimum fare 4,431.33 and margin 17.99% checked by hand; plugging the minimum fare back gives exactly the 25% target
- Empty-return effect (cost falls to 1,990.18 at 0%), commission effect (5,237.02 at 20%), impossible commission case shown as n/a, hourly driver pay, wait charge (166.67), fixed vs meter
- Quote, add route, JSON roundtrip, reload persistence, print, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones
- Real vehicle costs, real fares or local licensing rules

Test script: tests/test_transferfare.js (kept outside the product folder)

Deviation from spec: none

State: pass
