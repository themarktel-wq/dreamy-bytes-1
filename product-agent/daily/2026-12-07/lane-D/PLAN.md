# PLAN lane D, 2026-12-07

Niches (pool index 165-167, day_index 13): sign makers, locksmiths, glass and window installers. None had products in memory.

14 products, 7 software (50%). Stages {'build1': 5, 'build2': 5, 'build3': 4}. Scores self-assessed /40; all at or above 24.

**Locksmith rule:** quoting, work orders and records only; no lock-bypass or technical entry content; record rules are entered by the user.

| id | stage | type | name | USD | PKR | score | conf | concept |
|---|---|---|---|---|---|---|---|---|
| d20261207-D01 | build1 | html tool | Sign Quote Builder with Shop Rate | 29 | 8120 | 27 | medium | Line-item sign quote builder (face, substrate, illumination, design, installation, permit, waste) driven by your own shop rate and markup rules that shows the effective price per square foot and flags quotes below your floor. |
| d20261207-D02 | build1 | html tool | Proof Approval and Revision Tracker | 25 | 7000 | 26 | medium | Tracks each proof version, how the customer approved it (email, signature, reply text), who approved and when, counts revisions against the free allowance in your policy and starts the turnaround clock only at approval. |
| d20261207-D03 | build2 | xlsx | Vehicle Wrap and Fleet Quote Sheet | 19 | 5320 | 24 | medium | Workbook that quotes vehicle graphics by area, install hours and design hours with removal and fleet-discount options and an itemized per-vehicle quote, so wraps are priced from hours not guesses. |
| d20261207-D04 | build3 | xlsx | Material Waste and Yield Log | 15 | 4200 | 24 | medium | Job-level scrap log by material that turns your actual yield into a waste factor for quotes and shows monthly dollars lost to offcuts. |
| d20261207-D05 | build2 | html tool | Sign Permit and Install Tracker | 25 | 7000 | 25 | medium | Tracks each sign job's permit status (fee, submitted, approved, electrical contractor needed, inspection, expiry) and install booking so no sign goes up without a permit or after one lapses. |
| d20261207-D06 | build1 | html tool | Upfront Written Quote and Job Ticket | 25 | 7000 | 26 | medium | Phone-first itemized quote (service call, labor, parts, after-hours, travel) with a customer approval timestamp, a lock on the price unless the customer re-approves any change, and a printable invoice. |
| d20261207-D07 | build1 | xlsx | Locksmith Price List and Annual Increase Planner | 15 | 4200 | 25 | medium | Spreadsheet to build your price list from cost per job (drive time, fuel, parts, overhead), compare it to consumer price ranges and plan a 3-5% annual increase without losing margin. |
| d20261207-D08 | build2 | html tool | Work Order and ID Record Log | 19 | 5320 | 24 | medium | Work order log that records the type of ID checked, the service performed and signatures, with fields set up by you for your state's record rules and a retention reminder. |
| d20261207-D09 | build3 | xlsx | Key Control Register and Records Ownership Pack | 19 | 5320 | 24 | medium | Register for commercial key control (who holds which key, issued and returned dates, audits) plus a fill-in clause sheet that settles who owns key records and where bitting schedules are stored. |
| d20261207-D10 | build1 | xlsx | Window Job Quote and Margin Calculator | 19 | 5320 | 25 | medium | Per-opening workbook that prices glass, units, labor, setup and permit, shows job margin versus your bid margin and penalizes small jobs automatically. |
| d20261207-D11 | build2 | html tool | Special-Order and Lead-Time Tracker | 25 | 7000 | 25 | medium | Tracks every special-order unit from order to delivery with the lead time confirmed in writing, a buffer you set, backup supplier notes and customer update messages when dates slip. |
| d20261207-D12 | build2 | html tool | Warranty and IGU Claim Tracker | 19 | 5320 | 24 | medium | Tracks sealed-unit and glass breakage claims with the supplier's terms (period, exclusions, labor not covered), photo checklist, claim steps, outcome and the cost you absorbed. |
| d20261207-D13 | build3 | docx | Site Measure and Survey Checklist Pack | 15 | 4200 | 24 | medium | Printable per-opening measure sheet and survey checklist (sizes, wall depth, existing frame, access, hidden damage notes, photos list) with a hidden-damage change-order form. |
| d20261207-D14 | build3 | docx | Deposit, Progress Payment and Change Order Pack | 19 | 5320 | 24 | low-medium | Fill-in pack with a payment schedule builder, change order form, final inspection sign-off and a jurisdiction notes page where you record your own deposit and cancellation rules. |

## Notes
- Evidence is WebSearch summaries only (no page fetches); sources and confidence in research-*.md. Overall medium to low-medium: pricing sources conflict (markup 30% to 100%, deposits 10% to 40%) and many sites are vendor blogs.
- Weakest (drop first if time is short): D14 Deposit and Payment Pack (low-medium), D09 Key Control Register, D12 Warranty Claim Tracker, D13 Site Measure Pack, D04 Waste Log.
- Backfill candidates: sign shop installation crew day sheet, locksmith missed-call follow-up n8n flow, glass shop emergency board-up quote sheet.
- Deliberately excluded: lock-picking or bypass content, key-code generation, code-compliance advice for glazing, and anything that stores full ID numbers.
- All tools take the user's own rates and local rules; reference ranges are labelled examples with sources.
- Blocked: Reddit/forum threads; vinyl price index; locksmith margin data; window-specific margin benchmarks; Google LSA costs.
