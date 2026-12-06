# Brief: First90 (d20261206-A06)
- Lane A, niche: elderly-care agencies (admin only). Type: html tool (software). Price USD 29 / PKR 8,120.
- Unique concept: tracks each new caregiver through the agency's own first-90-days steps, flags who has stalled or gone quiet, and shows the agency's own turnover rate and cost of a departure from figures it enters. Evidence (research-elderly-care-agencies.md): H2, vendor and secondary sources say many caregivers leave early; these are not verified and no figure is used in the product or presented as a target.
- Persona: owner or office coordinator of a private-pay home-care agency.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV import and export, JSON backup.
- Spec followed: caregivers, editable milestone list, per-caregiver checklist with dates, stall flag, last-contact and no-contact flag, early exits by week of tenure, turnover = separations / average headcount, cost per departure from user-entered figures, copyable templates, tests on a 12-caregiver fixture.
- Deviations: average headcount is defined as (roster on the first day + roster remaining after the last day) / 2 and is documented in Help; "early exit" window (default 90 days) is a setting; separated caregivers without an end date are not counted and are reported.
