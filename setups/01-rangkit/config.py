"""Setup 01 — Rangkit (Pakistan): clothing / fashion brand launch & growth kit."""
import filegen

BRAND = dict(
    name="Rangkit", wordmark="rangkit", domain="rangkit.pk", market="local",
    tagline="Apna clothing brand launch karo — proper tareeqe se",
    promise="Ready-to-use kits for Pakistani clothing brands: launch plan, Meta ads, COD tracking, costing, photoshoot, captions and WhatsApp sales scripts.",
    name_story="'Rang' (colour) + 'kit' — a colourful, ready-to-use toolkit for fashion sellers; short, easy to say in Urdu and English.",
    primary="#B4235A", accent="#E8A33D", highlight="#FFD66B", ink="#1E1418", paper="#FBF6F1", soft="#F6E7EC",
    display_font="Fraunces", whatsapp="923147352474", handle="@rangkit.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal/business use for your own brand. Reselling or sharing these files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="Apna clothing brand [[launch]] karo",
    banner_sub="12 ready kits · Meta ads · COD tracker · costing · captions",
    banners={"facebook-cover": (1640, 624), "instagram-highlight-banner": (1080, 1080), "youtube-banner": (2560, 1440), "og-image": (1200, 630)},
)

CATEGORIES = {"launch": "Launch", "ads": "Meta Ads", "ops": "Orders & Ops", "content": "Content"}
CAT_STYLE = {"launch": ("#B4235A", "#FFFFFF", "#FFD66B"), "ads": ("#1E1418", "#FFFFFF", "#E8A33D"),
             "ops": ("#2F5D50", "#FFFFFF", "#FFD66B"), "content": ("#F6E7EC", "#1E1418", "#B4235A")}

# ------------------------------------------------------------------ product contents
LAUNCH_BLUEPRINT = """
# Your 30-day launch roadmap
Ye blueprint ek **naye ya chhote clothing brand** ke liye hai — chahe aap unstitched lawn bech rahe hon, stitched kurtis, kids wear ya men's shalwar kameez. Har week ka kaam clear hai.

> Rule #1: Pehle 20 orders ka target rakho, phir scale karo. Bade stock se shuru mat karo.

## Week 1 — Foundation
- **Niche choose karo:** ek audience + ek product line (e.g. "working women ke liye ready-to-wear cotton kurtis, Rs 2,500–3,500").
- **Brand name + handle check:** Instagram, Facebook, TikTok par same handle available ho. Domain .pk check karo.
- **Costing sheet bharo** (Product 04) — har design ka landed cost aur 2.2x–2.8x retail price.
- **Supplier lock:** 2 suppliers ke samples mangwao, fabric GSM, colour fastness aur stitching check karo.
- **Policies likho** (Product 12): exchange, delivery time, COD charges.

## Week 2 — Content & shoot
- 8–12 designs ka **phone photoshoot** (Product 05). Har design: 1 front, 1 side/back, 1 close-up fabric, 1 lifestyle.
- 15 posts + 10 reels ready karo **launch se pehle** — page khali na lage.
- Size chart, fabric details, care instructions har post ke caption mein.

## Week 3 — Soft launch
- Family/friends + WhatsApp broadcast (Product 07) se pehle 5–10 orders.
- Courier account banao (TCS, Leopards, PostEx, Trax, M&P — COD remittance cycle compare karo).
- COD tracker (Product 03) mein har order ka status daily update.

## Week 4 — Paid launch
- Meta ads playbook (Product 02) follow karo: Rs 1,500–3,000/day test budget, 3 creatives, 1 audience.
- Har 3 din results dekho: CPM, CTR, cost per message, cost per order.
- Jo creative chal raha hai usko duplicate karo, jo nahi chal raha usko band.

---
# Launch checklist
[ ] Brand name, logo, handles same everywhere
[ ] 12+ products ki photos aur prices final
[ ] Size chart (inches) har stitched product ke liye
[ ] Exchange / return policy published
[ ] Courier account active, packing material ready (flyers, thank-you card)
[ ] WhatsApp Business: catalogue, away message, quick replies
[ ] Meta Business Suite: page + Instagram connected, payment method added
[ ] COD tracker + costing sheet ready
[ ] First 15 posts scheduled

# Numbers to know before launch
| Metric | Healthy starting range | Kyun zaroori hai |
|---|---|---|
| Gross margin | 50–65% | Ads + returns ke baad profit bachta hai |
| COD return (RTO) rate | 10–25% (aim below 15%) | Har return par 2 taraf ka shipping loss |
| Cost per order (ads) | Retail price ka 10–20% | Isse zyada ho to creative/offer change karo |
| Repeat customer rate | 20%+ after 3 months | Sasta growth repeat customers se aata hai |

> These ranges are common starting benchmarks, not guarantees. Apne pehle 30 din ke numbers se apni baseline banao.

# Positioning in one line
Fill karo: **"Hum [audience] ke liye [product] banate hain jo [benefit] — [price range] mein."**
Example: "Hum university girls ke liye printed cotton co-ords banate hain jo garmi mein comfortable aur Instagram-ready hain — Rs 2,800–3,900 mein."
"""

META_ADS = """
# Meta ads for clothing brands — the simple system
Ye playbook un sellers ke liye hai jo Facebook/Instagram par COD orders chahte hain. Hum **Messages (WhatsApp)** aur **Sales (website)** dono setups cover karte hain.

## Step 1 — Account setup
- Meta Business Suite mein Page + Instagram connect karo.
- Ad account currency **PKR** rakho; payment ke liye debit card (international transactions on).
- Website hai to **Meta Pixel + Conversions API** lagao (Shopify par app se 5 minute ka kaam).

## Step 2 — Campaign structure (test phase)
| Level | Setting |
|---|---|
| Campaign | Objective: Sales (website) ya Engagement → Messages (WhatsApp) |
| Budget | Rs 1,500–3,000/day, Advantage campaign budget ON |
| Ad set | Pakistan ya top cities, age 20–45, gender as per product, Advantage+ audience |
| Placements | Advantage+ placements (Reels + Feed + Stories) |
| Ads | 3–5 creatives: 2 reels, 1 carousel, 1 static offer |

## Step 3 — Creatives that sell clothes
1. **Try-on reel (7–15 sec):** model walks, turns, fabric close-up — text: design name + price.
2. **Carousel:** 5–8 designs, har card par price aur "COD available".
3. **Fabric proof:** stretch, light test, wash test — trust banata hai.
4. **Offer post:** "Free delivery on 2+ suits" ya "Eid pre-order".
5. **UGC/unboxing:** real customer packaging video (permission ke saath).

> Hook pehle 2 second mein: "Rs 2,999 mein office-ready kurti?" / "Ye lawn 3 wash ke baad bhi aisi hai."

## Step 4 — Reading results (har 3 din)
| Signal | Meaning | Action |
|---|---|---|
| CTR below 0.8% | Creative weak | Naya hook / first frame |
| Many messages, few orders | Price ya reply speed issue | WhatsApp scripts (Product 07), reply < 10 min |
| High add-to-cart, low purchase | Checkout / delivery charges issue | Free delivery threshold test karo |
| Cost per order rising | Creative fatigue | Har 7–10 din 2 naye creatives |

## Step 5 — Scaling rules
- Jo ad set 3 din tak target cost per order se neeche hai, uska budget **20% badhao** (har 2–3 din).
- Winner creative ko 3 variations mein banao (naya hook, naya music, naya model).
- Retargeting: last 30 din ke video viewers + page engagers ke liye "Still thinking? COD + easy exchange" ad.

---
# Ad copy formulas
- **Problem → product:** "Garmi mein heavy lawn se tang? Ye breathable cotton kurti Rs 2,750 — COD all Pakistan."
- **Proof:** "3 wash test ke baad bhi colour same. Dekh lo khud."
- **Scarcity (sach ho to):** "Sirf 40 pieces bane hain is print ke."
- **Bundle:** "Koi bhi 2 suits lo — delivery free."

# Budget planner (monthly)
| Phase | Daily budget | Goal |
|---|---|---|
| Test (week 1–2) | Rs 1,500–3,000 | 3 winning creatives find karna |
| Optimise (week 3–4) | Rs 3,000–6,000 | Cost per order stable karna |
| Scale (month 2+) | +20% every 2–3 days | Profitable volume |

> Never spend money you can't afford to lose on tests. Results vary by product, price and creative.
"""

PHOTOSHOOT = """
# Phone photoshoot guide for clothing
Professional photographer ke bina bhi achhi product photos ban sakti hain. Aapko chahiye: **phone, khidki ki roshni, saaf background, aur ek plan.**

## Gear (Rs 0–5,000)
- Phone with portrait mode (2020+ model kaafi hai)
- Tripod with phone holder (Rs 1,000–2,000)
- White/beige bedsheet ya foam board background
- Steamer ya iron — **wrinkles sab se zyada photo kharab karte hain**
- Optional: 1 ring light (shadows soft karne ke liye, direct front mein nahi)

## Light
- Subah 9–11 ya shaam 3–5 ki khidki ki roshni best hai.
- Direct dhoop nahi — sheer curtain lagao.
- Product ko khidki ke **side** par rakho, phone khidki ki taraf peeth kar ke.

## Shot list (har design)
| # | Shot | Kyun |
|---|---|---|
| 1 | Full front (model ya mannequin) | Main listing photo |
| 2 | Back / side | Fitting dikhata hai |
| 3 | Fabric close-up (texture + print) | Quality trust |
| 4 | Detail: neckline, embroidery, buttons | Value justify karta hai |
| 5 | Flat lay (dupatta, shirt, trouser) | Unstitched ke liye zaroori |
| 6 | Lifestyle (cafe, garden, office) | Ads aur reels ke liye |
| 7 | 10-sec video: twirl / walk | Reels + ads |

## Settings
- Gridlines ON, lens saaf karo.
- Portrait mode sirf lifestyle ke liye; product shots normal mode mein (edges sharp).
- Exposure thoda kam rakho — white kapre burn na hon.
- 4:5 ratio (1080×1350) Instagram feed ke liye; 9:16 reels ke liye.

## Editing (free apps)
1. Snapseed / Lightroom Mobile: exposure, white balance, shadows.
2. **Colour accurate rakho** — real kapre se match karo, warna returns badhte hain.
3. Background clean: CapCut / Canva background remover.
4. Same preset har photo par — feed consistent lagti hai.

> Har photo ke saath caption mein fabric, size aur colour note likho: "Colour may vary slightly due to screen settings."

---
# Model & pose tips
- Model ke haath jaib mein ya dupatta pakarte hue — natural lagta hai.
- 3/4 angle body ko slim aur outfit ko 3D dikhata hai.
- Shoes aur jewellery simple — focus kapre par.
- Kids wear: playing shots, seedha pose kam.

# Shoot-day checklist
[ ] Sab designs steam/press
[ ] Phone charged + storage free
[ ] Background + tripod set
[ ] Shot list printed
[ ] Har design ka naam/code card photo mein pehle frame mein (sorting asaan)
[ ] Backup: Google Photos / Drive upload same din
"""

CAPTIONS = """
# 100 caption bank (Roman Urdu + English)
Copy karo, apna design name aur price daalo. [brackets] wali jagah apni detail.

## New arrival (20)
1. New drop 🌸 [Design name] — soft cotton, breathable aur office-ready. Rs [price] · COD all Pakistan.
2. Ye print aap ne pehle kahin nahi dekha hoga. Limited pieces. DM "PRICE".
3. Fresh off the rack: [collection] is here. Sizes S–XL.
4. Summer ka perfect jora — [fabric], [colour], Rs [price].
5. Aaj ka look: [design] + white trouser. Simple, classy, comfy.
6. Just landed ✨ 3-piece lawn with chiffon dupatta.
7. Naya stock, purani quality. [Design] ab available.
8. Weekend outfit sorted: [design].
9. Minimal embroidery, maximum compliments.
10. Comfort jo style ke saath compromise na kare.
11. Unstitched? Stitched? Dono available — DM size.
12. Pastels are back 💗 [design] in 3 colours.
13. Wear it to work, wear it to dinner.
14. [Collection] Vol. 2 is live. Link in bio / WhatsApp [number].
15. Fabric itna soft ke utaarne ka dil na kare.
16. Mother-daughter matching available 👩‍👧
17. Office girls, ye aap ke liye hai.
18. Rang jo garmi mein bhi fresh lagein.
19. Pre-order open — delivery [date] tak.
20. Restocked on demand: [design].

## Trust & proof (20)
21. 3 wash ke baad bhi colour same — dekhiye video.
22. Real photos, no filters. Jo dekhenge wahi milega.
23. Easy exchange within 7 days (size issue).
24. COD available — pehle dekho, phir pay karo.
25. Packed with love 💌 Har order ke saath thank-you note.
26. Customer ne bheji photo (permission ke saath). Thank you [name]!
27. Fabric close-up: ye hai asli quality.
28. Stitching dekhiye — double seams, neat finishing.
29. Size chart inches mein — highlights mein.
30. Delivery 3–5 working days, all Pakistan.
31. Hum har piece khud check karte hain dispatch se pehle.
32. Behind the scenes: aaj ki packing.
33. Lawn ka GSM? [number]. Thin nahi, transparent nahi.
34. Colour accuracy note: screen ke hisaab se thoda farq ho sakta hai.
35. Aap ke reviews hamari motivation hain.
36. Return policy simple: [policy].
37. Shopping se pehle sawal? WhatsApp karein, 10 minute mein reply.
38. 100% cotton — tag dekhiye.
39. Ye hum ne apni ammi ke liye banaya tha, ab aap ke liye.
40. Small business hai, bara dil hai.

## Offer & urgency — sirf sach wali (20)
41. 2 suits lo, delivery free.
42. Eid pre-order: [date] tak order karein, chaand raat se pehle delivery.
43. Sirf [number] pieces bane hain is print ke.
44. Weekend deal: Rs [x] off on all kurtis.
45. Bundle: shirt + trouser + dupatta Rs [price].
46. First order? Code [CODE] se 10% off.
47. Sale ends tonight 12 baje.
48. Last 5 pieces in size M.
49. Free gift with orders above Rs [x].
50. Family pack: 3 suits Rs [price].
51. Wedding season edit — order by [date].
52. Back to office sale.
53. Winter preview — early bird price.
54. Clearance: purane designs Rs [price].
55. Flash sale 2 ghante — story check karein.
56. Matching pair deal (mother + daughter).
57. Restock alert — pichli dafa 2 din mein khatam hua tha.
58. Pay advance, get free delivery.
59. Student discount with valid ID.
60. Ramzan timing: orders 24/7, dispatch daily.

## Engagement (20)
61. Konsa colour? 1, 2 ya 3? Comment karein.
62. Lawn ya cotton — aap ki pick?
63. Is print ko naam dein 👇
64. Tag karein us dost ko jis par ye suit perfect lagega.
65. Office look ya party look? Vote karein.
66. Aap ka size? S, M, L, XL — hum next stock plan kar rahe hain.
67. Unstitched ya stitched — aap kya prefer karte hain?
68. Next collection ka theme suggest karein.
69. Save karein — Eid shopping list ke liye.
70. Kis city se ho? Delivery time batate hain.
71. Is dupatta ko kaise style karenge?
72. Swipe: ek suit, 3 looks.
73. Guess the price 👀
74. Aap ki favourite designer kaun hai aur kyun?
75. Ye ya wo? Story poll.
76. Behind the scenes chahiye? Comment "BTS".
77. Rate karein 1–10.
78. Aap ke wardrobe ka MVP konsa suit hai?
79. Ammi ki pasand ya aap ki?
80. Weekend plans? Outfit hum se.

## Reels hooks (20)
81. "Rs 2,999 mein office-ready?"
82. "Ye lawn transparent hai ya nahi? Test dekho."
83. "1 suit, 3 looks."
84. "Packing my 100th order 🥹"
85. "Ammi ne kaha ye bik nahi sakta… 2 din mein sold out."
86. "Unboxing customer ka order."
87. "Fabric se final suit tak — 30 second mein."
88. "Size chart samajhna seekho 15 second mein."
89. "Eid shopping list for working women."
90. "Garmi mein kya pehnein? 3 fabrics."
91. "Customer said ye photo se bhi achha hai."
92. "Small business day in my life."
93. "Dupatta styling: 4 ways."
94. "Is print ki story."
95. "Hum price kaise decide karte hain (honestly)."
96. "COD order kaise kaam karta hai?"
97. "Wrong size? Exchange aise hota hai."
98. "Wash test: before vs after."
99. "Matching mother-daughter reveal."
100. "Last piece — kis ko milega?"

> Fake reviews, fake scarcity ya "sirf aaj" jab sach na ho — mat likho. Meta aur customers dono pakar lete hain.
"""

AI_PROMPTS = """
# AI prompt pack for fashion brands
ChatGPT, Gemini ya Claude mein copy-paste karo. **[brackets]** apni detail se replace karo. Har prompt ke baad output check karo — facts (fabric, price, delivery) khud verify karo.

## Product descriptions
1. "You are a copywriter for a Pakistani clothing brand. Write a product description for [design name]: [fabric], [pieces], [colour], [embroidery/print], price Rs [price]. Audience: [audience]. Give: 1 headline, 3 bullet benefits, fabric & care, size note. Mix simple English and Roman Urdu. Max 90 words."
2. "Rewrite this description in 3 tones: elegant, friendly, Gen-Z. Keep facts the same: [paste]."
3. "Write 5 SEO product titles for [product] for Daraz and my Shopify store. Include fabric, type and occasion."

## Captions & content
4. "Give me 20 Instagram captions for [collection] in Roman Urdu + English. Mix: 5 new arrival, 5 trust, 5 engagement, 5 offer. No fake urgency."
5. "Make a 14-day content calendar for a clothing brand selling [product] to [audience]. Include reel ideas, carousel ideas and story polls. Table format."
6. "Write 10 reel hooks (under 8 words) for [product] that make women stop scrolling."
7. "Turn this customer message into a short testimonial post (keep it real, don't add claims): [paste]."

## Ads
8. "Write 5 Meta ad primary texts for [product] at Rs [price], COD all Pakistan. Each under 125 characters, first line is a hook."
9. "Give 10 headline options (max 40 characters) for a Facebook ad selling [product]."
10. "Here are my ad results: [paste CTR, CPM, cost per message, orders]. Diagnose what is weak (creative, offer, audience or follow-up) and suggest 3 tests."

## Customer service
11. "Write polite WhatsApp replies in Roman Urdu for: price query, size query, delivery time, COD charges, exchange request, late delivery complaint."
12. "A customer is angry that the colour is different from the photo. Write a calm reply that apologises, explains screen variation, and offers exchange per our policy: [policy]."
13. "Write an order-confirmation message asking the customer to reply YES to confirm their COD order (to reduce returns)."

## Business
14. "Calculate my selling price: fabric Rs [x], stitching Rs [y], packaging Rs [z], courier Rs [c], target margin [m]%. Show the formula."
15. "Suggest 10 collection names for a [season] collection with a [theme] vibe — short, easy to pronounce in Urdu and English."
16. "List 15 questions to ask a new fabric supplier before ordering in bulk."
17. "Make a return-reduction plan for COD orders: confirmation calls, address checks, packaging and policies."

## Images (Midjourney / DALL·E / Gemini)
18. "Flat lay of a pastel lawn 3-piece suit on beige linen, soft window light, top view, minimal props, 4:5."
19. "Lifestyle mood board: young Pakistani woman in a printed cotton kurti at a Lahore cafe, natural light, candid." (Use AI images for mood boards/ideas only — product photos must be your real product.)

> Honest selling: AI se banai cheezein (photos ya reviews) ko real product ya real customer bata kar mat dikhao.
"""

EID_PLANNER = """
# Eid & sale-season campaign planner
Pakistani fashion ki saal mein 4 bari selling windows hoti hain: **Ramzan/Eid-ul-Fitr, Eid-ul-Adha, Summer lawn launch, Wedding/winter season.** Har window ke liye ye 6-week plan use karo.

## The 6-week countdown
| Week | Kaam |
|---|---|
| -6 | Designs final, fabric order, sampling |
| -5 | Photoshoot, pre-order page/post ready |
| -4 | Teasers (stories, "coming soon" reel), WhatsApp list ko early-access message |
| -3 | **Pre-order launch** — delivery date clearly likho |
| -2 | Ads scale, bundles, size restock |
| -1 | Last delivery date announce, "order by [date] for Eid delivery" |
| Eid week | Thank-you posts, UGC repost, post-Eid sale plan |

## Ramzan specifics
- Sehri ke baad aur iftar ke baad ads ka engagement zyada hota hai — in waqton par stories/posts schedule karo.
- Courier cut-off dates pehle se poochho (Eid se 5–7 din pehle).
- Chaand raat delivery ka wada sirf tab karo jab courier confirm kare.

## Offers that work (choose 1–2, not all)
- Pre-order discount (e.g. 10%) — cash flow milta hai
- Free delivery on 2+ suits
- Family bundle (3 suits)
- Free gift (scrunchie, pouch) above Rs [x]

## Stock planning
| Design | Sizes | Qty S | Qty M | Qty L | Qty XL | Pre-orders | To produce |
|---|---|---|---|---|---|---|---|
| Example: Gulnar | S–XL | 10 | 20 | 20 | 10 | 35 | 25 |

> Pehli dafa: total stock ka 60% best-sellers mein, 40% naye designs mein.

---
# Campaign content plan (3 weeks)
## Week A — Tease
- Reel: fabric close-ups with "Eid collection loading…"
- Story poll: colour choice
- WhatsApp broadcast: early access list
## Week B — Launch
- Carousel: full collection with prices
- Reel: try-on, 1 suit 3 looks
- Ads: 2 reels + 1 carousel
## Week C — Push
- "Last date for Eid delivery" posts
- Customer UGC
- Bundle offer ad

# Post-season review
[ ] Top 5 designs by orders
[ ] Return rate by design and city
[ ] Cost per order by creative
[ ] Leftover stock plan (clearance / next season)
[ ] What to repeat next year
"""

def cod_tracker(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "COD Order & Return Tracker", [
        dict(name="Orders", intro="Har order yahan likho. Status dropdown se choose karo. Profit aur RTO khud calculate hota hai.",
             headers=["Order date", "Order #", "Customer", "City", "Phone", "Design", "Qty", "Price (Rs)", "Delivery charged", "Courier", "Tracking #",
                      "Status", "Product cost", "Shipping cost", "Profit (Rs)"],
             rows=[["2026-12-01", "RK-1001", "Ayesha", "Lahore", "03xx-xxxxxxx", "Gulnar 3pc", 1, 3490, 200, "Leopards", "LP123", "Delivered", 1450, 250, None],
                   ["2026-12-01", "RK-1002", "Sana", "Karachi", "03xx-xxxxxxx", "Mehr kurti", 2, 5500, 0, "PostEx", "PX456", "Returned", 2200, 500, None],
                   ["2026-12-02", "RK-1003", "Hina", "Multan", "03xx-xxxxxxx", "Zoya co-ord", 1, 3900, 200, "TCS", "TC789", "In transit", 1700, 260, None]],
             fill_rows=200, date_cols=["A"], widths=[12, 10, 14, 12, 14, 16, 6, 11, 11, 11, 12, 12, 12, 12, 12],
             formulas={"O": '=IF(L{r}="Delivered",H{r}+I{r}-M{r}-N{r},IF(L{r}="Returned",-N{r}*2,0))'},
             dropdowns={"L": ["Confirmed", "Dispatched", "In transit", "Delivered", "Returned", "Cancelled"],
                        "J": ["TCS", "Leopards", "PostEx", "Trax", "M&P", "BlueEx", "Other"]},
             highlight_rules={"L": ("equal", '"Returned"', "F8D7DA")},
             money_cols=["H", "I", "M", "N", "O"], totals={"H": "sum", "O": "sum"}),
        dict(name="Dashboard", intro="Orders sheet se khud update hota hai.",
             headers=["Metric", "Value", "Note"],
             rows=[["Total orders", '=COUNTA(Orders!B5:B207)', ""],
                   ["Delivered", '=COUNTIF(Orders!L5:L207,"Delivered")', ""],
                   ["Returned (RTO)", '=COUNTIF(Orders!L5:L207,"Returned")', ""],
                   ["RTO rate", '=IFERROR(B7/(B6+B7),0)', "Aim below 15%"],
                   ["Revenue delivered (Rs)", '=SUMIF(Orders!L5:L207,"Delivered",Orders!H5:H207)', ""],
                   ["Net profit (Rs)", '=SUM(Orders!O5:O207)', "After product + shipping, before ads"],
                   ["Ad spend this month (Rs)", 0, "Type your Meta spend"],
                   ["Profit after ads (Rs)", '=B10-B11', ""]],
             widths=[28, 18, 34]),
        dict(name="By city", intro="Kaunse shehar se returns zyada aa rahe hain — un cities ke liye advance/partial payment rule lagao.",
             headers=["City", "Orders", "Returned", "RTO %"],
             rows=[[c, f'=COUNTIF(Orders!D5:D207,A{{r}})', f'=COUNTIFS(Orders!D5:D207,A{{r}},Orders!L5:L207,"Returned")', '=IFERROR(C{r}/B{r},0)']
                   for c in ["Karachi", "Lahore", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar", "Quetta", "Hyderabad", "Sialkot", "Gujranwala", "Other"]],
             pct_cols=["D"], widths=[16, 10, 10, 10]),
    ])


def costing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Product Costing & Pricing Calculator", [
        dict(name="Costing", intro="Yellow columns bharo. Landed cost, suggested price aur margin khud nikalta hai. Markup column 2.2–2.8 se shuru karo.",
             headers=["Design", "Fabric (Rs)", "Stitching (Rs)", "Embroidery/print (Rs)", "Trims & tags (Rs)", "Packaging (Rs)", "Shipping to you (Rs)",
                      "Landed cost", "Markup x", "Suggested price", "Round price", "Ad cost/order", "Avg RTO loss", "Profit/order", "Margin %"],
             rows=[["Gulnar 3pc lawn", 900, 0, 250, 60, 70, 40, None, 2.4, None, 3490, 450, 120, None, None],
                   ["Mehr kurti (stitched)", 650, 350, 0, 50, 70, 30, None, 2.5, None, 2990, 400, 100, None, None],
                   ["Zoya co-ord", 800, 450, 0, 60, 80, 40, None, 2.3, None, 3790, 450, 120, None, None]],
             fill_rows=40, widths=[22] + [12] * 14,
             formulas={"H": "=SUM(B{r}:G{r})", "J": "=ROUND(H{r}*I{r},-1)", "N": "=K{r}-H{r}-L{r}-M{r}", "O": "=IFERROR(N{r}/K{r},0)"},
             money_cols=list("BCDEFGHJKLMN"), pct_cols=["O"],
             highlight_rules={"O": ("lessThan", "0.2", "F8D7DA")}),
        dict(name="Break-even", intro="Kitne orders par ads ka kharcha nikalta hai?",
             headers=["Input", "Value"],
             rows=[["Monthly fixed costs (Rs) — rent, salaries, apps", 40000], ["Monthly ad budget (Rs)", 60000],
                   ["Average profit per order before ads (Rs)", 1200], ["Orders needed to break even", "=ROUNDUP((B5+B6)/B7,0)"],
                   ["Orders per day needed", "=ROUNDUP(B8/30,0)"]], widths=[46, 16], money_cols=["B"]),
    ])


def content_calendar(path, p, cfg):
    ideas = [("Reel", "Try-on: new arrival", "Hook: 'Rs 2,999 mein office-ready?'"), ("Carousel", "Collection with prices", "5–8 designs, COD note"),
             ("Story", "Poll: colour choice", ""), ("Reel", "Fabric/wash test", "Proof builds trust"), ("Post", "Customer photo (with permission)", ""),
             ("Reel", "Packing orders BTS", ""), ("Carousel", "1 suit 3 looks", ""), ("Story", "Q&A: sizes", "Size chart link"),
             ("Reel", "Dupatta styling 4 ways", ""), ("Post", "Offer: free delivery 2+", "Only if real"), ("Reel", "Day in my small business", ""),
             ("Carousel", "Fabric guide: lawn vs cotton vs khaddar", ""), ("Story", "Restock countdown", ""), ("Reel", "Unboxing customer order", ""),
             ("Post", "Policy: exchange in 7 days", ""), ("Reel", "Mother-daughter matching", ""), ("Carousel", "Bestsellers this week", ""),
             ("Story", "This or that", ""), ("Reel", "From fabric to final suit", ""), ("Post", "Thank-you / milestone", ""),
             ("Reel", "Price breakdown honest talk", ""), ("Carousel", "Office week outfits", ""), ("Story", "Quiz: guess the price", ""),
             ("Reel", "Size guide in 15 sec", ""), ("Post", "New collection teaser", ""), ("Reel", "Model walk + twirl", ""),
             ("Carousel", "Care instructions", ""), ("Story", "Behind the scenes shoot", ""), ("Reel", "Last pieces", "Only if true"), ("Post", "Month recap", "")]
    filegen.xlsx(path, cfg.BRAND, "30-Day Content Calendar", [
        dict(name="Calendar", intro="Start date B5 mein likho, baaki dates khud ban jayengi. Status dropdown se update karo.",
             headers=["Day", "Date", "Format", "Idea", "Note / hook", "Caption ref (bank #)", "Status", "Reach", "Messages"],
             rows=[[i, "2026-12-05" if i == 1 else "=B{}+1".format(4 + i - 1), f, t, n, "", "Planned", None, None] for i, (f, t, n) in enumerate(ideas, 1)],
             date_cols=["B"], widths=[6, 12, 10, 36, 30, 14, 12, 10, 10], dropdowns={"G": ["Planned", "Shot", "Edited", "Posted"], "C": ["Reel", "Carousel", "Post", "Story"]},
             totals={"H": "sum", "I": "sum"}),
    ])


def supplier_inventory(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Supplier & Inventory Sheet", [
        dict(name="Inventory", intro="Stock in/out likho. Reorder flag tab aata hai jab stock reorder level se neeche ho.",
             headers=["SKU", "Design", "Size", "Opening stock", "Received", "Sold", "Returned to stock", "In hand", "Reorder level", "Reorder?", "Supplier"],
             rows=[["GUL-M", "Gulnar 3pc", "M", 20, 10, 18, 2, None, 5, None, "Faisalabad Textiles"],
                   ["GUL-L", "Gulnar 3pc", "L", 20, 0, 17, 1, None, 5, None, "Faisalabad Textiles"],
                   ["MEH-S", "Mehr kurti", "S", 15, 0, 6, 0, None, 4, None, "Home stitching unit"]],
             fill_rows=120, widths=[10, 18, 6, 12, 10, 8, 14, 10, 12, 10, 20],
             formulas={"H": "=D{r}+E{r}-F{r}+G{r}", "J": '=IF(A{r}="","",IF(H{r}<=I{r},"REORDER","OK"))'},
             highlight_rules={"J": ("equal", '"REORDER"', "F8D7DA")}, dropdowns={"C": ["XS", "S", "M", "L", "XL", "XXL", "Free", "Unstitched"]}),
        dict(name="Suppliers", intro="Har supplier ki details aur rating. Samples check kiye bina bulk order mat do.",
             headers=["Supplier", "City", "Contact", "Product", "MOQ", "Price/unit (Rs)", "Lead time (days)", "Quality 1-5", "On-time 1-5", "Score", "Notes"],
             rows=[["Faisalabad Textiles (example)", "Faisalabad", "03xx", "Lawn 3pc", 50, 850, 10, 4, 4, None, "GSM 110, colour fast"]],
             fill_rows=25, widths=[26, 12, 12, 14, 7, 12, 12, 10, 10, 8, 26], formulas={"J": "=IFERROR(AVERAGE(H{r}:I{r}),\"\")"}, money_cols=["F"]),
        dict(name="Purchase orders", intro="Har PO ka record.",
             headers=["PO #", "Date", "Supplier", "Item", "Qty", "Rate (Rs)", "Amount", "Advance paid", "Balance", "Expected date", "Received?"],
             rows=[], fill_rows=60, widths=[8, 11, 20, 18, 7, 10, 12, 12, 12, 12, 10],
             formulas={"G": "=IF(E{r}=\"\",\"\",E{r}*F{r})", "I": "=IF(G{r}=\"\",\"\",G{r}-H{r})"}, dropdowns={"K": ["Yes", "Partial", "No"]},
             money_cols=["F", "G", "H", "I"]),
    ])


WA_SCRIPTS = """
# WhatsApp sales scripts
WhatsApp Business mein **Quick Replies** bana lo (Settings → Business tools → Quick replies). Shortcut ke saath likha hai.

## /hi — Greeting
Assalam o Alaikum! 🌸 Rangkit mein khush aamdeed. Aap konsa design dekh rahi hain? Screenshot bhej dein, main price aur sizes bata deti hoon.

## /price — Price query
[Design] ki price Rs [price] hai. Isme [pieces] shamil hain. Fabric: [fabric]. Delivery all Pakistan 3–5 din, COD available. Size bata dein to order confirm kar doon?

## /size — Size help
Hamara size chart (inches):
| Size | Chest | Length | Shoulder |
|---|---|---|---|
| S | 38 | 40 | 14 |
| M | 40 | 41 | 14.5 |
| L | 42 | 42 | 15 |
| XL | 44 | 43 | 15.5 |
Aap apni koi achhi fitting wali shirt ka chest naap kar bata dein, main sahi size suggest kar deti hoon.

## /order — Order details
Order confirm karne ke liye ye bhej dein:
1. Full name
2. Complete address (house #, street, area, city)
3. Phone number (jis par courier call kare)
4. Design + size + quantity

## /confirm — Order confirmation (returns kam karta hai)
Shukriya [name]! Aap ka order: [design], size [size], Rs [total] (COD). Address: [address]. Please **YES** reply karein to confirm — phir hum aaj dispatch kar denge.

## /dispatch — Dispatched
Aap ka order dispatch ho gaya hai ✅ Courier: [courier], tracking #: [number]. 3–5 din mein pohanch jayega. Rider call kare to please phone utha lein 🙏

## /late — Late delivery
Maazrat [name], delay ke liye. Main ne courier se check kiya hai: [status]. Kal tak update de deti hoon.

## /exchange — Exchange
Koi masla nahi! Size exchange 7 din ke andar ho sakta hai — tag laga hua ho aur kapra use na hua ho. Product ki photo bhej dein, main process bata deti hoon.

## /colour — Colour complaint
Bohat maazrat ke aap ko colour mein farq laga. Screens ki wajah se thoda farq ho sakta hai, lekin aap ki satisfaction zaroori hai. Photo bhej dein — hum policy ke mutabiq exchange arrange kar denge.

## /followup — No reply after price
Hi [name] 🌸 Aap ne [design] ke baare mein poocha tha — aap ke size mein abhi stock available hai. Order karna chahein to bata dein.

## /review — After delivery
Umeed hai aap ko [design] pasand aaya hoga 💗 Agar aap ek photo ya 1 line feedback bhej dein to hamari madad hogi. (Aap ki permission ke baghair post nahi karenge.)

---
# Broadcast templates
Broadcast lists sirf un logon ko jinhone aap ka number save kiya ho — spam mat karo, hafte mein 1–2 se zyada nahi.

## New collection
🌸 Naya collection aa gaya: [name]. [number] designs, Rs [range]. Pehle aap ko dikha rahe hain — catalogue: [link]. Reply "CATALOGUE" for photos.

## Restock
[Design] wapis stock mein hai (sizes [sizes]). Pichli dafa jaldi khatam hua tha — reply karein to reserve kar dein.

## Eid
Eid orders [date] tak — us ke baad delivery Eid se pehle guarantee nahi. Abhi order karein: [link]

# Reply speed rules
- 10 minute ke andar pehla reply (away message + quick reply).
- Har chat ko label do: New, Price sent, Confirmed, Dispatched, Delivered, Follow-up.
- Har shaam "Price sent" wale chats ko /followup.
"""

POLICIES = """
# Store policies template pack
Ye templates apne brand ke hisaab se edit karein aur website, Instagram highlights aur WhatsApp catalogue par lagayein. **[brackets]** replace karein. Legal advice nahi hai — zaroorat ho to apne wakeel se check karwa lein.

## Exchange & return policy
- Size ya defect ki surat mein delivery ke **[7] din** ke andar exchange.
- Product unused, unwashed ho aur original tags lage hon.
- Sale items par exchange [available / not available].
- Defective ya galat item: hum dono taraf ki delivery ka kharcha uthayenge.
- Size exchange: customer return shipping bhejega, hum naya item free bhejenge [ya: Rs [x] charge].
- Refund: [store credit / bank transfer within [x] working days] — COD orders par refund bank/JazzCash/Easypaisa se.
- Exchange ke liye WhatsApp [number] par order # aur photo bhejein.

## Shipping policy
- Delivery all over Pakistan, [3–5] working days (remote areas [5–7]).
- Delivery charges: Rs [x]; [free above Rs [y]].
- COD available. [Advance payment required for: [cities/conditions]].
- Order confirmation WhatsApp par — confirm na hone par order dispatch nahi hoga.
- Courier partners: [names]. Tracking number WhatsApp par bheja jayega.

## Size chart & fit note
| Size | Chest (in) | Length (in) | Shoulder (in) | Sleeve (in) |
|---|---|---|---|---|
| XS | 36 | 39 | 13.5 | 21 |
| S | 38 | 40 | 14 | 21.5 |
| M | 40 | 41 | 14.5 | 22 |
| L | 42 | 42 | 15 | 22.5 |
| XL | 44 | 43 | 15.5 | 23 |
| XXL | 46 | 44 | 16 | 23.5 |
Measurements garment ki hain (body ki nahi). ±0.5 inch farq possible hai.

## Colour & photo disclaimer
Hum asli photos use karte hain. Screen settings ki wajah se colour mein thoda farq ho sakta hai.

## Care instructions
- Pehli dafa thande paani mein alag dhoyein.
- Dark aur light alag dhoyein.
- Embroidery ulta kar ke press karein.
- Direct dhoop mein mat sukhayein.

## Privacy note
Aap ka naam, number aur address sirf order delivery ke liye use hota hai, kisi ko share nahi kiya jata.

---
## Pre-order terms
- Pre-order items [date] tak dispatch honge.
- [x]% advance zaroori hai; baqi COD.
- Delay ki surat mein hum WhatsApp par inform karenge, aur customer chahe to advance wapas.

## Wholesale / reseller terms (optional)
- Minimum order: [x] pieces per design.
- Payment: [50%] advance, baqi dispatch se pehle.
- Reseller hamari photos use kar sakte hain lekin brand name ke baghair hamara design copy nahi kar sakte.
"""

INFLUENCER = """
# Influencer & UGC playbook
Chhote creators (5k–50k followers) chhote brands ke liye zyada kaam karte hain: sasta, zyada trust, aur content ads mein dobara use hota hai.

## Kaun sa creator?
| Check | Good sign |
|---|---|
| Audience | Aap ke target shehar aur age group |
| Engagement | Comments real hain (sirf emojis nahi) |
| Content | Fashion/lifestyle, saaf lighting |
| Past brands | Competitors ke saath kaam — fine, par same week nahi |

## Outreach message (DM)
"Hi [name]! Hum Rangkit hain — [product] banate hain. Aap ka style hamari [collection] ke saath perfect lagta hai. Kya aap ek suit try karna chahengi? Hum barter ya paid collaboration dono ke liye open hain. Rates share kar dein?"

## Deal types
1. **Barter:** free suit for 1 reel + 2 stories (nano creators, <10k).
2. **Paid:** fixed fee per reel; usage rights for ads 30–90 days.
3. **Affiliate:** code [NAME10] — creator ko har order par [x]% commission.

## Brief template
- Product: [design], size [size]
- Deliverables: 1 reel (15–30 sec), 2 stories with link/number
- Must show: fabric close-up, fit, price, "COD available"
- Must say: brand handle, code
- Don't: fake claims, other brands in frame
- Posting date: [date]; draft approval: [date]
- Usage: brand can run as ad for [60] days

## Track results
| Creator | Fee/Cost | Reach | Messages | Orders (code) | Cost per order |
|---|---|---|---|---|---|
| [name] | | | | | |

> Paid partnerships ko Instagram ke "Paid partnership" label ke saath post karwain.
"""

def _pdf(slug):
    return None


PRODUCTS = [
    dict(id=1, slug="brand-launch-blueprint", name="Brand Launch Blueprint", cat="launch", fmt="pdf", price=1490, mrp=2990, badge="Start here",
         tagline="30-din ka step-by-step plan: niche se pehle 20 orders tak.",
         desc="A week-by-week roadmap for launching a Pakistani clothing brand — niche, supplier, costing, shoot, soft launch and first paid ads, with checklists and benchmark numbers.",
         outcomes=["Clear 30-day launch plan", "Positioning line for your brand", "Launch checklist & benchmark numbers"],
         includes=["4-week roadmap", "Launch checklist", "Healthy numbers table", "Positioning formula"], content=LAUNCH_BLUEPRINT),
    dict(id=2, slug="meta-ads-playbook", name="Meta Ads Playbook for Clothing", cat="ads", fmt="pdf", price=2490, mrp=4990, badge="Bestseller",
         tagline="Facebook/Instagram ads se COD orders — test, read, scale.",
         desc="Campaign structure, budgets, creatives that sell clothes, how to read results every 3 days and when to scale — for WhatsApp-message and website campaigns.",
         outcomes=["Set up your first sales campaign", "Know which numbers to fix", "Scale winners safely"],
         includes=["Campaign settings table", "5 creative types", "Results diagnosis table", "Ad copy formulas", "Budget planner"], content=META_ADS),
    dict(id=3, slug="cod-order-return-tracker", name="COD Order & Return Tracker", cat="ops", fmt="xlsx", price=1290, mrp=2490,
         tagline="Har order, har return, har rupee — ek sheet mein.",
         desc="Excel/Google Sheets tracker with status dropdowns, auto profit per order, RTO rate dashboard and a city-wise return report so you know where to ask for advance payment.",
         outcomes=["See real profit after returns", "Spot high-return cities", "Daily order status in one place"],
         includes=["Orders sheet (200 rows)", "Auto dashboard", "City-wise RTO report"], content=cod_tracker),
    dict(id=4, slug="costing-pricing-calculator", name="Costing & Pricing Calculator", cat="ops", fmt="xlsx", price=990, mrp=1990,
         tagline="Sahi price lagao — loss mein mat becho.",
         desc="Landed cost, markup, suggested price, ad and return cost per order, real margin with red flags, plus a break-even calculator for ads and fixed costs.",
         outcomes=["Know landed cost per design", "Price with ads & returns included", "Break-even orders per day"],
         includes=["Costing sheet (40 designs)", "Break-even calculator"], content=costing),
    dict(id=5, slug="phone-photoshoot-guide", name="Phone Photoshoot Guide", cat="content", fmt="pdf", price=1290, mrp=2490,
         tagline="Sirf phone aur khidki ki roshni se premium photos.",
         desc="Gear under Rs 5,000, light setup, a 7-shot list per design, settings, free editing workflow, posing tips and a shoot-day checklist.",
         outcomes=["Consistent product photos", "Shot list for every design", "Fewer 'colour different' returns"],
         includes=["Gear list", "Shot list table", "Editing workflow", "Shoot-day checklist"], content=PHOTOSHOOT),
    dict(id=6, slug="caption-bank-100", name="100 Caption Bank (Urdu + English)", cat="content", fmt="pdf", price=990, mrp=1990,
         tagline="Har din ka caption ready — copy, paste, post.",
         desc="100 Roman Urdu + English captions in five groups: new arrivals, trust, honest offers, engagement and reel hooks.",
         outcomes=["Never stuck on a caption", "Mix of trust + offer + engagement", "20 tested reel hooks"],
         includes=["20 new-arrival", "20 trust", "20 offer", "20 engagement", "20 reel hooks"], content=CAPTIONS),
    dict(id=7, slug="whatsapp-sales-scripts", name="WhatsApp Sales Scripts", cat="ops", fmt="docx", price=1290, mrp=2490, badge="Popular",
         tagline="Quick replies jo chat ko order mein badlein.",
         desc="Editable Word file: 11 quick replies (price, size, order, confirmation, dispatch, late, exchange, colour complaint, follow-up, review) plus broadcast templates and reply-speed rules.",
         outcomes=["Reply in seconds", "Order confirmation that cuts returns", "Polite complaint handling"],
         includes=["11 quick-reply scripts", "Size chart reply", "3 broadcast templates", "Chat label system"], content=None),
    dict(id=8, slug="30-day-content-calendar", name="30-Day Content Calendar", cat="content", fmt="xlsx", price=990, mrp=1990,
         tagline="30 din ke reels, carousels aur stories — planned.",
         desc="Spreadsheet with 30 ready post ideas, auto dates, format and status dropdowns, and reach/message tracking.",
         outcomes=["Post daily without stress", "Balanced reels/carousels/stories", "Track what works"],
         includes=["30 ideas", "Auto dates", "Status tracking", "Reach & messages totals"], content=content_calendar),
    dict(id=9, slug="ai-prompt-pack-fashion", name="AI Prompt Pack for Fashion Brands", cat="content", fmt="pdf", price=1490, mrp=2990, badge="AI",
         tagline="ChatGPT se descriptions, captions, ads aur replies.",
         desc="19 copy-paste prompts for ChatGPT/Gemini/Claude: product descriptions, captions, content plans, Meta ad copy, ad-results diagnosis, customer service and business maths.",
         outcomes=["Descriptions in minutes", "Ad copy variations fast", "AI-assisted ad diagnosis"],
         includes=["19 prompts in 6 groups", "Honest-AI rules"], content=AI_PROMPTS),
    dict(id=10, slug="eid-season-campaign-planner", name="Eid & Season Campaign Planner", cat="launch", fmt="pdf", price=1490, mrp=2990,
         tagline="Eid, lawn launch aur wedding season — 6 hafte pehle plan.",
         desc="A 6-week countdown for Eid and sale seasons with Ramzan timing tips, offer menu, stock planning table, 3-week content plan and post-season review.",
         outcomes=["Never miss the Eid cut-off", "Plan stock by size", "Run pre-orders for cash flow"],
         includes=["6-week countdown", "Offer menu", "Stock planning table", "Post-season review"], content=EID_PLANNER),
    dict(id=11, slug="supplier-inventory-sheet", name="Supplier & Inventory Sheet", cat="ops", fmt="xlsx", price=990, mrp=1990,
         tagline="Stock khatam hone se pehle pata chal jaye.",
         desc="Inventory by SKU and size with automatic reorder flags, supplier scorecard and purchase-order log with balances.",
         outcomes=["Never oversell", "Compare suppliers by score", "Track advances & balances"],
         includes=["Inventory (120 SKUs)", "Supplier scorecard", "PO log"], content=supplier_inventory),
    dict(id=12, slug="store-policies-pack", name="Store Policies Template Pack", cat="launch", fmt="docx", price=990, mrp=1990,
         tagline="Exchange, shipping, size chart — likha hua, ready.",
         desc="Editable templates: exchange & return, shipping/COD, size chart, colour disclaimer, care, privacy, pre-order and wholesale terms.",
         outcomes=["Professional store policies", "Fewer disputes", "Clear pre-order terms"],
         includes=["8 policy templates", "Size chart XS–XXL", "Care instructions"], content=None),
]

DOCX = {"whatsapp-sales-scripts": ("WhatsApp Sales Scripts", WA_SCRIPTS), "store-policies-pack": ("Store Policies Template Pack", POLICIES)}
for _p in PRODUCTS:
    if _p["slug"] in DOCX:
        _t, _m = DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)


def EXTRA_PRODUCT_FILES(folder, cfg):
    """Bonus: influencer playbook PDF included with the bundle."""
    import os, pdfgen
    pdfgen.build_pdf(os.path.join(folder, "BONUS-influencer-ugc-playbook.pdf"),
                     dict(name="Influencer & UGC Playbook", tagline="Bonus with the Full Kit", desc="How to work with micro-creators.",
                          outcomes=["Find the right creators", "Brief & track them"], includes=["Outreach DM", "Brief template", "Tracking table"],
                          id=13, cat="Bonus", style=CAT_STYLE["launch"]), INFLUENCER)


BUNDLE = dict(name="Rangkit Full Kit", tagline="All 12 kits + bonus Influencer & UGC Playbook — launch se scale tak sab kuch.",
              price=6999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Launch offer: Full Kit [[Rs 6,999]] (12 kits + bonus)",
    kicker="12 kits for Pakistani clothing brands",
    h1=("Apna clothing brand,", "proper launch."),
    lead="Meta ads playbook, COD tracker, costing calculator, photoshoot guide, captions aur WhatsApp scripts — sab [[ready-to-use]], Pakistani market ke liye.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["meta-ads-playbook", "cod-order-return-tracker", "brand-launch-blueprint"],
    how_title="3 steps. Bas.",
    steps=[("Choose a kit", "Ek kit ya poora Full Kit — jo aap ke stage ke liye sahi ho."),
           ("Order on WhatsApp", "Button dabao, message bhejo, JazzCash/Easypaisa/bank se pay karo."),
           ("Get files instantly", "PDF, Excel aur Word files WhatsApp/email par — aaj hi use karo.")],
    products_title="12 kits. Har kaam ke liye ek.",
    products_sub="Launch, Meta ads, orders & ops, content — click karo aur andar dekho.",
    bundle_points=["All 12 kits (PDF, Excel, Word)", "Bonus: Influencer & UGC Playbook", "Free updates for this version", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Files kaise milengi?", "Payment ke baad WhatsApp ya email par download link/files mil jati hain — usually kuch minutes mein."),
         ("Payment kaise karein?", "JazzCash, Easypaisa ya bank transfer. Account details WhatsApp par bheje jate hain."),
         ("Kya ye naye brand ke liye hai?", "Haan — Launch Blueprint zero se shuru karta hai. Chalte hue brands ke liye ads playbook, tracker aur costing sheet zyada kaam ki hain."),
         ("Excel files Google Sheets mein chalengi?", "Haan, Google Drive par upload kar ke Google Sheets mein open karein — formulas kaam karte hain."),
         ("Kya results ki guarantee hai?", "Nahi — koi bhi honest seller guarantee nahi de sakta. Ye kits aap ko sahi system dete hain; results aap ke product, price aur mehnat par depend karte hain."),
         ("Refund?", "Digital files hain is liye refund nahi, lekin file na khule ya koi masla ho to hum foran fix kar ke dete hain.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Full Kit", nav_products="Kits",
                nav_how="How it works", nav_bundle="Full Kit", cta1="Browse kits", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Full Kit on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Rangkit ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="Apna clothing brand [[launch]] karo — proper tareeqe se.", sub="12 ready kits: Meta ads, COD tracker, costing, captions aur WhatsApp scripts.", covers=["meta-ads-playbook", "cod-order-return-tracker", "caption-bank-100"]),
    dict(slug="5-mistakes", kind="list", head="5 [[mistakes]] jo naye clothing brands karte hain", size=78,
         rows=[("Bina costing ke price", "Ads + returns ke baad loss"), ("Bara stock pehle din", "Cash phans jata hai"), ("Order confirm nahi karna", "COD returns badhte hain"),
               ("Sirf 1 ad creative", "Test hi nahi hota"), ("Late WhatsApp reply", "Customer doosre page par")]),
    dict(slug="cod-truth", kind="myth", dark=False, head="COD ka [[sach]]", myth="Zyada orders = zyada profit", fact="Returns ke baad profit dekho — RTO 15% se neeche rakho"),
    dict(slug="kits-fan", kind="covers", head="Launch se scale tak — [[12 kits]]", covers=["brand-launch-blueprint", "meta-ads-playbook", "phone-photoshoot-guide"],
         sub="PDF guides, Excel trackers aur Word templates."),
    dict(slug="pricing-formula", kind="quote", head="Price kaise [[lagayein]]?", size=84,
         quote="Landed cost = fabric + stitching + print + trims + packing + inbound shipping\nPrice ≈ landed cost × 2.2–2.8\nProfit = price − landed − ad cost − return loss",
         sub="Costing calculator ye sab [[khud]] karta hai.", covers=["costing-pricing-calculator", "cod-order-return-tracker"]),
    dict(slug="old-vs-new", kind="compare", dark=False, head="Guesswork vs [[system]]", left="Without Rangkit", right="With Rangkit",
         rows=[("Price andaze se", "Costing sheet"), ("Ads random", "Test → read → scale"), ("Orders notebook mein", "COD tracker"), ("Caption ka intezar", "100 caption bank")]),
    dict(slug="photoshoot", kind="list", head="Phone se [[premium]] photos — 5 rules", size=80,
         rows=[("Khidki ki side light", "Direct dhoop nahi"), ("Steam pehle", "Wrinkles = cheap look"), ("7-shot list", "Front, back, fabric, detail…"),
               ("Real colours", "Returns kam"), ("Same preset", "Feed consistent")]),
    dict(slug="eid-countdown", kind="hero", tag="EID PLANNER", head="Eid se [[6 hafte]] pehle shuru karo.", sub="Pre-orders, stock by size, courier cut-off dates — sab planned.", covers=["eid-season-campaign-planner", "30-day-content-calendar", "supplier-inventory-sheet"]),
    dict(slug="full-kit", kind="offer", tag="FULL KIT", head="Sab kuch, [[ek]] price mein", sub="12 kits + bonus · instant WhatsApp delivery"),
]
CAPTIONS = [
    "Apna clothing brand shuru karna hai lekin samajh nahi aa raha kahan se? 🌸\nRangkit = 12 ready kits: launch plan, Meta ads playbook, COD tracker, costing calculator, captions aur WhatsApp scripts.\nDM \"KIT\" ya WhatsApp 0314-7352474.\n#clothingbrand #smallbusinesspakistan #lawn #onlinebusiness",
    "Ye 5 galtiyan har doosra naya brand karta hai 👇\nAap konsi kar rahe hain? Comment mein number likhein.\nHar galti ka fix Rangkit kits mein hai. Save karein 📌\n#fashionbusiness #pakistanifashion #startup",
    "COD orders zyada hona achhi baat hai — lekin returns ke baad kitna bacha? 🤔\nCOD Order & Return Tracker se har order ka asli profit aur city-wise returns dekhein.\n#codorders #ecommercepakistan",
    "Launch se scale tak — 12 kits, har ek apne kaam ka.\nKonsa kit pehle chahiye? 1) Ads 2) Tracker 3) Photoshoot — comment karein!\n#rangkit #clothingbrand",
    "Price andaze se lagana band karein. 💸\nFormula save karein — ya Costing Calculator use karein jo ads aur returns bhi shamil karta hai.\n#pricing #smallbusinesstips",
    "Guesswork se system tak ka safar. ✨\nKaunsi cheez aap abhi bhi guess kar rahe hain?\n#businesssystems #fashionentrepreneur",
    "Studio nahi? Koi baat nahi. 📸\nPhone + khidki ki roshni + 7-shot list = premium product photos.\nPoori guide: Phone Photoshoot Guide (Rangkit).\n#productphotography #phonephotography",
    "Eid ki planning Ramzan mein shuru karna late hai. 🌙\n6-week countdown, pre-orders aur courier cut-offs — Eid & Season Campaign Planner.\n#eidcollection #eidsale",
    "Full Kit: 12 kits + bonus Influencer & UGC Playbook — Rs 6,999 (value Rs 31,880).\nInstant WhatsApp delivery · JazzCash/Easypaisa/Bank.\nWhatsApp 0314-7352474 🌸\n#rangkit #clothingbusiness",
]
POSTING_NOTE = ("Posting plan: post 1 on launch day, then one every day (or alternate days) in order. Best times to test: 1–3 pm and 8–11 pm PKT. "
                "Stories daily: polls, behind-the-scenes, kit previews. Reply to every comment within the first hour.")

ADS = [
    dict(slug="meta-ads-playbook", kind="product", product="meta-ads-playbook", tag="BESTSELLER", head="Ads se [[COD orders]]", cta="Order now"),
    dict(slug="cod-tracker", kind="product", product="cod-order-return-tracker", head="Returns ke baad [[asli profit]]", cta="Get tracker"),
    dict(slug="costing", kind="product", product="costing-pricing-calculator", dark=False, head="Loss mein mat [[becho]]", cta="Get calculator"),
    dict(slug="full-kit-offer", kind="offer", tag="LAUNCH OFFER", head="12 kits. [[Ek]] price.", sub="Brand launch se scale tak · WhatsApp delivery"),
    dict(slug="mistakes", kind="list", head="Brand chal kyun [[nahi]] raha?", size=84,
         rows=[("Price galat", "Costing calculator"), ("Ads random", "Meta ads playbook"), ("Returns zyada", "COD tracker + confirm script")], covers=["costing-pricing-calculator", "meta-ads-playbook", "cod-order-return-tracker"]),
    dict(slug="new-brand", kind="hero", tag="NEW BRAND?", head="Zero se [[pehle 20 orders]] tak — 30 din ka plan.", sub="Brand Launch Blueprint + checklists. Rs 1,490.", covers=["brand-launch-blueprint", "store-policies-pack", "costing-pricing-calculator"]),
    dict(slug="photoshoot", kind="product", product="phone-photoshoot-guide", dark=False, head="Phone se [[premium]] photos", cta="Get guide"),
    dict(slug="whatsapp", kind="product", product="whatsapp-sales-scripts", head="Chat ko [[order]] mein badlo", cta="Get scripts"),
    dict(slug="ai-prompts", kind="product", product="ai-prompt-pack-fashion", head="ChatGPT se [[captions & ads]]", cta="Get prompts"),
]
AD_COPY = [
    ("Ads chal rahe hain par orders nahi? Ye playbook batata hai kya test karein, kaise padhein aur kab scale karein. Rs 2,490 · WhatsApp delivery.", "Meta Ads Playbook for Clothing", "Send WhatsApp message"),
    ("COD orders bohat, profit kam? Tracker returns ke baad asli profit aur high-return cities dikhata hai. Excel + Google Sheets.", "COD Order & Return Tracker", "Send WhatsApp message"),
    ("Har design ka landed cost, ad cost aur return loss — phir sahi price. Rs 990.", "Costing & Pricing Calculator", "Send WhatsApp message"),
    ("Launch plan, Meta ads, COD tracker, costing, photoshoot, captions, WhatsApp scripts — 12 kits + bonus. Rs 6,999 (value Rs 31,880).", "Rangkit Full Kit — Rs 6,999", "Send WhatsApp message"),
    ("Brand nahi chal raha? Aksar 3 wajah hoti hain: price, ads, returns. Teeno ka fix ek jagah.", "Fix price, ads & returns", "Learn more"),
    ("Naya clothing brand? 30-din ka step-by-step plan — niche, supplier, costing, shoot, pehle 20 orders.", "Brand Launch Blueprint — Rs 1,490", "Send WhatsApp message"),
    ("Studio ki zaroorat nahi. Phone + khidki ki roshni + 7-shot list = premium photos jo returns kam karein.", "Phone Photoshoot Guide", "Send WhatsApp message"),
    ("11 quick replies: price, size, order confirm, exchange, complaint. Order confirmation script COD returns kam karta hai.", "WhatsApp Sales Scripts", "Send WhatsApp message"),
    ("19 prompts: product descriptions, captions, Meta ad copy aur ad results diagnosis — ChatGPT/Gemini/Claude.", "AI Prompt Pack for Fashion", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp) or Sales. Test budget Rs 1,500–3,000/day, Advantage+ audience, Pakistan, 20–45, interests not required. "
           "Run 3–5 ads per ad set; turn off any ad with CTR < 0.8% after ~Rs 1,500 spend. Audience: people starting or running small clothing/boutique businesses — "
           "use the ad copy to call them out ('clothing brand', 'boutique', 'COD'). No income claims.")

RESEARCH_SUMMARY = ("**Why this niche:** Pakistani SMEs — clothing sellers prominent among them — use Facebook, Instagram, TikTok and WhatsApp as their storefront, "
                    "with cash on delivery dominant and returns a known pain point (Express Tribune, Sep 2026; trade.gov Pakistan eCommerce guide; DHL Pakistan social-commerce guide). "
                    "Rangkit sells the tools these sellers need: launch plan, Meta ads, COD/return tracking, costing, content and WhatsApp scripts.")
LAUNCH_LOCAL = """1. **Host the website** — drag the `02-Website` folder onto app.netlify.com/drop (free). Connect a domain later.
2. **WhatsApp Business** on 0314-7352474: catalogue with the 12 kits, quick replies, away message, labels.
3. **Delivery** — after payment, send the product file(s) from `01-Products` on WhatsApp or email (or a Google Drive link).
4. **Instagram + Facebook** — profile picture from `03-Logo-and-Banners/logo`, cover from `banners`, post the 9 posts in order with the captions.
5. **Ads** — start with ads 01, 04 and 06 (Messages objective), Rs 1,500–3,000/day; follow `Ad-Copy.pdf`.
6. **Weekly** — check which kit sells most; push it in ads and stories."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check was a basic web search (no conflicts found); do a proper trademark/IPO Pakistan check before heavy spend.\n"
              "- Domain rangkit.pk and social handles not purchased — check availability.\n"
              "- Market evidence is directional (news/guides), not verified sales data.\n"
              "- Payment details on the site say 'sent on WhatsApp' — no account numbers are published.")
