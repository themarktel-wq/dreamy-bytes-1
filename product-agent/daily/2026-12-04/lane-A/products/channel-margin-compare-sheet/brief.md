# Brief: Channel Margin Compare (d20261204-A05)
- Lane A, niche: Etsy-style craft sellers. Type: xlsx (not software). Price USD 24 / PKR 6,720.
- Unique concept: one spreadsheet showing net profit per unit for the same product on a marketplace, an own web shop, a craft fair and wholesale, with each channel's fees, shipping, booth share and ads, so the maker knows where to push each product. Evidence (research-etsy-style-craft-sellers.md): E1, third-party marketplace fee guides (examples, verify on the fee page); E3, craft pricing guidance incl. the keystone convention (wholesale about half of retail), used only as an editable default; E4, craft-fair guidance (booth fees, card fees of roughly 2.6% + $0.10, common mistake of counting only the booth fee). All fee numbers are labelled examples. Differs from the memory xlsx-05 Etsy seller profit tracker: this compares channels per product.
- Persona: maker selling the same products through several channels.
- Build: tools/sheets (openpyxl) with expected-value checks recalculated by LibreOffice (`qa/build_xlsx.py`, `qa/verify.py`).
- Spec followed: the plan's check (price 30, COGS 8, marketplace fees 3.30 -> 18.70; wholesale 15 - 8 = 7) is verified.
- Deviations: added a share-of-sales-paid-by-card input, rank columns and a Summary sheet.
