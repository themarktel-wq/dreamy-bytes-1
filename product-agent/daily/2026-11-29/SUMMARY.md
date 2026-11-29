# SUMMARY 2026-11-29

## Counts
Planned 10, built 10, failed 0, missing 0. Software 7 of 10.

## Niches picked and why
pest-control, repair-shops, travel-advisors. Chosen from the service-business universe at Stage 1 (no repeats of the previous day); reasoning and evidence are in PLAN.md and research-*.md. Evidence is mostly vendor/aggregator pages (Low-Med confidence); scores are self-assessed, not measured demand.

## Products
| # | Niche | Product | Type | Price | QA | Unique concept |
|---|---|---|---|---|---|---|
| 01 | pest-control | ServiceLog: Application Record and Visit Report Generator | html tool | $35 | PASS (see qa-report.md) | Fill-in form that captures each pest control visit (areas treated, product name, EPA registration number, quantity, technician) and prints a customer-ready service report; record fields are editable because state rules differ. |
| 02 | pest-control | Recurring Plan Pricer: Pest Service Plan Calculator | html tool | $29 | pass (44 unit assertions, Chromium only) | Calculator that prices a recurring service plan from per-visit cost (labor, materials, drive time) plus an allowance for callbacks that you set, and shows plan margin per year. |
| 03 | pest-control | Pest Business Cost and Margin Sheet | xlsx | $24 | PASS (see qa-report.md) | Spreadsheet that totals chemicals, vehicles, licences, insurance and labour into cost per service and profit per technician-day. |
| 04 | repair-shops | RepairTicket: Intake, Approval and Pickup Tracker | html tool | $35 | PASS (see qa-report.md) | Counter app that records device, pre-existing damage checklist, quoted price and the time/method the customer approved it, then runs a pickup countdown using the shop's own abandoned-device rule. |
| 05 | repair-shops | Repair Price and Margin Calculator | html tool | $25 | pass (23 checks, Chromium only) | Prices each repair from parts cost, labour minutes, diagnostic fee and a warranty reserve you set, and shows margin after a return rate you enter. |
| 06 | repair-shops | Pickup Nudge: Uncollected Device Reminder n8n Flow | n8n | $45 | pass (simulator only; not run on live n8n/email/SMS/Sheets; not legal advice) | n8n workflow that texts/emails customers about ready or uncollected devices at the days you define, applies your storage-fee wording and flags tickets reaching your abandoned-device date. |
| 07 | repair-shops | Repair Shop Daily Profit Sheet | xlsx | $24 | pass (1977 formulas, 0 errors, 420 values match independent maths; LibreOffice only) | Spreadsheet logging each repair's price, parts and labour to show daily profit, return rate and best/worst repair types. |
| 08 | travel-advisors | CommissionTrail: Travel Commission Tracker | html tool | $35 | PASS (see qa-report.md) | Tracks every booking's expected commission, expected pay window and status (booked, travelled, invoiced, paid, short-paid, disputed) with an ageing report and a ready-to-send supplier follow-up message. |
| 09 | travel-advisors | Trip Planning Fee and Hourly Rate Sheet | xlsx | $24 | pass (153 formulas, 0 errors, values match independent maths; LibreOffice only) | Spreadsheet that works out hours spent per trip (research, itinerary, admin, commission chasing) against planning fees and commissions to show true hourly income and the planning fee needed. |
| 10 | travel-advisors | Commission Chaser n8n Flow | n8n | $45 | pass (simulated + 45 logic tests; not run on live n8n/Gmail/Sheets) | n8n workflow that scans a commission Sheet daily and drafts supplier follow-up emails for overdue or short-paid items, logging each attempt. |

## What failed / missing
Nothing failed QA; nothing missing.

## Caveats
- n8n flows were tested in a simulator only, never on live n8n/Twilio/Stripe/Google/email.
- Document/contract/policy packs (if any) are templates, not legal-reviewed.
- HTML tools tested in Chromium only; spreadsheets verified in LibreOffice only (not Excel/Google Sheets).
- PKR prices are approximate conversions (about Rs 280/USD). Each product's qa-report.md lists its own "Not tested" items.
- QA status above is copied from the build stages' status files; Stage 5 did not re-run the tests.

## Test next
1. Open each HTML tool on a real phone (Safari/iOS) and Firefox; open each xlsx in Excel and Google Sheets.
2. Run each n8n flow on a real n8n instance with test accounts.
3. Import pack.zip into the Vantix vault and check cover, price and README on each draft.
4. Paste real results into memory/results.csv so tomorrow's niche choice uses real data.

## Files
daily/2026-11-29/pack.zip (vault files only; brief/QA files excluded).
