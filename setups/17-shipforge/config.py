"""Setup 17 — Shipforge (Pakistan): vibe coding in Urdu — build websites/apps with AI builders and sell to clients. Concept: terminal."""
import filegen

BRAND = dict(
    name="Shipforge", wordmark="shipforge", domain="shipforge.pk", market="local", concept="terminal",
    extra_fonts=["JetBrains Mono:wght@400;500;700;800"],
    tagline="AI se websites aur apps banao — clients ko deliver karo",
    promise="A vibe-coding course and toolkit for Pakistan: tool chooser, prompt library, project spec template, AI debugging playbook, security checklist, launch checklist, pricing calculator, proposal, client-hunting scripts, project tracker and a 30-day build plan.",
    name_story="'Ship' (developer slang: kaam live karna) + 'forge' (bhatti jahan cheez ban kar nikalti hai).",
    primary="#3DFFA2", accent="#7AA2FF", highlight="#FFD166", ink="#0B1016", paper="#EEF1F4", soft="#DCE4EC",
    display_font="JetBrains Mono", whatsapp="923147352474", handle="@shipforge.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="Prompt likho. [[Ship karo.]]",
    banner_sub="Vibe coding course (Urdu) + 11 tools",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"learn": "Seekho", "build": "Build", "ship": "Launch & Safety", "sell": "Clients"}
CAT_STYLE = {"learn": ("#0B1016", "#F2F5F8", "#3DFFA2"), "build": ("#0B1016", "#F2F5F8", "#7AA2FF"),
             "ship": ("#0B1016", "#F2F5F8", "#FFD166"), "sell": ("#0B1016", "#F2F5F8", "#C792EA")}

COURSE = """
# Course ka naqsha
10 modules, har module ke end par **build task**. Goal: AI app builders aur AI code editors se websites aur simple web apps banana, unhe safely live karna, aur local/international clients ko deliver karna.

> Aapko chahiye: laptop, internet, ek AI builder (Lovable, Bolt, Replit, v0 jaisa) ya AI code editor (Cursor jaisa), free GitHub account aur roz 1–2 ghante. Coding background zaroori nahi — lekin seekhne ka shauq zaroori hai.

## Module 1 — Vibe coding kya hai?
- Collins Dictionary ne "vibe coding" ko **Word of the Year 2025** chuna: natural language prompts se AI ki madad se code likhwana.
- Aap **product manager + tester** bante ho: kya banana hai, kis ke liye, kaise check karna hai. AI code likhta hai; zimmedari aap ki hai.
- Sach: AI galtiyan karta hai, security holes chhorta hai, aur bade projects mein confuse ho jata hai. Is liye testing aur checklists zaroori hain.

**Task:** 3 websites dekho jo aap ke shehar ke businesses ke paas **nahi** hain (clinic, school, restaurant, tuition centre).

## Module 2 — Sahi tool chunna
**Tool Chooser Guide**: browser builders (Lovable/Bolt/Replit/v0 type) vs AI code editors (Cursor type) vs no-code. Free tiers, credits, export, hosting. Prices aur limits badalte rehte hain — official pricing page check karo.

## Module 3 — Pehle spec, phir prompt
**Project Spec Template**: users, pages, features, data, design, "done" ka matlab. Ek page ka spec 2 ghante ki AI ghalatiyan bachata hai.

## Module 4 — Prompting jo kaam kare
**Prompt-to-App Library**: 60 prompts — landing pages, business sites, dashboards, forms, auth, database, Urdu/RTL text, payments page (manual JazzCash/Easypaisa details), SEO.
- Ek waqt mein ek feature. Chhote steps. Har step ke baad test.

## Module 5 — Debugging with AI
**Debugging Playbook**: error copy karo → context do → fix mango → test → agar bigar jaye to **rollback** (version history / git). Loop mein phans jao to naya chat, saaf summary.

## Module 6 — Database, login aur forms
Simple tables, form submissions, admin page, login. **Row-level security** aur roles samajhna (Security Checklist).

## Module 7 — Security aur safety
**Security & Safety Checklist**: API keys kabhi frontend code mein nahi, environment variables, database access rules, input validation, backups, client data ki privacy.

## Module 8 — Launch
**Launch & Deploy Checklist**: domain, hosting, mobile check, speed, SEO basics, forms test, analytics, handover.

## Module 9 — Clients dhoondna
**Client Hunting Scripts** (local businesses + Fiverr/Upwork), **Proposal & Scope Template**, **Pricing Calculator**.

## Module 10 — Delivery aur maintenance
**Project Tracker**: stages, payments, balance. Monthly maintenance package offer karo.

---
# Imandari ki baatein
- Koi earning guarantee nahi. Results aap ki mehnat, skill aur market par depend karte hain.
- Client ko sach batao ke aap AI tools use karte ho, aur kya deliver hoga.
- Kisi aur ki website/brand copy mat karo. Templates aur assets ke licence check karo.
"""

TOOLS = """
# Tool Chooser Guide (Dec 2026)
Prices, credits aur features jaldi badalte hain — har tool ka **official pricing page** check karo. Hum kisi tool se affiliated nahi.

## 3 tarah ke tools
| Type | Examples (type) | Best for | Dhyan rahe |
|---|---|---|---|
| Browser AI app builder | Lovable, Bolt, Replit, v0 jaise | Beginners, landing pages, MVPs, dashboards | Credits jaldi khatam; export/ownership check karo |
| AI code editor | Cursor, Windsurf, VS Code + Copilot jaise | Bade projects, zyada control | Thodi coding samajh chahiye |
| No-code builders | Website builders, form tools | Simple sites | Custom logic mushkil |

## Choose karne ke sawal
1. Client ko kya chahiye — static site, form + database, ya login wali app?
2. Code export ho sakta hai? Client ke naam par hosting ho sakti hai?
3. Free tier mein kitne prompts/credits?
4. Database aur auth built-in hain ya alag service?
5. Custom domain lagana kitna asaan hai?
6. Urdu (RTL) text theek dikhata hai?

## Recommended start
- Pehla mahina: ek browser builder (free tier) + GitHub.
- Jab projects bade hon: AI code editor + version control.

## Hosting & domain (types)
Static hosting (Netlify/Vercel jaise free tiers), database services (Supabase/Firebase jaise), .pk domain (PKNIC registrars) ya .com.

## Credit bachao
- Spec pehle likho (Module 3).
- Ek prompt = ek kaam.
- Error par AI se "explain then fix" kaho, blind retry mat karo.
"""

PROMPTS = """
# Prompt-to-App Library — 60 prompts
[brackets] badlo. Har prompt ke baad preview test karo.

## A. Start (1–8)
1. "Build a [type] website for [business] in [city]. Pages: [list]. Audience: [who]. Style: [clean/modern], colours [x]. Mobile-first. Use placeholder text I can edit."
2. "Read this spec and build only the home page first: [paste spec]."
3. "Create a reusable header and footer with [logo text], nav links [list], and WhatsApp button linking to wa.me/[number]."
4. "Add a hero section with headline [x], subtext [y], and two buttons: [a], [b]."
5. "Make the site fully responsive. Check widths 360, 390, 768, 1280."
6. "Add an Urdu section with right-to-left text and a proper Urdu font."
7. "Set up a simple design system: colours, font sizes, button styles — use them everywhere."
8. "Explain the project structure in simple words before we continue."

## B. Business pages (9–20)
9. Services grid with prices. 10. About page with team placeholders. 11. Contact page with map embed placeholder and form. 12. FAQ accordion. 13. Gallery with lazy-loaded images. 14. Menu page for a restaurant (categories, prices in Rs). 15. Clinic timings table. 16. School admission page with downloadable form. 17. Pricing table (3 plans). 18. Blog list + post template. 19. 404 page. 20. Privacy policy page placeholder (client provides final text).

## C. Forms & data (21–32)
21. "Create a booking form: name, phone, date, time, service. Validate phone format for Pakistan (03xx-xxxxxxx). Save to the database table `bookings`."
22. "Show a thank-you message after submit; prevent double submit."
23. "Create an admin page listing bookings with filters by date and status."
24. "Only logged-in admins can see the admin page. Add email login."
25. "Turn on row-level security for `bookings`: public can insert only; admins can read/update."
26. Export bookings as CSV. 27. Status dropdown (new/confirmed/done). 28. Search box. 29. Pagination. 30. Simple dashboard: bookings per day chart. 31. Inventory table with low-stock warning. 32. Student fee tracker with paid/unpaid.

## D. Polish & SEO (33–42)
33. Page titles and meta descriptions per page. 34. Open Graph image tags. 35. Compress images, lazy load. 36. Accessibility pass (alt text, contrast, labels). 37. Speed check suggestions. 38. Sitemap + robots.txt. 39. Favicon. 40. Smooth scroll + subtle animations (respect reduced motion). 41. Dark mode toggle. 42. Consistent spacing review.

## E. Debug & refactor (43–52)
43. "Here is the exact error and what I did before it: [paste]. Explain the cause in simple words, then fix only that."
44. "The page looks broken on mobile at 390px — list the causes, then fix." 45. "Undo the last change to [file]." 46. "Summarise this project so I can start a fresh chat." 47. "Find any API keys or secrets in the frontend code and move them to environment variables." 48. "Review this code for security issues a beginner might miss." 49. "Make this component smaller and reusable." 50. "Add comments explaining each section." 51. "Write a short README with setup and deploy steps." 52. "List what to test manually before launch."

## F. Client & business (53–60)
53. "Write a one-page spec from these client notes: [notes]." 54. "Turn this spec into a task list with estimates." 55. "Write a handover guide for a non-technical client." 56. "Draft a maintenance checklist (monthly)." 57. "Create a portfolio case study page from this project (no client name)." 58. "Write a Fiverr gig description for [service] — no fake reviews or claims." 59. "Suggest 5 add-ons I could offer this client." 60. "Write a polite message asking the client for content (logo, text, photos)."
"""

DEBUG = """
# Debugging with AI — Playbook
## The 5-step loop
1. **Reproduce** — kaunsa step karne par error aata hai? Note karo.
2. **Copy exact error** — screenshot nahi, text. Console (F12) bhi dekho.
3. **Context do** — kya change kiya tha, kya expect tha, kya hua.
4. **Explain then fix** — "Pehle cause simple words mein samjhao, phir sirf ye fix karo."
5. **Test + save** — kaam kare to checkpoint/commit. Na kare to rollback.

## Loop se nikalna
- 3 tries ke baad bhi wahi error? Rollback to last working version.
- Naya chat: "Project summary + current problem + what we tried."
- Problem ko chhota karo: ek page/component alag test karo.

## Common errors (aur kya poochna hai)
| Symptom | Likely cause | Prompt |
|---|---|---|
| Blank page | Build/JS error | "Check the console error and fix the component that fails." |
| Form submits but no data | Table name/permissions | "Check the insert call and the table's security rules." |
| Works on laptop, broken on phone | Fixed widths | "Find fixed widths/overflow at 390px and fix." |
| Login loop | Auth redirect settings | "Check auth redirect URLs for local and live domain." |
| Images missing after deploy | Wrong paths | "Check image paths are relative to the public folder." |
| "Undefined" text | Missing data checks | "Add loading and empty states." |

## Git basics (5 commands ka matlab)
- commit = save point · push = online backup · branch = alag try · revert = undo a commit · log = history
Builders ka "version history" bhi yahi kaam karta hai — har working step ke baad save karo.
"""

SECURITY = """
# Security & Safety Checklist
General guidance — har project ke liye apni services ke official docs check karo.

## 1. Secrets
[ ] API keys, database service keys aur passwords **frontend code mein nahi**
[ ] Environment variables use karo; `.env` file GitHub par upload mat karo
[ ] Agar key leak ho jaye: foran **rotate** (nayi key), purani band

## 2. Database
[ ] Har table par access rules (row-level security jaise features) ON
[ ] Public users sirf woh kar saken jo zaroori hai (e.g. booking insert)
[ ] Admin pages login + role check ke peechhe
[ ] Backups ON; restore ek dafa test karo

## 3. Forms & input
[ ] Server/database side validation (sirf browser validation kaafi nahi)
[ ] Spam protection (rate limit / captcha jaise options)
[ ] File uploads: size/type limit

## 4. Client data & privacy
[ ] Sirf zaroori data collect karo
[ ] Privacy policy page (client final text provide kare)
[ ] Client data AI chats mein paste karne se pehle permission

## 5. Accounts & ownership
[ ] Domain, hosting aur database **client ke naam/account** par (ya written agreement)
[ ] 2-factor authentication ON
[ ] Handover par passwords client ko, aap ka access hatao (agar maintenance nahi)

## 6. Before handover
[ ] AI se security review prompt (#48) + manual check
[ ] Test with a normal (non-admin) account
[ ] Error pages par technical details expose na hon

## AI ke baare mein
AI-generated code mein security ghaltiyan common hain. Har feature ke baad review karo; "AI ne likha" client ko defence nahi.
"""

HUNT = """
# Client Hunting Scripts
Personal, honest, short. Spam aur fake reviews se bacho.

## Local businesses (offline + WhatsApp)
1. 30 businesses list karo jin ki website nahi ya purani hai (Google Maps par dekho).
2. Un ke liye **free 1-page demo** (home page) banao — un ke naam ke sath, "demo" likha ho.
3. Visit/WhatsApp:
"Assalam o Alaikum [Name] sahab. Main [city] mein websites banata/banati hoon. Aap ke [clinic/restaurant] ke liye ek demo page banaya hai: [link]. Pasand aaye to complete website + booking form [X] din mein bana sakta/sakti hoon. Koi pressure nahi."

## Follow-up (ek dafa, 5–7 din baad)
"[Name] sahab, demo dekhne ka moqa mila? Koi tabdeeli chahiye ho to bata dein."

## Fiverr / Upwork (types)
- Gig ideas: landing page in 48h, booking website for clinics, restaurant menu site, admin dashboard MVP.
- Portfolio: apne 3 demo projects (Module tasks) — real client names sirf permission ke sath.
- Proposal opening: "I read your brief — you need [x]. Here's a similar demo: [link]. Plan: [3 steps]. Timeline: [days]."
- Platform rules follow karo: off-platform payment na maango jahan mana ho.

## Discovery call (15 min)
1. Business goal (bookings, calls, trust)
2. Pages + features
3. Content kaun dega (text, photos, logo)
4. Budget range + deadline
5. Domain/hosting kis ke naam

## Objections
| Client | Aap |
|---|---|
| "Itne paise?" | "Chhota package bhi hai: [landing page]. Baad mein add karte hain." |
| "AI se bani to sasti honi chahiye" | "AI se speed aati hai; testing, security, design aur support meri zimmedari hai." |
| "Facebook page kaafi hai" | "Website par booking form 24/7 kaam karta hai aur Google par nazar aata hai." |
"""

SPEC = """
# Project Spec (one page)
Fill with the client before any prompting.

| Field | Answer |
|---|---|
| Project name | |
| Client / business | |
| Goal (one line) | |
| Users (who visits) | |
| Pages | |
| Must-have features | |
| Nice-to-have (later) | |
| Data to store | |
| Login needed? Who? | |
| Content provided by client | |
| Style (colours, fonts, references) | |
| Languages (English / Urdu) | |
| Domain & hosting owner | |
| Deadline | |
| Budget | |

## "Done" means
- [ ] All pages work on phone (390px) and laptop
- [ ] Forms save data and show confirmation
- [ ] Security checklist passed
- [ ] Client tested and approved
- [ ] Handover guide delivered

## Out of scope
List what is NOT included (e.g. logo design, content writing, paid ads, mobile app stores).

## Prompt starter (paste into your AI builder)
"Read this spec. Build step by step, starting with the home page only. Ask me before adding anything not in the spec."
"""

PROPOSAL = """
# Proposal & Scope Template (not legal advice)

## Proposal
**For:** [Client / business]
**Project:** [e.g. Clinic website with booking form]
**Goal:** [more bookings / trust / save time]

**Deliverables**
- [5] pages: [list]
- Booking/contact form saving to a database + admin list
- Mobile-friendly, basic SEO, WhatsApp button
- Handover guide + 1 training call

**Not included:** logo, content writing, paid ads, mobile app store apps, third-party fees (domain, hosting, paid tools).

**Timeline:** [X] working days after content is received
**Investment:** Rs [amount] — 50% advance, 50% before go-live
**Revisions:** [2] rounds within scope
**Maintenance (optional):** Rs [amount]/month — updates, backups, small changes ([N] hours)

## Agreement points
1. Scope (above) and change requests (quoted separately)
2. Client provides content by [date]
3. Ownership: client owns the final site and content after full payment
4. Accounts (domain/hosting/database) in client's name
5. AI tools are used in development; developer tests and is responsible for delivery
6. Confidentiality of client data
7. Payment schedule and late payment
8. Support period after launch ([14] days bug fixes)
9. Portfolio use only with permission
10. No guarantee of sales, rankings or traffic

## Handover checklist
| Item | Done |
|---|---|
| Live URL | |
| Admin login given | |
| Accounts transferred | |
| Handover guide | |
| Training call | |
| Final invoice | |
"""


def launch(path, p, cfg):
    items = [("Content", "All text and images from client"), ("Content", "Spelling checked (English + Urdu)"), ("Content", "Contact details correct"),
             ("Design", "Mobile 360/390px checked"), ("Design", "Tablet 768px checked"), ("Design", "Laptop 1280px checked"), ("Design", "Favicon + logo"),
             ("Function", "All links work"), ("Function", "Forms save + confirmation"), ("Function", "WhatsApp button opens chat"), ("Function", "Admin login works"),
             ("Function", "Empty/loading/error states"), ("Security", "No secrets in frontend code"), ("Security", "Database access rules ON"), ("Security", "Backups ON"),
             ("Security", "2FA on accounts"), ("SEO", "Titles + meta descriptions"), ("SEO", "Open Graph image"), ("SEO", "Sitemap"), ("SEO", "Google Business link"),
             ("Speed", "Images compressed"), ("Speed", "Speed test reviewed"), ("Launch", "Custom domain connected"), ("Launch", "HTTPS working"),
             ("Launch", "Analytics added (with consent if needed)"), ("Handover", "Accounts in client name"), ("Handover", "Handover guide sent"), ("Handover", "Training call done")]
    filegen.xlsx(path, cfg.BRAND, "Launch & Deploy Checklist", [
        dict(name="Checklist", intro="Har project ke liye copy karo. Status: Todo / Done / N/A — progress neeche calculate hota hai.",
             headers=["Area", "Check", "Status", "Notes"], rows=[[a, c, "Todo", ""] for a, c in items], widths=[12, 44, 10, 36],
             dropdowns={"C": ["Todo", "Done", "N/A"]}, highlight_rules={"C": ("equal", '"Todo"', "FFF3CD")},
             totals={"C": '=TEXT(IFERROR(COUNTIF(C{a}:C{b},"Done")/(ROWS(C{a}:C{b})-COUNTIF(C{a}:C{b},"N/A")),0),"0%")&" done"'}),
    ])


def pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Client Project Pricing Calculator", [
        dict(name="Projects", intro="Har project ki ek row. Apne asal hours aur tool cost likho. Example rows sirf misaal hain — apni prices khud set karo.",
             headers=["Project", "Price (Rs)", "Build hours", "Meetings + revisions hrs", "Your hourly value (Rs)", "Tools / hosting cost (Rs)",
                      "Total hours", "Cost (Rs)", "Profit (Rs)", "Margin %", "Verdict"],
             rows=[["Example: Landing page", 18000, 8, 3, 1500, 2000, None, None, None, None, None],
                   ["Example: Clinic site + booking form", 60000, 22, 6, 1500, 6000, None, None, None, None, None],
                   ["Example: Admin dashboard MVP", 150000, 50, 10, 1500, 12000, None, None, None, None, None]],
             fill_rows=17, widths=[34, 12, 10, 14, 14, 14, 10, 12, 12, 9, 13],
             formulas={"G": '=IF(A{r}="","",C{r}+D{r})', "H": '=IF(A{r}="","",G{r}*E{r}+F{r})', "I": '=IF(A{r}="","",B{r}-H{r})',
                       "J": '=IF(A{r}="","",IFERROR(I{r}/B{r},""))', "K": '=IF(A{r}="","",IF(J{r}<Settings!$B$5,"RAISE PRICE",IF(J{r}<Settings!$B$6,"OK","HEALTHY")))'},
             pct_cols=["J"], money_cols=["B", "E", "F", "H", "I"], money_fmt='"Rs "#,##0',
             highlight_rules={"K": ("equal", '"RAISE PRICE"', "F8D7DA")}),
        dict(name="Settings", intro="Minimum aur target margin (aap ke hourly value ke upar).", headers=["Setting", "Value"],
             rows=[["Minimum margin", 0.15], ["Target margin", 0.3]], widths=[22, 10], pct_cols=["B"]),
    ])


def tracker(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Client Project Tracker", [
        dict(name="Projects", intro="Har client project ki ek row. Balance khud calculate hota hai. Example rows fictional hain — delete kar do.",
             headers=["Client", "Project", "Stage", "Start", "Deadline", "Quote (Rs)", "Paid (Rs)", "Balance (Rs)", "Next step"],
             rows=[["Example: Dental clinic", "Website + booking", "Building", "2026-12-07", "2026-12-21", 60000, 30000, None, "Booking form test"],
                   ["Example: Tuition centre", "Landing page", "Delivered", "2026-12-01", "2026-12-05", 18000, 18000, None, "Ask for feedback"]],
             fill_rows=48, widths=[24, 22, 13, 11, 11, 12, 12, 12, 28], date_cols=["D", "E"],
             dropdowns={"C": ["Lead", "Proposal", "Advance paid", "Building", "Client review", "Delivered", "Maintenance"]},
             formulas={"H": '=IF(A{r}="","",F{r}-G{r})'}, money_cols=["F", "G", "H"], money_fmt='"Rs "#,##0',
             highlight_rules={"H": ("greaterThan", "0", "FFF3CD")}, totals={"F": "sum", "G": "sum", "H": "sum"}),
    ])


def plan30(path, p, cfg):
    plan = ["Module 1 + 3 local website ideas", "Module 2: choose your tool", "Free accounts: builder + GitHub", "Module 3: write spec #1", "Build: home page",
            "Build: services + contact", "Mobile check + fixes", "Module 4: prompt library practice", "Module 5: break + fix something", "Deploy project #1",
            "Spec #2 (booking site)", "Build: booking form + table", "Module 6: admin login", "Module 7: security checklist", "Deploy project #2",
            "Project #3 (dashboard) spec", "Build project #3", "Launch checklist on all 3", "Portfolio page", "Module 9: list 30 businesses",
            "3 free demo pages", "Send 10 messages", "Fiverr/Upwork gig or profile", "Discovery call(s)", "Pricing calculator",
            "Proposal template", "Send proposal(s)", "Follow-ups", "Module 10: tracker setup", "Review + next 30 days"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Build Plan", [
        dict(name="Plan", intro="30 din, roz ek milestone. B5 mein start date likho — baqi dates khud aa jayengi.",
             headers=["Day", "Date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 2 if i % 4 else 3, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 12, 38, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="vibe-coding-course-urdu", name="Vibe Coding Course (Urdu)", cat="learn", fmt="pdf", price=3499, mrp=6999, badge="Start here",
         tagline="10 modules — spec, prompts, debugging, security, launch, clients.",
         desc="Tool choice, specs, prompting, AI debugging, database + login, security, launch, client hunting and delivery — Roman Urdu + English, with honest notes.",
         outcomes=["3 live demo projects", "Safe launch habits", "First client pitch"], includes=["10 modules + build tasks", "Spec-first method", "Security + launch", "Honest notes"], content=COURSE),
    dict(id=2, slug="prompt-to-app-library", name="Prompt-to-App Library", cat="build", fmt="pdf", price=1999, mrp=3999, badge="Popular",
         tagline="60 prompts — pages, forms, database, SEO, debugging, clients.",
         desc="Six sections of copy-paste prompts from first page to admin dashboard, Urdu/RTL text, security review and client handover.",
         outcomes=["Fewer wasted credits", "Cleaner builds", "Faster delivery"], includes=["60 prompts", "6 sections", "Urdu/RTL prompts", "Debug prompts"], content=PROMPTS),
    dict(id=3, slug="project-spec-template", name="Project Spec Template", cat="build", fmt="docx", price=999, mrp=1999,
         tagline="One page before any prompt — pages, data, login, done.",
         desc="Editable spec table, a 'done' checklist, out-of-scope list and a prompt starter for your AI builder.",
         outcomes=["Clear builds", "Fewer rewrites", "Happy clients"], includes=["Spec table", "Done checklist", "Prompt starter"], content=None),
    dict(id=4, slug="tool-chooser-guide", name="Tool Chooser Guide", cat="learn", fmt="pdf", price=999, mrp=1999,
         tagline="AI builders vs AI code editors vs no-code — what to use when.",
         desc="Three tool types compared, six questions to choose, hosting and domain types, and credit-saving tips. Prices change — check official pages.",
         outcomes=["Right tool per project", "Less spending", "Exportable work"], includes=["Comparison table", "6 questions", "Hosting types"], content=TOOLS),
    dict(id=5, slug="ai-debugging-playbook", name="AI Debugging Playbook", cat="build", fmt="pdf", price=1499, mrp=2999, badge="Popular",
         tagline="Error → explain → fix → test → save. Plus rollback.",
         desc="A five-step debugging loop, how to escape AI fix-loops, a common-errors table and git basics in plain words.",
         outcomes=["Fewer stuck days", "Safe rollbacks", "Calmer builds"], includes=["5-step loop", "Errors table", "Git basics"], content=DEBUG),
    dict(id=6, slug="launch-deploy-checklist", name="Launch & Deploy Checklist", cat="ship", fmt="xlsx", price=999, mrp=1999,
         tagline="28 checks from content to handover — with progress %.",
         desc="Content, design, function, security, SEO, speed, launch and handover checks with a Todo/Done/N/A dropdown and progress.",
         outcomes=["No broken launches", "Professional handover", "Repeatable process"], includes=["28 checks", "Status dropdown", "Progress %"], content=launch),
    dict(id=7, slug="security-safety-checklist", name="Security & Safety Checklist", cat="ship", fmt="pdf", price=1499, mrp=2999, badge="Must-have",
         tagline="Secrets, database rules, forms, privacy, ownership.",
         desc="Six sections of checks every AI-built project needs before a client sees it — general guidance, not a security audit.",
         outcomes=["No leaked keys", "Protected data", "Client trust"], includes=["6 sections", "Leak response", "Handover checks"], content=SECURITY),
    dict(id=8, slug="client-pricing-calculator", name="Client Pricing Calculator", cat="sell", fmt="xlsx", price=1499, mrp=2999,
         tagline="Price vs hours and tool costs — margin and verdict in Rs.",
         desc="Build and meeting hours, your hourly value and tool costs give cost, profit, margin and a RAISE PRICE / OK / HEALTHY verdict.",
         outcomes=["No underpriced projects", "Confident quotes", "Clear packages"], includes=["20-row sheet", "Verdict formula", "Settings"], content=pricing),
    dict(id=9, slug="proposal-scope-template", name="Proposal & Scope Template", cat="sell", fmt="docx", price=1499, mrp=2999,
         tagline="Proposal, 10 agreement points, handover checklist.",
         desc="Editable proposal with deliverables and exclusions, agreement points (ownership, accounts, AI use) — not legal advice — and a handover table.",
         outcomes=["Clear scope", "Advance payments", "Fewer disputes"], includes=["Proposal", "10 agreement points", "Handover table"], content=None),
    dict(id=10, slug="client-hunting-scripts", name="Client Hunting Scripts", cat="sell", fmt="pdf", price=1499, mrp=2999,
         tagline="Free demo method, WhatsApp scripts, gigs, objections.",
         desc="Find local businesses without websites, send a demo page, follow up once, plus Fiverr/Upwork gig ideas, a discovery call and objection replies.",
         outcomes=["Warm conversations", "No spam", "More calls"], includes=["Demo method", "Scripts", "Gig ideas", "Objections"], content=HUNT),
    dict(id=11, slug="client-project-tracker", name="Client Project Tracker", cat="sell", fmt="xlsx", price=999, mrp=1999,
         tagline="Stages, deadlines, quotes, payments and balance.",
         desc="One row per project with stage dropdown, dates, quote, paid and an auto balance highlighted until it's cleared.",
         outcomes=["Paid on time", "Clear pipeline", "No missed deadlines"], includes=["50-row tracker", "Stage dropdown", "Auto balance"], content=tracker),
    dict(id=12, slug="30-day-build-plan", name="30-Day Build Plan", cat="learn", fmt="xlsx", price=999, mrp=1999,
         tagline="3 projects, a portfolio and your first proposals in 30 days.",
         desc="The course as a 30-day schedule with hours, auto dates and progress.",
         outcomes=["Daily focus", "3 live projects", "First proposals"], includes=["30 milestones", "Auto dates", "Progress"], content=plan30),
]

_DOCX = {"project-spec-template": ("Project Spec Template", SPEC), "proposal-scope-template": ("Proposal & Scope Template", PROPOSAL)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Shipforge Pro Pass", tagline="Course + 11 tools to build, launch and sell AI-made websites and apps.",
              price=7999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Pass: course + 11 tools [[Rs 7,999]]",
    kicker="Vibe coding course · Urdu · Pakistan",
    h1=("Prompt likho.", "Ship karo."),
    lead="AI builders se websites aur web apps banao — spec, prompts, debugging, security, launch aur clients. Ek course aur 11 tools, [[Roman Urdu + English]] mein.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "No earning promises"],
    hero_covers=["vibe-coding-course-urdu", "prompt-to-app-library", "security-safety-checklist"],
    how_title="Spec. Build. Ship.",
    steps=[("Spec pehle", "Tool chooser + one-page spec — AI ko pata ho kya banana hai."),
           ("Build with AI", "60 prompts aur debugging playbook — chhote steps, har step test."),
           ("Safe launch + clients", "Security + launch checklists, pricing, proposal aur client scripts.")],
    products_title="1 course. 11 tools.",
    products_sub="Seekho, build, launch & safety, clients — click karo aur andar dekho.",
    bundle_points=["Vibe Coding Course (Urdu)", "All 11 tools (PDF, Excel, Word)", "60 prompts + 28 launch checks", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Coding nahi aati — chalega?", "Haan, shuru karne ke liye. Course spec, testing aur debugging sikhata hai. Waqt ke sath thodi coding samajh khud aa jati hai."),
         ("Kaunse tools?", "Browser AI builders (Lovable/Bolt/Replit/v0 type) ya AI code editors (Cursor type). Hum kisi tool se affiliated nahi; free tiers se shuru karo."),
         ("Kya earning guarantee hai?", "Nahi. Course process, tools aur safety deta hai; clients aur income aap ki mehnat par hain."),
         ("AI se bani website safe hoti hai?", "Tabhi jab aap check karo. Security checklist secrets, database rules aur handover cover karti hai."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Pro Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Pro Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Shipforge ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="prompt", path="launch", tag="#launch", head="Prompt likho. [[Ship karo.]]", size=80,
         ask="Build a booking website for a dental clinic in Lahore. Pages: home, services, booking, contact. Mobile-first.",
         out=[("ok", "pages: home, services, booking, contact", ""), ("ok", "booking form → {b:bookings} table", ""), ("ok", "mobile check {g:390px}", ""),
              ("warn", "you test it. you own it.", ""), ("ok", "{g:live} → yoursite.netlify.app", "")]),
    dict(slug="word-of-year", kind="json", path="facts", tag="#vibecoding", head="2025 ka word: [[vibe coding]]", size=74,
         bigs=[("2025", "Collins Word of the Year: \"vibe coding\""), ("~8M", "Lovable users (company, Nov 2025)")],
         json=["{", '  {s:"word"}: {y:"vibe coding"},', '  {s:"meaning"}: {y:"AI writes code from plain-language prompts"},', '  {s:"your_job"}: {y:"spec, test, secure, deliver"}', "}"],
         source="Collins Dictionary (Nov 2025); TechCrunch, 10 Nov 2025"),
    dict(slug="spec-first", kind="diff", path="craft", tag="#prompting", head="Vague prompt vs [[spec prompt]]", size=74,
         blocks=[("vague", ["- make me a website for my clinic"]),
                 ("spec", ["+ Clinic: dental, Lahore. Users: patients.", "+ Pages: home, services (Rs prices), booking, contact.", "+ Booking: name, phone (03xx), date, time.",
                           "+ Save to table {b:bookings}. Admin list behind login.", "+ Style: clean, white + teal. Mobile-first.", "+ Build {y:home page only} first."])]),
    dict(slug="method", kind="log", path="method", tag="#method", head="Shipforge [[method]]", size=84, cmd="forge run {s:method}",
         lines=[("ok", "{w:01} spec likho — pages, data, login", ""), ("ok", "{w:02} ek feature, ek prompt", ""), ("ok", "{w:03} har step ke baad test", ""),
                ("ok", "{w:04} error? explain → fix → test", ""), ("ok", "{w:05} security + launch checklist", ""), ("ok", "{w:06} client ko handover", "")],
         done="✓ shipped — client approved"),
    dict(slug="security", kind="tests", path="safety", tag="#security", head="Client se pehle [[security test]]", size=72,
         tests=[(True, "forms save + confirm", ""), (True, "mobile 390px", ""), (True, "admin behind login", ""), (False, "API key found in frontend code", "src/app.js"),
                (True, "database access rules ON", ""), (True, "backups ON", "")],
         note="fix: key ko {y:.env} mein le jao + key rotate karo"),
    dict(slug="debug", kind="error", path="debug", tag="#debugging", head="Error aaya? [[Ghabrao mat.]]", size=76,
         err="TypeError: Cannot read properties of undefined (reading 'map')",
         fix="Pehle cause simple words mein samjhao, phir {g:sirf ye} fix karo. Data load hone se pehle list render ho rahi hai?",
         ok=[("ok", "loading + empty state added", ""), ("ok", "page works", "")]),
    dict(slug="project", kind="tree", path="project", tag="#structure", head="Ek client project [[andar se]]", size=76,
         items=[(0, "clinic-site/", ""), (1, "spec.md", "pehle yeh"), (1, "src/", ""), (2, "pages/", "home, booking…"), (2, "components/", "header, form"),
                (1, ".env", "secrets yahan, code mein nahi"), (1, "README.md", "setup + deploy"), (1, "HANDOVER.md", "client guide")]),
    dict(slug="clients", kind="prompt", path="clients", tag="#freelance", head="Pehla client: [[free demo]]", size=78, title="whatsapp-draft",
         ask="Aap ke clinic ke liye ek demo page banaya hai: [link]. Pasand aaye to complete site + booking form 7 din mein. Koi pressure nahi.",
         out=[("ok", "30 businesses list (no website)", ""), ("ok", "3 demo home pages", ""), ("ok", "1 polite follow-up — no spam", ""), ("info", "{d:no earning guarantees}", "")]),
    dict(slug="pro-pass", kind="offer", path="offer", tag="#propass", head="Course + 11 tools, [[ek price]]", size=72, cta="WhatsApp karo"),
]
CAPTIONS = [
    "Prompt likho. Ship karo. 🚀\nShipforge: vibe coding course (Roman Urdu + English) + 11 tools — spec, prompts, debugging, security, launch aur clients.\nOrder on WhatsApp 0314-7352474.\n#vibecoding #webdevelopment #pakistan",
    "Collins Dictionary ne 2025 ka Word of the Year chuna: \"vibe coding\" — AI se plain-language prompts ke zariye code. Aap ka kaam: spec, test, secure, deliver.\n#ai #coding #freelancing",
    "Vague prompt = credits zaya. Spec prompt = kaam ki website. Save karo. 📌\n#prompting #aitools",
    "Shipforge method: spec → ek feature ek prompt → test → fix → security → handover.\n#webdesign #pakistanfreelancers",
    "Client ko dene se pehle security test. API key frontend code mein? FAIL. .env mein le jao aur key rotate karo.\n#websecurity #vibecoding",
    "Error aaya? Ghabrao mat: exact error copy karo, cause samjho, sirf woh fix karo, test karo.\n#debugging #learntocode",
    "Ek client project andar se: spec.md, pages, components, .env (secrets), README aur handover guide.\n#webdev",
    "Pehla client kaise? 30 local businesses jin ki website nahi → free demo page → ek polite message. Spam nahi.\n#freelancing #localbusiness",
    "Pro Pass: course + 11 tools sirf Rs 7,999 — prompts, debugging playbook, security + launch checklists, pricing calculator, proposal, scripts, tracker, 30-day plan.\nWhatsApp 0314-7352474.\n#shipforge",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + YouTube Shorts + LinkedIn. Post 1 launch day, phir roz ek. Reels: screen recording — prompt → preview → fix → live. "
                "Sirf apne demo projects dikhao; client projects sirf permission ke sath. No earning screenshots.")

ADS = [
    dict(slug="course", kind="product", product="vibe-coding-course-urdu", head="Coding ke baghair? [[AI ke sath.]]", size=70, cta="WhatsApp karo"),
    dict(slug="pro-pass", kind="offer", path="offer", tag="#propass", head="Course + 11 tools [[Rs 7,999]]", size=70, cta="WhatsApp karo"),
    dict(slug="launch", kind="prompt", path="demo", tag="#demo", head="Ek prompt se [[live site]] tak", size=74,
         ask="Build a restaurant menu website in Urdu + English with prices in Rs and a WhatsApp order button.",
         out=[("ok", "menu pages + categories", ""), ("ok", "Urdu RTL text", ""), ("ok", "WhatsApp button", ""), ("ok", "{g:live} — you test, you deliver", "")]),
    dict(slug="prompts", kind="product", product="prompt-to-app-library", head="[[60 prompts]] jo kaam karte hain", size=70, cta="WhatsApp karo"),
    dict(slug="security", kind="tests", path="safety", tag="#security", head="AI ki website, [[aap ki zimmedari]]", size=66,
         tests=[(True, "forms + mobile", ""), (False, "secret key in code", ""), (True, "database rules ON", ""), (True, "backups ON", "")],
         note="Security & Safety Checklist — har project se pehle"),
    dict(slug="debug", kind="product", product="ai-debugging-playbook", head="Error loop se [[nikalna seekho]]", size=70, cta="WhatsApp karo"),
    dict(slug="spec", kind="diff", path="craft", tag="#spec", head="Credits bachao: [[spec pehle]]", size=74,
         blocks=[("before", ["- make an app for my school"]), ("after", ["+ School: fee tracker. Users: admin only.", "+ Table: students, month, paid (Rs).", "+ Login required. Build list page first."])]),
    dict(slug="pricing", kind="product", product="client-pricing-calculator", head="Project ka [[sahi rate]]", size=76, cta="WhatsApp karo"),
    dict(slug="clients", kind="product", product="client-hunting-scripts", head="Pehla client, [[bina spam]]", size=74, cta="WhatsApp karo"),
]
AD_COPY = [
    ("AI builders se websites aur apps banana seekho — spec, prompts, debugging, security, launch, clients. Roman Urdu + English.", "Vibe Coding Course (Urdu)", "Send WhatsApp message"),
    ("Course + 11 tools: prompts, debugging playbook, security + launch checklists, pricing calculator, proposal, scripts, tracker, 30-day plan. Rs 7,999.", "Shipforge Pro Pass", "Send WhatsApp message"),
    ("Restaurant menu site, clinic booking form, school fee tracker — ek prompt se shuru, testing ke sath live.", "Prompt se live site tak", "Learn more"),
    ("60 copy-paste prompts: pages, forms, database, Urdu text, SEO, debugging, client handover.", "Prompt-to-App Library", "Send WhatsApp message"),
    ("AI-built sites mein security ghaltiyan common hain. Client se pehle checklist chalao.", "Security & Safety Checklist", "Learn more"),
    ("Error → explain → fix → test → save. Loop se nikalne ka tareeqa.", "AI Debugging Playbook", "Send WhatsApp message"),
    ("Vague prompt credits khata hai. One-page spec se kaam seedha.", "Project Spec Template", "Learn more"),
    ("Hours, tools aur price → margin aur verdict. Rs mein.", "Client Pricing Calculator", "Send WhatsApp message"),
    ("Local businesses ke liye free demo method, WhatsApp scripts aur gig ideas — no spam.", "Client Hunting Scripts", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 18–35, students + freelancers + small business (Advantage+). Rs 1,500–3,000/day; start with ads 01, 02, 03, 05. "
           "No earning claims; show only your own demo projects.")

RESEARCH_SUMMARY = ("**Why this niche:** Collins named \"vibe coding\" its 2025 Word of the Year; AI app builders grew fast (Lovable reported ~8M users in Nov 2025). "
                    "Pakistani freelancers and students want to build sites/apps for local businesses and gigs. Shipforge adds what the tools don't: spec, testing, security and client process.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Pro Pass), quick replies, labels.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Proof** — build 3 demo projects yourself and record screen reels (prompt → fix → live).
5. **Socials** — logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
6. **Ads** — ads 01, 02, 03, 05 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no software/course named 'Shipforge' (3 Dec 2026; only an unrelated hobby ship-design tool); do a trademark check.\n"
              "- Domain shipforge.pk and handles not purchased.\n"
              "- Tool names are mentioned factually; prices/limits change — re-check before updates. Not affiliated with any tool.")
