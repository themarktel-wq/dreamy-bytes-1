# QA report: ApprovalBoard (2026-12-05, lane A)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 17 tests, hand-calculated) on a fixture of 20 posts for 3 clients with fixed dates: the waiting list and its order (13, 11, 1, 5, 7, 17), overdue approvals (3 posts), a post exactly on its limit day not being overdue, publish risk within 3 days (8 posts, soonest first, past dates included) and for windows of 0 and 30 days (approved and scheduled posts excluded), per-client averages (days to approve 2.67 / 3 / 1.5; change rounds 0.67 / 0.5 / 1.2), counts by status, longest wait, clients with no data (null, no NaN), blockers ordered worst first, status transitions (sent date, change rounds counted once, approval date set and cleared), template filling, CSV export and import round trip, import with quotes, existing clients matched by name and invalid rows skipped, missing header and empty file, and the CSV parser (CRLF, quoted newlines, BOM).
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; the sample counters and the five columns; late cards highlighted; moving cards with the status menu (counters follow, sending again restarts the clock, a change round is added); adding a post with validation; typing digit by digit in the topic, edit-panel, risk-window, approval-limit, client-name and template fields keeps focus (regression); editing a post's date and sent date; deleting; the client filter; waiting and risk tables; per-client metrics; adding and deleting a client; message generation for each type and a changed template; copy feedback; CSV export and a real CSV import through the file input; persistence after reload; sample removal; zero console errors.
- A phone screenshot was viewed.

## Not tested
- Safari, Firefox, real phones; JSON restore with a real file; clipboard behaviour beyond the on-screen feedback message.
- Real clients, real scheduling tools or social media accounts: nothing is connected. No manager has used it; sample data is fictional.
- Time zones (all dates are plain calendar dates), approval by several people per client and file uploads are not modelled.
