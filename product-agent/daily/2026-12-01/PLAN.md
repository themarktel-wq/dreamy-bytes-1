# PLAN 2026-12-01

Niches: independent auto repair shops, dry cleaners/wash-and-fold, solo recruiters/small staffing desks. Different from the previous seven days; results.csv empty.

9 products (below the 10-product minimum: only 9 pass the 24/40 gate), 7 software (78%). Evidence is mostly vendor/trade surveys (Low-Med). Auto repair strongest; dry cleaning is shrinking; recruiter evidence is vendor-sourced. Scores self-assessed /40.

| id | stage | type | name | $ | score | concept |
|---|---|---|---|---|---|---|
| d20261201-01 | build1 | html tool | Effective Labor Rate Tracker | 35 | 26 | Tracks posted vs effective labor rate, hours sold vs hours worked and lost-time reasons (waiting for approval, parts) so the owner sees where the posted rate leaks. |
| d20261201-02 | build2 | html tool | Parts Matrix Pricer | 29 | 25 | Builds a tiered parts markup matrix from the shop's own price brackets and shows gross profit vs a flat markup on the shop's real parts mix. |
| d20261201-03 | build2 | xlsx | Shop Gross Profit Sheet | 24 | 24 | Spreadsheet that splits labor and parts gross profit per repair order with weekly rollups and flags orders below user-set targets. |
| d20261201-04 | build1 | xlsx | Tech Pay and Productivity Calculator | 24 | 24 | Compares hourly, flat-rate and hybrid technician pay on the shop's own numbers, showing shop margin and tech earnings at different efficiency levels. |
| d20261201-05 | build1 | html tool | Garment Ticket and Unclaimed Tracker | 29 | 25 | Counter-top ticket log for dry cleaners: items, due date, ready date, and an unclaimed-days countdown using the shop's own holding period (state rules vary). |
| d20261201-06 | build3 | html tool | Wash-and-Fold Pricing Model Calculator | 25 | 24 | Compares per-pound, per-bag and per-item pricing on the shop's own order mix and cost, including delivery fee and minimum order, to show profit per order and per machine hour. |
| d20261201-07 | build3 | html tool | Garment Claim Calculator | 25 | 24 | Calculates the reimbursement under the shop's own written claim policy (per-pound multiple cap, per-order cap, depreciated value by age/life) and prints a claim decision letter. |
| d20261201-08 | build3 | html tool | Desk Pipeline with Feedback Clock | 35 | 25 | Solo-recruiter pipeline (requisitions, submittals, interviews, offers) with a clock that flags every candidate waiting on client feedback longer than the 72-hour rule you set and drafts the chase message. |
| d20261201-09 | build2 | n8n | Candidate Confirm n8n Flow | 45 | 24 | n8n flow that reads an interview Sheet and sends candidates confirmation and prep messages at set times (reducing silent drop-offs), flags non-replies and updates the owner. |

## Notes
- Stages {'build1': 3, 'build2': 3, 'build3': 3} (software {'build1': 2, 'build2': 2, 'build3': 3}). Only 9 products pass the 24/40 gate (4/3/2 per niche), below the 10-product minimum; stages hold 3/3/3 rather than padding with weak ideas.
- Dropped: Declined Repair Follow-Up flow (22); Dry Cleaner Unclaimed Garment Reminder flow (0); Recruiter Placement Fee and Cash Planner (23).
- Lowest confidence (drop first if time is short): Wash-and-Fold Pricing Model Calculator, Candidate Confirm flow, Garment Claim Calculator.
- Legal-adjacent (claims, unclaimed garments, messaging consent): calculators/trackers only with editable fields and not-legal-advice notes.
- Blocked/missing: Reddit/Facebook group threads not returned by WebSearch; Meta Ad Library not reachable; No direct WebFetch tool: research used search-result summaries only; Ratchet+Wrench, OEC, IBISWorld, ASA reports not read in full; No declined-repair, placement-fee, guarantee or fall-off data; no dry-cleaning route data; IBISWorld counts/revenue conflict across pages; dry cleaning and laundromat industries are shrinking
