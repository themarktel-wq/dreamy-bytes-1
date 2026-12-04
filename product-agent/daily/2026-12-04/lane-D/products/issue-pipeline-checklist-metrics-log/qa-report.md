# QA report: Issue Pipeline, Checklist and Metrics Log

Result: PASS (delivered)

## What was tested
- 28 automated checks (Playwright + Chromium): 6 sent issues added out of order and sorted by send date; hand-computed click, unsubscribe and paid rates (for example 3.000%, 0.200%, 0.300% and 1.500%, 0.750%, 0.167%); threshold flags including the boundary (exactly 2.0% is not low); pooled trend over the last 3 vs previous 3 issues (clicks 1.7353% vs 2.9375% falling, unsubscribes 0.6471% vs 0.2188% rising, paid falling) and "needs more issues" when too few; cadence (3 ideas at 1 per week = 3 weeks, low at 2 per week); send-risk logic (due tomorrow with open checklist, clears when done, returns when unticked); CSV export row count; CSV import with quoted comma and unknown status
- UI: sample issues, checklist tick persists across reload, flags appear and clear when a threshold changes
- No horizontal overflow at 390px on all 3 tabs; no console errors; no undefined/NaN text
- One test expectation of mine was wrong (paid trend) and was corrected; the tool was right

## What was NOT tested
- Safari, Firefox, real phones
- Import through the file picker UI (import logic is tested)
- Statistical meaning: with a few hundred subscribers, small count changes move rates a lot; thresholds and the 10% trend rule are simple examples, not benchmarks
- Integration with any email platform (manual entry or CSV only)

Test command: `node tools/tests/d20261204_issue_pipeline.test.js <html>`
