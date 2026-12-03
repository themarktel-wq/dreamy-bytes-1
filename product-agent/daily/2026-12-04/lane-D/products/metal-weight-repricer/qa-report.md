# QA report: Metal Weight Repricer

Result: PASS (delivered)

## What was tested
- 30 automated checks (Playwright + Chromium): 3 pieces with hand-computed cost and price before and after a metal price change (ring 30.60 to 33.90 cost, retail 51.00 to 56.50; pendant 16.20 to 18.00; gold studs 193.20 to 231.00), troy ounce to gram conversion, rounding rules (cent, whole dollar, .50, .95) including exact-multiple cases, change flag boundary at exactly the threshold, margin at old and new cost, 100% margin guarded, CSV row, metal and piece added through the forms
- No horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors; one price entry gives 0% change
- Fixed during testing: Settings fields no longer re-render the page on change, so tabbing between fields keeps focus

## What was NOT tested
- Safari, Firefox, real phones, real printer output
- Very large catalogues (hundreds of pieces) and performance
- Restore-from-JSON through the file picker
- No live metal prices; accuracy depends on the prices the user types. Not hallmarking, labeling or tax advice

Test command: `node tools/tests/d20261204_repricer.test.js <html>`
