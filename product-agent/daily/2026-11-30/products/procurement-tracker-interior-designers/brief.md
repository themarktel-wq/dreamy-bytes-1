# Brief: Procurement Tracker for Interior Designers (d20261130-07)
- Niche: interior designers. Type: html tool (software). Price USD 35 / PKR 9,800 (1 USD = 280 PKR).
- Unique concept: per-project order board with vendor, deposit/balance, lead time, promised ETA, tracking number and overdue flags, plus a copy-ready client update and vendor follow-up. Evidence I4, I2 from the plan (see research notes in the daily folder). Competitors named in the plan: Studio Designer, Houzz Pro, Mydoma (broad suites; this is a single-purpose offline tool).
- Persona: solo interior designer. Pain: where is the sofa; orders tracked by one person in email.
- Build: single-file index.html, pure JS, localStorage, CSV/JSON export.
- Spec followed: eta = ordered + lead_time; overdue = today > eta and status not received (also not cancelled or planned).
- Deviations from plan: a "promised ETA" field overrides the calculated ETA; a vendor follow-up message was added to the overdue list.
