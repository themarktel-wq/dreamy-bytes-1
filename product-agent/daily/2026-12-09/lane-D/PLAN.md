# PLAN lane D, 2026-12-09

Niches (pool index 9-11 after the pool wrapped at day_index 15): pool maintenance, real-estate agents, property managers. Memory holds 4 real-estate-agents products (below the 10 limit) and none for pool or property managers; concepts were chosen to avoid duplicates.

14 products, 7 software (50%). Stages {'build1': 5, 'build2': 5, 'build3': 4}. Scores self-assessed /40; all at or above 24.

**Note:** pool tools are admin/records only (no dosing or safety advice); real-estate and property-management tools use user-entered rules and are not legal or accounting advice.

| id | stage | type | name | USD | PKR | score | conf | concept |
|---|---|---|---|---|---|---|---|---|
| d20261209-D01 | build1 | xlsx | Pool Route Profit and Density Calculator | 25 | 7000 | 26 | medium | Route workbook that takes each stop's price, visit minutes, drive minutes, chemicals and equipment wear and shows profit per hour per account, the effect of dropping distant stops and an editable route-value estimate. |
| d20261209-D02 | build1 | html tool | Visit Proof Log and Customer Report | 25 | 7000 | 25 | medium | Phone-friendly visit log that records time, services done, chemicals added and your own test readings with a photo checklist and generates a customer-ready visit note, so skipped-visit disputes are answered from the record. |
| d20261209-D03 | build2 | html tool | Seasonal Booking and Churn Guard | 25 | 7000 | 25 | medium | Season board that tracks each customer through open, summer service, closing and winter, prompts closing bookings from the date you set and flags customers with no next visit booked. |
| d20261209-D04 | build3 | xlsx | Pool Repair and Equipment Quote Builder | 19 | 5320 | 24 | medium | Itemised quote sheet for pumps, motors and heaters with parts, labor and your markup, a repair-versus-replace check using a threshold you set and a comparison against public price ranges. |
| d20261209-D05 | build3 | docx | Service Agreement and Terms Pack for Pool Pros | 15 | 4200 | 24 | medium | Fill-in service agreement pack covering visit frequency, what is included, chemicals included or billed, weather skips, pump-off or vacation clause, price-change notice and cancellation notice. |
| d20261209-D06 | build1 | html tool | Transaction Deadline Tracker | 29 | 8120 | 27 | medium | Enter the acceptance date and your contract's day counts and the tracker builds every deadline, shows amber and red flags, and shifts dependent dates when a milestone like inspection completion moves. |
| d20261209-D07 | build2 | html tool | Open House Lead Grader and Seller Feedback Report | 19 | 5320 | 25 | medium | Open-house sign-in capture with hot/warm/cold grading, a timed follow-up queue and a one-page seller feedback report built from visitor comments. |
| d20261209-D08 | build2 | xlsx | Referral Fee Ledger | 15 | 4200 | 24 | medium | Ledger for referrals sent and received with fee percentage, brokerage share, status, expiry and payment tracking, so referral income and obligations are never kept in memory. |
| d20261209-D09 | build2 | html tool | Listing Prep Timeline and Seller Task Board | 19 | 5320 | 24 | medium | Board that starts from the listing date, schedules photos, inspections, repairs, staging and disclosures backwards over 60-90 days and shows the seller's task list and progress. |
| d20261209-D10 | build3 | xlsx | Prospecting Scorecard (Expired, FSBO, Circle) | 15 | 4200 | 24 | medium | Daily prospecting scorecard with source dropdowns (expired, FSBO, circle, open house, SOI), call outcomes, follow-up dates and conversion by source across a three-tab layout. |
| d20261209-D11 | build1 | xlsx | Owner Statement and Three-Way Reconciliation Sheet | 29 | 8120 | 26 | medium | Workbook that builds each owner's monthly statement from rent, fees and expenses and runs a three-way reconciliation of bank, book and ledgers so differences are explained before statements go out. |
| d20261209-D12 | build1 | html tool | Unit Turnover Make-Ready Board | 25 | 7000 | 26 | medium | Board showing every vacant unit's stage, days since notice and since move-out, vacancy cost per day from rent, vendor bookings and a final walkthrough gate before release to leasing. |
| d20261209-D13 | build2 | html tool | Vendor Compliance and COI Register | 19 | 5320 | 25 | medium | Vendor register with trade, insurance and licence expiry dates, status computed at assignment, a 'COI before keys' rule toggle and a work-order approval limit field per vendor. |
| d20261209-D14 | build3 | xlsx | Management Fee and Per-Door Profit Calculator | 19 | 5320 | 24 | medium | Pricing workbook that builds your fee schedule (percentage, flat, leasing, renewal, setup, markup) and shows per-door profit and break-even doors after software minimums and staff time. |

## Notes
- Evidence is WebSearch summaries only (no page fetches); sources and confidence in research-*.md. Overall medium to low-medium: pool, turnover and fee figures are vendor blogs and conflict (route multiples 6-15x, chemical costs $9-$80).
- Weakest (drop first if time is short): D10 Prospecting Scorecard, D05 Pool Terms Pack, D09 Listing Prep Board, D14 Management Fee Calculator, D04 Repair Quote Builder.
- Backfill candidates: pool route day sheet (printable), property manager inspection scheduler, agent open-house flyer/checklist pack.
- Real-estate and property-manager tools hold no jurisdiction rules: day counts, fees and notice periods are entered by the user.
- Blocked: forums for all three niches; Buildium/AppFolio primary pricing pages; state trust-account rules; independent churn data; green-pool recovery pricing.
