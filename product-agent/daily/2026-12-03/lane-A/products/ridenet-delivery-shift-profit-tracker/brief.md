# Brief: RideNet (d20261203-A01)
- Lane A, niche: courier and delivery riders. Type: html tool (software). Price USD 29 / PKR 8,120.
- Unique concept: shift log that nets fuel, a user-chosen vehicle cost per distance unit and app fees out of gross pay and shows true profit per hour and per distance for each app, weekday and week. Evidence (research-courier-delivery-riders.md): K2 vendor-run survey on fuel reducing earnings (Med-Low), K3 vendor blogs citing costs as 20-30% of gross (no audited data), K4 mileage-rate guides vary, so the product only shows an editable blank reference box and gives no tax advice, K5 Pakistan rider anecdotes on fuel spend. No percentage from these sources is used in the product.
- Persona: solo courier or delivery rider, US/UK/Pakistan. Pain: advertised pay hides fuel, wear and fees.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV/JSON export.
- Spec followed: all fields and calculations from plan.json; spec test (4 h, 52 gross, 6 fees, 60 km at 15 km/l and 3.5/l, 0.1/km -> net 26, 6.5/h, 0.433/km) is in the core tests.
- Deviations: none of substance; added a live preview and an edit mode.
