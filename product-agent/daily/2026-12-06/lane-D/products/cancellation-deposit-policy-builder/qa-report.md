# QA report: Cancellation and Deposit Policy Builder

Result: PASS (delivered)

## What was tested
- 32 automated checks (Playwright + Chromium): fees on a 3-night $600 stay at 45, 30, 29, 14, 13 and 0 days before arrival (free, free, 50%, 50%, 100%, 100% with the boundary days inclusive), cancellation after arrival warning, no-show as 100% or one night, whole-house extra notice (40 days counts as 26), nights-based tiers with the stay-total cap, deposit by percent and by nights with due date and cap, refund and balance owed, ledger totals and per-reference holds, generated wording, live result in the UI
- Tab moves between fields without losing focus; no horizontal overflow at 390px on all 5 tabs; reload persistence; no console errors

## What was NOT tested
- Safari, Firefox, real phones, real printing
- Local consumer rules on deposits and charges: the tool does not know them and says so
- The ledger records amounts the user enters; it does not move money
- Restore-from-JSON through the file picker

Test command: `node tools/tests/d20261206_policy_builder.test.js <html>`
