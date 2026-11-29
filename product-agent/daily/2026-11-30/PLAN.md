# PLAN 2026-11-30

Niches: home daycare providers, freelance web/marketing creatives, independent interior designers. Different from the previous six days; results.csv empty.

10 products, 7 software (70%). Evidence is mostly vendor/aggregator (Low-Med). Home daycare is the weakest commercial niche (shrinking provider base, free competing tools); freelancers is crowded. Scores self-assessed /40.

| id | stage | type | name | $ | score | concept |
|---|---|---|---|---|---|---|
| d20261130-01 | build1 | html tool | Tuition and Late-Fee Ledger for Home Daycares | 25 | 24 | Payment-neutral weekly tuition ledger that applies the provider's own written rules (per-minute late pick-up fee, late-payment fee, absence credits) and prints a family statement. |
| d20261130-02 | build3 | xlsx | Home Daycare Rate and Income Sheet | 19 | 24 | Spreadsheet that works out cost per child-hour and the weekly rate needed for a target income, with open-slot scenarios (user-entered). |
| d20261130-03 | build1 | html tool | ChangeOrder Desk: Scope and Revision Tracker | 29 | 25 | Records what a project includes (deliverables and revision rounds), logs every extra request and generates a priced change order the client can approve. |
| d20261130-04 | build2 | html tool | Project Price Builder: Fixed Fee from Hours | 29 | 24 | Builds a fixed project price from task hours, buffer, revision allowance and deposit schedule, then shows the effective hourly rate if scope grows by 10-30% (user-set). |
| d20261130-05 | build2 | n8n | Invoice Chaser: Late Payment Reminder n8n Flow | 45 | 24 | n8n flow that reads an invoice Sheet and sends a polite-to-firm reminder ladder, stops when paid, and gives you a weekly outstanding summary. |
| d20261130-06 | build2 | xlsx | Retainer Hours Tracker | 24 | 24 | Spreadsheet that tracks retainer hours included vs used per client per month, rolls over rules you set and computes overage billing. |
| d20261130-07 | build1 | html tool | Procurement Tracker for Interior Designers | 35 | 26 | Per-project order board with vendor, deposit/balance, lead time, promised ETA, tracking number and overdue flags, plus a copy-ready client update. |
| d20261130-08 | build3 | html tool | Fee Compare: Flat vs Hourly vs Cost-Plus Calculator | 29 | 24 | Enter one project's estimated hours, product spend and markup and see what flat, hourly, cost-plus and percentage fees each pay you per hour, with reference ranges shown only as marketplace context. |
| d20261130-09 | build3 | n8n | Weekly Project Status n8n Flow | 45 | 24 | n8n flow reading the order Sheet to draft a weekly status email per project (arrived, in transit, delayed with new ETA). |
| d20261130-10 | build1 | xlsx | Design Budget and Markup Sheet | 24 | 24 | Per-item sheet showing trade cost, discount, markup, client price and margin, with a project total and deposit schedule (all percentages user-entered). |

## Notes
- Stages {'build1': 4, 'build2': 3, 'build3': 3} (software {'build1': 3, 'build2': 2, 'build3': 2}). Only 10 products pass the 24/40 gate (2/4/4 per niche); stages hold 4/3/3, below the 4-5 target.
- Dropped: Daycare Parent Contract and Policy Pack (22); Daycare Tax Time-Space Calculator (0); Freelancer Utilisation Dashboard (22).
- Lowest confidence (drop first if time is short): Home Daycare Rate Sheet, Retainer Hours Tracker, Design Budget and Markup Sheet, Weekly Project Status flow.
- Child care is regulated and tax rules are out of scope: products are ledger/admin tools only, no licensing, safety or tax advice.
- Blocked/missing: Reddit/Facebook group threads not returned by WebSearch; Meta Ad Library not reachable; No direct WebFetch tool: research used search-result summaries only; IBISWorld, ACF, Upwork, MBO reports not read in full; No national home-daycare provider count; no tax evidence for daycare; no scope-creep survey; no interior-designer deposit/markup data; Freelancer and interior-design counts differ widely across sources
