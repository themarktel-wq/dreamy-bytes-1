# QA report: Nuc and Queen Preorder Waitlist Manager

Result: PASS (delivered)

## What was tested
- 41 automated checks (Playwright + Chromium): cap 10 with 12 orders gives 10 confirmed and 2 waitlisted; cancelling a confirmed order promotes the first waitlisted one; cancelling a waitlisted one promotes nobody; a smaller order jumps one that does not fit; larger order promoted when enough units free up; balance math (2 x $150 - $20 discount - $100 deposit = $180 due); message text; shift +3 and -10 days; deposit-in never lowers amount paid; picked-up order becomes fully paid; realized price report (avg $140 vs list $150, discounts $20, unsold cap 8); CSV header
- UI: sample data, add order, Deposit in, all 5 tabs, reload persistence
- No horizontal overflow at 390px on all tabs; no console errors; no undefined/NaN text

## What was NOT tested
- Safari, Firefox, real phones, printing a pickup sheet on a real printer
- Online payments (not included) and sending the messages (copy and paste only)
- Clipboard copy in the Message button (the dialog opens; clipboard permission varies by browser)
- Pickup window change per order after creation through the UI (window assignment is set when taking the order)

Test command: `node tools/tests/d20261203_nuc_waitlist.test.js <html>`
