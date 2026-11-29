# QA report: Project Price Builder (2026-11-30)
## Tested
- `tools/tests/pricebuilder.test.js`: 24 checks PASSED.
- Unit (node), against hand calculation: price = 64 h x 75 x 1.15 + 6 h x 75 = 5,970; buffer value 720; revisions 450; effective rate 85.29/h; break-even scope growth 13.7%; scope growth scenarios (10% = 77.53/h with no change order, 20% = 71.07/h with 330, 30% = 65.60/h with 855, 50% = 56.86/h with 1,905); the effective rate equals your rate at the break-even growth; negative and junk inputs clamp; empty project gives n/a without NaN/Infinity; milestones 30/30/40 = 1,791 / 1,791 / 2,388; rounding case 33.3 / 33.3 / 33.4 of 1,000.01 sums exactly; percentages not adding to 100 are flagged and not forced.
- Browser (Playwright Chromium, 390x844): no horizontal page overflow; price KPIs and scope growth table match hand calculation (losses in red); editing a growth % (40%: 98 h, $60.92/h, change order $1,380); payments warning at 110%; rate and buffer changes (7,640); add/delete tasks with HTML escaping; proposal content, hours hidden by default and togglable; copy as text; print view and PDF; persistence after reload; JSON backup/restore with a real invalid-file dialog; reset and cleared tasks; works with localStorage blocked; zero console errors. Viewed the proposal screenshot.
- Several expectations in my own test file needed correcting (tests, not the product).
## NOT tested
- Only Chromium; not Safari, Firefox, a real phone or printer.
- No taxes, discounts or multi-currency; the proposal is a summary, not a contract. No claim about client scope behaviour.
