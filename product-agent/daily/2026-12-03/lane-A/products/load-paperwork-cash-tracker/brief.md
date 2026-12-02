# Brief: Load Paperwork and Cash Tracker (d20261203-A09)
- Lane A, niche: logistics dispatchers. Type: xlsx (not software). Price USD 24 / PKR 6,720.
- Unique concept: one workbook showing each load's paperwork status, days since invoice, expected cash with an optional factoring fee, an overdue list and per-broker average days to pay. Evidence (research-logistics-dispatchers.md): L6, late payment and factoring commentary (a small-business survey on late payments, factoring averaging roughly 2-3% in one commentary, forum anecdotes; Low-Med confidence). No fee or terms from research are used: the factoring fee percent is blank by default per the build spec.
- Persona: small carrier or dispatcher handling paperwork for 1-10 trucks.
- Build: tools/sheets (openpyxl) with expected-value checks recalculated by LibreOffice (`qa/build_xlsx.py`, `qa/verify.py`).
- Deviations from plan: an editable As-of date cell (blank = TODAY()) so sample results are stable and verifiable; aging uses days since invoice with editable 30/45/60 limits; added a past-terms view.
