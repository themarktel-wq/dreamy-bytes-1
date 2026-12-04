# Brief: Course Launch Math Sheet (d20261205-A02)
- Lane A, niche: course creators. Type: xlsx (not software). Price USD 24 / PKR 6,720.
- Unique concept: launch planner where the creator types their own list size and conversion guesses, ad spend, price, refund rate and platform fees and sees sales, revenue, profit and the break-even conversion in worst / likely / best scenarios, with no invented benchmarks. Evidence (research-course-creators.md): C2 platform fee context only (conflicting affiliate blog figures, not used as defaults); the plan marks confidence low and says defaults must be blank or illustrative. All sample numbers are labelled ILLUSTRATIVE.
- Persona: creator planning a course or cohort launch.
- Build: tools/sheets (openpyxl) with expected-value checks recalculated by LibreOffice (`qa/build_xlsx.py`, `qa/verify.py`).
- Spec followed: Inputs / Scenarios / Calc sheets, payment-plan cash timing, break-even buyers and conversion, three expected-value checks (price 300, 100 buyers, 8% refunds, fee 5%).
- Deviations: refund rate sits in the scenario columns; the cash timing table is simplified (refunds paid back at the end of the refund window).
