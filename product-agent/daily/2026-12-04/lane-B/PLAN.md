# Lane B plan 2026-12-04

Niches (pool rule, day_index 10, pool entries 123-125): cash-on-delivery stores, mobile accessory shops, boutique clothing stores
Products: 14; software 9 (64%).

Scores are my own estimates out of 40 (not measured). PKR at about 280 per USD. Research: research-*.md (19 searches, snippets from vendor/aggregator pages, no page read in full). Confidence labels per product.

| id | stage | niche | name | type | USD | PKR | score | conf |
|---|---|---|---|---|---|---|---|---|
| d20261204-B01 | build1 | cash-on-delivery stores | COD Truth: Profit per Placed Order Calculator | html tool | 29 | 8120 | 34 | medium |
| d20261204-B02 | build1 | cash-on-delivery stores | RTO Reason Log and Courier Scorecard | html tool | 29 | 8120 | 32 | medium |
| d20261204-B03 | build1 | cash-on-delivery stores | COD Cash Stuck Planner: Courier Remittance Forecast | xlsx | 25 | 7000 | 30 | medium |
| d20261204-B04 | build1 | mobile accessory shops | Accessory Margin and Bundle Pricer | xlsx | 19 | 5320 | 28 | medium |
| d20261204-B05 | build1 | boutique clothing stores | Open-to-Buy Season Planner | xlsx | 25 | 7000 | 29 | medium |
| d20261204-B06 | build2 | cash-on-delivery stores | COD Confirm n8n Flow for Sheet-Based Stores | n8n workflow | 39 | 10920 | 30 | medium |
| d20261204-B07 | build2 | cash-on-delivery stores | Address Gate: COD Address Quality Checker | html tool | 19 | 5320 | 27 | medium |
| d20261204-B08 | build2 | mobile accessory shops | Returns, Warranty and Genuine-Product Policy Pack | docx | 19 | 5320 | 24 | low-medium |
| d20261204-B09 | build2 | boutique clothing stores | Drop Cap: Instagram Drop and Preorder Size Manager | html tool | 29 | 8120 | 30 | medium |
| d20261204-B10 | build2 | boutique clothing stores | SizeRun: Broken Size and Markdown Tracker | html tool | 29 | 8120 | 32 | medium |
| d20261204-B11 | build3 | mobile accessory shops | FitFinder: Model-Fit Stock Matrix for Phone Accessories | html tool | 35 | 9800 | 30 | medium |
| d20261204-B12 | build3 | mobile accessory shops | Supplier Credit and Defect Claim Ledger | html tool | 25 | 7000 | 24 | low |
| d20261204-B13 | build3 | boutique clothing stores | VIP Client Book for Boutiques | html tool | 25 | 7000 | 28 | medium |
| d20261204-B14 | build3 | boutique clothing stores | Consignment and Local Designer Agreement Pack | docx | 25 | 7000 | 26 | low-medium |

## Weak or risky
- Mobile accessory shops have the thinnest evidence (no source on khata/supplier credit, dead stock at launches, repair margins). B12 Supplier Credit Ledger is confidence LOW (score 24, the minimum); backfill should replace it first if time is short.
- B08 Returns Policy Pack and B14 Consignment Pack are templates with no legal review; 'not legal advice' notice required.
- Pakistan RTO figures conflict (DHL 18%+ vs vendor 40%+); all examples in builds must be labelled EXAMPLE, never presented as measured.
- No Pakistani courier fee or payout terms were found; remittance days are editable inputs.

## Novelty
Checked against memory/products.json (ecom-saas-20, repair-shop products RepairTicket etc. are different) and lanes C/D plans if pushed at the time of pull. COD niche is Pakistan/Gulf oriented where free Shopify apps do not reach.
