# Mini-product factory: STRATEGY (no products generated yet)

Plain English, one page. Files: `taxonomy.json` / `TAXONOMY.md` (tree), `valid_combos.csv` (every allowed type x niche pair, rated strong/ok), `capacity.json` (numbers + quotas), `dedup_policy.json` + `check_unique.py` (enforcement), `build_strategy.py` (regenerates all; edit `types.txt` / `niches.txt`).

## 1. Structure
- **15 categories** (level 1) > **226 product types** (level 2, each with a one-line distinct function, formats, price Rs 79-299) > **204 niches** in 15 groups (level 3: students, teachers, freelancers, creators, health, fitness, trades, food, retail, services, property, events, home, career, transport). 79 niches are Pakistan-specific (kiryana, Daraz seller, tailor, mehndi artist, CSS aspirant, etc.).
- Raw grid is 46,104 cells, but most make no sense (a "Rent Receipt Book" for a nurse). Each type lists the niche groups it strongly or okay suits; everything else is **skip**.

## 2. Real capacity (honest numbers)
- Valid combos: **20,169** (14,574 strong, 5,595 ok).
- After the variant cap (max 12 per type, 8 for types valid for every group) the **realistic capacity is 2,642 products**. 2,000+ is reachable; 5,000 is not without new types, and raising the cap raises near-duplicate risk (not recommended).
- Events/Weddings (168) and Kids printables (142) run out within batches 3-4.

| Category | Types | Valid combos | Strong | Capped capacity | Demand (1-3) | Vault keyword hits | Score | B1 | B2 | B3 | B4 | B5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Events and Weddings | 14 | 565 | 239 | 168 | 3 | 0 | 3.0 | 56 | 56 | 56 | 0 | 0 |
| Printables for Kids | 12 | 303 | 268 | 142 | 2 | 0 | 2.0 | 33 | 33 | 33 | 43 | 0 |
| Study and Education | 17 | 692 | 386 | 201 | 2 | 2 | 1.67 | 28 | 28 | 28 | 37 | 47 |
| Checklists | 16 | 1598 | 1102 | 192 | 2 | 4 | 1.43 | 24 | 24 | 24 | 29 | 33 |
| Health Fitness and Meal | 16 | 1007 | 376 | 189 | 2 | 5 | 1.33 | 22 | 22 | 22 | 27 | 31 |
| Home and Family | 16 | 662 | 240 | 192 | 2 | 6 | 1.25 | 21 | 21 | 21 | 25 | 29 |
| Content and Social Media | 14 | 1516 | 1172 | 168 | 2 | 7 | 1.18 | 20 | 20 | 20 | 24 | 27 |
| Career and Resume | 13 | 629 | 272 | 156 | 2 | 7 | 1.18 | 20 | 20 | 20 | 24 | 27 |
| Business Templates and Forms | 17 | 1806 | 1513 | 201 | 2 | 12 | 0.91 | 15 | 15 | 15 | 18 | 21 |
| Cheat Sheets and Quick References | 14 | 1899 | 1779 | 156 | 1 | 2 | 0.83 | 14 | 14 | 14 | 16 | 19 |
| Planners | 16 | 2588 | 1973 | 172 | 3 | 28 | 0.79 | 13 | 13 | 13 | 16 | 18 |
| Operations and Inventory | 15 | 1012 | 828 | 177 | 2 | 22 | 0.62 | 10 | 10 | 10 | 12 | 14 |
| Sales and Customer | 15 | 1474 | 1250 | 180 | 2 | 23 | 0.61 | 10 | 10 | 10 | 12 | 14 |
| Trackers | 15 | 2218 | 1644 | 160 | 3 | 44 | 0.56 | 9 | 9 | 9 | 11 | 13 |
| Budget and Finance | 16 | 2200 | 1532 | 188 | 3 | 83 | 0.32 | 5 | 5 | 5 | 6 | 7 |

Score = demand x 1/(1 + vault hits/10). Quotas are proportional to score, capped by remaining capacity, 300 per batch (1,500 total).

## 3. Dedup rules (details in dedup_policy.json, enforced by check_unique.py, tested on a fake manifest)
1. Unique by (type, niche). Extra formats go inside the same listing.
2. Two types in a category must differ in function, not name.
3. Variant cap 12 per type (8 for generic types); niche cap 25 total.
4. Only strong/ok combos; skip combos are rejected.
5. Quality floor per niche version: niche-specific columns/categories, 6+ niche example rows, 3+ niche tips, niche in title, 40%+ of labels differ from sibling niches, 1-in-20 human spot check.
6. Dedupe by content hash, normalised title, title similarity (Jaccard 0.8) and against existing vault slugs.

## 4. Overlap with the existing vault (232 product folders found, not the 600-700 you mentioned; the rest may be outside this repo)
Heuristic keyword match only, not a manual review. 26 of 226 types share name words with an existing big product (e.g. stock sheet, returns log, order tracker, pricing calculator, break-even, client intake). They are flagged `existing_overlap_heuristic` in taxonomy.json and need a manual look before building. 40 niches (groomers, bakery, photographers, cleaners, landlords...) already have big products. The vault is heaviest in finance/profit tools and lightest in events, kids, study, cheat sheets, career, which is why those rank higher.

## 5. Evidence vs guess
- **Evidence (weak, seller-guide level; none is verified sales data):** planners and printable checklists appear in nearly every Etsy digital-product roundup; wedding/event templates recur and one guide argues life-event products beat generic ones; spreadsheets and education printables are listed; the market is crowded with near-identical planners and generic printables ([growingyourcraft](https://www.growingyourcraft.com/blog/most-popular-digital-products-on-etsy), [Listadum](https://www.listadum.com/blog/digital-products-to-sell-on-etsy), [BulkListingPro](https://smythmyke.github.io/BulkListingPro/blog/2026-etsy-best-sellers-whats-ranking.html), [Printful](https://www.printful.com/blog/digital-products-to-sell)).
- Budget/finance templates: many near-identical listings at roughly $6-33; differentiation matters ([Marketsy](https://marketsy.ai/tools/gumroad-trends/category/Budget%20planner), [SendOwl](https://www.sendowl.com/blog/tips-and-advice/best-selling-notion-template-categories)). Revenue figures on those sites are tool estimates.
- Pakistan: planners popular with students/professionals per a Shopify vendor blog ([bsscommerce](https://bsscommerce.com/shopify/best-digital-products-to-sell-in-pakistan/)); Fiverr has many Excel-template sellers, one showing 2,600 orders, so it is competitive ([example](https://www.fiverr.com/zan580/build-custom-excel-templates-and-tools-3af9)). No Pakistan sales data found.
- **Guess:** demand scores 1-3 are my judgement from the above, not measurements; prices are proposals. Real results in memory/results.csv should override once we have sales.

## 6. Build order and batch-1 proposal
Rank: Events and Weddings, Printables for Kids, Study and Education, Checklists, Health Fitness and Meal, Home and Family, Content and Social Media, Career and Resume, Business Templates and Forms, Cheat Sheets and Quick References, Planners, Operations and Inventory, Sales and Customer, Trackers, Budget and Finance.
Batch 1 (300) quotas are the B1 column. Use strong combos only, highest-evidence types first, at least a third Pakistan niches. Before each batch: refresh existing slugs, run check_unique.py over this and earlier manifests, spot-check 1 in 20.
Option: if you want more weight on the proven but crowded planners/budgets/trackers, say so; they are low now because the evidence says they are the most crowded and the vault already has many finance tools.

## 7. Do NOT build (and why)
- Wall art, SVG cut files, clip art, fonts, Lightroom presets, Canva templates: cited as top Etsy sellers but need design/licensing skills and are the most crowded.
- Medical, dosage, diagnosis, diet-prescription, legal or tax-advice documents: harm risk; we ship only logs/checklists marked not-advice.
- Religious content (duas, fatwa, Quran text): needs scholarly review. Ramadan budget/meal sheets are fine.
- Income-promise guides, fake testimonials/review packs.
- The flagged near-clone types until compared with the big product.
- Generic types for all niches (capped at 8-12), AI prompt packs, anything needing paid fonts/images.

## 8. Next step
Waiting for approval of categories, quotas and the do-not-build list. No product has been generated.
