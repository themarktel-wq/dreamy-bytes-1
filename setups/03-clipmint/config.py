"""Setup 03 — Clipmint (Pakistan): AI content creator course + toolkit (Urdu / English)."""
import filegen

BRAND = dict(
    name="Clipmint", wordmark="clipmint", domain="clipmint.pk", market="local",
    tagline="AI se content banao — reels, voice-overs, faceless pages",
    promise="An AI content creator course and toolkit for Pakistan: reels with AI, Urdu voice-overs, CapCut editing, faceless pages, brand deals and a 30-day challenge.",
    name_story="'Clip' (short videos) + 'mint' (fresh, and minting results) — short, premium, works in English and Urdu conversation.",
    primary="#0FA97A", accent="#5B5BF7", highlight="#FFE14D", ink="#0B1512", paper="#F5F8F6", soft="#E3F5EE",
    display_font="Outfit", whatsapp="923147352474", handle="@clipmint.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="AI se [[content creator]] bano",
    banner_sub="Course + 11 tools · reels · AI voice · CapCut · brand deals",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "ideas": "Ideas & Scripts", "make": "Make with AI", "grow": "Grow & Earn"}
CAT_STYLE = {"course": ("#0B1512", "#FFFFFF", "#FFE14D"), "ideas": ("#0FA97A", "#FFFFFF", "#FFE14D"),
             "make": ("#5B5BF7", "#FFFFFF", "#FFE14D"), "grow": ("#E3F5EE", "#0B1512", "#0FA97A")}

COURSE = """
# Course kaise kaam karta hai
8 short modules. Har module ke end par **action step** hai — usay usi din karo. 30 din mein aap ke paas: ek clear niche, 20+ reels, AI voice-over workflow, aur growth tracking hogi.

> Zaroorat: smartphone, CapCut (free), ChatGPT/Gemini (free), aur roz 45–60 minute.

## Module 1 — Niche aur page ka plan
- Niche = **audience + topic + format**. Example: "university students + AI tools + 30-sec screen-recording reels".
- Pakistan mein strong content niches: tech & AI tips, cooking, study tips, finance basics, Islamic reminders, motivation (original), product reviews, travel, comedy skits, home business.
- 3 sawal: kya aap is par 100 videos bana sakte hain? Kya log is ke liye search karte hain? Kya brands is audience ko target karte hain?

**Action:** Apna niche ek line mein likho + 3 competitor pages note karo.

## Module 2 — Ideas jo chalte hain
- **Idea bank** (Product 02) se 30 ideas choose karo.
- Trend ≠ copy. Trending audio/format lo, apna topic lagao.
- 3 content pillars rakho: **Educate** (tips), **Entertain** (relatable), **Trust** (behind the scenes / results).

## Module 3 — Script aur hook
- Reel = **Hook (0–2s) → Value (3–25s) → Payoff/CTA (last 3s)**.
- Hook types: question, bold claim (sach), "stop doing X", list ("3 AI apps…"), POV.
- ChatGPT se script: Prompt Pack (Product 04) ke prompts use karo, phir apni zabaan mein edit karo.

**Action:** 5 scripts likho, har ek ke 2 hooks.

## Module 4 — AI se banao
| Kaam | Tool (free/trial options) | Tip |
|---|---|---|
| Script | ChatGPT, Gemini, Claude | Apne words mein final karo |
| Voice-over | CapCut text-to-speech, AI voice tools | Urdu support check karo; apni awaz best hai |
| Visuals | CapCut templates, Canva, AI image tools | Real footage + AI mix |
| Captions | CapCut auto-captions | Spelling check zaroor |
| Avatar (optional) | HeyGen, CapCut avatars | Faceless pages ke liye |

## Module 5 — CapCut editing jo retention badhaye
- Har 2–3 second par cut / zoom / B-roll.
- Captions bade, centre-safe zone mein.
- Music −20 dB, voice clear.
- Pehle frame par text hook.
- Export 1080×1920, 30 fps.

## Module 6 — Posting aur growth
- Roz 1 reel (ya 5/week) — consistency > perfection.
- Best time test karo: 1–3 pm aur 8–11 pm PKT.
- Pehle 1 ghante mein comments ka jawab.
- **Analytics tracker** (Product 07) mein har reel ka views, avg watch time, shares, follows likho.

## Module 7 — Earning options (honestly)
| Option | Kab | Note |
|---|---|---|
| Brand deals / barter | 5k+ engaged followers | Media kit + rate calculator use karo |
| Content service for businesses | Skill ready hone par | Local shops/brands ko reels bana kar do |
| YouTube Partner Program | 1,000 subs + 4,000 watch hours ya 10M Shorts views (90 din) | Pakistan mein available |
| Facebook monetisation | Professional Dashboard mein eligibility check | Rules badalte rehte hain |
| Affiliate (Daraz etc.) | Product review niche | Disclosure karo |
> Koi income guarantee nahi — earning aap ke niche, consistency aur skill par depend karti hai.

## Module 8 — 30-day challenge
**30-Day Creator Challenge** (Product 12) follow karo: roz ka task, time aur progress.

---
# Reel quality checklist
[ ] Pehle 2 second mein hook (text + voice)
[ ] 30 second se kam (shuru mein)
[ ] Captions sahi aur readable
[ ] Har 3 second mein visual change
[ ] Ending par CTA: follow / save / comment
[ ] Original content — copyrighted clips/music bina permission nahi

# Numbers jo dekhne hain
| Metric | Matlab | Low ho to |
|---|---|---|
| 3-sec hold / skip rate | Hook kaam kar raha hai? | Naya pehla frame |
| Avg watch time | Content engaging hai? | Script tight, cuts fast |
| Shares + saves | Value di? | Zyada useful tips |
| Follows per reel | Page ka promise clear hai? | Bio + series format |
"""

IDEAS = """
# 100 reel ideas (Pakistani audience)
[brackets] mein apni detail. Har idea ko apne niche ke hisaab se badlo.

## Tech & AI (15)
1. "3 free AI apps jo students ko pata hone chahiye"
2. "ChatGPT se CV 5 minute mein"
3. "Phone ki ye setting battery bachati hai"
4. "AI se apni photo ko professional headshot banao"
5. "Gemini vs ChatGPT — same sawal"
6. "WhatsApp ke 5 hidden features"
7. "Canva AI se 1 minute mein post"
8. "Excel ka ye formula aap ka ghanta bachayega"
9. "AI se Urdu voice-over — test"
10. "Online scam pehchano — 3 signs"
11. "Rs [x] mein best budget phone?"
12. "Google ke 3 tools jo free hain"
13. "AI se notes summarise karo"
14. "Freelancing profile ki 3 galtiyan"
15. "Ye website har student ko bookmark karni chahiye"

## Food (10)
16. "Rs 500 mein 4 logon ka khana"
17. "Ammi ki secret biryani masala ratio"
18. "Street food vs ghar ka version"
19. "5 minute ka sehri idea"
20. "Leftover roti se 3 snacks"
21. "Chai ke 3 styles — aap konsi?"
22. "Lunch box ideas for kids"
23. "Air fryer pakoray — test"
24. "1 week meal prep, budget mein"
25. "Restaurant review in 30 seconds"

## Study & career (15)
26. "Matric/FSc students ke liye 3 study hacks"
27. "Pomodoro technique — 25 minute challenge"
28. "Interview ka ye sawal sab galat answer karte hain"
29. "University choose karne se pehle 3 sawal"
30. "English bolne ki practice — roz 5 minute"
31. "LinkedIn profile 1 minute mein theek karo"
32. "Exam se 1 raat pehle kya karein"
33. "Notes banane ka best tareeqa"
34. "Scholarship dhoondne ke 3 sources"
35. "Presentation ke 3 tips"
36. "Day in my life — student edition"
37. "Ye 3 skills 2026 mein kaam aayengi"
38. "Time table jo sach mein follow ho"
39. "Group study ke rules"
40. "Mistakes I made in first year"

## Money basics (10) — education only, no guaranteed returns
41. "Pehli salary ka 50/30/20 rule"
42. "Committee (BC) ke faide aur risks"
43. "Budget app vs notebook"
44. "Online shopping mein paise bachane ke 3 tareeqe"
45. "Emergency fund kya hai?"
46. "JazzCash/Easypaisa ke features jo kam log jaante hain"
47. "Fake investment schemes ke signs"
48. "Bijli ka bill kam karne ke 5 tips"
49. "Students ke liye side skills"
50. "Sale mein kya na khareedein"

## Lifestyle, home & relatable (20)
51. "Pakistani ammi when…"
52. "Shaadi season survival guide"
53. "Ghar ki safai 15 minute challenge"
54. "Load shedding hacks"
55. "Garmi mein room thanda rakhne ke tips"
56. "Rishta aunty POV" (respectful humour)
57. "Eid prep checklist"
58. "Ramzan routine"
59. "Travel: [city] in Rs [x]"
60. "Hidden places in [city]"
61. "Packing for northern areas"
62. "Gift ideas under Rs 2,000"
63. "Small home decor changes"
64. "Plant care for beginners"
65. "Morning routine that works"
66. "Siblings be like…"
67. "Office vs home vibes"
68. "Wedding outfit on budget"
69. "Things only Karachi/Lahore people understand"
70. "Gym beginner mistakes"

## Business & local (15)
71. "Small business behind the scenes"
72. "Order packing ASMR"
73. "Customer ka feedback (permission ke saath)"
74. "Product kaise banta hai"
75. "Price ka breakdown"
76. "Shop ki 3 best-sellers"
77. "Before/after (real)"
78. "Day in the life of a [profession]"
79. "Local brand review"
80. "Home business ideas — reality check"
81. "Daraz shopping haul"
82. "Unboxing [product]"
83. "Is product ko lene se pehle"
84. "Small business tips — WhatsApp"
85. "Content for a client — before/after edit"

## Formats (15)
86. Series: "Day 1 of learning [skill]"
87. "This or that" poll reel
88. Green screen reaction to a news/tip
89. Myth vs fact
90. "3 mistakes" list
91. "Rate my [thing]"
92. Tutorial in 15 seconds
93. Storytime with captions
94. Duet/stitch-style response (with credit)
95. "POV" skit
96. Q&A from comments
97. Before vs after editing
98. Challenge with friends
99. Ranking tier list
100. "Save this for later" checklist reel
"""

PROMPTS = """
# ChatGPT / Gemini prompts for creators
[brackets] replace karo. AI ka output hamesha apni awaz mein edit karo.

## Niche & ideas
1. "Mera niche hai [niche], audience [audience] Pakistan mein. 30 reel ideas do: 10 educational, 10 relatable, 10 trust-building. Table format, Roman Urdu."
2. "In 3 pages [names] ke content style analyse karo aur 5 gaps batao jo main fill kar sakta/sakti hoon."
3. "[Topic] par 10 series ideas do jo 'Day 1/Part 1' format mein chal sakein."

## Hooks & scripts
4. "[Topic] par 10 hooks likho (max 8 words), Roman Urdu, curiosity + benefit."
5. "30-second reel script likho: hook, 3 points, CTA. Topic: [topic]. Simple Roman Urdu, bolne wali zabaan."
6. "Is script ko 20 seconds ka karo, har line 6–8 words: [paste]."
7. "Is script ke liye B-roll shot list do (har line ke saath 1 visual)."

## Captions & SEO
8. "Is reel ka caption likho: 1 hook line, 2 lines value, 1 CTA, 5 relevant hashtags. [script]"
9. "YouTube Shorts title options (max 60 chars) aur description do: [topic]."
10. "Instagram bio likho: niche [x], promise [y], CTA [z]. 150 characters."

## Voice & translation
11. "Is English script ko natural Pakistani Urdu (Roman) mein likho, formal nahi, dosti wala lehja."
12. "Is script mein pauses (…) aur emphasis words mark karo voice-over ke liye."

## Growth
13. "Meri last 10 reels ke stats: [paste views, watch time, shares, follows]. Kya pattern hai aur next week kya test karun?"
14. "Comment reply ideas do jo conversation badhayein: [comment]."
15. "Brand ko DM likho collaboration ke liye: brand [x], meri audience [y], idea [z]. Polite, short."

## Business clients
16. "[Business type] ke liye 1 mahine ka content plan (12 reels) banao."
17. "Client proposal likho: 12 reels/month, Rs [price], includes [x]."
18. "Restaurant ke liye 5 reel concepts jo walk-in customers badhayein."

## Faceless content
19. "[Niche] mein faceless reel ke 10 formats do (screen recording, text, stock footage, AI visuals)."
20. "Is topic par 'did you know' style 5 facts do — sirf verified facts, sources ke saath: [topic]." (Facts khud verify karo.)
"""

VOICE = """
# AI voice-over guide (Urdu + English)
## 3 options
| Option | Kab use karein | Note |
|---|---|---|
| Apni awaz + AI cleanup | Best trust aur personality | CapCut "Enhance voice" / noise reduction |
| CapCut text-to-speech | Quick faceless reels | Voices limited; language support check karo |
| AI voice tools (e.g. ElevenLabs, others) | Natural voices, multiple languages | Commercial use licence check karo; Urdu quality test karo |

## Apni awaz record karna
- Phone ko 15–20 cm door, thoda side par.
- Chhota kamra, parday/bistar — echo kam.
- Pehle 3 second chup → noise profile.
- Paani piyo, smile karke bolo — awaz friendly lagti hai.

## AI voice ke liye script likhna
- Choti lines, har line ek saans.
- Numbers words mein likho ("teen" / "three") agar tool galat parhe.
- Mushkil English words ka phonetic spelling.
- Pauses ke liye "…" ya line break.

## Workflow (CapCut)
1. Script paste → Text → Text to speech → voice choose.
2. Speed 1.05–1.1x.
3. Auto captions → spelling fix.
4. Music −20 dB, voice ke neeche.
5. Voice mein emotion kam ho to apni awaz ke saath mix karo (intro apna, baqi AI).

## Rules
[ ] Kisi asli insaan ki awaz clone mat karo bina likhit ijazat ke
[ ] Celebrity/politician ki awaz bilkul nahi
[ ] AI voice use ho to description mein mention karna achhi practice hai
[ ] Tool ki licence check: commercial / monetised use allowed?
"""

CAPCUT = """
# CapCut + AI editing playbook
## Setup (ek dafa)
- Project settings: 1080×1920, 30 fps.
- Font: 1–2 bold fonts fix karo, brand colours save karo.
- Template folder: intro, CTA, lower-third.

## 10-step edit
1. Clips import → silences cut (Auto cut / manual).
2. Hook text pehle frame par (bada, centre).
3. Voice-over / TTS.
4. Auto captions → fix.
5. B-roll har point par (apni footage, stock ya AI visuals).
6. Zoom-in on key words (keyframes 100% → 115%).
7. Sound effects: whoosh on cuts (halka).
8. Music −20 dB; trending audio sirf jab rights clear hon.
9. CTA end card 2 sec.
10. Export 1080p, 30 fps; preview phone par.

## Retention tricks
| Trick | Kyun |
|---|---|
| Pattern break har 3s | Attention reset |
| Progress text "1/3, 2/3" | Log end tak dekhte hain |
| Loop ending | Replay badhta hai |
| Face + text dono | Sound off viewers ke liye |

## AI features to try
- Auto captions, background remover, AI enhance, script-to-video, AI effects — feature availability app version aur region par depend karti hai.

## Safe zones
Text upar se 14% aur neeche se 20% door — warna UI ke peeche chhup jata hai.

---
# Editing checklist
[ ] Pehle 2 sec mein hook
[ ] Koi dead air nahi
[ ] Captions sahi
[ ] Audio levels balanced
[ ] Safe zones respected
[ ] Copyright-safe music
"""

FACELESS = """
# Faceless page blueprint
Chehra dikhaye bina bhi page grow ho sakta hai — agar **format** aur **value** strong ho.

## 10 faceless formats
1. **Screen-recording tutorials** — AI tools, apps, Excel.
2. **Text + B-roll facts** — "Did you know" (sirf verified facts).
3. **Hands-only** — cooking, crafts, unboxing, study setup.
4. **Voice-over storytelling** — history, Islamic stories (authentic sources), success stories.
5. **AI visuals + voice** — explainers, motivation (original scripts).
6. **Quote/caption reels** — original writing, poetry (credit if not yours).
7. **Top-5 lists** — places, apps, books.
8. **Before/after** — room makeover, editing, design.
9. **POV text skits** — relatable humour with text.
10. **AI avatar presenter** — news-style tips (disclose AI).

## Page setup
- Name: niche + benefit (e.g. "AI Tools Urdu").
- Profile pic: logo/icon, not random photo.
- Bio: kya milega + kitni dafa + CTA.
- Highlights: Start here, Best of, Contact.

## Content system (weekly)
| Day | Format | Example |
|---|---|---|
| Mon | Tutorial | "ChatGPT se CV" |
| Tue | Facts | "5 AI facts" |
| Wed | List | "3 free apps" |
| Thu | Story | "Ek student ki kahani" |
| Fri | Q&A | Comments se sawal |
| Sat | Trend | Trending audio + niche |
| Sun | Recap | Week ke best tips |

## Rules
[ ] Doosron ki videos re-upload nahi — reused content ki reach aur monetisation dono kam hoti hai
[ ] Facts ka source note karo
[ ] AI avatars/voices ka zikr description mein
[ ] Har reel par "save this" type value
"""

MEDIA_KIT = """
# Media kit template
Brands ko ye 1–2 page bhejo. [brackets] fill karo, numbers **real** hon (screenshots ready rakho).

## [Your name / page name]
**Niche:** [niche] · **City:** [city] · **Languages:** Urdu, English

## About
"Main [audience] ke liye [topic] par content banata/banati hoon — [style]. Meri audience mujh se [what they trust you for] ke liye judi hai."

## Audience (last 30 days)
| Metric | Instagram | TikTok | YouTube | Facebook |
|---|---|---|---|---|
| Followers | | | | |
| Avg reel views | | | | |
| Engagement rate | | | | |
| Top cities | | | | |
| Age / gender | | | | |

## Past collaborations
- [Brand] — [deliverable] — [result if shared by brand]

## Services & rates
| Deliverable | Rate (PKR) |
|---|---|
| 1 reel (30–45s) | [ ] |
| 1 reel + 3 stories | [ ] |
| Story set (3) | [ ] |
| Usage rights (30 days ads) | [ ] |
| Monthly package | [ ] |

## Terms
- 50% advance, 50% after posting.
- 1 revision included.
- Paid partnership label used.
- Posting date confirmed in writing.

## Contact
WhatsApp: [number] · Email: [email]
"""

CLIENT_KIT = """
# Content service kit — reels for local businesses
Restaurants, salons, boutiques, gyms, clinics, real-estate offices — sab ko reels chahiye. Ye kit aap ko service bechne mein madad karta hai. Prices example hain; apne sheher aur skill ke hisaab se rakho.

## Packages (example)
| Package | Includes | Example price (PKR) |
|---|---|---|
| Starter | 4 reels/month, captions | [15,000–25,000] |
| Growth | 8 reels + 8 stories, posting | [30,000–45,000] |
| Pro | 12 reels, shoot day, ads-ready versions | [50,000+] |

## Pitch message (WhatsApp/DM)
"Assalam o Alaikum! Main [name], [city] mein businesses ke liye reels banata/banati hoon. Main ne aap ke page ke liye ek free sample idea socha hai: [idea]. Kya 10 minute ki call ho sakti hai?"

## Discovery questions
1. Aap ke best-selling products/services kaunse hain?
2. Customers aap ko kyun choose karte hain?
3. Kaunsa content pehle kaam kiya?
4. Shoot ke liye kaunsa time/jagah?
5. Kaun approve karega?
6. Goal: walk-ins, WhatsApp orders ya followers?

## Proposal (short)
**Client:** [business] · **Package:** [name] · **Monthly fee:** Rs [x]
**Deliverables:** [x] reels, [y] stories, captions, posting schedule
**Process:** Week 1 plan + shoot → Week 2 edit → approval → posting
**Revisions:** 1 per reel · **Payment:** 50% advance
**Not included:** paid ads budget, props, models (unless agreed)

## Delivery checklist
[ ] Monthly content plan approved
[ ] Shoot list ready
[ ] Raw footage backup
[ ] Edits + captions sent for approval
[ ] Posted / scheduled
[ ] Monthly report: views, follows, messages
"""

def analytics(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Content Calendar & Analytics", [
        dict(name="Reels log", intro="Har reel ke 48 ghante baad numbers likho (Insights se). Rates khud calculate hote hain — best reels ko 'Repeat' mark karo.",
             headers=["Date", "Platform", "Topic", "Hook", "Format", "Length (s)", "Views", "Avg watch (s)", "Likes", "Comments", "Shares", "Saves", "Follows",
                      "Watch %", "Engagement %", "Follows /1k views", "Verdict"],
             rows=[["2026-12-01", "Instagram", "3 free AI apps", "Students ke liye 3 AI apps", "Screen rec", 28, 4200, 14, 310, 22, 95, 180, 41, None, None, None, None],
                   ["2026-12-02", "TikTok", "ChatGPT CV", "CV 5 minute mein", "Talking head", 35, 1800, 11, 120, 9, 14, 40, 6, None, None, None, None],
                   ["2026-12-03", "Instagram", "Load shedding hacks", "Bijli gayi? Ye karo", "B-roll + VO", 22, 9100, 15, 650, 48, 310, 520, 88, None, None, None, None]],
             fill_rows=120, date_cols=["A"], widths=[11, 11, 22, 24, 12, 9, 9, 10, 8, 9, 8, 8, 8, 9, 11, 11, 10],
             formulas={"N": '=IFERROR(H{r}/F{r},"")', "O": '=IFERROR((I{r}+J{r}+K{r}+L{r})/G{r},"")', "P": '=IFERROR(M{r}/G{r}*1000,"")',
                       "Q": '=IF(G{r}="","",IF(AND(N{r}>=0.5,P{r}>=5),"Repeat",IF(N{r}<0.35,"New hook","Iterate")))'},
             pct_cols=["N", "O"], dropdowns={"B": ["Instagram", "TikTok", "YouTube", "Facebook"],
                                              "E": ["Talking head", "Screen rec", "B-roll + VO", "Text reel", "Skit", "Tutorial", "AI avatar"]},
             highlight_rules={"Q": ("equal", '"Repeat"', "D9F5E8")}, totals={"G": "sum", "M": "sum"}),
        dict(name="Weekly summary", intro="Reels log se khud update hota hai.",
             headers=["Metric", "Value"],
             rows=[["Reels posted", "=COUNT('Reels log'!G5:G127)"], ["Total views", "=SUM('Reels log'!G5:G127)"],
                   ["Avg views per reel", "=IFERROR(B6/B5,0)"], ["Total follows", "=SUM('Reels log'!M5:M127)"],
                   ["Avg watch %", "=IFERROR(AVERAGE('Reels log'!N5:N127),0)"], ["Reels marked Repeat", "=COUNTIF('Reels log'!Q5:Q127,\"Repeat\")"]],
             widths=[26, 16], pct_cols=[]),
    ])


def rate_calc(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Brand Deal Rate Calculator", [
        dict(name="Calculator", intro="Yellow inputs bharo. Ye ek starting point deta hai — market, niche aur brand ke budget ke hisaab se negotiate karo.",
             headers=["Input / Output", "Value", "Note"],
             rows=[["Avg reel views (last 10 reels)", 8000, "Insights se"], ["Engagement rate", 0.06, "(likes+comments+shares+saves) ÷ views"],
                   ["Rate per 1,000 views (Rs)", 400, "Apne niche ke hisaab se adjust"], ["Niche multiplier", 1.2, "Tech/finance/beauty zyada, general kam"],
                   ["Engagement bonus", "=IF(B6>=0.08,1.25,IF(B6>=0.05,1.1,1))", "Auto"],
                   ["Base reel rate (Rs)", "=ROUND(B5/1000*B7*B8*B9,-2)", "1 reel"],
                   ["Reel + 3 stories (Rs)", "=ROUND(B10*1.4,-2)", ""], ["Usage rights 30 days (Rs)", "=ROUND(B10*0.5,-2)", "Brand ads mein use kare"],
                   ["Monthly package: 4 reels (Rs)", "=ROUND(B10*4*0.85,-2)", "15% package discount"],
                   ["Minimum you accept (Rs)", "=ROUND(B10*0.7,-2)", "Is se neeche mat jao"]],
             widths=[34, 14, 40], money_cols=[], pct_cols=[]),
        dict(name="Deals log", intro="Har deal ka record.",
             headers=["Date", "Brand", "Deliverables", "Agreed (Rs)", "Advance (Rs)", "Balance (Rs)", "Post date", "Paid?", "Notes"],
             rows=[], fill_rows=50, widths=[11, 18, 26, 12, 12, 12, 11, 8, 24],
             formulas={"F": '=IF(D{r}="","",D{r}-E{r})'}, dropdowns={"H": ["Yes", "Partial", "No"]}, money_cols=["D", "E", "F"]),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path); ws = wb["Calculator"]
    ws["B6"].number_format = "0.0%"
    for r in range(10, 15):
        ws[f"B{r}"].number_format = "#,##0"
    wb.save(path)


def challenge(path, p, cfg):
    tasks = ["Niche + 3 competitor pages", "Bio, profile pic, highlights", "30 ideas list", "5 scripts + hooks", "Reel 1: tutorial", "Reel 2: list", "Reel 3: relatable",
             "Review analytics (no changes)", "Reel 4: myth vs fact", "Reel 5: series Part 1", "AI voice-over test", "Reel 6: faceless format", "Reel 7: Q&A from comments",
             "Weekly review + repeat best", "Reel 8: trend + niche", "Reel 9: series Part 2", "Collab DM to 3 creators", "Reel 10: before/after", "Reel 11: storytime",
             "Media kit draft", "Weekly review", "Reel 12: tutorial", "Reel 13: series Part 3", "Pitch 3 local businesses", "Reel 14: tier list", "Reel 15: best-of remake",
             "Rate calculator + deals log", "Reel 16: POV", "Monthly analytics review", "Plan next 30 days"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Creator Challenge", [
        dict(name="Challenge", intro="B5 mein start date likho. Har din Done = Yes karo — progress khud update hoti hai.",
             headers=["Day", "Date", "Task", "Time (min)", "Done?", "Link / notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 60 if "Reel" in t else 30, "No", ""] for i, t in enumerate(tasks, 1)],
             date_cols=["B"], widths=[6, 13, 36, 10, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


SCRIPTS = """
# Reel script templates
Har template 20–40 seconds. [brackets] fill karo aur bol kar time check karo.

## 1 — "3 cheezein" list (30s)
| Part | Line |
|---|---|
| Hook | "[Audience], ye 3 [cheezein] aap ko pata honi chahiye." |
| 1 | "Pehli: [point] — [1 line why]." |
| 2 | "Doosri: [point]." |
| 3 | "Teesri sab se zaroori: [point]." |
| CTA | "Save karo, baad mein kaam aayega. Part 2 chahiye? Comment 'YES'." |

## 2 — Tutorial (25s)
- Hook: "[Result] sirf [time] mein — dekho kaise."
- Step 1 / 2 / 3 (screen recording)
- CTA: "Follow karo, roz aisi tips."

## 3 — Myth vs fact (20s)
- Hook: "Log kehte hain [myth]… sach ye hai."
- Fact + source/ example
- CTA: "Kis ko ye batana zaroori hai? Tag karo."

## 4 — Storytime (40s)
- Hook: "Mere saath kal ye hua…"
- Setup → twist → lesson
- CTA: "Aap ke saath kabhi hua?"

## 5 — Before/after (20s)
- Hook: "Pehle vs ab — [x] din mein."
- Before shots → process (fast) → after
- CTA: "Process ka full video chahiye?"

## 6 — POV skit (15s)
- Text: "POV: [relatable situation]"
- 3–4 quick shots, expressions
- CTA in caption

## 7 — Review (30s)
- Hook: "[Product] lene se pehle ye dekh lo."
- 2 pros, 1 con, price, verdict
- Disclosure: "#ad / gifted" agar brand ne diya

---
# Hook bank (30)
1. "Ye galti 90% log karte hain…" (sirf jab sach ho — warna "zyada log")
2. "Kaash mujhe ye pehle pata hota"
3. "Isay save kar lo"
4. "Stop scrolling agar aap [audience] ho"
5. "Rs [x] mein [result]?"
6. "3 second mein [result]"
7. "Ye app free hai?!"
8. "Ammi ko ye dikhaya to…"
9. "Mujhe ye kisi ne nahi bataya"
10. "Day 1 of [challenge]"
11. "Sach batau?"
12. "Ye trick try ki hai?"
13. "Aap bhi ye karte ho?"
14. "Don't do this"
15. "Easy [result] in 15 seconds"
16. "Wait for it…"
17. "Is ka jawab sun kar hairan ho jaoge"
18. "Comment mein bata do"
19. "1 minute, 1 skill"
20. "POV: [situation]"
21. "Students, listen"
22. "[City] walo, ye aap ke liye"
23. "Ye 2026 hai, ab bhi [old habit]?"
24. "Kya ye sach mein kaam karta hai? Test"
25. "Mera honest review"
26. "Budget version"
27. "Expectation vs reality"
28. "Main ne 7 din try kiya"
29. "Ek sawal…"
30. "Part 2 aa gaya"
"""

PRODUCTS = [
    dict(id=1, slug="ai-content-creator-course", name="AI Content Creator Course", cat="course", fmt="pdf", price=2990, mrp=5990, badge="Start here",
         tagline="8 modules: niche se pehli earning tak — AI ke saath.",
         desc="The main course workbook: niche, ideas, hooks & scripts, making reels with AI, CapCut editing, posting & growth, honest earning options and a 30-day challenge — every module with an action step.",
         outcomes=["Clear niche and page plan", "20+ reels in 30 days", "Know which numbers to improve"],
         includes=["8 modules + action steps", "AI tools table", "Earning options table", "Quality checklist"], content=COURSE),
    dict(id=2, slug="100-reel-ideas", name="100 Reel Ideas (Pakistan)", cat="ideas", fmt="pdf", price=990, mrp=1990, badge="Bestseller",
         tagline="Tech, food, study, money, lifestyle aur business — 100 ideas.",
         desc="100 reel ideas written for Pakistani audiences across 7 groups, including 15 proven formats you can reuse in any niche.",
         outcomes=["Never stuck for ideas", "Ideas in 6 niches", "15 reusable formats"],
         includes=["85 topic ideas", "15 formats"], content=IDEAS),
    dict(id=3, slug="reel-script-templates", name="Reel Script Templates + 30 Hooks", cat="ideas", fmt="docx", price=1290, mrp=2490,
         tagline="7 editable scripts aur 30 hooks — Roman Urdu.",
         desc="Editable Word templates for list, tutorial, myth vs fact, storytime, before/after, POV and review reels, plus a 30-hook bank.",
         outcomes=["Script in 10 minutes", "Clear hook → value → CTA", "Consistent series"],
         includes=["7 script templates", "30 hooks"], content=None),
    dict(id=4, slug="creator-prompt-pack", name="ChatGPT Prompt Pack for Creators", cat="make", fmt="pdf", price=1290, mrp=2490, badge="AI",
         tagline="20 prompts: ideas, scripts, captions, voice, growth, clients.",
         desc="Copy-paste prompts for ChatGPT/Gemini/Claude tuned for Pakistani creators — niche research, hooks, scripts, captions, Urdu rewriting, analytics review and client proposals.",
         outcomes=["Scripts in minutes", "Natural Roman Urdu", "Data-based next steps"],
         includes=["20 prompts in 6 groups"], content=PROMPTS),
    dict(id=5, slug="ai-voiceover-guide", name="AI Voice-over Guide (Urdu + English)", cat="make", fmt="pdf", price=990, mrp=1990,
         tagline="Apni awaz ya AI voice — clear, natural, safe.",
         desc="Three voice-over options compared, phone recording tips, writing scripts for AI voices, a CapCut workflow and the rules for voices and consent.",
         outcomes=["Clean voice-overs at home", "Natural AI voices", "No voice-cloning trouble"],
         includes=["Options table", "Recording tips", "CapCut workflow", "Rules checklist"], content=VOICE),
    dict(id=6, slug="capcut-ai-editing-playbook", name="CapCut + AI Editing Playbook", cat="make", fmt="pdf", price=1290, mrp=2490,
         tagline="10-step edit jo retention badhaye.",
         desc="One-time setup, a 10-step editing process, retention tricks, AI features to try, safe zones and an editing checklist.",
         outcomes=["Faster edits", "Higher watch time", "Professional captions"],
         includes=["10-step edit", "Retention tricks table", "Safe zones", "Checklist"], content=CAPCUT),
    dict(id=7, slug="content-analytics-tracker", name="Content Calendar & Analytics Tracker", cat="grow", fmt="xlsx", price=1290, mrp=2490, badge="Popular",
         tagline="Watch %, engagement, follows per 1k views — aur verdict.",
         desc="Spreadsheet log for every reel with automatic watch %, engagement %, follows per 1,000 views and a Repeat / Iterate / New hook verdict, plus a weekly summary.",
         outcomes=["See what actually works", "Repeat your best formats", "Weekly growth numbers"],
         includes=["Reels log (120 rows)", "Auto verdict", "Weekly summary"], content=analytics),
    dict(id=8, slug="faceless-page-blueprint", name="Faceless Page Blueprint", cat="ideas", fmt="pdf", price=1490, mrp=2990,
         tagline="Chehra dikhaye bina page grow karo — 10 formats.",
         desc="10 faceless formats, page setup, a weekly content system and the rules that keep faceless pages original and monetisable.",
         outcomes=["Pick a faceless format", "Weekly posting system", "Avoid reused-content penalties"],
         includes=["10 formats", "Page setup", "Weekly system table", "Rules checklist"], content=FACELESS),
    dict(id=9, slug="brand-deal-rate-calculator", name="Brand Deal Rate Calculator", cat="grow", fmt="xlsx", price=990, mrp=1990,
         tagline="Kitna charge karun? Views + engagement se rate.",
         desc="Calculates a starting reel rate from your average views, engagement and niche, plus story bundles, usage rights, monthly packages and your minimum — with a deals log.",
         outcomes=["Confident pricing", "Package and usage-rights rates", "Track advances and balances"],
         includes=["Rate calculator", "Deals log"], content=rate_calc),
    dict(id=10, slug="media-kit-template", name="Media Kit Template", cat="grow", fmt="docx", price=990, mrp=1990,
         tagline="Brands ko bhejne wala professional media kit.",
         desc="Editable media kit: about, audience table, past collaborations, services & rates, terms and contact.",
         outcomes=["Look professional to brands", "Clear rates and terms", "Faster deals"],
         includes=["Media kit layout", "Rates table", "Terms"], content=None),
    dict(id=11, slug="content-service-kit", name="Content Service Kit for Local Businesses", cat="grow", fmt="docx", price=1990, mrp=3990,
         tagline="Restaurants, salons, shops ke liye reels bana kar do.",
         desc="Example packages, pitch message, discovery questions, a short proposal and a delivery checklist to sell reels as a service in your city.",
         outcomes=["Pitch your first client", "Clear packages", "Deliver professionally"],
         includes=["Package table", "Pitch message", "Proposal", "Delivery checklist"], content=None),
    dict(id=12, slug="30-day-creator-challenge", name="30-Day Creator Challenge", cat="course", fmt="xlsx", price=990, mrp=1990,
         tagline="Roz ka task — 16 reels, media kit aur pehle pitches.",
         desc="A daily plan with dates, time estimates and progress tracking that turns the course into action.",
         outcomes=["Daily accountability", "16 reels in 30 days", "First pitches sent"],
         includes=["30 daily tasks", "Auto dates", "Progress total"], content=challenge),
]

_DOCX = {"reel-script-templates": ("Reel Script Templates + 30 Hooks", SCRIPTS), "media-kit-template": ("Media Kit Template", MEDIA_KIT),
         "content-service-kit": ("Content Service Kit for Local Businesses", CLIENT_KIT)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Clipmint Creator Pass", tagline="Course + 11 tools — ideas, AI voice, editing, analytics, brand deals aur client kit.",
              price=6999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Creator Pass: course + 11 tools [[Rs 6,999]]",
    kicker="AI content creator course · Urdu + English",
    h1=("AI se content banao.", "Creator bano."),
    lead="Reels, AI voice-overs, CapCut editing, faceless pages aur brand deals — ek course aur 11 tools mein, [[Pakistani audience]] ke liye.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["ai-content-creator-course", "content-analytics-tracker", "100-reel-ideas"],
    how_title="Seekho. Banao. Grow karo.",
    steps=[("Course parho", "8 short modules — har ek ke baad ek action step."),
           ("AI se banao", "Ideas, scripts, voice-over aur editing ke ready tools."),
           ("Track & earn", "Analytics tracker, media kit aur rate calculator se grow karo.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, ideas & scripts, make with AI, grow & earn — click karo aur andar dekho.",
    bundle_points=["AI Content Creator Course", "All 11 tools (PDF, Excel, Word)", "Content Service Kit for clients", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Kya mujhe chehra dikhana hoga?", "Nahi. Faceless Page Blueprint mein 10 formats hain jin mein chehra zaroori nahi."),
         ("Kaunse tools chahiye?", "Smartphone, CapCut (free) aur ChatGPT/Gemini (free). Baqi tools optional hain."),
         ("Kya earning guarantee hai?", "Nahi — koi honest course guarantee nahi de sakta. Hum system aur tools dete hain; results aap ki consistency aur niche par depend karte hain."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par — usually kuch minutes mein."),
         ("Payment kaise?", "JazzCash, Easypaisa ya bank transfer. Details WhatsApp par."),
         ("Course kis zabaan mein hai?", "Roman Urdu + simple English — jaise hum roz baat karte hain.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Creator Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Creator Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Creator Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Clipmint ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="AI se [[content creator]] bano.", sub="Course + 11 tools: reels, AI voice, CapCut, faceless pages, brand deals.",
         covers=["ai-content-creator-course", "100-reel-ideas", "capcut-ai-editing-playbook"]),
    dict(slug="reel-formula", kind="quote", head="Har reel ka [[formula]]", size=96,
         quote="Hook   (0–2s)  → rok lo\nValue  (3–25s) → kaam ki baat\nCTA    (last 3s) → save / follow", sub="Scripts aur 30 hooks [[ready]] hain.",
         covers=["reel-script-templates", "creator-prompt-pack"]),
    dict(slug="faceless", kind="list", head="Chehra dikhaye [[bina]] — 5 formats", size=82,
         rows=[("Screen recording", "AI tools, apps tutorials"), ("Text + B-roll", "Verified facts"), ("Hands only", "Cooking, crafts, unboxing"),
               ("Voice-over story", "Original scripts"), ("AI avatar", "Disclose AI")]),
    dict(slug="myth", kind="myth", dark=False, head="Creator [[myth]]", myth="Viral hone ke liye mehnga phone chahiye", fact="Hook, value aur consistency — phone kaafi hai"),
    dict(slug="tools-fan", kind="covers", head="Ideas se [[earning]] tak", covers=["creator-prompt-pack", "ai-voiceover-guide", "brand-deal-rate-calculator"],
         sub="Prompt pack, voice guide, rate calculator — sab ready."),
    dict(slug="numbers", kind="compare", dark=False, head="Andaza vs [[data]]", left="Bina tracker", right="Clipmint tracker",
         rows=[("'Ye reel kyun nahi chali?'", "Watch % + verdict"), ("Random posting", "Repeat best formats"), ("Follows ka pata nahi", "Follows per 1k views"),
               ("Brand ko kya rate?", "Rate calculator")]),
    dict(slug="earn", kind="list", head="Content se earning ke [[5 raaste]]", size=80,
         rows=[("Brand deals", "Media kit + rates"), ("Local business reels", "Service kit"), ("YouTube Partner Program", "1k subs + watch hours"),
               ("Affiliate", "Honest reviews + disclosure"), ("Facebook monetisation", "Eligibility check karo")]),
    dict(slug="challenge", kind="hero", tag="30-DAY CHALLENGE", head="30 din. [[16 reels]]. Pehle pitches.", sub="Roz ka task, time aur progress — sab planned.",
         covers=["30-day-creator-challenge", "content-analytics-tracker", "media-kit-template"]),
    dict(slug="creator-pass", kind="offer", tag="CREATOR PASS", head="Course + 11 tools, [[ek]] price", sub="Instant WhatsApp delivery"),
]
CAPTIONS = [
    "Content creator banna hai lekin camera, editing aur ideas ka masla? 🎬\nClipmint: AI content creator course + 11 tools — Roman Urdu + English.\nWhatsApp 0314-7352474 · DM \"COURSE\"\n#contentcreator #aitools #reels #pakistan",
    "Har viral reel ka ek formula hota hai: Hook → Value → CTA.\nSave karo aur next reel mein try karo 📌\n#reelstips #capcut #contentcreation",
    "Chehra nahi dikhana? Koi masla nahi.\n5 faceless formats — poore 10 Faceless Page Blueprint mein.\n#facelesscontent #youtubeshorts",
    "Mehnga phone ≠ viral reel.\nHook, value aur consistency sab se zyada matter karti hai.\nAgree? 👇\n#creatortips",
    "Ideas se earning tak — prompt pack, AI voice guide, rate calculator.\nKaunsa tool pehle chahiye? Comment karein.\n#clipmint #aitools",
    "Andaze se nahi, data se grow karo 📊\nTracker har reel ka watch %, engagement aur follows per 1k views nikalta hai.\n#instagramgrowth #analytics",
    "Content se earning ke 5 raaste — honest version (koi guarantee nahi, sirf system).\nKaunsa aap try kar rahe ho?\n#earnonline #brandDeals",
    "30-Day Creator Challenge: roz ka ek task. 30 din mein 16 reels, media kit aur pehle business pitches.\nKaun join kar raha hai? 🙋\n#30daychallenge #contentcreator",
    "Creator Pass: course + 11 tools — Rs 6,999 (value Rs 33,880).\nJazzCash/Easypaisa/Bank · instant delivery\nWhatsApp 0314-7352474\n#clipmint",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok. Post 1 launch day, phir roz ek. Har post ko 15-sec reel mein bhi convert karo (screen recording ya voice-over). "
                "Stories roz: polls, behind-the-scenes, student questions. Pehle ghante mein har comment ka jawab.")

ADS = [
    dict(slug="course", kind="product", product="ai-content-creator-course", tag="COURSE", head="AI se [[creator]] bano", cta="Order now"),
    dict(slug="creator-pass", kind="offer", tag="CREATOR PASS", head="Course + 11 tools. [[Rs 6,999]]", sub="Roman Urdu + English · WhatsApp delivery"),
    dict(slug="no-face", kind="hero", tag="NO FACE NEEDED", head="Bina chehra dikhaye [[page grow]] karo.", sub="10 faceless formats + weekly system. Rs 1,490.",
         covers=["faceless-page-blueprint", "ai-voiceover-guide", "100-reel-ideas"]),
    dict(slug="ideas", kind="product", product="100-reel-ideas", dark=False, head="100 ideas. [[Rs 990]].", cta="Get ideas"),
    dict(slug="prompts", kind="product", product="creator-prompt-pack", head="ChatGPT se [[scripts]]", cta="Get prompts"),
    dict(slug="client-kit", kind="product", product="content-service-kit", dark=False, head="Local businesses ke liye [[reels]] banao", cta="Get kit"),
    dict(slug="why-flop", kind="list", head="Reels kyun [[nahi]] chalti?", size=90,
         rows=[("Hook weak", "30 hooks + scripts"), ("Editing slow", "CapCut playbook"), ("Data nahi dekhte", "Analytics tracker")],
         covers=["reel-script-templates", "capcut-ai-editing-playbook", "content-analytics-tracker"]),
    dict(slug="voice", kind="product", product="ai-voiceover-guide", head="Awaz [[clear]], reel [[pro]]", cta="Get guide"),
    dict(slug="tracker", kind="product", product="content-analytics-tracker", dark=False, head="Kaunsi reel [[repeat]] karun?", cta="Get tracker"),
]
AD_COPY = [
    ("Reels, AI voice-over, CapCut, faceless pages aur brand deals — 8 modules, Roman Urdu + English. Rs 2,990.", "AI Content Creator Course", "Send WhatsApp message"),
    ("Course + 11 tools: ideas, scripts, prompts, voice, editing, analytics, media kit, client kit. Rs 6,999.", "Clipmint Creator Pass", "Send WhatsApp message"),
    ("Chehra dikhana zaroori nahi. 10 faceless formats + weekly content system.", "Faceless Page Blueprint — Rs 1,490", "Send WhatsApp message"),
    ("Ideas khatam? 100 reel ideas Pakistani audience ke liye + 15 formats.", "100 Reel Ideas — Rs 990", "Send WhatsApp message"),
    ("20 prompts: ideas, hooks, scripts, captions, Urdu rewrite, analytics review.", "ChatGPT Prompt Pack for Creators", "Send WhatsApp message"),
    ("Restaurants, salons, shops — sab ko reels chahiye. Packages, pitch, proposal ready.", "Content Service Kit", "Send WhatsApp message"),
    ("Reels na chalne ki 3 wajah: weak hook, slow editing, data na dekhna. Teeno ka fix.", "Fix your reels", "Learn more"),
    ("Apni awaz ya AI voice — clear, natural aur safe voice-overs CapCut mein.", "AI Voice-over Guide — Rs 990", "Send WhatsApp message"),
    ("Har reel ka watch %, engagement aur follows per 1k views — aur Repeat/Iterate verdict.", "Content Analytics Tracker", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 18–35, Advantage+ audience. Rs 1,500–3,000/day; start with ads 01, 02, 03, 07. "
           "Turn off ads with CTR < 0.8% after ~Rs 1,500. No income claims — the copy promises skills and tools, not earnings.")

RESEARCH_SUMMARY = ("**Why this niche:** AI-video and content-creation courses are being sold widely to Pakistani learners in Urdu and English — e.g. Codanics' Urdu "
                    "'AI Ka Chilla 2026' (includes design & video creation), Saylani's 4-month 'Video Content Creation With AI', IUB's AI-based video editing course, "
                    "and several Urdu/AI content courses on Udemy. Clipmint packages that demand into a short course + practical tools sold on WhatsApp.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Creator Pass), quick replies, labels.
3. **Delivery** — after payment send files from `01-Products` (or a Google Drive link).
4. **Socials** — Instagram, Facebook, TikTok, YouTube: profile picture + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 03, 07 (see `Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day.
6. **Proof content** — make your own reels using the course (the best ad for a creator course is your own page)."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no conflicting brand for 'Clipmint' (only an unrelated hobby web-app project); do a trademark check.\n"
              "- Domain clipmint.pk and handles not purchased.\n"
              "- Platform monetisation rules (Facebook, TikTok) change and vary by country — the course tells buyers to check eligibility.\n"
              "- Market evidence: course listings (Codanics, Saylani, IUB, Udemy) show supply and interest, not verified sales numbers.")
