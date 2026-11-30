# QA report: Garment Ticket and Unclaimed Tracker (2026-12-01)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/test-core.js` (node, 14 tests, hand-checked dates): item parsing (quantities, plain lines, "xl" not mistaken for a multiplier); day differences across month ends and a leap day; days waiting and days left (10 days waiting with 20 left); the near-limit boundary (23 days waiting = 7 left = near; 22 = ok); at the limit (30 days) and past it (40 days, -10 left); only ready tickets with a ready date count; no holding period set; past-due only for open tickets; status changes keep an existing ready date and set the pick-up date; unclaimed list sorted longest first; summary counts; search by number, name, phone and tag; next ticket number; CSV quoting and columns.
- `qa/test-browser.js` (Playwright Chromium, 375 px and 1280 px, clock fixed to 2026-06-30): no horizontal overflow, no "undefined"/"NaN"; sample KPIs and flags (35 days at limit, 26 days with 4 left, past due 1 day); Unclaimed tab order and one-click pick-up; creating a ticket with validation messages; typing digit by digit in the new-ticket, edit-ticket, search and settings fields keeps focus (regression); status change from the list; editing a ready date moves a ticket to "near"; changing the holding period and warning days updates the flags; claim slip content and print media; CSV download; ticket deletion; persistence after reload; sample removal; zero console errors.
- A phone screenshot was viewed; the status menu was too narrow there and was given a minimum width (the table scrolls sideways on phones).

## Not tested
- Safari, Firefox, real phones, real printers / actual PDF or receipt-printer output; JSON restore with a real file.
- Any state's legal rules for holding or disposing of unclaimed garments: none are modelled or claimed. No dry cleaner has used it; sample data is fictional.
- Tag label printing, payments, SMS or email reminders and multi-counter use are not included.
