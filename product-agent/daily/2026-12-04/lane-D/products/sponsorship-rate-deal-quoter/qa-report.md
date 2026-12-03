# QA report: Sponsorship Rate and Deal Quoter

Result: PASS (delivered)

## What was tested
- 32 automated checks (Playwright + Chromium): 4 hand-computed scenarios (10,000 views, CPM 10/20/35 gives $100/$200/$350; dedicated video with 6 months usage, 60 days exclusivity and rush = +65% gives $660 target at CPM 66; 90-day basis with Shorts cut-down and $5 rounding gives $140; weighted 60/40 basis with 2 revisions gives $237.60), basis edge cases, zero or negative input validation, rate card for all formats, rounding, CSV, quote saved through the UI
- Tab key moves to the next field without losing focus; no horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors
- A focus-loss bug (the page re-rendered when a field changed, so tabbing dropped the next field) was caught while testing and fixed: only the results area redraws now

## What was NOT tested
- Safari, Firefox, real phones, saving the rate card as PDF on each browser
- Whether any sponsor will pay these amounts: CPM defaults are placeholders and sources disagree
- Restore-from-JSON through the file picker
- Not legal or tax advice

Test command: `node tools/tests/d20261204_quoter.test.js <html>`
