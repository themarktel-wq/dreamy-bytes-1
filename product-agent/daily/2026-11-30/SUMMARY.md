# SUMMARY 2026-11-30

## Counts
Planned 10, built 10, failed 0, missing 0. Software 7 of 10.

## Niches picked and why
home-daycare, freelance-creatives, interior-designers. Chosen from the service-business universe at Stage 1 (no repeats of the previous day); reasoning and evidence are in PLAN.md and research-*.md. Evidence is mostly vendor/aggregator pages (Low-Med confidence); scores are self-assessed, not measured demand.

## Products
| # | Niche | Product | Type | Price | QA | Unique concept |
|---|---|---|---|---|---|---|
| 01 | home-daycare | Tuition and Late-Fee Ledger for Home Daycares | html tool | $25 | PASS (see qa-report.md) | Payment-neutral weekly tuition ledger that applies the provider's own written rules (per-minute late pick-up fee, late-payment fee, absence credits) and prints a family statement. |
| 02 | home-daycare | Home Daycare Rate and Income Sheet | xlsx | $19 | pass (119 formulas, 0 errors, 121 values match independent maths + 2 round trips; LibreOffice only) | Spreadsheet that works out cost per child-hour and the weekly rate needed for a target income, with open-slot scenarios (user-entered). |
| 03 | freelance-creatives | ChangeOrder Desk: Scope and Revision Tracker | html tool | $29 | PASS (see qa-report.md) | Records what a project includes (deliverables and revision rounds), logs every extra request and generates a priced change order the client can approve. |
| 04 | freelance-creatives | Project Price Builder: Fixed Fee from Hours | html tool | $29 | pass (24 checks, Chromium only) | Builds a fixed project price from task hours, buffer, revision allowance and deposit schedule, then shows the effective hourly rate if scope grows by 10-30% (user-set). |
| 05 | freelance-creatives | Invoice Chaser: Late Payment Reminder n8n Flow | n8n | $45 | pass (simulator only; not run on live n8n/Gmail/SMTP/Sheets) | n8n flow that reads an invoice Sheet and sends a polite-to-firm reminder ladder, stops when paid, and gives you a weekly outstanding summary. |
| 06 | freelance-creatives | Retainer Hours Tracker | xlsx | $24 | pass (1,584 formulas, 0 errors, values match independent maths; LibreOffice only) | Spreadsheet that tracks retainer hours included vs used per client per month, rolls over rules you set and computes overage billing. |
| 07 | interior-designers | Procurement Tracker for Interior Designers | html tool | $35 | PASS (see qa-report.md) | Per-project order board with vendor, deposit/balance, lead time, promised ETA, tracking number and overdue flags, plus a copy-ready client update. |
| 08 | interior-designers | Fee Compare: Flat vs Hourly vs Cost-Plus Calculator | html tool | $29 | pass (32 unit assertions, Chromium only) | Enter one project's estimated hours, product spend and markup and see what flat, hourly, cost-plus and percentage fees each pay you per hour, with reference ranges shown only as marketplace context. |
| 09 | interior-designers | Weekly Project Status n8n Flow | n8n | $45 | pass (simulated + 25 logic tests; not run on live n8n/Gmail/Sheets) | n8n flow reading the order Sheet to draft a weekly status email per project (arrived, in transit, delayed with new ETA). |
| 10 | interior-designers | Design Budget and Markup Sheet | xlsx | $24 | PASS (see qa-report.md) | Per-item sheet showing trade cost, discount, markup, client price and margin, with a project total and deposit schedule (all percentages user-entered). |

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
daily/2026-11-30/pack.zip (vault files only; brief/QA files excluded).
