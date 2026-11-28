# QA report: RepairTicket (2026-11-29)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 14 tests): days waiting from the ready date; storage fee = max(0, days - free days) x daily fee (10 days = $70; inside free days = $0; boundary at exactly the free days); fee cap; fee only for ready devices; abandoned needs both the day limit and the minimum contact attempts; user-set rules change results; future ready date never gives negative days; approval record completeness; final price above the approved amount asks for new approval (equal or lower does not); final price without an approved amount; status board grouping and search (name, device, serial, ticket number); abandoned list; CSV rows with days waiting and storage fee; date helpers.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"; new ticket with damage checklist creates ticket #104 and opens it; intake slip content (damage, notes, passcode flag text, estimate, signature lines, placeholder terms); approval record fields and the "when" stamp; re-approval warning when the final price exceeds the approved amount and its removal; status to ready sets the ready date; board KPIs (1 on the abandoned list, $340 fees); search; pickup table for the samples (34 days, $310 fee, abandoned; 6 days, $30 fee); logging contact attempts plus a changed abandoned rule moves a ticket to the abandoned list; fee per day and fee cap settings; shop name, own terms and storage numbers printed on the slip; print media shows only the slip; "collected" removes from pickup; CSV; persistence; sample removal; zero console errors.
- Bugs found by the tests and fixed: (1) while typing in the estimate / final price / approval fields the whole ticket panel re-rendered on every keystroke and dropped focus; it now updates only the warnings and the slip. A regression test types a price digit by digit. (2) Two test expectations were miscounted (ready tickets), the product was right.

## Not tested
- Safari, Firefox, real phones, real printers / actual PDF output; JSON restore with a real file.
- Legal effect of any terms, storage fee or abandoned-device handling: none is claimed. No shop owner has used it; sample data is fictional.
- Notifications to customers: not offered.
