# Brief: Effective Labor Rate Tracker (d20261201-01)
- Niche: auto repair shops. Type: html tool (software). Price USD 35 / PKR 9,800 (1 USD = 280 PKR).
- Unique concept: tracks posted vs effective labor rate, hours sold vs hours worked and lost-time reasons so the owner sees where the posted rate leaks. Evidence A3 (research-auto-repair-shops.md): a trade survey reports many shops raising labor rates and cost/profitability pressure, with efficiency and productivity as reported measures (quant, Med-Low confidence); A4 per the plan. No survey percentage is used inside the product. Competitors named in the plan: Tekmetric, Shop-Ware, AutoLeap (full shop systems; this is a single-purpose offline tool).
- Persona: owner-operator of a 2-4 bay shop. Pain: busy but not profitable; posted rate is not the earned rate.
- Build: single-file index.html, pure JS, localStorage, CSV/JSON export, print CSS.
- Definitions follow the plan's build_spec and are labelled in the README and Help as common shop terms to check against the owner's own system.
- Deviations from plan: added a "realized rate per billed hour" figure and an editable reason list.
