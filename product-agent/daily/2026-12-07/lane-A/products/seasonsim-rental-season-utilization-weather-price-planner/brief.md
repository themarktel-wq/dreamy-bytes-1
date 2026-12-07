# Brief: SeasonSim (d20261207-A06)
- Lane A, niche: boat and kayak rentals. Type: html tool (software). Price USD 35 / PKR 9,800.
- Unique concept: season model by day type (weekday, weekend, holiday) with the operator's own utilization, weather-lost days (global or by month), tiered prices and costs, giving revenue, profit, break-even utilization, a sensitivity table and a price-tier what-if.
- Evidence (research-boat-kayak-rentals.md): B3 and B1; vendor guidance of 20-40% margins and utilization above 75% appears only as an unverified reference box and is not used in any calculation or default.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV export, JSON backup and restore, print layout.
- Spec followed: fleet types with prices and costs, season calendar counts from dates and a holiday list, utilization per day type, weather loss with optional month override, length mix, staff cost per day, break-even utilization = fixed / (contribution per craft-day at 100%), sensitivity table, price tier what-if, hand-checked tests (10 kayaks, 120 days, 55%).
- Deviations: fixed cost is charged for a user-set number of months; staff cost is charged on open days; one rental per rented craft-day (documented in Help); the what-if takes the operator's own guess of the change in rentals.
