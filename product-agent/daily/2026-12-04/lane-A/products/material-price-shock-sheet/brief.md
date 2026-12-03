# Brief: Material Price Shock Sheet (d20261204-A02)
- Lane A, niche: Etsy-style craft sellers. Type: xlsx (not software). Price USD 24 / PKR 6,720.
- Unique concept: bill-of-materials sheet where changing a supplier price re-costs every product that uses it and lists the products that fall below the maker's target margin with the price each would need. Evidence (research-etsy-style-craft-sellers.md): E3, craft pricing guides noting labour and overhead are underestimated, a keystone rule of thumb (wholesale = 2 x cost) and a candle example where materials of about $3 can hide a true cost of $7-9 (tool-vendor blogs, medium-low); the keystone rule appears only as a reference column. Differs from the farmers-market price calculator in the 2026-12-02 batch: this is a BOM plus shock re-costing across products.
- Persona: maker with 10-60 products and 20-100 materials.
- Build: tools/sheets (openpyxl) with expected-value checks recalculated by LibreOffice (`qa/build_xlsx.py`, `qa/verify.py`).
- Spec followed: Materials / Recipes / Products / Costing / Shock sheets, helper columns instead of dynamic arrays, the plan's candle check (wax 2.00 + wick 0.30 + jar 1.50 + labour 3.00 = 6.80 before overhead and packaging).
- Deviations: up to three simultaneous shocks; the reprice list includes products already below target before the shock and counts the newly affected ones separately.
