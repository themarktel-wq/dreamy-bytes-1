"""Setup 01 (replacement) — Gigcraft (Pakistan): AI freelancing course — sell AI-powered services on Fiverr & Upwork (Roman Urdu + English)."""
import filegen

BRAND = dict(
    name="Gigcraft", wordmark="gigcraft", domain="gigcraft.pk", market="local",
    tagline="AI se freelancing — Fiverr aur Upwork par AI services becho",
    promise="An AI freelancing course and toolkit for Pakistan: 25 AI service blueprints, gig and proposal templates, AI tool stack, delivery prompts, pricing calculator, income tracker, client scripts, portfolio kit and account/payment/tax guidance.",
    name_story="'Gig' (freelance work) + 'craft' (skill done well) — premium English name for skilled, AI-powered freelancing.",
    primary="#4F46E5", accent="#F472B6", highlight="#FCD34D", ink="#111827", paper="#F8F7FF", soft="#E0E7FF",
    display_font="Urbanist", whatsapp="923147352474", handle="@gigcraft.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="AI se [[freelancing]], sahi tareeqe\u00a0se",
    banner_sub="Course + 11 tools · 25 AI services · gigs · proposals · pricing",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "gigs": "Gigs & Portfolio", "tools": "AI Tools", "clients": "Clients & Money"}
CAT_STYLE = {"course": ("#111827", "#FFFFFF", "#FCD34D"), "gigs": ("#4F46E5", "#FFFFFF", "#FCD34D"),
             "tools": ("#F472B6", "#111827", "#FFFFFF"), "clients": ("#E0E7FF", "#111827", "#4F46E5")}

COURSE = """
# Course ka naqsha
9 modules, har module ke end par **action step**. Goal: ek AI-powered service choose karna, portfolio banana, Fiverr gig aur Upwork profile live karna, aur pehle orders professional tareeqe se deliver karna.

> Aapko chahiye: laptop, achha internet, ChatGPT/Claude/Gemini ka free ya paid account, aur roz 2–3 ghante. English likhna-parhna basic level ka kaafi hai — AI is mein bhi madad karta hai.

## Module 1 — AI freelancing kya hai (aur kya nahi)
- Clients **AI nahi khareedte** — woh **result** khareedte hain: video edit, product photos, chatbot, blog, presentation. AI aapko **tez aur sasta** deliver karne deta hai.
- Jo kaam bikta hai: AI + aapki skill + quality check. Sirf "ChatGPT ka output copy-paste" nahi bikta — aur platform rules bhi todta hai agar client ko dhoka ho.
- Fiverr aur Upwork dono AI services ki categories aur demand dikha rahe hain (Fiverr ne AI tools aur "AI services" khud promote kiye hain).

**Action:** Apni 3 maujooda skills likho (design, writing, editing, English, Excel...) — AI unhe kaise tez karega?

## Module 2 — Service choose karo (25 blueprints se)
**25 AI Service Blueprints** mein har service ka: client kaun, kya deliver hota hai, tools, time, starter packages. Choose karne ka formula:
| Sawal | Score 1–5 |
|---|---|
| Demand (Fiverr/Upwork search mein kitne results/requests) | |
| Meri maujooda skill se match | |
| AI kitna time bachata hai | |
| Portfolio jaldi ban sakta hai | |
| Competition mein farq dikha sakta hoon | |

**Action:** 2 services choose karo — ek main, ek backup.

## Module 3 — AI tool stack set karo
**AI Tool Stack Guide** se apni service ke tools: free plans se shuru, commercial use terms check. **Prompt Pack** se delivery prompts save karo.

**Action:** Apni service ka ek sample project AI tools se banao.

## Module 4 — Portfolio (bina client ke)
- **Portfolio Builder Kit:** 5 sample projects jo asli lagte hain (fictional brands ke liye — kabhi kisi real brand ka naam use karke "client work" mat kaho).
- Har sample ka chhota case study: masla → kya kiya → result.
- Behance, Google Drive folder ya simple Notion page par lagao.

**Action:** 3 samples ready.

## Module 5 — Fiverr gig jo bike
- **Gig Listing Templates:** title formula, description, 3 packages, FAQ, tags, gig images.
- Pehle gig ke liye competitive price, clear delivery time, aur kam se kam 3 portfolio images.
- Gig description mein saaf likho ke AI tools use hote hain aur human quality check hota hai — honesty se trust banta hai.

**Action:** Gig publish karo.

## Module 6 — Upwork profile aur proposals
- Profile: niche title ("AI Video Editor for Coaches" — "Freelancer" nahi), overview pehli 2 lines mein client ka result, portfolio, rate.
- **Proposal Templates:** pehli line mein client ke project ki specific baat, 2–3 lines plan, 1 relevant sample, sawal, call to action.
- Roz 3–5 targeted proposals > 20 copy-paste proposals.

**Action:** Profile complete + 10 proposals.

## Module 7 — Pricing aur munafa
- **Pricing & Profit Calculator:** platform fee, withdrawal charges, tools ka kharcha aur aapka time → asli munafa per order aur per ghanta.
- Start: market se thoda kam, 5–10 reviews ke baad price barhao.

## Module 8 — Delivery aur client communication
- **Client Communication Scripts:** inquiry reply, requirements, update, revision, delay, delivery, review request, upsell.
- **Platform rules:** Fiverr/Upwork par payment aur baat-cheet platform ke andar — off-platform payment maangna account ban karwa sakta hai.
- **Order & Income Tracker** mein har order, fee aur PKR income likho.

## Module 9 — Payments, tax aur scale
- **Account Safety, Payments & Tax Guide:** account safety, withdrawals (Payoneer/bank), filer status, record rakhna.
- Scale: reviews → price barhao → 2nd service → repeat clients → chhoti team.

---
# Honest baat
- Pehla order aane mein hafte ya mahine lag sakte hain — consistency aur quality se farq padta hai.
- Hum kisi earning ki guarantee nahi dete. Course process aur tools deta hai.
- AI output hamesha check karo — galti aapki reputation par aati hai, AI ki nahi.
"""

SERVICES = """
# 25 AI Service Blueprints
Har blueprint: **client kaun · kya deliver · tools · time · starter packages (Basic / Standard / Premium)**. Packages misaal hain — apne market research ke hisaab se price rakho.

## Video & audio (6)
**1. AI Short-form Video Editing (Reels/TikTok/Shorts)**
Client: coaches, podcasters, brands · Deliver: long video → captioned shorts · Tools: CapCut, Opus Clip-type clippers, Descript · Time: 1–2 h per 5 clips
Packages: 3 clips / 7 clips / 15 clips + hooks & thumbnails

**2. Faceless YouTube Video Production**
Client: channel owners · Deliver: script edit, voiceover, visuals, edit · Tools: ChatGPT/Claude, ElevenLabs-type voice, stock + AI visuals, CapCut/Premiere · Time: 4–8 h per video
Packages: 5 min / 8 min / 12 min with thumbnail

**3. AI Voiceover (English/Urdu)**
Client: explainer videos, ads, e-learning · Deliver: clean audio files · Tools: AI voice tools + editing · Time: 30–60 min
Packages: 100 words / 300 / 1,000 + revisions

**4. Podcast Clean-up & Show Notes**
Deliver: noise removal, cuts, transcript, show notes, 3 clips · Tools: Descript/Adobe Podcast-type tools, ChatGPT

**5. UGC-style AI Video Ads**
Deliver: AI presenter ads (honest, no fake testimonials) · Tools: HeyGen/Creatify-type tools, CapCut

**6. Video Subtitles & Translation**
Deliver: SRT files, burned-in captions, translated subtitles (human-checked) · Tools: Whisper-based tools, CapCut

## Design & images (6)
**7. AI Product Photos for E-commerce**
Deliver: white background + lifestyle scenes from client's real product photos · Tools: background removal, AI scene generation, Photoshop/Canva

**8. YouTube Thumbnails**
Deliver: 2–3 options per video · Tools: Photoshop/Canva + AI backgrounds

**9. Social Media Post Design (monthly)**
Deliver: 12–30 branded posts · Tools: Canva + AI copy + AI images

**10. Presentation / Pitch Deck Design**
Deliver: 10–20 slides from client notes · Tools: PowerPoint/Google Slides/Canva + AI drafting

**11. Logo & Brand Kit (AI-assisted concepts, human-finished)**
Deliver: concepts → vector logo, colours, fonts · Tools: Illustrator/Figma; AI only for idea exploration

**12. Book Covers & Ebook Design**
Deliver: cover + interior layout · Tools: Canva/InDesign + AI imagery (check licence)

## Writing & content (6)
**13. SEO Blog Writing (AI-assisted, human-edited)**
Deliver: researched, fact-checked articles · Tools: ChatGPT/Claude + SEO tools · Note: disclose AI-assisted workflow if client asks; never pass off unedited AI text

**14. Product Descriptions for Shopify/Amazon/Daraz**
Deliver: 10–50 descriptions with benefits, specs, SEO

**15. Email Sequences & Newsletters**
Deliver: welcome/abandoned-cart sequences, weekly newsletters

**16. Resume, Cover Letter & LinkedIn Profile**
Deliver: ATS-friendly CV, LinkedIn headline/about · Tools: AI drafting + human editing

**17. Social Media Management (AI-assisted)**
Deliver: monthly calendar, captions, scheduling, basic replies

**18. Ad Copy for Meta/Google**
Deliver: angles, primary texts, headlines, variations

## Automation & tech (5)
**19. AI Chatbot Setup (website/WhatsApp)**
Deliver: knowledge-base bot, testing, hand-off · Tools: no-code chatbot platforms

**20. Zapier/Make Automations**
Deliver: lead capture → CRM → email, form → sheet, etc.

**21. AI Data Entry & Document Extraction**
Deliver: PDFs/invoices → clean spreadsheet, checked · Tools: AI extraction + Excel/Sheets

**22. Excel/Google Sheets Dashboards with AI formulas**
Deliver: dashboards, formulas, automation

**23. Notion/ClickUp Workspace Setup**
Deliver: templates, dashboards, SOPs (AI-drafted, human-structured)

## Business support (2)
**24. AI Research & Market Reports**
Deliver: competitor research, summaries, slide decks · Note: all facts verified with sources

**25. Virtual Assistant with AI**
Deliver: inbox management, scheduling, research, documents

---
# Choosing table
| # | Service | Skill needed | AI time-saving | Portfolio speed |
|---|---|---|---|---|
| 1 | Short-form editing | Medium | High | Fast |
| 7 | AI product photos | Medium | High | Fast |
| 13 | SEO blogs | Writing | High | Fast |
| 19 | Chatbot setup | Low-medium | High | Medium |
| 21 | Data extraction | Low | High | Fast |
| 10 | Presentations | Design basics | Medium | Fast |
"""

TOOLS = """
# AI Tool Stack Guide
Tools change fast — ye guide **types of tools** aur examples deti hai. Har tool ke current plans aur **commercial use terms** khud check karo. Hum kisi tool ke affiliate nahi.

## Har freelancer ke liye (core)
| Kaam | Tool type | Examples | Free start? |
|---|---|---|---|
| Writing, research, ideas | Chat AI | ChatGPT, Claude, Gemini | Haan |
| Grammar & tone | Writing assistant | Grammarly, LanguageTool | Haan |
| Design | Online design | Canva | Haan |
| Files & delivery | Cloud storage | Google Drive | Haan |
| Screen recording | Recorder | Loom, OBS | Haan |

## Service ke hisaab se
| Service | Tool types | Examples |
|---|---|---|
| Short-form video | Editor, auto-captions, AI clipping | CapCut, Descript, Opus Clip-type tools |
| Voiceover | AI voice | ElevenLabs-type tools |
| AI video presenters | Avatar video | HeyGen, Synthesia, Creatify-type tools |
| Product photos | BG removal, AI scenes | Canva, Photoshop (Generative Fill), Photoroom-type tools |
| Images | Image generation | Midjourney, ChatGPT images, Ideogram, Firefly |
| Thumbnails | Design + AI backgrounds | Photoshop, Canva |
| Writing/SEO | Chat AI + SEO tools | ChatGPT/Claude + keyword tools |
| Chatbots | No-code bot platforms | Chatbase, AiSensy-type platforms |
| Automation | Workflow tools | Zapier, Make, n8n |
| Data extraction | AI + spreadsheets | ChatGPT/Claude file upload + Sheets/Excel |

## Kharcha control
- Free plans se portfolio banao; pehle 2–3 orders ke baad paid plan lo.
- Har tool ka monthly kharcha **Pricing & Profit Calculator** mein daalo.
- Annual plans tab lo jab service confirm ho.

## Rules
[ ] Client ka data sirf zaroori tool mein — sensitive files public AI tools mein upload karne se pehle client se poocho
[ ] AI images/video ke commercial rights check
[ ] Music/stock licensed
[ ] Kisi real insaan ki AI aawaz/chehra bina ijazat nahi
"""

PROMPTS = """
# AI Prompt Pack for Freelancers — 40 prompts
[Brackets] badlo. Har output check karo — client ko jo jata hai uski zimmedari aapki hai.

## Gig & profile (8)
1. "Mera service [service] hai, target client [client]. Fiverr gig ke 10 titles do (80 characters se kam), search keywords ke saath."
2. "Is gig ke liye description likho: client ka masla, meri service, process, kya milega, kyun main. 1,000 characters se kam: [details]."
3. "3 packages (Basic/Standard/Premium) design karo for [service] — deliverables, revisions, delivery time."
4. "Gig FAQ ke 6 sawal-jawab likho jo clients aksar poochte hain."
5. "Upwork profile title (70 characters) aur overview likho — pehli 2 lines client ke result ke baare mein: [skills, service]."
6. "Mere portfolio samples ke liye 3 chhote case studies likho: masla → kya kiya → nateeja: [details]."
7. "Gig ke liye 5 tags suggest karo jo buyers search karte hain."
8. "Ye gig description ko Fiverr rules ke mutabiq check karo — koi misleading claim ya off-platform contact to nahi: [paste]."

## Proposals (8)
9. "Ye job post parho aur proposal likho (120–150 words): pehli line mein unka specific masla, 3 step plan, 1 relevant sample, ek sawal: [paste job]."
10. "Is job ke liye 3 smart sawal likho jo dikhayein ke maine post dhyan se parhi."
11. "Is proposal ko chhota aur zyada specific banao: [paste]."
12. "Is job ka scope, time aur fair fixed price estimate karo, assumptions likho: [paste]."
13. "Client ne reply kiya: [paste]. Professional jawab likho jo next step (call/milestone) tak le jaye."
14. "Ye job post red flags ke liye check karo (scam, unpaid test, off-platform payment): [paste]."
15. "Mere Upwork profile ke liye 3 specialized profile titles suggest karo."
16. "Interview ke 10 aam sawal aur mere jawab draft karo for [service]."

## Delivery (14)
17. **Video:** "Is transcript se 5 best 30–45 second clips choose karo, har ek ka hook aur caption: [paste]."
18. **Video:** "Is YouTube script ko voiceover ke liye rewrite karo — chhote jumle, pauses: [paste]."
19. **Design:** "Is brand ke liye 30 social post ideas aur captions: [brand info]."
20. **Design:** "Product photo ke liye 5 lifestyle scene prompts: [product, audience]."
21. **Thumbnail:** "Is video ke liye 5 thumbnail concepts — object, 3–4 words text, emotion: [title]."
22. **Writing:** "Is keyword par blog outline: H2/H3, FAQs, examples: [keyword]."
23. **Writing:** "Ye draft human aur specific banao, facts change na karo, [SOURCE] lagao jahan proof chahiye: [paste]."
24. **Writing:** "10 product descriptions likho: benefits, specs, SEO keyword: [products]."
25. **CV:** "Is CV ko ATS-friendly banao, achievements numbers ke saath: [paste]."
26. **Chatbot:** "Is business info se 40 FAQ sawal-jawab banao: [paste]."
27. **Data:** "Is PDF text se ye fields table mein nikaalo, missing ho to blank: [fields] [paste]."
28. **Automation:** "Client ka process ye hai: [describe]. Zapier/Make workflow ke steps design karo."
29. **Presentation:** "In notes se 12-slide deck outline: har slide ka title, 3 bullets, visual idea: [paste]."
30. **QA:** "Is deliverable ko client ki requirements se compare karo aur kami batao: [requirements] [deliverable]."

## Communication (10)
31. "Order shuru hone par client ko welcome message aur requirements checklist."
32. "Client ko progress update — kya ho gaya, kya baaki, kab tak."
33. "Delivery message: kya deliver kiya, kaise use karein, revision kaise maangein."
34. "Revision request ka polite jawab — scope ke andar/bahar ki wazahat ke saath: [request]."
35. "Delay ki honest maafi + naya time: [reason]."
36. "Naraz client ko calm jawab jo masla hal kare: [message]."
37. "Review maangne ka natural message (bina pressure)."
38. "Repeat client ko next service ka suggestion (upsell) — helpful, pushy nahi."
39. "Scope creep par jawab: extra kaam ke liye custom offer."
40. "Order cancel request ka professional jawab: [situation]."
"""

GIG_TEMPLATES = """
# Gig Listing Templates (Fiverr)

## Title formulas (80 characters se kam)
- I will [deliver result] using AI for your [client type]
- I will create [N] [deliverable] for your [platform]
- I will [service] with fast delivery and [unique point]
Misaal: "I will edit 10 viral short videos with captions for your podcast"

## Description template
**[Hook — client ka masla]**
Long videos se short clips banana time leta hai? Main aapke podcast/video ko scroll-stopping Reels, Shorts aur TikToks mein badalta hoon.

**What you get**
- [N] edited clips (9:16), captions, hooks
- [Extras]

**My process**
1. Aap video bhejein
2. Main best moments choose karta hoon (AI-assisted + manual check)
3. Edit, captions, music
4. Delivery + revisions

**Why me**
- [Specific skill/experience/sample]
- Every deliverable is human-checked for quality

**Before ordering**
Please message me with your video length and goal.

## Packages table
| | Basic | Standard | Premium |
|---|---|---|---|
| Name | Starter | Growth | Pro |
| Deliverables | | | |
| Revisions | 1 | 2 | 3 |
| Delivery | 3 days | 3 days | 5 days |
| Extras | | | Source files |
| Price | | | |

## FAQ template
- **What do you need from me?** [files, brand info]
- **Do you use AI?** Yes, AI tools speed up parts of the work; every output is edited and checked by me.
- **Can you deliver faster?** [Extra fast delivery option]
- **Do I own the work?** Yes, after payment — note any tool licence limits.

## Gig images
| Image | Content |
|---|---|
| 1 (main) | Clear result + 3–5 words benefit |
| 2 | Before/after or sample grid |
| 3 | Process / what you get |
Size 1280 × 769, readable on mobile, no false badges or fake reviews.

## Gig checklist
[ ] Title has the main keyword
[ ] 3 packages with clear differences
[ ] Portfolio images are my own samples
[ ] No contact details or off-platform requests
[ ] Requirements form filled
"""

PROPOSALS = """
# Upwork Proposal Templates

## Structure (120–150 words)
1. **First line:** their specific problem/goal (from the job post)
2. **Plan:** 3 short steps
3. **Proof:** one relevant sample + result
4. **Question:** one smart question
5. **CTA:** "Happy to start with a small milestone."

## Template 1 — Short-form video
"Hi [Name], you want your [podcast/webinar] turned into short clips that bring new viewers — I can help.
Plan: 1) pick the 5 strongest moments, 2) edit with hooks, captions and branded style, 3) deliver in 9:16 with 2 caption styles to test.
Here's a similar sample: [link].
Quick question: which platform matters most right now — Reels, Shorts or TikTok?
Happy to start with a first batch of 3 clips as a milestone."

## Template 2 — AI product photos
"Hi [Name], for your [product] listings you need clean white-background images plus lifestyle shots that match your brand.
Plan: retouch your real product photos, create 3 lifestyle scenes, export in marketplace sizes.
Sample: [link]. Do you have brand colours I should follow?"

## Template 3 — SEO content
"Hi [Name], you need [N] articles that rank for [topic] and read naturally.
Plan: keyword + outline for approval, researched draft with sources, on-page SEO.
Sample: [link]. Which 2 keywords matter most?"

## Template 4 — Chatbot / automation
"Hi [Name], you want enquiries answered instantly without missing leads.
Plan: map your FAQs, build the bot on [platform], test 30 questions, hand-off to your team.
Sample flow: [link]. How many enquiries do you get per day?"

## Template 5 — Data extraction
"Hi [Name], you have [N] PDFs/invoices that need to become a clean spreadsheet.
Plan: set up extraction, check every row, deliver a validated sheet with a summary.
Can you share 2 sample files so I can confirm the fields?"

## Follow-up after interview
"Thanks for the call, [Name]. As discussed: [scope], [timeline], [price/milestones]. I'll start as soon as the contract is sent."

## Red flags (skip these jobs)
| Red flag | Kyun |
|---|---|
| Payment outside Upwork / Telegram/WhatsApp pe aao | Policy violation + scam risk |
| "Free test task" jo asal kaam hai | Unpaid work |
| Check/cash advance | Scam |
| Bohot vague post, koi history nahi | Waqt zaya |
"""

SCRIPTS = """
# Client Communication Scripts
Platform ke andar baat karo. Phone/WhatsApp/email maangna ya dena Fiverr par mana hai (jab tak platform allow na kare).

## Inquiry reply
"Hi [Name], thanks for reaching out! I'd be happy to help with [project]. To give you an exact offer, could you share: 1) [detail], 2) [detail], 3) your deadline? I'll send a custom offer right after."

## Custom offer note
"Here's a custom offer for [scope]: [deliverables], [revisions], delivery in [days]. If anything should change, let me know before accepting."

## Requirements reminder
"Hi [Name], to start your order I need [files/info]. Once received, I'll deliver by [date]."

## Progress update
"Quick update: [done]. Next: [next step]. On track for [date]."

## Delivery
"Your order is ready! Included: [list]. How to use: [tip]. If you'd like any changes within the scope, just request a revision — happy to adjust."

## Revision (in scope)
"Thanks for the feedback! I'll update [changes] and send the revision by [time]."

## Revision (out of scope)
"Good idea! This goes beyond the original scope ([what was agreed]). I can do it as an extra for [price/time] — shall I send an offer?"

## Delay
"I'm sorry — [honest reason]. The new delivery time is [date]. I'll make sure the quality is worth the wait."

## Unhappy client
"I understand your concern about [issue], and I want this to be right. Here's what I'll do: [fix] by [time]. Does that work for you?"

## Review request
"It was great working with you! If you're happy with the result, a review would mean a lot. If anything isn't perfect, tell me first and I'll fix it."

## Repeat-client upsell
"Since the [service] worked well, would [next service] help? E.g. [specific idea]. Happy to send an offer."

## Rules
| Do | Don't |
|---|---|
| Reply within a few hours | Promise what you can't deliver |
| Confirm scope in writing | Ask for reviews in exchange for discounts |
| Be honest about AI use if asked | Ask for or give off-platform contact/payment |
| Keep files organised | Share one client's work with another without permission |
"""

PORTFOLIO = """
# Portfolio Builder Kit
Bina client ke portfolio: **fictional brands** ke liye realistic samples banao. Kabhi kisi real company ka logo/naam use karke "client project" mat dikhao.

## 5 samples per service
| # | Sample idea | Kyun |
|---|---|---|
| 1 | Aapke target client type ke liye ek "typical" project | Relevance |
| 2 | Before/after (raw → final) | Skill dikhata hai |
| 3 | Ek challenging version (long video, complex data) | Confidence |
| 4 | Ek fast-turnaround sample | Speed |
| 5 | Ek "premium" package level sample | Upsell |

## Case study template
**Project:** [fictional brand], [industry]
**Masla:** [what they needed]
**Kya kiya:** [steps, tools — AI + manual]
**Result:** [deliverables; measurable if real]
**Time:** [hours/days]
**Image/link:** [sample]

## Where to host
- Fiverr gig gallery + Upwork portfolio (main)
- Behance / Dribbble (design)
- Google Drive folder with clean naming (video/writing)
- Simple one-page site or Notion page

## Portfolio checklist
[ ] Har sample high quality, mobile par check
[ ] Fictional brands clearly fictional; no real logos
[ ] AI images/music licence theek
[ ] File names professional (Brand_Service_v1)
[ ] Har sample ke saath 2-line explanation
"""

SAFETY = """
# Account Safety, Payments & Tax Guide
Ye general guidance hai, legal/tax advice nahi. Platform rules aur FBR/bank rules badalte hain — current rules official sources se check karo, aur zaroorat ho to tax advisor se poocho.

## Account safety
[ ] Apne asli naam aur ID se account; ek insaan, ek account
[ ] 2-factor authentication on
[ ] Kabhi account rent/sell/share nahi
[ ] VPN se location change nahi — apni asli location
[ ] Fake reviews, review exchange ya khud order karwana nahi — ban ka sab se tez rasta
[ ] Off-platform payment ya contact nahi maangna
[ ] Client ka kaam kisi aur ko bina batayein outsource nahi (agar platform/client mana kare)

## Payments (Pakistan)
| Option | Notes |
|---|---|
| Payoneer → Pakistani bank | Aam tareeqa; fees aur exchange rate check karo |
| Direct bank transfer (jahan platform allow kare) | Bank ke foreign remittance charges dekho |
| Freelancer digital accounts (banks ke) | Kai banks freelancers ke liye special accounts dete hain — apne bank se poocho |
- Har withdrawal ka record rakho (Order & Income Tracker).
- Paisa hamesha **banking channels** se laao — record tax aur proof ke liye zaroori.

## Tax basics (check current rules)
- **Filer** banna (FBR Active Taxpayer List) aam tor par faida mand hota hai — kam deductions aur documentation.
- IT/IT-enabled services export income ke liye mukhtalif rates/regimes hote hain; freelancers ke liye **PSEB registration** ka option hai — current faide aur rules official websites par check karo.
- Saal bhar ki income, fees aur kharche ka record rakho.

## Scams se bachao
| Scam | Pehchan |
|---|---|
| "Pehle registration fee do" | Asal client paise nahi maangta |
| Telegram/WhatsApp par shift karo | Policy violation + fraud |
| Overpayment/cheque scams | Platform ke bahar payment |
| "Hamara software download karo" | Malware risk |
"""


def pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Pricing & Profit Calculator", [
        dict(name="Per order", intro="Har package ka asli munafa. Platform fee aur withdrawal % apne platform ke current rates se update karo (Fiverr aam tor par 20% leta hai; Upwork ka fee variable hai).",
             headers=["Package", "Platform", "Price (USD)", "Platform fee %", "Withdrawal %", "Tool cost per order (USD)", "Hours", "USD→PKR",
                      "Net (USD)", "Net (PKR)", "PKR per hour", "Verdict"],
             rows=[["Shorts — Basic (3 clips)", "Fiverr", 30, 0.2, 0.02, 1, 1.5, 280, None, None, None, None],
                   ["Shorts — Standard (7)", "Fiverr", 60, 0.2, 0.02, 2, 3, 280, None, None, None, None],
                   ["Product photos (10)", "Upwork", 80, 0.1, 0.02, 3, 3, 280, None, None, None, None],
                   ["SEO blog (1,500 words)", "Upwork", 50, 0.1, 0.02, 0.5, 3, 280, None, None, None, None]],
             fill_rows=26, widths=[26, 10, 11, 13, 12, 16, 8, 10, 11, 12, 12, 14],
             formulas={"I": '=IF(A{r}="","",ROUND(C{r}*(1-D{r})*(1-E{r})-F{r},2))', "J": '=IF(A{r}="","",ROUND(I{r}*H{r},0))',
                       "K": '=IFERROR(ROUND(J{r}/G{r},0),"")',
                       "L": '=IF(A{r}="","",IF(K{r}<Settings!$B$5,"RAISE PRICE",IF(K{r}<Settings!$B$6,"OK","GREAT")))'},
             pct_cols=["D", "E"], money_cols=["C", "F", "I"], money_fmt='#,##0.00',
             dropdowns={"B": ["Fiverr", "Upwork", "Direct", "Other"]},
             highlight_rules={"L": ("equal", '"RAISE PRICE"', "F8D7DA")}),
        dict(name="Settings", intro="Apna minimum aur target per-hour income (PKR).", headers=["Setting", "PKR / hour"],
             rows=[["Minimum acceptable", 1500], ["Target", 4000]], widths=[22, 14]),
    ])


def tracker(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Order & Income Tracker", [
        dict(name="Orders", intro="Har order ki ek row. Net USD aur PKR khud calculate. Month column summary ke liye use hota hai. Example rows fictional hain.",
             headers=["Date", "Platform", "Client", "Service", "Gross (USD)", "Fee %", "Net (USD)", "USD→PKR", "Net (PKR)", "Status", "Month", "Review"],
             rows=[["2026-12-02", "Fiverr", "client_a", "Shorts — Basic", 30, 0.2, None, 280, None, "Completed", None, 5],
                   ["2026-12-05", "Upwork", "Client B", "Product photos", 80, 0.1, None, 280, None, "Completed", None, 5],
                   ["2026-12-09", "Fiverr", "client_c", "Shorts — Standard", 60, 0.2, None, 280, None, "In progress", None, None]],
             fill_rows=147, date_cols=["A"],
             formulas={"G": '=IF(E{r}="","",ROUND(E{r}*(1-F{r}),2))', "I": '=IF(G{r}="","",ROUND(G{r}*H{r},0))',
                       "K": '=IF(A{r}="","",TEXT(A{r},"yyyy-mm"))'},
             pct_cols=["F"], money_cols=["E", "G"], money_fmt='#,##0.00',
             dropdowns={"B": ["Fiverr", "Upwork", "Direct", "Other"], "J": ["In progress", "Delivered", "Revision", "Completed", "Cancelled"]},
             highlight_rules={"J": ("equal", '"Cancelled"', "F8D7DA")},
             widths=[12, 10, 14, 22, 11, 8, 11, 9, 12, 12, 10, 8]),
        dict(name="Monthly", intro="Month (yyyy-mm) likho — completed orders ki income khud aati hai.",
             headers=["Month", "Completed orders", "Net (USD)", "Net (PKR)", "Avg review"],
             rows=[[m, f'=COUNTIFS(Orders!$K$5:$K$154,A{5 + i},Orders!$J$5:$J$154,"Completed")',
                    f'=SUMIFS(Orders!$G$5:$G$154,Orders!$K$5:$K$154,A{5 + i},Orders!$J$5:$J$154,"Completed")',
                    f'=SUMIFS(Orders!$I$5:$I$154,Orders!$K$5:$K$154,A{5 + i},Orders!$J$5:$J$154,"Completed")',
                    f'=IFERROR(AVERAGEIFS(Orders!$L$5:$L$154,Orders!$K$5:$K$154,A{5 + i}),"")']
                   for i, m in enumerate(["2026-12", "2027-01", "2027-02", "2027-03", "2027-04", "2027-05", "2027-06", "2027-07", "2027-08", "2027-09", "2027-10", "2027-11"])],
             money_cols=["C"], money_fmt='#,##0.00', widths=[10, 16, 12, 12, 11]),
    ])


def plan60(path, p, cfg):
    plan = ["Course Module 1–2", "Skills list + service scoring", "2 services choose", "Tool stack setup (free plans)", "Prompt pack save",
            "Sample 1", "Sample 2", "Sample 3", "Case studies likho", "Portfolio host (Drive/Behance)",
            "Fiverr gig 1: title + packages", "Gig images + publish", "Upwork profile complete", "10 proposals", "Gig 2 publish",
            "Samples 4–5", "10 proposals", "Pricing calculator check", "Buyer requests / proposals", "Weekly review",
            "Gig SEO improve", "15 proposals", "First order delivery (scripts)", "Review request", "Income tracker update",
            "Price review after reviews", "Repeat client upsell", "Second service sample", "Account/payment/tax setup", "Next 60 days plan"]
    filegen.xlsx(path, cfg.BRAND, "60-Day AI Freelancer Plan", [
        dict(name="Plan", intro="30 milestones, har 2 din. B5 mein start date daalo — baaki dates khud. Done = Yes karte jao.",
             headers=["#", "Target date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+2", t, 2 if i % 3 else 3, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[5, 13, 40, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="ai-freelancing-course", name="AI Freelancing Course", cat="course", fmt="pdf", price=2990, mrp=5990, badge="Start here",
         tagline="9 modules — service choose se pehle orders aur payments tak.",
         desc="Roman Urdu + English course: AI freelancing kya hai, service choose karna, tool stack, portfolio bina client ke, Fiverr gig, Upwork proposals, pricing, delivery, payments aur scale.",
         outcomes=["Ek bikne wali AI service", "Live gig + Upwork profile", "Professional delivery"],
         includes=["9 modules + action steps", "Service scoring table", "Platform rules", "Honest expectations"], content=COURSE),
    dict(id=2, slug="ai-service-blueprints", name="25 AI Service Blueprints", cat="gigs", fmt="pdf", price=1490, mrp=2990, badge="Popular",
         tagline="Video, design, writing, automation — client, deliverable, tools, packages.",
         desc="25 AI-powered services with target clients, deliverables, tools, time per order and starter package ideas — plus a choosing table.",
         outcomes=["Sahi service choose karo", "Packages ready", "Tools ka pata"],
         includes=["25 blueprints", "4 categories", "Choosing table"], content=SERVICES),
    dict(id=3, slug="gig-listing-templates", name="Gig Listing Templates", cat="gigs", fmt="docx", price=1290, mrp=2490,
         tagline="Title formulas, description, packages, FAQ, images, checklist.",
         desc="Editable Fiverr gig templates: title formulas, description structure, 3-package table, FAQ (incl. honest AI note), gig image guide and checklist.",
         outcomes=["Gig 1 ghante mein", "Professional listing", "Policy-safe"],
         includes=["Title formulas", "Description template", "Package table", "Gig checklist"], content=None),
    dict(id=4, slug="upwork-proposal-templates", name="Upwork Proposal Templates", cat="clients", fmt="docx", price=1290, mrp=2490,
         tagline="5 service-specific proposals + follow-up + red flags.",
         desc="Proposal structure and 5 editable templates (video, product photos, SEO, chatbot, data), interview follow-up and a job red-flags table.",
         outcomes=["Proposals jo parhe jayein", "Kam waqt, zyada replies", "Scams se bachao"],
         includes=["5 templates", "Structure guide", "Red flags table"], content=None),
    dict(id=5, slug="ai-tool-stack-guide", name="AI Tool Stack Guide", cat="tools", fmt="pdf", price=990, mrp=1990,
         tagline="Har service ke liye tool types, examples aur free-start options.",
         desc="Core tools for every freelancer, tools by service, cost control and rules on client data, licences and AI likeness.",
         outcomes=["Sahi tools, kam kharcha", "Commercial-safe delivery", "Client data safe"],
         includes=["Core stack table", "Tools by service", "Rules checklist"], content=TOOLS),
    dict(id=6, slug="freelancer-prompt-pack", name="AI Prompt Pack for Freelancers", cat="tools", fmt="pdf", price=1290, mrp=2490, badge="AI",
         tagline="40 prompts — gig, proposals, delivery aur client communication.",
         desc="Prompts for gig titles and descriptions, proposals and red-flag checks, delivery across 8 services, QA, and every client message.",
         outcomes=["Delivery 2–3× tez", "Behtar proposals", "Professional messages"],
         includes=["40 prompts", "4 sections", "QA prompt"], content=PROMPTS),
    dict(id=7, slug="pricing-profit-calculator", name="Pricing & Profit Calculator", cat="clients", fmt="xlsx", price=990, mrp=1990,
         tagline="Platform fee, withdrawal, tools aur time ke baad asli PKR per hour.",
         desc="Har package ka net USD, net PKR aur PKR per hour — aur verdict: RAISE PRICE / OK / GREAT aapke minimum aur target ke hisaab se.",
         outcomes=["Loss wale packages pakro", "Price barhane ka sahi waqt", "Asli income ka pata"],
         includes=["Per-order sheet", "Verdict formula", "Settings"], content=pricing),
    dict(id=8, slug="order-income-tracker", name="Order & Income Tracker", cat="clients", fmt="xlsx", price=1290, mrp=2490,
         tagline="Orders, fees, net PKR aur monthly summary.",
         desc="Har order ka record — gross, fee, net USD/PKR, status, review — aur monthly completed orders, income aur average review.",
         outcomes=["Income ka saaf record", "Tax ke liye documentation", "Growth dikhai de"],
         includes=["150-order log", "Auto net PKR", "Monthly summary"], content=tracker),
    dict(id=9, slug="client-communication-scripts", name="Client Communication Scripts", cat="clients", fmt="docx", price=990, mrp=1990,
         tagline="Inquiry se review aur upsell tak — 12 scripts + rules.",
         desc="Editable messages for inquiries, offers, requirements, updates, delivery, revisions, delays, unhappy clients, reviews and upsells — within platform rules.",
         outcomes=["Har situation ka jawab", "Behtar reviews", "Repeat clients"],
         includes=["12 scripts", "Do/Don't rules"], content=None),
    dict(id=10, slug="portfolio-builder-kit", name="Portfolio Builder Kit", cat="gigs", fmt="pdf", price=990, mrp=1990,
         tagline="Bina client ke 5 samples, case study template, hosting.",
         desc="Kaunse 5 samples banayein, case study template, kahan host karein aur portfolio checklist — fictional brands, honest presentation.",
         outcomes=["Portfolio 1 hafte mein", "Clients ko trust", "Honest samples"],
         includes=["5-sample plan", "Case study template", "Checklist"], content=PORTFOLIO),
    dict(id=11, slug="account-payments-tax-guide", name="Account Safety, Payments & Tax Guide", cat="course", fmt="pdf", price=990, mrp=1990, badge="Must-have",
         tagline="Account ban se bachao, withdrawals, filer/PSEB basics, scams.",
         desc="Account safety checklist, Pakistan payment options, tax basics to check (filer, PSEB) and a scams table — general guidance, not legal advice.",
         outcomes=["Account safe", "Paisa sahi channel se", "Scams se bachao"],
         includes=["Safety checklist", "Payments table", "Tax basics", "Scams table"], content=SAFETY),
    dict(id=12, slug="60-day-ai-freelancer-plan", name="60-Day AI Freelancer Plan", cat="course", fmt="xlsx", price=990, mrp=1990,
         tagline="30 milestones — service choose se pehle order aur review tak.",
         desc="Course ko schedule bana diya: har 2 din ek milestone, hours, auto dates aur progress.",
         outcomes=["Roz ka clear kaam", "Gig + profile 4 hafte mein", "Momentum"],
         includes=["30 milestones", "Auto dates", "Progress total"], content=plan60),
]

_DOCX = {"gig-listing-templates": ("Gig Listing Templates", GIG_TEMPLATES), "upwork-proposal-templates": ("Upwork Proposal Templates", PROPOSALS),
         "client-communication-scripts": ("Client Communication Scripts", SCRIPTS)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Gigcraft Pro Pass", tagline="Course + 11 tools — services, gigs, proposals, prompts, pricing, tracking aur safety.",
              price=6999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Pass: course + 11 tools [[Rs 6,999]]",
    kicker="AI freelancing course · Pakistan",
    h1=("AI se freelancing,", "sahi tareeqe se."),
    lead="25 AI services, Fiverr gig aur Upwork proposal templates, prompts, pricing calculator aur income tracker — ek course aur 11 tools, [[Pakistan]] ke freelancers ke liye.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["ai-freelancing-course", "ai-service-blueprints", "pricing-profit-calculator"],
    how_title="Seekho. Gig banao. Deliver karo.",
    steps=[("Service choose karo", "25 AI service blueprints se — skill, demand aur AI time-saving dekh kar."),
           ("Gig + profile live", "Portfolio kit, gig templates aur proposal templates."),
           ("Deliver & grow", "Prompts, client scripts, pricing calculator aur income tracker.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, gigs & portfolio, AI tools, clients & money — click karo aur andar dekho.",
    bundle_points=["AI Freelancing Course", "All 11 tools (PDF, Excel, Word)", "25 AI service blueprints", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Koi skill nahi — shuru kar sakta hoon?", "Haan. Kuch services (data extraction, AI product photos, short-form editing) basic skills aur AI tools se shuru hoti hain. Course choose karne mein madad karta hai."),
         ("English kitni aani chahiye?", "Basic parhna-likhna. Templates aur prompts English mein ready hain."),
         ("Kya earning guarantee hai?", "Nahi. Pehla order aane mein hafte ya mahine lag sakte hain. Course sahi process aur tools deta hai."),
         ("Kya AI use karna Fiverr/Upwork par allowed hai?", "AI tools use kar sakte ho — lekin quality check aur honesty zaroori hai, aur platform ke rules follow karo (course mein detail)."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Pro Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Pro Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Gigcraft ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="AI se [[freelancing]], sahi tareeqe\u00a0se.", sub="Course + 11 tools: 25 AI services, gigs, proposals, pricing.",
         covers=["ai-freelancing-course", "ai-service-blueprints", "gig-listing-templates"]),
    dict(slug="copy-paste-vs-skill", kind="compare", dark=False, head="Copy-paste AI vs [[AI\u00a0+\u00a0skill]]", left="Copy-paste AI", right="AI + skill",
         rows=[("Generic output", "Client ke hisaab se"), ("Galtiyan unchecked", "Har cheez checked"), ("Kam reviews", "5-star reviews"), ("Sasta bikta hai", "Price barhti hai")]),
    dict(slug="services", kind="list", head="5 AI services jo [[bikti]] hain", size=80,
         rows=[("Short-form video editing", "Reels, Shorts, TikTok"), ("AI product photos", "E-commerce sellers"), ("SEO blogs", "AI + human edit"),
               ("Chatbot setup", "Website/WhatsApp"), ("Data extraction", "PDF → Excel")]),
    dict(slug="real-income", kind="quote", head="Asli income ka [[formula]]", size=88,
         quote="Net = price − platform fee\n      − withdrawal − tools\nPer hour = net ÷ hours", sub="Calculator ye sab [[khud]] karta hai.",
         covers=["pricing-profit-calculator", "order-income-tracker"]),
    dict(slug="myth", kind="myth", dark=False, head="Freelancing [[myth]]", myth="Gig banao, orders khud aa jayenge", fact="Portfolio, sahi niche, proposals aur consistency se orders aate hain"),
    dict(slug="safety", kind="list", head="Account [[ban]] se bachne ke 5 rules", size=80,
         rows=[("Ek insaan, ek account", "Asli ID"), ("Fake reviews nahi", "Kabhi bhi"), ("Off-platform payment nahi", "Policy"),
               ("VPN se location nahi", "Asli location"), ("2FA on", "Account safe")]),
    dict(slug="tools-fan", kind="covers", head="Har kaam ka [[tool]]", covers=["freelancer-prompt-pack", "ai-tool-stack-guide", "portfolio-builder-kit"],
         sub="Prompts, tools, portfolio, scripts."),
    dict(slug="upwork", kind="hero", tag="UPWORK", head="Proposals jo [[parhe]] jayein.", sub="5 service-specific templates + red flags.",
         covers=["upwork-proposal-templates", "client-communication-scripts", "freelancer-prompt-pack"]),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools, [[ek]] price", sub="Instant WhatsApp delivery"),
]
CAPTIONS = [
    "AI se freelancing — lekin copy-paste se nahi, skill + AI se. 💼\nGigcraft: course + 11 tools — 25 AI services, gig/proposal templates, prompts, pricing.\nWhatsApp 0314-7352474\n#freelancingpakistan #fiverr #upwork #aitools",
    "Copy-paste AI vs AI + skill — farq reviews aur price mein dikhta hai.\nAap kaunsi service seekh rahe ho? 👇\n#freelancing #ai",
    "5 AI services jo Fiverr/Upwork par bikti hain — save karo 📌\n#fiverrpakistan #onlineearning",
    "Asli income = price − fee − withdrawal − tools. Phir ghanton se divide karo.\nCalculator Gigcraft toolkit mein hai.\n#freelancertips",
    "Myth: gig banao aur orders aa jayenge.\nSach: portfolio + niche + proposals + consistency.\n#upworktips #fiverrtips",
    "Account ban se bachne ke 5 rules — har freelancer ko pata hone chahiye.\n#fiverrseller #upworkfreelancer",
    "Prompts, tool stack, portfolio kit, client scripts — har kaam ka tool.\n#chatgpt #aiforfreelancers",
    "Upwork proposals jo parhe jayein: specific first line, 3-step plan, 1 sample, 1 sawal.\n#upworkproposal",
    "Pro Pass: course + 11 tools — Rs 6,999. WhatsApp delivery, Roman Urdu + English.\nWhatsApp 0314-7352474\n#gigcraft #freelancingpakistan",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + YouTube Shorts + LinkedIn. Post 1 launch day, phir roz ek. Har post ka 20–40 sec reel — "
                "screen recording of a real AI delivery (e.g. long video → 3 shorts in 10 minutes). Comments ke sawalon par reply videos banao.")

ADS = [
    dict(slug="course", kind="product", product="ai-freelancing-course", tag="COURSE", head="AI se freelancing, [[step by step]]", cta="Order now"),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools. [[Rs 6,999]]", sub="Services · gigs · proposals · pricing"),
    dict(slug="services", kind="product", product="ai-service-blueprints", dark=False, head="25 AI services, [[ready]] blueprints", cta="Get blueprints"),
    dict(slug="pricing", kind="product", product="pricing-profit-calculator", head="Asli [[PKR per hour]] kitna?", cta="Get calculator"),
    dict(slug="no-skill", kind="hero", tag="BEGINNERS", head="Skill kam? [[AI + process]] se shuru karo.", sub="Service choose karo, portfolio banao, gig live karo.",
         covers=["ai-service-blueprints", "portfolio-builder-kit", "ai-freelancing-course"]),
    dict(slug="proposals", kind="product", product="upwork-proposal-templates", head="Proposals jo [[reply]] laayein", cta="Get templates"),
    dict(slug="why-no-orders", kind="list", head="Orders [[kyun]] nahi aate?", size=84,
         rows=[("Galat service", "25 blueprints"), ("Kamzor gig/portfolio", "Gig templates + portfolio kit"), ("Copy-paste proposals", "Proposal templates")],
         covers=["ai-service-blueprints", "gig-listing-templates", "upwork-proposal-templates"]),
    dict(slug="prompts", kind="product", product="freelancer-prompt-pack", dark=False, head="Delivery [[2–3× tez]]", cta="Get prompts"),
    dict(slug="safety", kind="product", product="account-payments-tax-guide", head="Account [[safe]], paisa sahi channel se", cta="Get guide"),
]
AD_COPY = [
    ("AI freelancing seekho — service choose, portfolio, Fiverr gig, Upwork proposals, pricing, delivery, payments. 9 modules, Roman Urdu. Rs 2,990.", "AI Freelancing Course", "Send WhatsApp message"),
    ("Course + 11 tools: 25 AI services, gig & proposal templates, prompts, pricing calculator, income tracker. Rs 6,999.", "Gigcraft Pro Pass", "Send WhatsApp message"),
    ("Video, design, writing, automation — 25 AI services with clients, tools aur packages.", "25 AI Service Blueprints", "Send WhatsApp message"),
    ("Platform fee, withdrawal aur tools ke baad asli PKR per hour — aur kab price barhani hai.", "Pricing & Profit Calculator", "Send WhatsApp message"),
    ("Skill kam hai? AI tools + sahi process se pehli service shuru karo — portfolio bina client ke.", "Start AI freelancing", "Learn more"),
    ("5 service-specific Upwork proposal templates + red flags — kam waqt, zyada replies.", "Upwork Proposal Templates", "Send WhatsApp message"),
    ("Orders 3 wajah se nahi aate: galat service, kamzor gig, copy-paste proposals. Teeno ka fix.", "Get your first orders", "Learn more"),
    ("40 prompts — gig, proposals, delivery aur client messages.", "AI Prompt Pack for Freelancers", "Send WhatsApp message"),
    ("Account ban se bachao, withdrawals, filer/PSEB basics aur scams ki pehchan.", "Account Safety, Payments & Tax Guide", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 18–35, students + job holders + freelancers (Advantage+ audience). Rs 1,500–3,000/day; start with ads 01, 02, 05, 07. "
           "Meta restricts 'make money online' claims — keep copy about skills, process and tools, never earnings. No income claims.")

RESEARCH_SUMMARY = ("**Why this niche:** freelancing is one of Pakistan's biggest skill movements — DigiSkills' free Freelancing course lists 28,808 enrolled trainees "
                    "(Aug 2026 batch), PITB runs an AI Digital Marketing & Freelancing course (2026), and Fiverr/Upwork are pushing AI services (Fiverr Go). "
                    "Gigcraft sells the AI-era version: which AI services to offer and the gig, proposal, pricing and delivery tools to do it professionally.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Pro Pass), quick replies, labels.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Socials** — Instagram, Facebook, TikTok, YouTube, LinkedIn: logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 05, 07 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day.
6. **Proof** — record a real AI delivery demo (e.g. 1 long video → 3 shorts) for reels; demos beat claims."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Replaces the original setup 01 (Rangkit — owner rejected the name and niche).\n"
              "- Name check: web search found no product named 'Gigcraft' (3 Dec 2026); do a trademark check.\n"
              "- Domain gigcraft.pk and handles not purchased.\n"
              "- Platform fees, withdrawal charges, PSEB/FBR rules change — files tell buyers to check current official rules; tax section is general guidance, not advice.")
