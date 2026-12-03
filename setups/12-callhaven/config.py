"""Setup 12 — Callhaven (International): AI voice agent agency kit — build and sell AI receptionists to local businesses. Concept: phone-call."""
import filegen

BRAND = dict(
    name="Callhaven", wordmark="callhaven", domain="callhaven.co", market="intl", concept="phone-call",
    tagline="Build and sell AI receptionists to local businesses",
    promise="An AI voice agent agency kit: course, prompt library, call-flow blueprints for 8 niches, ROI and pricing calculators, QA scorecard, compliance guide, onboarding, proposals, outreach and a 30-day launch plan.",
    name_story="'Call' + 'haven' — a safe place where no call goes unanswered.",
    primary="#14B8A6", accent="#8B5CF6", highlight="#99F6E4", ink="#0A0F1F", paper="#F5F7FB", soft="#CCFBF1",
    display_font="Onest", handle="@callhaven",
    support="Questions? Reply to your receipt email — we answer within 1 business day.",
    license_note="Personal/agency licence: use with your own clients. Reselling or sharing the kit files is not allowed.",
    contact_line="hello@callhaven.co",
    banner_line="Never miss [[another call]].",
    banner_sub="AI voice agent agency kit · course + 11 tools",
    banners={"x-header": (1500, 500), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "linkedin-banner": (1584, 396)},
)

CATEGORIES = {"course": "Course", "build": "Build", "sell": "Sell", "run": "Run"}
CAT_STYLE = {"course": ("#0A0F1F", "#FFFFFF", "#14B8A6"), "build": ("#14B8A6", "#0A0F1F", "#FFFFFF"),
             "sell": ("#8B5CF6", "#FFFFFF", "#99F6E4"), "run": ("#ECFEFF", "#0A0F1F", "#14B8A6")}

COURSE = """
# Course map
8 modules, each ending with an **action step**. Goal: build one working demo voice agent, sign your first client, and run the service safely and profitably.

> You need: a laptop, accounts on a voice-agent platform (Vapi, Retell AI, Synthflow, Bland or similar — most have free credits or trials), a phone number from the platform, and a calendar/CRM tool for bookings. No coding is required for the core build; webhooks/automation (n8n, Make, Zapier) are optional upgrades.

## Module 1 — What you are selling
- Local businesses lose calls: after hours, during jobs, at lunch, when the line is busy. Vendor data suggests a large share of business calls go unanswered (e.g. CallRail reports 28% on average, Sept 2025 — vendor data, treat as directional).
- Your offer is **outcomes**, not "AI": every call answered, questions handled, appointments requested/booked, a summary texted to the owner.
- Core packages: **After-hours receptionist**, **Overflow receptionist**, **Missed-call follow-up**, **Appointment reminders** (outbound only with consent).

**Action:** pick 1–2 niches from the Call Flow Blueprints (dental, HVAC, law, real estate, salon, restaurant, med spa, auto repair).

## Module 2 — Choose your platform
Use the **Tool Stack Comparison Guide**: latency, voice quality, per-minute cost, telephony, integrations (calendar, CRM, webhooks), compliance features (recording, data retention), white-label options. Prices change — always check current pricing pages.

**Action:** create accounts on 2 platforms and run the same test script on both.

## Module 3 — Build the agent
1. **Knowledge:** services, prices (or "from" prices), hours, areas, policies, FAQs (from the onboarding questionnaire).
2. **System prompt:** role, tone, goals, what it must never do, hand-off rules (**Voice Agent Prompt Library**).
3. **Call flow:** greet → identify need → qualify → answer/book → confirm → summary (**Call Flow Blueprints**).
4. **Tools:** calendar booking, SMS summary, CRM/webhook, live transfer to a human.
5. **Disclosure:** the agent says it is an AI assistant at the start of the call.

**Action:** build a demo agent for a fictional business in your niche.

## Module 4 — Test like a pro
Run 40 test calls with the **Testing & QA Scorecard**: accents, background noise, interruptions, wrong info, angry caller, emergency, off-topic, price questions, "are you a robot?". Fix and re-test until the pass rate meets your bar.

## Module 5 — Price and package
**Pricing & Margin Calculator:** setup fee + monthly retainer vs platform minutes, phone number, tools and your time. **Missed-Call ROI Calculator** shows the client what unanswered calls may cost *with their own numbers*.

## Module 6 — Find and sign clients
- **Outreach Scripts & Demo Playbook:** recorded demo, live demo number, email/DM scripts, follow-ups.
- **Proposal & Agreement Templates:** scope, pricing, SLAs, data handling, cancellation.
- Pick businesses with high call volume and high job value. Avoid cold-calling with AI voices — outbound AI calls fall under robocall rules in the US (see compliance guide).

## Module 7 — Onboard and launch
**Client Discovery & Onboarding Kit:** questionnaire, knowledge-base intake, approval of the greeting and flows, go-live checklist, call forwarding setup.

## Module 8 — Run, report and grow
Weekly: review transcripts, fix gaps, send a short report (calls answered, bookings requested, hand-offs, issues). Monthly: improvements and upsells (reminders, reviews, second location).

---
# Honest notes
- No income guarantees. Results depend on your niche, offer, outreach and service quality.
- Voice AI still makes mistakes — always offer a human hand-off and review transcripts.
- Laws differ by country/state. The compliance guide is general information, not legal advice.
"""

PROMPTS = """
# Voice Agent Prompt Library
Templates for the **system prompt** of a voice agent. Replace [brackets]. Keep prompts short and specific; voice agents do better with clear rules than long essays.

## 1. Base receptionist prompt
```
You are [Agent name], the AI phone assistant for [Business], a [type of business] in [city].
Start every call with: "Thanks for calling [Business], this is [Agent name], an AI assistant. How can I help?"
Goals, in order: 1) understand why they are calling, 2) answer questions using ONLY the knowledge below,
3) collect name, phone number and reason, 4) request or book an appointment using the booking tool,
5) confirm details back, 6) end politely.
Style: friendly, short sentences, one question at a time, no jargon. Never talk over the caller.
If you don't know: say you'll pass the question to the team and take a message. Never guess prices,
diagnoses, legal or medical advice.
Transfer to a human (transfer tool) if: emergency, caller asks for a person, complaint, or you fail twice.
Emergencies: tell them to call [emergency number] first.
Knowledge: [paste knowledge base]
```

## 2. After-hours add-on
"The office is closed now. Hours are [hours]. Offer to take a message or request an appointment for the next opening. For urgent [niche] issues, follow the emergency rule."

## 3. Appointment booking add-on
"Use check_availability before offering times. Offer at most 2 slots. After booking, repeat the date, time and address, and tell them a text confirmation will follow."

## 4. Lead qualifier add-on (service businesses)
"Ask: what service, address/ZIP, how urgent, best callback number. If the ZIP is outside [areas], say so politely and offer a referral message."

## 5. FAQ-only agent
"Only answer questions found in the knowledge base. For anything else, take a message."

## 6. Missed-call follow-up SMS (sent by automation, with consent rules)
"Hi, this is [Business]. Sorry we missed your call! Reply with what you need or book here: [link]. Reply STOP to opt out."

## 7. Post-call summary (for the owner)
"Summarise this call in 4 lines: caller name and number, reason, outcome (booked / message / transfer), follow-up needed."

## 8. Guardrails block (add to every prompt)
- Disclose you are an AI assistant if asked, and at the start of the call.
- Do not collect card numbers, passwords, or full medical/financial details by voice.
- Do not promise prices, discounts or outcomes not in the knowledge base.
- Do not pretend to be a specific human employee.

## 9–16. Niche openers
| Niche | Opener focus | Must-ask |
|---|---|---|
| Dental | New patient vs existing, pain = urgent | Insurance (yes/no only), preferred time |
| HVAC / plumbing | Emergency vs routine | Address/ZIP, system type, urgency |
| Law firm | Practice area, no advice | Name, matter type, conflict-check info only |
| Real estate | Buying/selling/renting | Area, budget range, timeline |
| Salon / spa | Service + stylist | Preferred day/time |
| Restaurant | Reservation, hours, menu | Party size, time |
| Med spa | Treatment info, consult booking | No medical advice |
| Auto repair | Service type, vehicle | Make/model/year, drop-off time |

## 17. Testing prompt (use with an LLM to generate test callers)
"Act as a caller to [Business]. Persona: [rushed / angry / elderly / non-native speaker / prank]. Goal: [goal]. Stay in character and try to confuse the agent once."
"""

FLOWS = """
# Call Flow Blueprints — 8 niches
Each blueprint: **greeting → intent → qualify → resolve → confirm → summary**, plus hand-off rules. Adjust to the client's real policies.

## Universal skeleton
1. **Greet + disclose:** "Thanks for calling [Business], this is [Agent], an AI assistant."
2. **Intent:** "How can I help today?"
3. **Qualify:** 2–4 niche questions (below).
4. **Resolve:** answer from knowledge / book / take message / transfer.
5. **Confirm:** repeat key details.
6. **Close + summary:** end politely; send SMS/email summary to the owner.

## 1. Dental clinic
Qualify: new or existing patient · reason (cleaning, pain, cosmetic) · preferred time.
Rules: pain/swelling/bleeding after hours → emergency instructions from clinic. No diagnosis.
Outcome: appointment request or booking; insurance questions → "the team will confirm".

## 2. HVAC / plumbing
Qualify: what's wrong · address/ZIP · urgent? (no heat, leak, no cooling) · callback number.
Rules: gas smell → tell caller to leave and call emergency services/gas company first.
Outcome: booking window or urgent callback request to on-call tech.

## 3. Law firm
Qualify: practice area · name/contact · brief matter type (no details) · how they heard of the firm.
Rules: **no legal advice**; no promise of representation; conflict check by staff.
Outcome: consultation request.

## 4. Real estate agent
Qualify: buy/sell/rent · area · timeline · budget range (optional).
Outcome: showing/consultation request; listing info from knowledge base only.

## 5. Salon / barber / spa
Qualify: service · stylist preference · day/time.
Outcome: booking via calendar tool; cancellation policy read out.

## 6. Restaurant
Qualify: reservation (party size, time) · hours · menu questions · large-group/catering → message.
Outcome: reservation or message. Allergy questions → "please confirm with staff".

## 7. Med spa / clinic (non-emergency)
Qualify: treatment of interest · new/existing client · consult time.
Rules: no medical advice, no results promises. Health data minimal.
Outcome: consultation request.

## 8. Auto repair
Qualify: vehicle make/model/year · issue · drop-off preference.
Outcome: booking or quote request message.

## Hand-off rules (all niches)
| Situation | Action |
|---|---|
| Caller asks for a human | Transfer or take message |
| Emergency | Emergency instructions first, then message to on-call |
| Complaint | Apologise, take details, flag urgent to owner |
| Agent fails twice | Transfer or message |
| Payment details | Never take by voice — send secure link via staff |
"""

COMPLIANCE = """
# Compliance & Disclosure Guide (general information — not legal advice)
Rules vary by country and state and change over time. Have each client confirm requirements with their own lawyer, especially in healthcare, legal and finance.

## Inbound calls (the safest place to start)
[ ] Agent says it is an **AI assistant** at the start of the call
[ ] If calls are **recorded or transcribed**, announce it — some US states require all-party consent (e.g. California, Florida, Illinois, Pennsylvania, Washington and others); outside the US check local law
[ ] Offer a human hand-off
[ ] Do not collect payment card data by voice; use secure links handled by staff
[ ] Keep only the data you need; set retention periods on the platform
[ ] Healthcare (US): avoid collecting protected health information unless the platform and setup support HIPAA (signed BAA) — otherwise keep it to name, callback number and general reason

## Outbound calls (be careful)
- In the US, the FCC ruled in February 2024 (FCC 24-17) that AI-generated voices count as "artificial" voices under the TCPA. Outbound AI-voice calls generally need **prior express consent** (written consent for marketing), plus caller ID and opt-out rules.
- Practical rule for your agency: **no AI cold calling.** Use outbound only for existing customers who opted in (reminders, confirmations), and keep consent records.
- Texts (missed-call follow-ups) also have consent and opt-out rules — include "Reply STOP to opt out".

## Agreement points (see Proposal & Agreement Templates)
- Who owns call data, where it is stored, retention period
- Client confirms the knowledge base is accurate
- Client handles legal review of disclosures for their industry
- Uptime/limits: AI can make mistakes; human hand-off provided

## Sources
- FCC Declaratory Ruling on AI-generated voices (FCC 24-17, Feb 2024): fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal
- Law firm summaries: Orrick ("Did the FCC really ban AI-generated voice calls? No… but restrictions apply"), Cooley (Feb 2024)
"""

STACK = """
# Tool Stack Comparison Guide
Voice-agent platforms change quickly. Use this as a **checklist**, then verify current features and pricing on each vendor's site. We are not affiliated with any vendor.

## Platforms to evaluate (examples)
Vapi · Retell AI · Synthflow · Bland AI · ElevenLabs Agents · others with similar features.

## Scorecard (score 1–5)
| Criteria | Why it matters | Platform A | Platform B |
|---|---|---|---|
| Latency / turn-taking | Feels human, fewer interruptions | | |
| Voice quality & languages | Client's callers | | |
| Per-minute cost (all-in) | Your margin | | |
| Phone numbers / porting / forwarding | Go-live | | |
| Calendar & CRM integrations | Bookings | | |
| Webhooks / API | Custom automations | | |
| Transfer to human | Safety | | |
| Recording, retention, compliance options | Legal | | |
| White-label / sub-accounts | Agency scale | | |
| Analytics & transcripts | Reporting | | |

## Supporting tools
| Need | Options |
|---|---|
| Booking | Cal.com, Calendly, Google Calendar, niche booking systems |
| Automation | n8n, Make, Zapier |
| SMS | Platform SMS or Twilio-type providers (consent rules apply) |
| CRM | HubSpot, GoHighLevel-type CRMs, Airtable/Sheets |
| Demo pages | Simple landing page + demo phone number |

## Cost model
All-in cost per minute = platform + voice/LLM + telephony (+ add-ons). Enter it in the Pricing & Margin Calculator.
"""


def roi(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Missed-Call ROI Calculator", [
        dict(name="Calculator", intro="Fill in the CLIENT'S OWN numbers (blue). Results estimate the value of calls that currently go unanswered. Estimates only — not a promise.",
             headers=["Input / result", "Value", "Notes"],
             rows=[["Inbound calls per month", 600, "From phone bill / call tracking"],
                   ["% of calls missed today", 0.25, "Call logs; vendor studies report ~28% average (directional)"],
                   ["% of missed callers who are new leads", 0.4, "Client estimate"],
                   ["% of leads that become customers", 0.3, "Client's close rate"],
                   ["Average first-job value", 350, "Client's average"],
                   ["Missed calls per month", "=ROUND(B5*B6,0)", "Calculated"],
                   ["Missed new leads per month", "=ROUND(B10*B7,0)", "Calculated"],
                   ["Potential customers lost per month", "=ROUND(B11*B8,1)", "Calculated"],
                   ["Potential revenue at risk per month", "=ROUND(B12*B9,0)", "Calculated"],
                   ["Your monthly price", 497, "From your offer"],
                   ["Customers needed to cover your price", "=IFERROR(ROUNDUP(B14/B9,0),\"\")", "Calculated"],
                   ["Value-to-price ratio", "=IFERROR(ROUND(B13/B14,1),\"\")", "Calculated"]],
             widths=[38, 14, 52], money_cols=[], pct_cols=[]),
    ])
    import openpyxl
    wb = openpyxl.load_workbook(path)
    ws = wb["Calculator"]
    for r in (6, 7, 8):
        ws[f"B{r}"].number_format = "0%"
    for r in (9, 13, 14):
        ws[f"B{r}"].number_format = '"$"#,##0'
    ws["B16"].number_format = '0.0"×"'
    wb.save(path)


def pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Pricing & Margin Calculator", [
        dict(name="Clients", intro="One row per client/package. Enter your real all-in cost per minute (platform + voice + LLM + telephony). Example rows are fictional.",
             headers=["Client / package", "Setup fee", "Monthly retainer", "Minutes / month", "All-in cost / min", "Phone number / mo", "Tools / mo", "Your hours / mo", "Your hourly value",
                      "Monthly cost", "Monthly margin", "Margin %", "Verdict"],
             rows=[["Example: dental after-hours", 997, 497, 600, 0.12, 2, 30, 3, 40, None, None, None, None],
                   ["Example: HVAC overflow", 1497, 797, 1500, 0.12, 2, 45, 5, 40, None, None, None, None],
                   ["Example: salon bookings", 497, 297, 900, 0.12, 2, 20, 2, 40, None, None, None, None]],
             fill_rows=27, widths=[28, 10, 12, 11, 12, 12, 10, 11, 12, 12, 12, 9, 13],
             formulas={"J": '=IF(A{r}="","",ROUND(D{r}*E{r}+F{r}+G{r}+H{r}*I{r},2))', "K": '=IF(A{r}="","",ROUND(C{r}-J{r},2))',
                       "L": '=IFERROR(K{r}/C{r},"")', "M": '=IF(A{r}="","",IF(L{r}<Settings!$B$5,"RAISE PRICE",IF(L{r}<Settings!$B$6,"OK","HEALTHY")))'},
             pct_cols=["L"], money_cols=["B", "C", "E", "F", "G", "I", "J", "K"], money_fmt='"$"#,##0.00',
             highlight_rules={"M": ("equal", '"RAISE PRICE"', "F8D7DA")}),
        dict(name="Settings", intro="Your minimum and target margins.", headers=["Setting", "Value"], rows=[["Minimum margin", 0.4], ["Target margin", 0.6]], widths=[22, 10], pct_cols=["B"]),
    ])


def qa(path, p, cfg):
    tests = ["Simple booking", "Hours question", "Price question (in KB)", "Price question (not in KB)", "Caller interrupts", "Background noise", "Strong accent",
             "Asks 'are you a robot?'", "Asks for a human", "Emergency keywords", "Angry caller", "Wrong number", "Off-topic question", "Spells name/number",
             "Changes mind mid-booking", "Asks for discount", "Medical/legal advice request", "Silence for 10 seconds", "Two questions at once", "Cancellation request"]
    filegen.xlsx(path, cfg.BRAND, "Testing & QA Scorecard", [
        dict(name="Tests", intro="Run each scenario, score 1–5 per criterion. Pass = average ≥ pass mark AND no 'Critical fail'. 20 scenarios × 2 runs = 40 test calls.",
             headers=["Scenario", "Run", "Understanding", "Accuracy", "Tone", "Speed", "Correct outcome", "Critical fail?", "Average", "Result", "Fix notes"],
             rows=[[t, r, None, None, None, None, None, "No", None, None, ""] for t in tests for r in (1, 2)],
             widths=[30, 6, 14, 10, 8, 8, 15, 13, 9, 9, 34],
             formulas={"I": '=IF(COUNT(C{r}:G{r})=0,"",ROUND(AVERAGE(C{r}:G{r}),2))',
                       "J": '=IF(I{r}="","",IF(OR(H{r}="Yes",I{r}<Summary!$B$5),"FAIL","PASS"))'},
             dropdowns={"H": ["No", "Yes"], **{c: ["1", "2", "3", "4", "5"] for c in "CDEFG"}},
             highlight_rules={"J": ("equal", '"FAIL"', "F8D7DA")}),
        dict(name="Summary", intro="Pass mark and pass rate.", headers=["Metric", "Value"],
             rows=[["Pass mark (average)", 4], ["Tests scored", '=COUNTIF(Tests!J5:J44,"PASS")+COUNTIF(Tests!J5:J44,"FAIL")'],
                   ["Passed", '=COUNTIF(Tests!J5:J44,"PASS")'], ["Pass rate", '=IFERROR(B7/B6,"")'], ["Ready to launch?", '=IF(B6<40,"Keep testing",IF(B8>=0.9,"YES","Fix & re-test"))']],
             widths=[22, 14]),
    ])


def plan30(path, p, cfg):
    plan = ["Module 1: offer + niche", "Pick 2 niches", "Module 2: platform accounts", "Same test script on 2 platforms", "Choose platform",
            "Module 3: demo knowledge base", "System prompt from library", "Call flow + booking tool", "SMS summary + transfer", "Module 4: 40 test calls",
            "Fix + re-test", "Record demo video", "Demo phone number live", "Module 5: pricing", "ROI calculator with sample numbers",
            "Module 6: list of 100 businesses", "20 personalised emails", "20 DMs / visits", "Follow-ups", "Demo calls",
            "Proposal sent", "Module 7: onboarding", "Go-live checklist", "Client launch", "Week-1 transcript review",
            "Weekly report", "Ask for referral", "Case study (with permission)", "Improve offer", "Next 30 days"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Agency Launch Plan", [
        dict(name="Plan", intro="30 days, one milestone a day. Put your start date in B5 — the rest fills in.",
             headers=["Day", "Date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 2 if i % 4 else 3, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 12, 36, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


ONBOARD = """
# Client Discovery & Onboarding Kit

## Discovery call (20 minutes)
1. How many calls do you get per day/week? When are you busiest?
2. Who answers today? What happens after hours?
3. What do most callers want? (top 5 reasons)
4. What does a new customer usually spend?
5. How do you book today (calendar/software)?
6. What must never be said on the phone?
7. Emergencies — what should callers do?
8. Who should get call summaries, and how (SMS/email)?
9. Industry rules we should know (healthcare, legal)?
10. What would make this a success in 30 days?

## Knowledge-base intake
| Topic | Client answer |
|---|---|
| Business name, address, areas served | |
| Hours (incl. holidays) | |
| Services + "from" prices (or "no prices by phone") | |
| Booking rules (length, buffers, deposits) | |
| Policies (cancellation, payment, warranty) | |
| Top 20 FAQs + answers | |
| Emergency instructions | |
| Transfer number(s) and hours | |
| Words/claims to avoid | |

## Approval checklist
[ ] Greeting + AI disclosure approved
[ ] Recording announcement approved (if recording)
[ ] Call flows approved
[ ] Knowledge base approved (client confirms accuracy)
[ ] Transfer and emergency rules tested
[ ] Summary format approved

## Go-live checklist
[ ] 40 QA test calls passed
[ ] Call forwarding set (after-hours / no-answer / busy)
[ ] Booking tool connected and tested
[ ] SMS summaries delivered
[ ] Client knows how to pause the agent
[ ] Week-1 review booked
"""

PROPOSAL = """
# Proposal & Agreement Templates
Templates only — not legal advice. Have agreements reviewed by a lawyer in your jurisdiction.

## One-page proposal
**For:** [Business] · **Prepared by:** [Your agency] · **Date:** [date]

**The problem:** Calls that go unanswered after hours, during jobs and at peak times.
**The solution:** An AI phone assistant that answers every call, handles common questions, requests or books appointments, and texts you a summary — with a human hand-off when needed.

**What's included**
- Setup: knowledge base, call flows, booking + SMS integration, 40 test calls
- Monthly: platform minutes up to [N], weekly transcript review, monthly report, updates
- Support: [hours/response time]

**Investment:** Setup $[ ] · Monthly $[ ] · Extra minutes $[ ]/min
**Your numbers:** [paste the ROI calculator summary — labelled as an estimate]
**Next step:** 15-minute approval call → go live in [7–10] days.

## Agreement outline (key clauses)
1. Services and scope (inbound only unless agreed in writing)
2. Fees, billing, minute limits, overage
3. Client responsibilities: accurate information, legal review of disclosures, consent for any outbound contact
4. Data: what is collected, storage location, retention, deletion on request
5. Limitations: AI may make mistakes; human hand-off provided; no guarantees of business results
6. Term and cancellation (e.g. 30 days' notice)
7. Confidentiality
8. Liability cap

## Monthly report template
| Metric | This month | Last month |
|---|---|---|
| Calls handled | | |
| After-hours calls | | |
| Appointment requests / bookings | | |
| Transfers to staff | | |
| Messages taken | | |
| Issues found + fixed | | |
"""

OUTREACH = """
# Outreach Scripts & Demo Playbook
No AI cold calling. Use email, DMs, in-person visits and referrals; let prospects call your **demo line**.

## Demo assets
- **Demo line:** a phone number running an agent for a fictional business in the prospect's niche
- **90-second screen recording:** call + summary text arriving
- **One-pager PDF** (proposal template, page 1)

## Cold email (short)
Subject: after-hours calls at [Business]
"Hi [Name] — I called [Business] at [time] and got voicemail. Many callers don't leave one. I set up AI phone assistants for [niche] that answer every call, book appointments and text you a summary. Want to hear it? Call our demo line: [number] (pretend you're a customer). — [You]"
*Only write "I called and got voicemail" if you really did.*

## Follow-up 1 (3 days)
"Quick follow-up — here's a 90-second recording of the assistant booking a [niche] appointment: [link]."

## Follow-up 2 (7 days)
"Last one from me: happy to run your numbers through a quick missed-call estimate. 10 minutes?"

## DM (Instagram/Facebook/LinkedIn)
"Hi [Name], love the work on [recent post]. Quick idea: an AI receptionist that answers calls while you're on jobs. Demo line if you're curious: [number]."

## Walk-in script
"Hi, I help [niche] businesses answer every call, even after hours. Can I leave this one-pager? The demo number's on it — call it any time."

## Live demo call (15 min)
1. Their call volume and after-hours process (2 min)
2. They call the demo line (3 min)
3. Show the summary text + calendar entry (2 min)
4. ROI calculator with their numbers (5 min)
5. Offer + next step (3 min)

## Objection replies
| Objection | Reply |
|---|---|
| "Customers hate robots" | "It says it's an AI, answers fast, and transfers to you when needed. Call the demo and judge." |
| "Too expensive" | "Let's check with your numbers — how many customers a month would cover it?" |
| "What if it says something wrong?" | "It only answers from your approved info, and we review transcripts weekly." |
"""

PRODUCTS = [
    dict(id=1, slug="voice-agent-agency-course", name="AI Voice Agent Agency Course", cat="course", fmt="pdf", price=69, mrp=129, badge="Start here",
         tagline="8 modules — from niche to first client to monthly reports.",
         desc="The offer, platform choice, building and testing the agent, pricing, client acquisition, onboarding and running the service — with honest notes.",
         outcomes=["A working demo agent", "A clear offer", "A repeatable process"],
         includes=["8 modules + action steps", "Packages", "Honest notes"], content=COURSE),
    dict(id=2, slug="voice-agent-prompt-library", name="Voice Agent Prompt Library", cat="build", fmt="pdf", price=39, mrp=79, badge="Popular",
         tagline="Receptionist, booking, after-hours, qualifier, guardrails.",
         desc="System-prompt templates and add-ons for voice agents, 8 niche openers, owner summaries and a test-caller prompt.",
         outcomes=["Agents that stay on script", "Safer answers", "Faster builds"],
         includes=["Base prompt", "6 add-ons", "Guardrails", "8 niche openers"], content=PROMPTS),
    dict(id=3, slug="call-flow-blueprints", name="Call Flow Blueprints", cat="build", fmt="pdf", price=39, mrp=79,
         tagline="8 niches: dental, HVAC, law, real estate, salon and more.",
         desc="Greeting-to-summary call flows with qualifying questions, rules and hand-offs for 8 local-business niches.",
         outcomes=["Niche-ready flows", "Fewer edge-case failures", "Clear hand-offs"],
         includes=["Universal skeleton", "8 blueprints", "Hand-off table"], content=FLOWS),
    dict(id=4, slug="missed-call-roi-calculator", name="Missed-Call ROI Calculator", cat="sell", fmt="xlsx", price=29, mrp=59,
         tagline="Revenue at risk from unanswered calls — with the client's numbers.",
         desc="Calls, miss rate, lead %, close rate and job value → missed leads, potential revenue at risk and customers needed to cover your price.",
         outcomes=["Data-led sales calls", "Honest estimates", "Easy yes/no"],
         includes=["Input/result sheet", "Value-to-price ratio"], content=roi),
    dict(id=5, slug="pricing-margin-calculator", name="Pricing & Margin Calculator", cat="sell", fmt="xlsx", price=29, mrp=59,
         tagline="Setup + retainer vs minutes, tools and time.",
         desc="Monthly cost, margin and verdict (RAISE PRICE / OK / HEALTHY) per client using your real all-in cost per minute.",
         outcomes=["No underpriced clients", "Know your margin", "Confident pricing"],
         includes=["30-client sheet", "Verdict formula", "Settings"], content=pricing),
    dict(id=6, slug="client-onboarding-kit", name="Client Discovery & Onboarding Kit", cat="run", fmt="docx", price=29, mrp=59,
         tagline="Discovery call, knowledge intake, approvals, go-live.",
         desc="Editable discovery questions, knowledge-base intake table, approval checklist and go-live checklist.",
         outcomes=["Smooth launches", "Accurate agents", "Clear approvals"],
         includes=["10 discovery questions", "KB intake", "2 checklists"], content=None),
    dict(id=7, slug="proposal-agreement-templates", name="Proposal & Agreement Templates", cat="sell", fmt="docx", price=29, mrp=59,
         tagline="One-page proposal, clause outline, monthly report.",
         desc="Editable proposal, agreement outline (not legal advice) and a monthly report table.",
         outcomes=["Professional proposals", "Clear scope", "Retention"],
         includes=["Proposal", "Agreement outline", "Report template"], content=None),
    dict(id=8, slug="testing-qa-scorecard", name="Testing & QA Scorecard", cat="run", fmt="xlsx", price=29, mrp=59,
         tagline="20 scenarios × 2 runs, pass rate and launch verdict.",
         desc="Score understanding, accuracy, tone, speed and outcome per test call; critical fails; pass rate and 'ready to launch?' verdict.",
         outcomes=["Fewer embarrassing calls", "Proof of quality", "Clear go-live rule"],
         includes=["40 test rows", "Auto PASS/FAIL", "Summary"], content=qa),
    dict(id=9, slug="compliance-disclosure-guide", name="Compliance & Disclosure Guide", cat="run", fmt="pdf", price=29, mrp=59, badge="Must-have",
         tagline="AI disclosure, recording consent, TCPA, HIPAA caution.",
         desc="Inbound and outbound rules to know (incl. the FCC's 2024 AI-voice ruling), data handling and agreement points — general information, not legal advice.",
         outcomes=["Safer service", "Clear client responsibilities", "No AI cold calling"],
         includes=["Inbound checklist", "Outbound rules", "Sources"], content=COMPLIANCE),
    dict(id=10, slug="outreach-demo-playbook", name="Outreach Scripts & Demo Playbook", cat="sell", fmt="docx", price=29, mrp=59,
         tagline="Demo line, emails, DMs, walk-ins, live demo, objections.",
         desc="Editable outreach scripts that point prospects to your demo line, a 15-minute live demo agenda and objection replies.",
         outcomes=["More demos booked", "Honest outreach", "Better closes"],
         includes=["Email + follow-ups", "DM + walk-in", "Demo agenda", "Objections"], content=None),
    dict(id=11, slug="tool-stack-guide", name="Tool Stack Comparison Guide", cat="build", fmt="pdf", price=19, mrp=39,
         tagline="Score platforms on latency, cost, integrations, compliance.",
         desc="A vendor-neutral checklist to compare voice-agent platforms and supporting tools, plus the all-in cost-per-minute model.",
         outcomes=["Right platform", "Known costs", "No lock-in surprises"],
         includes=["10-criteria scorecard", "Supporting tools", "Cost model"], content=STACK),
    dict(id=12, slug="30-day-launch-plan", name="30-Day Agency Launch Plan", cat="course", fmt="xlsx", price=19, mrp=39,
         tagline="One milestone a day — demo, outreach, first client.",
         desc="The course as a 30-day schedule with hours, auto dates and progress.",
         outcomes=["Daily focus", "Demo in week 2", "Momentum"],
         includes=["30 milestones", "Auto dates", "Progress total"], content=plan30),
]

_DOCX = {"client-onboarding-kit": ("Client Discovery & Onboarding Kit", ONBOARD), "proposal-agreement-templates": ("Proposal & Agreement Templates", PROPOSAL),
         "outreach-demo-playbook": ("Outreach Scripts & Demo Playbook", OUTREACH)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Callhaven Agency Pass", tagline="Course + 11 tools to build, sell and run AI receptionists.",
              price=149, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Agency Pass: course + 11 tools for [[$149]]",
    kicker="AI voice agent agency kit",
    h1=("Never miss", "another call."),
    lead="Build AI receptionists for local businesses — prompts, call flows, ROI and pricing calculators, QA, compliance and outreach. [[Course + 11 tools.]]",
    trust=["Instant download", "Vendor-neutral", "Compliance-first"],
    hero_covers=["voice-agent-agency-course", "call-flow-blueprints", "missed-call-roi-calculator"],
    how_title="Build. Sell. Run.",
    steps=[("Build a demo agent", "Prompt library, call flows for 8 niches and a 40-call QA scorecard."),
           ("Sell with numbers", "ROI and pricing calculators, demo playbook and proposals."),
           ("Run it safely", "Onboarding kit, compliance guide and monthly reports.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, build, sell, run — click any product to see inside.",
    bundle_points=["AI Voice Agent Agency Course", "All 11 tools (PDF, Excel, Word)", "8 niche call flows", "Free updates"],
    faq_title="Questions",
    faq=[("Do I need to code?", "No. Core builds use no-code voice-agent platforms. Webhooks and automation tools are optional upgrades."),
         ("Which platform does it use?", "It's vendor-neutral: Vapi, Retell AI, Synthflow, Bland and similar. A comparison guide helps you choose."),
         ("Is AI cold calling included?", "No. The kit focuses on inbound calls and opted-in reminders. Outbound AI-voice calls have strict rules in the US (FCC 2024 ruling)."),
         ("Will I make money?", "We don't promise income. The kit gives you the process and tools; results depend on your niche, outreach and service."),
         ("Is this legal advice?", "No. The compliance guide is general information — clients should confirm rules with their own lawyer."),
         ("Refunds?", "If the files don't open or aren't as described, email us within 14 days.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="See the Agency Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Agency Pass", cta1="Browse the kit", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the Agency Pass"),
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="call", tag="NEW", head="Never miss [[another call]].", size=84, caller="Inbound call", line="Answered in 1 ring · booking request (demo)", timer="00:47", status="AI receptionist · demo"),
    dict(slug="transcript", kind="transcript", dark=False, head="What a [[good]] AI call sounds like", size=68,
         lines=[("00:01", "AI", "Thanks for calling Bright Smile Dental, this is Ava, an AI assistant. How can I help?"),
                ("00:05", "Caller", "Hi, my tooth's been hurting since yesterday."),
                ("00:09", "AI", "Sorry to hear that. Are you a new or existing patient?"),
                ("00:13", "Caller", "New."),
                ("00:15", "AI", "I can request the first opening tomorrow. What's your name and best number?")], sub="Demo script · fictional clinic"),
    dict(slug="stat", kind="stat", head="Calls that [[nobody]] answers", size=74, big="28%", label="of calls to businesses go unanswered on average.",
         source="CallRail blog, Sept 2025 (vendor data — directional)"),
    dict(slug="flow", kind="flow", head="The [[6-step]] call flow", size=80,
         steps=[("Greet + disclose", "\"This is Ava, an AI assistant\""), ("Find the need", "One question at a time"), ("Qualify", "2–4 niche questions"),
                ("Resolve", "Answer · book · message · transfer"), ("Confirm", "Repeat the details"), ("Summarise", "Text the owner")]),
    dict(slug="notifs", kind="notifs", dark=False, head="What the owner [[sees]]", size=80, sub="Demo notifications · fictional business",
         notifs=[("☎", 0, "Callhaven demo", "23:14", "After-hours call answered", "Leak under sink · wants a visit"), ("✓", 1, "Calendar", "23:15", "Appointment request", "Tomorrow 9:00 · 14 Oak St"),
                 ("✉", 3, "Messages", "23:15", "Call summary", "Name, number, reason, outcome"), ("↗", 2, "Callhaven demo", "07:02", "Transfer requested", "Caller asked for a person")]),
    dict(slug="no-cold-calls", kind="call", tag="RULE #1", head="No AI [[cold calling]].", size=84, caller="Outbound call blocked", line="AI voices fall under US robocall rules (FCC, Feb 2024)", timer="—", status="Compliance first"),
    dict(slug="pricing", kind="tiers", dark=False, head="Package it [[simply]]", size=80, sub="Example packages — set your own prices with the calculator.",
         tiers=[("AFTER-HOURS", "$297/mo", ["Nights + weekends", "Messages + SMS", "Monthly report"], False),
                ("FULL COVER", "$497/mo", ["24/7 answering", "Booking", "Weekly review"], True),
                ("MULTI-SITE", "Custom", ["2+ locations", "Transfers", "Priority support"], False)]),
    dict(slug="qa", kind="transcript", head="Test the [[hard]] calls", size=78,
         lines=[("Test 08", "Caller", "Wait — are you a robot?"), ("", "AI", "I'm an AI assistant for the office. I can help, or pass you to the team."),
                ("Test 10", "Caller", "I smell gas in the kitchen!"), ("", "AI", "Please leave the house and call your gas company or 911 now. I'll alert the on-call tech.")], sub="40 test calls before go-live."),
    dict(slug="agency-pass", kind="offer", tag="AGENCY PASS", head="Course + 11 tools, [[one price]]", size=76, cta="Get it"),
]
CAPTIONS = [
    "Local businesses miss calls after hours, during jobs and at lunch. An AI receptionist answers every one — and texts the owner a summary. 📞\nCallhaven: the AI voice agent agency kit. Link in bio.\n#aiagency #voiceai #aireceptionist",
    "A good AI call: discloses it's an AI, asks one question at a time, collects details, confirms. (Demo script, fictional clinic.)\n#voiceagents #vapi #retellai",
    "28% of calls to businesses go unanswered on average (CallRail, Sept 2025 — vendor data). That's the problem you solve.\n#smallbusiness #aiautomation",
    "Greet + disclose → find the need → qualify → resolve → confirm → summarise. Save this flow. 📌\n#aiagents #nocode",
    "What the owner sees: answered call, appointment request, summary text, transfer alert. (Demo notifications.)\n#aireceptionist #localbusiness",
    "Rule #1 of our playbook: no AI cold calling. In the US, AI voices fall under robocall rules (FCC, Feb 2024). Stick to inbound + opted-in reminders.\n#tcpa #compliance",
    "Simple packages sell. Example: after-hours, full cover, multi-site — price them with your real cost per minute.\n#agencyowner #pricing",
    "Test the hard calls before go-live: 'are you a robot?', emergencies, interruptions, angry callers. 40 test calls.\n#qa #voiceai",
    "Agency Pass: course + 11 tools for $149 — prompts, call flows, ROI + pricing calculators, QA, compliance, outreach.\n#callhaven #aiagency",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + LinkedIn + X + YouTube Shorts. Post 1 on launch day, then one a day. Pair posts 1, 2, 5 and 8 with real "
                "screen recordings of a demo agent call (fictional business). Never present demo calls as client results.")

ADS = [
    dict(slug="course", kind="product", product="voice-agent-agency-course", tag="COURSE", head="Start an AI [[receptionist]] agency", size=76, cta="Get the course"),
    dict(slug="agency-pass", kind="offer", tag="AGENCY PASS", head="Course + 11 tools. [[$149]]", size=78, cta="Get it"),
    dict(slug="demo-call", kind="call", tag="DEMO", head="Call it. [[Hear it.]] Sell it.", size=84, caller="Your demo line", line="A fictional business in your niche, answered by AI", timer="00:12", status="Demo agent · live"),
    dict(slug="prompts", kind="product", product="voice-agent-prompt-library", dark=False, head="Agents that [[stay on script]]", size=72, cta="Get the prompts"),
    dict(slug="flows", kind="flow", dark=False, head="8 niches, [[ready]] call flows", size=74,
         steps=[("Dental", "New/existing · pain = urgent"), ("HVAC & plumbing", "Emergency vs routine"), ("Law firm", "No advice · consult request"), ("Salon & spa", "Service · stylist · time")]),
    dict(slug="roi", kind="product", product="missed-call-roi-calculator", head="Show them [[their own numbers]]", size=72, cta="Get the calculator"),
    dict(slug="qa", kind="product", product="testing-qa-scorecard", dark=False, head="Launch only when it [[passes]]", size=72, cta="Get the scorecard"),
    dict(slug="compliance", kind="product", product="compliance-disclosure-guide", head="Build it [[the right way]]", size=72, cta="Get the guide"),
    dict(slug="pricing", kind="product", product="pricing-margin-calculator", dark=False, head="Know your [[margin]] per client", size=72, cta="Get the calculator"),
]
AD_COPY = [
    ("Learn to build and sell AI receptionists to local businesses — offer, platform, build, QA, pricing, clients, onboarding. 8 modules.", "AI Voice Agent Agency Course", "Learn more"),
    ("Course + 11 tools: prompts, 8 niche call flows, ROI + pricing calculators, QA scorecard, compliance guide, outreach and onboarding. $149.", "Callhaven Agency Pass", "Shop now"),
    ("Let prospects call your demo line and hear a fictional business answered by AI. The playbook shows you how to set it up.", "Sell with a demo line", "Learn more"),
    ("System-prompt templates for receptionist, booking, after-hours and lead qualifying — with guardrails.", "Voice Agent Prompt Library", "Shop now"),
    ("Ready call flows for dental, HVAC, law, real estate, salons, restaurants, med spas and auto repair.", "Call Flow Blueprints", "Shop now"),
    ("Estimate revenue at risk from unanswered calls — using the client's own numbers.", "Missed-Call ROI Calculator", "Shop now"),
    ("20 scenarios × 2 runs, pass rate and a 'ready to launch?' verdict.", "Testing & QA Scorecard", "Shop now"),
    ("AI disclosure, recording consent, the FCC's 2024 AI-voice ruling and data handling — general information.", "Compliance & Disclosure Guide", "Shop now"),
    ("Setup + retainer vs minutes, tools and time — margin and verdict per client.", "Pricing & Margin Calculator", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (or Leads → landing page). US, UK, CA, AU, 22–50, interests: small business, marketing agency, AI tools, automation (or Advantage+). "
           "$20–40/day; start with ads 01, 02, 03, 06. No income claims; label demo calls as demos; Meta restricts 'get rich' language.")

RESEARCH_SUMMARY = ("**Why this niche:** AI voice agents for local businesses are a hot agency offer — Udemy and Coursera run Vapi/Retell receptionist courses, "
                    "and Fiverr has many 'AI receptionist with Vapi/Retell' gigs. Callhaven is a compliance-first, vendor-neutral kit for building, selling and running them.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + Agency Pass on Gumroad / Lemon Squeezy / Payhip; upload files from `01-Products`.
2. **Website** — replace the `#buy-<slug>` links in `02-Website/index.html` with your checkout links, then drag the folder onto app.netlify.com/drop.
3. **Demo line** — set up your own demo agent (course module 3) and put the number in posts/ads.
4. **Socials** — logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 03, 06 (`Ad-Copy.pdf`), Sales objective, $20–40/day."""
OPEN_ITEMS = ("- Name check: web search found no product named 'Callhaven' (3 Dec 2026; similar: CallHippo, Callab AI); do a trademark check.\n"
              "- Domain callhaven.co and handles not purchased; checkout links are `#buy-<slug>` placeholders.\n"
              "- Platform features/prices change; the compliance guide is general information, not legal advice.")
