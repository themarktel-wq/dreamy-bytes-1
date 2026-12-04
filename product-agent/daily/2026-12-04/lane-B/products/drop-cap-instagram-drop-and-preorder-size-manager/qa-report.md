# QA: Drop Cap: Instagram Drop and Preorder Size Manager

Tested (Playwright, Chromium, 27 checks, all pass):
- Cap = stock + allowance with hand-checked sample numbers; reserving up to the cap works; the next order is blocked and not created
- Explicit waitlist add; cancelling a held order promotes the first waitlisted order that fits and skips one that does not (qty 5 vs 1 left)
- Oversell check flags a variant after stock is reduced and clears when restored
- COD toggle changes the payment list heading; prepaid pending list excludes paid orders; packing list content
- CSV export header and amount (price x qty); persistence after reload; Reset; print shows the packing list only; no horizontal overflow at 390px wide; no console errors

NOT tested:
- Firefox, Safari, mobile browsers
- Real drops with many hundreds of orders (performance)

Test script: daily/2026-12-04/lane-B/tests/test_dropcap.js (kept outside the product folder)
Deviation from spec: none

State: pass
