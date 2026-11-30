# Brief: Garment Ticket and Unclaimed Tracker (d20261201-05)
- Niche: dry cleaners. Type: html tool (software). Price USD 29 / PKR 8,120 (1 USD = 280 PKR).
- Unique concept: counter-top ticket log with an unclaimed-days countdown using the shop's own holding period. Evidence D3, D2 (research-dry-cleaners.md): lost items are a cited consumer complaint and unclaimed-garment holding periods vary by state (Low-Med confidence); one operator's loss figure is a single anecdote and is NOT used in the product. Competitors named in the plan: CleanCloud, Quick Dry Cleaning Software, Comca Cleaner POS (subscription POS systems; this is a single-purpose offline tool). Overlap check: the plan notes repair-shop "Pickup Nudge" automation covers reminders for another niche; this product has no reminder automation.
- Persona: small dry cleaner / wash-and-fold owner. Pain: lost-item arguments; unclaimed garments on the rack.
- Build: single-file index.html, pure JS, localStorage, CSV/JSON export, print CSS.
- Spec followed: days_unclaimed = today - ready_date; flag at the user-set limit; README says holding periods and disposal rules vary by state and are not legal advice.
- Deviations from plan: added a "near the limit" warning threshold and a past-due flag.
