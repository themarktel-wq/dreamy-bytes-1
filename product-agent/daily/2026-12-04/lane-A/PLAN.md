# PLAN 2026-12-04 lane A

Niches (pool rule, day_index 10, lane A, pool[120..122]): Etsy-style craft sellers, print-on-demand sellers, dropshipping stores.

14 products planned, 9 software (64%). Stages: build1 5, build2 5, build3 4. Evidence is mostly vendor blogs and tool-seller pages; Etsy's own 10-K (E2) is the only high-confidence source. Scores are self-assessed /40. Prices: USD with PKR at 280 per USD.

| id | stage | type | name | USD | PKR | score | conf |
|---|---|---|---|---|---|---|---|
| d20261204-A01 | build1 | html | FeeStack: Per-Order Marketplace Fee and True Profit Pricer | 29 | 8,120 | 27 | medium |
| d20261204-A02 | build1 | xlsx | Material Price Shock Sheet: Which Products Fall Below Margin? | 24 | 6,720 | 26 | medium |
| d20261204-A03 | build2 | html | LineSheet: Wholesale Price List and Order Form Builder | 29 | 8,120 | 26 | medium |
| d20261204-A04 | build3 | html | CustomQuote: Commission Quote, Deposit and Revision Tracker | 29 | 8,120 | 24 | low |
| d20261204-A05 | build1 | xlsx | Channel Margin Compare: Marketplace vs Own Shop vs Fair vs Wholesale | 24 | 6,720 | 25 | medium |
| d20261204-A06 | build1 | html | PODMargin: Plan Break-Even and True Profit per Design | 35 | 9,800 | 27 | medium |
| d20261204-A07 | build2 | html | DesignLedger: Asset Licence and Trademark Check Log for POD Designs | 29 | 8,120 | 26 | medium |
| d20261204-A08 | build2 | xlsx | POD Design Test Tracker: Keep, Fix or Kill by Numbers | 24 | 6,720 | 24 | low |
| d20261204-A09 | build3 | html | ReprintLog: POD Defect, Remake and Provider Claim Tracker | 29 | 8,120 | 24 | low |
| d20261204-A10 | build3 | xlsx | POD Monthly P&L by Platform Sheet | 24 | 6,720 | 24 | medium |
| d20261204-A11 | build1 | html | DropMath: Break-Even ROAS, Returns and Contribution Calculator | 29 | 8,120 | 27 | medium |
| d20261204-A12 | build2 | html | VerifyDesk: COD Order Verification and RTO Tracker | 35 | 9,800 | 26 | medium |
| d20261204-A13 | build2 | xlsx | Dropship Supplier Scorecard Sheet | 24 | 6,720 | 25 | medium |
| d20261204-A14 | build3 | n8n | Late Order Update Flow: Tracking Check and Customer Message | 39 | 10,920 | 25 | low |

## Notes
- Low-confidence plans (build last or drop first): A04 CustomQuote, A08 POD Design Test Tracker, A09 ReprintLog, A14 Late Order Update Flow.
- Overlap checks: memory xlsx-05 (Etsy seller profit tracker) is a log; A01 is a per-listing pricer and A05 a channel compare. A02 differs from farmers-market d20261202-B02 (BOM shock re-costing). A12 (pre-dispatch verification, RTO) differs from d20261203-A03 (rider cash settlement). No craft-fair booth tracker planned because d20261202-B03/B04 cover it.
- Marketplace/provider/Shopify fees in tools are editable examples labelled 'verify on the official page' because sources conflict.
- Admin and calculators only: no tax, legal or IP advice (A07 is a record keeper/checklist). Messaging tools note consent rules vary by region.
- Not found/blocked: Reddit/Facebook threads, Meta Ad Library, WebFetch tool (search summaries only); no survey on maker underpricing, no sourced POD defect/return rates, no independent Pakistan RTO statistic, no DSers/Zendrop/AutoDS prices.
- Note: this plan was written on 2026-12-04 PKT after the 12-03 lane A run reported earlier today; pool rule: day_index=10. memory shows no niche with 10+ products among these three.
