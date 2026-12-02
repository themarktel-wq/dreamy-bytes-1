# Brief: Fuel Shock Break-Even Sheet for Delivery Riders (d20261203-A04)
- Lane A, niche: courier and delivery riders. Type: xlsx (not software). Price USD 19 / PKR 5,320.
- Unique concept: a sheet where the rider types today's petrol price and sees break-even deliveries per day, the payout per delivery needed, and a what-if for further petrol rises. Evidence (research-courier-delivery-riders.md): K5, news reports of Pakistani riders saying fuel spend and take-home changed sharply after petrol price rises (anecdotal, Med-Low); K2, a vendor-run survey on fuel cutting earnings (Med-Low). No figure from these is used as data in the workbook: sample inputs are labelled illustrative.
- Persona: motorbike delivery riders and rider-fleet owners in Pakistan and similar markets.
- Build: tools/sheets (openpyxl) with expected-value checks recalculated by LibreOffice (`qa/build_xlsx.py`, `qa/verify.py`).
- Deviations from plan: bonus is counted only when the target deliveries are reached; added a "target daily take-home" input and a "required payout for target take-home" output.
