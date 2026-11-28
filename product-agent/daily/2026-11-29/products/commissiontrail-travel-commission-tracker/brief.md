# Brief: CommissionTrail (d20261129-08)
- Niche: travel advisors. Type: html tool (software). Price USD 35 / PKR 9,800 (1 USD = 280 PKR).
- Unique concept: tracks every booking's expected commission, expected pay window and status with an ageing report and ready-to-send supplier follow-up messages. Evidence T2 (research-travel-advisors.md): travel-press and vendor sources describe unpaid or discrepant commissions (vendor estimate >40%; one agent chasing up to 20 hours a month, 2023), payments months after booking without notification, quoted rates often excluding taxes and fees (Med-Low). T3: advisor software such as Travefy ~$31-39/month (Low-Med).
- Persona: home-based independent advisor. Pain: commissions arrive months later; unpaid or short-paid; spreadsheets break.
- Build: single-file index.html, pure JS, localStorage, CSV/JSON export.
- No commission rates or supplier terms are assumed; no recovery promised. Deviations from plan: supplier pay lag table plus per-booking override; ageing buckets; supplier summary and monthly table; one follow-up message per supplier.
