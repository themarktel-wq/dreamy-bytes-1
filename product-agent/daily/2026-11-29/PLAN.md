# PLAN 2026-11-29

Niches: small pest control operators, phone/laptop repair shops, independent travel advisors. Different from the previous five days; results.csv empty.

10 products, 7 software (70%). Evidence is mostly vendor/aggregator and trade sources (Low-Med). Strongest: travel commission chasing and repair-shop policies; weakest: pest control demand (no retention data) and the repair niche is shrinking (IBISWorld). Scores self-assessed /40.

| id | stage | type | name | $ | score | concept |
|---|---|---|---|---|---|---|
| d20261129-01 | build1 | html tool | ServiceLog: Application Record and Visit Report Generator | 35 | 25 | Fill-in form that captures each pest control visit (areas treated, product name, EPA registration number, quantity, technician) and prints a customer-ready service report; record fields are editable because state rules differ. |
| d20261129-02 | build3 | html tool | Recurring Plan Pricer: Pest Service Plan Calculator | 29 | 24 | Calculator that prices a recurring service plan from per-visit cost (labor, materials, drive time) plus an allowance for callbacks that you set, and shows plan margin per year. |
| d20261129-03 | build1 | xlsx | Pest Business Cost and Margin Sheet | 24 | 24 | Spreadsheet that totals chemicals, vehicles, licences, insurance and labour into cost per service and profit per technician-day. |
| d20261129-04 | build1 | html tool | RepairTicket: Intake, Approval and Pickup Tracker | 35 | 26 | Counter app that records device, pre-existing damage checklist, quoted price and the time/method the customer approved it, then runs a pickup countdown using the shop's own abandoned-device rule. |
| d20261129-05 | build2 | html tool | Repair Price and Margin Calculator | 25 | 24 | Prices each repair from parts cost, labour minutes, diagnostic fee and a warranty reserve you set, and shows margin after a return rate you enter. |
| d20261129-06 | build2 | n8n | Pickup Nudge: Uncollected Device Reminder n8n Flow | 45 | 24 | n8n workflow that texts/emails customers about ready or uncollected devices at the days you define, applies your storage-fee wording and flags tickets reaching your abandoned-device date. |
| d20261129-07 | build3 | xlsx | Repair Shop Daily Profit Sheet | 24 | 24 | Spreadsheet logging each repair's price, parts and labour to show daily profit, return rate and best/worst repair types. |
| d20261129-08 | build1 | html tool | CommissionTrail: Travel Commission Tracker | 35 | 27 | Tracks every booking's expected commission, expected pay window and status (booked, travelled, invoiced, paid, short-paid, disputed) with an ageing report and a ready-to-send supplier follow-up message. |
| d20261129-09 | build2 | xlsx | Trip Planning Fee and Hourly Rate Sheet | 24 | 24 | Spreadsheet that works out hours spent per trip (research, itinerary, admin, commission chasing) against planning fees and commissions to show true hourly income and the planning fee needed. |
| d20261129-10 | build3 | n8n | Commission Chaser n8n Flow | 45 | 24 | n8n workflow that scans a commission Sheet daily and drafts supplier follow-up emails for overdue or short-paid items, logging each attempt. |

## Notes
- Stages {'build1': 4, 'build2': 3, 'build3': 3} (software {'build1': 3, 'build2': 2, 'build3': 2}). Only 10 products pass the 24/40 gate (3/4/3 per niche); stages hold 4/3/3, below the 4-5 target, rather than padding with weak ideas.
- Dropped below the 24/40 gate: Repair Terms and Warranty Pack (docx) (23); Pest Callback Policy + Service Agreement Pack (22); Travel Deposit and Final Payment Deadline Tracker (21).
- Lowest confidence (drop first if time is short): Recurring Plan Pricer, Repair Price and Margin Calculator, Trip Planning Fee Sheet, Commission Chaser.
- Pesticide records and abandoned-device terms vary by state/country: tools carry editable fields and 'not legal/compliance advice' notes.
- Blocked/missing: Reddit/Facebook group threads not returned by WebSearch; Meta Ad Library not reachable; No direct WebFetch tool: research used search-result summaries only; IBISWorld/NPMA/ASTA reports not read in full; No pest-control retention/callback data; no repair parts-markup data; no travel commission-rate or host-split data; Counts/revenue conflict across IBISWorld, NPMA and ASTA sources
