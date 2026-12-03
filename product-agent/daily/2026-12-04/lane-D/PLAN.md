# PLAN lane D, 2026-12-04

Niches (pool index 129-131, day_index 10): jewellery makers, YouTubers, newsletter writers. None had products in memory.

14 products, 7 software (50%). Stages {'build1': 5, 'build2': 5, 'build3': 4}. Scores self-assessed /40; all at or above 24.

| id | stage | type | name | USD | PKR | score | conf | concept |
|---|---|---|---|---|---|---|---|---|
| d20261204-D01 | build1 | html tool | Metal Weight Repricer | 25 | 7000 | 27 | medium | Enter each piece's metal type and grams, type today's metal price once, and every piece reprices itself with your labor, overhead and margin, flagging pieces whose cost moved more than a threshold you set. |
| d20261204-D02 | build1 | xlsx | Jewellery Pricing and Keystone Sheet | 15 | 4200 | 25 | medium | Per-piece costing workbook that builds retail, wholesale (keystone or triple keystone) and platform-fee-adjusted take-home from materials, labor and overhead, so a piece is priced from cost rather than 'materials x 2'. |
| d20261204-D03 | build2 | html tool | Custom Commission and Deposit Tracker | 25 | 7000 | 25 | medium | Pipeline for custom pieces and repairs from enquiry to delivery with quote, deposit and balance rules you set up front, a nudge list for waiting-on-client items, and a printable quote/receipt. |
| d20261204-D04 | build2 | xlsx | Component Stock and Piece Cost Sheet | 15 | 4200 | 24 | medium | Bill-of-materials workbook where beads, findings and metal are logged once with bin and reorder point, then each piece pulls its cost from them and the sheet lists what to reorder for the pieces you plan to make. |
| d20261204-D05 | build3 | docx | Care Card, Warranty and Metal Wording Pack | 15 | 4200 | 24 | medium | Fill-in pack with printable care cards, a repair/warranty and sizing policy sheet and a metal-wording checklist (sterling, gold-filled, plated, rhodium) for listings and tags, with a field to record the rule text you verified yourself. |
| d20261204-D06 | build1 | html tool | Sponsorship Rate and Deal Quoter | 29 | 8120 | 26 | low-medium | Type your average views, niche and what the sponsor gets (integration length, usage rights, exclusivity, revisions) and get a quote range with the math shown plus a one-page rate card you can send. |
| d20261204-D07 | build1 | html tool | Brand Deal Pipeline and Payment Chaser | 25 | 7000 | 25 | medium | Tracks every sponsor from pitched to paid with the real due date calculated from your contract rule (net days from invoice vs from publish), flags overdue, computes late fee if your contract has one and drafts the follow-up message. |
| d20261204-D08 | build2 | xlsx | Per-Video Profit and Outsourcing Sheet | 19 | 5320 | 24 | medium | Workbook that logs each video's real cost (editor, thumbnail, tools, your hours) against its income (ads, sponsor, affiliate, memberships, entered by you) to show profit per video and per hour and when hiring an editor pays off. |
| d20261204-D09 | build2 | html tool | Video Pipeline Board and Idea Runway | 19 | 5320 | 25 | medium | Kanban board from idea to published with a 'runway' meter that shows how many weeks of finished videos you have banked, so you can plan breaks instead of burning out. |
| d20261204-D10 | build3 | docx | Brand Deal Terms Sheet and Checklist | 15 | 4200 | 24 | medium | Printable terms sheet and negotiation checklist (deliverables, usage rights, exclusivity, revisions, kill fee, payment trigger) with fill-in fields and plain-language notes for each clause. |
| d20261204-D11 | build1 | html tool | Newsletter Platform Fee Break-Even Calculator | 19 | 5320 | 26 | medium | Enter paid subscribers and price, then compare what Substack, beehiiv, Ghost, Kit and your own fee table cost per month including card fees, with a crossover chart showing the revenue where each platform wins. |
| d20261204-D12 | build2 | html tool | Issue Pipeline, Checklist and Metrics Log | 19 | 5320 | 25 | medium | Issue-by-issue calendar with draft/proof/send dates, a pre-send checklist, and a metrics log (sent, clicks, unsubscribes, paid conversions) that warns when unsubscribes or clicks cross your own thresholds. |
| d20261204-D13 | build3 | xlsx | Sponsor Slot and Rate Calculator | 15 | 4200 | 24 | low-medium | Workbook that prices ad slots from your verified clicks and opens (CPM, per-click and flat), plans a month's slot inventory and tracks sponsor payments and affiliate links with per-send tags. |
| d20261204-D14 | build3 | xlsx | Subscriber Conversion and Churn Tracker | 15 | 4200 | 24 | low-medium | Monthly workbook that turns free, paid, new and cancelled counts into conversion %, churn %, average lifetime and recurring revenue after fees, with benchmark ranges shown as labelled references only. |

## Notes
- Evidence is WebSearch summaries only (no page fetches); sources and confidence in research-*.md. Medium confidence for jewellery, low-medium for YouTube and newsletter benchmarks (vendor-written).
- Weakest (drop first if time is short): D06 Sponsorship Rate Quoter (sources disagree), D13 Sponsor Slot and Rate Calculator, D14 Subscriber Conversion and Churn Tracker (benchmarks secondary), D08 Per-Video Profit Sheet.
- Deliberately NOT planned: creator tax tracker (memory already has a freelancer income + tax tracker) and craft-show scorecard (overlaps farmers-market products). Backfill candidates: jewellery photo-shoot/listing checklist, YouTube video SEO description templates pack, newsletter welcome-sequence template pack.
- Regulation-adjacent (FTC metal terms, deposits, sponsor contracts): checklists and fill-in templates only, not legal advice; users record rules they verified.
- Tools use user-entered prices and rates: no live metal price feed, no platform API.
- Blocked: Reddit/Facebook/Discord threads; Substack/beehiiv primary benchmark reports; RPM data; craft-show averages; no direct page reads.
