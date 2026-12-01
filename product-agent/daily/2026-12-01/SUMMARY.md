# SUMMARY 2026-12-01

## Counts
Planned 9, built 9, failed 0, missing 0. Software 7 of 9.

## Niches picked and why
auto-repair-shops, dry-cleaners, recruiters. Chosen from the service-business universe at Stage 1 (no repeats of the previous day); reasoning and evidence are in PLAN.md and research-*.md. Evidence is mostly vendor/aggregator pages (Low-Med confidence); scores are self-assessed, not measured demand.

## Products
| # | Niche | Product | Type | Price | QA | Unique concept |
|---|---|---|---|---|---|---|
| 01 | auto-repair-shops | Effective Labor Rate Tracker | html tool | $35 | PASS (see qa-report.md) | Tracks posted vs effective labor rate, hours sold vs hours worked and lost-time reasons (waiting for approval, parts) so the owner sees where the posted rate leaks. |
| 02 | auto-repair-shops | Parts Matrix Pricer | html tool | $29 | pass (26 checks, Chromium only) | Builds a tiered parts markup matrix from the shop's own price brackets and shows gross profit vs a flat markup on the shop's real parts mix. |
| 03 | auto-repair-shops | Shop Gross Profit Sheet | xlsx | $24 | pass (3,686 formulas, 0 errors, values match independent maths; LibreOffice only) | Spreadsheet that splits labor and parts gross profit per repair order with weekly rollups and flags orders below user-set targets. |
| 04 | auto-repair-shops | Tech Pay and Productivity Calculator | xlsx | $24 | PASS (see qa-report.md) | Compares hourly, flat-rate and hybrid technician pay on the shop's own numbers, showing shop margin and tech earnings at different efficiency levels. |
| 05 | dry-cleaners | Garment Ticket and Unclaimed Tracker | html tool | $29 | PASS (see qa-report.md) | Counter-top ticket log for dry cleaners: items, due date, ready date, and an unclaimed-days countdown using the shop's own holding period (state rules vary). |
| 06 | dry-cleaners | Wash-and-Fold Pricing Model Calculator | html tool | $25 | pass (34 unit assertions, Chromium only) | Compares per-pound, per-bag and per-item pricing on the shop's own order mix and cost, including delivery fee and minimum order, to show profit per order and per machine hour. |
| 07 | dry-cleaners | Garment Claim Calculator | html tool | $25 | pass (32 unit assertions, Chromium only) | Calculates the reimbursement under the shop's own written claim policy (per-pound multiple cap, per-order cap, depreciated value by age/life) and prints a claim decision letter. |
| 08 | recruiters | Desk Pipeline with Feedback Clock | html tool | $35 | 46 unit assertions + 14 Chromium checks pass | Solo-recruiter pipeline (requisitions, submittals, interviews, offers) with a clock that flags every candidate waiting on client feedback longer than the 72-hour rule you set and drafts the chase message. |
| 09 | recruiters | Candidate Confirm n8n Flow | n8n | $45 | pass (simulator only; not run on live n8n/email/SMS/Sheets) | n8n flow that reads an interview Sheet and sends candidates confirmation and prep messages at set times (reducing silent drop-offs), flags non-replies and updates the owner. |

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
daily/2026-12-01/pack.zip (vault files only; brief/QA files excluded).
