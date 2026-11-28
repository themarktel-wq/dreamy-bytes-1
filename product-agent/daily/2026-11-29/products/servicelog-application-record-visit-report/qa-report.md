# QA report: ServiceLog (2026-11-29)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 12 tests): default required-field validation (complete visit passes); missing date / technician / product name / EPA number / quantity each reported with the product number; quantity must be a positive number; no-product visits reported; user-defined required list (rules switched off or extra rules switched on, incl. unit, pests, areas); extra fields required vs optional; blank product rows ignored; search across customer, address, pest, product, EPA number, technician and extra fields with multi-word AND and newest-first order; CSV with one row per product line, extra-field column, quoting and a header; visit without products still exported.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px): no horizontal overflow, no "undefined"/"NaN"; saving an empty form lists the missing fields; a valid two-product visit saves; history row and EPA search; report content (technician, pests, products with EPA numbers and quantities, notes, next service, signature lines); print media shows only the report; changing required fields and adding a required extra field is enforced on the next save; adding a customer; CSV download including the extra column; logo upload preview; persistence after reload; sample removal; zero console errors.

## Not tested
- Safari, Firefox, real phones, real printers / actual PDF output; JSON restore with a real file; very large logos.
- Compliance with any state or national recordkeeping rule: none is claimed and none was checked. Retention periods and required formats are not modelled.
- Real pest control operators: no operator has used it; sample data is fictional.
