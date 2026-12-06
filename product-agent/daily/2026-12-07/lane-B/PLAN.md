# Lane B plan 2026-12-07

Niches (pool rule, day_index 13, pool entries 159-161): airport transfer services, security guard companies, cleaning contractors
Products: 14; software 8 (57%).

Security guard and cleaning products are administrative templates and calculators only; no legal advice, no tactical security advice. Scores are my own estimates out of 40 (not measured). PKR at about 280 per USD. Research: research-*.md (19 searches; vendor/aggregator snippets, no page read in full).

| id | stage | niche | name | type | USD | PKR | score | conf |
|---|---|---|---|---|---|---|---|---|
| d20261207-B01 | build1 | airport transfer services | TransferFare: Minimum Fare and Margin Calculator | html tool | 29 | 8120 | 31 | medium |
| d20261207-B02 | build1 | security guard companies | GuardRate: Margin-Correct Guard Contract Pricing Sheet | xlsx | 29 | 8120 | 30 | medium |
| d20261207-B03 | build1 | cleaning contractors | JaniBid: Commercial Cleaning Bid Calculator | html tool | 29 | 8120 | 32 | medium |
| d20261207-B04 | build1 | cleaning contractors | Cleaning Contract Profit and Churn Warning Sheet | xlsx | 25 | 7000 | 27 | medium |
| d20261207-B05 | build1 | airport transfer services | Airport Pickup Wait, No-Show and Confirmation Policy Pack | docx | 19 | 5320 | 25 | low-medium |
| d20261207-B06 | build2 | security guard companies | GuardLicence: Licence and Training Expiry Gate | html tool | 29 | 8120 | 31 | medium |
| d20261207-B07 | build2 | cleaning contractors | Site Inspection Scorecard with Complaint Clock | html tool | 29 | 8120 | 30 | medium |
| d20261207-B08 | build2 | airport transfer services | Booking Confirmation and Flight Delay Alert n8n Flow | n8n workflow | 39 | 10920 | 30 | medium |
| d20261207-B09 | build2 | security guard companies | Post Orders and Site Assessment Pack | docx | 25 | 7000 | 26 | low-medium |
| d20261207-B10 | build2 | cleaning contractors | Janitorial Scope Matrix and Proposal Pack | docx | 19 | 5320 | 26 | low-medium |
| d20261207-B11 | build3 | airport transfer services | Fleet Vehicle Cost and Utilisation Tracker | html tool | 25 | 7000 | 27 | medium |
| d20261207-B12 | build3 | security guard companies | Call-Out and Coverage Cost Board | html tool | 29 | 8120 | 29 | medium |
| d20261207-B13 | build3 | cleaning contractors | Cleaner Cover Finder and Site Check-In Log | html tool | 25 | 7000 | 26 | low-medium |
| d20261207-B14 | build3 | security guard companies | Site Profit Ledger for Guard Contracts | xlsx | 19 | 5320 | 24 | low-medium |

## Weak or risky
- Airport transfer evidence is thinnest: no data on driver pay splits, deadhead, operator margins, or Pakistan per-km costs. All cost inputs in B01 and B11 are user-entered; UK per-mile figures are reference only.
- B14 Site Profit Ledger scores the minimum 24; B05, B09/B10 and B13 are templates or low-medium confidence. Backfill should replace B14 and B05 first if time is short.
- B06 licence gate: rules differ by country; Pakistan/UAE licensing was NOT found, so the tool ships neutral with labelled example presets and a verify-locally notice.
- B13 Cleaner Cover Finder: a static page cannot verify location or sync across phones; spec says so and uses CSV import. If that limitation makes the build misleading, cut the check-in part.
- Punjab/Sindh minimum wage figures (Rs 40,000 / 43,000) are secondary-source and unverified; the pricing sheet marks them as user-confirm cells.
- Dropped: generic guard daily/incident report pack (free templates abundant) and a patrol app (free apps exist).

## Novelty
Checked against memory/products.json: home-cleaning products (QuoteSweep, QC Inspection Pack, Profit & Capacity Sheet), movers, dry cleaners. Commercial cleaning here uses production rates, scope matrix and per-site contracts, which differ. Lanes C and D plans (pushed at pull time) cover waste/laundry/printing and signs/locksmiths/glass: no duplicates; C's 'Route Day Profit Sheet' (waste collectors) is only adjacent to B11 Fleet Tracker. Lane A plan was not pushed at pull time, so no check against it.
