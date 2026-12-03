"""Setup 15 — Printloom (Pakistan): print-on-demand with AI designs — course + tools (Roman Urdu + English). Concept: retro-print."""
import filegen

BRAND = dict(
    name="Printloom", wordmark="printloom", domain="printloom.pk", market="local", concept="retro-print",
    extra_fonts=["Space Mono:wght@400;700", "Shrikhand"],
    tagline="AI designs. Print on demand. Pakistan se duniya tak.",
    promise="A print-on-demand course and toolkit for Pakistan: platforms that pay Pakistani sellers, niche research, AI design prompts, print-file specs, trademark safety, listings + SEO, profit maths, a local POD playbook, tracker and a 30-day plan.",
    name_story="'Print' + 'loom' — jaise karghe par kapra bunta hai, waise design se product banta hai.",
    primary="#FF48B0", accent="#0078BF", highlight="#FFE800", ink="#1D1A33", paper="#F4ECDD", soft="#FFD3E8",
    display_font="Unbounded", whatsapp="923147352474", handle="@printloom.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="Design aap ka, [[print unka]].",
    banner_sub="AI print-on-demand course + 11 tools",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "design": "AI Design", "platforms": "Platforms & Safety", "sell": "Listings & Profit"}
CAT_STYLE = {"course": ("#F4ECDD", "#1D1A33", "#FF48B0"), "design": ("#F4ECDD", "#1D1A33", "#FFE800"),
             "platforms": ("#E9F1F4", "#1D1A33", "#0078BF"), "sell": ("#FBE7EF", "#1D1A33", "#FF48B0")}

COURSE = """
# Course ka naqsha
10 modules, har module ke end par **practice task**. Goal: AI se original designs banana, sahi platform chunna jo Pakistani sellers ko pay karta hai, trademark se bachna, achhi listings banana aur munafa sahi calculate karna.

> Aapko chahiye: laptop, ek AI image tool (ChatGPT, Ideogram, Leonardo, Firefly ya similar), Canva (free se shuru), Payoneer account (international platforms ke liye) aur roz 1–2 ghante.

## Module 1 — POD kya hai?
- Print-on-demand: aap **design** upload karte ho; order aane par platform/printer product print karke customer ko bhejta hai. Na stock, na printing machine.
- Do models: **Marketplace royalty** (platform product, customer aur shipping sambhalta hai, aap ko royalty milti hai) aur **apna store/shop** (aap price set karte ho, printer partner print karta hai, aap customer service karte ho).
- Sach: margins patle hote hain, competition zyada hai, results waqt lete hain. Koi earning guarantee nahi.

**Task:** 10 POD listings dekho aur note karo: product, price, design style, reviews.

## Module 2 — Pakistan se kaunse platforms?
**POD Platform Guide** detail mein batata hai. Short version:
- **Etsy** — Etsy Payments ab Pakistan ke sellers ke liye **Payoneer** ke zariye available hai (Etsy Help Center). Printify/Printful/Gelato jaise print partners Etsy se connect hote hain.
- **Marketplaces (Redbubble, TeePublic, Spring waghera)** — royalty model. Har platform ke **payout methods** Pakistan ke liye khud check karo.
- **Apna store** — Shopify/WooCommerce + print partner; magar Stripe/PayPal Pakistan mein available nahi, isliye payment gateway pehle solve karo.
- **Local POD** — Pakistan mein DTF/sublimation printers ke saath Instagram/WhatsApp orders aur COD (**Local POD Playbook**).

**Task:** Payoneer account banao (apne naam aur CNIC par) aur 1 platform chuno.

## Module 3 — Niche research
- Niche = audience + interest: "chai lovers", "nurses", "cat moms", "cricket fans (bina team logos)", "Urdu poetry lovers".
- **Niche Research Workbook**: demand, competition, evergreen, interest aur **IP risk** score karo. High IP risk = skip.

## Module 4 — AI se designs
- **AI Design Prompt Pack**: 60 prompts — retro badges, halftone, line art, kawaii, patterns, quotes layouts.
- AI images mein **text aksar galat** aata hai — text Canva/vector tool mein khud likho.
- Background transparent karo, upscale karo, edges saaf karo. Apni editing aur creativity add karo — sirf "generate aur upload" kamzor strategy hai.

## Module 5 — Trademark, copyright aur AI rules
- **Trademark & Copyright Safety Guide**: brands, characters, celebrities, team logos, song lyrics aur trademarked phrases se bacho.
- US Copyright Office (2025): sirf AI se bana content copyright protection nahi leta — insaani creative contribution zaroori hai.
- Etsy par AI se bane designs "designed by" category mein aate hain aur listing mein AI use **disclose** karna zaroori hai.

## Module 6 — Print files aur mockups
**Print File Spec Sheet**: 300 DPI, common tee size 4500×5400 px, transparent PNG, safe areas, dark vs light shirts. Mockups print partner ke generator ya apne designs se banao.

## Module 7 — Listings aur SEO
**Listing Copy Kit** + **SEO Title & Tag Builder**: buyer ke words, clear title, 13 tags, honest description, size chart, AI disclosure line.

## Module 8 — Price aur profit
**POD Profit Calculator**: sale price − base cost − shipping − platform fees − ads − payout fee = asal profit (USD aur PKR).

## Module 9 — Marketing
Pinterest pins, Instagram reels (design process), niche communities (spam nahi), local selling ke liye WhatsApp catalogue.

## Module 10 — Track aur improve
**Design & Listing Tracker**: har design kahan live hai, kya check hua. **30-Day Launch Plan** se roz ka kaam.

---
# Honest notes
- Koi income guarantee nahi. Bohat se designs bikte nahi — testing aur sabr zaroori hai.
- Kisi aur ke naam/account se shop chalana platform rules ke khilaf hai — sirf apni identity use karo.
- Platform rules, fees aur payout options badalte rehte hain — har platform ka help center khud check karo.
"""

PLATFORMS = """
# POD Platform Guide — Pakistan ke liye
Status Dec 2026 ke mutabiq. **Har platform ka help center aur payout page khud check karo** — rules badalte rehte hain. Hamesha apni asli identity, CNIC aur apna bank/Payoneer account use karo.

## 1. Etsy + print partner
- Etsy Payments ki eligible countries mein Pakistan **Payoneer ke zariye** listed hai (Etsy Help: "Countries Eligible for Etsy Payments"). Payoneer se Pakistani bank mein withdraw.
- Print partners (Printify, Printful, Gelato waghera) Etsy shop se connect hote hain: order aata hai → partner print + ship karta hai → aap partner ko base cost dete ho (card/balance).
- Etsy fees: listing fee, transaction fee, payment processing — **country ke hisaab se alag**; Etsy ke fees page se calculator mein daalo.
- AI rule: AI se bane designs "designed by" — listing description mein AI use disclose karo.

## 2. Marketplaces (royalty model)
| Type | Kaise kaam karta hai | Pakistan check |
|---|---|---|
| Redbubble-type | Upload → platform sab sambhalta hai → royalty/markup | Payout methods page check karo |
| TeePublic-type | Fixed royalty per product | Payout method check karo (PayPal Pakistan mein nahi) |
| Spring-type (creator stores) | Aap price set karo, profit milta hai | Payout options check karo |
| Amazon Merch on Demand | Application/invite, royalty | Payout country/bank support check karo |
Faida: payment gateway ka masla nahi, customer service platform ki. Nuqsan: kam control, kam margin, bohat competition.

## 3. Apna store
- Shopify/WooCommerce + print partner app.
- Masla: Stripe aur PayPal Pakistan residents ke liye available nahi. Store se pehle legal payment solution pakka karo (jo aap ke country aur platform rules mein allowed ho).

## 4. Local POD (Pakistan)
- DTF/sublimation/screen printers ke saath partnership, Instagram/WhatsApp orders, COD courier.
- Faida: local payments (JazzCash, Easypaisa, bank, COD), fast feedback. Detail: **Local POD Playbook**.

## Kaise chunein?
| Aap ki surat-e-haal | Shuru karo |
|---|---|
| Bilkul naye, kam budget | 1 royalty marketplace + local test |
| Payoneer ready, thora budget | Etsy + print partner |
| Local audience strong | Local POD |
| Brand banana hai | Apna store (gateway solve karne ke baad) |

## Red flags
[ ] Koi aur ka account "rent" par lena — ban ka risk, rules ke khilaf
[ ] "Guaranteed sales" wale courses/services
[ ] Trademark wale designs — account band ho sakta hai
"""

PROMPTS = """
# AI Design Prompt Pack — 60 prompts
Formula: **[subject] + [style] + [colours] + "print-ready settings"**. Print-ready ending (har prompt ke end mein lagao):
```
flat vector illustration, limited 3-colour palette, bold clean outlines, centred composition,
plain white background, no text, no logos, high contrast, suitable for t-shirt print
```
> Text AI se mat likhwao — Canva/vector tool mein baad mein add karo. Kisi zinda artist ka naam ya brand/character mat likho.

## A. Retro badges (1–10)
1. A vintage circular badge with a steaming cup of chai and mountains, retro 70s style, orange and teal
2. Retro sunset with palm trees behind a rickshaw silhouette, 80s synthwave colours
3. A vintage camping badge with a tent and stars, distressed texture
4. A retro motorbike badge with wings, two-colour screen-print look
5. A 70s style rainbow arch with flowers, warm muted palette
6. A vintage fishing club emblem with a fish and waves
7. A retro coffee shop badge with beans and steam swirls
8. A classic car silhouette inside a shield, vintage garage style
9. A mountain hiking badge with pine trees, two-colour risograph style
10. A vintage bakery badge with bread and wheat

## B. Halftone & risograph (11–18)
11. A cat face made of halftone dots, pink and blue overprint
12. A crescent moon and stars in halftone, two-colour riso style
13. A hand holding a flower, risograph grain texture, pink and blue
14. An old radio in halftone pop-art style
15. A cricket bat and ball (no team logos) in halftone dots
16. A paper boat on waves, two-colour overprint
17. A camera in retro halftone with misregistered colours
18. A cassette tape with halftone shading

## C. Line art & minimal (19–26)
19. Single continuous line drawing of a cat sleeping
20. Minimal line art of a teapot and cups
21. Line art of a mountain range with a sun circle
22. Minimal botanical line art of a monstera leaf
23. One-line portrait of a dog (generic, not a real pet photo)
24. Line art of a bicycle with flowers in the basket
25. Minimal geometric fox made of triangles
26. Line art of hands making a heart shape

## D. Cute / kawaii (27–34)
27. A kawaii samosa character smiling, pastel colours
28. A cute chai cup with a happy face and steam hearts
29. A kawaii mango with sunglasses
30. A cute cactus in a pot with a tiny flower
31. A kawaii cat in a cardboard box
32. A happy cloud raining hearts
33. A cute bookworm reading a book
34. A kawaii planet with rings and stars

## E. Patterns (35–42) — for tote bags, phone cases, mugs
35. Seamless pattern of geometric Islamic-inspired stars, two colours
36. Seamless pattern of colourful truck-art-inspired flowers (original, not copied)
37. Seamless pattern of chai cups and leaves
38. Seamless pattern of mangoes and leaves
39. Seamless pattern of paper kites
40. Seamless pattern of cats in different poses
41. Seamless pattern of block-print inspired motifs
42. Seamless pattern of coffee beans and stars

## F. Professions & hobbies (43–52)
43. A nurse's stethoscope forming a heart, flat style
44. A teacher's apple with pencils, retro badge
45. A programmer's laptop with code brackets icon (no brand logos)
46. A gardener's hands holding a seedling
47. A gamer controller (generic) with pixel stars
48. A photographer's vintage camera with flowers
49. An engineer's gear and wrench emblem
50. A baker's whisk and rolling pin, cute style
51. A runner's shoe with speed lines
52. A bookworm stack of books with a cat on top

## G. Occasions & quotes backgrounds (53–60) — add your own text later
53. Crescent moon and lantern frame with empty space for text (Ramadan/Eid)
54. Floral wreath with empty centre for a name
55. Retro starburst with empty centre for a short quote
56. Banner ribbon shape with empty space for text
57. Mountain landscape with empty sky area for text
58. Birthday balloons and confetti with space for text
59. Graduation cap and diploma with space for text
60. Mother's Day flowers with space for text

## Checklist before upload
[ ] Koi brand, logo, character, celebrity ya team nahi
[ ] Text khud add kiya, spelling check
[ ] Transparent background, upscale kiya, edges saaf
[ ] AI disclosure listing mein (jahan zaroori ho)
"""

SAFETY = """
# Trademark & Copyright Safety Guide
POD mein account band hone ki sab se bari wajah: **IP violation**. Ye guide aam rules batati hai — legal advice nahi.

## Kabhi upload mat karo
- Brands, logos, slogans (sportswear, drinks, cars, tech…)
- Movie/cartoon/anime/game characters, unke naam ya famous dialogues
- Sports teams/leagues ke naam, logos, jerseys
- Celebrities ki tasveer, naam, signature
- Song lyrics, book quotes (copyright wale)
- "In the style of [zinda artist]" wale AI prompts

## Upload se pehle 4 checks
1. **Trademark search:** phrase/word ko USPTO Trademark Search (US), EUIPO TMview (EU) aur IPO Pakistan mein check karo — khaas taur par clothing (class 25) mein.
2. **Platform search:** platform par wahi phrase search karo — agar sirf ek seller ka hai, shayad trademarked hai.
3. **Google Images reverse search:** design kisi existing artwork jaisa to nahi?
4. **Common phrase test:** aam alfaaz bhi trademark ho sakte hain — check zaroori.

## AI aur copyright
- US Copyright Office (Copyright and AI report, Part 2, Jan 2025): sirf AI se generate hua material copyright protection nahi leta; insaani creative contribution (selection, arrangement, editing) ka hissa protect ho sakta hai.
- Matlab: koi aur bhi same AI design copy kar sakta hai — apni editing, typography aur original elements add karo.
- AI tool ki **terms** parho: commercial use allowed hai ya nahi.

## Platform AI rules
- **Etsy** (Creativity Standards, July 2024): AI-assisted designs "designed by" category mein, aur listing description mein AI use disclose karna zaroori. Etsy ne Oct 2026 mein AI rules mazeed sakht kiye — current seller handbook parho.
- Doosre platforms ki AI/IP policies bhi parho aur follow karo.

## Agar takedown aaye
[ ] Design foran hatao · [ ] Bahas mat karo, seekho · [ ] Baqi designs ka audit karo · [ ] Apeal sirf tab jab aap 100% sure ho aur proof ho

## Record rakho
Design ID, prompt, AI tool, edits, date, checks — **Design & Listing Tracker** mein.
"""

SPECS = """
# Print File Spec Sheet
Aam settings — **har platform/print partner ka apna template download karke uske mutabiq banao**.

## Basics
| Setting | Value |
|---|---|
| Resolution | 300 DPI at print size |
| Format | PNG, transparent background (apparel) |
| Colour | RGB upload (zyada tar POD), bright neon colours print mein halki aa sakti hain |
| Max file size | Platform ke mutabiq (aksar 25–100 MB tak) |

## Common sizes (pixels @ 300 DPI)
| Product | Common file size | Note |
|---|---|---|
| T-shirt front | 4500 × 5400 | Bohat se platforms ka standard tee template |
| Hoodie front | 4500 × 5400 ya chhota | Pocket/zip area check karo |
| Tote bag | ~ 3600 × 3600 | Partner template dekho |
| Mug wrap | Partner template | 11oz aur 15oz alag |
| Poster 12×18 in | 3600 × 5400 | Bleed add karo agar maanga jaye |
| Poster 18×24 in | 5400 × 7200 | |
| Sticker | Design size × 300 DPI | Saaf outline, chhote detail nahi |

## AI image → print file
1. AI se sab se bari size mein generate karo.
2. Upscale (2×–4×) karo — AI upscaler ya editor.
3. Background remove → transparent PNG.
4. Edges zoom karke saaf karo (halki semi-transparent pixels print mein dhabbe bante hain).
5. Text Canva/vector mein add karo; font licence check.
6. Template par place karo, safe area ke andar.

## Dark vs light shirts
- Dark shirt par dark colours gum ho jate hain — light/bright version alag banao.
- Bohat patli lines (0.5 mm se kam) print mein toot sakti hain.

## Final check
[ ] 300 DPI at print size · [ ] Transparent · [ ] Safe area · [ ] Light + dark versions · [ ] Spelling
"""

LISTING = """
# Listing Copy Kit

## Title formula
**[Main keyword] [Style] [Product] — [Audience/Occasion] [Gift phrase]**
Example: *Retro Chai Lover T-Shirt — Vintage Tea Shirt, Gift for Tea Lovers*
- Pehle 40–60 characters sab se important. Keyword stuffing mat karo.

## Description template
1. **One line:** kis ke liye aur kyun pasand aayega.
2. **Product details:** material, fit, print method (print partner ki info se).
3. **Sizes:** size chart (partner ka).
4. **Care:** wash inside out, cold water, no iron on print.
5. **Shipping:** "Made to order — printed after you order. Production + shipping time: [x] days."
6. **AI disclosure (jahan zaroori):** "This design was created by [shop name] using AI image tools and edited by hand."
7. **Returns:** platform/partner policy.

## 13 tags — kahan se
| Type | Example |
|---|---|
| Main keyword | chai lover shirt |
| Style | retro tea shirt |
| Audience | tea lover gift |
| Occasion | birthday gift for her |
| Synonyms | tea addict tee |

## Mockup checklist
[ ] Light aur dark product · [ ] Close-up · [ ] Lifestyle mockup (generic) · [ ] Size chart image

## Customer messages
- **Order thanks:** "Thank you! Your item is made to order and will ship in [x] days."
- **Delay:** "Sorry for the delay — the print partner says [update]. New estimate: [date]."
- **Issue:** "Please send a photo; we'll arrange a replacement/refund per policy."
"""

LOCAL = """
# Local POD Playbook — Pakistan

## 1. Print method chuno
| Method | Kis ke liye | Note |
|---|---|---|
| DTF (direct-to-film) | Cotton/blends, single pieces | Full colour, chhote orders ke liye achha |
| Sublimation | Polyester, mugs, white items | Cotton par nahi |
| Screen printing | Bari quantity, 1–3 colours | Chhote orders mehnge |
| Vinyl (HTV) | Simple text/shapes | Complex designs nahi |

## 2. Printer partner dhoondo
- Apne shehar mein 3–5 printers se baat karo; **sample order** lo (apne paise se).
- Poocho: per-piece rate (1, 10, 50 pieces), blank shirt quality (GSM), turnaround, packing, defect policy.
- Likh kar rates aur defect policy confirm karo (WhatsApp message kaafi hai).

## 3. Quality check (har sample)
[ ] Colours design jaise · [ ] Print seedha aur centred · [ ] 3 wash ke baad crack/fade nahi · [ ] Shirt size chart sahi · [ ] Silai theek

## 4. Orders kaise lo
- WhatsApp Business catalogue + Instagram posts/reels.
- Order form: naam, phone, address, size, design ID, payment method.
- Payment: JazzCash/Easypaisa/bank advance ya COD (courier ke through).

## 5. Courier & COD
- Kai courier services COD dete hain (rates compare karo). COD returns ka kharcha bhi calculate karo.
- Pehle orders mein advance/partial advance se returns kam hote hain.

## 6. Pricing
Blank + print + packing + courier + COD charges + returns allowance + aap ka profit. **POD Profit Calculator** (PKR mode) use karo.

## 7. Policies (likh kar post karo)
- Delivery time · Size exchange rules · Defect replacement · Refund policy

## 8. Pehla mahina
| Week | Kaam |
|---|---|
| 1 | 2 printers ke samples, QC |
| 2 | 10 designs, mockups, catalogue |
| 3 | Posts/reels, pehle orders (friends/family bhi honest reviews dein) |
| 4 | Feedback, best designs par focus |
"""


def niche(path, p, cfg):
    ex = [["Example: Chai lovers", "Tea drinkers, gift buyers", 4, 3, 5, 5, "Low"], ["Example: Nurses", "Nurses + families", 4, 4, 5, 3, "Low"],
          ["Example: [Famous cartoon] fans", "Fans", 5, 5, 3, 4, "High"], ["Example: Urdu poetry lovers", "Diaspora, students", 3, 2, 5, 5, "Low"]]
    filegen.xlsx(path, cfg.BRAND, "Niche Research Workbook", [
        dict(name="Niches", intro="Score 1–5. Competition: 5 = bohat zyada. IP risk High = AVOID (brands, characters, teams, celebrities). Score out of 100.",
             headers=["Niche idea", "Audience", "Demand (1–5)", "Competition (1–5)", "Evergreen (1–5)", "Your interest (1–5)", "IP risk", "Score", "Verdict", "Notes"],
             rows=[r + [None, None, ""] for r in ex], fill_rows=36, widths=[30, 26, 11, 13, 12, 13, 9, 8, 16, 30],
             formulas={"H": '=IF(A{r}="","",IF(G{r}="High",0,ROUND((C{r}*3+(6-D{r})*2+E{r}*2+F{r})/40*100,0)))',
                       "I": '=IF(A{r}="","",IF(G{r}="High","AVOID (IP risk)",IF(H{r}>=70,"TEST IT",IF(H{r}>=50,"MAYBE","SKIP"))))'},
             dropdowns={"G": ["Low", "Medium", "High"], **{c: ["1", "2", "3", "4", "5"] for c in "CDEF"}},
             highlight_rules={"I": ("equal", '"AVOID (IP risk)"', "F8D7DA")}),
    ])


def seo(path, p, cfg):
    ex = [["D-001", "chai lover", "retro", "t-shirt", "tea lover", "gift for her"], ["D-002", "nurse", "cute", "mug", "nurse appreciation", "thank you gift"],
          ["D-003", "urdu poetry", "minimal", "tote bag", "book lover", "gift idea"]]
    filegen.xlsx(path, cfg.BRAND, "SEO Title & Tag Builder", [
        dict(name="Titles", intro="Words bharo — title khud banta hai. Max length Settings mein (Etsy titles 140 characters tak). Buyer ke words use karo, stuffing nahi.",
             headers=["Design ID", "Main keyword", "Style", "Product", "Audience", "Gift phrase", "Title", "Length", "Status"],
             rows=[r + [None, None, None] for r in ex], fill_rows=37, widths=[9, 18, 12, 12, 18, 16, 64, 8, 10],
             formulas={"G": '=IF(B{r}="","",PROPER(TRIM(C{r}&" "&B{r}&" "&D{r}))&" — "&PROPER(TRIM(E{r}&" "&D{r}))&", "&PROPER(F{r}))',
                       "H": '=IF(G{r}="","",LEN(G{r}))', "I": '=IF(G{r}="","",IF(H{r}>Settings!$B$5,"TOO LONG","OK"))'},
             highlight_rules={"I": ("equal", '"TOO LONG"', "F8D7DA")}),
        dict(name="Tags", intro="13 tags per listing. Etsy tag limit 20 characters — check yahan.", headers=["Design ID", "Tag", "Length", "Status"],
             rows=[["D-001", t, None, None] for t in ["chai lover shirt", "retro tea shirt", "tea lover gift", "vintage chai tee", "gift for tea lovers",
                                                    "tea addict tshirt", "chai shirt", "retro tea gift", "birthday gift her", "coffee alternative", "kettle shirt", "tea time tee", "tea lover tshirt for women"]],
             fill_rows=47, widths=[9, 30, 8, 10],
             formulas={"C": '=IF(B{r}="","",LEN(B{r}))', "D": '=IF(B{r}="","",IF(C{r}>Settings!$B$6,"TOO LONG","OK"))'},
             highlight_rules={"D": ("equal", '"TOO LONG"', "F8D7DA")}),
        dict(name="Settings", intro="Apne platform ke limits.", headers=["Setting", "Value"], rows=[["Max title length", 140], ["Max tag length", 20]], widths=[20, 10]),
    ])


def profit(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "POD Profit Calculator", [
        dict(name="Own shop", intro="Etsy/own store + print partner. Fees platform aur country ke hisaab se alag — apne platform ke fees page se bharo. Example rows sirf misaal hain.",
             headers=["Product", "Sale price $", "Base cost $", "Shipping cost $", "Platform fee %", "Fixed fees $", "Ad cost / sale $", "Payout fee %", "Profit $", "Profit Rs", "Margin %", "Verdict"],
             rows=[["Example: tee", 24, 12.5, 0, 0.1, 0.5, 2, 0.02, None, None, None, None], ["Example: hoodie", 45, 26, 0, 0.1, 0.5, 3, 0.02, None, None, None, None],
                   ["Example: mug", 18, 9, 0, 0.1, 0.5, 2, 0.02, None, None, None, None]],
             fill_rows=17, widths=[22, 11, 11, 13, 13, 11, 13, 11, 10, 11, 10, 14],
             formulas={"I": '=IF(A{r}="","",ROUND((B{r}-C{r}-D{r}-B{r}*E{r}-F{r}-G{r})*(1-H{r}),2))', "J": '=IF(A{r}="","",ROUND(I{r}*Settings!$B$5,0))',
                       "K": '=IF(A{r}="","",IFERROR(I{r}/B{r},""))', "L": '=IF(A{r}="","",IF(I{r}<=0,"LOSS",IF(K{r}<Settings!$B$6,"RAISE PRICE","OK")))'},
             pct_cols=["E", "H", "K"], money_cols=["B", "C", "D", "F", "G", "I"], money_fmt='"$"#,##0.00',
             highlight_rules={"L": ("equal", '"LOSS"', "F8D7DA")}),
        dict(name="Royalty", intro="Marketplace royalty model: base price × your markup % = royalty. Platform ka current royalty page check karo.",
             headers=["Platform / product", "Base price $", "Your markup %", "Royalty $", "Payout fee %", "Net $", "Net Rs"],
             rows=[["Example: tee", 20, 0.2, None, 0.02, None, None], ["Example: sticker", 3, 0.3, None, 0.02, None, None]], fill_rows=18, widths=[24, 12, 13, 10, 12, 9, 10],
             formulas={"D": '=IF(A{r}="","",ROUND(B{r}*C{r},2))', "F": '=IF(A{r}="","",ROUND(D{r}*(1-E{r}),2))', "G": '=IF(A{r}="","",ROUND(F{r}*Settings!$B$5,0))'},
             pct_cols=["C", "E"], money_cols=["B", "D", "F"], money_fmt='"$"#,##0.00'),
        dict(name="Local PKR", intro="Local POD (Pakistan): sab Rs mein. Returns allowance = kitne % COD orders wapas aate hain × courier kharcha.",
             headers=["Product", "Sale price", "Blank", "Printing", "Packing", "Courier", "Return rate %", "Ad cost / order", "Profit", "Margin %", "Verdict"],
             rows=[["Example: DTF tee", 2499, 750, 450, 60, 250, 0.15, 200, None, None, None], ["Example: sublimation mug", 1499, 350, 250, 80, 250, 0.1, 150, None, None, None]],
             fill_rows=18, widths=[24, 10, 8, 9, 8, 9, 12, 13, 9, 9, 13],
             formulas={"I": '=IF(A{r}="","",ROUND(B{r}*(1-G{r})-C{r}-D{r}-E{r}-F{r}*(1+G{r})-H{r},0))', "J": '=IF(A{r}="","",IFERROR(I{r}/B{r},""))',
                       "K": '=IF(A{r}="","",IF(I{r}<=0,"LOSS",IF(J{r}<Settings!$B$6,"RAISE PRICE","OK")))'},
             pct_cols=["G", "J"], money_cols=["B", "C", "D", "E", "F", "H", "I"], money_fmt='"Rs "#,##0',
             highlight_rules={"K": ("equal", '"LOSS"', "F8D7DA")}),
        dict(name="Settings", intro="USD→PKR rate (aaj ka rate daalo) aur minimum margin.", headers=["Setting", "Value"], rows=[["USD to PKR (example — update)", 280], ["Minimum margin", 0.2]],
             widths=[30, 10], pct_cols=[]),
    ])
    import openpyxl
    wb = openpyxl.load_workbook(path)
    wb["Settings"]["B6"].number_format = "0%"
    wb.save(path)


def tracker(path, p, cfg):
    st = ["Live", "Draft", "—"]
    filegen.xlsx(path, cfg.BRAND, "Design & Listing Tracker", [
        dict(name="Designs", intro="Har design ki ek row. IP checked = trademark + reverse image search ho gaya. Live count khud calculate hota hai.",
             headers=["Design ID", "Design name", "Niche", "Created", "AI tool", "Upscaled?", "IP checked?", "AI disclosed?", "Etsy", "Marketplace 1", "Marketplace 2", "Local", "Live on", "Notes"],
             rows=[["D-001", "Example: retro chai badge", "Chai lovers", "2026-12-07", "[tool]", "Yes", "Yes", "Yes", "Live", "Draft", "—", "Live", None, ""]],
             fill_rows=99, widths=[9, 26, 16, 11, 12, 10, 11, 12, 8, 13, 13, 8, 8, 26], date_cols=["D"],
             formulas={"M": '=IF(A{r}="","",COUNTIF(I{r}:L{r},"Live"))'},
             dropdowns={"F": ["Yes", "No"], "G": ["Yes", "No"], "H": ["Yes", "No", "N/A"], "I": st, "J": st, "K": st, "L": st},
             highlight_rules={"G": ("equal", '"No"', "F8D7DA")}),
        dict(name="Summary", intro="Overview.", headers=["Metric", "Value"],
             rows=[["Designs", '=COUNTA(Designs!A5:A104)'], ["IP checked", '=COUNTIF(Designs!G5:G104,"Yes")'], ["Live listings (all channels)", '=SUM(Designs!M5:M104)'],
                   ["Designs not IP-checked", '=COUNTIF(Designs!G5:G104,"No")']], widths=[28, 10]),
    ])


def plan30(path, p, cfg):
    plan = ["Module 1: POD basics", "10 listings study", "Module 2: platform choose", "Payoneer / accounts (own identity)", "Module 3: 20 niche ideas",
            "Niche workbook — top 3", "Module 4: 10 AI drafts", "Text + editing in Canva", "Module 5: IP checks", "Module 6: print files",
            "Mockups", "Module 7: 5 listings", "SEO titles + tags", "Module 8: profit check", "5 more designs",
            "5 more listings", "Pinterest/Instagram setup", "3 reels (process)", "Local printer samples", "QC samples",
            "WhatsApp catalogue", "10 more designs", "Listings + tags", "Review what gets views", "Improve 5 listings",
            "New niche test", "Tracker update", "Community posts (no spam)", "Month review", "Next 30 days plan"]
    filegen.xlsx(path, cfg.BRAND, "30-Day POD Launch Plan", [
        dict(name="Plan", intro="30 din, roz ek milestone. B5 mein start date daalo — baqi khud bharega.",
             headers=["Day", "Date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 2, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 12, 34, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="ai-print-on-demand-course", name="AI Print-on-Demand Course", cat="course", fmt="pdf", price=2990, mrp=5990, badge="Start here",
         tagline="10 modules — platforms, niches, AI designs, IP safety, listings, profit.",
         desc="POD ke dono models, Pakistan se kaam karne wale platforms, niche research, AI design workflow, trademark/AI rules, print files, listings, profit aur marketing — honest notes ke saath.",
         outcomes=["Clear POD roadmap", "Safe, original designs", "Real profit maths"], includes=["10 modules + tasks", "Platform overview", "Honest notes"],
         content=COURSE, merch=("tee", "AI MADE")),
    dict(id=2, slug="pod-platform-guide-pakistan", name="POD Platform Guide (Pakistan)", cat="platforms", fmt="pdf", price=1490, mrp=2990, badge="Must-have",
         tagline="Etsy via Payoneer, marketplaces, own store, local POD.",
         desc="Kaunsa platform kaise kaam karta hai, Pakistan se payout ke options, kya check karna hai, aur kis surat mein kahan se shuru karein.",
         outcomes=["Right platform", "Payout clarity", "No rule-breaking"], includes=["4 routes", "Decision table", "Red flags"], content=PLATFORMS, merch=("tote", "SHIP IT")),
    dict(id=3, slug="ai-design-prompt-pack", name="AI Design Prompt Pack", cat="design", fmt="pdf", price=1290, mrp=2490, badge="Popular",
         tagline="60 print-ready prompts — badges, halftone, line art, patterns.",
         desc="60 prompts 7 styles mein, print-ready ending, text aur IP rules, upload checklist.",
         outcomes=["Faster designs", "Print-ready output", "Fewer IP mistakes"], includes=["60 prompts", "7 styles", "Checklist"], content=PROMPTS, merch=("poster", "RETRO")),
    dict(id=4, slug="niche-research-workbook", name="Niche Research Workbook", cat="design", fmt="xlsx", price=1290, mrp=2490,
         tagline="Demand, competition, evergreen, IP risk → score out of 100.",
         desc="Har niche idea ko score karo; IP risk High ho to verdict AVOID. TEST IT / MAYBE / SKIP khud.",
         outcomes=["Better niches", "No IP traps", "Clear focus"], includes=["40-row sheet", "Score formula", "Verdicts"], content=niche, merch=("cap", "NICHE")),
    dict(id=5, slug="trademark-copyright-safety-guide", name="Trademark & Copyright Safety Guide", cat="platforms", fmt="pdf", price=990, mrp=1990,
         tagline="4 checks before every upload — plus AI rules.",
         desc="Kya kabhi upload nahi karna, trademark search kaise, AI aur copyright (US Copyright Office 2025), Etsy ke AI disclosure rules, takedown ka jawab.",
         outcomes=["Account safety", "Original work", "AI rules clear"], includes=["Never-upload list", "4 checks", "AI rules"], content=SAFETY, merch=("hoodie", "ORIGINAL")),
    dict(id=6, slug="listing-copy-kit", name="Listing Copy Kit", cat="sell", fmt="docx", price=990, mrp=1990,
         tagline="Title formula, description, 13 tags, customer messages.",
         desc="Editable listing template: title formula, description sections, AI disclosure line, tag table, mockup checklist aur customer messages.",
         outcomes=["Clear listings", "Honest disclosure", "Faster uploads"], includes=["Templates", "Tag table", "Messages"], content=None, merch=("mug", "LISTED")),
    dict(id=7, slug="seo-title-tag-builder", name="SEO Title & Tag Builder", cat="sell", fmt="xlsx", price=990, mrp=1990,
         tagline="Words in → title out, with length checks for titles and tags.",
         desc="Keyword, style, product, audience aur gift phrase se title banta hai; title (140) aur tag (20) length checks.",
         outcomes=["Consistent titles", "No length errors", "Better tags"], includes=["Title builder", "Tag checker", "Settings"], content=seo, merch=("tee", "TAGS")),
    dict(id=8, slug="pod-profit-calculator", name="POD Profit Calculator", cat="sell", fmt="xlsx", price=1290, mrp=2490, badge="Popular",
         tagline="Own shop, royalty and local PKR — real profit per sale.",
         desc="Fees, ads, payout fee aur USD→PKR ke baad asal profit; royalty model; local COD returns ke saath PKR calculator.",
         outcomes=["No loss-making prices", "USD + PKR view", "Local COD maths"], includes=["3 calculators", "Verdicts", "Settings"], content=profit, merch=("mug", "PROFIT?")),
    dict(id=9, slug="print-file-spec-sheet", name="Print File Spec Sheet", cat="design", fmt="pdf", price=790, mrp=1490,
         tagline="300 DPI, sizes, transparency, dark vs light shirts.",
         desc="Common file sizes, AI image se print file tak 6 steps, dark/light versions aur final checklist.",
         outcomes=["Sharp prints", "Fewer rejections", "Faster prep"], includes=["Sizes table", "6 steps", "Checklist"], content=SPECS, merch=("poster", "300 DPI")),
    dict(id=10, slug="local-pod-playbook", name="Local POD Playbook (Pakistan)", cat="platforms", fmt="docx", price=1490, mrp=2990,
         tagline="DTF/sublimation partners, QC, WhatsApp orders, COD.",
         desc="Print method, printer partner, sample QC, orders, courier/COD, pricing, policies aur pehle mahine ka plan.",
         outcomes=["Local sales channel", "Quality control", "Clear policies"], includes=["Methods table", "QC checklist", "4-week plan"], content=None, merch=("hoodie", "LOCAL")),
    dict(id=11, slug="design-listing-tracker", name="Design & Listing Tracker", cat="sell", fmt="xlsx", price=790, mrp=1490,
         tagline="Every design, every channel, every check.",
         desc="Design ID, AI tool, upscaled, IP checked, AI disclosed aur 4 channels ka status; live count aur summary.",
         outcomes=["Organised catalogue", "IP checks tracked", "Know what's live"], includes=["100 rows", "Dropdowns", "Summary"], content=tracker, merch=("tote", "LOG")),
    dict(id=12, slug="30-day-pod-launch-plan", name="30-Day POD Launch Plan", cat="course", fmt="xlsx", price=790, mrp=1490,
         tagline="Roz ek milestone — niche se pehli listings tak.",
         desc="Course 30 din ke plan mein: hours, auto dates aur progress.",
         outcomes=["Daily focus", "First listings in week 2", "Momentum"], includes=["30 milestones", "Auto dates", "Progress"], content=plan30, merch=("cap", "30 DAYS")),
]

_DOCX = {"listing-copy-kit": ("Listing Copy Kit", LISTING), "local-pod-playbook": ("Local POD Playbook (Pakistan)", LOCAL)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Printloom Pro Pass", tagline="Course + 11 tools — platforms, AI designs, IP safety, listings, profit aur local POD.",
              price=6999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Pass: course + 11 tools [[Rs 6,999]]",
    kicker="AI print-on-demand course · Pakistan",
    h1=("Design aap ka,", "print unka."),
    lead="AI se original designs, sahi platforms (Etsy via Payoneer, marketplaces, local POD), trademark safety, listings aur profit maths — ek course aur 11 tools, [[Pakistan]] ke sellers ke liye.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["ai-print-on-demand-course", "pod-platform-guide-pakistan", "ai-design-prompt-pack"],
    how_title="Design. List. Sell.",
    steps=[("Original designs", "60 AI prompts, niche workbook aur print file specs."),
           ("Safe listings", "Platform guide, trademark checks, listing kit aur SEO builder."),
           ("Real profit", "Profit calculator (USD + PKR), local POD playbook aur tracker.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, AI design, platforms & safety, listings & profit — click karo aur andar dekho.",
    bundle_points=["AI Print-on-Demand Course", "All 11 tools (PDF, Excel, Word)", "60 AI prompts", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Pakistan se Etsy par bech sakte hain?", "Etsy Payments ki list mein Pakistan Payoneer ke zariye shamil hai. Apni identity aur apna Payoneer use karo; current rules Etsy Help par check karo."),
         ("Design skill nahi hai — chalega?", "Haan. AI prompts + Canva se shuru karo; course editing aur print-ready files sikhata hai."),
         ("Kya earning guarantee hai?", "Nahi. POD mein competition hai aur waqt lagta hai; course process, tools aur safety deta hai."),
         ("AI designs legal hain?", "Platform rules follow karo (jaise Etsy par AI disclosure) aur brands/characters se bacho. Guide detail mein batati hai — legal advice nahi."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Pro Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Pro Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Printloom ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="poster", tag="NEW", head="Design aap ka, [[print unka]].", size=86, merch="tee", art="MADE IN PK", burst="AI +<br>YOU",
         stamp=("PRINT ON DEMAND", "PK", "COURSE + 11 TOOLS")),
    dict(slug="one-design", kind="merchrow", head="1 design. [[4 products.]]", size=90, art="CHAI",
         items=[("tee", "T-SHIRT", 330), ("hoodie", "HOODIE", 330), ("tote", "TOTE", 290), ("mug", "MUG", 290)]),
    dict(slug="how-it-works", kind="steps", head="POD kaise [[chalta]] hai?", size=84, plate="#0078BF",
         steps=[("Design", "AI + aap ki editing"), ("Upload", "Platform ya print partner"), ("Order", "Customer khareedta hai"), ("Print + ship", "Partner banata aur bhejta hai"), ("Profit", "Fees ke baad aap ka hissa")]),
    dict(slug="niches", kind="stickers", head="Niche = [[audience]] + interest", size=78,
         stickers=["Chai lovers", "Nurses", "Cat moms", "Urdu poetry", "Teachers", "Gamers", "Gardeners", "Bookworms", "Bikers"]),
    dict(slug="ip-rules", kind="dosdonts", head="Account [[bachao]]", size=92, do_t="KARO", dont_t="MAT KARO",
         do=["Original ideas", "Trademark search", "Apni editing", "AI disclose (Etsy)"], dont=["Brand logos", "Cartoon characters", "Team names", "Song lyrics"]),
    dict(slug="profit-maths", kind="ticket", head="Asal [[profit]] kitna?", size=92, ticket_title="EXAMPLE · 1 TEE",
         lines=[("Sale price", "$24.00"), ("Base tee + print", "−$12.50"), ("Platform fees*", "−$2.90"), ("Ads per sale*", "−$2.00"), ("Payout fee 2%", "−$0.13")],
         total=("Profit", "$6.47"), note="*Example numbers. Apne platform ki fees calculator mein daalo. Guarantee nahi."),
    dict(slug="etsy-pakistan", kind="fact", head="Etsy + [[Pakistan]]?", size=96, stamp=("ETSY PAYMENTS", "PK", "VIA PAYONEER"),
         text="Etsy Payments ki eligible countries mein Pakistan [[Payoneer]] ke zariye shamil hai. Apni identity, apna account.",
         source="Etsy Help Center — Countries Eligible for Etsy Payments (checked Dec 2026)"),
    dict(slug="ai-disclose", kind="fact", head="AI design? [[Batao.]]", size=96, plate="#0078BF", stamp=("ETSY RULE", "AI", "DISCLOSE IT"),
         text="Etsy par AI se bane designs 'designed by' category mein aate hain — listing mein [[AI use disclose]] karna zaroori hai.",
         source="Etsy Creativity Standards (July 2024) & Seller Handbook"),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools, [[ek price]]", size=78, cta="WhatsApp"),
]
CAPTIONS = [
    "Design aap ka, print aur shipping unka. 👕\nPrintloom: AI print-on-demand course + 11 tools — platforms, AI designs, trademark safety, listings, profit.\nWhatsApp 0314-7352474\n#printondemand #pakistan #aidesign",
    "1 design → tee, hoodie, tote, mug. POD ka asal faida: ek design, kai products. (Generic mockups.)\n#pod #merch #etsyseller",
    "POD kaise chalta hai: design → upload → order → print + ship → profit. Na stock, na machine.\n#printondemandbusiness #freelancingpakistan",
    "Niche = audience + interest. Chai lovers, nurses, cat moms, Urdu poetry… 40-row workbook mein score karo. 📌\n#nicheresearch #podniche",
    "Account bachao: original ideas, trademark search, apni editing. Brand logos, characters, team names, lyrics — kabhi nahi.\n#trademark #etsytips",
    "Asal profit = sale − base cost − fees − ads − payout fee. Example numbers; calculator mein apni fees daalo. Guarantee nahi.\n#podprofit #etsy",
    "Etsy Payments ki list mein Pakistan Payoneer ke zariye shamil hai (Etsy Help Center). Apni identity, apna account — kisi aur ka nahi.\n#etsypakistan #payoneer",
    "Etsy par AI designs 'designed by' hain — listing mein AI use disclose karo (Etsy Creativity Standards).\n#aiart #etsyrules",
    "Pro Pass: course + 11 tools — Rs 6,999. WhatsApp delivery, Roman Urdu + English.\nWhatsApp 0314-7352474\n#printloom #printondemand",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + Pinterest + YouTube Shorts. Post 1 launch day, phir roz ek. Reels: AI prompt → Canva edit → mockup process. "
                "Mockups generic rakho; sales screenshots ya earning claims nahi.")

ADS = [
    dict(slug="course", kind="product", product="ai-print-on-demand-course", tag="COURSE", head="POD seekho, [[AI ke saath]]", size=76, cta="Order"),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools. [[Rs 6,999]]", size=78, cta="WhatsApp"),
    dict(slug="poster", kind="poster", head="Na stock. Na [[machine]].", size=92, merch="hoodie", art="ORIGINAL", burst="POD", stamp=("MADE TO ORDER", "PK", "AI + YOU")),
    dict(slug="platforms", kind="product", product="pod-platform-guide-pakistan", head="Pakistan se [[kahan]] bechein?", size=76, cta="Get guide"),
    dict(slug="prompts", kind="product", product="ai-design-prompt-pack", head="[[60 prompts]], print-ready", size=80, cta="Get prompts"),
    dict(slug="safety", kind="product", product="trademark-copyright-safety-guide", head="Upload se pehle [[4 checks]]", size=76, cta="Get guide"),
    dict(slug="profit", kind="product", product="pod-profit-calculator", head="Loss wali [[pricing]] band", size=78, cta="Get calculator"),
    dict(slug="local", kind="product", product="local-pod-playbook", head="Local POD, [[COD]] ke saath", size=78, cta="Get playbook"),
    dict(slug="niches", kind="stickers", head="Kaunsa [[niche]]? Score karo.", size=80,
         stickers=["Chai lovers", "Nurses", "Cat moms", "Urdu poetry", "Teachers", "Gamers", "Gardeners", "Bookworms", "Bikers"]),
]
AD_COPY = [
    ("Print-on-demand seekho — platforms, niches, AI designs, trademark safety, listings, profit. 10 modules, Roman Urdu. Rs 2,990.", "AI Print-on-Demand Course", "Send WhatsApp message"),
    ("Course + 11 tools: platform guide, 60 AI prompts, niche workbook, IP safety, listing kit, SEO builder, profit calculator, local POD playbook. Rs 6,999.", "Printloom Pro Pass", "Send WhatsApp message"),
    ("Design aap ka, print aur shipping partner ki. Na stock, na machine — process seekho.", "Start print-on-demand", "Learn more"),
    ("Etsy via Payoneer, marketplaces, own store aur local POD — Pakistan ke sellers ke liye guide.", "POD Platform Guide (Pakistan)", "Send WhatsApp message"),
    ("60 print-ready AI prompts — badges, halftone, line art, kawaii, patterns.", "AI Design Prompt Pack", "Send WhatsApp message"),
    ("Brands, characters, lyrics se bacho. 4 checks + AI rules.", "Trademark & Copyright Safety Guide", "Send WhatsApp message"),
    ("Fees, ads, payout fee, USD→PKR — asal profit per sale.", "POD Profit Calculator", "Send WhatsApp message"),
    ("DTF/sublimation partners, QC, WhatsApp orders, COD — local POD ka plan.", "Local POD Playbook", "Send WhatsApp message"),
    ("Demand, competition, evergreen, IP risk → niche score out of 100.", "Niche Research Workbook", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 18–35, students + freelancers + small business (Advantage+). Rs 1,500–3,000/day; start with ads 01, 02, 03, 04. "
           "No earning claims or sales screenshots; generic mockups only; no brand/character designs in ads.")

RESEARCH_SUMMARY = ("**Why this niche:** print-on-demand with AI designs is a popular online-income topic; Etsy now lists Pakistan for Etsy Payments via Payoneer, and Udemy has many POD courses "
                    "(mostly English). Printloom teaches POD in Roman Urdu with Pakistan-specific platform, payout, IP-safety and local-COD guidance.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Pro Pass), quick replies, labels.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Socials** — Instagram, Facebook, TikTok, Pinterest, YouTube: logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 03, 04 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day.
6. **Proof** — record your own process reels (prompt → edit → mockup); no sales screenshots."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no product named 'Printloom' (3 Dec 2026; similar: Printlooper app); do a trademark check.\n"
              "- Domain printloom.pk and handles not purchased.\n"
              "- Platform payout options, fees and AI rules change — re-check Etsy/marketplace help pages before each update. Not affiliated with any platform.")
