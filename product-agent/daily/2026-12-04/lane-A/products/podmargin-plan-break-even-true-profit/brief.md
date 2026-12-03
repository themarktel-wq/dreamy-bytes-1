# Brief: PODMargin (d20261204-A06)
- Lane A, niche: print-on-demand sellers. Type: html tool (software). Price USD 35 / PKR 9,800.
- Unique concept: POD pricing tool comparing providers or plan tiers on the seller's real monthly orders, with break-even orders for a paid plan and true profit per sale including shipping, marketplace fees, ads and remakes. Evidence (research-print-on-demand-sellers.md): P1, vendor guides quoting typical POD margins of roughly 20-40% and noting calculators omit ads, returns and remakes (vendor sources, medium-low); P2, 2026 provider plan prices and a same-garment base-cost test (Printful 7.25, Printify free 8.11, Printify Premium 6.04), with conflicting plan prices. These appear only as editable example defaults labelled "verify current price", and the margin range only in an editable notes box.
- Persona: Etsy/Shopify POD seller with 20-500 orders a month.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV/JSON export.
- Spec followed: the plan's test (tee 24.99, base 8.11 free vs 6.04 paid, fee 29 -> break-even ceil(29 / 2.07) = 15 orders) and the net-per-sale and remake formulas are in the core tests.
- Deviations: the sample uses a 39 plan fee (so 19 orders with the sample's 3% remake allowance); base cost is entered per product and plan; "wins below N orders" state added for cheaper plans that earn less per sale.
