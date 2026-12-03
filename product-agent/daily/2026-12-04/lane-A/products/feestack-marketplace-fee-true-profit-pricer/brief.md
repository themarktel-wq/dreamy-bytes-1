# Brief: FeeStack (d20261204-A01)
- Lane A, niche: Etsy-style craft sellers. Type: html tool (software). Price USD 29 / PKR 8,120.
- Unique concept: per-listing pricer that stacks marketplace fees and costs, shows net profit per order, the price for a target margin and the fixed-fee squeeze on small orders. Evidence (research-etsy-style-craft-sellers.md): E1, Etsy US fees per third-party 2026 guides ($0.20 listing, 6.5% transaction, 3% + $0.25 processing, 15% offsite ads capped at $100; sources disagree on opt-out rules; verify on the fee page); E3, craft pricing guides noting labour is underestimated. Fee numbers are only editable example defaults in the Fee profile, labelled for verification.
- Persona: part-time maker selling on Etsy-style marketplaces.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV/JSON export.
- Spec followed: the plan's example (price 30: fees 0.20 + 1.95 + 1.15 = 3.30; offsite +4.50) and the closed-form price-for-margin consistency check (plugging back gives the target within 1e-9) are in the core tests.
- Deviations: the offsite-ads share defaults to 0% in the sample (the table also shows the net if it applied); refund reserve is a percent of the order total.
