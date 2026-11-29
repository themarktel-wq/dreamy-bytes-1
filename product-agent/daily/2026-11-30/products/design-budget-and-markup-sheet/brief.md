# Brief: Design Budget and Markup Sheet (d20261130-10)
- Niche: interior designers. Type: xlsx (not counted as software). Price USD 24 / PKR 6,720 (1 USD = 280 PKR).
- Unique concept: per-item sheet showing trade cost, discount, markup, client price and margin, with project total, category summary against a client budget and a deposit schedule. All percentages are user-entered. Evidence I3 from the plan is Low (no markup or discount survey was found), so no percentage from research is used anywhere. Competitors named in the plan: generic Etsy design sheets, Houzz Pro estimates, Mydoma.
- Persona: solo interior designer. Pain: pricing inconsistent across items.
- Build: tools/sheets (openpyxl) with expected-value checks recalculated by LibreOffice (`qa/build_xlsx.py`, `qa/verify.py`).
- Spec followed: no default markup percentages (sample values are labelled fictional; one sample line has a blank markup to demonstrate the flag).
- Deviations from plan: added a "spread between highest and lowest line margin" figure and a check for lines outside the listed categories.
