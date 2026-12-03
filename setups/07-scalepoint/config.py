"""Setup 07 — Scalepoint (Pakistan): Meta Ads mastery course + media buyer toolkit (Roman Urdu + English)."""
import filegen

BRAND = dict(
    name="Scalepoint", wordmark="scalepoint", domain="scalepoint.pk", market="local",
    tagline="Meta Ads seekho — business ke liye ya client work ke liye",
    promise="A Meta Ads (Facebook + Instagram) course and media-buyer toolkit for Pakistan: campaign blueprints, pixel/CAPI setup, creatives with AI, testing tracker, ROAS calculator, client reporting and a freelancer kit.",
    name_story="'Scale' + 'point' — the point where ads start to scale. Short, premium English name that sounds like an agency or SaaS brand.",
    primary="#7C3AED", accent="#10B981", highlight="#FDE047", ink="#111827", paper="#F7F6F3", soft="#EDE7FE",
    display_font="Lexend", whatsapp="923147352474", handle="@scalepoint.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="Meta Ads jo [[results]] laayein",
    banner_sub="Course + 11 tools · campaigns · creatives · tracking · clients",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "setup": "Setup", "creative": "Creatives", "scale": "Scale & Clients"}
CAT_STYLE = {"course": ("#111827", "#FFFFFF", "#FDE047"), "setup": ("#7C3AED", "#FFFFFF", "#FDE047"),
             "creative": ("#10B981", "#111827", "#FFFFFF"), "scale": ("#EDE7FE", "#111827", "#7C3AED")}

COURSE = """
# Course ka naqsha
9 modules, har module ke end par **action step**. Goal: aap khud campaign bana sako, test kar sako, numbers parh sako aur decide kar sako — apne business ke liye ya clients ke liye.

> Aapko chahiye: ek Facebook Page, Instagram account, Business Portfolio (Business Manager), ek payment card, aur Rs 1,000–3,000/day ka test budget. Pehle din se lakhon ki zaroorat nahi.

## Module 1 — Meta Ads kaise kaam karte hain (2025–26 wala system)
- Meta ka delivery system ab **creative** se audience dhoondta hai. Broad targeting + strong creatives = aaj ka formula.
- Aapka kaam: sahi **objective**, saaf **tracking**, aur **mukhtalif creatives** (alag angles, alag formats).
- 3 cheezein jo results decide karti hain: **offer**, **creative**, **conversion path** (WhatsApp / website / form).

**Action:** Apne business ka ek line ka offer likho: "[Kis ko] [kya result] [kitne mein] [kyun hum]."

## Module 2 — Account setup sahi tareeqe se
- Business Portfolio banao, Page aur Instagram connect karo, ad account banao (PKR currency, Pakistan timezone).
- **2-factor authentication** sab admins par. Personal profile real aur purana ho to behtar.
- Payment: debit/credit card jo international online payments allow kare. Bank se check karo ke card par online/international limit on hai.
- **Account Safety Guide** follow karo — restrictions ki aksar wajah galat setup hoti hai.

**Action:** Account setup checklist poori karo.

## Module 3 — Tracking: Pixel, Conversions API, WhatsApp
- Website hai to **Pixel + Conversions API** (Shopify/WordPress par integration se). Events: ViewContent, AddToCart, InitiateCheckout, Purchase / Lead.
- WhatsApp business ke liye: **Messages** objective, aur conversations ko labels se track karo (New / Price sent / Ordered / Delivered).
- **Pixel & CAPI Checklist** se Events Manager mein test karo.

**Action:** Test event fire karo aur Events Manager mein dekho.

## Module 4 — Campaign structure (blueprints)
| Goal | Objective | Structure |
|---|---|---|
| WhatsApp orders/enquiries | Engagement → Messages (WhatsApp) | 1 campaign, 1 ad set (broad, Pakistan/city), 3–6 ads |
| Website sales | Sales (Pixel: Purchase) | 1 campaign, 1 ad set Advantage+ audience, 4–6 ads |
| Leads (services, real estate, education) | Leads (Instant form, higher intent) | 1 campaign, 1 ad set, 3–5 ads |
| Retargeting | Sales/Messages | Website visitors / engagers 30 days |

Detail **Campaign Blueprints** PDF mein — har setting ke saath.

**Action:** Apna pehla test campaign blueprint ke mutabiq banao (publish mat karo abhi).

## Module 5 — Creatives jo kaam karte hain
- Har test mein **3–6 creatives**, har ek alag **angle**: problem, result/demo, comparison, offer, testimonial (real), founder.
- Formats: 9:16 video (Reels/Stories), 4:5 image/video (Feed), carousel.
- Pehle 2 second = hook. Urdu/Roman Urdu captions on-screen.
- AI se speed: scripts, hooks, image variations, background removal — **Hook Bank**, **Copy Templates** aur **AI Prompt Pack** use karo.

**Action:** 6 creatives banao (2 video, 3 image, 1 carousel).

## Module 6 — Budget aur launch
- Test budget: kam az kam itna ke har ad set ko roz ~3–5 results mil sakein. WhatsApp ke liye aam tor par Rs 1,500–3,000/day se shuru.
- **Budget & ROAS Calculator** se pehle **break-even ROAS** aur **max cost per order** nikalo.
- Launch ke baad **3 din kuch mat chhero** (learning phase).

## Module 7 — Numbers parhna
| Metric | Kya batata hai | Kamzor ho to |
|---|---|---|
| CTR (link) | Creative/offer kitna pull karta hai | Naya hook / naya angle |
| CPM | Audience/creative ki "keemat" | Creative quality, broad audience |
| Cost per message/result | Asli kharcha | Offer, landing, creative |
| Conversion rate (message → order) | Aapki sales team/WhatsApp | Scripts, response time |
| ROAS | Revenue ÷ spend | Price, AOV, creative |

**Creative Testing Tracker** mein roz numbers daalo — verdict khud aata hai: KILL / WAIT / ITERATE / SCALE.

## Module 8 — Scale karna
- Winner ad set ka budget **har 2–3 din 20–30%** barhao.
- Winner creative ke **naye hooks** aur **naye formats** banao.
- Naye angles test karte raho — creative fatigue 2–4 hafte mein aata hai.
- Retargeting aur lookalike/Advantage+ audiences add karo jab data ho.

## Module 9 — Client work (freelancing)
- **Freelancer Kit:** packages, proposal, onboarding form, contract points.
- **Client Report Template:** har hafte ek page — kya hua, kyun, agla kadam.
- Pehle 1–2 clients ke liye reasonable fee aur clear scope; results ka wada mat karo — process ka wada karo.

---
# Honest baat
- Ads se loss bhi ho sakta hai. Is liye chhote budget se test, phir data ke saath scale.
- Benchmarks har niche aur city mein alag hote hain — aapke account ka data hi asli baseline hai.
- Hum kisi earning ya result ki guarantee nahi dete.
"""

BLUEPRINTS = """
# Campaign Blueprints
Har blueprint: kab use karein, settings, kitne ads, budget aur pehle 7 din ka plan. Settings ke naam Meta kabhi kabhi badalta hai — matlab wahi rehta hai.

## Blueprint 1 — WhatsApp Messages (Pakistan ka sab se common)
**Kab:** COD products, services, local businesses, jahan customer pehle baat karna chahta hai.
| Level | Setting |
|---|---|
| Campaign | Engagement → Messaging apps → WhatsApp |
| Budget | Ad set budget Rs 1,500–3,000/day (test) |
| Location | Pakistan ya specific cities (delivery coverage ke hisaab se) |
| Age | 20–55 (product ke hisaab se), gender sirf agar product ek gender ka ho |
| Targeting | Broad / Advantage+ audience (interests sirf suggestion) |
| Placements | Advantage+ placements |
| Ads | 3–6 creatives, alag angles |
| Greeting | WhatsApp greeting + 3 quick questions (product, city, quantity) |

**Day 1–3:** kuch mat badlo. **Day 4:** CTR < 0.8% aur mehnga cost per message wale ads band. **Day 7:** best 2 ads ke naye hooks.

## Blueprint 2 — Website Sales (Shopify/WordPress)
| Level | Setting |
|---|---|
| Campaign | Sales, Advantage+ sales campaign ya manual sales |
| Conversion | Website, event: Purchase (data kam ho to AddToCart se shuru) |
| Budget | Target cost per purchase × 2–3 per day |
| Audience | Advantage+ audience; existing customers exclude (agar acquisition goal ho) |
| Ads | 4–6 creatives + catalog ad (agar 20+ products) |

## Blueprint 3 — Lead Forms (services, education, real estate)
| Level | Setting |
|---|---|
| Campaign | Leads → Instant forms |
| Form type | **Higher intent** (review screen) |
| Questions | Naam, phone, city + 1–2 qualifying questions (budget, timeline) |
| Follow-up | 15 minutes ke andar call/WhatsApp — warna lead thanda |

## Blueprint 4 — Retargeting
- Audiences: website visitors 30 din, Instagram/Facebook engagers 30 din, video viewers 50% 30 din, WhatsApp pe message karne wale.
- Creatives: offer, testimonial (real), FAQ / objection answer.
- Budget: total ka 10–20%.

## Blueprint 5 — Scaling
| Situation | Action |
|---|---|
| Ad set cost target se kam, 3+ din | Budget +20–30% har 2–3 din |
| Ek ad sab spend le raha hai aur acha hai | Uske 3 naye hook versions |
| Frequency 3+ aur CTR gir raha | Naya angle / format |
| Sab ads mehnge | Offer ya landing page check karo, sirf ads nahi |

## Naming convention
`[Objective] – [Product] – [Audience] – [Date]` e.g. `MSG – LunchBox – PK Broad – 01Dec`
Ads: `[Angle]-[Format]-[Hook#]` e.g. `Problem-9x16-H2`
"""

PIXEL = """
# Pixel & Conversions API Setup Checklist

## A. Business Portfolio
[ ] Business Portfolio (Business Manager) bana hua, business ka naam aur email sahi
[ ] Page aur Instagram account connected
[ ] Ad account: currency PKR, timezone Asia/Karachi (baad mein nahi badalta)
[ ] Har admin par 2-factor authentication
[ ] Kam az kam 2 admins (ek backup)

## B. Pixel / Dataset
[ ] Events Manager mein Pixel (dataset) bana
[ ] Website par install: Shopify → Facebook & Instagram app; WordPress/WooCommerce → official plugin
[ ] Domain verify kiya (Brand safety → Domains)
[ ] Conversions API on (integration ke through — Shopify/WordPress app mein "Maximum" data sharing)

## C. Events test
| Event | Kab fire ho | Test kiya? |
|---|---|---|
| PageView | Har page | |
| ViewContent | Product page | |
| AddToCart | Cart button | |
| InitiateCheckout | Checkout page | |
| Purchase | Thank-you page, value + currency PKR | |
| Lead | Form submit | |

[ ] Events Manager → Test events mein sab dikh rahe hain
[ ] Purchase event mein value aur currency aa rahi hai
[ ] Duplicate events nahi (Pixel + CAPI deduplication "event_id" se)
[ ] Event match quality "Good" ya behtar (email/phone hashing integration karta hai)

## D. WhatsApp tracking (bina website)
[ ] WhatsApp Business app connected to Page
[ ] Labels: New, Price sent, Ordered, Delivered, Returned
[ ] Roz ka hisaab: messages, orders, delivered (Testing Tracker mein)

## E. Common masle
| Masla | Hal |
|---|---|
| Purchase event 2 baar | CAPI + Pixel dono bina dedup — integration settings check |
| Value 0 aa rahi | Theme/plugin update, checkout event settings |
| Events nahi aa rahe | Ad blocker band karke test, domain verify, cache clear |
"""

HOOKS = """
# Hook Bank — 60 hooks (Roman Urdu + English)
Brackets badlo. Har test mein ek hi body ke saath 3 hooks try karo — hook sab se sasta aur sab se bara lever hai.

## Problem (10)
1. "Agar aapka [masla] bhi roz [hota] hai, to ye dekho."
2. "[Audience], [masla] se tang aa gaye ho?"
3. "Ye galti 90% log [kaam] mein karte hain." (sirf agar sach ho — warna "aksar log")
4. "[Masla] ki asli wajah ye hai."
5. "Har mahine [paisa/waqt] zaya ho raha hai [wajah] se?"
6. "Stop! [Galat aadat] band karo."
7. "Kya aapka [cheez] bhi [masla] karta hai?"
8. "[Mausam/season] aa gaya — [masla] phir shuru."
9. "Ye [cheez] khareedne se pehle ek baat jaan lo."
10. "[Masla]? 30 second do."

## Result / Demo (10)
11. "Dekho [product] ye kaise karta hai."
12. "Sirf [waqt] mein [result]."
13. "[Pehle] vs [baad] — same din." (sirf real footage)
14. "Ye test dekh lo pehle."
15. "Iska kamaal hissa ye hai…"
16. "3 tareeqe [product] use karne ke."
17. "[Product] ko maine [test] kiya — nateeja dekho."
18. "Is chhoti si cheez ne [bari cheez] ki jagah le li."
19. "Ek click, aur [result]."
20. "Ye kaam pehle [waqt] leta tha."

## Offer (10)
21. "Sirf is hafte: [offer]."
22. "Cash on delivery — pehle dekho, phir pay karo."
23. "[Qty] lo, [bonus] free."
24. "Delivery free — poore Pakistan mein." (sirf agar sach ho)
25. "[Price] mein [value] — calculation dekho."
26. "Stock limited hai — [qty] bache hain." (sirf agar sach ho)
27. "Eid/Sale special: [offer]."
28. "Order karo, [time] mein ghar par."
29. "Pasand na aaye to [return policy]."
30. "Pehla order? [discount] aapke liye."

## Curiosity (10)
31. "Ye koi nahi batata [topic] ke baare mein."
32. "Mujhe yaqeen nahi tha ye kaam karega."
33. "Ye cheez Pakistan mein abhi naye aayi hai."
34. "Is video ko end tak dekhna."
35. "[Number] log ye kyun le rahe hain?"
36. "Asal farq yahan hai."
37. "Is ka raaz [detail] mein hai."
38. "Pehle ye socha tha… phir ye hua."
39. "Ek sawal: kya aap [cheez] sahi use kar rahe ho?"
40. "Ye dekh kar aap [cheez] ka use badal doge."

## Comparison (10)
41. "Sasta vs [product] — farq dekho."
42. "Market wala vs hamara — same test."
43. "[A] ya [B]? Seedha jawab."
44. "Rs [x] wala vs Rs [y] wala."
45. "Purana tareeqa vs naya tareeqa."
46. "Local vs imported — sach kya hai?"
47. "Dukaan vs online — kahan sasta?"
48. "[Brand type] vs hum: 3 farq."
49. "Ek saal ka kharcha: [A] vs [B]."
50. "Haath se vs [product] se."

## Trust (10)
51. "Hum [x] saal se [kaam] kar rahe hain."
52. "Hamara warehouse/workshop dekho."
53. "Customer ka asli message (permission ke saath)."
54. "Packing kaise hoti hai — live dekho."
55. "Ye product hum khud use karte hain."
56. "Sawal: [common sawal]? Jawab:"
57. "Order se delivery tak — poora process."
58. "Hamari return policy seedhi hai:"
59. "Founder se ek baat."
60. "Kyun hum [cheez] nahi karte."

---
# Rules
- Jhooti scarcity, nakli reviews ya "doctor recommended" jaisi baatein nahi — account bhi bachao aur trust bhi.
- Health, finance, weight loss: Meta policy sakht hai — before/after aur guarantees se bacho.
"""

COPY = """
# Ad Copy Templates (Roman Urdu + English)

## Primary text formulas
### 1. Problem → Solution → Offer
[Masla] se pareshan? 😩
[Product] [kaise hal karta hai] — [1 khaas feature].
✅ [Benefit 1]
✅ [Benefit 2]
✅ Cash on delivery
👉 Abhi WhatsApp karo — "[keyword]" likho.

### 2. Short & direct
[Product] — [price]
[Benefit] · [Benefit] · COD
Order: WhatsApp button dabao 👇

### 3. Story
Pichle mahine [customer type] ne humein bataya: "[real masla]".
Hum ne [product] banaya/laya taake [result].
Aaj [offer]. Details WhatsApp par.

### 4. FAQ style
❓ Size kya hai? [jawab]
❓ Delivery kitne din? [jawab]
❓ Return? [jawab]
Baaki sawal WhatsApp par 👇

### 5. English (premium / urban audience)
Tired of [problem]? Meet [product] — [benefit] in [time].
Free delivery in [cities] · Cash on delivery
Tap "Send message" to order.

## Headlines (40 characters se kam)
- [Product] — COD available
- [Result] sirf [waqt] mein
- [Offer] — sirf is hafte
- Poore Pakistan mein delivery
- [Price] mein [benefit]

## CTA buttons
| Goal | Button |
|---|---|
| WhatsApp | Send WhatsApp message |
| Website sale | Shop now |
| Lead form | Get quote / Sign up |
| Awareness | Learn more |

## WhatsApp greeting (auto)
"Assalam o Alaikum! [Brand] mein khush aamdeed 😊 Bataiye: 1) kaunsa product 2) aapka shehar 3) quantity — hum price aur delivery time bhej dete hain."

## Quick replies
- **/price:** "[Product] ki price [price] hai, delivery [x] din, COD available."
- **/order:** "Order ke liye naam, poora address, shehar aur number bhej dein."
- **/confirm:** "Aapka order confirm hai ✅ [item], [price]. Kal dispatch hoga."
"""

AI_PROMPTS = """
# AI Ad Creative Prompt Pack
ChatGPT, Claude, Gemini, Canva AI, aur image tools ke liye. [Brackets] badlo. AI draft deta hai — final aap check karo.

## Research (5)
1. "Mera product [product], price [price], customer [kaun], Pakistan. Is ke 10 pain points aur 10 desires likho jo customer apni zubaan mein kehta hai (Roman Urdu)."
2. "Ye competitor ads ka text hai: [paste]. Kaunse angles use ho rahe hain aur kaunse missing hain?"
3. "Is product ke 5 objections aur har ek ka honest jawab likho."
4. "Meri audience [audience] ke liye 5 angles: problem, result, comparison, offer, trust."
5. "In customer messages se common sawal nikaalo: [paste WhatsApp chats bina personal info]."

## Copy (6)
6. "Primary text likho (Roman Urdu, 60–90 words), formula: problem → solution → offer → CTA WhatsApp. No fake claims."
7. "10 hooks likho pehle 2 second ke liye, har angle ke 2."
8. "Ye ad copy chhoti karo 40% bina benefit khoe: [paste]."
9. "Ye copy English premium tone mein likho, Lahore/Karachi/Islamabad urban audience."
10. "5 headlines under 40 characters."
11. "Ye copy Meta policy ke hisaab se check karo — personal attributes, guarantees, before/after: [paste]."

## Video scripts (5)
12. "20 second Reel script: hook (2s), problem (4s), product demo (8s), offer (4s), CTA (2s). Har line ke saath [VISUAL]."
13. "Same script ke 3 alag hooks."
14. "UGC style script — ek customer jaise bolta hai, lekin bina jhooti claims ke."
15. "Unboxing video ka shot list."
16. "Is script ke on-screen text (har 2–3 second) likho, Roman Urdu."

## Images (6)
17. Product photo: "Clean product photo of [product] on [surface], soft daylight, minimal background, 4:5, space at top for text."
18. Lifestyle: "[Product] being used in a Pakistani home [kitchen/office/car], natural light, realistic, 4:5."
19. Offer banner: "Bold sale banner background, [brand colours], abstract shapes, empty centre for product, 1:1."
20. Comparison: "Split image: left side messy [problem], right side neat with [product], same angle, 4:5."
21. Background removal + new background (Canva / Photoshop / any AI tool): "Replace background with [scene], keep product unchanged."
22. Carousel: "5-slide carousel plan: hook, problem, solution, proof, offer — text for each slide."

## Testing (3)
23. "In numbers ko analyse karo aur batao kaunsa ad band karun, kaunsa scale: [paste tracker data]."
24. "Mera winner ad ye hai: [describe]. Is ke 5 variations banao — same body, alag hook/format."
25. "CTR acha hai lekin messages kam — kya masla ho sakta hai? 5 checks batao."

---
# Rules
- Real logon ki AI tasveerein bana kar unhe customer na dikhao.
- Product ka AI image asli product jaisa hona chahiye — jo dikhao wahi bhejo.
- AI se bani testimonials nahi.
"""

SAFETY = """
# Account Safety & Ad Policy Guide

## Account restrictions se bachao
[ ] Profile real naam, real photo, purani activity
[ ] 2-factor authentication sab admins par
[ ] Ek hi device/network se login, VPN se bar bar location change nahi
[ ] Naye account par pehle din bara budget nahi — gradually barhao
[ ] Payment card apna, payment fail ho to foran theek karo
[ ] Business Portfolio mein business info poori, domain verified
[ ] Kabhi "rented"/khareeda hua ad account use na karo

## Policy hot spots (ad rejection ki aam wajahein)
| Masla | Misaal | Theek kaise |
|---|---|---|
| Personal attributes | "Kya aap mote ho?" | "Fitness goals ke liye…" |
| Guarantees / income claims | "Roz Rs 10,000 kamao" | Skills/process ki baat |
| Before/after | Health/weight loss | Product use ki video |
| Misleading | Fake countdown, fake "sold out" | Sirf sach |
| Restricted | Supplements, crypto, weapons | Meta ki current policy parho |
| Low-quality landing | Broken link, sirf "WhatsApp karo" page | Saaf page/WhatsApp greeting |
| Copyright | Dusron ki video/music | Apni ya licensed |

## Ad reject ho jaye to
1. Account Quality mein reason parho.
2. Agar galti hai: ad edit karo (naya ad, same mistake nahi).
3. Agar galat reject hua: "Request review" — ek baar, saaf wajah ke saath.
4. Bar bar reject hone wale ads account ko nuqsaan dete hain — pehle theek karo.

## Account restricted ho jaye to
1. Account Quality → reason dekho → "Request review".
2. Identity verification maange to apni ID se karo.
3. Intezaar karo; nayi accounts bana bana kar run karna masla barhata hai.
4. Backup: dusra admin aur Page ke 2 admins hamesha.
"""

FREELANCER = """
# Freelancer & Agency Kit

## Packages (misaal — apne hisaab se price rakho)
| Package | Kya milega | Ad spend kaun dega |
|---|---|---|
| Starter | 1 campaign, 4 creatives/mahina, weekly report | Client |
| Growth | 2–3 campaigns, 8 creatives, retargeting, weekly call | Client |
| Scale | Full account, 12+ creatives, testing roadmap, dashboard | Client |

Fee usually monthly fixed ya fixed + % of spend. **Result ki guarantee nahi** — process aur reporting ka wada.

## Proposal template
**[Client] ke liye Meta Ads plan**
1. **Aaj ka haal:** [current ads/sales/numbers]
2. **Goal (90 din):** [e.g. cost per order Rs X tak laana / WhatsApp orders barhana]
3. **Plan:** setup & tracking (hafta 1), testing (hafta 2–4), scaling (mahina 2–3)
4. **Hum kya karenge:** [list]
5. **Aap kya denge:** product info, photos/videos ki access, timely approvals, ad budget
6. **Reporting:** har [din] report + monthly call
7. **Fee:** [amount] / mahina, [payment terms]
8. **Note:** Ads ke results market, offer aur product par bhi depend karte hain; hum data ke saath behtari karte rehte hain.

## Onboarding form (client se poochein)
| Sawal | Jawab |
|---|---|
| Business ka naam, website/Page | |
| Top 3 products aur margins | |
| Customer kaun hai (age, city, income) | |
| Pehle ads chalaye? Results? | |
| Monthly ad budget | |
| Delivery cities aur COD? | |
| Ad account/Business Portfolio access (partner access) | |
| Brand assets (logo, fonts, photos) | |
| Approve kaun karega | |

## Contract points
- Scope (kitne campaigns/creatives), timeline, fee, payment date
- Ad spend client ke card se — aap ke card se nahi
- Access: partner access through Business Portfolio (password share nahi)
- Notice period: 15–30 din
- Confidentiality

## Delivery checklist (har mahina)
[ ] Weekly reports bheje
[ ] Naye creatives test kiye
[ ] Kill/scale decisions logged
[ ] Monthly summary + agle mahine ka plan
"""


def testing_tracker(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Creative Testing Tracker", [
        dict(name="Ads", intro="Ads Manager se numbers daalo (lifetime ya last 7 days). Target cost per result K2 mein set karo. Verdict khud aata hai.",
             headers=["Ad name", "Angle", "Format", "Spend (Rs)", "Impressions", "Link clicks", "Results", "Orders", "Revenue (Rs)",
                      "CTR", "CPM (Rs)", "Cost/result", "Result→order", "ROAS", "Verdict"],
             rows=[["Problem-9x16-H1", "Problem", "9:16 video", 4500, 52000, 780, 61, 22, 41800, None, None, None, None, None, None],
                   ["Offer-4x5-H2", "Offer", "4:5 image", 3800, 61000, 420, 28, 7, 13300, None, None, None, None, None, None],
                   ["Demo-9x16-H1", "Demo", "9:16 video", 2600, 30000, 240, 9, 2, 3800, None, None, None, None, None, None]],
             fill_rows=80, widths=[20, 12, 12, 11, 12, 11, 9, 9, 13, 8, 10, 11, 12, 8, 12],
             formulas={"J": '=IFERROR(F{r}/E{r},"")', "K": '=IFERROR(D{r}/E{r}*1000,"")', "L": '=IFERROR(D{r}/G{r},"")',
                       "M": '=IFERROR(H{r}/G{r},"")', "N": '=IFERROR(I{r}/D{r},"")',
                       "O": '=IF(A{r}="","",IF(AND(G{r}=0,D{r}>=2*Ads!$Q$2),"KILL",IF(G{r}<3,"WAIT",IF(L{r}<=Ads!$Q$2,IF(N{r}>=Ads!$Q$4,"SCALE","ITERATE"),IF(J{r}<0.008,"KILL","ITERATE")))))'},
             pct_cols=["J", "M"], money_cols=["D", "I", "K", "L"], money_fmt='#,##0',
             dropdowns={"B": ["Problem", "Demo", "Offer", "Comparison", "Trust", "Founder", "UGC"], "C": ["9:16 video", "4:5 video", "4:5 image", "1:1 image", "Carousel"]},
             highlight_rules={"O": ("equal", '"KILL"', "F8D7DA")},
             totals={"D": "sum", "E": "sum", "F": "sum", "G": "sum", "H": "sum", "I": "sum"}),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path); ws = wb["Ads"]
    ws["Q1"] = "Target cost/result (Rs)"; ws["Q2"] = 90
    ws["Q3"] = "Break-even ROAS"; ws["Q4"] = 2.5
    ws.column_dimensions["Q"].width = 22
    wb.save(path)


def roas_calc(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Budget & ROAS Calculator", [
        dict(name="Break-even", intro="Product ke numbers daalo — break-even ROAS, max ad cost per order aur target CPA nikal aata hai (COD returns shamil).",
             headers=["Product", "Price (Rs)", "Product cost", "Packing", "Courier", "RTO %", "Return courier", "Target profit/order",
                      "Expected RTO loss", "Profit before ads", "Max ad cost/order", "Target ad cost/order", "Break-even ROAS"],
             rows=[["Leakproof lunch box", 1899, 650, 40, 220, 0.15, 220, 200, None, None, None, None, None],
                   ["Skin serum 30ml", 1499, 380, 30, 200, 0.12, 200, 150, None, None, None, None, None]],
             fill_rows=30, widths=[22, 10, 11, 9, 9, 8, 12, 14, 14, 14, 15, 16, 13],
             formulas={"I": '=IF(A{r}="","",ROUND(F{r}/(1-F{r})*(E{r}+G{r}),0))', "J": '=IF(A{r}="","",B{r}-C{r}-D{r}-E{r}-I{r})',
                       "K": '=IF(A{r}="","",J{r})', "L": '=IF(A{r}="","",J{r}-H{r})', "M": '=IFERROR(B{r}/J{r},"")'},
             money_cols=list("BCDEGHIJKL"), pct_cols=["F"], highlight_rules={"L": ("lessThan", "0", "F8D7DA")}),
        dict(name="Budget planner", intro="Monthly order target se daily budget nikaalo.",
             headers=["Input", "Value"],
             rows=[["Monthly order target", 300], ["Expected cost per order (Rs)", 450], ["Days in month", 30],
                   ["Monthly ad budget (Rs)", "=B5*B6"], ["Daily budget (Rs)", "=ROUND(B8/B7,-1)"],
                   ["Testing reserve 20% (Rs)", "=ROUND(B8*0.2,-1)"], ["Total with reserve (Rs)", "=B8+B10"]],
             widths=[34, 16], money_cols=["B"], money_fmt='#,##0'),
    ])


def client_report(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Client Report Template", [
        dict(name="Weekly", intro="Har hafte ek row. Change % pichle hafte se compare karta hai. Notes mein 'kya hua, kyun, agla kadam' likho.",
             headers=["Week starting", "Spend (Rs)", "Results", "Orders", "Revenue (Rs)", "Cost/result", "ROAS", "Spend change", "Orders change", "Notes / next step"],
             rows=[["2026-12-01", 21000, 240, 92, 168000, None, None, None, None, "Problem angle winner; 3 new hooks"],
                   ["2026-12-08", 25000, 268, 104, 190000, None, None, None, None, "Budget +20%; offer test next week"]],
             fill_rows=24, date_cols=["A"],
             formulas={"F": '=IFERROR(B{r}/C{r},"")', "G": '=IFERROR(E{r}/B{r},"")',
                       "H": '=IF(OR(ROW()=5,B{r}=""),"",IFERROR(B{r}/OFFSET(B{r},-1,0)-1,""))',
                       "I": '=IF(OR(ROW()=5,D{r}=""),"",IFERROR(D{r}/OFFSET(D{r},-1,0)-1,""))'},
             money_cols=["B", "E", "F"], money_fmt='#,##0', pct_cols=["H", "I"],
             widths=[13, 11, 9, 9, 13, 11, 8, 12, 12, 44]),
        dict(name="Summary", intro="Month summary (Weekly sheet se khud aata hai).",
             headers=["Metric", "Value"],
             rows=[["Total spend (Rs)", "=SUM(Weekly!B5:B30)"], ["Total results", "=SUM(Weekly!C5:C30)"], ["Total orders", "=SUM(Weekly!D5:D30)"],
                   ["Total revenue (Rs)", "=SUM(Weekly!E5:E30)"], ["Avg cost/result (Rs)", "=IFERROR(B5/B6,0)"], ["ROAS", "=IFERROR(B8/B5,0)"]],
             widths=[26, 16]),
    ])


def sprint(path, p, cfg):
    plan = ["Course Module 1–2 + account setup", "2FA, admins, payment check", "Pixel/CAPI ya WhatsApp labels", "Test events check", "Offer line + 5 angles",
            "Hook Bank se 15 hooks", "6 creatives banao", "Copy: 3 primary texts", "Break-even ROAS nikaalo", "Campaign 1 launch",
            "Day 1 — sirf numbers dekho", "Day 2 — numbers", "Day 3 — pehla review", "Weak ads band, 2 naye hooks", "WhatsApp scripts improve",
            "Weekly report #1", "Winner ke 3 variations", "Retargeting setup", "Budget +20%", "Naya angle test",
            "Carousel / catalog test", "Weekly report #2", "Scale review", "Offer test", "Creative refresh",
            "Weekly report #3", "Freelancer kit parho", "Proposal draft", "Case study likho (apne numbers)", "Agle 30 din ka plan"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Media Buyer Plan", [
        dict(name="Plan", intro="B5 mein start date daalo — baaki dates khud. Kaam ho jaye to Done = Yes.",
             headers=["Day", "Date", "Task", "Time (min)", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 60 if i % 5 else 30, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 13, 40, 10, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="meta-ads-mastery-course", name="Meta Ads Mastery Course", cat="course", fmt="pdf", price=2990, mrp=5990, badge="Start here",
         tagline="9 modules — setup se scaling aur client work tak.",
         desc="Roman Urdu + English course: aaj ka Meta delivery system, account setup, pixel/CAPI aur WhatsApp tracking, campaign structure, creatives, budget, numbers parhna, scaling aur freelancing.",
         outcomes=["Khud campaign bana aur test kar sako", "Numbers parh kar decision lo", "Clients ke liye kaam shuru karo"],
         includes=["9 modules + action steps", "Metrics table", "Scaling rules", "Honest expectations"], content=COURSE),
    dict(id=2, slug="campaign-blueprints", name="Campaign Blueprints", cat="setup", fmt="pdf", price=1490, mrp=2990, badge="Popular",
         tagline="WhatsApp, Sales, Leads, Retargeting aur Scaling — har setting ke saath.",
         desc="5 ready blueprints with settings tables, budgets, first-7-days plan, scaling table aur naming convention.",
         outcomes=["Sahi objective har dafa", "Saaf campaign structure", "7 din ka clear plan"],
         includes=["5 blueprints", "Settings tables", "Scaling table", "Naming convention"], content=BLUEPRINTS),
    dict(id=3, slug="pixel-capi-checklist", name="Pixel & CAPI Setup Checklist", cat="setup", fmt="pdf", price=1290, mrp=2490,
         tagline="Business Portfolio, Pixel, Conversions API, events aur WhatsApp tracking.",
         desc="Step-by-step checklist: portfolio setup, pixel install (Shopify/WordPress), domain verification, CAPI, event testing table, WhatsApp labels aur common masail.",
         outcomes=["Tracking jo sach batati hai", "Duplicate events khatam", "WhatsApp sales ka hisaab"],
         includes=["5-section checklist", "Events test table", "Troubleshooting table"], content=PIXEL),
    dict(id=4, slug="hook-bank", name="60-Hook Bank", cat="creative", fmt="pdf", price=1290, mrp=2490, badge="Bestseller",
         tagline="60 hooks Roman Urdu mein — problem, demo, offer, curiosity, comparison, trust.",
         desc="Pehle 2 second ke liye 60 hooks, 6 types mein, Pakistani market ke liye — policy-safe rules ke saath.",
         outcomes=["Blank page kabhi nahi", "Har body ke 3 hooks test", "Policy-safe wording"],
         includes=["60 hooks", "6 types", "Policy rules"], content=HOOKS),
    dict(id=5, slug="ad-copy-templates", name="Ad Copy Templates", cat="creative", fmt="docx", price=990, mrp=1990,
         tagline="Primary text, headlines, CTAs aur WhatsApp greeting — editable.",
         desc="5 primary-text formulas (Roman Urdu + English), headline list, CTA table, WhatsApp auto greeting aur quick replies.",
         outcomes=["Copy 10 minute mein", "WhatsApp replies tez", "Sahi CTA har goal ke liye"],
         includes=["5 copy formulas", "Headlines", "CTA table", "WhatsApp quick replies"], content=None),
    dict(id=6, slug="creative-testing-tracker", name="Creative Testing Tracker", cat="scale", fmt="xlsx", price=1490, mrp=2990, badge="Popular",
         tagline="CTR, CPM, cost/result, ROAS — aur har ad ka verdict.",
         desc="Ads Manager ke numbers daalo; CTR, CPM, cost per result, result→order rate aur ROAS calculate hota hai, aur verdict aata hai: KILL / WAIT / ITERATE / SCALE.",
         outcomes=["Minutes mein decision", "Kamzor hook vs kamzor offer pehchano", "Consistent kill rules"],
         includes=["80-ad log", "Auto metrics", "Verdict formula", "Totals"], content=testing_tracker),
    dict(id=7, slug="budget-roas-calculator", name="Budget & ROAS Calculator", cat="scale", fmt="xlsx", price=1290, mrp=2490,
         tagline="Break-even ROAS, max ad cost per order aur daily budget.",
         desc="COD returns ke saath break-even ROAS aur target ad cost per order, plus monthly order target se daily budget planner.",
         outcomes=["Pata ho kitna kharch karna hai", "Loss wale ads pehle din pakro", "Budget plan with reserve"],
         includes=["Break-even sheet", "Budget planner"], content=roas_calc),
    dict(id=8, slug="ai-ad-creative-prompts", name="AI Ad Creative Prompt Pack", cat="creative", fmt="pdf", price=1290, mrp=2490, badge="AI",
         tagline="25 prompts — research, copy, scripts, images aur testing.",
         desc="ChatGPT/Claude/Gemini aur image tools ke liye prompts: customer research, Roman Urdu copy, Reel scripts, product/lifestyle images, carousel plans aur data analysis.",
         outcomes=["Creatives 3× tez", "Zyada angles test", "AI ka honest use"],
         includes=["25 prompts in 5 stages", "Image prompt formulas", "AI rules"], content=AI_PROMPTS),
    dict(id=9, slug="client-report-template", name="Client Report Template", cat="scale", fmt="xlsx", price=1290, mrp=2490,
         tagline="Weekly report + monthly summary jo client samajh sake.",
         desc="Weekly sheet with cost per result, ROAS aur week-on-week change, plus auto monthly summary — freelancers aur agencies ke liye.",
         outcomes=["Professional reporting", "Client trust", "Renewals asaan"],
         includes=["Weekly sheet", "Auto change %", "Monthly summary"], content=client_report),
    dict(id=10, slug="freelancer-agency-kit", name="Freelancer & Agency Kit", cat="scale", fmt="docx", price=1990, mrp=3990,
         tagline="Packages, proposal, onboarding form, contract points.",
         desc="Meta Ads ko service ke tor par bechne ke liye: package table, editable proposal, client onboarding form, contract points aur monthly delivery checklist.",
         outcomes=["Pehla client pitch karo", "Saaf scope aur fee", "Agency jaisi delivery"],
         includes=["Package table", "Proposal template", "Onboarding form", "Contract points"], content=None),
    dict(id=11, slug="account-safety-policy-guide", name="Account Safety & Policy Guide", cat="course", fmt="pdf", price=990, mrp=1990, badge="Must-have",
         tagline="Restrictions se bachao, rejection ka hal, policy hot spots.",
         desc="Account safety checklist, policy hot spots table with fixes, ad rejection aur account restriction ke steps.",
         outcomes=["Kam rejections", "Account restriction se bachao", "Policy-safe ads"],
         includes=["Safety checklist", "Policy table", "Rejection & restriction playbook"], content=SAFETY),
    dict(id=12, slug="30-day-media-buyer-plan", name="30-Day Media Buyer Plan", cat="course", fmt="xlsx", price=990, mrp=1990,
         tagline="Roz ka kaam — setup se pehle case study tak.",
         desc="30 din ke tasks with time, auto dates aur progress — course ko schedule bana diya.",
         outcomes=["Jo shuru karo woh poora karo", "Pehla campaign 10 din mein", "Apni case study"],
         includes=["30 tasks", "Auto dates", "Progress total"], content=sprint),
]

_DOCX = {"ad-copy-templates": ("Ad Copy Templates", COPY), "freelancer-agency-kit": ("Freelancer & Agency Kit", FREELANCER)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Scalepoint Pro Pass", tagline="Course + 11 tools — campaigns, tracking, creatives, testing, reporting aur client kit.",
              price=7999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Pass: course + 11 tools [[Rs 7,999]]",
    kicker="Meta Ads course · Pakistan",
    h1=("Meta Ads,", "the right way."),
    lead="Campaign setup, tracking, creatives with AI, testing aur scaling — apne business ke liye ya [[clients]] ke liye. Ek course aur 11 tools.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["meta-ads-mastery-course", "creative-testing-tracker", "campaign-blueprints"],
    how_title="Seekho. Chalao. Scale karo.",
    steps=[("Course parho", "9 modules — har ek ke baad ek action step."),
           ("Campaign banao", "Blueprints, pixel checklist, hooks aur copy templates."),
           ("Numbers se faisla", "Tracker batata hai: kill, wait, iterate ya scale.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, setup, creatives, scale & clients — click karo aur andar dekho.",
    bundle_points=["Meta Ads Mastery Course", "All 11 tools (PDF, Excel, Word)", "Freelancer & Agency Kit", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Bilkul beginner hoon — chalega?", "Haan. Module 1 se shuru hota hai: account setup, objectives, sab kuch Roman Urdu mein."),
         ("Ads ka kitna budget chahiye?", "Test ke liye Rs 1,000–3,000/day kaafi hai. Calculator batata hai aapke product ke liye kitna sahi hai."),
         ("Kya result ya earning guarantee hai?", "Nahi. Ads mein loss bhi ho sakta hai — is liye course chhote tests, break-even math aur kill rules sikhata hai."),
         ("Freelancing ke liye bhi hai?", "Haan — Freelancer Kit (packages, proposal, onboarding) aur Client Report Template shamil hain."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Pro Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Pro Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Scalepoint ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="Meta Ads jo [[results]] laayein.", sub="Course + 11 tools: campaigns, tracking, creatives, testing, clients.",
         covers=["meta-ads-mastery-course", "campaign-blueprints", "creative-testing-tracker"]),
    dict(slug="boost-vs-ads", kind="compare", dark=False, head="Boost button vs [[Ads Manager]]", left="Boost post", right="Ads Manager",
         rows=[("Limited objectives", "Sahi objective (Sales, Messages, Leads)"), ("Ek post, ek ad", "3–6 creatives test"), ("Tracking kam", "Pixel + CAPI"), ("Andaza", "Data se faisla")]),
    dict(slug="metrics", kind="list", head="5 numbers jo [[roz]] dekhne hain", size=80,
         rows=[("CTR", "Creative kitna pull karta hai"), ("CPM", "Audience ki keemat"), ("Cost/result", "Asli kharcha"),
               ("Result → order", "WhatsApp/sales team"), ("ROAS", "Revenue ÷ spend")]),
    dict(slug="break-even", kind="quote", head="Break-even ROAS ka [[formula]]", size=96,
         quote="Break-even ROAS = price\n  ÷ (price − cost − courier\n     − expected RTO loss)", sub="Calculator ye sab [[khud]] karta hai.",
         covers=["budget-roas-calculator", "creative-testing-tracker"]),
    dict(slug="myth", kind="myth", dark=False, head="Meta Ads [[myth]]", myth="Detailed interests se hi sahi log milte hain", fact="Aaj creative hi targeting hai — broad audience + alag angles"),
    dict(slug="scale-rules", kind="list", head="Scale karne ke [[5 rules]]", size=80,
         rows=[("3 din wait", "Learning phase"), ("+20–30%", "Har 2–3 din budget"), ("Winner ke hooks", "3 naye versions"),
               ("Frequency 3+", "Naya angle"), ("Sab mehnga?", "Offer check karo")]),
    dict(slug="tools-fan", kind="covers", head="Har kaam ka [[tool]]", covers=["hook-bank", "ai-ad-creative-prompts", "pixel-capi-checklist"],
         sub="Hooks, AI prompts, tracking, blueprints."),
    dict(slug="freelance", kind="hero", tag="FREELANCERS", head="Meta Ads ko [[service]] banao.", sub="Packages, proposal, onboarding aur client reports.",
         covers=["freelancer-agency-kit", "client-report-template", "ad-copy-templates"]),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools, [[ek]] price", sub="Instant WhatsApp delivery"),
]
CAPTIONS = [
    "Boost button daba daba ke thak gaye? 😅\nScalepoint: Meta Ads course + 11 tools — campaigns, tracking, creatives, testing aur client work.\nWhatsApp 0314-7352474\n#metaads #facebookads #digitalmarketingpakistan",
    "Boost post aur Ads Manager mein bara farq hai — objective, testing aur tracking.\nAap abhi kya use karte ho? 👇\n#facebookmarketing #instagramads",
    "Roz sirf 5 numbers dekho: CTR, CPM, cost/result, result→order, ROAS. Save karo 📌\n#mediabuying #adsmanager",
    "Kitna ROAS chahiye taake loss na ho? Formula dekho — COD returns ke saath.\nCalculator Scalepoint toolkit mein hai.\n#roas #ecommercepakistan",
    "Myth: detailed interests se hi sahi customer milta hai.\nAaj Meta creative se audience dhoondta hai — broad + alag angles.\n#metaadstips",
    "Scale karne ke 5 rules — jaldi budget double karna sab se aam galti hai.\n#scaling #facebookadspakistan",
    "Hooks, AI prompts, pixel checklist, blueprints — har kaam ka tool ek jagah.\n#aitools #admarketing",
    "Freelancers: Meta Ads ek service hai jo har business ko chahiye.\nFreelancer Kit: packages, proposal, onboarding, reports.\n#freelancingpakistan #fiverr #upwork",
    "Pro Pass: course + 11 tools — Rs 7,999. WhatsApp delivery, Roman Urdu + English.\nWhatsApp 0314-7352474\n#scalepoint #metaads",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + LinkedIn. Post 1 launch day, phir roz ek. Har post ka 20–40 sec reel banao — Ads Manager screen recording "
                "ke saath (practical dikhao). Comments mein sawalon ka jawab do; har hafte ek live Q&A.")

ADS = [
    dict(slug="course", kind="product", product="meta-ads-mastery-course", tag="COURSE", head="Meta Ads, [[setup se scale]] tak", cta="Order now"),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools. [[Rs 7,999]]", sub="Campaigns · creatives · tracking · clients"),
    dict(slug="tracker", kind="product", product="creative-testing-tracker", dark=False, head="Kill, wait ya [[scale]]?", cta="Get tracker"),
    dict(slug="roas", kind="product", product="budget-roas-calculator", head="Loss se [[pehle]] pakro", cta="Get calculator"),
    dict(slug="no-boost", kind="hero", tag="STOP BOOSTING", head="Boost nahi — [[proper campaign]] chalao.", sub="Blueprints jo har setting batate hain.",
         covers=["campaign-blueprints", "pixel-capi-checklist", "meta-ads-mastery-course"]),
    dict(slug="hooks", kind="product", product="hook-bank", head="60 hooks. [[Rs 1,290]].", cta="Get hooks"),
    dict(slug="why-ads-fail", kind="list", head="Ads [[fail]] kyun hote hain?", size=84,
         rows=[("Galat objective", "Campaign blueprints"), ("Kamzor creative", "Hook bank + AI prompts"), ("Andaze se faisle", "Testing tracker")],
         covers=["campaign-blueprints", "hook-bank", "creative-testing-tracker"]),
    dict(slug="freelance", kind="product", product="freelancer-agency-kit", dark=False, head="Clients ke liye [[Meta Ads]]", cta="Get the kit"),
    dict(slug="safety", kind="product", product="account-safety-policy-guide", head="Account [[restricted]]? Pehle se bachao", cta="Get guide"),
]
AD_COPY = [
    ("Meta Ads seekho — setup, tracking, campaigns, creatives, testing, scaling aur client work. 9 modules, Roman Urdu + English. Rs 2,990.", "Meta Ads Mastery Course", "Send WhatsApp message"),
    ("Course + 11 tools: blueprints, pixel checklist, 60 hooks, AI prompts, testing tracker, ROAS calculator, freelancer kit. Rs 7,999.", "Scalepoint Pro Pass", "Send WhatsApp message"),
    ("Ads Manager ke numbers daalo — CTR, CPM, cost/result, ROAS aur har ad ka verdict.", "Creative Testing Tracker", "Send WhatsApp message"),
    ("COD returns ke saath break-even ROAS aur max ad cost per order — pehle din se loss pakro.", "Budget & ROAS Calculator", "Send WhatsApp message"),
    ("Boost button se aage barho. WhatsApp, Sales, Leads, Retargeting — har setting ke saath blueprints.", "Stop boosting, start campaigns", "Learn more"),
    ("Pehle 2 second ke liye 60 hooks, Roman Urdu mein, Pakistani market ke liye.", "60-Hook Bank — Rs 1,290", "Send WhatsApp message"),
    ("Ads 3 wajah se fail hote hain: galat objective, kamzor creative, andaze se faisle. Teeno ka fix.", "Fix your ads", "Learn more"),
    ("Meta Ads ko service banao: packages, proposal, onboarding form, client reports.", "Freelancer & Agency Kit", "Send WhatsApp message"),
    ("Account restriction aur ad rejection se bachne ka checklist + hal.", "Account Safety & Policy Guide", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 20–45, Advantage+ audience. Rs 1,500–3,000/day; start with ads 01, 02, 05, 07. "
           "Turn off ads with CTR < 0.8% after ~Rs 1,500. No income claims — copy promises skills and tools, not earnings. Practise what the course teaches: log these ads in the tracker.")

RESEARCH_SUMMARY = ("**Why this niche:** Meta Ads is one of the most-taught paid skills in Pakistan — institutes (PNY, IDT, IIDE Karachi), DigiSkills and NAVTTC digital marketing, "
                    "Airschool, and many Urdu/Hindi Udemy courses. Meta reaches roughly 53M Facebook and 22M Instagram users in Pakistan (late 2025, per IDT Pakistan citing Meta tools). "
                    "Scalepoint sells the practical toolkit — blueprints, trackers, calculators, client kit — that most courses don't include.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Pro Pass), quick replies (from the Ad Copy Templates), labels.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Socials** — Instagram, Facebook, TikTok, LinkedIn: logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 05, 07 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day — and log them in the Creative Testing Tracker.
6. **Proof** — screen-record yourself setting up a campaign with the blueprints; real demos beat claims."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no conflicting 'Scalepoint' brand in Pakistan (3 Dec 2026); do a trademark check.\n"
              "- Domain scalepoint.pk and handles not purchased.\n"
              "- Meta changes setting names and policies often — the files tell buyers to check the current interface/policy.\n"
              "- Benchmarks (CTR 0.8%, budgets) are starting points, not promises.")
