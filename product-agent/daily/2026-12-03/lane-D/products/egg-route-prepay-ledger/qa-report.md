# QA report: Egg Route and Prepay Ledger

Result: PASS (delivered)

## What was tested
- 22 automated checks (Playwright + Chromium) against the HTML file: 3 customers x 4 weeks with hand-computed balances (prepaid 8 dozen fully delivered = 0 owed; price change from $5 to $6 gives -$12; skip week gives 9 dozen delivered and -$13.50), revenue by week 28.50 / 28.50 / 16.00 / 29.50, Monday week start, shortfall 1 dozen when 6 expected and 5 available, CSV quoting round-trip, delivered and delivered+paid buttons, reload persistence
- No horizontal overflow at 390px width on all 6 tabs; no console errors; no undefined/NaN text
- One real bug was found by the tests (Delivered-this-week list crashed) and fixed before delivery

## What was NOT tested
- Safari, Firefox, real phones, printing on a real printer
- Large data sets (hundreds of customers)
- Restore-from-JSON and CSV import through the file picker UI (import logic is tested, the picker is not)
- No legal advice is included; egg-selling rules differ by place

Test command: `node tools/tests/d20261203_egg_ledger.test.js <html>`
