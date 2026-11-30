# Brief: Tech Pay and Productivity Calculator (d20261201-04)
- Niche: auto repair shops. Type: xlsx (not counted as software). Price USD 24 / PKR 6,720 (1 USD = 280 PKR).
- Unique concept: compares hourly, flat-rate and hybrid technician pay on the shop's own numbers, showing shop margin and tech earnings at different efficiency levels. Evidence A2, A3 per the plan (research-auto-repair-shops.md: technician shortage and efficiency/productivity as reported concerns; Med-Low confidence). No wage or efficiency benchmark from research is used in the workbook, per the build_spec "No market wage claims". Competitors named in the plan: generic sheets, Tekmetric reporting, industry guides.
- Persona: owner/manager. Pain: technician shortage and low pay perception; pay plans unclear.
- Build: tools/sheets (openpyxl) with expected-value checks recalculated by LibreOffice (`qa/build_xlsx.py`, `qa/verify.py`).
- Deviations from plan: added a fourth plan (flat rate with hourly guarantee) and crossover efficiencies.
