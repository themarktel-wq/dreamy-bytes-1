# Brief: PayPlan Compare (d20261203-A11)
- Lane A, niche: pet groomers. Type: html tool (software). Price USD 29 / PKR 8,120.
- Unique concept: runs a salon's real week of tickets through hourly, commission, greater-of and hourly-plus-bonus pay plans and shows pay and salon margin under each. Evidence (research-pet-groomers.md): G3, vendor and trade pages describing commission typically 40-60% (45-50% most common) with a "greater of" hourly floor, an article arguing commission-only no longer works, and a self-reported pay-site average around $17.33 per hour (2026). These appear only as an editable reference-notes box, never as defaults in any calculation; confidence medium-low.
- Persona: owner of a grooming salon with 1-5 employee groomers.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV/JSON export, print CSS.
- Spec followed: the plan's test numbers (30 h at 17.5 = 525; 50% of 1,000 = 500; greater-of 525; bonus 5 dogs over x 4 = 20) are in the core tests; sample is 2 groomers and 25 tickets.
- Deviations: the "per day" greater-of option uses a days-worked-per-week field; points-based bonuses were not built (bonus per dog over a threshold only).
