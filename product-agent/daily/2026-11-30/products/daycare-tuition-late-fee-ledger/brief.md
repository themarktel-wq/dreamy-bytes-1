# Brief: Daycare Tuition Ledger (d20261130-01)
- Niche: home daycare. Type: html tool (software). Price USD 25 / PKR 7,000 (1 USD = 280 PKR).
- Unique concept: payment-neutral weekly tuition ledger applying the provider's own written rules (per-minute late pick-up fee, late-payment fee, absence credits) with a printable family statement. Evidence C3 (research-home-daycare.md): contract practices include a late pick-up fee per minute after a set time, a fixed late-payment fee, prepayment and reduced fees for sick days (template sources); C2: competing software is cheap or free (Procare Home $25/mo, Digital Childcare free starter, MyKidReports free up to 5 children, etc.), so value is the rule engine and statements, not price (Med). C1: home provider numbers are declining (context only).
- Persona: home daycare provider (3-8 children). Pain: chasing tuition; arguments about late pick-ups.
- Build: single-file index.html, pure JS, localStorage, CSV/JSON export.
- No legal text is built in; README says fees must match the signed contract and licensing rules.
- Deviations from plan: weekly tuition is generated from the first week of care; the late-payment fee uses a cumulative paid-by-grace-date rule, documented in the README and Help.
