"""Setup 11 — Sellerpath (Pakistan): Amazon Virtual Assistant course with AI (Roman Urdu + English). Concept: ui-mockup."""
import filegen

BRAND = dict(
    name="Sellerpath", wordmark="sellerpath", domain="sellerpath.pk", market="local", concept="ui-mockup",
    tagline="Amazon VA banein — AI ke saath, step by step",
    promise="An Amazon Virtual Assistant course and toolkit for Pakistan: product research, AI listings, PPC basics, account health, client reporting, proposals and a 45-day plan.",
    name_story="'Seller' (Amazon sellers, your clients) + 'path' (a clear route into the work).",
    primary="#16A34A", accent="#F97316", highlight="#FDE047", ink="#0B1220", paper="#F4F6F8", soft="#DCFCE7",
    display_font="DM Sans", whatsapp="923147352474", handle="@sellerpath.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="Amazon VA banein, [[AI ke saath]]",
    banner_sub="Course + 11 tools · research · listings · PPC · reports · clients",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "research": "Research & Listings", "ads": "PPC & Reports", "clients": "Clients & Career"}
CAT_STYLE = {"course": ("#0B1220", "#FFFFFF", "#FDE047"), "research": ("#DCFCE7", "#0B1220", "#16A34A"),
             "ads": ("#16A34A", "#FFFFFF", "#FDE047"), "clients": ("#FFF1E6", "#0B1220", "#F97316")}

COURSE = """
# Course ka naqsha
10 modules, har module ke end par **action step**. Goal: Amazon seller ke liye kaam karne wala professional VA banna — research, listings, PPC basics, account health aur reporting — aur pehle clients tak pahunchna.

> Aapko chahiye: laptop, achha internet, ChatGPT/Claude/Gemini (free bhi chalega), aur roz 2–3 ghante. Amazon seller account **zaroori nahi** — VA client ke account mein **user permissions** se kaam karta hai.

## Module 1 — Amazon marketplace kaise chalta hai
- Buyer search → listing → Buy Box → order → fulfilment (FBA ya FBM).
- Seller ke business models: **Private Label (PL)**, **Wholesale**, **Online Arbitrage (OA)**, Dropshipping (Amazon policy strict — dhyan se).
- Fees ka basic: referral fee (category ke hisaab se, aksar ~15%), FBA fulfilment fee, storage fee. **Current fees hamesha Amazon ke official fee pages se check karo.**

**Action:** 3 products choose karo aur unki listing ke parts note karo: title, images, bullets, A+ content, reviews, price.

## Module 2 — VA ka kaam kya hota hai
| Role | Kaam | Skill |
|---|---|---|
| Product Research VA | Products dhoondhna, demand/competition check | Research + spreadsheets |
| Listing VA | Title, bullets, description, keywords, images brief | Writing + AI |
| PPC VA | Campaigns banana/monitor, bids, negatives | Numbers |
| Account Health / Customer Service VA | Cases, messages, performance alerts | Communication |
| Wholesale/OA Sourcing VA | Suppliers/leads, profit check | Research |
| Reporting VA | Weekly sales/ad reports | Excel |

**Action:** 1 main role choose karo (beginners ke liye: Listing ya Research VA).

## Module 3 — Product research (AI + spreadsheets)
- Demand: search results, best seller rank (BSR) trend, seasonal check.
- Competition: top 10 listings ke reviews, ratings, listing quality.
- Profit: **FBA Profit Calculator** — fees, cost, shipping, PPC ke baad margin.
- AI se: review analysis (customers kya shikayat karte hain), product improvement ideas.
- **Product Research Scorecard** se har product ka score.

**Action:** 10 products research karke scorecard bharo.

## Module 4 — Listings with AI
- Title formula: Brand + main keyword + key feature + size/qty (category style guide follow karo).
- 5 bullets: benefit pehle, feature baad. Backend search terms. Description/A+ outline.
- **AI Listing Prompt Pack** + **Listing Optimization Templates**.
- **Compliance:** medical/false claims nahi, competitor brand names nahi, "best/#1" jaise unsupported claims nahi.

**Action:** 2 sample listings rewrite karo (before/after) — yehi portfolio banega.

## Module 5 — PPC basics
- Campaign types: Sponsored Products (auto/manual), Sponsored Brands, Sponsored Display.
- Metrics: impressions, clicks, CTR, CPC, spend, sales, **ACoS = spend ÷ sales**, TACoS.
- Structure: auto (discovery) → manual exact/phrase (winners) → negatives.
- **PPC Starter Kit:** target ACoS aur har keyword ka verdict (scale / optimise / pause).

## Module 6 — Account health aur customer service
- Performance: order defect rate, late shipment, cancellations, policy compliance.
- Buyer messages: polite, fast, Amazon ke rules ke andar.
- **Amazon Policy & Account Health Guide** — kya bilkul nahi karna.

## Module 7 — Daily SOPs
**VA Daily SOP Checklists:** inventory check, ads check, messages, reviews monitor, case log, weekly report. Client ko predictable kaam chahiye.

## Module 8 — Reporting
**Client Weekly Report** template: sales, units, sessions, conversion, ad spend, ACoS, TACoS — week-on-week change. Report = trust = retainer.

## Module 9 — Portfolio aur clients
- **VA Portfolio & Profile Kit:** Upwork/LinkedIn profile, 3 samples (listing rewrite, research report, PPC audit sample — sab fictional products par).
- **Client Proposal & Outreach Templates:** Upwork proposals, LinkedIn messages, discovery call script.
- Pakistani VAs aksar hourly ($4–10) ya monthly retainer par kaam karte hain — market ke hisaab se khud rate set karo; hum kisi rate ki guarantee nahi dete.

## Module 10 — 45 din ka plan
**45-Day VA Plan** — har 1–2 din ek milestone.

---
# Honest baat
- Pehla client aane mein waqt lag sakta hai. Portfolio + consistent proposals se chances barhte hain.
- Hum earning ki guarantee nahi dete.
- Client ka account aur data amanat hai — sirf user permissions, kabhi password share nahi.
"""

PROMPTS = """
# AI Listing Prompt Pack — 40 prompts
[Brackets] badlo. AI ka output **hamesha check** karo: facts, claims aur Amazon ke category style guide ke mutabiq.

## Research (10)
1. "Ye 20 customer reviews parho (1–3 star). Top 5 complaints aur har ek ka product improvement idea table mein do: [paste]."
2. "Same, 4–5 star reviews se: customers ko sab se zyada kya pasand hai? 5 points: [paste]."
3. "[Product] ke liye 30 search keywords do — main, long-tail, use-case, audience. Table: keyword, intent."
4. "In 5 competitor titles ka comparison karo: keywords, length, clarity, missing info: [paste]."
5. "[Product] ke buyers ke 5 personas: kaun, kyun khareedta hai, kya darr hai."
6. "Ye product idea seasonal hai ya year-round? Wajah aur risks: [product]."
7. "[Product] ke liye 10 bundle/variation ideas jo differentiate karein."
8. "Is product ke liye compliance risks batao (claims, safety, restricted categories) — sirf general guidance: [product]."
9. "Ye supplier message professional English mein likho — MOQ, price, sample, lead time poochna: [details]."
10. "In research notes ko client ke liye 1-page summary mein badlo: [notes]."

## Listing (16)
11. "Title likho (200 characters se kam, category guide ke mutabiq): Brand + main keyword + 2 features + size/qty: [details]."
12. "3 title options do — har ek mein main keyword shuru ke 80 characters mein."
13. "5 bullet points: CAPS mein short benefit heading, phir feature/proof. Koi medical/unsupported claim nahi: [details]."
14. "Description likho (simple HTML nahi, plain text), 150–200 words: [details]."
15. "Backend search terms banao: listing mein jo words nahi hain, repeat nahi, competitor brands nahi, 250 bytes se kam."
16. "A+ content outline: 5 modules — headline, text, image idea."
17. "Main image aur 6 secondary images ka brief designer ke liye: [product]."
18. "Infographic image ke liye 4 short callouts (3–5 words)."
19. "Ye listing check karo: keywords, readability, missing info, risky claims: [paste]."
20. "Is listing ko [German/Spanish] marketplace ke liye translate aur localize karo; translator se check karwana note karo."
21. "Variation listing (size/colour) ke liye titles consistent banao: [variations]."
22. "Customer ke common sawalon ke 8 Q&A drafts: [product]."
23. "Is listing ko mobile par parhne ke liye chhota karo — pehle 3 bullets sab se important."
24. "Ye title Amazon ke prohibited words ke liye check karo (best, #1, free shipping, etc.): [title]."
25. "Before/after listing comparison table banao portfolio ke liye: [before] [after]."
26. "Brand story section ke liye 120 words: [brand info]."

## PPC & reports (8)
27. "Is search term report se: winners (sales, low ACoS), wasters (clicks, no sales), negative keyword candidates: [paste]."
28. "Is product ke liye manual campaign structure: exact, phrase, broad, product targeting — starting bids ke assumptions ke saath."
29. "Target ACoS [x]% hai. In keywords ke liye bid change suggest karo: [data]."
30. "Weekly report summary likho client ke liye: kya hua, kyun, next week kya karenge: [numbers]."
31. "TACoS barh raha hai — 5 possible wajahein aur kya check karein."
32. "Ye campaign names consistent naming convention mein badlo: [names]."
33. "Sponsored Brands headline ke 5 options (guidelines ke andar)."
34. "Is data se 3 insights aur 3 actions nikaalo: [paste]."

## Client communication (6)
35. "Upwork proposal: is job post ke specific masle se shuru karo, plan, sample, ek sawal: [paste job]."
36. "Discovery call ke 10 sawal Amazon seller client ke liye."
37. "Client ko polite message: account access user permissions se chahiye, password nahi."
38. "Weekly update message: done, in progress, blockers."
39. "Scope ke bahar kaam ke liye extra quote ka message."
40. "Monthly retainer proposal: tasks, hours, reporting, price: [details]."
"""

POLICY = """
# Amazon Policy & Account Health Guide (for VAs)
Ye general guidance hai — Amazon ki policies badalti hain. **Seller Central ke official Program Policies aur Help pages hamesha check karo.** Shak ho to client ko batao aur kaam rok do.

## Kabhi nahi
[ ] Fake ya paid reviews, review swaps, "free product for review" deals
[ ] Buyers ko positive review ke badle discount/refund offer
[ ] Ek seller ke multiple accounts (bina Amazon approval)
[ ] Client ka password ya 2FA code maangna/share karna — **sirf user permissions**
[ ] Competitor listings par jhooti complaints ya galat edits
[ ] Listing mein medical/disease claims, false "eco/organic/FDA approved" claims
[ ] Brand names jo aapke paas nahi (keywords ya titles mein)
[ ] Buyers ko off-Amazon contact/marketing messages

## Account health basics
| Metric | Kya hai | VA ka kaam |
|---|---|---|
| Order Defect Rate | Negative feedback, A-to-z claims, chargebacks | Messages jaldi aur achhe se handle |
| Late shipment / cancellation | FBM orders | Daily orders check |
| Policy compliance | Warnings, IP complaints, listing violations | Daily check, client ko fori report |
| Inventory | Stockouts, stranded/excess | Weekly report |

## Case log
Har support case: date, case ID, masla, status, next follow-up — **Client Weekly Report** ki "Cases" sheet ya alag log mein.

## Data & access
[ ] Har client ke liye alag browser profile
[ ] Strong passwords, password manager, apne accounts par 2FA
[ ] Client ka data kisi aur client ya public AI tool mein bina ijazat nahi
[ ] Kaam khatam → access hatwane ka reminder
"""

PORTFOLIO = """
# VA Portfolio & Profile Kit

## Profile title (Upwork/LinkedIn)
- "Amazon Listing VA | AI-assisted titles, bullets & keywords"
- "Amazon Product Research & PPC Assistant"
- "Amazon Account Management VA | Reports, cases, inventory"

## Overview template
"Amazon sellers ke liye [role]. I help you [result: e.g. clearer listings that match buyer search] with [process].
What I do: [3 services]. Tools: [tools]. Samples: [link].
Let's start with a small task so you can see the quality."

## 3 portfolio samples (fictional products only)
| Sample | Kya dikhata hai | Format |
|---|---|---|
| Listing rewrite | Before/after title, bullets, keywords | PDF / Google Doc |
| Product research report | 10 products, scorecard, top 3 picks | Google Sheet + 1-page PDF |
| PPC audit sample | Example search-term data → winners, wasters, negatives | Sheet + summary |
Clearly mark: "Sample on a fictional product". Kabhi kisi real brand ki listing ko "client work" mat kaho.

## Rate setting
- Beginner: hourly ya per-task (e.g. per listing) — market check karo.
- 2–3 reviews ke baad: monthly retainer (tasks + hours + weekly report).
- Rates khud research karo — hum koi earning promise nahi karte.

## Checklist
[ ] Profile photo professional, title niche-specific
[ ] 3 samples uploaded
[ ] Skills/tags: Amazon Seller Central, listing optimization, keyword research, PPC
[ ] Availability aur time zone clear
"""


def scorecard(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Product Research Scorecard", [
        dict(name="Products", intro="Har product ko 1–5 score do. Weighted score aur verdict khud aata hai. Example rows fictional hain. Weights Settings sheet mein.",
             headers=["Product idea", "Category", "Demand (1-5)", "Competition low (1-5)", "Margin (1-5)", "Review gaps (1-5)", "Simple to ship (1-5)", "Weighted score", "Verdict", "Notes"],
             rows=[["Silicone kitchen utensil set", "Home & Kitchen", 4, 2, 3, 4, 4, None, None, "Complaints: melting handles"],
                   ["Dog grooming glove", "Pet Supplies", 4, 3, 4, 3, 5, None, None, ""],
                   ["Desk cable organiser", "Office", 3, 3, 3, 3, 5, None, None, ""]],
             fill_rows=47, widths=[30, 16, 11, 14, 11, 13, 14, 13, 12, 30],
             formulas={"H": '=IF(A{r}="","",ROUND((C{r}*Settings!$B$5+D{r}*Settings!$B$6+E{r}*Settings!$B$7+F{r}*Settings!$B$8+G{r}*Settings!$B$9)/SUM(Settings!$B$5:$B$9),2))',
                       "I": '=IF(H{r}="","",IF(H{r}>=3.8,"SHORTLIST",IF(H{r}>=3,"MAYBE","SKIP")))'},
             dropdowns={c: ["1", "2", "3", "4", "5"] for c in "CDEFG"},
             highlight_rules={"I": ("equal", '"SHORTLIST"', "DCFCE7")}),
        dict(name="Settings", intro="Har factor ka weight (zyada = zyada important).", headers=["Factor", "Weight"],
             rows=[["Demand", 3], ["Competition low", 2], ["Margin", 3], ["Review gaps", 1], ["Simple to ship", 1]], widths=[22, 10]),
    ])


def profit(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "FBA Profit Calculator", [
        dict(name="Calculator", intro="USD mein. Referral % aur FBA fee apne category/size ke current Amazon rates se daalo — yahan example values hain.",
             headers=["Product", "Sale price", "Referral %", "FBA fee", "Product cost", "Shipping to Amazon / unit", "PPC per unit", "Other / unit",
                      "Profit / unit", "Margin %", "ROI %", "Break-even ACoS"],
             rows=[["Example A", 24.99, 0.15, 5.40, 4.20, 1.10, 2.50, 0.30, None, None, None, None],
                   ["Example B", 18.99, 0.15, 4.75, 3.10, 0.90, 2.00, 0.20, None, None, None, None]],
             fill_rows=28, widths=[22, 10, 10, 9, 11, 14, 11, 10, 11, 9, 9, 13],
             formulas={"I": '=IF(A{r}="","",ROUND(B{r}-B{r}*C{r}-D{r}-E{r}-F{r}-G{r}-H{r},2))', "J": '=IFERROR(I{r}/B{r},"")',
                       "K": '=IFERROR(I{r}/(E{r}+F{r}),"")', "L": '=IFERROR((B{r}-B{r}*C{r}-D{r}-E{r}-F{r}-H{r})/B{r},"")'},
             pct_cols=["C", "J", "K", "L"], money_cols=["B", "D", "E", "F", "G", "H", "I"], money_fmt='"$"#,##0.00',
             highlight_rules={"I": ("lessThan", "0", "F8D7DA")}),
    ])


def ppc(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "PPC Starter Kit", [
        dict(name="Keywords", intro="Search term / keyword report ka data paste karo. Target ACoS Settings mein. Verdict: SCALE, OPTIMISE, PAUSE, WAIT. Example rows fictional.",
             headers=["Campaign", "Keyword / target", "Match", "Impressions", "Clicks", "Spend", "Orders", "Sales", "CTR", "CPC", "ACoS", "Conv. rate", "Verdict"],
             rows=[["SP - Manual Exact", "silicone utensil set", "Exact", 8200, 96, 71.04, 9, 224.91, None, None, None, None, None],
                   ["SP - Auto", "kitchen tools gift", "Auto", 5100, 41, 38.95, 0, 0, None, None, None, None, None],
                   ["SP - Manual Phrase", "cooking utensils", "Phrase", 12400, 120, 102.00, 5, 124.95, None, None, None, None, None]],
             fill_rows=97, widths=[20, 26, 9, 12, 9, 10, 9, 10, 8, 8, 9, 10, 11],
             formulas={"I": '=IFERROR(E{r}/D{r},"")', "J": '=IFERROR(ROUND(F{r}/E{r},2),"")', "K": '=IFERROR(F{r}/H{r},"")', "L": '=IFERROR(G{r}/E{r},"")',
                       "M": '=IF(A{r}="","",IF(AND(G{r}=0,E{r}>=Settings!$B$6),"PAUSE",IF(E{r}<Settings!$B$6,"WAIT",IF(K{r}<=Settings!$B$5,"SCALE","OPTIMISE"))))'},
             pct_cols=["I", "K", "L"], money_cols=["F", "H", "J"], money_fmt='"$"#,##0.00',
             dropdowns={"C": ["Exact", "Phrase", "Broad", "Auto", "Product"]},
             highlight_rules={"M": ("equal", '"PAUSE"', "F8D7DA")}),
        dict(name="Settings", intro="Target ACoS (break-even ACoS se kam rakho) aur kitne clicks ke baad faisla karna hai.", headers=["Setting", "Value"],
             rows=[["Target ACoS", 0.3], ["Min clicks before decision", 20]], widths=[28, 10], pct_cols=["B"]),
        dict(name="Structure", intro="Starter campaign structure (example).", headers=["Campaign", "Type", "Purpose", "Starting budget idea"],
             rows=[["SP - Auto", "Sponsored Products auto", "Discover search terms", "Small, fixed"],
                   ["SP - Manual Exact", "Exact match", "Scale proven terms", "Largest share"],
                   ["SP - Manual Phrase", "Phrase match", "Find variations", "Medium"],
                   ["SP - Product Targeting", "ASIN/category targets", "Competitor pages", "Small"],
                   ["Negatives", "Negative exact/phrase", "Stop wasted spend", "—"]], widths=[24, 24, 26, 20]),
    ])


def report(path, p, cfg):
    weeks = [f"Week {i}" for i in range(1, 13)]
    filegen.xlsx(path, cfg.BRAND, "Client Weekly Report", [
        dict(name="Weekly", intro="Har hafte ki ek row (client ke Business Reports aur Ads console se). ACoS, TACoS, conversion aur week-on-week change khud. Example numbers fictional.",
             headers=["Week", "Sales", "Units", "Sessions", "Ad spend", "Ad sales", "Conversion", "ACoS", "TACoS", "Sales vs last week", "Notes"],
             rows=[["Week 1", 3120, 142, 2980, 610, 1540, None, None, None, None, "Launched exact campaign"],
                   ["Week 2", 3390, 155, 3105, 640, 1690, None, None, None, None, "Added negatives"]] + [[w, None, None, None, None, None, None, None, None, None, ""] for w in weeks[2:]],
             widths=[10, 11, 8, 10, 10, 10, 11, 8, 8, 16, 32],
             formulas={"G": '=IFERROR(C{r}/D{r},"")', "H": '=IFERROR(E{r}/F{r},"")', "I": '=IFERROR(E{r}/B{r},"")',
                       "J": '=IF(OR(ROW()=5,B{r}="",OFFSET(B{r},-1,0)=""),"",B{r}/OFFSET(B{r},-1,0)-1)'},
             pct_cols=["G", "H", "I", "J"], money_cols=["B", "E", "F"], money_fmt='"$"#,##0'),
        dict(name="Cases", intro="Seller Support case log.", headers=["Date", "Case ID", "Issue", "Status", "Next follow-up"],
             rows=[["2026-12-01", "EXAMPLE-001", "Listing suppressed — missing attribute", "Resolved", ""]], fill_rows=39, date_cols=["A", "E"],
             dropdowns={"D": ["Open", "Waiting on Amazon", "Resolved"]}, widths=[12, 16, 40, 18, 14]),
    ])


def plan45(path, p, cfg):
    plan = ["Module 1: marketplace + fees", "Module 2: role choose", "3 listings analyse", "Module 3: research method", "10 products scorecard",
            "Profit calculator practice", "Module 4: listing formula", "Sample listing 1 (before/after)", "Sample listing 2", "Compliance check",
            "Module 5: PPC basics", "PPC kit with example data", "PPC audit sample", "Module 6: account health", "Module 7: SOPs",
            "Module 8: report template", "Research report sample", "Portfolio PDF ready", "Upwork profile", "LinkedIn profile",
            "10 proposals", "10 LinkedIn messages", "10 proposals", "Discovery call practice", "Weekly review + next 45 days"]
    filegen.xlsx(path, cfg.BRAND, "45-Day VA Plan", [
        dict(name="Plan", intro="25 milestones. B5 mein start date daalo — baaki dates khud. Done = Yes.",
             headers=["#", "Target date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+{2 if i % 3 else 1}", t, 2 if i % 3 else 3, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[5, 13, 38, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/25,"0%")&" done"'}),
    ])


LISTING_T = """
# Listing Optimization Templates
Amazon ke **category style guide** hamesha follow karo — character limits category ke hisaab se badalte hain.

## Title formula
[Brand] + [Main keyword] + [Key feature 1] + [Key feature 2] + [Size / Qty / Colour]
Example (fictional): "Kitchora Silicone Cooking Utensil Set – 12 Piece, Heat Resistant to 230°C, BPA-Free, Grey"

## Bullet template (5)
1. **[BENEFIT IN CAPS]** – [feature that proves it] + [detail].
2. **[MATERIAL / QUALITY]** – ...
3. **[USE CASES]** – ...
4. **[SIZE / WHAT'S IN THE BOX]** – ...
5. **[CARE / GUARANTEE (only if the client really offers it)]** – ...

## Backend search terms
- Words not already in the listing, no repeats, no competitor brands, no punctuation needed, within the byte limit.

## A+ content outline
| Module | Headline | Text | Image idea |
|---|---|---|---|
| 1 | Brand promise | | Lifestyle hero |
| 2 | Top 3 features | | Icons |
| 3 | Comparison chart (own products only) | | Chart |
| 4 | How to use | | Steps |
| 5 | What's in the box | | Flat lay |

## Image brief
| # | Image | Notes |
|---|---|---|
| 1 | Main | Pure white background, product fills ~85% |
| 2 | Infographic | 3–4 short callouts |
| 3 | Lifestyle | Real use |
| 4 | Size / dimensions | |
| 5 | Details / materials | |
| 6 | What's in the box | |
| 7 | Comparison or how-to | |

## Compliance checklist
[ ] No medical/disease claims
[ ] No "best seller", "#1", "free shipping", "sale" in title
[ ] No competitor brand names
[ ] Claims (BPA-free, organic…) only if the client has proof
[ ] Correct category and attributes filled
"""

SOP_T = """
# VA Daily SOP Checklists

## Daily (30–60 min per client)
[ ] Orders & messages: reply to buyer messages within 24 hours
[ ] Account health dashboard: new warnings? → report to client immediately
[ ] Ads: spend pacing, campaigns out of budget, sudden ACoS jumps
[ ] Inventory: days of cover, stockout risk, stranded inventory
[ ] Listings: suppressed or changed listings, Buy Box status
[ ] Case log updated

## Weekly
[ ] Search term report → negatives and new exact keywords
[ ] Bid changes based on target ACoS (PPC Starter Kit)
[ ] Reviews: new low ratings → summarise complaints for client
[ ] Weekly report sent (Client Weekly Report)
[ ] Competitor check: price, new listings

## Monthly
[ ] Listing refresh ideas (keywords, images, A+)
[ ] Inventory reorder plan with client
[ ] Report: month summary + next month plan

## Handover note template
"Today: [done]. Watching: [issues]. Need from you: [approvals/info]. Next: [plan]."
"""

PROPOSAL_T = """
# Client Proposal & Outreach Templates

## Upwork proposal (120–150 words)
"Hi [Name], you need [their task] for your [product/category] listings — I can help.
Plan: 1) [step], 2) [step], 3) [step].
Sample (fictional product): [link].
Quick question: [smart question about their goal].
Happy to start with a small paid task so you can review the quality."

## Listing job
"Hi [Name], I read your listing for [product]. The title misses [keyword/feature] and bullets 2–3 repeat the same point. I'd rewrite the title, bullets and backend terms within the category style guide. Sample: [link]. Which marketplace is your priority?"

## Research job
"Hi [Name], I'll research [N] products in [category] using demand, competition, review gaps and a profit check, and send a shortlist with a 1-page summary. Example scorecard: [link]."

## PPC job
"Hi [Name], I'll review your search term report, find wasted spend and winning terms, and suggest bid and negative changes toward your target ACoS. Can you share last 30 days' data (or user access to Advertising)?"

## LinkedIn message
"Hi [Name], saw you sell [category] on Amazon. I'm an Amazon VA focused on [role]. I made a quick note on your [product] listing — happy to share it, no strings attached."

## Discovery call (10 questions)
1. Which marketplaces and how many ASINs?
2. Biggest problem right now?
3. Who does this work today?
4. Tools used?
5. Access: user permissions available?
6. Reporting you'd like?
7. Hours/week and time-zone overlap?
8. How do you measure success?
9. Budget/payment method (via platform)?
10. Start date?

## Access message
"To keep your account safe, please add me as a user with only the permissions I need (Seller Central → User Permissions). I never need your password or 2FA codes."
"""

PRODUCTS = [
    dict(id=1, slug="amazon-va-course", name="Amazon VA Course", cat="course", fmt="pdf", price=2990, mrp=5990, badge="Start here",
         tagline="10 modules — marketplace se pehle clients tak.",
         desc="Roman Urdu + English course: Amazon kaise chalta hai, VA roles, product research, AI listings, PPC basics, account health, SOPs, reporting, portfolio aur clients.",
         outcomes=["Clear VA role", "Portfolio samples", "Client-ready skills"],
         includes=["10 modules + action steps", "VA roles table", "Compliance rules", "Honest expectations"], content=COURSE),
    dict(id=2, slug="product-research-scorecard", sheet=[["Product idea", "Demand", "Comp.", "Margin", "Score"], ["Utensil set", "4", "2", "3", "3.20"], ["Grooming glove", "4", "3", "4", "3.80"], ["Cable organiser", "3", "3", "3", "3.20"], ["Bamboo tray", "3", "4", "2", "2.90"], ["Verdict", "", "", "", "SHORTLIST"]], sheet_hl=(2, 4), fx='=ROUND((C*3+D*2+E*3+F+G)/10,2)', name="Product Research Scorecard", cat="research", fmt="xlsx", price=1290, mrp=2490, badge="Popular",
         tagline="Demand, competition, margin — weighted score aur verdict.",
         desc="Har product idea ko 5 factors par score karo; weights badlo; SHORTLIST / MAYBE / SKIP khud aata hai.",
         outcomes=["Fast shortlists", "Client-ready research", "Clear reasoning"],
         includes=["50-row scorecard", "Editable weights", "Auto verdict"], content=scorecard),
    dict(id=3, slug="fba-profit-calculator", sheet=[["Product", "Price", "Fees", "Cost", "Profit"], ["Example A", "24.99", "9.15", "5.30", "7.74"], ["Example B", "18.99", "7.60", "4.00", "5.19"], ["Example C", "32.00", "11.20", "9.10", "8.20"], ["Example D", "14.99", "6.85", "4.90", "0.74"], ["Margin A", "", "", "", "31%"]], sheet_hl=(1, 4), fx='=B2-B2*C2-D2-E2-F2-G2-H2', name="FBA Profit Calculator", cat="research", fmt="xlsx", price=990, mrp=1990,
         tagline="Fees, cost, shipping aur PPC ke baad asli profit.",
         desc="Profit per unit, margin, ROI aur break-even ACoS — editable referral % aur FBA fees ke saath.",
         outcomes=["Loss products pakro", "Break-even ACoS", "Client ko clear numbers"],
         includes=["30-row calculator", "Margin, ROI, break-even ACoS", "Loss highlight"], content=profit),
    dict(id=4, slug="ai-listing-prompt-pack", name="AI Listing Prompt Pack", cat="research", fmt="pdf", price=1290, mrp=2490, badge="AI",
         tagline="40 prompts — research, listings, PPC aur client messages.",
         desc="Review analysis, keywords, titles, bullets, backend terms, A+ outlines, image briefs, PPC insights aur client communication ke prompts.",
         outcomes=["Listings 3× tez", "Behtar research", "Professional reports"],
         includes=["40 prompts", "4 sections", "Compliance checks"], content=PROMPTS),
    dict(id=5, slug="listing-optimization-templates", name="Listing Optimization Templates", cat="research", fmt="docx", price=990, mrp=1990,
         tagline="Title formula, bullets, backend, A+ outline, image brief.",
         desc="Editable templates for every part of a listing plus a compliance checklist.",
         outcomes=["Consistent listings", "Compliance-safe", "Fast delivery"],
         includes=["Title formula", "Bullet template", "A+ outline", "Image brief", "Compliance checklist"], content=None),
    dict(id=6, slug="ppc-starter-kit", sheet=[["Keyword", "Clicks", "Orders", "ACoS", "Verdict"], ["utensil set", "96", "9", "31.6%", "OPTIMISE"], ["kitchen gift", "41", "0", "—", "PAUSE"], ["silicone spatula", "64", "7", "22.1%", "SCALE"], ["cooking tools", "12", "1", "40.2%", "WAIT"], ["Target ACoS", "", "", "30%", ""]], sheet_hl=(3, 4), fx='=IF(K2<=Target,"SCALE","OPTIMISE")', name="PPC Starter Kit", cat="ads", fmt="xlsx", price=1490, mrp=2990,
         tagline="CTR, CPC, ACoS aur har keyword ka verdict.",
         desc="Keyword/search term tracker with SCALE / OPTIMISE / PAUSE / WAIT verdicts against your target ACoS, plus a starter campaign structure.",
         outcomes=["Wasted spend pakro", "Winners scale karo", "Client ko clear actions"],
         includes=["100-row tracker", "Auto verdict", "Campaign structure"], content=ppc),
    dict(id=7, slug="client-weekly-report", sheet=[["Week", "Sales", "Conv.", "ACoS", "TACoS"], ["Week 1", "3,120", "4.8%", "39.6%", "19.6%"], ["Week 2", "3,390", "5.0%", "37.9%", "18.9%"], ["Week 3", "", "", "", ""], ["Week 4", "", "", "", ""], ["Change", "+8.7%", "", "", ""]], sheet_hl=(5, 1), fx='=B6/B5-1', name="Client Weekly Report", cat="ads", fmt="xlsx", price=990, mrp=1990,
         tagline="Sales, conversion, ACoS, TACoS aur week-on-week change.",
         desc="12-week report with auto conversion, ACoS, TACoS and week-on-week sales change, plus a Seller Support case log.",
         outcomes=["Professional reporting", "Client trust", "Retainers"],
         includes=["12-week sheet", "Auto metrics", "Case log"], content=report),
    dict(id=8, slug="va-daily-sops", name="VA Daily SOP Checklists", cat="ads", fmt="docx", price=990, mrp=1990,
         tagline="Daily, weekly, monthly checklists + handover note.",
         desc="Editable SOPs for orders, account health, ads, inventory, listings and reporting.",
         outcomes=["Kuch miss na ho", "Predictable kaam", "Easy handover"],
         includes=["Daily/weekly/monthly SOPs", "Handover template"], content=None),
    dict(id=9, slug="amazon-policy-guide", name="Amazon Policy & Account Health Guide", cat="course", fmt="pdf", price=990, mrp=1990, badge="Must-have",
         tagline="Kya bilkul nahi karna — reviews, access, claims, data.",
         desc="Never-do checklist, account health metrics, case log habits and data/access safety for VAs — general guidance, check official policies.",
         outcomes=["Client account safe", "Aapki reputation safe", "Clear rules"],
         includes=["Never-do checklist", "Health metrics table", "Access rules"], content=POLICY),
    dict(id=10, slug="va-portfolio-kit", name="VA Portfolio & Profile Kit", cat="clients", fmt="pdf", price=990, mrp=1990,
         tagline="Profile titles, overview, 3 samples, rate setting.",
         desc="Upwork/LinkedIn profile templates, 3 portfolio samples on fictional products, and how to set rates honestly.",
         outcomes=["Profile 1 din mein", "Samples jo skill dikhayein", "Honest portfolio"],
         includes=["Profile templates", "3 sample plans", "Checklist"], content=PORTFOLIO),
    dict(id=11, slug="client-proposal-templates", name="Client Proposal & Outreach Templates", cat="clients", fmt="docx", price=990, mrp=1990,
         tagline="Upwork proposals, LinkedIn messages, discovery call.",
         desc="Editable proposals for listing, research and PPC jobs, LinkedIn outreach, a 10-question discovery call and a safe-access message.",
         outcomes=["Specific proposals", "Better calls", "Safe access"],
         includes=["4 proposals", "LinkedIn message", "Discovery questions", "Access message"], content=None),
    dict(id=12, slug="45-day-va-plan", sheet=[["#", "Date", "Milestone", "Hrs", "Done"], ["1", "Dec 7", "Marketplace + fees", "2", "Yes"], ["2", "Dec 9", "Role choose", "2", "Yes"], ["3", "Dec 10", "3 listings analyse", "3", "No"], ["4", "Dec 12", "Research method", "2", "No"], ["Total", "", "", "58", "8%"]], sheet_hl=(5, 4), fx='=COUNTIF(E:E,"Yes")/25', name="45-Day VA Plan", cat="course", fmt="xlsx", price=990, mrp=1990,
         tagline="25 milestones — course se pehle proposals tak.",
         desc="Course ko schedule bana diya: milestones, hours, auto dates aur progress.",
         outcomes=["Roz ka clear kaam", "Portfolio 3 hafte mein", "Momentum"],
         includes=["25 milestones", "Auto dates", "Progress total"], content=plan45),
]

_DOCX = {"listing-optimization-templates": ("Listing Optimization Templates", LISTING_T), "va-daily-sops": ("VA Daily SOP Checklists", SOP_T),
         "client-proposal-templates": ("Client Proposal & Outreach Templates", PROPOSAL_T)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Sellerpath Pro Pass", tagline="Course + 11 tools — research, listings, PPC, reports, policy aur clients.",
              price=7499, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Pass: course + 11 tools [[Rs 7,499]]",
    kicker="Amazon VA course · Pakistan",
    h1=("Amazon VA banein,", "AI ke saath."),
    lead="Product research, AI listings, PPC basics, account health aur client reports — ek course aur 11 tools, [[Pakistan]] ke VAs ke liye.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["amazon-va-course", "ppc-starter-kit", "fba-profit-calculator"],
    how_title="Seekho. Samples banao. Client lao.",
    steps=[("Role choose karo", "Listing, research, PPC ya account management — course se samjho."),
           ("Samples banao", "Fictional products par listing, research aur PPC audit samples."),
           ("Clients ke liye kaam", "SOPs, weekly reports, proposals aur policy guide.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, research & listings, PPC & reports, clients — click karo aur andar dekho.",
    bundle_points=["Amazon VA Course", "All 11 tools (PDF, Excel, Word)", "40 AI prompts", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Amazon seller account chahiye?", "Nahi. VA client ke account mein user permissions se kaam karta hai. Practice fictional products aur sample data se hoti hai."),
         ("Kya earning guarantee hai?", "Nahi. Pehla client aane mein waqt lag sakta hai. Course skills, samples aur process deta hai."),
         ("English kitni chahiye?", "Basic parhna-likhna. Templates aur prompts English mein ready hain."),
         ("Koi paid tool zaroori hai?", "Nahi. Spreadsheets, free AI tools aur Amazon ke apne reports se shuru kar sakte ho. Paid research tools baad mein."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Pro Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Pro Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Sellerpath ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="dashboard", tag="NEW", head="Amazon VA banein, [[AI ke saath]].", sub="Course + 11 tools — research, listings, PPC, reports.", size=80,
         title="sellerpath.pk/my-plan", items=["Module 1: marketplace + fees", "Module 2: role choose", "10 products research", "Sample listing rewrite", "Upwork profile live"]),
    dict(slug="ai-title", kind="chat", dark=False, head="Listing title, [[AI se]] — 30 seconds mein", size=74, title="AI assistant",
         msgs=[("you", "Title likho: silicone utensil set, 12 pcs, heat resistant 230°C, BPA-free, grey. Max 200 characters."),
               ("ai", "Kitchora Silicone Cooking Utensil Set – 12 Piece, Heat Resistant to 230°C, BPA-Free, Grey"),
               ("you", "Ab check karo: koi risky claim?"), ("ai", "\"BPA-free\" sirf tab rakho jab client ke paas proof ho. Baqi title theek hai.")]),
    dict(slug="roles", kind="search", head="Amazon VA ke [[6 roles]]", size=82, title="sellerpath.pk/roles", query="amazon va roles",
         results=[("Listing VA", "Titles, bullets, keywords"), ("Product Research VA", "Demand, competition, margin"), ("PPC VA", "Campaigns, bids, negatives"),
                  ("Account Health VA", "Cases, messages, alerts"), ("Reporting VA", "Weekly sales & ads reports")]),
    dict(slug="profit", kind="sheet", dark=False, head="Asli profit [[fees ke baad]]", size=82, title="FBA Profit Calculator.xlsx", sub="Example numbers — apne current fees daalo.",
         headers=["Item", "USD"], rows=[["Sale price", "24.99"], ["Referral 15%", "−3.75"], ["FBA fee", "−5.40"], ["Cost + shipping", "−5.30"], ["PPC / unit", "−2.50"], ["Profit / unit", "7.74"]], hlcol=None),
    dict(slug="never-do", kind="checklist", head="VA ko ye [[kabhi nahi]] karna", size=82, title="Policy checklist",
         items=[("Fake ya paid reviews", "Account ban ka sab se tez rasta", False), ("Password / 2FA maangna", "Sirf user permissions", False),
                ("Medical ya false claims", "Listing suppress ho sakti hai", False), ("Competitor brand keywords", "IP complaints", False)]),
    dict(slug="acos", kind="chat", dark=False, head="ACoS [[simple]] mein", size=86, title="AI assistant",
         msgs=[("you", "ACoS kya hota hai?"), ("ai", "ACoS = ad spend ÷ ad sales.\n$30 spend, $100 sales → 30% ACoS."),
               ("you", "Achha kab hai?"), ("ai", "Jab ye aapke break-even ACoS se kam ho — profit calculator batata hai.")]),
    dict(slug="weekly-report", kind="kpis", head="Report jo client ko [[samajh]] aaye", size=80, title="Client Weekly Report — example data", sub="Example numbers, fictional client.",
         kpis=[("Sales", "$3,390", "+8.7% vs last week"), ("Conversion", "5.0%", "Units ÷ sessions"), ("ACoS", "37.9%", "Spend ÷ ad sales"), ("TACoS", "18.9%", "Spend ÷ total sales")]),
    dict(slug="plan", kind="checklist", dark=False, head="45 din ka [[plan]]", size=86, title="45-Day VA Plan",
         items=[("Week 1–2", "Marketplace, role, research practice", True), ("Week 3–4", "Listing + PPC samples", True),
                ("Week 5", "Portfolio + profiles", False), ("Week 6–7", "Proposals + calls", False)]),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools, [[ek price]]", size=78, cta="WhatsApp"),
]
CAPTIONS = [
    "Amazon VA banna hai? Research, AI listings, PPC basics, account health aur reporting — sab ek jagah. 🛒\nSellerpath: course + 11 tools.\nWhatsApp 0314-7352474\n#amazonva #amazonfba #freelancingpakistan",
    "AI se listing title 30 seconds mein — lekin check aap karte ho. Claims sirf proof ke saath.\n#amazonlisting #chatgpt",
    "Amazon VA ke roles — aap kaunsa choose karoge? 👇\n#amazonvirtualassistant #onlinework",
    "Price $24.99 ≠ profit. Fees, cost, shipping aur PPC ke baad dekho. (Example numbers — apne current fees daalo.)\n#amazonfba #ecommerce",
    "Ye kaam kabhi nahi: fake reviews, password maangna, false claims, competitor keywords. Client ka account amanat hai.\n#amazonseller",
    "ACoS = ad spend ÷ ad sales. Achha tab jab break-even ACoS se kam ho.\n#amazonppc #amazonads",
    "Client ko report aisi do jo 1 minute mein samajh aaye. (Example data, fictional client.)\n#amazonva #reporting",
    "45 din ka plan: seekho → samples → profiles → proposals.\n#freelancing #amazonvirtualassistant",
    "Pro Pass: course + 11 tools — Rs 7,499. WhatsApp delivery, Roman Urdu + English.\nWhatsApp 0314-7352474\n#sellerpath #amazonva",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + YouTube Shorts + LinkedIn. Post 1 launch day, phir roz ek. Har post ke saath 20–40 sec "
                "screen recording reel (e.g. AI se listing rewrite, profit calculator demo). Sample data hamesha 'example' label ke saath.")

ADS = [
    dict(slug="course", kind="product", product="amazon-va-course", tag="COURSE", head="Amazon VA, [[step by step]]", cta="Order now"),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools. [[Rs 7,499]]", size=80, cta="WhatsApp"),
    dict(slug="research", kind="product", product="product-research-scorecard", dark=False, head="Products [[score]] karo, guess nahi", cta="Get scorecard"),
    dict(slug="ppc", kind="product", product="ppc-starter-kit", head="Har keyword ka [[verdict]]", cta="Get PPC kit"),
    dict(slug="no-account", kind="search", dark=False, head="Seller account [[nahi]]? Masla nahi.", size=78, title="sellerpath.pk/faq", query="amazon va bina account?",
         results=[("User permissions", "VA client ke account mein kaam karta hai"), ("Fictional samples", "Practice bina account ke"), ("Free tools", "Sheets + AI se shuru")]),
    dict(slug="prompts", kind="product", product="ai-listing-prompt-pack", dark=False, head="Listings [[3× tez]]", cta="Get prompts"),
    dict(slug="profit", kind="product", product="fba-profit-calculator", head="Asli profit, [[fees ke baad]]", cta="Get calculator"),
    dict(slug="report", kind="product", product="client-weekly-report", dark=False, head="Reports jo [[retainer]] banayein", cta="Get template"),
    dict(slug="policy", kind="product", product="amazon-policy-guide", head="Client account [[safe]] rakho", cta="Get guide"),
]
AD_COPY = [
    ("Amazon VA banna seekho — research, AI listings, PPC basics, account health, reporting aur clients. 10 modules, Roman Urdu. Rs 2,990.", "Amazon VA Course", "Send WhatsApp message"),
    ("Course + 11 tools: scorecard, profit calculator, prompts, PPC kit, weekly report, SOPs, proposals. Rs 7,499.", "Sellerpath Pro Pass", "Send WhatsApp message"),
    ("Product ideas ko demand, competition, margin par score karo — SHORTLIST / MAYBE / SKIP khud.", "Product Research Scorecard", "Send WhatsApp message"),
    ("Har keyword ka verdict: SCALE, OPTIMISE, PAUSE — target ACoS ke hisaab se.", "PPC Starter Kit", "Send WhatsApp message"),
    ("Amazon seller account nahi? VA client ke account mein user permissions se kaam karta hai. Practice fictional samples par.", "Start as an Amazon VA", "Learn more"),
    ("40 prompts — review analysis, titles, bullets, backend terms, A+ outlines, PPC insights.", "AI Listing Prompt Pack", "Send WhatsApp message"),
    ("Fees, cost, shipping aur PPC ke baad profit, margin, ROI aur break-even ACoS.", "FBA Profit Calculator", "Send WhatsApp message"),
    ("Sales, conversion, ACoS, TACoS aur week-on-week change — report jo client samjhe.", "Client Weekly Report", "Send WhatsApp message"),
    ("Kya bilkul nahi karna: fake reviews, password sharing, false claims. Client account safe.", "Amazon Policy & Account Health Guide", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 18–35, students + job seekers + freelancers (Advantage+ audience). Rs 1,500–3,000/day; start with ads 01, 02, 05, 07. "
           "No earning claims, no 'make money online' language — talk about skills, tools and process. Don't use Amazon's logo or imply partnership.")

RESEARCH_SUMMARY = ("**Why this niche:** Amazon VA is one of Pakistan's most-taught freelancing skills — PSDF and NAVTTC run Amazon VA courses, PNY/ICE/TUF and others sell paid training, "
                    "and Udemy has Urdu Amazon courses (one with 1,685 students). Sellerpath adds the AI layer (AI listings, review analysis, PPC insights) plus ready tools.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Pro Pass), quick replies, labels.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Socials** — Instagram, Facebook, TikTok, YouTube, LinkedIn: logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 05, 07 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day.
6. **Proof** — record real screen demos (AI listing rewrite, profit calculator) for reels; label all sample numbers as examples."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no product named 'Sellerpath' (3 Dec 2026); do a trademark check.\n"
              "- Domain sellerpath.pk and handles not purchased.\n"
              "- Amazon fees and policies change — files tell buyers to use current official fee pages and Program Policies. Not affiliated with Amazon.")
