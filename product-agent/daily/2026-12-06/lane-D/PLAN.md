# PLAN lane D, 2026-12-06

Niches (pool index 153-155, day_index 12): bed-and-breakfast hosts, camping site owners, visa-help desks (admin only). None had products in memory.

14 products, 7 software (50%). Stages {'build1': 5, 'build2': 5, 'build3': 4}. Scores self-assessed /40; all at or above 24.

**Visa-desk rule:** admin trackers and templates only; no immigration or legal advice, no outcome or approval claims; checklists are blank/'copy from official source'.

| id | stage | type | name | USD | PKR | score | conf | concept |
|---|---|---|---|---|---|---|---|---|
| d20261206-D01 | build1 | xlsx | Room Revenue and Channel Take-Home Sheet | 19 | 5320 | 25 | medium | Monthly workbook that computes occupancy, ADR and RevPAR for your rooms and shows what each booking channel (direct, OTA, directory) really leaves after commission, with a direct-booking shift what-if. |
| d20261206-D02 | build1 | html tool | Cancellation and Deposit Policy Builder | 19 | 5320 | 26 | medium | Build your cancellation, deposit and no-show rules as tiers, then type any booking and cancellation date to see the exact fee, and keep a ledger of deposits held, kept and refunded. |
| d20261206-D03 | build2 | html tool | Breakfast Cost and Dietary Planner | 19 | 5320 | 24 | medium | Enter guest count and each guest's dietary flags and get tomorrow's prep list, breakfast cost per guest and per night, and breakfast cost as a percentage of the room rate. |
| d20261206-D04 | build3 | docx | Guest Message Timeline Pack | 15 | 4200 | 24 | medium | Fill-in pack of pre-arrival messages (confirmation, planning message about a week out, access instructions 2-3 days out, day-before, post-stay) with a timing sheet and a one-page FAQ answering the questions guests repeat. |
| d20261206-D05 | build2 | html tool | Lodging Tax and License Calendar | 25 | 7000 | 26 | medium | Rule-neutral tracker where you enter your own tax rate, filing frequency and licence dates; it totals taxable receipts per period, shows due dates and keeps a booking-to-return audit trail. |
| d20261206-D06 | build1 | xlsx | Site Rate Card and Seasonal Pricing Planner | 19 | 5320 | 25 | medium | Workbook that builds a rate card by site type and season with weekend uplift, holiday minimum stays and weekly discount, then projects revenue for each pricing change before you publish it. |
| d20261206-D07 | build2 | xlsx | Camp Store Margin and Reorder Sheet | 15 | 4200 | 24 | low-medium | Store sheet for ice, firewood, propane and snacks showing margin per item, sales per occupied site-night, reorder points and a season-end keep/drop list. |
| d20261206-D08 | build1 | html tool | Site Grid and No-Show Release Board | 29 | 8120 | 26 | medium | Visual site-by-night grid with arrivals, departures and overstays, a no-show release rule you set (release after N days), and a cancellation-fee calculator based on your policy. |
| d20261206-D09 | build2 | html tool | Season Opening, Closing and Maintenance Planner | 19 | 5320 | 25 | medium | Asset-by-asset maintenance log with frequency, owner and next-due date plus editable opening and closing checklists with a countdown to season start. |
| d20261206-D10 | build3 | docx | Seasonal Staff Onboarding and Shift Pack | 15 | 4200 | 24 | medium | Printable pack for seasonal staff with a cross-training matrix (front desk, grounds, store, housekeeping), day-one checklist, shift handover sheet and opening/closing duties. |
| d20261206-D11 | build1 | html tool | Case Document Checklist and Status Board | 29 | 8120 | 25 | medium | Per-case checklist board where you paste the official document list for a visa category once, then tick items, flag missing or mismatched details (name, passport number, date of birth) and see which files are stuck or near their deadline. |
| d20261206-D12 | build3 | xlsx | Fee Separation and Receipt Ledger | 15 | 4200 | 24 | medium | Ledger that keeps official or embassy fees, your service fee and optional add-ons on separate lines per client, issues a numbered receipt and tracks installments, balances and any refund under the policy you wrote. |
| d20261206-D13 | build2 | html tool | Passport and Document Custody Log | 19 | 5320 | 24 | medium | Check-in/check-out log for original documents held for clients with location, who received and returned, signature lines to print and an overdue-held alert so nothing is lost or kept too long. |
| d20261206-D14 | build3 | docx | Client Intake, Scope and No-Guarantee Terms Pack | 19 | 5320 | 24 | medium | Fill-in pack with a client intake sheet, plain-language scope of services (what the desk does and does not do, when to refer to a licensed attorney), fee disclosure, no-guarantee statement and a complaint/refund policy page for you to complete. |

## Notes
- Evidence is WebSearch summaries only (no page fetches); sources and confidence in research-*.md. Overall low-medium to medium: many benchmarks are vendor blogs and conflict (B&B occupancy 20% to 80%).
- Weakest (drop first if time is short): D07 Camp Store Margin Sheet (audited margin data missing), D10 Seasonal Staff Pack, D13 Passport Custody Log, D12 Fee Ledger, D03 Breakfast Planner.
- Backfill candidates: B&B housekeeping turnover checklist pack, campground event/group booking quote sheet, visa desk appointment and follow-up tracker.
- Deliberately excluded: anything predicting visa approval, advising on eligibility, drafting applications or letters, or comparing countries' rules.
- Tax and rate tools use user-entered rules only; no jurisdiction rules built in.
- Blocked: owner forums for all three niches; paywalled ABBA/STR/ARVC data; current visa processing times; agent commission norms.
