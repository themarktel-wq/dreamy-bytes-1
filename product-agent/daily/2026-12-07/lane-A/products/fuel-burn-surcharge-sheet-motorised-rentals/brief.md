# Brief: Fuel Burn and Surcharge Sheet for Motorised Rentals (d20261207-A09)
- Lane A, niche: boat and kayak rentals. Type: xlsx (not software). Price USD 19 / PKR 5,320.
- Unique concept: fuel cost per rental hour from the operator's own measured burn and today's fuel price, margin now vs baseline, price or surcharge needed to hold a target margin, break-even fuel price, a fuel scenario table and a fuel purchase log that checks real burn.
- Evidence: B3 (research-boat-kayak-rentals.md): fuel price swings flagged as a risk. No fuel price, burn rate or benchmark figure is used in the product.
- Build: openpyxl via tools/sheets/xl.py; sheets Start Here, Inputs, Log, Calc, Scenarios. Independent Python expected values in qa/checks.json; recalculated with LibreOffice by qa/verify.py.
- Deviations from the spec: the separate Instructions sheet is folded into Start Here; fuel price now and baseline are global (one pair for all craft) rather than per craft; the Log sheet comes before Calc in tab order.
