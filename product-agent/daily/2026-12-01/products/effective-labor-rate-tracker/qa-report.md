# QA report: Effective Labor Rate Tracker (2026-12-01)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 14 tests) with 2 technicians over 5 days and hand-computed expected values: Alex $4,065 / 37 h worked / 40 h billed / 40 h available -> $109.86, 108.1%, 92.5%; Jordan $2,760 / 37 / 25 / 40 -> $74.59, 67.6%, 92.5%; shop $6,825 / 74 / 65 / 80 -> $92.23, 87.8%, 92.5%, realized $105.00, gap 150 x 74 - 6,825 = $4,275; date-range filtering; weeks splitting at Monday; available-hours precedence (entry, technician, shop); no hours worked gives null, never NaN or Infinity; posted rate 0; effective rate above posted (negative leak); lost time by reason with value at posted rate; removed technician keeps the entry; CSV quoting.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"/"Infinity"; sample KPIs, technician table, weekly rows and lost-time table; the periods (7 days, all, custom, this month, empty period); typing digit by digit in the posted rate, technician default hours and entry fields keeps focus and updates the dashboard (regression); adding and deleting entries; lost-time entries and a custom reason; print media shows the report and hides controls; CSV download; persistence after reload; sample removal; adding own technician and entry with expected figures ($90.00, 100.0%, 55.6%); zero console errors.
- A phone screenshot was viewed.

## Not tested
- Safari, Firefox, real phones, real printers / PDF output; JSON restore with a real file.
- Whether the definitions match any particular shop-management system: they are common terms and are labelled as such. No shop owner has used it; sample data is fictional.
- Flat-rate vs hourly pay, parts margin, taxes and multi-location shops are not modelled.
