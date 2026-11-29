# QA report: ChangeOrder Desk (2026-11-30)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 12 tests, expected values worked out by hand): price = hours x rate, flat price overrides; included rounds free and later rounds priced; revisions ordered by date not entry order; extra work always priced; zero included rounds; summary buckets (approved, waiting, declined, not yet quoted, billed) and that they add up to the extra work logged; change order creation skips included, zero-price and already-used requests; change order numbering; empty project, zero contract amount; CSV quoting and change order status.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"; sample project summary (3 of 2 rounds, $860 extra logged and not yet quoted); request table shows in-scope and priced rows; live preview; adding a request; creating CO-1 from ticked requests with correct total ($1,020) and new contract total; typing digit by digit in the note, days, approved-by, project name, rate and scope fields keeps focus and value (regression); approval and billed flags update the summary; print media hides the editor and shows the document; CSV export; persistence after reload; sample removal; adding a new project; zero console errors.
- A screenshot of the phone layout was viewed. I fixed an empty bar that showed when no sample was loaded.

## Not tested
- Safari, Firefox, real phones, real printers / actual PDF output; JSON restore with a real file.
- Legal validity or enforceability of any change order: none is claimed. No freelancer has used it; sample data is fictional.
- Currencies other than a plain "$" label, taxes and partial billing of a change order are not modelled.
