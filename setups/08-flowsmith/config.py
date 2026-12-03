"""Setup 08 — Flowsmith (International): AI automation agency starter kit — course + blueprints + sales & delivery tools."""
import filegen

BRAND = dict(
    name="Flowsmith", wordmark="flowsmith", domain="flowsmith.io", market="intl",
    tagline="Start an AI automation agency — build, sell and deliver workflows",
    promise="A course and toolkit for starting an AI automation service: 10 workflow blueprints for n8n/Make/Zapier, LLM prompt library, ROI calculator, discovery and proposal templates, pricing, outreach, onboarding, QA/security and a CRM.",
    name_story="'Flow' (workflows) + 'smith' (a maker who crafts them) — sounds like a skilled studio, works as a .io brand.",
    primary="#0F766E", accent="#F97316", highlight="#A3E635", ink="#0C1220", paper="#F5F7F6", soft="#D9F2EE",
    display_font="Bricolage Grotesque", whatsapp="", handle="@flowsmith.io",
    support="Questions? Email hello@flowsmith.io — replies within one business day.",
    license_note="Single-user licence. Use the blueprints and templates for your own and client work; do not resell or share the files.",
    contact_line="hello@flowsmith.io",
    banner_line="Build and sell [[AI automations]]",
    banner_sub="Course + 11 tools · blueprints · prompts · ROI · proposals · CRM",
    banners={"x-linkedin-header": (1500, 500), "facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "build": "Build", "win": "Win Clients", "deliver": "Deliver"}
CAT_STYLE = {"course": ("#0C1220", "#FFFFFF", "#A3E635"), "build": ("#0F766E", "#FFFFFF", "#A3E635"),
             "win": ("#F97316", "#0C1220", "#FFFFFF"), "deliver": ("#D9F2EE", "#0C1220", "#0F766E")}

COURSE = """
# How this course works
Nine short modules, each ending with an **action step**. By the end you'll have a niche, an offer, two demo automations, a sales process and a delivery system — the foundations of a small AI automation service.

> You need: a laptop, accounts on one automation platform (n8n, Make or Zapier — free tiers are fine to learn), an LLM API key or built-in AI steps, and a Google Workspace or Microsoft 365 test account.

## Module 1 — What an AI automation agency sells
Businesses don't buy "AI". They buy **hours back, faster responses, fewer errors and more leads handled**. Typical work:
- Lead capture → enrichment → CRM → instant follow-up
- Inbox triage: classify, summarise, draft replies for approval
- Document extraction: invoices, forms, CVs → spreadsheet/accounting
- Support assistant answering from a knowledge base, with human hand-off
- Reporting: weekly KPIs compiled and sent automatically
- Content repurposing: one video/post → many formats

**Action:** List 10 repetitive tasks you've seen in businesses you know.

## Module 2 — Pick a niche and an offer
Niche by **industry** (dental clinics, real estate, e-commerce, agencies, law firms, recruitment) or by **function** (lead handling, inbox, documents). A focused offer sells faster:
> "We set up an AI lead-response system for [industry] that replies to every enquiry in under 2 minutes and books calls automatically."

**Action:** Write your one-sentence offer and choose 2 flagship automations from the **Blueprints**.

## Module 3 — Build your two demo automations
Build the 2 flagship workflows from the **10 Automation Blueprints** in your platform of choice. Use the **Prompt Library** for every AI step (classification, extraction, drafting) with structured JSON output.
- Record a 2-minute Loom-style demo of each.
- Document them with the handover template — this becomes your portfolio.

**Action:** Two working demos + two demo videos.

## Module 4 — Prove value with ROI
Before pricing, calculate what the automation is worth with the **ROI Calculator**: hours saved × hourly cost, plus faster response value, minus tool costs. Price as a share of value, not hours worked.

**Action:** Run the ROI calculator for one real business you know.

## Module 5 — Find clients (without spamming)
- Warm network first: 30 people who own or run businesses.
- Content: share your demos on LinkedIn/X/YouTube twice a week.
- Targeted outreach: 10 personalised messages a day using the **Outreach Playbook** — respect anti-spam rules (CAN-SPAM, GDPR/PECR where relevant), honour opt-outs.
- Partnerships: web designers, marketing agencies, accountants who already serve your niche.

**Action:** Send 50 personalised messages over 5 days; log them in the **Agency CRM**.

## Module 6 — Discovery and audit
Use the **Discovery Call Script & Audit Form**: current process, volumes, tools, pain, decision maker, budget, timeline. Map the process before you suggest tools.

**Action:** Run 3 discovery calls (even with friends' businesses).

## Module 7 — Proposal, pricing, close
- **Pricing Calculator:** build fee from estimated hours, risk buffer and target margin; monthly retainer for hosting, monitoring and improvements.
- **Proposal & SOW Template:** scope, deliverables, what's out of scope, timeline, acceptance criteria, payment terms.
- Offer a paid pilot (one workflow) when trust is low.

## Module 8 — Deliver professionally
- **Onboarding & Handover Kit:** access checklist (least privilege, client-owned accounts), credentials only via a password manager, documentation.
- **Workflow QA & Security Checklist:** error handling, retries, logging, PII handling, human-in-the-loop for anything customer-facing, cost limits on AI calls.
- Hand over with a recorded walkthrough and a runbook.

## Module 9 — Retainers and growth
- Monitor runs weekly; send a short monthly report (runs, errors, hours saved).
- Suggest the next automation each month — most growth comes from existing clients.
- Productise: once you've built the same workflow 3 times, turn it into a fixed-price package.

---
# Honest expectations
- This is a service business: it takes outreach, sales conversations and careful delivery.
- Results vary widely. We make **no income claims**.
- AI steps can be wrong without erroring — always design review points and monitoring.
"""

BLUEPRINTS = """
# 10 Automation Blueprints
Each blueprint lists the trigger, steps, AI prompt to use (from the Prompt Library), tools, build time and the value it creates. Works in n8n, Make or Zapier — node names differ, logic is the same.

## 1. Instant lead response
**Trigger:** new form submission / Facebook lead / email enquiry
**Steps:** capture → dedupe in CRM → AI classify intent & urgency (P1) → create/update CRM contact → send personalised reply within 2 min (P5, approved template) → notify owner in Slack/Teams/WhatsApp → if no booking in 24h, follow-up
**Value:** response time from hours to minutes. **Build:** 4–8 h

## 2. Inbox triage & draft replies
**Trigger:** new email in shared inbox
**Steps:** AI classify (sales / support / invoice / spam / other) (P1) → summarise (P3) → label → for support/sales, draft reply into Drafts (P5) — **human sends** → weekly volume report
**Value:** 30–60 min/day per inbox. **Build:** 4–6 h

## 3. Invoice & receipt extraction
**Trigger:** email attachment or upload folder
**Steps:** OCR/AI extract fields to JSON (P2) → validate (totals, dates, VAT) → append to sheet/accounting draft → flag low-confidence for review
**Value:** manual data entry removed. **Build:** 6–10 h

## 4. Appointment reminders & no-show reduction
**Trigger:** calendar booking
**Steps:** confirmation → reminder 24h & 2h before (SMS/email/WhatsApp via official API) → reschedule link → no-show follow-up
**Value:** fewer no-shows. **Build:** 3–5 h

## 5. Review requests
**Trigger:** job completed / order delivered
**Steps:** wait X days → ask for feedback → if positive, send review link; if negative, alert owner (never gate or incentivise reviews against platform rules)
**Build:** 3–4 h

## 6. Support assistant with knowledge base
**Trigger:** website chat / email
**Steps:** retrieve from approved docs → AI answer only from sources (P6) → if confidence low or topic sensitive → hand off to human → log question for KB improvement
**Build:** 10–20 h

## 7. Meeting notes → tasks
**Trigger:** recording/transcript available
**Steps:** AI summary + decisions + action items as JSON (P4) → create tasks in PM tool with owners/dates → send recap email for approval
**Build:** 4–6 h

## 8. Lead qualification & enrichment
**Trigger:** new lead
**Steps:** enrich from company website (public info) → AI score against ideal-customer criteria (P7) → route hot leads to sales, nurture the rest
**Build:** 6–8 h

## 9. Content repurposing
**Trigger:** new video/blog published
**Steps:** transcript → AI create 5 social posts, newsletter section, 3 short-clip ideas (P8) → into a content calendar for **human approval**
**Build:** 4–6 h

## 10. Weekly KPI report
**Trigger:** schedule (Monday 8am)
**Steps:** pull numbers from CRM/ads/sheets → compute week-on-week → AI write 5-line commentary from the numbers only (P9) → email/Slack
**Build:** 4–8 h

---
# Build standards (every blueprint)
| Standard | How |
|---|---|
| Error handling | Error workflow / route that alerts you |
| Idempotency | Dedupe keys so retries don't double-send |
| Logging | Each run logged (time, input id, result) |
| Human review | Anything customer-facing starts in "draft" mode |
| Secrets | Platform credential store — never in nodes/text |
| Costs | Token/usage caps on AI calls |
"""

PROMPTS = """
# Automation Prompt Library
Prompts for AI steps inside workflows. Each asks for **structured JSON** so the next node can use it. Set temperature low (0–0.3) for classification/extraction.

## P1 — Classify
System: "You classify incoming messages for [business]. Return JSON only."
User: "Message: {{text}}. Categories: sales, support, billing, spam, other. Return {"category": ..., "urgency": "low|medium|high", "reason": "<15 words"}."

## P2 — Extract fields
"Extract from this document: supplier_name, invoice_number, invoice_date (YYYY-MM-DD), currency, subtotal, tax, total, line_items[{description, qty, unit_price}]. If a field is missing, use null. Add "confidence": 0–1. Return JSON only. Document: {{text}}"

## P3 — Summarise
"Summarise this email thread in 3 bullet points for a busy manager. Include any dates, amounts and requested actions. Return {"summary": [..], "action_needed": true|false}."

## P4 — Meeting actions
"From this transcript return {"summary": "...", "decisions": [..], "action_items": [{"task": ..., "owner": ..., "due": "YYYY-MM-DD|null"}]}. Only include items explicitly agreed."

## P5 — Draft reply (for human approval)
"Draft a reply in [brand voice: friendly, concise]. Use only facts from: {{kb_snippets}} and {{crm_data}}. If information is missing, write [NEEDS INFO: ...]. Never promise prices, dates or refunds not in the sources."

## P6 — Answer from knowledge base
"Answer the customer using ONLY these sources: {{sources}}. If the answer isn't in the sources, reply exactly: HANDOFF. Return {"answer": ..., "sources_used": [..], "handoff": true|false}."

## P7 — Lead score
"Ideal customer: [industry, size, region, need]. Lead data: {{lead}}. Score 0–100 with {"score": n, "fit_reasons": [..], "missing_info": [..]}. Use only the data given."

## P8 — Repurpose
"From this transcript create: 5 LinkedIn posts (<120 words), 1 newsletter section (<200 words), 3 short-clip ideas with timestamps. Return JSON with keys posts, newsletter, clips. Keep the author's opinions; don't invent facts."

## P9 — KPI commentary
"Here are this week's and last week's numbers: {{json}}. Write 5 short lines: biggest change, likely reason (labelled as a guess), one risk, one suggested action. Do not invent numbers."

## P10 — Sentiment & routing
"Classify sentiment (positive/neutral/negative) and whether the customer is at risk of cancelling. Return {"sentiment": .., "churn_risk": true|false, "quote": "<key sentence>"}."

---
# Prompting rules for production
- Always validate JSON (parse step + fallback route).
- Give examples (few-shot) for tricky categories.
- Keep PII to what the step needs; check the AI provider's data terms with the client.
- Log prompts + outputs (without sensitive data) to debug.
"""

OUTREACH = """
# Outreach Playbook
Personal, relevant and permission-respecting outreach. Volume without relevance burns your domain and reputation.

## Rules first
- Follow the anti-spam law where your recipients are (e.g. CAN-SPAM in the US, GDPR/PECR in the UK/EU): identify yourself, honest subject lines, a way to opt out, and honour it.
- Use a separate domain for cold email, warm it up, keep volume low (20–40/day per inbox).
- Personalise every message with something specific about their business.

## Channel mix
| Channel | Daily target | Notes |
|---|---|---|
| Warm network | 5 | Friends, ex-colleagues, local businesses |
| LinkedIn | 10 | Comment first, then connect, then message |
| Email | 10–20 | Researched list, personal first line |
| Content | 2 posts/week | Demo videos, before/after process maps |
| Partners | 2/week | Web designers, marketers, accountants |

## Templates
### 1. Warm intro
"Hi [Name] — I've started helping [industry] businesses automate [task] with AI (e.g. replying to every enquiry in 2 minutes). Do you know anyone who spends hours on [task]? Happy to show a 2-minute demo."

### 2. Cold email
Subject: [Company] enquiries
"Hi [Name], I noticed [specific observation — e.g. your contact form says you reply within 24h]. I build automations that reply to new enquiries within minutes and book calls automatically. Here's a 2-min demo: [link]. Worth a 15-minute chat? — [Your name], [company], [address]. Reply 'no' and I won't email again."

### 3. Follow-up (day 4)
"Hi [Name], one more thought: [specific idea for their business]. If it's not a priority, no worries."

### 4. LinkedIn
"Hi [Name] — enjoyed your post on [topic]. I work with [industry] teams on automating [task]. Not pitching — happy to share the workflow map if useful."

### 5. Partner pitch
"You build websites for [industry]; I automate what happens after a form is submitted. Could we refer clients to each other?"

## Tracking
Log every touch in the **Agency CRM**. Review weekly: messages sent → replies → calls → proposals → won.
"""

QA = """
# Workflow QA & Security Checklist
Run before every go-live and after major changes.

## Functional
[ ] Tested with 10+ real-looking inputs, including edge cases (empty fields, attachments, other languages)
[ ] Duplicate trigger doesn't create duplicate records (dedupe key)
[ ] Time zones and date formats correct
[ ] Outputs land in the right place with the right format

## AI steps
[ ] Structured output validated; invalid JSON goes to a fallback route
[ ] Low-confidence results go to human review
[ ] Customer-facing messages start in draft/approval mode
[ ] Prompts forbid invented facts, prices and promises
[ ] Usage/token limits set; monthly cost estimate shared with client

## Reliability
[ ] Error workflow alerts you (email/Slack) with run link
[ ] Retries with backoff for API calls
[ ] Rate limits respected
[ ] Run logs kept for [30] days

## Security & privacy
[ ] Client owns accounts; you have least-privilege access
[ ] Credentials stored in the platform's credential store / password manager — never in plain text
[ ] Only the personal data the workflow needs is processed
[ ] AI provider and data location agreed with the client (DPA if required)
[ ] Webhooks protected (secret/token), not guessable
[ ] Offboarding plan: how access is removed

## Handover
[ ] Process map + runbook
[ ] Recorded walkthrough
[ ] Client knows how to pause the workflow
"""

DISCOVERY = """
# Discovery Call Script & Process Audit
45 minutes. Listen 70%, talk 30%. Goal: understand the process and the value of fixing it — not to pitch tools.

## Opening (3 min)
"Thanks for the time. I'll ask about how [process] works today, where it hurts, and what a better version would be worth. Then, if it makes sense, I'll suggest next steps. Sound good?"

## Current process (15 min)
1. Walk me through what happens from [trigger] to [outcome].
2. Who does each step? How long does it take?
3. How many times a week/month does this happen?
4. Which tools are involved (email, CRM, sheets, accounting)?
5. Where do things get stuck, forgotten or done twice?

## Pain & value (10 min)
6. What does a slow or missed [enquiry/invoice/ticket] cost you?
7. If this ran by itself, what would your team do with the time?
8. Have you tried fixing it before? What happened?

## Constraints (7 min)
9. Any data that must not leave certain systems? Compliance requirements?
10. Who needs to approve a project like this? Budget range in mind?
11. Timeline — when would you want this live?

## Close (5 min)
"Based on this, I'd suggest [1–2 automations]. I'll send a short audit with the estimated time saved and a proposal by [day]."

---
# Process Audit Form
| Field | Notes |
|---|---|
| Company / contact | |
| Process name | |
| Trigger | |
| Steps (who / tool / time) | |
| Volume per month | |
| Time per occurrence (min) | |
| Error/miss rate | |
| Tools & access | |
| Data sensitivity | |
| Decision maker | |
| Budget / timeline | |
| Automation idea | |
| Estimated hours saved / month | |
"""

PROPOSAL = """
# Proposal & Statement of Work

## 1. Summary
[Client] spends about [X] hours a month on [process]. We'll build [automation] so that [outcome], with a human review step for [customer-facing parts].

## 2. Scope — deliverables
| # | Deliverable | Description |
|---|---|---|
| 1 | Workflow: [name] | Trigger, steps, AI step, outputs |
| 2 | Error alerts & logging | Alerts to [channel] |
| 3 | Documentation | Process map, runbook |
| 4 | Training | 30-min recorded walkthrough |

## 3. Out of scope
- Changes to third-party systems beyond connecting to them
- Data clean-up of existing records (quoted separately)
- New workflows not listed above

## 4. Timeline
| Week | Milestone |
|---|---|
| 1 | Access, process map approved |
| 2 | Build + internal tests |
| 3 | Client testing (draft mode) |
| 4 | Go-live + handover |

## 5. Acceptance criteria
- Processes [N] test cases correctly
- Errors alert within 5 minutes
- Client signs off after testing week

## 6. Investment
| Item | Fee |
|---|---|
| Build (fixed) | $[amount] |
| Monthly care plan (hosting/monitoring/fixes, up to [N] hours) | $[amount]/month |
| Tool & AI usage costs | Paid by client directly (estimate $[x]/month) |

Payment: 50% to start, 50% at go-live. Care plan monthly in advance, cancel with 30 days' notice.

## 7. Responsibilities
**Client:** timely access, a decision maker, test data, feedback within 2 business days.
**Us:** build to scope, secure handling of credentials, documentation, support during the care plan.

## 8. Notes
Time-saving estimates are based on information provided and may vary. AI outputs can contain errors — review steps are included for that reason.

Accepted by: ____________  Date: ________
"""

ONBOARDING = """
# Client Onboarding & Handover Kit

## Welcome email
"Welcome aboard! Next steps: 1) complete the access checklist below, 2) book the 30-minute process-mapping call, 3) send 10 example inputs (anonymised if possible). We'll share the process map within 3 business days."

## Access checklist (client-owned, least privilege)
| System | Access level | Method | Done |
|---|---|---|---|
| Automation platform | Client workspace, you as member | Invite | |
| Email / inbox | Delegated or API (OAuth) | OAuth | |
| CRM | User or API key in credential store | Invite/OAuth | |
| AI provider | Client's own account & key | Credential store | |
| Messaging (Slack/Teams) | Bot in one channel | App install | |

Never send passwords by email or chat — use a shared password manager vault.

## Kick-off agenda (30 min)
1. Goals and success measure
2. Process map walkthrough
3. Edge cases and "never do this" rules
4. Who tests, who approves
5. Timeline confirmation

## Handover document template
**Workflow name:**
**Purpose:**
**Trigger:**
**Steps:** (numbered, with tool per step)
**AI prompts used:** (link to prompt version)
**Where outputs go:**
**Alerts go to:**
**How to pause:**
**Known limits:**
**Monthly cost estimate:**
**Support contact & hours:**

## Monthly care report (template)
| Metric | This month |
|---|---|
| Runs | |
| Errors (fixed) | |
| Estimated hours saved | |
| Improvements made | |
| Suggested next automation | |
"""


def roi_calc(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Automation ROI Calculator", [
        dict(name="ROI", intro="One row per task to automate. Hours saved, monthly value, payback and a suggested price range calculate automatically. Example rows are illustrative.",
             headers=["Task", "Times / month", "Minutes each", "Hourly cost ($)", "% automated", "Tool + AI cost / month ($)",
                      "Hours saved / month", "Value / month ($)", "Net / month ($)", "Build fee ($)", "Payback (months)", "Suggested price low", "Suggested price high"],
             rows=[["Reply to new enquiries", 300, 6, 30, 0.8, 40, None, None, None, 2500, None, None, None],
                   ["Invoice data entry", 400, 4, 25, 0.85, 30, None, None, None, 3000, None, None, None],
                   ["Weekly KPI report", 4, 120, 45, 0.9, 10, None, None, None, 1500, None, None, None]],
             fill_rows=20, widths=[28, 11, 10, 11, 10, 14, 13, 13, 12, 11, 12, 13, 13],
             formulas={"G": '=IF(A{r}="","",ROUND(B{r}*C{r}*E{r}/60,1))', "H": '=IF(A{r}="","",ROUND(G{r}*D{r},0))',
                       "I": '=IF(A{r}="","",H{r}-F{r})', "K": '=IF(OR(A{r}="",J{r}=""),"",IFERROR(ROUND(J{r}/I{r},1),""))',
                       "L": '=IF(A{r}="","",ROUND(I{r}*3,-2))', "M": '=IF(A{r}="","",ROUND(I{r}*6,-2))'},
             pct_cols=["E"], money_cols=["D", "F", "H", "I", "J", "L", "M"], money_fmt='#,##0',
             highlight_rules={"I": ("lessThan", "0", "F8D7DA")},
             totals={"G": "sum", "H": "sum", "I": "sum", "J": "sum"}),
    ])


def pricing_calc(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Pricing & Packages Calculator", [
        dict(name="Project", intro="Fill the blue inputs in column B. Build fee, care-plan price and effective hourly rate calculate below.",
             headers=["Input", "Value"],
             rows=[["Your target hourly rate ($)", 60], ["Estimated build hours", 20], ["Risk buffer %", 0.3], ["Project management hours", 4],
                   ["Monthly maintenance hours", 3], ["Monthly tool cost you cover ($)", 0], ["Value / month from ROI calculator ($)", 5000],
                   ["Build fee — cost-based ($)", "=ROUND((B6*(1+B7)+B8)*B5,-2)"],
                   ["Build fee — value-based (3× monthly value) ($)", "=ROUND(B11*3,-2)"],
                   ["Recommended build fee ($)", "=MAX(B12,MIN(B13,B12*2))"],
                   ["Care plan / month ($)", "=ROUND(B9*B5*1.2+B10,-1)"],
                   ["Effective hourly rate on build ($)", "=ROUND(B14/(B6*(1+B7)+B8),0)"]],
             widths=[46, 16]),
        dict(name="Packages", intro="Example productised packages — edit to your niche.",
             headers=["Package", "Includes", "Build fee ($)", "Care plan / month ($)", "Typical timeline"],
             rows=[["Starter", "1 workflow, draft mode, alerts, handover", 1500, 150, "2 weeks"],
                   ["Growth", "3 workflows, KB assistant, monthly report", 4500, 400, "4–6 weeks"],
                   ["Partner", "Ongoing: 1 new automation / month + care", 0, 1500, "Monthly"]],
             money_cols=["C", "D"], money_fmt='#,##0', widths=[12, 46, 14, 18, 16]),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path); ws = wb["Project"]
    ws["B7"].number_format = "0%"
    for c in ("B5", "B10", "B11", "B12", "B13", "B14", "B15", "B16"):
        ws[c].number_format = '"$"#,##0'
    wb.save(path)


def crm(path, p, cfg):
    stages = [["Lead", 0.05], ["Contacted", 0.1], ["Call booked", 0.25], ["Proposal sent", 0.5], ["Negotiation", 0.7], ["Won", 1.0], ["Lost", 0.0]]
    filegen.xlsx(path, cfg.BRAND, "Agency CRM & Pipeline", [
        dict(name="Pipeline", intro="One row per opportunity. Probability comes from the Stages sheet. Overdue next actions are flagged. Example rows are fictional.",
             headers=["Company", "Contact", "Source", "Stage", "Build value ($)", "Monthly retainer ($)", "Probability", "Weighted ($)", "Next action", "Next action date", "Flag"],
             rows=[["Bright Dental", "Owner", "Warm", "Proposal sent", 3000, 300, None, None, "Follow up on proposal", "2026-12-09", None],
                   ["Northside Realty", "Ops manager", "LinkedIn", "Call booked", 4500, 400, None, None, "Discovery call", "2026-12-11", None],
                   ["Kite Apparel", "Founder", "Email", "Won", 2500, 250, None, None, "Kick-off", "2026-12-05", None],
                   ["Harbor Legal", "Partner", "Partner referral", "Lead", 5000, 500, None, None, "Send demo video", "2026-12-04", None]],
             fill_rows=60, date_cols=["J"],
             formulas={"G": '=IF(D{r}="","",IFERROR(VLOOKUP(D{r},Stages!$A$5:$B$11,2,FALSE),0))',
                       "H": '=IF(D{r}="","",E{r}*G{r})',
                       "K": '=IF(OR(J{r}="",D{r}="Won",D{r}="Lost"),"",IF(J{r}<TODAY(),"OVERDUE",""))'},
             pct_cols=["G"], money_cols=["E", "F", "H"], money_fmt='#,##0',
             dropdowns={"C": ["Warm", "LinkedIn", "Email", "Content", "Partner referral", "Other"], "D": [s[0] for s in stages]},
             highlight_rules={"K": ("equal", '"OVERDUE"', "F8D7DA")},
             widths=[22, 14, 15, 14, 13, 16, 11, 12, 26, 14, 11]),
        dict(name="Stages", intro="Edit probabilities to match your own close rates.", headers=["Stage", "Probability"], rows=stages, pct_cols=["B"], widths=[18, 12]),
        dict(name="Summary", intro="Pipeline at a glance (calculated from the Pipeline sheet).", headers=["Metric", "Value"],
             rows=[["Open opportunities", '=COUNTA(Pipeline!A5:A68)-COUNTIF(Pipeline!D5:D68,"Won")-COUNTIF(Pipeline!D5:D68,"Lost")'],
                   ["Weighted pipeline ($)", '=SUMPRODUCT((Pipeline!D5:D68<>"Won")*(Pipeline!D5:D68<>"Lost")*N(+Pipeline!H5:H68))'],
                   ["Won build revenue ($)", '=SUMIF(Pipeline!D5:D68,"Won",Pipeline!E5:E68)'],
                   ["Monthly recurring revenue ($)", '=SUMIF(Pipeline!D5:D68,"Won",Pipeline!F5:F68)'],
                   ["Overdue next actions", '=COUNTIF(Pipeline!K5:K68,"OVERDUE")']],
             widths=[32, 16]),
    ])


def launch_plan(path, p, cfg):
    plan = ["Course modules 1–2", "List 10 repetitive tasks", "Pick niche + one-line offer", "Choose 2 flagship blueprints", "Set up platform + AI accounts",
            "Build demo 1", "Test demo 1 (QA checklist)", "Build demo 2", "Test demo 2", "Record 2 demo videos",
            "Write handover docs (portfolio)", "ROI calc for 1 real business", "Set up CRM + outreach domain", "Warm network: 30 messages", "LinkedIn profile + first post",
            "Outreach: 50 personalised messages", "Partner pitch: 5 partners", "Discovery calls ×3", "Audits + proposals", "Second content post",
            "Follow-ups", "Close first pilot", "Onboard client (kit)", "Build pilot", "QA + client testing",
            "Go-live + handover", "Monthly care report setup", "Case study", "Productise first package", "Plan next 60 days"]
    filegen.xlsx(path, cfg.BRAND, "60-Day Agency Launch Plan", [
        dict(name="Plan", intro="30 milestones every 2 days. Set the start date in B5; the rest follow. Mark done — progress updates.",
             headers=["#", "Target date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+2", t, 2 if i % 3 else 4, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[5, 13, 40, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="ai-automation-agency-course", name="AI Automation Agency Course", cat="course", fmt="pdf", price=49, mrp=99, badge="Start here",
         tagline="9 modules: niche, demos, ROI, clients, proposals, delivery, retainers.",
         desc="The core course: what businesses actually buy, picking a niche and offer, building two demo automations, proving ROI, finding clients without spam, discovery, pricing, delivery and retainers.",
         outcomes=["A clear offer and two working demos", "A repeatable sales process", "Professional, secure delivery"],
         includes=["9 modules + action steps", "Offer formula", "Delivery standards", "Honest expectations"], content=COURSE),
    dict(id=2, slug="automation-blueprints", name="10 Automation Blueprints", cat="build", fmt="pdf", price=39, mrp=79, badge="Bestseller",
         tagline="Lead response, inbox triage, invoice extraction, KB assistant and more.",
         desc="Ten step-by-step workflow blueprints for n8n, Make or Zapier — trigger, steps, AI prompt, build time and value — plus build standards for every workflow.",
         outcomes=["Build your first demo this week", "Know what to sell", "Consistent build quality"],
         includes=["10 blueprints", "Build-time estimates", "Build standards table"], content=BLUEPRINTS),
    dict(id=3, slug="automation-prompt-library", name="Automation Prompt Library", cat="build", fmt="pdf", price=24, mrp=49, badge="AI",
         tagline="10 production prompts with JSON outputs for workflow AI steps.",
         desc="Classify, extract, summarise, meeting actions, draft replies, KB answers, lead scoring, repurposing, KPI commentary and sentiment — all with structured output.",
         outcomes=["Reliable AI steps", "Outputs the next node can use", "Fewer hallucinations"],
         includes=["10 prompts", "JSON schemas", "Production rules"], content=PROMPTS),
    dict(id=4, slug="automation-roi-calculator", name="Automation ROI Calculator", cat="win", fmt="xlsx", price=24, mrp=49, badge="Popular",
         tagline="Hours saved, monthly value, payback and a suggested price.",
         desc="Spreadsheet that turns task volume, minutes and hourly cost into hours saved, value per month, net value after tools, payback months and a value-based price range.",
         outcomes=["Price on value, not hours", "Proposals with numbers", "Easier yes from clients"],
         includes=["ROI sheet", "Payback formula", "Suggested price range", "Totals"], content=roi_calc),
    dict(id=5, slug="discovery-call-audit", name="Discovery Call Script & Audit", cat="win", fmt="docx", price=24, mrp=49,
         tagline="45-minute call script and a process audit form.",
         desc="Editable call script (opening, process, pain, constraints, close) and an audit form that captures everything you need to scope and price.",
         outcomes=["Confident discovery calls", "Accurate scoping", "Better close rates"],
         includes=["Call script", "11 key questions", "Process audit form"], content=None),
    dict(id=6, slug="proposal-sow-template", name="Proposal & SOW Template", cat="win", fmt="docx", price=29, mrp=59,
         tagline="Scope, out-of-scope, timeline, acceptance criteria, payment terms.",
         desc="An editable proposal and statement of work for automation projects — with care-plan pricing, responsibilities and honest notes about AI.",
         outcomes=["Proposals in 30 minutes", "No scope creep", "Clear payment terms"],
         includes=["8-section proposal", "Acceptance criteria", "Care-plan pricing"], content=None),
    dict(id=7, slug="pricing-packages-calculator", name="Pricing & Packages Calculator", cat="win", fmt="xlsx", price=19, mrp=39,
         tagline="Build fee, care plan and effective hourly rate — in one sheet.",
         desc="Calculates cost-based and value-based build fees, recommends a price, sets a monthly care plan and shows your effective hourly rate — plus example packages.",
         outcomes=["Never underprice", "Recurring revenue built in", "Productised packages"],
         includes=["Project pricing sheet", "Package table"], content=pricing_calc),
    dict(id=8, slug="outreach-playbook", name="Outreach Playbook", cat="win", fmt="pdf", price=24, mrp=49,
         tagline="Personal outreach that respects anti-spam rules — 5 templates.",
         desc="Channel mix, daily targets, warm/cold/LinkedIn/partner templates and tracking — with CAN-SPAM/GDPR-aware rules.",
         outcomes=["First conversations this week", "Protect your domain", "Partner referrals"],
         includes=["Channel table", "5 templates", "Compliance rules"], content=OUTREACH),
    dict(id=9, slug="onboarding-handover-kit", name="Onboarding & Handover Kit", cat="deliver", fmt="docx", price=24, mrp=49,
         tagline="Welcome email, access checklist, kick-off, handover doc, monthly report.",
         desc="Everything to start and finish projects professionally: least-privilege access checklist, kick-off agenda, handover documentation template and a monthly care report.",
         outcomes=["Smooth starts", "Secure access", "Clients who renew"],
         includes=["Access checklist", "Kick-off agenda", "Handover template", "Monthly report"], content=None),
    dict(id=10, slug="workflow-qa-security", name="Workflow QA & Security Checklist", cat="build", fmt="pdf", price=19, mrp=39, badge="Must-have",
         tagline="Functional, AI, reliability, security and handover checks.",
         desc="A go-live checklist covering edge cases, JSON validation, human review, retries and alerts, credentials, data minimisation and offboarding.",
         outcomes=["Fewer production failures", "Client data handled properly", "Confident go-lives"],
         includes=["5-section checklist", "AI-specific checks", "Security checks"], content=QA),
    dict(id=11, slug="agency-crm-pipeline", name="Agency CRM & Pipeline", cat="deliver", fmt="xlsx", price=24, mrp=49,
         tagline="Opportunities, weighted pipeline, MRR and overdue flags.",
         desc="A spreadsheet CRM with stage probabilities, weighted pipeline value, won revenue, monthly recurring revenue and overdue next-action flags.",
         outcomes=["Never forget a follow-up", "Know your pipeline value", "Track MRR"],
         includes=["Pipeline sheet", "Editable stage probabilities", "Summary dashboard"], content=crm),
    dict(id=12, slug="60-day-agency-launch-plan", name="60-Day Agency Launch Plan", cat="course", fmt="xlsx", price=19, mrp=39,
         tagline="30 milestones from niche to first client go-live.",
         desc="The course as a schedule: 30 milestones every 2 days with hours, auto dates and progress.",
         outcomes=["Momentum every 2 days", "Demos, outreach and pilot in order", "A case study at the end"],
         includes=["30 milestones", "Auto dates", "Progress total"], content=launch_plan),
]

_DOCX = {"discovery-call-audit": ("Discovery Call Script & Audit", DISCOVERY), "proposal-sow-template": ("Proposal & SOW Template", PROPOSAL),
         "onboarding-handover-kit": ("Onboarding & Handover Kit", ONBOARDING)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Flowsmith Agency Pass", tagline="The full course + all 11 tools. Build, sell and deliver AI automations.",
              price=149, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Agency Pass — all 12 for [[$149]]",
    kicker="AI automation agency kit",
    h1=("Build and sell", "AI automations."),
    lead="A short course and 11 tools: workflow blueprints, production prompts, an ROI calculator, proposals, outreach, onboarding and QA — everything to start an [[AI automation service]].",
    trust=["Instant download", "n8n · Make · Zapier", "Lifetime updates to v1"],
    hero_covers=["ai-automation-agency-course", "automation-blueprints", "automation-roi-calculator"],
    how_title="From first demo to first client",
    steps=[("Build two demos", "Blueprints and production prompts — working workflows in days."),
           ("Prove the value", "ROI calculator, discovery script and proposal template."),
           ("Deliver like a pro", "Onboarding, QA & security checklist, handover and care plans.")],
    products_title="One course. Eleven tools.",
    products_sub="Filter by course, build, win clients or deliver. Click any product to see what's inside.",
    bundle_points=["AI Automation Agency Course", "All 11 tools (PDF, Sheets, Docs)", "10 workflow blueprints", "Free updates to version 1"],
    faq_title="Questions",
    faq=[("Do I need to code?", "No. Blueprints use no-code platforms (n8n, Make, Zapier). Basic comfort with APIs and JSON helps — the course explains what you need."),
         ("Which platform should I use?", "Any. The blueprints describe logic that works in all three; node names differ."),
         ("Will I make money with this?", "We make no income claims. It's a service business — it takes outreach, sales and careful delivery. The kit gives you the process and tools."),
         ("Is it safe to put AI in client workflows?", "With guardrails, yes: draft mode for customer-facing steps, validation, human review, and the QA & Security Checklist."),
         ("What format are the files?", "PDF guides, Excel/Google Sheets with working formulas, and editable Word/Google Docs templates."),
         ("Refunds?", "If a file doesn't open or something's missing, email us and we'll fix it. Because files are delivered instantly, refunds are handled case by case.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="Get the Agency Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Agency Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the Agency Pass"),
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="Build and sell [[AI automations]].", sub="A short course + 11 tools to start an AI automation service.",
         covers=["ai-automation-agency-course", "automation-blueprints", "automation-roi-calculator"]),
    dict(slug="ai-vs-automation", kind="compare", dark=False, head="Selling \"AI\" vs selling [[outcomes]]", left="Selling \"AI\"", right="Selling outcomes",
         rows=[("\"We use GPT agents\"", "\"Every enquiry answered in 2 min\""), ("Hourly pricing", "Priced on value saved"), ("Demo of tools", "Demo of their process"), ("One-off build", "Care plan + next automation")]),
    dict(slug="what-sells", kind="list", head="5 automations businesses [[actually buy]]", size=76,
         rows=[("Instant lead response", "Hours → minutes"), ("Inbox triage", "Drafts for approval"), ("Invoice extraction", "No more data entry"),
               ("KB support assistant", "With human hand-off"), ("Weekly KPI report", "Compiled automatically")]),
    dict(slug="roi", kind="quote", head="Price on [[value]], not hours", size=90,
         quote="Hours saved = times × minutes × % automated\nValue       = hours saved × hourly cost\nPrice       ≈ 3–6 months of net value",
         sub="The ROI Calculator does it [[for you]].", covers=["automation-roi-calculator", "pricing-packages-calculator"]),
    dict(slug="myth", kind="myth", dark=False, head="AI agency [[myth]]", myth="Send 1,000 cold emails a day and clients appear",
         fact="Personal, relevant outreach + demos of real processes win — and keep your domain alive"),
    dict(slug="go-live", kind="list", head="Before any [[go-live]]", size=84,
         rows=[("Draft mode", "Humans approve customer-facing steps"), ("JSON validated", "Bad output → fallback"), ("Alerts on errors", "You know first"),
               ("Least privilege", "Client owns accounts"), ("Cost caps", "No surprise AI bills")]),
    dict(slug="tools-fan", kind="covers", head="Every tool in [[one place]]", covers=["automation-prompt-library", "proposal-sow-template", "workflow-qa-security"],
         sub="Prompts, proposals, QA, CRM, outreach."),
    dict(slug="first-client", kind="hero", tag="WIN CLIENTS", head="From discovery call to [[signed]] proposal.", sub="Call script, audit form, ROI calculator and SOW template.",
         covers=["discovery-call-audit", "proposal-sow-template", "agency-crm-pipeline"]),
    dict(slug="agency-pass", kind="offer", tag="AGENCY PASS", head="All 12 for [[one]] price", sub="Course + 11 tools · instant download"),
]
CAPTIONS = [
    "Businesses don't buy \"AI\". They buy hours back and faster responses.\nFlowsmith is a short course + 11 tools to build, sell and deliver AI automations.\nLink in bio. #aiautomation #n8n #nocode #automationagency",
    "Selling \"AI\" vs selling outcomes — which pitch would you say yes to?\nSave this before your next sales call. #sales #aiagency",
    "5 automations businesses actually pay for 👇\nWhich one would you build first? #workflowautomation #make #zapier",
    "Price on value, not hours. Hours saved × hourly cost = what the automation is worth.\nThe ROI Calculator does the maths. #pricing #freelancing",
    "Myth: 1,000 cold emails a day = clients.\nReality: personal outreach + demos of their real process. And your domain survives.\n#coldemail #b2bsales",
    "Before any go-live: draft mode, validated JSON, error alerts, least privilege, cost caps.\nThe QA & Security Checklist covers it. #aisafety #automation",
    "Prompts, proposals, QA, CRM, outreach — every tool in one place.\n#aitools #agencylife",
    "From discovery call to signed proposal: script, audit form, ROI calculator, SOW.\n#consulting #proposals",
    "Agency Pass: the course + all 11 tools for $149 (value $648).\nInstant download. Works with n8n, Make or Zapier.\n#flowsmith #aiautomation",
]
POSTING_NOTE = ("Posting plan: LinkedIn (primary) + Instagram + X + YouTube. Post 1 on launch day, then one per day. Pair each post with a 60-second screen recording "
                "of a blueprint running — demos convert better than claims. Reply to every comment within the first hour.")

ADS = [
    dict(slug="course", kind="product", product="ai-automation-agency-course", tag="COURSE", head="Start an [[AI automation]] service", cta="Start now"),
    dict(slug="agency-pass", kind="offer", tag="AGENCY PASS", head="Course + 11 tools. [[$149]].", sub="Build, sell and deliver AI automations"),
    dict(slug="blueprints", kind="product", product="automation-blueprints", dark=False, head="10 workflows [[businesses buy]]", cta="Get blueprints"),
    dict(slug="roi", kind="product", product="automation-roi-calculator", head="Price on [[value]]", cta="Get calculator"),
    dict(slug="no-code", kind="hero", tag="NO CODE NEEDED", head="AI automations with [[n8n, Make or Zapier]].", sub="Blueprints + production prompts + QA checklist.",
         covers=["automation-blueprints", "automation-prompt-library", "workflow-qa-security"]),
    dict(slug="prompts", kind="product", product="automation-prompt-library", head="AI steps that [[don't break]]", cta="Get prompts"),
    dict(slug="proposal", kind="product", product="proposal-sow-template", dark=False, head="Proposals that [[close]]", cta="Get template"),
    dict(slug="why-agencies-fail", kind="list", head="Why automation agencies [[stall]]", size=86,
         rows=[("Selling tools, not outcomes", "ROI calculator"), ("No sales process", "Discovery + proposal"), ("Fragile builds", "QA & security checklist")],
         covers=["automation-roi-calculator", "discovery-call-audit", "workflow-qa-security"]),
    dict(slug="crm", kind="product", product="agency-crm-pipeline", head="Pipeline + MRR, [[one sheet]]", cta="Get the CRM"),
]
AD_COPY = [
    ("Learn to build and sell AI automations: niche, demos, ROI, outreach, proposals, delivery and retainers. 9 short modules.", "AI Automation Agency Course — $49", "Learn more"),
    ("The full kit: course + 11 tools (blueprints, prompts, ROI calculator, proposal, CRM, QA checklist). Instant download.", "Agency Pass — all 12 for $149", "Shop now"),
    ("Lead response, inbox triage, invoice extraction, KB assistant and 6 more — step by step for n8n, Make or Zapier.", "10 Automation Blueprints", "Shop now"),
    ("Turn task volume into hours saved, monthly value, payback and a value-based price.", "Automation ROI Calculator", "Shop now"),
    ("No code needed. Blueprints, production prompts with JSON outputs and a go-live checklist.", "AI automations without code", "Learn more"),
    ("10 production prompts for classification, extraction, drafting and KB answers — all with structured output.", "Automation Prompt Library — $24", "Shop now"),
    ("Scope, out-of-scope, timeline, acceptance criteria and care-plan pricing — editable.", "Proposal & SOW Template", "Shop now"),
    ("Most automation agencies stall for 3 reasons: selling tools, no sales process, fragile builds. Fix all three.", "Why agencies stall", "Learn more"),
    ("Opportunities, weighted pipeline, won revenue, MRR and overdue follow-ups — in one spreadsheet.", "Agency CRM & Pipeline", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (website), Advantage+ audience, US/UK/CA/AU + English-speaking markets. Start $30–60/day with ads 01, 02, 05 and 08. "
           "Optional interests: automation, no-code, freelancing, small business, Zapier/Make. LinkedIn sponsored posts suit this niche too. "
           "No income claims — Meta restricts 'make money' framing; keep copy about skills, tools and outcomes for clients.")

RESEARCH_SUMMARY = ("**Why this niche:** AI automation (n8n, Make, Zapier with LLM steps) is one of the most heavily taught and advertised skills of 2025–26 — "
                    "Udemy alone lists dozens of n8n/AI-automation-agency courses updated in 2026, many bundling templates. Most teach tools; "
                    "Flowsmith sells the business layer too: ROI, discovery, proposals, delivery, QA and CRM.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + Agency Pass on Gumroad, Lemon Squeezy or Payhip; upload the files from `01-Products`.
2. **Links** — in `02-Website/index.html` replace each `#buy-<slug>` with the product's checkout URL (search for `#buy-`), and `#buy-all-access` with the Agency Pass link.
3. **Host** — drag `02-Website` onto app.netlify.com/drop (free) or Vercel; connect flowsmith.io (or your chosen domain).
4. **Socials** — LinkedIn, Instagram, X, YouTube: profile picture + banners from `03-Logo-and-Banners`, then post the 9 posts with captions.
5. **Ads** — start with ads 01, 02, 05, 08 (see `Ad-Copy.pdf`), $30–60/day, Sales objective with the Meta pixel on the checkout.
6. **Proof** — build blueprint #1 yourself and record it running; use it in posts and ads."""
OPEN_ITEMS = ("- 'Clientflow' (planned) is an existing agency platform (clientflow.com) and several apps, so it was replaced. No conflict found for 'Flowsmith' (web search, 3 Dec 2026); run a trademark search before heavy spend.\n"
              "- Domain flowsmith.io and handles not purchased; support email is a placeholder.\n"
              "- Checkout links are placeholders (`#buy-<slug>`).\n"
              "- Platform features and pricing (n8n, Make, Zapier, AI providers) change — files describe logic, not exact UI.")
