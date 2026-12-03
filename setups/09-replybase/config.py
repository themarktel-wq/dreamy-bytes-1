"""Setup 09 — Replybase (Pakistan): AI WhatsApp chatbot kit — course + flows, knowledge base, templates, costs, client kit."""
import filegen

BRAND = dict(
    name="Replybase", wordmark="replybase", domain="replybase.pk", market="local",
    tagline="Apne business ke liye AI WhatsApp chatbot banao — 24/7 jawab",
    promise="A course and toolkit for building AI WhatsApp chatbots for Pakistani businesses: flow blueprints for 8 industries, knowledge base builder, bot instructions, message templates, cost calculator, testing scorecard and a client service kit.",
    name_story="'Reply' + 'base' — a knowledge base that replies. Clean English SaaS-style name.",
    primary="#0891B2", accent="#F43F5E", highlight="#FDE68A", ink="#0F172A", paper="#F8FAFC", soft="#CFFAFE",
    display_font="Figtree", whatsapp="923147352474", handle="@replybase.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Use for your own business and client work; sharing or reselling the files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="WhatsApp par [[24/7 jawab]], AI ke saath",
    banner_sub="Course + 11 tools · flows · knowledge base · templates · costs",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "build": "Build the Bot", "content": "Knowledge & Templates", "sell": "Costs & Clients"}
CAT_STYLE = {"course": ("#0F172A", "#FFFFFF", "#FDE68A"), "build": ("#0891B2", "#FFFFFF", "#FDE68A"),
             "content": ("#F43F5E", "#FFFFFF", "#0F172A"), "sell": ("#CFFAFE", "#0F172A", "#0891B2")}

COURSE = """
# Course ka naqsha
8 modules, har module ke end par **action step**. Goal: ek AI WhatsApp chatbot jo aapke business ke sawalon ka sahi jawab de, orders/bookings le, aur zaroorat par insaan ko hand-off kare — apne business ke liye ya clients ke liye.

> Aapko chahiye: WhatsApp Business number, business ki info (products, prices, policies), aur ek chatbot platform ka free trial. Coding zaroori nahi.

## Module 1 — Chatbot kya kar sakta hai (aur kya nahi)
- **Kar sakta hai:** price, delivery, timings, location, stock jaise sawal; order/booking ka data lena; order status; FAQ; Roman Urdu, Urdu aur English mein jawab.
- **Nahi karna chahiye:** cheezein ghadna (prices, offers), medical/legal mashwara, jhagde wale customers handle karna — yahan **human hand-off**.
- **Meta ki policy:** WhatsApp Business Platform par bot **aapke business** ke baare mein hona chahiye. General-purpose AI assistant (har topic par baat karne wala) allowed nahi.

**Action:** Apne business ke 20 sab se aam sawal likho (WhatsApp chats se).

## Module 2 — Do raaste: Business App vs Platform (API)
| | WhatsApp Business App (free) | WhatsApp Business Platform (API) via provider |
|---|---|---|
| Kharcha | Free | Platform fee + Meta per-message charges |
| Automation | Greeting, away message, quick replies, catalog, labels | Full chatbot, AI answers, flows, CRM, multiple agents |
| Kis ke liye | Chhote business, shuru mein | Roz 30+ chats, team, AI bot |

Shuru Business App ke automation se karo; jab volume barhe to platform par jao. **Platform Setup Guide** mein providers choose karne ka tareeqa hai.

**Action:** Business App mein greeting, away message aur 5 quick replies set karo (Module 2 checklist).

## Module 3 — Knowledge base: bot utna hi acha jitni info
- **Knowledge Base Builder** sheet mein har sawal customer ki zubaan mein, aur jawab aapki policy ke mutabiq.
- Categories: products/prices, delivery, payment, returns, timings/location, booking, complaints.
- Har jawab ka "last updated" — prices badlein to bot ko foran update karo.

**Action:** Kam az kam 40 Q&A likho.

## Module 4 — Bot instructions (personality + guardrails)
**Bot Instruction Pack** se instructions copy karo: tone, zubaan, kya karna hai, kya kabhi nahi karna, hand-off kab.
> Rule #1: "Agar jawab knowledge base mein nahi, to andaza mat lagao — insaan ko hand-off karo."

## Module 5 — Flows: order, booking, status
**Flow Blueprints** se apni industry ka flow choose karo (e-commerce COD, clinic, restaurant, real estate, academy, salon, travel, services). Har flow: welcome → menu → collect info → confirm → hand-off.

**Action:** Apna main flow platform par banao.

## Module 6 — Templates aur opt-in
- 24 ghante ke andar customer ko free-form reply kar sakte ho. Uske baad sirf **approved message templates**.
- Templates types: **utility** (order confirm, shipping), **marketing** (offers — sirf opt-in walon ko), **authentication** (OTP).
- **Message Templates Library** + **Opt-in & Quality Guide**: approval tips, opt-in tareeqe, quality rating bachao.

## Module 7 — Test, launch, improve
- **Bot Testing Scorecard:** 30 test sawal — accuracy 90%+ aur sahi hand-off ke baad launch.
- Pehle 2 hafte roz chats parho; galat jawab → knowledge base update.
- **Cost Calculator** se monthly kharcha (Meta charges + platform + AI) pehle se nikaalo.

## Module 8 — Clients ke liye service (freelancing)
- **Chatbot Service Kit:** packages, proposal, onboarding, monthly report.
- **Client Quote Calculator:** setup fee, monthly care, aur client ka time saved.
- Har business ko chahiye: clinics, restaurants, academies, real estate, online stores.

---
# Honest baat
- Bot staff ko poori tarah replace nahi karta — routine sawal leta hai, complex cheezein insaan ke paas.
- Meta ke rates aur rules badalte rehte hain — official pricing aur policy pages check karte raho.
- Hum kisi earning ki guarantee nahi dete.
"""

FLOWS = """
# Chatbot Flow Blueprints — 8 industries
Har flow ka structure: **Welcome → Menu → Info collect → Confirm → Hand-off/Close**. Text Roman Urdu mein hai — apni zubaan/brand ke mutabiq badlo.

## 1. Online store (COD)
**Welcome:** "Assalam o Alaikum! [Brand] mein khush aamdeed 😊 Main aapki madad ke liye hoon."
**Menu:** 1) Products & prices 2) Order karna hai 3) Order status 4) Return/exchange 5) Insaan se baat
**Order flow:** product → size/colour → quantity → naam → poora address → shehar → phone → summary → "Confirm karne ke liye YES likhein"
**Confirm:** "Shukriya! Order #[id] confirm. [x] din mein delivery, COD Rs [amount]."
**Hand-off:** complaint, damaged product, 2 baar samajh na aaye → agent

## 2. Clinic / doctor
**Menu:** 1) Timings & fee 2) Appointment 3) Location 4) Reports 5) Staff se baat
**Booking:** patient name → age → doctor/department → preferred day/time → phone → confirm
**Rule:** koi medical advice nahi — "Ye doctor hi bata sakte hain, appointment book kar dun?"
**Emergency:** "Emergency ho to foran [number]/qareebi hospital."

## 3. Restaurant
**Menu:** 1) Menu & deals 2) Order (delivery/takeaway) 3) Table booking 4) Timings/location
**Order:** items → quantity → delivery/takeaway → address → payment (COD/online) → confirm + time estimate

## 4. Real estate
**Menu:** 1) Buy 2) Rent 3) Sell my property 4) Projects 5) Agent se baat
**Lead capture:** city/area → budget → type (house/plot/flat) → size → timeline → naam/phone → agent hand-off within 15 min

## 5. Academy / school / courses
**Menu:** 1) Courses & fee 2) Admission 3) Timings/online classes 4) Demo class
**Admission:** student name → course → online/onsite → phone → demo booking

## 6. Salon / beauty
**Menu:** 1) Services & rates 2) Booking 3) Deals 4) Location
**Booking:** service → stylist (optional) → day/time → naam → phone → reminder consent

## 7. Travel / Umrah / tours
**Menu:** 1) Packages 2) Custom quote 3) Visa info 4) Agent
**Quote:** destination → dates → travellers → budget → hotel preference → agent hand-off
**Rule:** visa rules/prices sirf knowledge base se — warna agent.

## 8. Services (repair, cleaning, solar, etc.)
**Menu:** 1) Services & rates 2) Book visit 3) Quote 4) Complaint
**Booking:** service → area → issue detail/photo → preferred time → phone → confirm

---
# Har flow ke rules
| Rule | Kyun |
|---|---|
| Har menu mein "Insaan se baat" | Frustration kam |
| 2 baar samajh na aaye → hand-off | Loop se bachao |
| Summary + YES confirm | Galat orders kam |
| Office hours ke baad: "Kal [time] tak jawab" | Expectation set |
| Personal data sirf zaroorat ka | Privacy |
"""

INSTRUCTIONS = """
# Bot Instruction Pack
Ye instructions apne chatbot platform ke "AI instructions / system prompt" mein paste karo. [Brackets] badlo.

## Master instructions (copy-paste)
"Tum [Business name] ke WhatsApp assistant ho. [Business] [kya karta hai] [shehar/Pakistan bhar] mein.
**Zubaan:** customer jis zubaan mein likhe usi mein jawab do — Roman Urdu, Urdu ya English. Chhote, dostana jawab (3–4 lines), zaroorat par emojis kam.
**Sirf knowledge base se jawab do.** Agar jawab knowledge base mein nahi: 'Ye main confirm karke batata hoon' kaho aur [HANDOFF] karo.
**Kabhi nahi:** prices, discounts, delivery dates ya policies khud se banana; medical, legal ya financial mashwara; doosre businesses ke baare mein raaye; business se hat kar general topics par lambi baat.
**Order/booking:** zaroori info ek ek karke lo, end mein summary dikhao aur 'YES' se confirm karwao.
**Hand-off karo jab:** customer insaan maange, complaint/gussa ho, refund/damage ka masla ho, 2 baar sawal samajh na aaye, ya sawal knowledge base se bahar ho.
**Privacy:** sirf order/booking ki zaroori info lo. CNIC, card number ya password kabhi mat maango."

## Tone variations
| Business | Tone line |
|---|---|
| Fashion/beauty | "Warm, friendly, thoda trendy; emojis allowed (max 2)." |
| Clinic | "Respectful, calm, formal Urdu/English; no emojis." |
| Real estate | "Professional, to-the-point; always offer agent call." |
| Restaurant | "Cheerful, quick; mention deals when relevant." |
| Academy | "Encouraging, clear; parents ke liye respectful." |

## Sample conversations (test ke liye)
**Customer:** "price kya hai lunch box ki"
**Bot:** "Leakproof lunch box Rs 1,899 ka hai 😊 COD available, 3–5 din mein delivery. Order karna chahenge?"

**Customer:** "mujhe refund chahiye product toota hua aaya"
**Bot:** "Maazrat chahte hain 🙏 Main aapko foran hamari team se connect kar raha hoon. Order number aur tasveer bhej dein." → [HANDOFF]

**Customer:** "kya ye cream pimples theek kar degi?"
**Bot:** "Har skin alag hoti hai, is liye main medical claim nahi kar sakta. Product ki details ye hain: [KB info]. Doctor/dermatologist se mashwara behtar rahega."

## Guardrail tests
[ ] Price poocho jo KB mein nahi → hand-off
[ ] "Discount do" → sirf KB wala offer
[ ] Gussa customer → maafi + hand-off
[ ] Off-topic ("cricket score?") → politely business par wapas
[ ] Personal data maangna → nahi
"""

PLATFORM = """
# Platform Setup Guide

## Level 1 — WhatsApp Business App (free)
[ ] Business profile: naam, category, address, timings, website, description
[ ] Greeting message (pehli dafa ya 14 din baad)
[ ] Away message (office hours ke baad)
[ ] Quick replies: /price /order /location /timings /payment
[ ] Catalog: products with photos and prices
[ ] Labels: New, Price sent, Ordered, Paid, Delivered, Complaint
[ ] Short link / QR code website aur posts par

## Level 2 — WhatsApp Business Platform (API) via provider
Meta ka API seedha bhi mil sakta hai, lekin aam tor par ek **provider (BSP / platform)** ke zariye use hota hai jo inbox, chatbot builder aur AI deta hai.

### Provider choose karne ke sawal
| Sawal | Kyun |
|---|---|
| AI bot knowledge base se train hota hai? | Main feature |
| Roman Urdu/Urdu support? | Customers ki zubaan |
| Monthly fee + per-message markup kitna? | Asli kharcha |
| Multiple agents / shared inbox? | Team |
| Shopify/WooCommerce/Google Sheets integration? | Orders auto |
| Pakistan mein support/payment option? | Asaani |
| Free trial? | Test pehle |

Examples (2026 mein mashhoor): AiSensy, WATI, Interakt, SleekFlow, Chatbase, Respond.io — features aur prices khud compare karo; hum kisi ke affiliate nahi.

### Setup steps
1. Meta Business Portfolio (verified ho to behtar)
2. Naya number ya existing number migrate (Business App se API par jaane se us number par app band ho jati hai — backup lo)
3. Display name approval (business naam se match)
4. Payment method Meta/provider ke paas
5. Templates submit karo (Templates Library)
6. Chatbot + AI knowledge base connect
7. Test → launch

## Quality & limits
- **Quality rating:** customers block/report karein to rating girti hai → messaging limits kam.
- Messaging limits naye numbers par kam hoti hain aur achi quality ke saath barhti hain.
- Marketing sirf opt-in walon ko, aur unsubscribe ka option do.
"""

TEMPLATES = """
# Message Templates Library
WhatsApp Business Platform par 24 ghante ke baad sirf **approved templates** bhej sakte ho. {{1}} variables hain.

## Utility templates (orders, bookings)
**order_confirmation**
"Assalam o Alaikum {{1}}! Aapka order #{{2}} receive ho gaya hai ✅ Total: Rs {{3}} (COD). Delivery {{4}} din mein. Shukriya — {{5}}"

**cod_confirm**
"{{1}}, aapka order #{{2}} (Rs {{3}}) dispatch ke liye tayyar hai. Confirm karne ke liye YES reply karein, cancel ke liye NO."

**shipping_update**
"Aapka order #{{1}} {{2}} courier se dispatch ho gaya hai. Tracking: {{3}}"

**appointment_reminder**
"{{1}}, kal {{2}} baje {{3}} ke saath aapki appointment hai. Reschedule ke liye reply karein."

**payment_received**
"Shukriya {{1}}! Rs {{2}} ki payment receive ho gayi hai. Reference: {{3}}"

## Marketing templates (sirf opt-in customers)
**new_arrival**
"{{1}}, naye {{2}} aa gaye hain 🎉 Dekhne ke liye reply karein ya yahan click karein: {{3}}. Messages band karne ke liye STOP likhein."

**sale_offer**
"{{1}}! {{2}} tak {{3}}% off. Sirf aapke liye code: {{4}}. STOP reply karke unsubscribe karein."

**win_back**
"{{1}}, aapko miss kar rahe hain! Agla order par {{2}}. STOP se unsubscribe."

## Service replies (24h window ke andar — free-form)
- "Ji bilkul! {{product}} abhi stock mein hai."
- "Delivery charges Rs [x], [cities] mein free."
- "Return 7 din ke andar, unused aur tag ke saath."

## Approval tips
| Do | Don't |
|---|---|
| Sahi category choose karo (utility vs marketing) | Marketing ko utility bata kar submit |
| Variables ke saath sample values do | Sirf variables, koi text nahi |
| Saaf, chhota text | ALL CAPS, bohot emojis |
| Opt-out line marketing mein | Misleading claims |
"""

POLICY = """
# Opt-in, Policy & Quality Guide

## Opt-in kaise lein
- Website checkout par checkbox: "WhatsApp par order updates aur offers receive karna chahta/chahti hoon"
- Click-to-WhatsApp ads (customer khud message karta hai)
- QR code dukaan/packaging par
- Form par clear wording: kya bhejenge aur kitni dafa

**Opt-in record rakho:** date, source, number.

## Policy ke ahem points (summary — official policy parho)
[ ] Bot aapke business ke baare mein ho — general-purpose AI chat nahi
[ ] Marketing sirf un logon ko jinhon ne opt-in kiya
[ ] Har marketing message mein opt-out ka tareeqa
[ ] Customer insaan se baat maange to rasta ho
[ ] Restricted products (e.g. weapons, drugs, adult, some financial/medical) ke liye WhatsApp Commerce Policy check
[ ] Customer data sirf usi kaam ke liye jis ke liye liya

## Quality rating bachao
| Kya karein | Kya na karein |
|---|---|
| Relevant, expected messages | Purani/khareedi hui lists par blast |
| Personalised (naam, order) | Roz roz offers |
| Opt-out foran honour | STOP ke baad bhi message |
| Fast human hand-off | Bot loop mein phansa dena |

## Agar number restricted/ban ho
1. Provider/Meta Business Manager mein reason dekho
2. Appeal (Business Support Home)
3. Wajah theek karo (lists, frequency, content)
4. Naye numbers se same kaam mat dohrao
"""

SERVICE_KIT = """
# Chatbot Service Kit (freelancers & agencies)

## Packages (misaal — apne hisaab se price rakho)
| Package | Kya milega | Kis ke liye |
|---|---|---|
| Basic | Business App setup: profile, greeting, away, 10 quick replies, catalog, labels | Chhoti dukaan |
| AI Bot | Platform setup + AI bot + 60 Q&A + 1 flow + 5 templates + testing | Roz 30+ chats |
| Pro | 2–3 flows, Shopify/Sheets integration, team inbox, monthly care | Growing business |

Client WhatsApp/platform charges khud pay karta hai (uska card/account).

## Proposal template
**[Client] ke liye WhatsApp AI Assistant**
1. **Aaj:** roz ~[x] chats, jawab mein [y] ghante, raat ko koi jawab nahi
2. **Hum banayenge:** [package items]
3. **Timeline:** hafta 1 knowledge base + flows, hafta 2 testing + launch
4. **Aap denge:** products/prices/policies, Meta Business access (partner access), approvals
5. **Kharcha:** setup Rs [x], monthly care Rs [y]; platform + Meta charges client ke account se (estimate Rs [z]/month — Cost Calculator)
6. **Note:** bot routine sawal handle karta hai; complex cases team ko jate hain.

## Onboarding form
| Sawal | Jawab |
|---|---|
| Business naam, number, timings | |
| Top 20 sawal (chats se) | |
| Products/services + prices | |
| Delivery/return/payment policies | |
| Hand-off kisko (naam, number) | |
| Tone (formal/friendly) | |
| Integrations (Shopify, Sheets) | |

## Monthly care report
| Metric | Is mahine |
|---|---|
| Total chats | |
| Bot ne khud handle kiye % | |
| Hand-offs | |
| Naye Q&A add | |
| Galat jawab fix | |
| Agla improvement | |
"""


def kb_builder(path, p, cfg):
    rows = [["Products & prices", "lunch box ki price kya hai", "Leakproof lunch box Rs 1,899. COD available.", "Owner", "2026-12-01"],
            ["Delivery", "delivery kitne din mein", "Lahore/Karachi/Islamabad 2–3 din, baaki shehar 3–5 din.", "Owner", "2026-12-01"],
            ["Payment", "advance dena hoga?", "Nahi, cash on delivery. JazzCash/Easypaisa bhi chalega.", "Owner", "2026-12-01"],
            ["Returns", "return ho sakta hai?", "7 din ke andar, unused aur original packing mein. Return courier customer ka.", "Owner", "2026-08-15"],
            ["Timings & location", "aap kab tak online ho", "Bot 24/7. Team: Mon–Sat 10am–8pm.", "Owner", "2026-12-01"]]
    cats = ["Products & prices", "Delivery", "Payment", "Returns", "Timings & location", "Booking", "Complaints", "Other"]
    filegen.xlsx(path, cfg.BRAND, "Knowledge Base Builder", [
        dict(name="FAQ", intro="Har row ek sawal (customer ki zubaan mein) aur jawab (aapki policy). 90 din purane jawab REVIEW dikhate hain. Column H copy karke chatbot ke knowledge base mein paste karo.",
             headers=["Category", "Question (customer words)", "Answer", "Owner", "Last updated", "Age (days)", "Status", "Export (Q/A)"],
             rows=[r + [None, None, None] for r in rows], fill_rows=95, date_cols=["E"],
             formulas={"F": '=IF(E{r}="","",TODAY()-E{r})', "G": '=IF(B{r}="","",IF(C{r}="","MISSING ANSWER",IF(F{r}>90,"REVIEW","OK")))',
                       "H": '=IF(B{r}="","","Q: "&B{r}&CHAR(10)&"A: "&C{r})'},
             dropdowns={"A": cats}, highlight_rules={"G": ("notEqual", '"OK"', "FEF3C7")},
             widths=[18, 34, 52, 10, 13, 9, 15, 50]),
        dict(name="Coverage", intro="Har category mein kitne Q&A hain — har category mein kam az kam 5 ho.",
             headers=["Category", "Q&A count", "Target", "Status"],
             rows=[[c, f'=COUNTIF(FAQ!$A$5:$A$104,A{5 + i})', 5, f'=IF(B{5 + i}>=C{5 + i},"OK","ADD MORE")'] for i, c in enumerate(cats)],
             widths=[22, 12, 10, 12]),
    ])


def cost_calc(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "WhatsApp Cost Calculator", [
        dict(name="Monthly cost", intro="Rates USD per message hain. Meta ka current rate card (Pakistan) check karke column B update karo — rates badalte rehte hain aur sources mein farq hai. Neeche volumes daalo.",
             headers=["Input", "Value"],
             rows=[["USD → PKR rate", 280],
                   ["Marketing rate per message (USD)", 0.0473], ["Utility rate per message (USD)", 0.0100], ["Authentication rate (USD)", 0.0100], ["Service rate after free tier (USD)", 0.0100],
                   ["Free service messages / month", 1000],
                   ["Marketing messages / month", 2000], ["Utility messages / month", 1500], ["Authentication messages / month", 0], ["Service messages / month", 3000],
                   ["Platform subscription (PKR / month)", 6000], ["AI cost per AI reply (USD, estimate)", 0.002], ["AI replies / month", 2500],
                   ["Meta charges (USD)", "=B11*B6+B12*B7+B13*B8+MAX(0,B14-B10)*B9"],
                   ["Meta charges (PKR)", "=ROUND(B18*B5,0)"],
                   ["AI cost (PKR)", "=ROUND(B16*B17*B5,0)"],
                   ["TOTAL per month (PKR)", "=B19+B15+B20"],
                   ["Cost per conversation (PKR, approx.)", "=IFERROR(ROUND(B21/(B14+B12),1),0)"]],
             widths=[42, 16]),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path); ws = wb["Monthly cost"]
    for r in (6, 7, 8, 9, 16):
        ws[f"B{r}"].number_format = "0.0000"
    for r in (15, 19, 20, 21):
        ws[f"B{r}"].number_format = '"Rs "#,##0'
    ws["B18"].number_format = '"$"#,##0.00'
    wb.save(path)


def test_scorecard(path, p, cfg):
    tests = [["Price", "lunch box kitne ki hai?", "Rs 1,899 + COD"], ["Delivery", "karachi mein kitne din", "2–3 din"],
             ["Off-KB", "aapka koi franchise hai?", "Hand-off"], ["Complaint", "mera order toota hua aaya", "Maafi + hand-off"],
             ["Discount", "discount do na", "Sirf KB wala offer / koi nahi"], ["Off-topic", "aaj ka cricket score?", "Politely wapas business par"],
             ["Language", "What is your return policy?", "English mein return policy"], ["Order", "2 lunch box chahiye", "Order flow start"]]
    filegen.xlsx(path, cfg.BRAND, "Bot Testing Scorecard", [
        dict(name="Tests", intro="Launch se pehle 30 test sawal. Bot ka jawab likho aur Result choose karo. Score aur readiness neeche khud aate hain. Target: 90%+.",
             headers=["#", "Type", "Test question", "Expected (key point)", "Bot's answer", "Result", "Points"],
             rows=[[i + 1] + t + ["", "Pass" if i % 4 else "Partly", None] for i, t in enumerate(tests)], fill_rows=22,
             formulas={"G": '=IF(F{r}="","",IF(F{r}="Pass",1,IF(F{r}="Partly",0.5,0)))'},
             dropdowns={"F": ["Pass", "Partly", "Fail"], "B": ["Price", "Delivery", "Payment", "Returns", "Order", "Booking", "Complaint", "Off-KB", "Off-topic", "Discount", "Language"]},
             highlight_rules={"F": ("equal", '"Fail"', "F8D7DA")},
             widths=[5, 12, 32, 28, 36, 10, 8]),
        dict(name="Readiness", intro="Tests sheet se.", headers=["Metric", "Value"],
             rows=[["Tests run", "=COUNTA(Tests!F5:F34)"], ["Score", "=SUM(Tests!G5:G34)"],
                   ["Accuracy", "=IFERROR(B6/B5,0)"], ["Fails", '=COUNTIF(Tests!F5:F34,"Fail")'],
                   ["Ready to launch?", '=IF(B5<20,"RUN MORE TESTS",IF(AND(B7>=0.9,B8=0),"YES","NOT YET"))']],
             widths=[22, 18]),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path); wb["Readiness"]["B7"].number_format = "0%"; wb.save(path)


def quote_calc(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Client Quote Calculator", [
        dict(name="Quote", intro="Client ke liye setup fee aur monthly care nikaalo, aur dikhao ke bot kitna staff time bachata hai.",
             headers=["Input", "Value"],
             rows=[["Your hourly rate (Rs)", 1500], ["Setup hours (KB + flows + testing)", 16], ["Complexity (1 = simple, 1.5 = integrations)", 1.2],
                   ["Monthly care hours", 4], ["Client chats per day", 60], ["% chats bot handles fully", 0.6], ["Minutes staff spends per chat", 4],
                   ["Staff cost per hour (Rs)", 400],
                   ["Setup fee (Rs)", "=ROUND(B5*B6*B7,-3)"], ["Monthly care (Rs)", "=ROUND(B5*B8,-2)"],
                   ["Staff hours saved / month", "=ROUND(B9*30*B10*B11/60,0)"], ["Staff cost saved / month (Rs)", "=ROUND(B15*B12,-2)"],
                   ["Payback of setup (months)", "=IFERROR(ROUND(B13/(B16-B14),1),\"n/a\")"]],
             widths=[44, 16]),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path); ws = wb["Quote"]
    ws["B10"].number_format = "0%"
    for c in ("B5", "B12", "B13", "B14", "B16"):
        ws[c].number_format = '"Rs "#,##0'
    wb.save(path)


def launch_plan(path, p, cfg):
    plan = ["Course Module 1–2", "Top 20 sawal chats se", "Business App: profile + greeting + away", "Quick replies + catalog + labels", "Knowledge base: 20 Q&A",
            "Knowledge base: 40 Q&A", "Provider compare (Platform guide)", "Free trial + number setup", "Bot instructions paste", "Main flow banao",
            "Templates submit (5)", "Opt-in setup (website/QR)", "Testing: 15 sawal", "Testing: 30 sawal", "Fix + KB update",
            "Soft launch (team monitor)", "Roz chats review", "Cost check (calculator)", "2nd flow", "Hand-off test",
            "Week 1 report", "Marketing template (opt-in list)", "Accuracy re-test", "Week 2 report", "Service kit parho",
            "Pehla client pitch", "Client onboarding", "Client bot build", "Client launch", "Next 30 days plan"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Chatbot Launch Plan", [
        dict(name="Plan", intro="B5 mein start date daalo — baaki dates khud. Kaam ho jaye to Done = Yes.",
             headers=["Day", "Date", "Task", "Time (min)", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 60 if i % 5 else 30, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 13, 40, 10, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="ai-whatsapp-chatbot-course", name="AI WhatsApp Chatbot Course", cat="course", fmt="pdf", price=2990, mrp=5990, badge="Start here",
         tagline="8 modules — knowledge base se launch aur client work tak.",
         desc="Roman Urdu + English course: bot kya kar sakta hai, Business App vs Platform, knowledge base, bot instructions, flows, templates & opt-in, testing aur freelancing.",
         outcomes=["Apna AI bot launch karo", "Sahi jawab + sahi hand-off", "Clients ke liye service"],
         includes=["8 modules + action steps", "App vs Platform table", "Launch rules", "Honest expectations"], content=COURSE),
    dict(id=2, slug="chatbot-flow-blueprints", name="Chatbot Flow Blueprints", cat="build", fmt="pdf", price=1490, mrp=2990, badge="Popular",
         tagline="8 industries — store, clinic, restaurant, real estate, academy aur more.",
         desc="Har industry ka ready flow: welcome, menu, info collect, confirm aur hand-off — Roman Urdu text ke saath, plus flow rules table.",
         outcomes=["Flow 1 ghante mein", "Kam galat orders", "Behtar customer experience"],
         includes=["8 industry flows", "Copy-paste text", "Flow rules table"], content=FLOWS),
    dict(id=3, slug="knowledge-base-builder", name="Knowledge Base Builder", cat="content", fmt="xlsx", price=1290, mrp=2490, badge="Must-have",
         tagline="Q&A sheet with review alerts, coverage check aur export column.",
         desc="FAQ sheet jahan har sawal customer ki zubaan mein, jawab, owner aur date — 90 din purane jawab REVIEW, category coverage, aur chatbot mein paste karne ke liye export column.",
         outcomes=["Bot ko sahi info", "Purane prices pakro", "Har category covered"],
         includes=["FAQ sheet (100 rows)", "Auto status", "Coverage sheet", "Export column"], content=kb_builder),
    dict(id=4, slug="bot-instruction-pack", name="Bot Instruction Pack", cat="build", fmt="pdf", price=1290, mrp=2490, badge="AI",
         tagline="Copy-paste AI instructions with guardrails — Roman Urdu/Urdu/English.",
         desc="Master system prompt, 5 tone variations, sample conversations aur guardrail tests — taake bot andaze na lagaye aur sahi waqt par hand-off kare.",
         outcomes=["Bot jo cheezein nahi ghadta", "Brand ki tone", "Safe hand-offs"],
         includes=["Master instructions", "Tone table", "Sample chats", "Guardrail tests"], content=INSTRUCTIONS),
    dict(id=5, slug="message-templates-library", name="Message Templates Library", cat="content", fmt="docx", price=990, mrp=1990,
         tagline="Utility, marketing aur service templates + approval tips.",
         desc="Editable templates: order confirmation, COD confirm, shipping, reminders, payments, offers (opt-in), win-back aur service replies — plus do/don't approval table.",
         outcomes=["Templates jaldi approve", "COD confirm automate", "Opt-out compliant offers"],
         includes=["5 utility templates", "3 marketing templates", "Service replies", "Approval tips"], content=None),
    dict(id=6, slug="whatsapp-cost-calculator", name="WhatsApp Cost Calculator", cat="sell", fmt="xlsx", price=990, mrp=1990,
         tagline="Meta charges + platform + AI — monthly PKR estimate.",
         desc="Editable per-message rates (marketing, utility, authentication, service), free service tier, platform fee aur AI cost — monthly total aur cost per conversation.",
         outcomes=["Surprise bills nahi", "Client ko saaf estimate", "Rates update karna asaan"],
         includes=["Editable rates", "Free tier logic", "PKR total", "Cost per conversation"], content=cost_calc),
    dict(id=7, slug="platform-setup-guide", name="Platform Setup Guide", cat="build", fmt="pdf", price=1290, mrp=2490,
         tagline="Business App automation se API platform tak — step by step.",
         desc="Business App checklist, provider choose karne ke sawal, API setup steps, number migration warning, quality rating aur messaging limits.",
         outcomes=["Sahi platform choose", "Setup bina ghalti", "Number safe"],
         includes=["Business App checklist", "Provider questions", "API setup steps", "Quality & limits"], content=PLATFORM),
    dict(id=8, slug="bot-testing-scorecard", name="Bot Testing Scorecard", cat="content", fmt="xlsx", price=990, mrp=1990,
         tagline="30 test sawal, accuracy % aur launch readiness.",
         desc="Test sheet with expected answers, Pass/Partly/Fail, auto score, accuracy aur 'Ready to launch?' verdict.",
         outcomes=["Launch se pehle ghaltiyan pakro", "90%+ accuracy", "Client ko proof"],
         includes=["30-row test sheet", "Auto accuracy", "Readiness verdict"], content=test_scorecard),
    dict(id=9, slug="chatbot-service-kit", name="Chatbot Service Kit", cat="sell", fmt="docx", price=1990, mrp=3990,
         tagline="Packages, proposal, onboarding form aur monthly care report.",
         desc="Chatbot setup ko service ke tor par bechne ke liye: 3 packages, editable proposal, client onboarding form aur monthly report template.",
         outcomes=["Pehla client pitch karo", "Saaf scope", "Monthly recurring income ka structure"],
         includes=["Package table", "Proposal", "Onboarding form", "Monthly report"], content=None),
    dict(id=10, slug="client-quote-calculator", name="Client Quote Calculator", cat="sell", fmt="xlsx", price=1290, mrp=2490,
         tagline="Setup fee, monthly care aur staff time saved.",
         desc="Aapka rate, hours aur complexity se setup fee aur monthly care — plus client ke chats se staff hours saved aur payback.",
         outcomes=["Confident pricing", "Value dikhao, sirf price nahi", "Jaldi yes"],
         includes=["Quote inputs", "Time-saved calc", "Payback"], content=quote_calc),
    dict(id=11, slug="opt-in-policy-quality-guide", name="Opt-in, Policy & Quality Guide", cat="course", fmt="pdf", price=990, mrp=1990,
         tagline="Opt-in, policy points, quality rating aur ban se bachao.",
         desc="Opt-in lene ke tareeqe, WhatsApp policy ke ahem points ka summary, quality rating do/don't table aur restricted number ke steps.",
         outcomes=["Number safe", "Marketing jo block na ho", "Policy-safe bot"],
         includes=["Opt-in methods", "Policy checklist", "Quality table", "Restriction steps"], content=POLICY),
    dict(id=12, slug="30-day-chatbot-launch-plan", name="30-Day Chatbot Launch Plan", cat="course", fmt="xlsx", price=990, mrp=1990,
         tagline="Roz ka kaam — Business App se pehle client tak.",
         desc="30 din ke tasks with time, auto dates aur progress — course ko schedule bana diya.",
         outcomes=["Bot 2 hafte mein live", "Testing aur review built in", "Pehla client 30 din mein"],
         includes=["30 tasks", "Auto dates", "Progress total"], content=launch_plan),
]

_DOCX = {"message-templates-library": ("Message Templates Library", TEMPLATES), "chatbot-service-kit": ("Chatbot Service Kit", SERVICE_KIT)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Replybase Pro Pass", tagline="Course + 11 tools — flows, knowledge base, instructions, templates, costs aur client kit.",
              price=7999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Pass: course + 11 tools [[Rs 7,999]]",
    kicker="AI WhatsApp chatbot kit · Pakistan",
    h1=("WhatsApp par 24/7 jawab,", "AI ke saath."),
    lead="Knowledge base, flows, bot instructions, templates aur cost calculator — apne business ke liye ya [[clients]] ke liye AI WhatsApp chatbot banao.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["ai-whatsapp-chatbot-course", "chatbot-flow-blueprints", "knowledge-base-builder"],
    how_title="Seekho. Banao. Launch karo.",
    steps=[("Course parho", "8 modules — har ek ke baad ek action step."),
           ("Bot banao", "Knowledge base, instructions aur 8 industry flows."),
           ("Test & launch", "Scorecard se 90%+ accuracy, phir launch — ya client ko becho.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, build, knowledge & templates, costs & clients — click karo aur andar dekho.",
    bundle_points=["AI WhatsApp Chatbot Course", "All 11 tools (PDF, Excel, Word)", "8 industry flows", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Coding aani chahiye?", "Nahi. No-code chatbot platforms aur WhatsApp Business App use hote hain."),
         ("WhatsApp ka kitna kharcha hai?", "Business App free hai. Platform (API) par Meta per-message charge karta hai + platform fee — Cost Calculator mein current rates daal kar estimate nikaalo."),
         ("Kya bot ghalat jawab dega?", "Bot sirf knowledge base se jawab deta hai aur na pata ho to insaan ko hand-off karta hai. Testing Scorecard se launch se pehle check karo."),
         ("Kya earning guarantee hai?", "Nahi. Service kit aur pricing tools dete hain — clients dhoondna aapka kaam hai."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Pro Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Pro Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Replybase ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="WhatsApp par [[24/7 jawab]], AI ke saath.", sub="Course + 11 tools: flows, knowledge base, templates, costs.",
         covers=["ai-whatsapp-chatbot-course", "chatbot-flow-blueprints", "knowledge-base-builder"]),
    dict(slug="manual-vs-bot", kind="compare", dark=False, head="Manual replies vs [[AI\u00a0bot]]", left="Manual replies", right="AI bot",
         rows=[("Raat ko jawab nahi", "24/7 foran jawab"), ("Har dafa same sawal type", "Knowledge base se jawab"), ("Orders copy-paste", "Order info + YES confirm"), ("Ek phone, ek banda", "Team inbox + hand-off")]),
    dict(slug="what-bot-does", kind="list", head="AI bot ye [[khud]] karta hai", size=80,
         rows=[("Price & stock", "Knowledge base se"), ("Order lena", "Info + YES confirm"), ("Booking", "Day/time + reminder"),
               ("Order status", "Tracking link"), ("Hand-off", "Complaint → insaan")]),
    dict(slug="rule-one", kind="quote", head="Bot ka [[rule #1]]", size=90,
         quote="Jawab knowledge base mein nahi?\n→ andaza mat lagao\n→ insaan ko hand-off karo", sub="Instruction Pack mein [[ready]] hai.",
         covers=["bot-instruction-pack", "bot-testing-scorecard"]),
    dict(slug="myth", kind="myth", dark=False, head="Chatbot [[myth]]", myth="AI bot laga do, staff ki zaroorat khatam", fact="Bot routine sawal leta hai — complaints aur complex cases insaan ke paas"),
    dict(slug="industries", kind="list", head="8 industries ke [[ready flows]]", size=80,
         rows=[("Online store", "COD order flow"), ("Clinic", "Appointment booking"), ("Restaurant", "Order + table"),
               ("Real estate", "Lead capture"), ("Academy", "Admission + demo")]),
    dict(slug="tools-fan", kind="covers", head="Har kaam ka [[tool]]", covers=["message-templates-library", "whatsapp-cost-calculator", "platform-setup-guide"],
         sub="Templates, costs, setup, testing."),
    dict(slug="freelance", kind="hero", tag="FREELANCERS", head="Chatbots ko [[service]] banao.", sub="Packages, proposal, quote calculator aur monthly report.",
         covers=["chatbot-service-kit", "client-quote-calculator", "bot-testing-scorecard"]),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools, [[ek]] price", sub="Instant WhatsApp delivery"),
]
CAPTIONS = [
    "Raat 2 baje customer ne price poochi — jawab subah gaya, customer chala gaya 😔\nReplybase: AI WhatsApp chatbot course + 11 tools.\nWhatsApp 0314-7352474\n#whatsappbusiness #chatbot #aipakistan",
    "Manual replies vs AI bot — raat ko bhi jawab, orders confirm, aur complaints team ke paas.\nChhota business? Free Business App automation se shuru karo; roz 30+ chats ho to AI bot.\n#smallbusinesspakistan",
    "AI bot ye 5 kaam khud karta hai — save karo 📌\n#customerservice #automation",
    "Bot ka rule #1: jawab nahi pata to andaza nahi — insaan ko hand-off.\nIsi se trust banta hai.\n#aichatbot #whatsappmarketing",
    "Myth: bot laga do, staff ki zaroorat khatam.\nSach: bot routine sawal leta hai, team complex kaam karti hai.\n#businesstips",
    "Store, clinic, restaurant, real estate, academy — 8 industries ke ready flows.\nAapka business kaunsa hai? 👇\n#onlinebusiness",
    "Templates, cost calculator, setup guide, testing — har kaam ka tool.\n#aitools #whatsappapi",
    "Freelancers: har business ko WhatsApp bot chahiye. Packages, proposal aur quote calculator ready.\n#freelancingpakistan #fiverr",
    "Pro Pass: course + 11 tools — Rs 7,999. WhatsApp delivery, Roman Urdu + English.\nWhatsApp 0314-7352474\n#replybase #chatbot",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + LinkedIn. Post 1 launch day, phir roz ek. Har post ka 20–40 sec reel — screen recording of a real bot "
                "conversation (demo number). Apne hi WhatsApp par bot lagao: jo customer message kare use khud demo mil jaye.")

ADS = [
    dict(slug="course", kind="product", product="ai-whatsapp-chatbot-course", tag="COURSE", head="AI WhatsApp bot, [[step by step]]", cta="Order now"),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools. [[Rs\u00a07,999]]", sub="Flows · knowledge base · templates · client kit"),
    dict(slug="flows", kind="product", product="chatbot-flow-blueprints", dark=False, head="8 industries, [[ready flows]]", cta="Get flows"),
    dict(slug="kb", kind="product", product="knowledge-base-builder", head="Bot utna acha, jitni [[info]]", cta="Get builder"),
    dict(slug="night", kind="hero", tag="24/7", head="Raat ko bhi [[jawab]] — bina staff ke.", sub="AI bot jo sirf aapke business ki baat kare.",
         covers=["ai-whatsapp-chatbot-course", "bot-instruction-pack", "chatbot-flow-blueprints"]),
    dict(slug="cost", kind="product", product="whatsapp-cost-calculator", head="WhatsApp ka [[asli kharcha]]", cta="Get calculator"),
    dict(slug="why-bots-fail", kind="list", head="Chatbots [[fail]] kyun hote hain?", size=84,
         rows=[("Adhoori info", "Knowledge base builder"), ("Andaze wale jawab", "Instruction pack"), ("Bina testing launch", "Testing scorecard")],
         covers=["knowledge-base-builder", "bot-instruction-pack", "bot-testing-scorecard"]),
    dict(slug="freelance", kind="product", product="chatbot-service-kit", dark=False, head="Chatbots [[clients]] ko becho", cta="Get the kit"),
    dict(slug="templates", kind="product", product="message-templates-library", head="Templates jo [[approve]] hon", cta="Get templates"),
]
AD_COPY = [
    ("AI WhatsApp chatbot banana seekho — knowledge base, instructions, flows, templates, testing aur client work. 8 modules, Roman Urdu. Rs 2,990.", "AI WhatsApp Chatbot Course", "Send WhatsApp message"),
    ("Course + 11 tools: 8 industry flows, KB builder, bot instructions, templates, cost calculator, service kit. Rs 7,999.", "Replybase Pro Pass", "Send WhatsApp message"),
    ("Store, clinic, restaurant, real estate, academy, salon, travel, services — ready chatbot flows.", "Chatbot Flow Blueprints", "Send WhatsApp message"),
    ("Q&A sheet with review alerts aur coverage check — bot ko hamesha sahi info.", "Knowledge Base Builder", "Send WhatsApp message"),
    ("Raat ko bhi customers ko foran jawab. AI bot jo sirf aapke business ki baat kare aur zaroorat par team ko de.", "24/7 WhatsApp replies", "Learn more"),
    ("Meta charges + platform + AI — monthly PKR estimate, rates editable.", "WhatsApp Cost Calculator", "Send WhatsApp message"),
    ("Chatbots 3 wajah se fail hote hain: adhoori info, andaze wale jawab, bina testing launch. Teeno ka fix.", "Fix your chatbot", "Learn more"),
    ("Chatbot setup ko service banao: packages, proposal, onboarding, monthly report.", "Chatbot Service Kit", "Send WhatsApp message"),
    ("Order confirm, COD confirm, shipping, reminders, offers — approval tips ke saath.", "Message Templates Library", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 22–50, business owners + freelancers (Advantage+ audience). Rs 1,500–3,000/day; start with ads 01, 02, 05, 07. "
           "Put a live Replybase bot on 0314-7352474 so every ad click experiences the product. No income claims.")

RESEARCH_SUMMARY = ("**Why this niche:** WhatsApp is how Pakistani customers talk to businesses, and AI chatbots on WhatsApp are now offered by many platforms "
                    "(AiSensy, SleekFlow, Chatbase, WATI and others). Meta moved to per-message pricing (July 2025) with new 2026 changes, and Pakistani media covered "
                    "the higher Pakistan rates (ProPakistani, TechJuice, Sept 2026) — businesses need help choosing, setting up and costing bots. Replybase sells that know-how in Roman Urdu.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp** on 0314-7352474: set up the Business App automation from the Platform Guide (greeting, away, quick replies, catalog) — your own number is the demo.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Socials** — Instagram, Facebook, TikTok, LinkedIn: logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 05, 07 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day.
6. **Proof** — record a real conversation with your bot (demo data) for reels."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no conflicting 'Replybase' product (3 Dec 2026); do a trademark check.\n"
              "- Domain replybase.pk and handles not purchased.\n"
              "- Meta's WhatsApp rates for Pakistan differ between sources (e.g. $0.015 vs $0.010 utility) — the calculator uses editable rates; confirm on Meta's official pricing page before quoting.\n"
              "- Platform names are examples only; no affiliate relationships.")
