# PLAN lane D, 2026-12-03

Niches (pool index 117-119, day_index 9): poultry and small farms, nurseries and plant shops, beekeepers. None had products in memory.

14 products, 7 software (50%). Stages {'build1': 5, 'build2': 5, 'build3': 4}. Scores are self-assessed /40; all 14 are at or above 24.

| id | stage | type | name | USD | PKR | score | conf | concept |
|---|---|---|---|---|---|---|---|---|
| d20261203-D01 | build1 | html tool | Egg Route and Prepay Ledger | 19 | 5320 | 27 | medium | Single-file egg-customer ledger where each customer has a prepaid dozen balance, standing weekly order and pickup/delivery stop, so the seller sees who owes eggs, who owes money and the day's route in one screen. |
| d20261203-D02 | build1 | xlsx | True Cost per Dozen and Egg Price Calculator | 12 | 3360 | 25 | medium | Spreadsheet that turns your own feed bills, flock size, laying rate, cartons and market fees into true cost per dozen and a profit-per-dozen price table, with the extension $3.37 benchmark shown as a labelled reference only. |
| d20261203-D03 | build2 | html tool | Flock Age and Replacement Planner | 19 | 5320 | 26 | medium | Enter each hatch cohort and the tool projects egg output by age with editable decline rates, flags when a cohort stops paying for its feed and shows when to add chicks so weekly dozens stay on target. |
| d20261203-D04 | build2 | docx | Egg Carton Label and Compliance Checklist Pack | 15 | 4200 | 24 | medium | Fill-in carton label sheets (Avery-style grids) with safe-handling statement, name/address, pack date, dozen count and 'keep refrigerated' fields, plus a state-rule worksheet where the seller records what their own department of agriculture requires. |
| d20261203-D05 | build3 | xlsx | Broiler Batch Profit Planner | 15 | 4200 | 24 | medium | One batch sheet (25-200 birds) that takes chick price, feed conversion, processing fee and sale price per pound to show cost per pound, profit per batch and the price that hits a target margin, with feed-price sensitivity from extension rules of thumb. |
| d20261203-D06 | build1 | html tool | Plant Guarantee Policy and Claims Log | 25 | 7000 | 27 | medium | Pick your guarantee rules (window per plant category, repotting voids, one replacement only, store credit vs refund), print the policy sign, then log each claim and see the outstanding store-credit liability and which plants fail most. |
| d20261203-D07 | build2 | html tool | Sell-Through and Markdown Planner | 29 | 8120 | 26 | medium | Enter plant lots with cost, retail, qty and delivery date and the tool shows sell-through vs days on shelf, then proposes a markdown ladder that never drops below your margin floor and shows the cash freed. |
| d20261203-D08 | build2 | xlsx | Crop Back-Planner Sheet | 19 | 5320 | 24 | medium | Choose the sale week for each crop and the sheet works backwards to sowing/sticking and potting dates, shows bench space needed per week and flags weeks where you run out of space. |
| d20261203-D09 | build3 | xlsx | Trade Availability List and Order Sheet | 19 | 5320 | 24 | low-medium | One workbook where the nursery edits the weekly availability list, trade customers get a clean order sheet, and the order sheet turns into a delivery note and invoice with deferred-payment terms and open-balance tracking. |
| d20261203-D10 | build3 | n8n | Back-In-Stock Waitlist n8n Flow | 35 | 9800 | 24 | low-medium | n8n flow that watches a Sheet of customer plant requests and, when the owner updates stock for a plant, emails or messages only the people waiting for that plant, capped so one customer gets one note per restock. |
| d20261203-D11 | build1 | html tool | Apiary Inspection and Varroa Log | 25 | 7000 | 28 | medium | Phone-first one-time-purchase inspection log with a two-tap inspection form, queen/brood/stores fields, varroa counts converted to mites per 100 bees, and your own treatment thresholds with alerts and a treatment-efficacy check. |
| d20261203-D12 | build1 | xlsx | Honey Jar True Cost and Price Calculator | 12 | 3360 | 25 | medium | Spreadsheet that adds jar, lid, label, bottling time, driving, booth fee and a share of equipment to give cost per jar for each size and the market, retail and wholesale price that reaches a target margin. |
| d20261203-D13 | build2 | html tool | Nuc and Queen Preorder Waitlist Manager | 29 | 8120 | 25 | low-medium | Seller-side manager for spring nucs, queens and packages: set an order cap per product, take deposits and waitlist overflow, assign pickup windows, and print a pickup sheet with balance due. |
| d20261203-D14 | build3 | docx | Honey Label and Lot Record Pack | 15 | 4200 | 24 | medium | Fill-in honey label templates showing net weight in ounces and grams in the lower part of the label, lot code and producer block, plus a harvest-to-jar lot log and a state-rule checklist the seller fills in themselves. |

## Notes
- Evidence is WebSearch summaries only (no page fetches); sources and confidence are in research-*.md. Medium confidence overall.
- Weakest (drop first if time is short): D09 Trade Availability List (low-medium: no source on invoicing), D10 Back-In-Stock Waitlist n8n flow (simulator-only), D13 Nuc and Queen Preorder Manager (anecdotal listings), D05 Broiler Batch Profit Planner.
- Backfill candidates if a build fails: a Market Day Profit Log (any of the three niches), egg/honey price-per-market sheet.
- Regulation-adjacent (egg cartons, honey labels, guarantees): templates and checklists only, user records their own state/region rules, not legal advice.
- Benchmarks not found (plant shrink/margin, nuc prices beyond small listings): products must use only user-entered numbers and label defaults 'example'.
- Blocked: Reddit/Facebook/Beesource threads; paywalled Garden Center and BizBuySell benchmark reports; no direct page reads.
