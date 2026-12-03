# QA report: Custom Commission and Deposit Tracker

Result: PASS (delivered)

## What was tested
- 42 automated checks (Playwright + Chromium): quote and 50% deposit (300 / 150), per-job deposit override (30% of 200 = 60), making blocked without deposit and with a partial deposit, auto "deposit paid" when the full deposit arrives, full status flow, delivery blocked until the balance is paid, cancellation keeping 50% of a 100 deposit (kept 50, refund 50) and cancellation with no deposit, dashboard totals (balance due 200, WIP quote 320, materials 120, deposits held 120), overdue list, nudge list (12 days waiting flagged, 3 days not), quote and receipt text, CSV quoting, forced override
- UI: sample jobs, blocked status change with explanatory message, deposit button, new job, rules saved, reload persistence
- No horizontal overflow at 390px on all 4 tabs; no console errors; no undefined/NaN text
- One test expectation of mine was wrong (balance due) and was corrected; the tool was right

## What was NOT tested
- Safari, Firefox, real phones; printing on a real printer (print views are plain HTML shown through the browser print dialog)
- Overriding the deposit/delivery blocks from the screen (the override exists only in the code/API)
- Currency other than dollars; deposits refund law is not modelled

Test command: `node tools/tests/d20261204_commission_tracker.test.js <html>`
