# PLAN lane D, 2026-12-05

Niches (pool index 141-143, day_index 11): physiotherapy clinics (admin only), optical shops, pharmacy front-desk admin. None had products in memory.

14 products, 7 software (50%). Stages {'build1': 5, 'build2': 5, 'build3': 4}. Scores self-assessed /40; all at or above 24.

**Medical-adjacent rule:** admin trackers and templates only. No clinical, dispensing, prescription or legal advice, no health data stored (IDs/initials only), not compliance tools.

| id | stage | type | name | USD | PKR | score | conf | concept |
|---|---|---|---|---|---|---|---|---|
| d20261205-D01 | build1 | html tool | Authorized Visits Countdown Board | 29 | 8120 | 27 | medium | Front-desk board listing each patient ID with authorized visits, visits used and authorization end date, sorted by who runs out first, with a re-authorization request due date so no visit is delivered unauthorized. |
| d20261205-D02 | build1 | xlsx | Missed Visit Cost and Policy Sheet | 15 | 4200 | 25 | medium | Workbook that turns your own booked, attended, late-cancel and no-show counts and average collected per visit into lost revenue per month, then models a notice window and fee policy to see break-even fee and reminder impact. |
| d20261205-D03 | build2 | html tool | Dropout Early-Warning and Rebooking Board | 25 | 7000 | 25 | medium | Tracks visits attended vs prescribed per patient ID, flags patients leaving without a next appointment or missing consecutive visits using risk rules you edit, and prepares a call-back list and message templates. |
| d20261205-D04 | build3 | html tool | Referral Source and Leakage Tracker | 25 | 7000 | 24 | medium | Logs every enquiry by source (physician, website, phone, walk-in, other clinic), tracks it from received to scheduled to attended, and shows conversion, leakage and average visits per source. |
| d20261205-D05 | build2 | xlsx | Cash-Pay Package and Membership Pricer | 19 | 5320 | 24 | medium | Workbook that prices single sessions, evaluation, 5/10/24-visit packages and monthly memberships from your cost per hour and shows margin per visit, prepaid discount depth and cash received upfront. |
| d20261205-D06 | build1 | html tool | Remake and Lab Scorecard | 29 | 8120 | 26 | medium | Logs each remake or redo with a reason code (measurement, transcription, warranty, lab error, non-adapt) and shows the remake rate and cost per lab and per staff member against thresholds you set. |
| d20261205-D07 | build2 | html tool | Uncollected Eyewear and Pickup Reminder Board | 25 | 7000 | 24 | medium | Ageing board for finished glasses waiting on the shelf with deposit held, reminder steps due today, and cash tied up by age so staff chase the right orders. |
| d20261205-D08 | build3 | xlsx | Frame Board Markup and Turn Sheet | 19 | 5320 | 24 | low-medium | Spreadsheet listing each frame with cost, markup multiple, price, date received and sales so you see turns, days on board, dead stock and margin by vendor. |
| d20261205-D09 | build2 | xlsx | Capture Rate and Second-Pair Tracker | 15 | 4200 | 24 | medium | Weekly workbook for prescriptions given vs filled in-house, multi-pair rate and revenue per patient, by staff member, with the 60% capture figure shown only as a labelled reference. |
| d20261205-D10 | build3 | docx | Warranty and Protection Plan Policy Pack | 15 | 4200 | 24 | medium | Fill-in policy pack separating the defect warranty from an optional accidental-damage plan, with second-pair rules, exclusions, receipt wording and a counter sign. |
| d20261205-D11 | build1 | html tool | Will-Call Shelf Ageing Tracker | 25 | 7000 | 25 | medium | Tracks waiting bags by bag number and date only, shows days waiting against your own return-to-stock deadline, lists who to nudge today and reports abandonment rate. |
| d20261205-D12 | build2 | html tool | Delivery Run Sheet and Cost Log | 25 | 7000 | 24 | medium | Plans daily delivery runs by stop, logs delivered/failed/reattempt with timestamps and computes cost per delivery against the fee you charge. |
| d20261205-D13 | build1 | xlsx | Front-End Margin and Reorder Sheet | 15 | 4200 | 24 | low-medium | Spreadsheet for OTC and front-store lines showing margin per category against the 2014 Hamacher reference (labelled), reorder points, dead stock and cash tied up on the shelf. |
| d20261205-D14 | build3 | docx | Front Desk Onboarding and Task Pack | 19 | 5320 | 24 | low-medium | Printable 30-60-90 day plan for new front-end staff with opening/closing checklists, customer-service scripts and a flu-clinic admin planner; clinical competencies are left to the pharmacist and board logbooks. |

## Notes
- Evidence is WebSearch summaries only (no page fetches); sources and confidence in research-*.md. Overall low-medium to medium: many sources are vendor blogs or dated (optical markup 2008, front-end margin 2014).
- Weakest (drop first if time is short): D08 Frame Board Markup Sheet, D13 Front-End Margin Sheet, D14 Front Desk Onboarding Pack, D04 Referral Tracker, D12 Delivery Run Sheet.
- Backfill candidates: physiotherapy equipment inspection and cleaning log (xlsx/docx), pharmacy flu-clinic booking sheet, optical frame-board display planner.
- Dropped: any product touching prescriptions, drug names, controlled-substance logs, clinical documentation or HIPAA claims.
- Every tool: no PHI fields; warning banner; user supplies thresholds; benchmarks labelled with source and year.
- Blocked: Reddit/forum threads for all three niches; paywalled optical benchmark reports; no US optical software prices; no private-practice PT no-show benchmark.
