# QA report: Desk Pipeline with Feedback Clock (d20261201-08)
Date: 2026-12-01. Everything listed under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 46 assertions, 0 failed. Hand-calculated: hours between times (24, 99 across four days, 5.5 with a space separator, future time clamps to 0); invalid, impossible or blank times give no value; overdue only when strictly over the limit (exactly 72 h is not overdue, 72 h 1 min is); only Submitted, Interview and Offer have a clock; waiting with no date is not flagged; configurable and blank-limit fallback; candidate-update clock; overdue lists sorted longest first and excluding Sourced, filled/closed requisitions and unknown requisitions; stats (counts, open requisitions, estimated fee at offer and placed, each requisition counted once, blank salary and negative fee clamped); chase message text for client and candidate (waiting time, stage wording, placeholder date, no undefined/NaN with missing fields); hour formatting; CSV quoting and formula-injection guard.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): no page errors; empty state; sample data flags the 99 h submittal and the candidate not updated for 6 days 4 h, and does not flag a recent one; chase drafts are addressed to the contact and name the role; "client replied" clears the flag; lowering the limit flags again; settings persist after reload; formula-looking text is shown as plain text; no horizontal overflow (an overflow found at 497 px was fixed); clear all.
- Only the pure-JS core was unit-tested; the sample data in the tool is made up and labelled.

## Not tested
- Safari/Firefox, real phones, printing/PDF, the CSV download in a real browser download flow (CSV content was unit-tested, the button was not clicked).
- Daylight-saving and time-zone behaviour: times are compared as plain clock times in one zone, so a DST change between two entries can be off by an hour.
- Whether the 72-hour rule suits any client; no market testing. Evidence is Low-Med (vendor sources).

Result: PASS (shippable).
