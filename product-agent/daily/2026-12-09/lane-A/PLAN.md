# PLAN 2026-12-09 lane A

Niches (pool rule, day_index 15, lane A, pool[180 mod 180 = 0..2]): home cleaning services, plumbers, electricians (admin only).

14 products planned, 8 software (57%). Stages: build1 5, build2 5, build3 4. Evidence is vendor/aggregator and trade-association pages (Low-Med). Scores self-assessed /40. Prices USD, PKR at 280 per USD.

| id | stage | type | name | USD | PKR | score | conf |
|---|---|---|---|---|---|---|---|
| d20261209-A01 | build1 | single | KeyKeeper: Client Key Tag and Access Method Register with Check-Out Log | 29 | 8,120 | 25 | medium |
| d20261209-A02 | build1 | excel | Supply Cost per Clean Sheet (products, consumables, restock and waste) | 24 | 6,720 | 24 | low |
| d20261209-A03 | build2 | single | SameCleaner: Cleaner-Client Pairing, Cover and Change Tracker | 29 | 8,120 | 25 | low |
| d20261209-A04 | build3 | excel | Monthly Attrition and Cancellation Notice Calculator | 19 | 5,320 | 24 | medium |
| d20261209-A05 | build1 | single | VanStock: Truck Parts Inventory, Reorder and Markup Calculator | 29 | 8,120 | 25 | medium |
| d20261209-A06 | build2 | single | CallbackLog: Return Visit, Warranty and Unpaid Rework Tracker | 29 | 8,120 | 24 | low |
| d20261209-A07 | build3 | single | QuoteTiers: Good-Better-Best On-Site Quote with Margin Floor | 35 | 9,800 | 24 | low |
| d20261209-A08 | build2 | excel | After-Hours and Emergency Call-Out Rate Sheet | 19 | 5,320 | 24 | medium |
| d20261209-A09 | build1 | excel | Supplier Price Change and Re-Price Tracker | 24 | 6,720 | 25 | medium |
| d20261209-A10 | build3 | excel | Electrical Job Estimate vs Actual Cost Tracker (admin only) | 24 | 6,720 | 24 | medium |
| d20261209-A11 | build2 | excel | Apprentice Hours and Training Log (owner-entered, admin only) | 19 | 5,320 | 24 | medium |
| d20261209-A12 | build2 | single | ExtraWork: Change Order and Extra Work Authorisation Log (admin only) | 29 | 8,120 | 25 | medium |
| d20261209-A13 | build1 | single | FieldTool Cost Compare: Per-User vs Flat Software Cost Calculator for Trades | 19 | 5,320 | 25 | medium |
| d20261209-A14 | build3 | n8n | Weekly Job Margin Digest Flow (n8n) | 39 | 10,920 | 24 | low |

## Notes
- Low-confidence plans (build last or drop first): A02, A03, A06, A07, A14.
- Overlap vs memory: home-cleaning 11-24 (quote calc, first-90-days, QC pack, profit sheet), trades-hvac-plumbing 11-27 (pricebook, estimate chaser, missed-call flow, billable hours) and lane B commercial cleaning 12-07: this plan uses different angles (key register, supply cost, pairing, attrition, van stock, callbacks, supplier price tracking, change orders, estimate vs actual).
- Sensitive/scope: electricians admin only (no code, wiring, safety or load content); plumbing has no technical content; key register stores no alarm codes; licensing/legal items are owner-entered templates, not advice.
- Fees and benchmarks in tools are editable examples labelled verify; vendor figures shown only as unverified context.
- Not found/blocked: Reddit/Facebook threads, Meta Ad Library, WebFetch (search summaries only); no independent cancellation/no-show data, no van-stock or callback data, no key-control sources, no material price series or licence data.
