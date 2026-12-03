"""Setup 05 — Storeline (Pakistan): e-commerce store launch course — Shopify + Daraz + Meta ads + COD ops."""
import filegen

BRAND = dict(
    name="Storeline", wordmark="storeline", domain="storeline.pk", market="local",
    tagline="Apna online store launch karo — Shopify, Daraz aur Meta ads",
    promise="An e-commerce launch course and toolkit for Pakistan: product research, Daraz and Shopify setup, profit calculator, Meta ads, COD/RTO tracking and supplier sourcing.",
    name_story="'Store' + 'line' — your store, from product line to the finish line; clean English name that reads like a SaaS brand.",
    primary="#E4572E", accent="#2EC4B6", highlight="#FFD23F", ink="#14213D", paper="#FAF7F2", soft="#FDE7DF",
    display_font="Sora", whatsapp="923147352474", handle="@storeline.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="Apna [[online store]] launch karo",
    banner_sub="Course + 11 tools · Shopify · Daraz · Meta ads · COD",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "setup": "Store Setup", "sell": "Ads & Selling", "ops": "Orders & Ops"}
CAT_STYLE = {"course": ("#14213D", "#FFFFFF", "#FFD23F"), "setup": ("#E4572E", "#FFFFFF", "#FFD23F"),
             "sell": ("#2EC4B6", "#14213D", "#FFFFFF"), "ops": ("#FDE7DF", "#14213D", "#E4572E")}

COURSE = """
# Course ka naqsha
8 modules, har module ke end par **action step**. Goal: 90 din mein ek chalta hua store — product, listings, ads aur COD system ke saath.

> Zaroorat: Rs 50,000–150,000 ka starting budget (stock + ads), laptop/phone, roz 2 ghante. Is se kam budget? Daraz + WhatsApp se shuru karo, Shopify baad mein.

## Module 1 — Business model choose karo
| Model | Kaise | Plus | Minus |
|---|---|---|---|
| Own stock | Wholesale se khareedo, ghar se ship | Margin aur quality control | Upfront paisa |
| Local dropshipping | Supplier ship karta hai | Kam capital | Kam margin, quality risk |
| Private label | Apne brand name se | Brand value | Zyada time aur paisa |
| Handmade / own product | Khud banao | Unique | Scale mushkil |

**Action:** Model choose karo aur budget likho (stock / ads / tools / buffer).

## Module 2 — Product research
- Product ka **problem** clear ho, demo video mein dikh sake, aur Rs 1,500–6,000 retail ho (COD ke liye sweet spot).
- Bachne wali cheezein: brand copies/replicas, medicines/supplements claims, electronics jin ki warranty handle na kar sako, bohat fragile items.
- Research sources: Daraz best-sellers, Meta Ad Library (30+ din se chal rahe ads), TikTok/Instagram comments, wholesale markets.
- **Product Research Scorer** (Product 02) mein 10 products score karo.

## Module 3 — Daraz par shuru
- Seller Center account, CNIC + bank details, store name.
- Listing: title formula, 6–8 photos, bullet benefits, variants.
- Pricing: commission + fees + shipping — **Profit Calculator** use karo; current rates Seller Center se check karo.
- Pehle 10 reviews: friends ko discount nahi — asli customers + achha packaging + follow-up message.

## Module 4 — Shopify store
- Plan, theme, domain, pages (About, Contact, Policies, FAQ).
- Payments: COD + local gateway/bank transfer (Pakistan mein available gateways aur Shopify integration check karo).
- Product page: problem → product → proof → offer → FAQ.
- Speed: kam apps, compressed images.
- **Shopify Setup Checklist** (Product 04) follow karo.

## Module 5 — Meta ads
- Pixel + Conversions API.
- Test: 3–5 creatives, 1 ad set, Advantage+ audience, Rs 2,000–4,000/day.
- Har 3 din: CTR, cost per add-to-cart, cost per purchase.
- **Meta Ads for E-commerce** (Product 06) mein poora system.

## Module 6 — COD, couriers aur returns
- Har order WhatsApp par confirm (YES reply).
- Courier comparison: rates, COD remittance time, RTO charges, coverage.
- RTO 20% se upar? Advance/partial payment high-risk cities ke liye.
- **COD & Courier Tracker** (Product 07).

## Module 7 — Customer service & repeat sales
- Reply time 10 minute se kam.
- Post-delivery message + review request.
- Repeat buyers ke liye WhatsApp broadcast (permission ke saath).

## Module 8 — Numbers & scaling
- Weekly: revenue, orders, AOV, RTO %, ad spend, profit after ads.
- Scale tab: profit after ads positive ho aur RTO control mein ho.
- Naya product har 4–6 hafte test karo.

---
# Launch checklist
[ ] Model + budget final
[ ] 3 products scored 70+ on the scorer
[ ] Samples check kiye (quality, packaging)
[ ] Daraz store live + 3 listings
[ ] Shopify store live (policies, FAQ, COD)
[ ] Pixel/CAPI connected
[ ] Courier account + packing material
[ ] Order confirmation script ready
[ ] Tracker + profit calculator bhare hue

# Numbers to know
| Metric | Starting target | Agar kharab |
|---|---|---|
| Gross margin | 50%+ | Supplier ya price badlo |
| RTO rate | Below 15–20% | Confirmation calls, advance for risky cities |
| Cost per purchase | Retail ka 10–25% | Creative/offer test |
| AOV | Bundles se badhao | 2-pack, free delivery threshold |
> Ye starting benchmarks hain, guarantee nahi.
"""

DARAZ = """
# Daraz seller playbook
Daraz Pakistan ka bara marketplace hai — traffic ready hai, aap ko sirf achhi listing, sahi price aur achhi service chahiye.

## Account & store
- Seller Center par sign up: CNIC, bank account, phone, email.
- Store name = brand name (baad mein badalna mushkil).
- Shipping/fulfilment options aur current commission/fee rates Seller Center ki official pages se check karo — ye category ke hisaab se badalte hain.

## Listing formula
**Title:** Brand + Product + Key feature + Size/Qty + Variant
Example: "Storeline Stainless Steel Lunch Box 3-Layer 1.2L Leakproof — Blue"
- 6–8 photos: white background main image, use-case, size comparison, details, packaging.
- Bullet points: 5 benefits, har ek mein ek fact.
- Description: problem → solution → specs → what's in the box → care.
- Variants: colour/size ek hi listing mein.

## Pricing
- Profit Calculator mein: cost, commission %, payment fee %, shipping, packaging, vouchers.
- Psychological price: Rs 1,499 / 2,499.
- Campaign days (11.11, 12.12, Ramzan) se pehle stock aur price plan.

## Ranking factors (practical)
| Factor | Kya karein |
|---|---|
| Conversion | Behtar main image, competitive price |
| Reviews | Achhi packaging, thank-you card, follow-up |
| Fulfilment speed | Same/next day ready-to-ship |
| Cancellation rate | Stock accurate rakho |
| Chat response | Fast replies |

## Reviews (honestly)
- Fake reviews/self-orders mat karo — platform penalties aur trust dono ka nuqsan.
- Package mein card: "Masla ho to pehle hum se baat karein: [WhatsApp]".
- Delivery ke baad polite review request.

---
# Campaign day checklist
[ ] Stock count + reorder
[ ] Vouchers/discounts calculated in the profit calculator
[ ] Main images refreshed
[ ] Packing material extra
[ ] Team/helpers for packing days

# Weekly Daraz review
| Metric | This week | Last week | Action |
|---|---|---|---|
| Visitors | | | |
| Conversion % | | | |
| Orders | | | |
| Cancellations | | | |
| Returns | | | |
| Rating | | | |
"""

SHOPIFY = """
# Shopify store setup checklist
Step by step — har box tick karo.

## Foundation
[ ] Shopify plan choose (current prices check karo; trial se shuru)
[ ] Store name + domain (.pk ya .com)
[ ] Theme: free theme (Dawn ya similar) — fast aur clean
[ ] Logo, brand colours, fonts
[ ] Store currency PKR, timezone Asia/Karachi

## Pages
[ ] Home: hero (product + benefit), best-sellers, trust badges (COD, delivery time, exchange)
[ ] Product pages (template neeche)
[ ] About us — real story
[ ] Contact — WhatsApp button + email
[ ] FAQ
[ ] Policies: Shipping, Returns/Exchange, Privacy, Terms (Store Policies Pack)

## Checkout & payments
[ ] Cash on Delivery enabled
[ ] Bank transfer / wallet instructions (manual payment method)
[ ] Local payment gateway — check which gateways currently integrate with Shopify in Pakistan
[ ] Order confirmation message mentions WhatsApp confirmation
[ ] Shipping rates: flat rate + free shipping threshold

## Product page template
1. Title + price + COD badge
2. 5–7 images + 1 video
3. 3 benefit bullets
4. "Kya milega" (what's in the box)
5. Size/specs table
6. Delivery & exchange info
7. FAQ (5 questions)
8. Real reviews (app — only genuine reviews)

## Tracking
[ ] Meta Pixel + Conversions API (Facebook & Instagram app)
[ ] Google Analytics 4
[ ] Test purchase done, events firing (ViewContent, AddToCart, Purchase)

## Speed & trust
[ ] Images compressed (< 300 KB)
[ ] Apps kam (har app speed kam karta hai)
[ ] Mobile par test (90% traffic mobile)
[ ] WhatsApp floating button

---
## Apps — sirf zaroorat ki
| Need | App type |
|---|---|
| Reviews | Product reviews app (genuine only) |
| COD verification | COD/order-confirmation app or WhatsApp |
| Courier booking | Courier integration app (your courier) |
| Upsell | Bundles / frequently bought together |
"""

ADS = """
# Meta ads for e-commerce (Pakistan)
## Setup
- Business Manager → ad account (PKR), page, Instagram, pixel.
- Shopify: Facebook & Instagram app → pixel + Conversions API "maximum".
- Catalog connect karo (Advantage+ catalog ads ke liye).

## Testing structure
| Level | Setting |
|---|---|
| Campaign | Sales, Advantage campaign budget |
| Budget | Rs 2,000–4,000/day test |
| Ad set | Pakistan, age per product, Advantage+ audience |
| Ads | 3–5: 2 UGC/demo reels, 1 carousel, 1 static offer, 1 founder video |
| Optimisation | Purchase (agar pixel ke paas data kam ho to pehle Add to cart test) |

## Creatives that sell
1. **Problem → demo** (product kaam karte hue)
2. **Unboxing + quality close-ups**
3. **Comparison** (hamara vs local cheap)
4. **Offer** — bundle / free delivery
5. **Customer reaction** (real, permission ke saath)

## Read results
| Metric | Healthy start | Weak? |
|---|---|---|
| CTR (link) | 1%+ | New hook / first 3 sec |
| Cost per add-to-cart | Low vs AOV | Price / offer / page |
| Add-to-cart → purchase | 25%+ | Checkout, delivery charges, trust |
| Cost per purchase | Retail ka 10–25% | Creative fatigue / product fit |

## Kill & scale rules
- Ad ne 1.5× target cost per purchase kharch kar diya aur 0 sale? Band.
- Winner: budget +20% har 2–3 din.
- Har 7–10 din 2 naye creatives.
- Retargeting: viewers + add-to-cart (7 din) — "COD + easy exchange" message.

## WhatsApp campaigns
High-price items (Rs 5,000+) ke liye Messages campaign: chat mein trust banta hai. Scripts Product 10 mein.

---
# Ad copy formulas
- "[Problem]? [Product] se [result]. COD all Pakistan 🚚"
- "Rs [price] mein [benefit]. Delivery [x] din."
- "2 lo, delivery free."
- "[Number]+ orders delivered" (sirf real number)
> Health/weight-loss jaise claims aur fake scarcity se bachein — ad rejection aur trust dono ka masla.
"""

SOURCING = """
# Supplier sourcing guide (Pakistan)
## Local wholesale hubs (examples)
| City | Known for |
|---|---|
| Karachi | Jodia Bazaar, Saddar markets — household, electronics accessories, general goods |
| Lahore | Shah Alam Market, Azam Cloth Market — general goods, textiles |
| Faisalabad | Textiles, home linen |
| Sialkot | Sports goods, leather, surgical instruments |
| Gujranwala | Kitchenware, fans, steel |
| Gujrat | Furniture, ceramics |
Visit karo ya local agents/online wholesale groups se samples mangwao. Market names change; current details local logon se confirm karo.

## Supplier checklist
[ ] Sample quality (3 pieces random check)
[ ] MOQ aur per-unit price (quantity tiers)
[ ] Lead time aur restock time
[ ] Packaging quality
[ ] Defect/return policy
[ ] Payment terms (advance %)
[ ] Same product doosre sellers ko bhi deta hai? (competition)

## Import basics (China)
- Platforms: Alibaba/1688 type platforms, sourcing agents.
- Landed cost = product + shipping + customs duty/taxes + clearing + local transport. Current duty rates customs se confirm karo.
- Pehle choti quantity (sample order), phir bulk.
- Brand copies/counterfeits import mat karo — legal risk.

## Negotiation script
"Hum [x] pieces mahine ke order karne ka plan kar rahe hain. Agar quality consistent rahi to long-term kaam karenge. [Qty] par best rate kya hoga, aur sample kab mil sakta hai?"

## Questions to ask (15)
1. MOQ?
2. Price at 50 / 100 / 500?
3. Sample cost?
4. Production time?
5. Packaging options?
6. Custom logo possible?
7. Defect rate & replacement?
8. Payment terms?
9. Delivery to my city?
10. Stock always available?
11. Exclusive design possible?
12. Certifications (if needed)?
13. Warranty (electronics)?
14. Seasonal price changes?
15. References from other sellers?
"""

COPY = """
# Product page copy templates
[brackets] fill karo. Short lines, real facts.

## Template A — Problem/solution
**Headline:** [Result] without [pain]
**Sub:** [Product] — [1-line what it is]. COD all Pakistan.
**3 benefits:**
- [Benefit 1 + fact]
- [Benefit 2 + fact]
- [Benefit 3 + fact]
**What's in the box:** [list]
**Specs:** size, material, weight, colour
**Delivery & exchange:** [x] din delivery · [x] din exchange
**FAQ:**
- Kya COD hai? Haan.
- Kitne din mein delivery? [x] working days.
- Size/specs? [answer]
- Exchange? [policy]
- Original hai? [honest answer]

## Template B — Gift/occasion
**Headline:** The perfect [occasion] gift for [person]
**Sub:** Gift-ready packaging, delivery in [x] days.
**Why they'll love it:** 3 bullets
**Personalisation:** [if any]

## Template C — Bundle
**Headline:** [Bundle name] — save Rs [x]
**Includes:** item list with individual prices
**Best for:** [who]

---
# Title formulas
| Platform | Formula |
|---|---|
| Daraz | Brand + Product + Feature + Size + Colour |
| Shopify | Short brand-style name + benefit sub-line |
| Meta catalog | Product + key feature (under 65 chars) |

# Words that build trust (only if true)
COD available · Easy exchange · Real photos · Ships in 24 hours · Quality checked · Local support on WhatsApp
"""

SCRIPTS = """
# WhatsApp order & support scripts
Quick replies bana lo (WhatsApp Business → Business tools → Quick replies).

## /confirm — COD order confirmation
Assalam o Alaikum [name]! Storeline par order ka shukriya 🌟
Order: [product] × [qty] — Rs [total] (COD)
Address: [address]
Please **YES** reply karein to confirm. Confirm hote hi aaj dispatch kar denge.

## /noreply — confirmation reminder (after 4 hours)
[name], aap ka order confirm hona baqi hai. YES reply karein to hum dispatch kar dein — warna order 24 ghante mein cancel ho jayega.

## /dispatch
Aap ka order dispatch ho gaya ✅ Courier: [courier] · Tracking: [number]. Rider call kare to phone zaroor utha lein.

## /delay
Maazrat [name] — courier ki taraf se delay hai. Status: [status]. Kal tak update deta/deti hoon.

## /refused — customer refused parcel
[name], courier ne bataya parcel receive nahi hua. Koi masla tha? Agar abhi chahiye to dobara bhej sakte hain.

## /exchange
Exchange [x] din ke andar ho sakta hai — product unused aur packaging ke saath. Photo bhej dein, process bata deta/deti hoon.

## /damaged
Bohat maazrat! Unboxing ki photo/video bhej dein — hum replacement arrange karte hain.

## /price
[Product] Rs [price] · Delivery Rs [x] (Rs [y] se upar free) · COD available · [x] din mein delivery.

## /review
Umeed hai [product] pasand aaya 🙏 Ek chhota sa review hamari bohat madad karega: [link]. Koi masla ho to pehle hum se baat karein.

---
# RTO reduction rules
1. Har COD order confirm karo (YES).
2. Incomplete address = call before dispatch.
3. Fake/duplicate number pattern = advance payment.
4. Repeat refusers ki list rakho.
5. High-RTO cities ke liye partial advance (tracker ka city report dekho).
6. Fast dispatch — late parcels zyada refuse hote hain.
"""

POLICIES = """
# Store policies pack
Edit karke Shopify (Settings → Policies), Daraz store page aur WhatsApp catalogue par lagayein. Ye legal advice nahi hai.

## Shipping policy
- All Pakistan delivery, [2–5] working days (remote areas [5–8]).
- Delivery charges Rs [x]; free on orders above Rs [y].
- Orders confirmed on WhatsApp are dispatched within [24–48] hours.
- Tracking number WhatsApp/SMS par.

## Returns & exchange
- [7] din ke andar exchange — unused, original packaging, tags.
- Damaged/wrong item: unboxing video/photo ke saath 48 ghante mein report karein; hum free replacement denge.
- Refunds: [method] via bank/wallet within [x] working days after we receive the item.
- Non-returnable: [hygiene items, customised products, sale items — your choice].

## Cash on delivery terms
- COD available nationwide [except: list].
- Orders not confirmed within 24 hours may be cancelled.
- Repeated refusal of COD parcels may require advance payment for future orders.

## Privacy policy (short)
We use your name, phone and address only to process and deliver orders and to contact you about them. We don't sell your data. Contact [email/WhatsApp] to delete your data.

## Terms of service (short)
- Prices may change without notice; the price at order confirmation applies.
- Product colours may vary slightly due to screen settings.
- We may cancel orders with incorrect pricing or suspected fraud and inform you.

## FAQ (copy to store)
- **COD hai?** Haan, all Pakistan.
- **Delivery kitne din?** [2–5] working days.
- **Exchange?** [7] din, unused.
- **Order track kaise?** Tracking number WhatsApp par.
- **Bulk order?** WhatsApp karein.
"""


def research_scorer(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Winning Product Research Scorer", [
        dict(name="Scorer", intro="Har product ko 1–5 score do. Weighted score /100 aur verdict khud aata hai. 70+ = test karo.",
             headers=["Product", "Source", "Cost (Rs)", "Retail (Rs)", "Margin %", "Problem solved 1-5", "Demo-able 1-5", "Margin 1-5",
                      "Competition (5=low) 1-5", "Shipping ease 1-5", "Repeat buy 1-5", "Score /100", "Verdict"],
             rows=[["Leakproof lunch box 3-layer", "Daraz best-sellers", 650, 1899, None, 4, 5, 4, 3, 4, 2, None, None],
                   ["Car phone holder magnetic", "Ad Library", 380, 1499, None, 3, 5, 5, 2, 5, 1, None, None],
                   ["Hair dryer brush", "TikTok comments", 2100, 4999, None, 4, 5, 3, 3, 3, 1, None, None]],
             fill_rows=40, widths=[28, 16, 10, 10, 9, 11, 10, 9, 13, 11, 10, 10, 12],
             formulas={"E": '=IFERROR((D{r}-C{r})/D{r},"")',
                       "L": '=IF(A{r}="","",ROUND((F{r}*25+G{r}*20+H{r}*20+I{r}*15+J{r}*10+K{r}*10)/5,0))',
                       "M": '=IF(L{r}="","",IF(L{r}>=70,"TEST",IF(L{r}>=55,"MAYBE","SKIP")))'},
             pct_cols=["E"], money_cols=["C", "D"], highlight_rules={"M": ("equal", '"TEST"', "D8F3EF")}),
        dict(name="Weights", intro="Score formula weights (change in column L formula if you prefer).",
             headers=["Criterion", "Weight"], rows=[["Problem solved", "25%"], ["Demo-able", "20%"], ["Margin", "20%"], ["Low competition", "15%"],
                                                    ["Shipping ease", "10%"], ["Repeat purchase", "10%"]], widths=[22, 10]),
    ])


def profit_calc(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Profit & Pricing Calculator", [
        dict(name="Shopify-COD", intro="Apne store (Shopify/WhatsApp) ke COD orders ka asli profit — ads aur returns ke baad.",
             headers=["Product", "Cost (Rs)", "Packaging", "Courier (Rs)", "Price (Rs)", "Ad cost/order", "RTO %", "Return shipping (Rs)",
                      "Expected RTO loss", "Profit/delivered order", "Margin %", "Break-even ad cost"],
             rows=[["Leakproof lunch box", 650, 40, 220, 1899, 380, 0.15, 220, None, None, None, None],
                   ["Car phone holder", 380, 25, 200, 1499, 320, 0.18, 200, None, None, None, None]],
             fill_rows=30, widths=[24, 9, 10, 11, 10, 12, 8, 14, 14, 16, 9, 16],
             formulas={"I": '=IF(A{r}="","",ROUND(G{r}/(1-G{r})*(D{r}+H{r}+C{r}*0.05),0))',
                       "J": '=IF(A{r}="","",E{r}-B{r}-C{r}-D{r}-F{r}-I{r})', "K": '=IFERROR(J{r}/E{r},"")',
                       "L": '=IF(A{r}="","",F{r}+J{r})'},
             money_cols=list("BCDEFHIJL"), pct_cols=["G", "K"], highlight_rules={"J": ("lessThan", "0", "F8D7DA")}),
        dict(name="Daraz", intro="Daraz ke liye. Commission % aur fees Seller Center se current values daalo — ye category ke hisaab se badalti hain.",
             headers=["Product", "Cost (Rs)", "Packaging", "Price (Rs)", "Commission %", "Payment fee %", "Other fees (Rs)", "Voucher (Rs)",
                      "Payout", "Profit", "Margin %"],
             rows=[["Leakproof lunch box", 650, 40, 1899, 0.10, 0.02, 30, 0, None, None, None]],
             fill_rows=30, widths=[24, 9, 10, 10, 12, 12, 12, 10, 10, 10, 9],
             formulas={"I": '=IF(A{r}="","",D{r}-H{r}-D{r}*E{r}-D{r}*F{r}-G{r})', "J": '=IF(A{r}="","",I{r}-B{r}-C{r})', "K": '=IFERROR(J{r}/D{r},"")'},
             money_cols=list("BCDGHIJ"), pct_cols=["E", "F", "K"], highlight_rules={"J": ("lessThan", "0", "F8D7DA")}),
        dict(name="Target price", intro="Kis price par bechun? Target margin daalo.",
             headers=["Input", "Value"],
             rows=[["Total cost per unit incl. packaging (Rs)", 690], ["Courier (Rs)", 220], ["Ad cost per order (Rs)", 380],
                   ["Target profit margin %", 0.25], ["Minimum price (Rs)", "=ROUNDUP((B5+B6+B7)/(1-B8),-1)"],
                   ["Psychological price (Rs)", "=CEILING(B9,500)-1"]], widths=[40, 14]),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path)
    wb["Target price"]["B8"].number_format = "0%"
    wb.save(path)


def cod_tracker(path, p, cfg):
    cities = ["Karachi", "Lahore", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar", "Quetta", "Hyderabad", "Sialkot", "Gujranwala", "Other"]
    couriers = ["TCS", "Leopards", "PostEx", "Trax", "M&P", "BlueEx", "Other"]
    filegen.xlsx(path, cfg.BRAND, "COD, RTO & Courier Tracker", [
        dict(name="Orders", intro="Har order ka record. Status update karte raho — dashboard, city aur courier reports khud bante hain.",
             headers=["Date", "Order #", "Channel", "Customer", "City", "Product", "Amount (Rs)", "Confirmed?", "Courier", "Tracking", "Status",
                      "Courier charge", "Product cost", "Net (Rs)"],
             rows=[["2026-12-01", "SL-1001", "Shopify", "Ali", "Lahore", "Lunch box", 1899, "Yes", "PostEx", "PX1", "Delivered", 220, 690, None],
                   ["2026-12-01", "SL-1002", "WhatsApp", "Sara", "Karachi", "Phone holder", 1499, "Yes", "Leopards", "LP2", "Returned", 200, 405, None],
                   ["2026-12-02", "SL-1003", "Daraz", "Bilal", "Multan", "Lunch box", 1899, "n/a", "Other", "DZ3", "In transit", 0, 690, None]],
             fill_rows=300, date_cols=["A"], widths=[11, 9, 10, 12, 11, 16, 11, 10, 10, 10, 11, 12, 12, 11],
             formulas={"N": '=IF(K{r}="Delivered",G{r}-L{r}-M{r},IF(K{r}="Returned",-L{r}*2,0))'},
             dropdowns={"C": ["Shopify", "WhatsApp", "Daraz", "Instagram", "Other"], "H": ["Yes", "No", "n/a"], "E": cities, "I": couriers,
                        "K": ["Confirmed", "Dispatched", "In transit", "Delivered", "Returned", "Cancelled"]},
             money_cols=["G", "L", "M", "N"], highlight_rules={"K": ("equal", '"Returned"', "F8D7DA")}),
        dict(name="Dashboard", intro="Orders sheet se.",
             headers=["Metric", "Value"],
             rows=[["Orders", "=COUNTA(Orders!B5:B307)"], ["Delivered", '=COUNTIF(Orders!K5:K307,"Delivered")'], ["Returned", '=COUNTIF(Orders!K5:K307,"Returned")'],
                   ["RTO %", "=IFERROR(B7/(B6+B7),0)"], ["Unconfirmed COD orders", '=COUNTIF(Orders!H5:H307,"No")'],
                   ["Delivered revenue (Rs)", '=SUMIF(Orders!K5:K307,"Delivered",Orders!G5:G307)'], ["Net after courier & cost (Rs)", "=SUM(Orders!N5:N307)"],
                   ["Ad spend (Rs) — type it", 0], ["Profit after ads (Rs)", "=B11-B12"]], widths=[30, 16]),
        dict(name="By city", intro="High-RTO cities ke liye advance payment rule lagao.",
             headers=["City", "Orders", "Returned", "RTO %"],
             rows=[[c, f'=COUNTIF(Orders!E5:E307,A{{r}})', f'=COUNTIFS(Orders!E5:E307,A{{r}},Orders!K5:K307,"Returned")', '=IFERROR(C{r}/B{r},0)'] for c in cities],
             pct_cols=["D"], widths=[14, 9, 10, 9]),
        dict(name="By courier", intro="Courier performance compare karo.",
             headers=["Courier", "Orders", "Delivered", "Returned", "Delivery %", "Avg charge (Rs)"],
             rows=[[c, f'=COUNTIF(Orders!I5:I307,A{{r}})', f'=COUNTIFS(Orders!I5:I307,A{{r}},Orders!K5:K307,"Delivered")',
                    f'=COUNTIFS(Orders!I5:I307,A{{r}},Orders!K5:K307,"Returned")', '=IFERROR(C{r}/(C{r}+D{r}),0)',
                    f'=IFERROR(AVERAGEIF(Orders!I5:I307,A{{r}},Orders!L5:L307),0)'] for c in couriers],
             pct_cols=["E"], widths=[12, 9, 10, 10, 11, 14]),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path)
    wb["Dashboard"]["B8"].number_format = "0.0%"
    wb.save(path)


def planner(path, p, cfg):
    weeks = [("1", "Model, budget, 20 product ideas"), ("2", "Score products, order samples"), ("3", "Pick 2–3 products, supplier terms"),
             ("4", "Daraz store + 3 listings"), ("5", "Shopify store, pages, policies"), ("6", "Pixel/CAPI, test order, courier account"),
             ("7", "Shoot photos + 5 ad creatives"), ("8", "Launch Meta test campaign"), ("9", "Day-3/day-7 reads, kill/keep"),
             ("10", "New creatives for winners, bundles"), ("11", "RTO review by city/courier, rules"), ("12", "Scale winners +20%, plan next product"),
             ("13", "90-day review, set next quarter targets")]
    filegen.xlsx(path, cfg.BRAND, "90-Day Launch Planner", [
        dict(name="Plan", intro="Start date B5 mein (Monday). Har week ka main kaam, target aur status.",
             headers=["Week", "Week starts", "Main task", "Target", "Actual", "Status", "Notes"],
             rows=[[w, "2026-12-07" if w == "1" else f"=B{3 + int(w)}+7", t, "", "", "Planned", ""] for w, t in weeks],
             date_cols=["B"], widths=[7, 13, 40, 14, 12, 12, 30], dropdowns={"F": ["Planned", "Doing", "Done", "Blocked"]}),
        dict(name="Weekly numbers", intro="Har hafte bharo — trend dekh kar faisla karo.",
             headers=["Week", "Orders", "Revenue (Rs)", "Ad spend (Rs)", "Returned", "RTO %", "ROAS", "Profit after ads (Rs)"],
             rows=[[i, None, None, None, None, None, None, None] for i in range(1, 14)], widths=[7, 9, 13, 13, 10, 8, 8, 18],
             formulas={"F": '=IFERROR(E{r}/B{r},"")', "G": '=IFERROR(C{r}/D{r},"")'}, pct_cols=["F"], money_cols=["C", "D", "H"],
             totals={"B": "sum", "C": "sum", "D": "sum", "E": "sum", "H": "sum"}),
    ])


PRODUCTS = [
    dict(id=1, slug="ecommerce-launch-course", name="E-commerce Store Launch Course", cat="course", fmt="pdf", price=2990, mrp=5990, badge="Start here",
         tagline="8 modules: product se pehle profitable orders tak.",
         desc="The main course workbook: business models, product research, Daraz, Shopify, Meta ads, COD and couriers, customer service and scaling — each module with an action step.",
         outcomes=["Choose the right model for your budget", "Launch on Daraz and Shopify", "Run your first profitable ads"],
         includes=["8 modules + action steps", "Business model table", "Launch checklist", "Benchmark numbers"], content=COURSE),
    dict(id=2, slug="product-research-scorer", name="Winning Product Research Scorer", cat="course", fmt="xlsx", price=1290, mrp=2490, badge="Popular",
         tagline="10 products score karo — TEST, MAYBE ya SKIP.",
         desc="Weighted scoring sheet (problem, demo-ability, margin, competition, shipping, repeat purchase) with margin calculation and an automatic verdict.",
         outcomes=["Stop guessing products", "Compare ideas objectively", "Test only 70+ scorers"], includes=["Scorer (40 products)", "Weights sheet"], content=research_scorer),
    dict(id=3, slug="daraz-seller-playbook", name="Daraz Seller Playbook", cat="setup", fmt="pdf", price=1490, mrp=2990,
         tagline="Listing formula, pricing, ranking factors aur campaign days.",
         desc="Account and store setup, title/photo/bullet formulas, pricing with fees, practical ranking factors, honest review strategy, campaign-day checklist and weekly review.",
         outcomes=["Listings that convert", "Prices that keep margin", "Ready for 11.11 and 12.12"], includes=["Listing formula", "Ranking factors table", "Campaign checklist", "Weekly review"], content=DARAZ),
    dict(id=4, slug="shopify-setup-checklist", name="Shopify Store Setup Checklist", cat="setup", fmt="pdf", price=1290, mrp=2490,
         tagline="Theme, pages, COD, pixel — har box tick karo.",
         desc="A complete checklist for a Pakistani Shopify store: foundation, pages, checkout and payments (COD + local options), product page template, tracking, speed and apps.",
         outcomes=["Store live in a weekend", "Tracking set up right", "Fast mobile store"], includes=["6 checklists", "Product page template", "Apps table"], content=SHOPIFY),
    dict(id=5, slug="profit-pricing-calculator", name="Profit & Pricing Calculator", cat="ops", fmt="xlsx", price=1290, mrp=2490, badge="Bestseller",
         tagline="Ads, returns aur Daraz fees ke baad asli profit.",
         desc="Three sheets: Shopify/COD profit with expected RTO loss and break-even ad cost, Daraz payout with commission and fees, and a target-price calculator.",
         outcomes=["Know your real profit", "Set prices that work", "Know your max ad cost"], includes=["Shopify-COD sheet", "Daraz sheet", "Target price calculator"], content=profit_calc),
    dict(id=6, slug="meta-ads-ecommerce", name="Meta Ads for E-commerce", cat="sell", fmt="pdf", price=1990, mrp=3990, badge="AI",
         tagline="Test, read aur scale — Pakistan ke COD stores ke liye.",
         desc="Pixel + CAPI setup, testing structure, 5 creative types, a results table, kill/scale rules, WhatsApp campaigns and ad copy formulas.",
         outcomes=["Clean test campaigns", "Know what to fix", "Scale winners safely"], includes=["Setup steps", "Testing table", "Results table", "Kill & scale rules"], content=ADS),
    dict(id=7, slug="cod-courier-tracker", name="COD, RTO & Courier Tracker", cat="ops", fmt="xlsx", price=1290, mrp=2490,
         tagline="City aur courier ke hisaab se returns — ek nazar mein.",
         desc="Order log for Shopify, WhatsApp and Daraz with auto net per order, a dashboard (RTO %, unconfirmed orders, profit after ads), city RTO report and courier comparison.",
         outcomes=["Cut returns with data", "Pick the best courier", "See profit after ads"], includes=["Orders (300 rows)", "Dashboard", "By city", "By courier"], content=cod_tracker),
    dict(id=8, slug="product-page-copy", name="Product Page Copy Templates", cat="sell", fmt="docx", price=990, mrp=1990,
         tagline="Problem/solution, gift aur bundle pages — fill karo.",
         desc="Editable templates for three product-page styles, title formulas for Daraz/Shopify/catalog and honest trust words.",
         outcomes=["Pages that answer objections", "Better titles", "Higher conversion"], includes=["3 page templates", "Title formulas", "Trust words"], content=None),
    dict(id=9, slug="supplier-sourcing-guide", name="Supplier Sourcing Guide (Pakistan)", cat="setup", fmt="pdf", price=1290, mrp=2490,
         tagline="Wholesale hubs, supplier checklist, import basics.",
         desc="Local wholesale hubs by city, a supplier checklist, import landed-cost basics, a negotiation script and 15 questions to ask suppliers.",
         outcomes=["Find reliable suppliers", "Know your landed cost", "Negotiate better rates"], includes=["Wholesale hubs table", "Supplier checklist", "15 questions"], content=SOURCING),
    dict(id=10, slug="whatsapp-order-scripts", name="WhatsApp Order & Support Scripts", cat="ops", fmt="docx", price=990, mrp=1990,
         tagline="Confirmation se review tak — RTO kam karne wale scripts.",
         desc="Editable quick replies for COD confirmation, reminders, dispatch, delay, refused parcels, exchange, damage, price and reviews — plus 6 RTO-reduction rules.",
         outcomes=["Confirm every COD order", "Handle issues calmly", "More reviews"], includes=["9 quick replies", "6 RTO rules"], content=None),
    dict(id=11, slug="90-day-launch-planner", name="90-Day Launch Planner", cat="course", fmt="xlsx", price=990, mrp=1990,
         tagline="13 hafte ka plan aur weekly numbers.",
         desc="Week-by-week tasks with auto dates and status, plus a weekly numbers sheet with RTO %, ROAS and profit after ads.",
         outcomes=["Stay on track", "See trends weekly", "Decide with numbers"], includes=["13-week plan", "Weekly numbers + totals"], content=planner),
    dict(id=12, slug="store-policies-pack", name="Store Policies Pack", cat="setup", fmt="docx", price=990, mrp=1990,
         tagline="Shipping, exchange, COD terms, privacy, FAQ.",
         desc="Editable policies for Shopify, Daraz and WhatsApp: shipping, returns & exchange, COD terms, privacy, terms of service and a store FAQ.",
         outcomes=["Professional store", "Fewer disputes", "Clear COD rules"], includes=["6 policies", "Store FAQ"], content=None),
]

_DOCX = {"product-page-copy": ("Product Page Copy Templates", COPY), "whatsapp-order-scripts": ("WhatsApp Order & Support Scripts", SCRIPTS),
         "store-policies-pack": ("Store Policies Pack", POLICIES)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Storeline Founder Pass", tagline="Course + 11 tools — research, Daraz, Shopify, ads, COD tracking aur policies.",
              price=7999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Founder Pass: course + 11 tools [[Rs 7,999]]",
    kicker="E-commerce launch course · Pakistan",
    h1=("Apna online store,", "proper launch."),
    lead="Product research, Daraz, Shopify, Meta ads aur COD system — ek course aur 11 tools mein, [[Pakistani market]] ke liye.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["ecommerce-launch-course", "profit-pricing-calculator", "cod-courier-tracker"],
    how_title="Seekho. Launch karo. Scale karo.",
    steps=[("Course parho", "8 modules — har ek ke baad ek action step."),
           ("Store banao", "Daraz + Shopify checklists, copy templates aur policies."),
           ("Bechho & track karo", "Meta ads system, COD tracker aur profit calculator.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, store setup, ads & selling, orders & ops — click karo aur andar dekho.",
    bundle_points=["E-commerce Store Launch Course", "All 11 tools (PDF, Excel, Word)", "Profit calculator + COD tracker", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Kitna budget chahiye?", "Course Rs 50,000–150,000 (stock + ads) ka plan deta hai. Kam budget ho to Daraz + WhatsApp se shuru karne ka tareeqa bhi hai."),
         ("Daraz ya Shopify?", "Dono — course batata hai kab kya. Daraz pe traffic ready hai; Shopify pe brand aur margin."),
         ("Kya earning guarantee hai?", "Nahi. Ecommerce mein loss bhi ho sakta hai — is liye course testing, profit calculation aur RTO control sikhata hai."),
         ("Excel Google Sheets mein chalegi?", "Haan — Google Drive par upload karke Sheets mein kholo, formulas kaam karte hain."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Founder Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Founder Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Founder Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Storeline ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="Apna [[online store]] launch karo.", sub="Course + 11 tools: Daraz, Shopify, Meta ads, COD tracking.",
         covers=["ecommerce-launch-course", "daraz-seller-playbook", "shopify-setup-checklist"]),
    dict(slug="product-test", kind="list", head="Winning product ke [[5 signs]]", size=86,
         rows=[("Clear problem", "Log search karte hain"), ("Demo-able", "Video mein kaam dikhta hai"), ("Rs 1,500–6,000", "COD sweet spot"),
               ("50%+ margin", "Ads + returns ke baad bhi profit"), ("Easy shipping", "Light, not fragile")]),
    dict(slug="real-profit", kind="quote", head="Asli profit ka [[formula]]", size=96,
         quote="Profit = price − cost − packing\n        − courier − ad cost\n        − expected RTO loss", sub="Calculator ye sab [[khud]] karta hai.",
         covers=["profit-pricing-calculator", "cod-courier-tracker"]),
    dict(slug="myth", kind="myth", dark=False, head="Ecommerce [[myth]]", myth="Zyada orders = zyada profit", fact="RTO aur ad cost ke baad profit dekho"),
    dict(slug="daraz-vs-shopify", kind="compare", dark=False, head="Sirf Daraz vs [[Daraz + Shopify]]", left="Sirf Daraz", right="Daraz + Shopify",
         rows=[("Har sale par commission", "Shopify par zyada margin"), ("Sirf platform ke rules", "Apne rules bhi"), ("Brand kam dikhta hai", "Apna brand bhi"), ("Customers platform ke", "Apni customer list")]),
    dict(slug="rto", kind="list", head="COD returns [[kam]] karne ke 5 rules", size=80,
         rows=[("Har order confirm", "YES reply"), ("Address check", "Incomplete = call"), ("Fast dispatch", "Late = refusal"),
               ("High-RTO cities", "Partial advance"), ("Refusers list", "Advance only")]),
    dict(slug="tools-fan", kind="covers", head="Har kaam ka [[tool]]", covers=["product-research-scorer", "meta-ads-ecommerce", "supplier-sourcing-guide"],
         sub="Research, ads, sourcing, tracking."),
    dict(slug="90-days", kind="hero", tag="90-DAY PLAN", head="13 hafte. [[Ek store]]. Real numbers.", sub="Week-by-week tasks + weekly numbers sheet.",
         covers=["90-day-launch-planner", "store-policies-pack", "whatsapp-order-scripts"]),
    dict(slug="founder-pass", kind="offer", tag="FOUNDER PASS", head="Course + 11 tools, [[ek]] price", sub="Instant WhatsApp delivery"),
]
CAPTIONS = [
    "Online store shuru karna hai lekin samajh nahi aata kahan se? 🛒\nStoreline: e-commerce course + 11 tools — Daraz, Shopify, Meta ads aur COD.\nWhatsApp 0314-7352474\n#ecommercepakistan #daraz #shopify",
    "Winning product ke 5 signs — save karo aur apne next product ko check karo 📌\n#productresearch #onlinebusiness",
    "Orders zyada, profit kam? Formula dekho — ads aur returns ke baad hi asli profit hai.\n#profit #codorders",
    "Zyada orders ≠ zyada profit. RTO 25% ho to aadha profit courier kha jata hai.\n#ecommercetips",
    "Daraz pe traffic ready hai, Shopify pe apna brand aur margin. Best: dono — sahi waqt par.\nAap kis se shuru kar rahe ho? 👇\n#darazseller #shopifypakistan",
    "COD returns kam karne ke 5 rules jo har store owner ko pata hone chahiye.\n#rto #courier",
    "Research se tracking tak — har kaam ka ek tool.\n#storeline #ecommercetools",
    "90 din ka plan: 13 hafte, har hafte ek kaam, aur real numbers.\nKaun shuru kar raha hai? 🙋\n#90daychallenge #startup",
    "Founder Pass: course + 11 tools — Rs 7,999 (value Rs 36,880).\nInstant WhatsApp delivery · JazzCash/Easypaisa/Bank\n#storeline",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + YouTube Shorts. Post 1 launch day, phir roz ek. Har post ka 15–30 sec reel version banao "
                "(screen recording of the calculator/tracker works great). Stories: polls ('Daraz ya Shopify?'), Q&A. Pehle ghante mein comments ka jawab.")

ADS_ = [
    dict(slug="course", kind="product", product="ecommerce-launch-course", tag="COURSE", head="Online store, [[step by step]]", cta="Order now"),
    dict(slug="founder-pass", kind="offer", tag="FOUNDER PASS", head="Course + 11 tools. [[Rs 7,999]]", sub="Daraz · Shopify · Meta ads · COD"),
    dict(slug="profit", kind="product", product="profit-pricing-calculator", dark=False, head="Asli profit [[kitna]] hai?", cta="Get calculator"),
    dict(slug="rto", kind="product", product="cod-courier-tracker", head="Returns [[kam]], profit zyada", cta="Get tracker"),
    dict(slug="no-guess", kind="hero", tag="PRODUCT RESEARCH", head="Product [[guess]] mat karo — score karo.", sub="Weighted scorer: TEST, MAYBE ya SKIP.",
         covers=["product-research-scorer", "supplier-sourcing-guide", "ecommerce-launch-course"]),
    dict(slug="daraz", kind="product", product="daraz-seller-playbook", head="Daraz par [[sales]] shuru", cta="Get playbook"),
    dict(slug="why-fail", kind="list", head="Online stores [[fail]] kyun hote hain?", size=84,
         rows=[("Galat product", "Research scorer"), ("Profit ka andaza", "Profit calculator"), ("COD returns", "Tracker + scripts")],
         covers=["product-research-scorer", "profit-pricing-calculator", "cod-courier-tracker"]),
    dict(slug="meta-ads", kind="product", product="meta-ads-ecommerce", dark=False, head="Ads jo [[orders]] laayein", cta="Get guide"),
    dict(slug="shopify", kind="product", product="shopify-setup-checklist", head="Shopify store, [[ek weekend]] mein", cta="Get checklist"),
]
ADS = ADS_
AD_COPY = [
    ("Product research se Daraz, Shopify, Meta ads aur COD tak — 8 modules, Roman Urdu + English. Rs 2,990.", "E-commerce Store Launch Course", "Send WhatsApp message"),
    ("Course + 11 tools: research scorer, profit calculator, COD tracker, ads guide, scripts, policies. Rs 7,999.", "Storeline Founder Pass", "Send WhatsApp message"),
    ("Ads, returns aur Daraz fees ke baad asli profit — aur max ad cost per order.", "Profit & Pricing Calculator", "Send WhatsApp message"),
    ("City aur courier ke hisaab se returns dekho, unconfirmed orders pakro, profit after ads jaano.", "COD, RTO & Courier Tracker", "Send WhatsApp message"),
    ("10 product ideas ko score karo — problem, demo, margin, competition, shipping, repeat. TEST ya SKIP.", "Stop guessing products", "Learn more"),
    ("Listing formula, pricing, ranking factors aur campaign-day checklist.", "Daraz Seller Playbook — Rs 1,490", "Send WhatsApp message"),
    ("Online stores 3 wajah se fail hote hain: galat product, profit ka andaza, COD returns. Teeno ka fix.", "Fix your store", "Learn more"),
    ("Pixel, testing structure, 5 creative types, kill/scale rules — Pakistan ke COD stores ke liye.", "Meta Ads for E-commerce", "Send WhatsApp message"),
    ("Theme, pages, COD, pixel, speed — Shopify store checklist.", "Shopify Store Setup Checklist", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 20–40, Advantage+ audience. Rs 1,500–3,000/day; start with ads 01, 02, 05, 07. "
           "Turn off ads with CTR < 0.8% after ~Rs 1,500. No income claims — copy promises skills and tools, not earnings.")

RESEARCH_SUMMARY = ("**Why this niche:** e-commerce training is one of the biggest skill categories in Pakistan — DigiSkills' free Shopify Development & Dropshipping "
                    "course lists 24,123 enrolled trainees (Aug 2026 batch), NAVTTC, UMT (AI-driven e-commerce with Shopify & Meta Ads) and LUMS run e-commerce programmes, "
                    "and many Urdu Daraz/Shopify courses sell on Udemy. Storeline sells the practical tools those learners need to actually launch.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Founder Pass), quick replies, labels.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Socials** — Instagram, Facebook, TikTok, YouTube: logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 05, 07 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day.
6. **Proof** — screen-record the profit calculator and tracker for reels; real demos beat claims."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no conflicting 'Storeline' brand (3 Dec 2026); do a trademark check.\n"
              "- Domain storeline.pk and handles not purchased.\n"
              "- Daraz commissions/fees, Shopify plan prices, payment gateways and customs duties change — the files tell buyers to check current values.\n"
              "- Wholesale market names are examples; buyers should confirm locally.")
