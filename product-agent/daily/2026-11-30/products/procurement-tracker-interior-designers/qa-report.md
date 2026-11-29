# QA report: Procurement Tracker for Interior Designers (2026-11-30)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 16 tests, expected values worked out by hand): date helpers (month ends, leap year, invalid dates); ETA = ordered + lead weeks (fractional weeks, zero lead); promised ETA override; missing inputs give no ETA; overdue only when today is after the ETA (on the ETA day is still on track); received, cancelled and planned never overdue; shipped can be overdue; deposit/balance outstanding (all four flag combinations, deposit above total, blanks, planned and cancelled, cents); project summary counts and totals; overdue list across projects sorted longest first with day counts; vendor message (singular/plural days, with and without PO or tracking); client update grouping, no prices, empty project, unknown project; CSV with quoting.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"; sample KPIs and badges (14 and 3 days overdue, on-track with days left); typing digit by digit in tracking, item, lead time and sign-off fields keeps focus and value; changing lead time, status and paid flags updates badges and KPIs without a re-render; overdue tab and vendor message; client update content, sign-off, manual edit kept until "Rebuild message"; copy buttons give feedback; adding and deleting an order; the three filters; CSV download; persistence after reload; project edit, sample removal, new project; zero console errors.
- Two defects found by these tests were fixed before this report: a sign-off typed into the client update did not appear until the field lost focus, and a possible "-0 days left" value.
- A screenshot of the phone layout was viewed.

## Not tested
- Safari, Firefox, real phones; clipboard behaviour beyond the on-screen feedback message (the browser may block clipboard access, in which case the text is selected for manual copy); JSON restore with a real file.
- Real carrier tracking, real vendors or real client messages: none are checked. No designer has used it; sample data is fictional.
- Taxes, shipping costs, currencies and partial deliveries are not modelled.
